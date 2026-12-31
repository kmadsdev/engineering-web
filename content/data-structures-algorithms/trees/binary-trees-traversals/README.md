<!-- HP-04.19 | deep | M -->
# Binary Trees & Traversals
`HP-04.19` [Data Structures & Algorithms](../../README.md) › Data Structures › Trees · about 63 minutes

A binary tree is a set of things in which each one leads to at most two others, and no two ever lead to the same one. Formulas, search indexes and the boxes of a web page are stored in this way or in one that's close to it. After this page you can choose the order in which a program visits such a tree, say how much memory the visit needs, and build a tree, walk it, write it down and read it back.

**Needs**: [Recursion](../../algorithm-paradigms/recursion/README.md), from Level 2 on. **Leads to**: [Binary Search Trees](../binary-search-trees/README.md), [Heaps & Priority Queues](../heaps-priority-queues/README.md), [Depth-First Search (DFS)](../../graph-algorithms/depth-first-search/README.md), [Abstract Syntax Trees](../../../languages-compilers/compiler-front-end/abstract-syntax-trees/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Cave with 31 Chambers</a></td><td>How to visit every chamber of a dark cave once and find the way back</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Three Jobs, One Walk</a></td><td>Why the same walk gives three different orders</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">A Corridor and a Crowd</a></td><td>What the shape of the cave decides: the length of the rope, or the size of the crowd</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Chambers to Nodes</a></td><td>The same cave inside a computer, its eight words, and where you've met it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Tree Shape -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tree Shape</h3>
    <h8>What a tree is made of</h8></td>
    <td nowrap><code>TS-05</code></td><td><a href="#ts-05">Nodes & Links</a></td><td>The three fields of a node, and the words for who is where</td></tr>
    <tr><td nowrap><code>TS-06</code></td><td><a href="#ts-06">Height & Node Count</a></td><td>How many nodes fit into a height, how high n nodes must be, and four words for shapes</td></tr>
    <!-- Traversal Orders -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Traversal Orders</h3>
    <h8>One walk, several orders</h8></td>
    <td nowrap><code>TO-07</code></td><td><a href="#to-07">Pre-Order, In-Order & Post-Order</a></td><td>One line in three places, and the job that needs each of them</td></tr>
    <tr><td nowrap><code>TO-08</code></td><td><a href="#to-08">Level-Order</a></td><td>How one worker visits a tree level by level, and what the list costs</td></tr>
    <tr><td nowrap><code>TO-09</code></td><td><a href="#to-09">Your Own Stack</a></td><td>The same walk without recursion, for trees that nobody promised to be shallow</td></tr>
    <tr><td nowrap><code>TO-10</code></td><td><a href="#to-10">Choosing a Walk</a></td><td>From the question that a program asks to the order that answers it</td></tr>
    <!-- Storing Trees -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Storing Trees</h3>
    <h8>Without links, and as text</h8></td>
    <td nowrap><code>ST-11</code></td><td><a href="#st-11">Tree in an Array</a></td><td>How a tree works without a single link, and which shapes pay for it</td></tr>
    <tr><td nowrap><code>ST-12</code></td><td><a href="#st-12">Writing a Tree Down</a></td><td>One line of text that keeps the shape, and why two lists can replace the dots</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>One walk with times</h8></td>
    <td nowrap><code>SM-13</code></td><td><a href="#sm-13">(a + b) × c in Slow Motion</a></td><td>Nine moments, the rope at each of them, and three orders at once</td></tr>
    <!-- Memory -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Memory</h3>
    <h8>What a node costs and where it lies</h8></td>
    <td nowrap><code>MN-14</code></td><td><a href="#mn-14">A Node in Memory</a></td><td>Its bytes in C, and the same node in four languages</td></tr>
    <tr><td nowrap><code>MN-15</code></td><td><a href="#mn-15">Layout & Walking Time</a></td><td>How much time the place of the nodes costs when nothing else changes</td></tr>
    <!-- Deep Walks -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Deep Walks</h3>
    <h8>When the tree is a corridor</h8></td>
    <td nowrap><code>DW-16</code></td><td><a href="#dw-16">How Long the Rope Must Be</a></td><td>The height of four kinds of trees, and the limits of real programs</td></tr>
    <tr><td nowrap><code>DW-17</code></td><td><a href="#dw-17">Walks Without a Stack</a></td><td>Threads in the empty links, links to the parent, and what a paused walk has to keep</td></tr>
    <tr><td nowrap><code>DW-18</code></td><td><a href="#dw-18">Freeing a Deep Tree</a></td><td>Why a program can die while it cleans up, with no recursion in its source code</td></tr>
    <!-- Trees at Work -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Trees at Work</h3>
    <h8>Real programs that need two orders</h8></td>
    <td nowrap><code>UD-19</code></td><td><a href="#ud-19">Heights Up, Positions Down</a></td><td>How a browser and du decide who comes first</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two trees that were too much</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">TypeScript, December 2019</a></td><td>1,500 numbers in a sum, and the editor's helper gives up</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Chrome's Layout before Version 93</a></td><td>How every box asked its child twice, and a tree of calls grew out of a chain</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one function to a tree on paper</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">The Cave in Five Steps</a></td><td>Recursion, own rope, queue, threads, and a text that becomes a tree</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>A corridor of a million chambers, and sums that are quietly wrong</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Three problems from easy to hard, with programs as answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>Counts to look up, and the topic that explains each word</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A cave with 31 chambers, a rope and three jobs. No computer needed.

<a id="id-01"></a>
## `ID-01` A Cave with 31 Chambers
<!-- The Idea | A scene | How to visit every chamber of a dark cave once and find the way back -->
A caving club has found a cave. Behind the entrance lies a chamber, and from there one passage leads down to the left and one down to the right. Each leads to another chamber, with two passages of its own. This goes on for five levels. No two passages ever meet again. The lowest chambers are dead ends.

![A large cave chamber with lit walls. At its far end a low, dark passage leads on](./figures/cave.jpg)

*Figure 1: One chamber, and the way on is a dark hole at the far end. From inside, nobody sees how many chambers are behind it. Phong Nha cave in Vietnam. Photo: \[Tycho\] talk, http://shansov.net, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Phong_Nha-Ke_Bang_cave3.jpg). Scaled down.*

Three people go in together. Sunna leads and handles the rope. Vikram draws the map. Bjarne carries the lamps. They have to visit **every** chamber, in the dark, and forget none. How do they do it?

![The cave from the side. The entrance leads to chamber 16. Two passages lead down to 8 and 24, and so on to 16 chambers on level 5. The numbers grow from left to right](./figures/cave-map.svg)

*Figure 2: The whole cave. The numbers come from the map that Vikram draws later, from west (left) to east. The seven chambers of the western corner are the example of this page.*

**The rule** fits on a slip of paper, and it's the same in every chamber:

1. Go down the left passage and do everything that's there. Come back.
2. Go down the right passage and do everything that's there. Come back.
3. Leave the way you came.

"Everything that's there" is the same rule again, one chamber further down. At a dead end there's nothing to the left and nothing to the right, so they turn around at once.

**The rope.** Every passage is a steep drop, so they need a rope to get back up. In each chamber Sunna ties a knot at the edge and hangs a tag on it: *left done* or *left and right done*. All chambers look alike in lamplight, and the tag tells her what's still open. When they leave a chamber for good, she unties its knot.

How many knots does she need? Not 31. At any moment there's one knot for each chamber **on the way from the entrance to where they stand**. The cave has five levels, so there are never more than five.

<a id="id-02"></a>
## `ID-02` Three Jobs, One Walk
<!-- The Idea |  | Why the same walk gives three different orders -->
The club comes back three times in the year. Each time it's the same walk with the same rope. Only the **moment** at which they do something in a chamber is different, because they stand in each chamber with two passages three times: when they arrive, between left and right, and before they leave.

![Three pictures of chamber 2. Bjarne arrives and hangs up a lamp. Vikram comes back from the left and draws the chamber. Bjarne comes back from the right and takes the lamp down](./figures/three-moments.svg)

*Figure 3: Three visits to the same chamber, in spring, summer and autumn. The card says what's already done behind it.*

- **Spring: hang up the lamps.** Bjarne hangs one up **on arriving**. If he waited until the way back, they'd do all the climbing below in the dark.
- **Summer: draw the map.** Vikram draws on a long roll of paper and wants to start at its western edge. So everything to the left of a chamber has to be drawn first, then the chamber, then everything to its right. He draws **between** the two passages.
- **Autumn: take the lamps down.** Bjarne takes a lamp down **on leaving**, when both sides behind it are finished. If he took it on arriving, they'd have to come back through a dark chamber.

![The western corner with seven chambers, three times, each with the order of the work. Lamps up: 4 2 1 3 6 5 7. Map: 1 2 3 4 5 6 7. Lamps down: 1 3 2 5 7 6 4](./figures/three-orders.svg)

*Figure 4: The colored numbers say who comes first, second and so on. The chamber at the top of the corner is first in spring, in the middle in summer, and last in autumn.*

Follow the last picture with a finger. Down to 4, 2 and 1. Chamber 1 is a dead end, so its lamp comes down first. Back in 2, but the right side isn't done yet, so on to 3. Its lamp comes down. Back in 2, now both sides are done: down with the lamp of 2. The lamp of 4 is the last one.

<a id="id-03"></a>
## `ID-03` A Corridor and a Crowd
<!-- The Idea |  | What the shape of the cave decides: the length of the rope, or the size of the crowd -->
In the next year the club finds a second cave. It has 1,000 chambers and no fork at all: behind each chamber lies exactly one more, always further down.

![Two pictures. In the first cave 5 knots of the rope are in use and 25 are in the bag. In the corridor all 30 are in use at chamber 30, and it goes on](./figures/rope-too-short.svg)

*Figure 5: The same rope, the same rule. Not the number of chambers decides whether the rope is long enough, but the depth.*

The club's rope is long enough for 30 knots. In the cave with 31 chambers they needed five. In the corridor they stand in chamber 30, all 30 knots are in use, and 970 chambers are still ahead.

Now count the other way around. Each new level of the first cave has twice as many chambers as the one above: 1, 2, 4, 8, 16, together 31. With 20 levels it would have 1,048,575 chambers, one for every person in a city of a million, and Sunna would need just 20 knots.

What can they do about the corridor? They don't need another rule. They need a rope without a fixed end.

![Two pictures. Bjarne ties the next piece of rope on at chamber 30. At chamber 1,000 all thousand knots are in use](./figures/rope-pieces.svg)

*Figure 6: A bag full of rope pieces. The way back is still as long as the corridor, but nobody has to turn around in the middle.*

**And the crowd?** On visitors' day the whole club comes, and it goes differently. Everybody meets in the first chamber. Then half of them go down to the left and half to the right, and all wait until both chambers of level 2 are full of light. Then they go one level down again, all at the same time. Nobody walks back and forth. The club sees the cave level by level, so whoever looks for the water that's closest to the entrance finds it first.

![Left the cave with its levels in five colors. Right one bar per level: 1, 2, 4, 8 and 16 chambers](./figures/club.svg)

*Figure 7: The price of going together. On the last level the club stands in 16 of the 31 chambers at once.*

So there are two ways through a cave. Three people with a rope need as many knots as the cave is **deep**. A crowd needs as many people as the cave is **wide**, and in a cave that forks everywhere the last level is half of everything.

<a id="id-04"></a>
## `ID-04` From Chambers to Nodes
<!-- The Idea |  | The same cave inside a computer, its eight words, and where you've met it -->
A computer keeps many things that split in two again and again. In the formula (a + b) × c, the × has two sides: on the left a + b, on the right c. The + has two sides too: a and b. That's a cave with five chambers. To compute it, the computer has to know both sides before it can multiply. So it works in the order in which Bjarne takes the lamps down.

![Left a cave with five chambers, right the formula in the same shape: × at the top, + and c below it, a and b below the +. Green numbers give the order a, b, +, c, ×](./figures/formula-cave.svg)

*Figure 8: A cave and a formula of the same shape. The green numbers are the order of the lamps coming down, and also the order in which a computer can compute.*

| In the cave | In the computer | In one sentence |
|---|---|---|
| The cave | **Binary tree** | Things that each lead to at most two others, and never meet again. "Binary" means two. |
| A chamber | **Node** | One place in the tree. It holds something, such as a number or a plus sign. |
| The first chamber | **Root** | The one node to which nothing leads. The walk starts here. |
| A dead end | **Leaf** | A node that leads nowhere. |
| A passage | **Link** | A note in a node that says where the next one lies. |
| The walk | **Traversal** | A way to visit every node exactly once. |
| The rope with its knots | **Stack** | The list of nodes to which the program still has to come back. |
| The five levels | **Height** | How many nodes lie on the longest way down. It says how long the rope must be. |

Computer trees are drawn with the root at the top, like our cave, and not like the ones in the park.

- **Where the picture stops being true.** A cave has walls and distances. In a computer the next node can lie anywhere in memory, and a link is only a number that says where. Nothing keeps two links from leading to the same place either, and then it's no longer a tree. And a single processor can't be a crowd: it goes level by level alone, with a list of the chambers that are still to be visited.
- **Where you've met it.** A knockout tournament on paper: each game comes from two earlier games, and the final is the root. The folders on a computer and the boxes of a web page are trees too, only with more than two passages per chamber. When you look at how much space a folder takes, a program has gone through everything in it first, and only then written down the sum.

**In one breath**: In every chamber the rule is the same: everything on the left, back, everything on the right, back. Whether you do your work on arriving, between the two sides or on leaving makes three different orders out of one walk. The rope needs one knot per level and not one per chamber, so a million chambers can be easy and a corridor of a thousand can be too much.

How does a program write down such a cave, and what does the rule look like when a computer follows it?

# Level 2: How it works
The cave as a program. First the parts, then the walks, then two ways to store a tree without losing its shape.

**Words of this level.** A **function** is a piece of program with a name, and a **call** starts it. A function that calls itself is **recursive**. While a call waits for another one, the computer keeps its values on the **call stack**, a pile that grows with each open call. How that works is told in [Recursion](../../algorithm-paradigms/recursion/README.md). A computer's **memory** is a long row of numbered places. The number of a place is its **address**, and a place holds one **byte**, enough for one letter. A byte has 8 **bits**, each 0 or 1. A **MiB** is 1,048,576 bytes, a **GiB** 1,024 MiB. The **key** is what a node holds: here the number of the chamber.

## Reference trees
| Tree | Nodes | Height | Used for | Origin |
|---|---:|---:|---|---|
| The corner | 7, with the keys 1 to 7, root 4 | 3 | every step by hand | set |
| The cave | 31, root 16 | 5 | the programs | set |
| The corridor | 1,000 or 1,000,000 | the same number | what goes wrong | set |
| The large tree | 2²⁰ − 1 = 1,048,575 | 20 | memory and time | set |
| The formula (a + b) × c | 5 | 3 | slow motion in Level 3 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ts-05"></a>
## `TS-05` Nodes & Links
<!-- Tree Shape | What a tree is made of | The three fields of a node, and the words for who is where -->
Each chamber becomes a small record with three fields: its key, a link to the left and a link to the right. If there's no passage, the link says "none".

![Seven boxes with three fields each: key, left, right. Node 4 leads to 2 and 6, node 2 to 1 and 3, node 6 to 5 and 7. The lowest four have no links](./figures/nodes.svg)

*Figure 9: The western corner as a program holds it. To hold the whole tree, a program needs only one thing: the link to node 4.*

In Python a `class` describes such a record, `__init__` fills a new one, and `self` is the record that's being filled. `None` means that nothing is there. The corner is then one expression, and its brackets have the shape of the cave: `Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))`. The class stands at the top of the program in [TO-07](#to-07).

- **Parent and child.** 4 is the **parent** of 2 and 6, they're its **children**. The **root** has no parent, a **leaf** has no children. All other nodes are called inner nodes.
- **Subtree.** Take any node with everything below it, and it's a tree again. That's why the same rule works in every chamber, and why nearly every function on trees calls itself for the left and the right side.
- **Left and right differ.** A node with only a left child is another tree than one with only a right child.
- **The links have one direction.** From 2 you get to 1 and 3, but not back to 4. So every walk has to remember its way, unless the nodes also have a link to the parent ([DW-17](#dw-17)).
- **A tree has one link less than it has nodes** (**calc**): every node but the root is reached by exactly one link. The corner has 7 nodes and 6 links in use. There are 7 × 2 = 14 link fields, so 8 of them are none. In general n + 1 of the 2n fields are empty.

<a id="ts-06"></a>
## `TS-06` Height & Node Count
<!-- Tree Shape |  | How many nodes fit into a height, how high n nodes must be, and four words for shapes -->
How long must the rope be? That's the **height**: the number of nodes on the longest way from the root down to a leaf. The cave has height 5, a single node 1, an empty tree 0. The **depth** of a node counts the steps down from the root, so the root has depth 0, and the deepest leaf of the cave depth 4.

Many books and the dictionary of the American standards institute NIST count the height in steps and not in nodes [[1]](#r1). There a single node has height 0. This page always counts nodes, so its heights are one greater. Look which one is meant before you compare two formulas.

**From height to nodes (calc).** Each level can hold twice as many nodes as the one above. Five levels: 1 + 2 + 4 + 8 + 16 = 31 = 2⁵ − 1. In general at most **2ʰ − 1** nodes fit into height h. The last level alone holds 2ʰ⁻¹, here 16. That's one more than all levels above it together (15).

**From nodes to height (calc).** Turn it around: n nodes need at least **log₂(n + 1)** levels, rounded up. The logarithm log₂ asks how often you have to double 1 to get there.

So 31 nodes need 5 levels, 1,000 nodes need 10 (2¹⁰ − 1 = 1,023), and 1,048,575 nodes need 20. At most, n nodes make n levels: the corridor. Between the best and the worst tree of a million nodes lies a factor of 50,000 in the length of the rope. Which one you get isn't a detail.

![Five small trees with a table below. The first with 7 nodes on 3 levels is perfect, complete, full and balanced. The second with 6 nodes is complete and balanced. The third with 4 levels is only full. The fourth is only balanced. The corridor is none of them](./figures/shapes.svg)

*Figure 10: Four words that are often mixed up. Only the first tree is all of them.*

| Word | Means | Why you'd want it |
|---|---|---|
| **Perfect** [[2]](#r2) | every level is full: 2ʰ − 1 nodes | easy to count with |
| **Complete** [[3]](#r3) | every level is full except perhaps the last, which is filled from the left | fits into an array without gaps ([ST-11](#st-11)) |
| **Full** [[4]](#r4) | every node has 0 or 2 children, never 1 | formulas in which every sign has two sides |
| **Balanced** | at every node, the heights of the left and the right side differ by at most 1 | the height stays near log₂ n also when nodes come and go |

"Balanced" has several meanings. Some authors use it for every tree whose height stays within a fixed factor of log₂ n. This page uses the strict one of the table.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)

<a id="to-07"></a>
## `TO-07` Pre-Order, In-Order & Post-Order
<!-- Traversal Orders | One walk, several orders | One line in three places, and the job that needs each of them -->
Bjarne on arriving, Vikram in between, Bjarne on leaving. In the program these are three places for the same line of code.

![A dashed line runs around the seven nodes. Each node has an orange point on its left, a blue one below it and a green one on its right](./figures/around.svg)

*Figure 11: Follow the dashed line from the left. It touches each node three times. Read only the orange points and you get pre-order, only the blue ones in-order, only the green ones post-order.*

```python
# The western corner of the cave: seven chambers, one walk, three moments. python3 step1.py
class Node:
    def __init__(self, key, left=None, right=None):
        self.key, self.left, self.right = key, left, right

def corner():
    return Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))

def walk(node, before, between, after):
    if node is None:                             # no passage here
        return
    before(node.key)                             # on arriving
    walk(node.left, before, between, after)
    between(node.key)                            # the left side is done
    walk(node.right, before, between, after)
    after(node.key)                              # both sides are done

if __name__ == "__main__":
    lamps_up, chart, lamps_down = [], [], []
    walk(corner(), lamps_up.append, chart.append, lamps_down.append)
    print("before,  lamps up:  ", *lamps_up)
    print("between, map:       ", *chart)
    print("after,   lamps down:", *lamps_down)
```

```text
$ python3 step1.py
before,  lamps up:   4 2 1 3 6 5 7
between, map:        1 2 3 4 5 6 7
after,   lamps down: 1 3 2 5 7 6 4
```

`before`, `between` and `after` are functions too. The caller hands them over like any other value, and `walk` calls each one at its moment. Here all three just put the key at the end of a list. A real program usually needs only one of them.

| Order | Name | Its rule | The job that needs it |
|---|---|---|---|
| before | **pre-order** | a node comes before everything below it | whatever the children need from the parent: copy a tree (the new parent has to exist before a child can be attached), print an outline, hand a width down |
| between | **in-order** | everything on the left, the node, everything on the right | whatever goes from left to right: write a formula as people read it, list a search tree in sorted order |
| after | **post-order** | a node comes after everything below it | whatever the parent needs from the children: compute a formula, add up folder sizes, free the memory of a tree |

- **In-order isn't sorted by itself.** Our corner comes out as 1 to 7 because Vikram numbered it that way. A tree in which every key on the left is smaller and every key on the right is greater is a search tree. With other keys, in-order gives them just as they stand, from left to right.
- **The wrong order is quiet.** If a program adds up folders in pre-order, it doesn't crash. It prints sums that are too small ([BY-23](#by-23)).
- **In-order needs exactly two sides.** With three children there's no single middle. Before and after work for any number of children.
- **The cost (calc).** The function is called once per node and once per empty link: 7 + 8 = 15 calls for the corner, 2n + 1 in general. An order doesn't change that. The time grows with the number of nodes, the open calls with the height.

<a id="to-08"></a>
## `TO-08` Level-Order
<!-- Traversal Orders |  | How one worker visits a tree level by level, and what the list costs -->
A processor can't split up like the club. It does the same alone with a list of chambers that are still to be visited. New ones are written at the end, and the next one is always taken from the front. Such a list is a **queue**, like the one at a checkout. Python's `deque` is a list with two ends, and `popleft` takes from the front.

```python
def levels(root):
    waiting = deque([root] if root else [])      # new ones go to the end, the next one comes from the front
    order, most = [], len(waiting)
    while waiting:
        node = waiting.popleft()
        order.append(node.key)
        waiting.extend(child for child in (node.left, node.right) if child)
        most = max(most, len(waiting))
    return order, most
```

| Step | Taken from the front | Written at the end | The list afterwards |
|---:|---:|---|---|
| 1 | 4 | 2, 6 | 2, 6 |
| 2 | 2 | 1, 3 | 6, 1, 3 |
| 3 | 6 | 5, 7 | 1, 3, 5, 7 |
| 4 to 7 | 1, 3, 5, 7 | nothing | empty at the end |

```text
$ python3 step3.py
4 2 6 1 3 5 7
16 8 24 4 12 20 28 2 6 10 14 18 22 26 30 1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31
on the list at once: 16 of 31
```

The first line is the corner, the second the whole cave. The last line is the crowd of Level 1: 16 of 31 nodes stand on the list at once.

- **The job that needs it: whatever is closest.** The first leaf that this walk finds is one of the leaves nearest to the root, and it can stop there. The three others may first go down to the deepest corner. The same idea on roads and networks is called [Breadth-First Search (BFS)](../../graph-algorithms/breadth-first-search/README.md).
- **The price, large tree (calc).** When the last node of level 19 is taken off, the whole level 20 stands on the list: 2¹⁹ = 524,288 entries. With 8 bytes per link that's 4 MiB. A walk with a rope needs 20 knots. In a corridor it's the other way around: the list never has more than one entry, and the rope has a million knots.
- **It can be a little more than the widest level.** While one level is being taken off, the next one is already written down. Take `1 2 3 . . 4 . . 5 . .`, written as in [ST-12](#st-12): no level has more than two nodes, but after node 2 the list holds 5, 3 and 4.

<a id="to-09"></a>
## `TO-09` Your Own Stack
<!-- Traversal Orders |  | The same walk without recursion, for trees that nobody promised to be shallow -->
The rope of the recursive walk is the call stack, and its length is fixed. Python stops at about 1,000 open calls, with an error called `RecursionError`. So for a corridor a program brings its own rope: an ordinary list that grows as long as there's memory. Each entry is a knot with its tag: which node, and what's already done there.

```python
def walk(root, before, between, after):
    rope = [[root, 0]] if root else []           # a knot: which chamber, and what is done there
    most = len(rope)
    while rope:
        knot = rope[-1]
        node, done = knot
        knot[1] += 1
        if done == 0:
            before(node.key)
            way = node.left
        elif done == 1:
            between(node.key)
            way = node.right
        else:
            after(node.key)
            rope.pop()
            way = None
        if way:
            rope.append([way, 0])
            most = max(most, len(rope))
    return most                                  # the most knots at any moment
```

```text
$ python3 step2.py
knots in the corner:   3
before 4 2 1 3 6 5 7 | between 1 2 3 4 5 6 7 | after 1 3 2 5 7 6 4
knots in the cave:     5 for 31 chambers
knots in the corridor: 1000 for 1000 chambers
```

- **0, 1, 2 are the tags**: nothing done, left done, both done. It's the same information that the computer keeps for an open call, where it's the place in the program at which the call has to go on.
- **5 knots for 31 nodes, 1,000 for the corridor.** Our own stack isn't shorter than the call stack. It lies in another place, one that can grow.
- **Pre-order alone is simpler**: take a node from the end of the list, do your work, and put its right child and then its left child there, if they exist. Nobody has to come back to a node, so there are no tags. Only the children that still wait are on the list: in a corridor that's one.
- **When it loses**: for a tree whose height you know to be small, recursion is half as long and easier to read. Bring your own stack if somebody else decides the shape.

<a id="to-10"></a>
## `TO-10` Choosing a Walk
<!-- Traversal Orders |  | From the question that a program asks to the order that answers it -->
Ask first: **who needs an answer from whom?** That gives the order, by the table in [TO-07](#to-07), or level-order if you only look for the nearest node. Then ask who decides the height. If you do and it's small, use recursion. If somebody else does, bring your own stack, and set a limit.

What each walk must keep in mind while it runs:

| Walk | Must keep in mind | Perfect tree, 1,048,575 nodes | Corridor of the same size |
|---|---|---:|---:|
| Pre-, in-, post-order, with recursion or tags | the way back to the root | 20 | 1,048,575 |
| Level-order | the nodes that wait, from one level or two neighboring ones | 524,288 | 1 |
| In-order with threads: the way back is noted in empty links of the tree itself ([DW-17](#dw-17)) | nothing outside the tree | 0 | 0 |

(**calc**, in entries.) One job can need two orders. To place the boxes of a page, a browser collects heights in post-order and hands out positions in pre-order ([UD-19](#ud-19)).

<a id="st-11"></a>
## `ST-11` Tree in an Array
<!-- Storing Trees | Without links, and as text | How a tree works without a single link, and which shapes pay for it -->
Number the chambers of the cave level by level, and you can throw the links away. An **array** is a row of numbered places in memory, and here the place itself says who belongs to whom.

![Left the corner with its seven keys in the places 0 to 6 of an array. Right a corridor of three nodes to the right, in the places 0, 2 and 6, with four empty places](./figures/array.svg)

*Figure 12: The blue numbers are places. The left tree fills its array. The right one has three nodes and needs seven places.*

| Question | Rule, places from 0 | For the node in place 2 (key 6) |
|---|---|---|
| Left child | 2 × i + 1 | place 5, key 5 |
| Right child | 2 × i + 2 | place 6, key 7 |
| Parent | (i − 1) / 2, rounded down | place 0, key 4 |

- **It saves two links per node.** With a key of 8 bytes that's 8 instead of 24 bytes. You also get the way up for free.
- **It needs a complete tree.** Every hole costs a place. A corridor to the right with 31 nodes needs 2³¹ − 1 = 2,147,483,647 places (**calc**). With 8 bytes each that's 16 GiB for 31 keys.
- **Moving a subtree means moving all its keys**, because their places change. With links you change one field.

So arrays are for trees whose shape the program chooses itself, such as the [heap](../heaps-priority-queues/README.md), a complete tree that always has its smallest (or always its greatest) key on top. Links are for trees whose shape comes from the data.

<a id="st-12"></a>
## `ST-12` Writing a Tree Down
<!-- Storing Trees |  | One line of text that keeps the shape, and why two lists can replace the dots -->
A link is an address in the memory of one running program. In a file or on another computer it means nothing. So a tree that travels is written as a list, and the reader builds new links.

The keys alone aren't enough: `4 2 1 3 6 5 7` in pre-order could come from many trees. Write a dot for each missing passage, and there's only one:

```text
$ python3 step5.py
4 2 1 . . 3 . . 6 5 . . 7 . .
read back and written again, the same: True
from two walks, the same:              True
'4 2': text ends too early, open places: 3
'. 4': text goes on after the end of the tree: '4'
'': text ends too early, open places: 1
```

`write` and `read` need one pass each. The program is in [BY-22](#by-22). It gives the keys back as text, `"4"` and not 4, so a program that calculates with them has to turn them into numbers again.

- **By hand**: `4 2 1 . . 3 . .` says: 4, on its left 2, on its left 1, which has nothing left and nothing right. So the next word belongs to the open place before that: 3 is to the right of 2.
- **Seven keys and eight dots.** That's the n + 1 empty links of [TS-05](#ts-05). A program that reads the text knows that it's complete when no place is open, and it refuses text that ends too early or goes on afterwards.
- **For the shape alone, one bit per word is enough**: 1 for a node, 0 for a dot. That's 2n + 1 bits, 15 for the corner. With two links of 8 bytes it's 128 bits per node. How few could it be? Count the shapes. Two nodes can form 2 trees, three nodes 5, four 14, and ten nodes 16,796. These are the Catalan numbers [[5]](#r5). With 14 bits you can write only 2¹⁴ = 16,384 different patterns, too few to give each of the 16,796 shapes its own. So ten nodes need at least 15 bits, and the simple way takes 21.

**From two walks.** You can also leave the dots away and send two lists: pre-order and in-order. The first one says who's the root, the second one who's on its left and on its right.

| Step | Pre-order says | In-order `1 2 3 4 5 6 7` says |
|---:|---|---|
| 1 | the first is 4: root | left of 4 are 1 2 3, right of it 5 6 7 |
| 2 | the next is 2: root of 1 2 3 | left of 2 is 1, right of it 3 |
| 3 | 1, then 3: single nodes | nothing left or right |
| 4 | the next is 6: root of 5 6 7 | left of 6 is 5, right of it 7 |

- **In-order plus post-order works too**: read post-order from its end. There the root is last.
- **Pre-order plus post-order isn't enough.** Take a root 1 with a single child 2. Pre-order says `1 2`, post-order `2 1`, and both say the same whether 2 is on the left or on the right. Only for full trees is there exactly one answer (exercise 3).
- **It needs different keys.** With two equal keys nobody knows which of them divides the list.

You can now build a tree, walk it in four orders and send it to somebody. But where do the nodes really lie, what does each step cost, and what happens on a day when the tree is a corridor?

# Level 3: Under the hood
One formula with five nodes in slow motion. Then the large tree: its bytes, its way through the memory, its rope, and what happens when the rope ends.

## Reference: machines and nodes
| Name | Value | Origin |
|---|---|---|
| REF-M, for calculated times | a server core with 3.7 billion steps (**cycles**) per second, 0.27 ns each. Nearest memory (**L1 cache**) 4 cycles, main memory (**DRAM**) 100 ns | set, typ |
| LAB-MAC, for measured ones | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. L2 cache 12 MiB, clang 21 `-O2`, Java 26.0.1, Node.js 26.14.0, Python 3.15.3 | the computer used |
| Node in C | key 8 bytes, two links of 8 bytes: 24 bytes | set |
| Large tree in C | 1,048,575 × 24 bytes = 24 MiB | calc |
| Stack of the first thread on LAB-MAC | 8,176 KiB | `ulimit -s` |

**Words of this level.** A **nanosecond** (ns) is a billionth of a second. A **cache** is a small, fast memory in the processor that keeps what was used last, and a **cache miss** is a look that has to go to main memory. **Hexadecimal** numbers start with `0x` and use sixteen digits, 0 to 9 and a to f, two per byte. A **frame** is what one open call occupies on the call stack: a knot.

<a id="sm-13"></a>
## `SM-13` (a + b) × c in Slow Motion
<!-- Slow Motion | One walk with times | Nine moments, the rope at each of them, and three orders at once -->
Five chambers: × is the entrance, + lies on its left with a and b below, c on its right. The club goes through once and does all three jobs on the same trip. Watch the rope: it never has more than three knots.

![Slow motion in 9 steps. On the left the tree of the formula, on the right the rope and three lists. The walk arrives at ×, + and a, comes back to +, visits b, leaves +, comes back to ×, visits c and leaves ×](./figures/slow-motion.svg)

*Figure 13: Going down is slow, coming back is fast. The times are computed by moments.py for REF-M, with the five nodes far apart in main memory at the start.*

```text
$ python3 moments.py
step  done at  chamber  moment                 rope
  1     100 ns  ×        before                 ×
  2     200 ns  +        before                 × +
  3     300 ns  a        before, between, after  × + a
  4     302 ns  +        between                × +
  5     402 ns  b        before, between, after  × + b
  6     404 ns  +        after                  × +
  7     406 ns  ×        between                ×
  8     506 ns  c        before, between, after  × c
  9     509 ns  ×        after                  ×
before:   × + a b c
between:  a + b × c
after:    a b + c ×
after-order on a calculator, a = 2, b = 3, c = 4
  key a  stack 2
  key b  stack 2 3
  key +  stack 5
  key c  stack 5 4
  key ×  stack 20
```

- **The time is in the arrivals (calc).** Each first visit has to fetch the node from main memory: 5 × 100 ns. On the way back, node and rope entry are still in the L1 cache: 2 looks × 4 cycles = 8 cycles = 2.2 ns, four times. Together 509 ns, and 98 % of it are the five arrivals. This is the slowest case: each node lies somewhere else, as in a tree that grew over months. Nodes that lie side by side arrive together ([MN-14](#mn-14)), and a real processor starts some fetches early ([MN-15](#mn-15)).
- **In-order loses the brackets.** The list says a + b × c. With 2, 3 and 4 that's 2 + 12 = 14 and not 20. A program that prints a formula in-order has to add brackets wherever a + stands below a ×.
- **Post-order needs no brackets.** a b + c × can only mean one thing. Whoever computes it needs a pile of numbers and one rule: a number goes on the pile, and a sign takes the two upper ones and puts back the result. The last lines of the output show it.

![A black pocket calculator from 1972 with a red display. In the middle a wide blue key says ENTER, and there is no key with an equals sign](./figures/hp-35.jpg)

*Figure 14: A machine that's fed in post-order. The HP-35 has a wide ENTER key and no "=" key. You type 2 ENTER 3 + 4 ×. Photo: Seth Morabito, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:HP_35_Calculator.jpg). Scaled down.*

The HP-35 leaves the tree walk to its user. You start at the innermost brackets, as Bjarne does in autumn. Its pile holds four numbers [[6]](#r6): it's a rope with a fixed end, and a formula that needs a fifth waiting number has to be typed in another order.

Sources: [[6]](#r6). Arithmetic: [moments.py](moments.py)

<a id="mn-14"></a>
## `MN-14` A Node in Memory
<!-- Memory | What a node costs and where it lies | Its bytes in C, and the same node in four languages -->
In the cave the next chamber is behind the wall. In memory it's wherever the link points. Here are the seven nodes of the corner, byte by byte, from a C program that built them in pre-order, one behind the other:

```text
$ python3 node.py
address        key                      left                     right
0x8000000000   04 00 00 00 00 00 00 00  18 00 00 00 80 00 00 00  60 00 00 00 80 00 00 00
0x8000000018   02 00 00 00 00 00 00 00  30 00 00 00 80 00 00 00  48 00 00 00 80 00 00 00
0x8000000030   01 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
0x8000000048   03 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
0x8000000060   06 00 00 00 00 00 00 00  78 00 00 00 80 00 00 00  90 00 00 00 80 00 00 00
0x8000000078   05 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
0x8000000090   07 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00
the same tree as an array, no addresses: 4 2 6 1 3 5 7
seven nodes 168 bytes, array 56 bytes
malloc(24) hands out 32 bytes
```

![24 bytes in three groups: the key 4, the address of the left child, the address of the right child. An arrow leads from the left link to the next node](./figures/node-bytes.svg)

*Figure 15: The first two lines of the output. The bytes of a number stand in reverse order, the smallest first, so `18 00 00 00 80 00 00 00` is the address 0x8000000018.*

- **Read a link**: node 4 lies at `0x8000000000`. Its left link is `0x8000000018`, which is 0x18 = 24 bytes further on, and there lies node 2. Its right link ends in `60`, which is 96 = 4 × 24 bytes further on: node 6 is the fifth node in memory, behind the whole left side.
- **Neighbors arrive together.** Memory comes in blocks, called **cache lines**: 64 bytes on REF-M, 128 on LAB-MAC. Our seven nodes take 168 bytes, so three lines of 64 bytes hold them all. Whoever fetches node 4 already has node 2.
- **"None" is eight zero bytes.** In these seven nodes, 8 of the 14 links are zero: 64 of 168 bytes say only that there's nothing.
- **A smaller key saves nothing.** With a key of 4 bytes the node still has 24, because an address has to start at a multiple of 8. The compiler fills the gap with 4 empty bytes, called **padding**.
- **Numbers instead of addresses do.** If all nodes lie in one array, a link can be a place number of 4 bytes: 8 + 4 + 4 = 16 bytes per node, and enough for 4 billion nodes. Such a tree can also be written to a file as it is, because a place number is true everywhere.

Other languages add their own fields to each object:

```text
$ python3 sizes.py
bytes per node, key and two links      bytes   1,048,575 nodes
C, nodes side by side in a block          24         24 MiB
Java 26, compact headers                  24         24 MiB
C, one malloc per node                    32         32 MiB
Java 26, default                          32         32 MiB
Node.js 26                                48         48 MiB
Python 3.15, __slots__                    56         56 MiB
Python 3.15, plain class                  96         96 MiB
```

| Language | Sum (**calc**) |
|---|---|
| C with `malloc` | 24, rounded up by the memory manager of macOS to a multiple of 16: 32 |
| Java 26 | header 12 + key 8 + two short links of 4 = 28, rounded up to a multiple of 8: 32. With compact headers 8 + 8 + 8 = 24 [[7]](#r7). They have to be switched on in Java 25 and 26 and are the default from 27 on [[8]](#r8)[[9]](#r9) |
| Node.js 26 | measured, not worked out: our three fields and what the engine adds take 48 together |
| Python 3.15 with `__slots__` | 16 for the garbage collector [[10]](#r10) + 16 for reference count and type + 3 × 8 = 56 |

A plain Python class needs 40 bytes more per node, because its objects can get new fields at any time. The numbers that serve as keys are extra in Python: they're objects of their own.

Sources: [[7]](#r7)[[8]](#r8)[[9]](#r9)[[10]](#r10). Programs: [node.c](node.c), [sizes.py](sizes.py)

<a id="mn-15"></a>
## `MN-15` Layout & Walking Time
<!-- Memory |  | How much time the place of the nodes costs when nothing else changes -->
Imagine that the next chamber isn't next door but in another country. The rule stays the same, only the way gets longer. That's the difference between a tree whose nodes were created one after another in an orderly way and one that grew over months.

![Two curves of the time per node against the size of the tree. Laid out in pre-order the line stays flat. Shuffled it leaves it near the size of the L2 cache and rises](./figures/memory-order.svg)

*Figure 16: The same tree and the same in-order walk. Only the places of the nodes differ. Measured by bench.c on LAB-MAC, fastest of 16 or more rounds in which the layouts take turns.*

```text
$ python3 bench.py
   nodes      size      pre-order   in-order  by levels  shuffled   ns per node, calls, fastest round
    1023    0.02 MiB        2.9          2.9        2.9       2.9
    4095    0.09 MiB        2.9          3.0        2.9       3.0
   16383    0.37 MiB        2.9          3.0        2.9       3.2
   65535    1.50 MiB        3.0          3.0        2.9       3.3
  262143    6.00 MiB        3.0          3.0        3.0       5.3
 1048575   24.00 MiB        3.0          3.2        3.0      13.2
 4194303   96.00 MiB        3.0          3.2        3.0      19.6
1048575 nodes     pre-order   shuffled   ns per node
calls                 3.0       12.5
own rope              2.7       25.4
threads               4.4       21.1
corridor              1.7      128.7   (4194303 nodes, one way ahead)
```

- **What was compared.** The same in-order walk through a perfect tree with 24 bytes per node. The columns say how its nodes lie in memory: in pre-order, in in-order, level by level, or shuffled. Every walk had to give the same check number.
- **Any orderly layout does.** The three orderly columns differ very little. The in-order layout, which matches the walk exactly, gains nothing. In each of them the next nodes are mostly neighbors: a line of 128 bytes brings five, and the processor can fetch the following lines ahead.
- **Shuffled, the fetching ahead ends.** At 96 MiB a node costs 19.6 ns instead of 3.0 ns. The gap opens slowly: up to 1.5 MiB it's small, and at 6 MiB, half of the L2 cache, it's 5.3 against 3.0 ns.
- **Why isn't it 100 ns and more?** The control run is the last line: a shuffled **corridor** costs 128.7 ns per node. There each address stands in the node before, so the processor has to wait for every single one. A tree that forks has other nodes whose addresses are already known, and the processor can fetch them while it waits.
- **Calls, own rope or threads?** In the pre-order layout, calls and own rope lie close together, with our own rope level or a little ahead. The threads take longer because of their extra steps. Shuffled, the walk with calls was the fastest in every one of our runs, and our own rope took about twice as long. Why it's slower there isn't explained by this measurement.
- **How exact is it?** The shuffled tree of 24 MiB stands in both tables, once with 13.2 and once with 12.5 ns. These are two shufflings. The clock of the fast cores stood at 2.45 GHz before and after this run, but other programs were at work. In an earlier run, on a busier computer, single values were up to 1.6 times as high. So read the shuffled column as an order of magnitude, and don't build on differences of a nanosecond between the orderly ones.

**What follows.** If a tree is built once and read often, build it in one go, node after node, or copy it once in any of the orders. If it changes all the time, larger nodes with many keys side by side help more: that's the idea of [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md).

<a id="dw-16"></a>
## `DW-16` How Long the Rope Must Be
<!-- Deep Walks | When the tree is a corridor | The height of four kinds of trees, and the limits of real programs -->
"The tree has a million nodes" says nothing about the rope. The cave of 20 levels needs 20 knots, the corridor a million. What lies between them, if nobody takes care of the shape?

![Four curves on two logarithmic axes. The corridor needs as many levels as nodes, a tree of any shape 1,072 levels for 100,000 nodes, random keys 40, a perfect tree 17. A horizontal line marks Python's limit of 1,000](./figures/knots.svg)

*Figure 17: Levels against nodes. Averages of 2 to 400 random trees, computed by knots.py. The last point of "any shape" comes from the formula.*

- **Random keys**: a search tree without balancing whose keys arrive in random order. With a million nodes it gets 48 levels, 2.4 times as many as a perfect one. In theory the height approaches 4.31 × ln n [[11]](#r11), but slowly: for a million that would be 60 levels (**calc**).
- **Any shape**: every possible shape is equally likely. The average height grows with the square root, 2 × √(π × n) [[12]](#r12). 100,000 such nodes are already too deep for Python's 1,000 calls.
- **Corridor**: keys that arrive sorted, a long sum, a chain of replies. It isn't a rare accident. Sorted input is the most ordinary input there is.

**By hand (calc)**: a call takes 32 bytes of stack in the C++ program of [DW-18](#dw-18). The perfect tree needs 20 × 32 = 640 bytes. The corridor of a million needs 32 MB, four times what the first thread has here.

**What real programs do about it.** The version control program Git walks its folder trees with recursion. In 2023 one of its developers measured where that ends: `git archive` ran out of stack on their Linux system at a tree depth of 13,772 [[13]](#r13). Since then Git counts the levels and stops with an ordinary error. The limit began at 4,096. The tests crashed on Windows, 3,072 was still too much there, and 2,048 became the default [[14]](#r14), 512 when Git is built with Microsoft's compiler [[15]](#r15). Chrome's HTML parser has a greatest depth too. Beyond it, a new element is attached beside its parent and not below it [[16]](#r16).

Sources: [[11]](#r11)[[12]](#r12)[[13]](#r13)[[14]](#r14)[[15]](#r15)[[16]](#r16). Program: [knots.py](knots.py)

<a id="dw-17"></a>
## `DW-17` Walks Without a Stack
<!-- Deep Walks |  | Threads in the empty links, links to the parent, and what a paused walk has to keep -->
At the dead ends there are passages that lead nowhere. What if they held a thread that leads back to where the walk goes on? Then nobody needs a rope. Joseph Morris published this walk in 1979 [[17]](#r17).

![Four pictures of the corner. A thread leads from 3 to 4, then a second one from 1 to 2. After chamber 1 the way goes back on the thread to 2, and it's taken away. After 3 the other thread leads to 4](./figures/threads.svg)

*Figure 18: Before Sunna goes down to the left, she walks to the last chamber on that side and lays a thread back. It lies in a right link that was empty anyway.*

```python
def west_to_east(node, visit):
    laid = 0
    while node:
        if node.left is None:                    # nothing on the left: this one is next
            visit(node.key)
            node = node.right                    # a passage down, or a thread back up
            continue
        last = node.left                         # the last chamber of the left side
        while last.right and last.right is not node:
            last = last.right
        if last.right is None:                   # first time here: lay the thread, go down
            last.right = node
            laid += 1
            node = node.left
        else:                                    # we came back on the thread: take it away
            last.right = None
            visit(node.key)
            node = node.right
    return laid
```

- **Each chamber with a left side gets one thread**, and it's found again on the second visit: that's how the program knows that the left side is done. In the cave that's 15 threads, one for each inner node.
- **It costs extra steps, not extra memory.** The way to the last chamber of a left side leads over right links only. Each right link belongs to at most one such way and is walked at most twice for it, so the total stays proportional to n. With the nodes laid out in pre-order, the measured price was 4.4 ns instead of 3.0 ns per node.
- **It changes the tree while it reads.** Nobody else may read at the same time. And whoever stops in the middle, because they've found what they were looking for or because `visit` raised an error, leaves threads behind: circles in which the next walk may run forever. So lead every walk to its end.
- **Threads that stay** are older. Perlis and Thornton described them for lists in 1960 [[18]](#r18). Then each link needs a mark that says whether it's a passage or a thread.

**A link to the parent** is the ordinary answer in libraries. It costs one more link per node, and the next node in order can be found from any node, without a rope:

1. Is there a right side? Go right once, then left as far as possible.
2. If not, go up until you come from a left side. That parent is next.

Java's `TreeMap` does it in its method `successor` [[19]](#r19), and `std::map` of the GNU C++ library in the same way [[20]](#r20). A single step can go through the whole height. But a complete walk uses each link once down and once up, so 2 × (n − 1) steps in all, less than two per node.

**A walk that pauses.** A loop such as `for key in tree` asks for one key at a time. Between two questions the walk must keep its place: one node with parent links, or the whole rope without them. If somebody changes the tree in between, that place may be gone. A recursive function can't pause unless the language helps, as Python does with `yield`.

Sources: [[17]](#r17)[[18]](#r18)[[19]](#r19)[[20]](#r20)

<a id="dw-18"></a>
## `DW-18` Freeing a Deep Tree
<!-- Deep Walks |  | Why a program can die while it cleans up, with no recursion in its source code -->
Taking down the lamps is a walk as well, and it needs the rope. Some languages do it on their own as soon as the last link to a node disappears: C++ and Rust because each node has one owner, Python because it counts the links. The node is freed, and before that its children. It's a post-order walk that nobody wrote down, on the call stack.

`struct Node { long key; std::unique_ptr<Node> left, right; };` is all it takes in C++. There's no recursive function to be seen. Let a corridor of such nodes go:

```text
$ python3 drop.py
stack 8,176 KiB
destructors: a corridor of about 261,400 nodes is freed, a longer one ends with signal 11
bytes of stack per level: 32
turning, 4,000,000 nodes: 4000000 nodes freed
```

- **By hand (calc)**: one level is one open call of the destructor, and in this program it saves four registers of 8 bytes: 32 bytes. 8,176 KiB × 1,024 / 32 = 261,632 levels. Another compiler or another setting gives another number. The program ends a little before that, because `main` and the system need some room too. Signal 11 is what the system sends to a program that writes past the end of its stack.
- **The crash comes at the end.** All the work is done, the result may even have been printed, and the program dies while it cleans up.

**The cure in C++** frees the nodes in a loop. As long as there's something on the left, the tree is turned. The left child becomes the top. What hung on its right moves to the left side of the old top, and the old top hangs on the right of the new one. When there's nothing on the left, the top node can go.

![The corner in three pictures. First 4 is on top. After one turn 2 is on top, 4 on its right, and 3 has moved to the left of 4. After another turn 1 is on top with nothing on its left, and is freed](./figures/turn.svg)

*Figure 19: Two turns, and the first node can go. No node is lost, and nobody needs a rope. The function is `cut_down` in drop.cpp.*

Each turn puts one more node on the way to the right, and there it stays until it's freed. So there are at most n turns, and no memory is needed for a rope. The last line of the output shows 4,000,000 levels. (It destroys the shape, which nobody needs any more.)

| Language | What happens to a deep tree |
|---|---|
| C++ | the destructors call each other. The reference for `unique_ptr` shows a loop for long lists for this reason [[21]](#r21) |
| Rust | the same: a well-known tutorial on lists writes its own `drop` with a loop [[22]](#r22) |
| Java, Go, JavaScript | there's no chain of destructors: a garbage collector frees whatever nothing leads to any more |
| Python 3.15 | when the stack is nearly used up, objects are put on a list and freed later [[23]](#r23) |

Sources: [[21]](#r21)[[22]](#r22)[[23]](#r23). Program: [drop.cpp](drop.cpp)

<a id="ud-19"></a>
## `UD-19` Heights Up, Positions Down
<!-- Trees at Work | Real programs that need two orders | How a browser and du decide who comes first -->
How high is an article on a web page? As high as its picture and its text together. Where does the text begin? Below the picture, inside the article. The first question needs the children, the second one the parent. So one walk isn't enough.

![A page with header and article, the article with picture and text. Left, heights go up: 200 and 300 make 500, with the header 540. In the middle, positions go down: 0, 40, 40, 240. Right, the finished page](./figures/layout.svg)

*Figure 20: Two walks over the same five boxes. The heights of picture and text are set for this example.*

- **First the width goes down.** A text gets higher when it's narrower. So the parent hands the available width to its children in pre-order. Then the heights come back in post-order. Both fit into one trip: hand down on arriving, add up on leaving.
- **Then the positions go down**: article at 0 + 40, text at 40 + 200 = 240.
- **More than two children.** The boxes of a page can have hundreds. Two links are still enough: *first child* and *next one beside it*. With that, every tree with any number of children becomes a binary tree. Two traps. A long row of siblings becomes a corridor to the right, so go along the siblings with a loop and use calls only for the way down. And one order changes its name: pre-order stays pre-order, but "children before their parent" in the real tree is **in-order** in the tree with two links, because the children lie on the left and the siblings on the right.

**`du` adds up folders.** The Unix command prints how much space each folder takes. Its source says it in one sentence: "Process a directory only after all entries in that directory have been processed." [[24]](#r24) It doesn't keep a sum for every folder. It keeps an array with one entry per **level**, because at any moment only the folders on the way down have an unfinished sum. When the walk comes back up one level, the lower entry is added to the one above. These are the knots of the rope, each with a number on its tag.

Sources: [[24]](#r24)[[25]](#r25)

<a id="rc-20"></a>
## `RC-20` TypeScript, December 2019
<!-- Real Cases | Two trees that were too much | 1,500 numbers in a sum, and the editor's helper gives up -->
**What people saw.** TypeScript's compiler also runs behind code editors, where it helps with JavaScript. On December 11, 2019 Mine Starks opened a report. A user of Visual Studio (VS) had got the error "Maximum call stack size exceeded", in TypeScript 3.7. About the numbers that the program sends home the report says: "It's a high hitter in VS." A week later a maintainer added a recipe: write the numbers 0 to 1,499 into a file with a + between them, and compile it [[26]](#r26).

![The syntax tree of 0 + 1 + 2 up to 1499. The last plus sign is the root, and each one has the plus sign before it on its left](./figures/sum-corridor.svg)

*Figure 21: The compiler turns a sum into a binary tree, and a + b + c means (a + b) + c. So the first numbers lie at the very bottom. No line of the file looks deep.*

**What happened inside.** A compiler turns the text into a tree and walks it several times. One of these walks connects each name with its place, and it did that with recursion. A sum of 1,500 numbers is a corridor of 1,499 plus signs. The list of open calls in the report shows the same seven functions again and again: seven calls per plus sign. A maintainer guessed that about 12,000 calls fit on the stack, and saw that the limit was near 1,500 levels in reality [[26]](#r26). That fits: 12,000 / 7 = 1,714, a little more than the truth (**calc**).

**Who writes such sums?** The discussion below the report names a test file of the map library OpenLayers. It puts one very long text together from pieces, line by line, with a + at each end.

**What was changed.** The first wish was an ordinary error message. But whoever wants to measure the depth needs a walk that survives it, and then the walk can just as well do the work. The change was merged on January 25, 2020 [[27]](#r27). In the first walk no call waits for the next one any longer. In the walk that checks types, a run of plus signs takes one frame. The walk that writes the output was only cured under certain conditions, and the author called them "quite limiting".

**What to take along**: a limit of "1,000 levels" sounds generous until somebody counts plus signs. Rule: [TO-09](#to-09), an own stack where others choose the shape. In the language of the cave: the rope ended a little before chamber 1,500, and the cure was a rope that grows.

<a id="rc-21"></a>
## `RC-21` Chrome's Layout before Version 93
<!-- Real Cases |  | How every box asked its child twice, and a tree of calls grew out of a chain -->
**What people saw.** As web pages became more complex, some of them took very long to lay out. The Chrome team describes it in its report on the new layout program LayoutNG [[25]](#r25). When a small change makes the layout take 50 to 100 ms, it says, this kind of bug is the likely reason.

**What happened inside.** The older kind of boxes looks at each child once. The newer kinds, *flex* and *grid*, look twice: first they **measure** what the child would like, then they give it its final size. Each look is a complete layout of the child. If the child is such a box too, it also asks twice. That's 2 looks for the child, 4 for the grandchild, 8 for the next one: the report writes 2ⁿ for depth n. That's the case in which nothing is remembered.

![Three curves on a logarithmic axis. With two passes 20 boxes inside each other need a million layouts, with one pass 20, with two remembered passes 39](./figures/twice.svg)

*Figure 22: Boxes laid out, against the depth. Computed by twice.py, a model without the caches that Chrome had. With both answers remembered, 20 boxes need 39 layouts.*

**By hand (calc)**: 20 boxes make 2²⁰ − 1 = 1,048,575 layouts. It's the number of our large tree, and that's no accident: the page is a corridor of 20, and its **calls** are a perfect binary tree of 20 levels. The rope stays short. What runs out is the time.

**What was changed.** At first there were special caches for flex and grid. They helped, but the team had to fight with boxes that kept an old layout, or were computed too often. In LayoutNG the input and output of each layout are objects of their own, and the results of both passes are kept. That brings the work back to a number proportional to the boxes. Grid moved to the new program in Chrome 93 [[25]](#r25).

**What to take along**: count how often a node visits its child, not how many nodes there are. Rule: one trip per question ([TO-10](#to-10)), and an answer that's needed twice is written down. In the language of the cave: whoever goes down each passage twice, in every chamber, is at the bottom of level 20 half a million times.

# Build your own
The cave in five small programs. You need Python 3.9 or later and nothing else. Put all files into one folder, open a terminal there, and start each one with `python3` and its name.

<a id="by-22"></a>
## `BY-22` The Cave in Five Steps
<!-- Build Your Own | From one function to a tree on paper | Recursion, own rope, queue, threads, and a text that becomes a tree -->
**Step 1, one walk with three places.** The complete program stands in [TO-07](#to-07). Save it as `step1.py`.

**Step 2, your own rope.** `cave(1, 31)` builds the whole cave: the middle number is the chamber, everything smaller goes to the left, everything greater to the right. `corridor(1000)` builds the second cave from its end. Save this as `step2.py`, with the function `walk` from [TO-09](#to-09) between the two parts:

```python
# The same walk with a rope of our own instead of calls. python3 step2.py
from step1 import Node, corner

def cave(low, high):                             # a perfect tree, numbered from west to east
    if low > high:
        return None
    middle = (low + high) // 2
    return Node(middle, cave(low, middle - 1), cave(middle + 1, high))

def corridor(chambers):                          # each chamber has only a left passage
    node = None
    for key in range(chambers, 0, -1):
        node = Node(key, node)
    return node
```

```python
if __name__ == "__main__":
    a, b, c = [], [], []
    print("knots in the corner:  ", walk(corner(), a.append, b.append, c.append))
    print("before", *a, "| between", *b, "| after", *c)
    ignore = lambda key: None
    print("knots in the cave:    ", walk(cave(1, 31), ignore, ignore, ignore), "for 31 chambers")
    print("knots in the corridor:", walk(corridor(1000), ignore, ignore, ignore), "for 1000 chambers")
```

**Step 3, the crowd.** `step3.py` begins with its imports, then comes the function `levels` from [TO-08](#to-08), then the test:

```python
from collections import deque
from step1 import corner
from step2 import cave
```

```python
if __name__ == "__main__":
    print(*levels(corner())[0])
    order, most = levels(cave(1, 31))
    print(*order)
    print("on the list at once:", most, "of", len(order))
```

**Step 4, threads.** A thread is a link in an empty place that leads back up to the chamber that comes next. The function stands, with a picture, in [DW-17](#dw-17), and above it belongs the line `from step2 import cave, corridor`. The test is the important part: after the walk, the tree has to be the same as before.

```python
if __name__ == "__main__":
    tree, first, second = cave(1, 31), [], []
    print("threads laid and taken away:", west_to_east(tree, first.append))
    west_to_east(tree, second.append)
    print(*first)
    print("in order:", first == list(range(1, 32)), "| the same a second time:", first == second)
    deep = []
    west_to_east(corridor(1000), deep.append)
    print("corridor of 1000, first and last visited:", deep[0], deep[-1])
```

```text
$ python3 step4.py
threads laid and taken away: 15
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31
in order: True | the same a second time: True
corridor of 1000, first and last visited: 1000 1
```

**Step 5, onto paper and back.** `write` and `read` use a rope of their own. `rebuild` is recursive, so it can't take a corridor.

```python
# A tree as one line of text, and back. Then the same tree out of two of its walks. python3 step5.py
from step1 import Node, corner, walk

def write(root):
    words, rope = [], [root]
    while rope:                                  # before-order, a dot for each missing passage
        node = rope.pop()
        words.append(str(node.key) if node else ".")
        if node:
            rope += [node.right, node.left]
    return " ".join(words)

def read(text):
    top = Node("top")
    open_places = [(top, "left")]                # where the next chamber belongs
    for word in text.split():
        if not open_places:
            raise ValueError(f"text goes on after the end of the tree: {word!r}")
        parent, side = open_places.pop()
        if word != ".":
            node = Node(word)
            setattr(parent, side, node)
            open_places += [(node, "right"), (node, "left")]
    if open_places:
        raise ValueError(f"text ends too early, open places: {len(open_places)}")
    return top.left

def rebuild(before, between):
    place = {key: i for i, key in enumerate(between)}
    if len(place) != len(between) or sorted(before) != sorted(between):
        raise ValueError("needs the same keys in both lists, each one once")
    keys = iter(before)
    def part(low, high):                         # the tree of between[low:high]
        if low == high:
            return None
        key = next(keys)
        if not low <= place[key] < high:
            raise ValueError(f"no tree has these two walks: {key!r} is on the wrong side")
        return Node(key, part(low, place[key]), part(place[key] + 1, high))
    return part(0, len(between))

if __name__ == "__main__":
    text = write(corner())
    print(text)
    print("read back and written again, the same:", write(read(text)) == text)
    print("from two walks, the same:             ", write(rebuild([4, 2, 1, 3, 6, 5, 7], [1, 2, 3, 4, 5, 6, 7])) == text)
    for broken in ("4 2", ". 4", ""):
        try:
            read(broken)
        except ValueError as problem:
            print(f"{broken!r}: {problem}")
```

Its output stands in [ST-12](#st-12). A program that reads text from others needs the two `ValueError` lines of `read`. Without them, `4 2` would silently become a tree with two nodes.

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | A corridor of a million chambers, and sums that are quietly wrong -->
**The corridor.** The same tree with the rope of the language, with your own one, and with threads. This is `corridor.py`:

```python
# Break it: a corridor of a million chambers, with calls, with our own rope, with threads. python3 corridor.py
import step1, step2, step4

CHAMBERS, count, ignore = 1_000_000, [], lambda key: None
try:
    step1.walk(step2.corridor(CHAMBERS), count.append, ignore, ignore)
except RecursionError:
    print(f"calls:    RecursionError, only {len(count)} chambers reached")
print(f"own rope: {step2.walk(step2.corridor(CHAMBERS), ignore, ignore, ignore):,} knots, finished")
print(f"threads:  {step4.west_to_east(step2.corridor(CHAMBERS), ignore):,} laid, no rope, finished")
```

```text
$ python3 corridor.py
calls:    RecursionError, only 998 chambers reached
own rope: 1,000,000 knots, finished
threads:  999,999 laid, no rope, finished
```

The first line can differ by one or two chambers with your version of Python. The other two need some hundred MB of memory, most of it for the tree.

**The quiet fault.** This one takes hours to find. Two folders deep everything is right, and three folders deep the sum is too small:

![Six folders with the size of their own files. home 1, below it work 2 with old 5, and photos 3 with cave 40 and zoo 20. Parent first, home gets 6. Children first, it gets 71](./figures/folder-sums.svg)

*Figure 23: `home` asks its parts too early and gets 2 and 3 instead of 7 and 63.*

```python
# The fault that takes hours: a folder is added up before its parts are. python3 sums.py
class Folder:
    def __init__(self, name, own, left=None, right=None):
        self.name, self.own, self.left, self.right, self.total = name, own, left, right, own

def add_up(folder, parent_first):
    if folder is None:
        return 0
    parts = [part for part in (folder.left, folder.right) if part]
    if parent_first:                             # wrong: takes totals that nobody has computed yet
        folder.total = folder.own + sum(part.total for part in parts)
    for part in parts:
        add_up(part, parent_first)
    if not parent_first:                         # right: the parts are finished
        folder.total = folder.own + sum(part.total for part in parts)
    return folder.total

def home():                                      # own = MB of the files that lie directly in it
    return Folder("home", 1, Folder("work", 2, Folder("old", 5)), Folder("photos", 3, Folder("cave", 40), Folder("zoo", 20)))

if __name__ == "__main__":
    for parent_first in (True, False):
        tree = home()
        add_up(tree, parent_first)
        print("parent first:  " if parent_first else "children first:",
              *(f"{f.name} {f.total}" for f in (tree, tree.left, tree.left.left, tree.right, tree.right.left, tree.right.right)))
```

```text
$ python3 sums.py
parent first:   home 6 work 7 old 5 photos 63 cave 40 zoo 20
children first: home 71 work 7 old 5 photos 63 cave 40 zoo 20
```

- **What went wrong**: `home` added up the totals of `work` and `photos` before those were computed. It got their first values, 2 and 3, and 1 + 2 + 3 = 6. `work` and `photos` are right by luck: their parts have no parts of their own.
- **Why it takes hours**: nothing crashes, and a small test with two levels passes. So test every walk with at least three levels.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Three problems from easy to hard, with programs as answers -->
**1. Three numbers.** Write one function that returns the number of nodes, the height and the number of leaves in a single walk. Which order is it?

<details><summary>Answer</summary>

Post-order: a node needs the answers of both sides first. Nothing has 0 nodes, 0 levels and 0 leaves.

```python
# Exercise 1: how many chambers, how many levels, how many dead ends? python3 ex1.py
from step1 import corner
from step2 import cave, corridor

def measure(node):
    if node is None:
        return 0, 0, 0                           # chambers, levels, leaves of nothing
    a, b = measure(node.left), measure(node.right)
    leaf = node.left is None and node.right is None
    return a[0] + b[0] + 1, max(a[1], b[1]) + 1, 1 if leaf else a[2] + b[2]

if __name__ == "__main__":
    for name, tree in (("corner", corner()), ("cave", cave(1, 31)), ("corridor of 5", corridor(5)), ("nothing", None)):
        print(name, *measure(tree))
```

```text
$ python3 ex1.py
corner 7 3 4
cave 31 5 16
corridor of 5 5 5 1
nothing 0 0 0
```

</details>

**2. The nearest water.** There's water in the chambers 3 and 24 of the cave. Find the chamber with water that's fewest steps from the entrance, once level by level and once in pre-order. How many chambers does each walk look at, and is the first find the right one?

<details><summary>Answer</summary>

Level by level, the first find is right: chamber 24, one step down. In pre-order the first find is chamber 3, four steps down. To be sure, that walk would have to look at all 31 chambers.

The two walks differ only in the end of the list from which they take:

```python
# Exercise 2: the nearest chamber with water, level by level and in pre-order. python3 ex2.py
from collections import deque
from step2 import cave

WATER = {3, 24}

def search(root, front):                         # taken from the front: level by level. From the end: pre-order
    waiting, looked = deque([(root, 0)]), 0
    while waiting:
        node, steps = waiting.popleft() if front else waiting.pop()
        looked += 1
        if node.key in WATER:
            return f"chamber {node.key}, steps down {steps}, chambers looked at {looked}"
        ways = (node.left, node.right) if front else (node.right, node.left)
        waiting.extend((way, steps + 1) for way in ways if way)

print("level by level:", search(cave(1, 31), True))
print("pre-order:     ", search(cave(1, 31), False))
```

```text
$ python3 ex2.py
level by level: chamber 24, steps down 1, chambers looked at 3
pre-order:      chamber 3, steps down 4, chambers looked at 6
```

</details>

**3. Two lists that aren't enough.** Find two different trees with the same pre-order and the same post-order. Why can't that happen in a full tree, in which every node has 0 or 2 children?

<details><summary>Answer</summary>

A root with one child is enough. In a full tree, the second key in pre-order is always the left child, and in post-order the same key ends the left side. So both lists show where the left side stops and the right one begins. With a single child nothing says which side it's on. Only in-order shows it.

```python
# Exercise 3: two trees, the same pre-order and the same post-order. python3 ex3.py
from step1 import Node, walk

for name, tree in (("only a left child: ", Node(1, Node(2))), ("only a right child:", Node(1, None, Node(2)))):
    before, between, after = [], [], []
    walk(tree, before.append, between.append, after.append)
    print(name, "pre-order", *before, "| post-order", *after, "| in-order", *between)
```

```text
$ python3 ex3.py
only a left child:  pre-order 1 2 | post-order 2 1 | in-order 2 1
only a right child: pre-order 1 2 | post-order 2 1 | in-order 1 2
```

</details>

The other programs of this page print the tables of Level 3: `moments.py`, `knots.py` and `twice.py` run everywhere. `node.py`, `bench.py`, `drop.py` and `sizes.py` need a C compiler or Java and Node.js, and look for macOS paths. `drop.py` starts a small program 18 times and crashes it on purpose in about ten of them, and a Mac may show a window for it.

# Reference
Mistakes that sound right, counts to look up, and the sources of every number.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right, and what's true -->
| You hear | What's true |
|---|---|
| "In-order gives sorted keys." | Only in a search tree. In any other tree it gives them from left to right ([TO-07](#to-07)) |
| "A tree with n nodes has log n levels." | Only if somebody keeps it in shape. The corridor has n ([DW-16](#dw-16)) |
| "An own stack cures the depth." | A walk that comes back to every node has as many entries as recursion has calls. They only lie where there's more room ([TO-09](#to-09)) |
| "Level-order is cheap, it has no stack." | Its queue holds half of a perfect tree ([TO-08](#to-08)) |
| "Pre-order and post-order describe the tree." | Not if a node has a single child ([ST-12](#st-12)) |
| "Threads make the walk free." | They change the tree, and nobody may read it at the same time ([DW-17](#dw-17)) |
| "There's no recursion in my program." | Perhaps in its destructors ([DW-18](#dw-18)) |
| "Complete and full are the same." | Six nodes can be complete and not full, seven full and not complete ([TS-06](#ts-06)) |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | Counts to look up, and the topic that explains each word -->
Height is counted in nodes here. With books that count steps, put h + 1 in place of h.

| Quantity | Formula | Large tree |
|---|---|---:|
| Most nodes in height h | 2ʰ − 1 | 1,048,575 |
| Smallest height for n nodes | log₂(n + 1), rounded up | 20 |
| Leaves of a perfect tree | (n + 1) / 2 | 524,288 |
| Links in use, empty links | n − 1, n + 1 | 1,048,574 and 1,048,576 |
| Calls of the recursive walk | 2n + 1 | 2,097,151 |
| Array places, from 0 | children 2i + 1 and 2i + 2, parent (i − 1) / 2 rounded down | |
| Shapes with n nodes (Catalan) | (2n)! / (n! × (n + 1)!) | |
| Bits for the shape, written simply | 2n + 1 | 2,097,151, 256 KiB |

**Words, and where they're explained.** Node, root, leaf, link, traversal: [ID-04](#id-04). Parent, child, subtree: [TS-05](#ts-05). Height, depth, perfect, complete, full, balanced: [TS-06](#ts-06). Pre-order, in-order, post-order: [TO-07](#to-07). Queue: [TO-08](#to-08). Thread: [DW-17](#dw-17).

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | NIST, Dictionary of Algorithms and Data Structures, "height" [link](https://xlinux.nist.gov/dads/HTML/height.html) | `read` |
| <a id="r2"></a>2 | NIST, "perfect binary tree" [link](https://xlinux.nist.gov/dads/HTML/perfectBinaryTree.html) | `read` |
| <a id="r3"></a>3 | NIST, "complete binary tree" [link](https://xlinux.nist.gov/dads/HTML/completeBinaryTree.html) | `read` |
| <a id="r4"></a>4 | NIST, "full binary tree" [link](https://xlinux.nist.gov/dads/HTML/fullBinaryTree.html) | `read` |
| <a id="r5"></a>5 | OEIS A000108, Catalan numbers [link](https://oeis.org/A000108) | `read` |
| <a id="r6"></a>6 | Wikipedia, "HP-35", table of properties [link](https://en.wikipedia.org/wiki/HP-35) | `read` |
| <a id="r7"></a>7 | JEP 450, Compact Object Headers (Experimental) [link](https://openjdk.org/jeps/450) | `read` |
| <a id="r8"></a>8 | JEP 519, Compact Object Headers, Java 25 [link](https://openjdk.org/jeps/519) | `read` |
| <a id="r9"></a>9 | JEP 534, Compact Object Headers by Default, Java 27 [link](https://openjdk.org/jeps/534) | `read` |
| <a id="r10"></a>10 | CPython 3.14.0, Garbage collector design [link](https://raw.githubusercontent.com/python/cpython/v3.14.0/InternalDocs/garbage_collector.md) | `read` |
| <a id="r11"></a>11 | Devroye, "A note on the height of binary search trees", Journal of the ACM 33(3), 1986 [link](https://doi.org/10.1145/5925.5930) | `lit` |
| <a id="r12"></a>12 | Flajolet, Odlyzko, "The average height of binary trees and other simple trees", Journal of Computer and System Sciences 25(2), 1982 [link](https://doi.org/10.1016/0022-0000(82)90004-6) | `lit` |
| <a id="r13"></a>13 | Git, commit f1f63a4, "traverse_trees(): respect max_allowed_tree_depth", 2023 [link](https://github.com/git/git/commit/f1f63a481bcaaa2124b5f0395abec6b457888bf1) | `read` |
| <a id="r14"></a>14 | Git, commit 4d5693b, "lower core.maxTreeDepth default to 2048", 2023 [link](https://github.com/git/git/commit/4d5693ba05) | `read` |
| <a id="r15"></a>15 | Git 2.52, `core.maxTreeDepth` [link](https://raw.githubusercontent.com/git/git/v2.52.0/Documentation/config/core.adoc) | `read` |
| <a id="r16"></a>16 | Chromium, `html_construction_site.cc` [link](https://raw.githubusercontent.com/chromium/chromium/4a2b414f04665bdf13f7ab4444e6b086f05494ca/third_party/blink/renderer/core/html/parser/html_construction_site.cc) | `read` |
| <a id="r17"></a>17 | Morris, "Traversing binary trees simply and cheaply", Information Processing Letters 9(5), 1979 [link](https://doi.org/10.1016/0020-0190(79)90068-1) | `lit` |
| <a id="r18"></a>18 | Perlis, Thornton, "Symbol manipulation by threaded lists", Communications of the ACM 3(4), 1960 [link](https://doi.org/10.1145/367177.367202) | `lit` |
| <a id="r19"></a>19 | OpenJDK 26, `TreeMap.java`, `successor` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/TreeMap.java) | `read` |
| <a id="r20"></a>20 | GCC 16.1, libstdc++, `tree.cc` [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-16.1.0/libstdc++-v3/src/c++98/tree.cc) | `read` |
| <a id="r21"></a>21 | cppreference, `std::unique_ptr`, example [link](https://en.cppreference.com/w/cpp/memory/unique_ptr) | `read` |
| <a id="r22"></a>22 | "Learning Rust With Entirely Too Many Linked Lists", Drop [link](https://rust-unofficial.github.io/too-many-lists/first-drop.html) | `read` |
| <a id="r23"></a>23 | CPython 3.15.0, `object.c`, `_Py_Dealloc` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Objects/object.c) | `read` |
| <a id="r24"></a>24 | GNU coreutils 9.9, `du.c` [link](https://raw.githubusercontent.com/coreutils/coreutils/v9.9/src/du.c) | `read` |
| <a id="r25"></a>25 | Chrome for Developers, "RenderingNG deep-dive: LayoutNG" [link](https://developer.chrome.com/docs/chromium/layoutng) | `read` |
| <a id="r26"></a>26 | TypeScript, issue 35633, "Stack overflow in bindBinaryExpressionFlow", 2019 [link](https://github.com/microsoft/TypeScript/issues/35633) | `read` |
| <a id="r27"></a>27 | TypeScript, pull request 36248, "Trampolines for large binary expressions", 2020 [link](https://github.com/microsoft/TypeScript/pull/36248) | `read` |
