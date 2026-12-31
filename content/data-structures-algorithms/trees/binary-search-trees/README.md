<!-- HP-04.20 | deep | M -->
# Binary Search Trees
`HP-04.20` [Data Structures & Algorithms](../../README.md) › Data Structures › Trees · about 60 minutes

A binary search tree keeps things in order while new ones come and old ones go, and nothing else has to move for it. Databases, operating systems and the ordered collections of most languages are built on this idea, or on a relative of it. After this page you can build such a tree, delete from it without breaking the order, say how deep it gets, and tell when a plain sorted list or a hash table is the better choice.

**Needs**: [Binary Trees & Traversals](../binary-trees-traversals/README.md) and [Binary Search](../../algorithm-paradigms/binary-search/README.md), both from Level 2 on. **Leads to**: [Self-Balancing Trees](../self-balancing-trees/README.md), [Skip Lists](../../probabilistic-structures/skip-lists/README.md), [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Garden That Grows by a Rule</a></td><td>How to find one rose among many, and how to plant a new one without moving the others</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Rose at the Gate Dies</a></td><td>Which rose may take the place of one that had paths on both sides</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Two Hundred Roses in One Line</a></td><td>How the same rule makes a garden slow, and what the order of planting has to do with it</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Roses to Nodes</a></td><td>The same garden inside a computer, its eight words, and where you've met it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Search Tree Operations -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Search Tree Operations</h3>
    <h8>Four things to do with a tree</h8></td>
    <td nowrap><code>SO-05</code></td><td><a href="#so-05">The Rule for a Whole Side</a></td><td>What exactly has to be true at every node, and the check that gets it wrong</td></tr>
    <tr><td nowrap><code>SO-06</code></td><td><a href="#so-06">Search & Insertion</a></td><td>One loop finds a key or its place, and why there's always exactly one place</td></tr>
    <tr><td nowrap><code>SO-07</code></td><td><a href="#so-07">Next & Previous Key</a></td><td>The neighbor of any key in one walk, whether the key is in the tree or not</td></tr>
    <tr><td nowrap><code>SO-08</code></td><td><a href="#so-08">Deletion</a></td><td>Three cases, and which links change in each of them</td></tr>
    <!-- Ordered Questions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Ordered Questions</h3>
    <h8>What a hash table can't answer</h8></td>
    <td nowrap><code>OQ-09</code></td><td><a href="#oq-09">Range Queries</a></td><td>All keys from one to another, without reading the rest</td></tr>
    <tr><td nowrap><code>OQ-10</code></td><td><a href="#oq-10">Rank & k-th Key</a></td><td>How a number on every sign answers "the fifth name" with one walk</td></tr>
    <!-- Shape -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Shape</h3>
    <h8>Who decides how deep it gets</h8></td>
    <td nowrap><code>SH-11</code></td><td><a href="#sh-11">Order of Arrival</a></td><td>The same keys in three orders, and what to do about the bad one</td></tr>
    <tr><td nowrap><code>SH-12</code></td><td><a href="#sh-12">Equal Keys</a></td><td>Two bookings at the same time: four ways to store them, and what each one breaks</td></tr>
    <tr><td nowrap><code>SH-13</code></td><td><a href="#sh-13">Choosing</a></td><td>Search tree, sorted array or hash table: which one for which job</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 22 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>One rose comes, one is missing, one dies</h8></td>
    <td nowrap><code>SM-14</code></td><td><a href="#sm-14">Three Changes in Slow Motion</a></td><td>Every node that's read and every link that's written, with times</td></tr>
    <!-- Expected Depth -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Expected Depth</h3>
    <h8>A million keys in shuffled order</h8></td>
    <td nowrap><code>ED-15</code></td><td><a href="#ed-15">Expected Depth & Height</a></td><td>Where 2 ln n and 4.311 ln n come from, and what they mean for a real tree</td></tr>
    <tr><td nowrap><code>ED-16</code></td><td><a href="#ed-16">Hibbard Deletion</a></td><td>Why a fair-looking rule for deleting slowly bends the tree</td></tr>
    <!-- Memory & Time -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Memory & Time</h3>
    <h8>What one sign costs</h8></td>
    <td nowrap><code>MH-17</code></td><td><a href="#mh-17">Bytes & Cache Lines</a></td><td>Eight nodes in memory, and the lines that a search touches</td></tr>
    <tr><td nowrap><code>MH-18</code></td><td><a href="#mh-18">Time per Search</a></td><td>Tree, sorted array, hash table and wide nodes, measured up to a million keys</td></tr>
    <!-- Comparisons -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Comparisons</h3>
    <h8>The fault that takes hours</h8></td>
    <td nowrap><code>CC-19</code></td><td><a href="#cc-19">Contradicting Comparisons</a></td><td>How a key can be in the tree and nobody finds it, and how to track that down</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two trees that were replaced</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">FreeBSD's tsearch, December 2015</a></td><td>A function of the C library that needed a minute for 100,000 sorted keys</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Linux 6.1 and the Maple Tree</a></td><td>Why the kernel gave up a search tree that kept its shape</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one loop to a tested tree</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">The Garden in Five Steps</a></td><td>Plant, find, walk, delete, ask for ranges and ranks, and compare everything with a list</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>The sorted delivery, and the check that calls a wrong garden right</td></tr>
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
A rose garden, a rule for the paths, and two things that go wrong. No computer needed.

<a id="id-01"></a>
## `ID-01` A Garden That Grows by a Rule
<!-- The Idea | A scene | How to find one rose among many, and how to plant a new one without moving the others -->
Eluned collects roses. Each one has a name, such as "Peace" or "Iceberg", and visitors come to see a certain one. In most gardens they'd walk up and down the beds until they find it.

![Many rose bushes in bloom on a slope, red, pink, orange and yellow, in several rows](./figures/rose-garden.jpg)
*Figure 1: Where is "Rosa Mundi"? Without a rule, you'd have to look at every bush. The International Rose Test Garden in Portland, Oregon. Photo: MauraWen, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Intl_Rose_Test_Garden_062725.jpg). Scaled down.*

So her garden has a rule. At each rose stands a sign with its name, and behind it the path forks:

- **Left** are only names that come earlier in the alphabet.
- **Right** are only names that come later.

At the gate stands "Peace". One spring day her neighbor Bram brings a new rose, "Lady Emma". Where does it belong? They ask the signs:

1. At the gate, **Peace**. L comes before P, so they go left.
2. **Iceberg**. L comes after I, so they go right.
3. **Mermaid**. L comes before M, so they go left. There the path ends.

![The garden from above. The gate leads to Peace. Left of it Iceberg with Charlotte and Mermaid, right of it Tuscany with Rosa Mundi and Zéphirine. A dashed line leads from the gate past Peace, Iceberg and Mermaid to a free place, where Lady Emma is planted](./figures/garden.svg)
*Figure 2: Three signs, three decisions. Where the path ends is the only place at which "Lady Emma" can stand without breaking the rule.*

Bram digs right there. No other rose had to be moved. From now on, everybody who looks for "Lady Emma" and follows the rule reads the same three signs and walks straight to it.

The rule also answers when a rose **isn't** there. Somebody asks for "Sally Holmes". Peace: right. Tuscany: left. Rosa Mundi: right, and there the path ends. If the garden had it, it would stand exactly here. After three signs the visitor knows for sure, without having seen the other roses.

And whoever wants **all** names in alphabetical order gets them by walking: at each fork first everything on the left, then the rose itself, then everything on the right.

**The rule has one condition: everybody must use the same alphabet.** Suppose Bram plants "Étoile de Hollande". He files É under E, so it goes left, left again at Iceberg, and right at Charlotte. A visitor who has learned that É comes after Z goes right, right and right again. The rose is in the garden, and this visitor will never find it.

<a id="id-02"></a>
## `ID-02` The Rose at the Gate Dies
<!-- The Idea |  | Which rose may take the place of one that had paths on both sides -->
In autumn "Peace" dies. A rose at the end of a path is easy to replace: take the bush and its sign away. But Peace stands at a fork, and everybody walks past it. If its sign goes, nobody knows whether to turn left or right.

So another rose has to stand there. Which one? Everything on the left must still come earlier than the new sign, and everything on the right later. Tuscany won't do: Rosa Mundi stands on the right side and comes before Tuscany.

![Three pictures of the garden. The place at the gate is empty. Arrows lead one right to Tuscany and then left to Rosa Mundi. Rosa Mundi stands at the gate, and its old place is free](./figures/gate.svg)
*Figure 3: The rose that comes next in the alphabet. It's found without searching: one step to the right, then left as long as there's a path.*

The right one is the **next name** after Peace. It's later than everything on the left, because Peace was. And it's earlier than everything else on the right, because it's the first one there. The way to it is always the same: **one step right, then always left**. That leads past Tuscany to Rosa Mundi. Eluned digs it up and plants it at the gate. One rose has moved, and all other signs are still right.

What if Rosa Mundi had a path behind it? To its left there can be nothing, or that rose would have been the next name. If there's something to its right, it moves up to the place that Rosa Mundi leaves.

<a id="id-03"></a>
## `ID-03` Two Hundred Roses in One Line
<!-- The Idea |  | How the same rule makes a garden slow, and what the order of planting has to do with it -->
The next spring Eluned opens a second garden on an empty field. A nursery sends 200 roses, with a delivery note in alphabetical order: "Abraham Darby" first, "Zéphirine Drouhin" last. Bram plants them in the order of the note.

"Abraham Darby" goes to the gate. The second name comes later, so it goes right. The third comes later than both, so right and right again. Every new rose is later than all the others. By evening the garden is a single path with 200 roses and not one real fork.

![Eluned stands on a long straight path with a thermos of tea in her hand. Below the path it says: 57 roses back to the gate, 143 still ahead](./figures/long-path.svg)
*Figure 4: Nobody broke the rule, and every rose can be found. It just takes as long as in a garden without a rule.*

Walking to the next rose and reading its sign takes about 4.5 seconds. To the last rose that's 200 × 4.5 = 900 seconds, **15 minutes**. Eluned takes a thermos of tea along.

The rule promises that you find everything. It doesn't promise that the way is short. That's decided by the **order in which the roses came**. In autumn they dig everything up and try again.

![The 200 roses as dots, twice. Out of a hat they make a crooked tree with 19 rows, with the middle first a flat one with 8 rows, seven of them full](./figures/cure.svg)
*Figure 5: Each dot is a rose, in alphabetical order from left to right. A rose further down is further from the gate. In the order of the delivery note there would be 200 rows. Computed by sorted_delivery.py.*

- **Out of a hat.** Bram draws the names blindly. Some come early in the alphabet, some late, so paths fork everywhere. The farthest rose is now 19 signs from the gate, 1:26 minutes.
- **The middle first.** Eluned has the whole note, so she can do better: number 101 goes to the gate, then the middle of each half, and so on. Each sign now cuts the rest in two. The farthest rose is 8 signs away, 0:36 minutes. No arrangement of 200 roses is better, because seven rows of forks hold only 127.

Both help only because all roses are there **before** the first one is planted. If one rose a week comes, always the next in the alphabet, there's nothing to draw and no middle. Then somebody has to reshape the garden while it grows.

<a id="id-04"></a>
## `ID-04` From Roses to Nodes
<!-- The Idea |  | The same garden inside a computer, its eight words, and where you've met it -->
A computer often has to keep things in order while they change: the names in an address book, the prices in a shop, the bookings of a day. If they lie side by side like books on a full shelf, each new one pushes all later ones to the side. In a tree nothing is pushed. Each thing lies anywhere, and holds two notes that say where to go on.

![Left the garden with names, right the same shape with numbers: 50 at the top, 30 and 70 below, then 20, 40, 60, 80, and 35 on the left of 40](./figures/names-numbers.svg)
*Figure 6: The rest of the page gives each rose a number in the same order, because numbers are easier to compare. "Lady Emma" is 35.*

| In the garden | In the computer | In one sentence |
|---|---|---|
| The garden with its rule | **Binary search tree** | Things in a tree: at each one, everything earlier is on the left and everything later on the right. |
| A rose | **Node** | One place in the tree. It holds a key and two links. |
| The name on the sign | **Key** | What the things are ordered by: a name, a price, a time. |
| The rose at the gate | **Root** | The node where every search begins. |
| A path to the next rose | **Link** | A note that says where the next node lies. |
| The end of a path | **Empty link** | "Nothing here". It's also the place for exactly one new key. |
| The most signs that anybody has to read | **Height** | The number of nodes on the longest way down. It says how slow the slowest search is. |
| The 200 roses in one line | **Degenerate tree** | A tree that has grown into a chain, because its keys came in order. |

- **Where the picture stops being true.** In a garden the next rose is three steps away. In a computer it can lie anywhere in memory, and one step can take as long as a hundred comparisons. Nobody can look over the garden from above either: a program sees one node at a time. And a rose that's planted somewhere else needs weeks to recover, while a computer moves a node by changing a few links.
- **Where you've met it.** An online shop that shows "prices from 20 to 40", a calendar that knows your next appointment and an address book that puts a new friend in the right place all keep things in order while they change. Many of them use a search tree or its relative with many links per node.

**In one breath**: At every fork earlier goes left and later goes right, so you find each thing, or the place where it's missing, by reading one sign per step. New things go where the path ends, and when a rose at a fork dies, the next name takes its place. But the rule doesn't care about the shape: things that arrive already sorted make one long path.

How does a program follow these signs, and what else can it ask such a garden?

# Level 2: How it works
The garden as a program. First the rule, then the four things that one does with it, then the questions that only an ordered structure can answer.

**Words of this level.** **Node**, **child**, **leaf**, **subtree** and **in-order** mean the same as in [Binary Trees & Traversals](../binary-trees-traversals/README.md): a subtree is a node with everything below it, and in-order is "left side, node, right side". A **sign** on this page is one node that a search reads, so the root is the first sign. A computer's **memory** is a long row of numbered places that hold one **byte** each, enough for one letter. A number takes 8 bytes on this page, and a link too, because it's the number of a place, its **address**. An **array** is a row of values side by side in memory. A **nanosecond** (ns) is a billionth of a second. **log₂ n** says how often n can be halved until 1 is left: about 20 times for a million. A **hash table** computes from a key the place where it lies ([Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md)).

The garden grows from 7 roses to a million, and nobody can look at it from above anymore. Each rose becomes a small record, a node, with three fields: its key, a link to the left and a link to the right. The program itself needs only the link to the gate, the **root link**.

![Four records with the fields key, left and right. The root link leads to 50, its left link to 30, the right link of 30 to 40, and the left link of 40 to the new record 35](./figures/nodes.svg)
*Figure 7: Lady Emma's way through the records. Only the orange link is written.*

1. Follow the root link to 50. 35 is smaller, so take its left link.
2. At 30: 35 is larger, so take the right link.
3. At 40: 35 is smaller, but the left link is empty.
4. Make a new record with key 35 and two empty links. Write its address into the left link of 40.

## Reference trees
| Tree | Keys | Used for | Origin |
|---|---|---|---|
| The garden | Peace 50, Iceberg 30, Tuscany 70, Charlotte 20, Mermaid 40, Rosa Mundi 60, Zéphirine 80, planted in this order | every step by hand | set |
| The new one | Lady Emma 35 | insertion | set |
| The missing one | Sally Holmes 65 | a search that finds nothing | set |
| The second garden | 200 roses, 4.5 seconds per sign | what the order of arrival does | set |
| The large tree | 1,000,000 keys in shuffled order | depth, memory and time | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="so-05"></a>
## `SO-05` The Rule for a Whole Side
<!-- Search Tree Operations | Four things to do with a tree | What exactly has to be true at every node, and the check that gets it wrong -->
The sign at the gate speaks about **everything** on its left, not only about the next rose. In a program: for each node, all keys in its left subtree are smaller than its key, and all keys in its right subtree are larger.

![Two trees. In the right one each node shows the range that its signs allow, for example 40 between 30 and 50. In the wrong one 60 stands to the right of 30, below 50, outside of its range 30 to 50](./figures/ranges.svg)
*Figure 8: Every sign on the way narrows the range of what may stand below. In the wrong tree each child looks right next to its parent, and still 60 can't be found.*

The usual mistake is a check that compares each node only with its two children. Here it meets a garden in which "Rosa Mundi" stands to the right of Iceberg. R comes after I, so that fork looks fine. But both are on the left of Peace, and R comes after P:

```text
$ python3 wrong_check.py
asks the children:   True
asks the whole way:  False
in order:             Iceberg  Rosa Mundi  Peace  Tuscany
find Rosa Mundi:     None
```

The first check says yes, and a search for the rose fails: at Peace it turns right and never gets there. A correct check carries the narrowest range of the signs above, as in Figure 8. Or it walks the tree in-order and tests that each key is larger than the one before. The output shows it: Rosa Mundi comes before Peace. The program is in [BY-23](#by-23).

<a id="so-06"></a>
## `SO-06` Search & Insertion
<!-- Search Tree Operations |  | One loop finds a key or its place, and why there's always exactly one place -->
Both are the walk of [ID-01](#id-01). `path` collects the signs on the way. A search asks whether the last one has the right name, an insertion hangs a new rose on it. `__slots__` tells Python that a rose has these three fields and no others, which saves memory.

```python
# A garden that grows by a rule: plant a rose, find a rose. python3 step1.py
class Rose:
    __slots__ = ("name", "left", "right")                 # three fields and no others
    def __init__(self, name):
        self.name, self.left, self.right = name, None, None

def path(root, name):                                     # the signs that a visitor reads, first to last
    signs = []
    while root:
        signs.append(root)
        if name == root.name: break
        root = root.left if name < root.name else root.right
    return signs

def find(root, name):
    signs = path(root, name)
    return signs[-1] if signs and signs[-1].name == name else None

def plant(root, name):                                    # returns the rose at the gate
    signs = path(root, name)
    if not signs: return Rose(name)                       # an empty garden
    last = signs[-1]
    if name < last.name: last.left = Rose(name)
    elif name > last.name: last.right = Rose(name)        # equal: it's already here
    return root

FIRST = ["Peace", "Iceberg", "Tuscany", "Charlotte", "Mermaid", "Rosa Mundi", "Zéphirine"]

def garden(names):
    root = None
    for name in names: root = plant(root, name)
    return root

if __name__ == "__main__":
    root = garden(FIRST)
    print("signs on Lady Emma's way:", *[r.name for r in path(root, "Lady Emma")], sep="  ")
    root = plant(root, "Lady Emma")
    print("left of Mermaid stands now:", find(root, "Mermaid").left.name)
    print("Sally Holmes:", find(root, "Sally Holmes"), "after", len(path(root, "Sally Holmes")), "signs")
```

```text
$ python3 step1.py
signs on Lady Emma's way:  Peace  Iceberg  Mermaid
left of Mermaid stands now: Lady Emma
Sally Holmes: None after 3 signs
```

Why is there exactly one place for a new key? Seven nodes have 14 links. Six of them are in use, one to each node except the root, so 8 are empty. In general it's 2n − (n − 1) = n + 1. And n sorted keys leave n + 1 gaps: before the first, between two neighbors, after the last. Each empty link belongs to one gap.

![The tree with seven keys above a line with the keys in order. Its eight empty links point at the eight gaps between the keys. 35 falls into the gap between 30 and 40, 65 between 60 and 70](./figures/gaps.svg)
*Figure 9: Seven keys, eight gaps, eight empty links. A search for a missing key ends at the link of its gap. That's why "not here" is a safe answer after three signs.*

- **Cost**: one comparison per sign, so at most the height of the tree. Our garden has 3 levels. At best each level holds twice as many nodes as the one above, 1 + 2 + 4 + ..., so 20 levels are enough for a million (2²⁰ − 1 = 1,048,575). At worst there are n.
- **Nothing moves.** An insertion writes one new node and one link. In a sorted array, half of all values move to the side on average.
- **It's binary search with the middles written down.** [Binary Search](../../algorithm-paradigms/binary-search/README.md) computes the middle of an array anew at each step. The tree has stored in its links which key to look at next. So it can grow at any place, and so its "middle" can be a bad one.

<a id="so-07"></a>
## `SO-07` Next & Previous Key
<!-- Search Tree Operations |  | The neighbor of any key in one walk, whether the key is in the tree or not -->
"Which name comes after Peace?" "Which appointment is my next one?" The walk is the same as in a search, with one thing to remember: **at each turn to the left, the sign you've just read is a candidate**. You turned left because the sign is larger than your key, and the next key is the smallest of all larger ones. Later candidates stand on the left of earlier ones, so they're smaller. The last one is the answer.

![Two trees. The next key after 50: right to 70, left to 60. The next key after 40: the way was 50, 30, 40, and the last turn to the left was at 50](./figures/next-key.svg)
*Figure 10: The two cases. If the key has a right side, its next key is there: one step right, then always left. If not, it's the sign at which the walk last turned left.*

```text
$ python3 step2.py
Charlotte, Iceberg, Lady Emma, Mermaid, Peace, Rosa Mundi, Tuscany, Zéphirine
Peace         previous: Mermaid     next: Rosa Mundi
Mermaid       previous: Lady Emma   next: Peace
Sally Holmes  previous: Rosa Mundi  next: Tuscany
Charlotte     previous: None        next: Iceberg
```

- **The key doesn't have to be there.** "Sally Holmes" isn't in the garden and still has neighbors. A hash table can't answer this question without looking at everything.
- **None is an answer too.** Nothing comes before Charlotte, because the walk to it never turned right.
- **All keys in order**: walk in-order. Each link is used once down and once back up, so the whole walk costs two steps per key on average, even if a single step is long.

<a id="so-08"></a>
## `SO-08` Deletion
<!-- Search Tree Operations |  | Three cases, and which links change in each of them -->
How much work a deletion is depends on how many paths lead on from the dying rose.

![Three pairs of trees, before and after. 80 has no child: its link becomes empty. 40 has one child, 35: 35 moves up. 50 has two children: 60 takes its place](./figures/deletion.svg)
*Figure 11: The three cases, one after another in the same garden. Changed links are orange.*

1. **No child** (Zéphirine, 80): the parent's link becomes empty.
2. **One child** (Mermaid, 40, with Lady Emma behind it): the parent's link now leads to the child. The rule still holds, because the child was already on the correct side of all signs above.
3. **Two children** (Peace, 50): find the next key, one right and then always left. It has no left child, so taking it out is case 1 or 2. Then it takes over both links of the deleted node, and the link from above.

```text
$ python3 step3.py
before                Peace(Iceberg(Charlotte Mermaid(Lady Emma -)) Tuscany(Rosa Mundi Zéphirine))
Zéphirine  no path    Peace(Iceberg(Charlotte Mermaid(Lady Emma -)) Tuscany(Rosa Mundi -))
Mermaid    one path   Peace(Iceberg(Charlotte Lady Emma) Tuscany(Rosa Mundi -))
Peace      two paths  Rosa Mundi(Iceberg(Charlotte Lady Emma) Tuscany)
Charlotte, Iceberg, Lady Emma, Rosa Mundi, Tuscany
```

Read `Peace(Iceberg Tuscany)` as "Peace, with Iceberg on the left and Tuscany on the right". A `-` is an empty side.

- **Move the node, or copy its key?** Many textbooks copy the next key into the old node and delete the other node. That's shorter. But suppose another part of the program has noted the link to the node of Rosa Mundi. After the copy, that node is the one that was thrown away. Our program changes links only.
- **The previous key would do as well**: one left, then always right. Always taking the same side makes the tree lean and the ways longer, but only after very many deletions ([ED-16](#ed-16)).
- **Mark instead of delete?** A node can also stay as a signpost with the note "gone". It's simple, but the ways don't get shorter, and one day somebody has to build the tree again without the dead signs.

<a id="oq-09"></a>
## `OQ-09` Range Queries
<!-- Ordered Questions | What a hash table can't answer | All keys from one to another, without reading the rest -->
"Show me all roses from K to P" or "prices from 20 to 40". Walk in-order, but leave out sides that can't hold an answer.

![The tree with the question K to P. 20 is skipped with everything to its left, 80 is never read. 35, 40 and 50 are the answer](./figures/range.svg)
*Figure 12: At 30 the walk skips the left side, because everything there is smaller still. At 60 it stops: everything not read yet is larger.*

```text
$ python3 step4.py
K to P:  Lady Emma  Mermaid  Peace
signs read:  Peace  Iceberg  Mermaid  Lady Emma  Tuscany  Rosa Mundi
```

Six signs for three answers. In general the walk reads the answers, plus at most the signs on two ways down: one to the first answer and one just past the last. In a tree of good shape that's the number of answers plus about 2 × log₂ n. The question names the first letter that's **not** wanted: from K up to, but without, Q. Asking up to P would leave out Peace, because "Peace" comes after "P". And with a trick like "up to Pz" a "Pénélope" would be missing, because a computer sorts é after z.

Two everyday questions are ranges with one answer: the largest key **up to** x (floor) and the smallest key **from** x **on** (ceiling). Exercise 1 builds the first one.

<a id="oq-10"></a>
## `OQ-10` Rank & k-th Key
<!-- Ordered Questions |  | How a number on every sign answers "the fifth name" with one walk -->
Which rose is the fifth in the alphabet? A plain search tree has to count through them. But if every sign also said **how many roses stand from here on**, one walk would do.

![The tree with a count at each node: 50 has 8, 30 has 4, 70 has 3, 20 has 1, 40 has 2. The fifth key is the root: 4 on its left, plus one](./figures/counts.svg)
*Figure 13: The small number is the size of the subtree. Four keys stand on the left of 50, so 50 is the fifth.*

- **k-th key**: let L be the number of keys on the left. If k = L + 1, this is it. If k is smaller, go left. If it's larger, go right and look for number k − L − 1 there. For the seventh key: at 50, L is 4, so go right for number 7 − 4 − 1 = 2. At 70, L is 1 (only 60), and k = L + 1: the seventh key is 70.
- **Rank**: how many keys come before x? Follow the search. At each turn to the right, add the left side and the sign itself.
- **Keep the numbers right**: an insertion adds one on every sign of its way, a deletion takes one off. First make sure that the key is really new, or really there. An insertion of a key that exists must not count.

```text
$ python3 step5.py
numbers:  Peace 8  Iceberg 4  Tuscany 3  Charlotte 1  Mermaid 2  Rosa Mundi 1  Zéphirine 1
5th name: Peace | before Peace: 4 | 9th name: None
without Peace: Rosa Mundi 7 | 5th name: Rosa Mundi
```

The same trick works for every note that a node can compute from its own key and the notes of its two children: a sum, a smallest price, a latest end. With the **latest end** of all bookings below, a tree finds all bookings that overlap a given time. It's then called an **interval tree**, and Exercise 3 builds one. The numbers cost memory and a write on every sign of the way.

<a id="sh-11"></a>
## `SH-11` Order of Arrival
<!-- Shape | Who decides how deep it gets | The same keys in three orders, and what to do about the bad one -->
The rule fixes where a key may stand next to others. It doesn't fix the shape.

![The keys 20 to 80 three times. Arriving as 50 30 70 20 40 60 80 they make three levels. As 20 80 30 70 40 60 50 they make a zigzag with seven levels. In order they make a straight line with seven levels](./figures/shapes.svg)
*Figure 14: Three orders of arrival, three shapes, the same answers. The zigzag shows that "not sorted" isn't enough.*

```text
$ python3 sorted_delivery.py
order          farthest rose   its way    signs on average
delivery note    200 signs      15:00          100.5
out of a hat      19 signs       1:26           10.4
middle first       8 signs       0:36            6.8
2,000 hats: farthest rose 15.8 on average, from 12 to 23
```

The first line is Eluned with her tea. The average there is (200 + 1) / 2 = 100.5 signs. The last line repeats the draw 2,000 times. The exact mean over all possible orders is 15.85 levels (computed by [shapes.c](shapes.c)).

Sorted input is common: numbers that count up, times, a file that was exported in order. What helps?

| If | Then | It doesn't help when |
|---|---|---|
| all keys are there before the start | **sort them and insert the middle first**, which gives the best shape there is | keys keep coming afterwards |
| all keys are there, but they can't be sorted yet | **shuffle them** | somebody outside can choose the keys after seeing or guessing the shuffle |
| keys come one at a time | take a tree that **repairs its shape** after each change. It turns a few links so that no side gets much deeper than the other: [Self-Balancing Trees](../self-balancing-trees/README.md). Java's `TreeMap` is of this kind [[19]](#r19) | hardly ever. Each change costs a little more |
| the keys only have to be found, never ordered | take a **hash table** | somebody asks for a range, or for the next one |

Sources: [[19]](#r19). Program: [sorted_delivery.py](build/sorted_delivery.py)

<a id="sh-12"></a>
## `SH-12` Equal Keys
<!-- Shape |  | Two bookings at the same time: four ways to store them, and what each one breaks -->
Two roses with the same name, two bookings at 14:00. The rule says "smaller" and "larger", and nothing about equal. Decide it once, and write it down.

| Way | Good for | What breaks |
|---|---|---|
| Refuse or replace the old one | a list of names without repeats, or one value per name | the second booking is gone, without a message if you don't check |
| Equal goes right | short programs | 200 equal keys make a path of 200. And "find" returns only one of them: the others can lie anywhere on its right |
| One node with a count or a list | many repeats, such as words in a text | the list needs its own way to find one entry in it |
| **Make the key unique**: (time, booking number) | nearly everything else | each comparison may have to look at two values |

The last way is the usual one in databases and schedulers. All keys are different, equal times stand next to each other, and "all bookings at 14:00" is the range from (14:00, 0) up to, but without, (14:01, 0).

<a id="sh-13"></a>
## `SH-13` Choosing
<!-- Shape |  | Search tree, sorted array or hash table: which one for which job -->
What do you do more often: look, change or ask for the order? The numbers are for a million keys, measured in [MH-18](#mh-18).

| | Sorted array | Hash table | Search tree, shuffled keys |
|---|---|---|---|
| Find a key | 232.9 ns | **116.2 ns** | 633.3 ns |
| Exchange one key | 198,200 ns, because half of the array moves twice | the cost of a few searches (**typ**) | **1,256 ns** |
| Next key, range | **yes**, the neighbors lie side by side | no, it has to look at everything | yes |
| k-th key | **yes**, at once | no | yes, with counts |
| Worst case | the same as always | many keys want the same place, and the search walks through all of them | a path of a million, unless it repairs its shape |
| Memory per key of 8 bytes (**calc**) | 8 | 17: a table keeps about half of its places empty, here 2,097,152 places of 8 bytes for a million keys | 8 + 8 + 8 = 24 with two links, 40 with value and count |

- **The keys hardly ever change**: a sorted array. It's smaller, from about ten thousand keys on also clearly faster to search, and it gives ranges too.
- **You only look keys up**: a hash table.
- **Keys change all the time, and the order matters**: a search tree that repairs its shape, or one with many keys per node ([MH-18](#mh-18)). The plain tree of this page is the right choice only if the order of arrival is known to be mixed, or if the tree stays small.
- **You always need only the smallest one**: a [heap](../heaps-priority-queues/README.md) is enough. It keeps the smallest key at the top of an array, leaves the rest half sorted, and needs no links.

Level 2 has counted signs. But a sign that has to come from far away costs a hundred times as much as one that's at hand. How deep does a tree of a million really get, and what does its longest way cost?

# Level 3: Under the hood
Three changes in slow motion. Then the depth of a million keys and where its formula comes from, the bytes of a node, the time of a search, and a comparison that contradicts itself.

## Reference: machines and nodes
| Name | Value | Origin |
|---|---|---|
| REF-M, for calculated times | a server core with 3.7 billion steps (**cycles**) per second, 0.27 ns each. Nearest memory (**L1 cache**) 4 cycles, about 1 ns. Main memory 100 ns. Lines of 64 bytes | set, typ |
| LAB-MAC, for measured ones | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. L2 cache 12 MiB, lines of 128 bytes, clang 21 `-O2`, Python 3.15 | the computer used |
| Node | key, value, left, right, count, 8 bytes each: 40 bytes | set |
| The large tree | 1,000,000 × 40 bytes = 40 MB | calc |

**Words of this level.** A **cache** is a small, fast memory in the processor. It's filled in blocks called **lines**. **ln** is the natural logarithm: ln n = 0.69 × log₂ n, so 13.8 for a million.

<a id="sm-14"></a>
## `SM-14` Three Changes in Slow Motion
<!-- Slow Motion | One rose comes, one is missing, one dies | Every node that's read and every link that's written, with times -->
Lady Emma (35) comes, somebody asks for Sally Holmes (65), and Peace (50) dies. The same three events as in Level 1, now on REF-M. We assume that at the start all nodes lie in main memory, each on its own line. So the first look at a node costs 100 ns, and every later look or write 1 ns.

![The garden with keys. Step by step 35 is compared at 50, 30 and 40 and hung on the left of 40. 65 goes past 50, 70 and 60. Then 60 is lifted out and put beside 50, gets links to 30 and 70, and the root link moves over to it](./figures/slow-motion.svg)
*Figure 15: Twelve moments. Five of them take 100 ns each: those in which a node is read for the first time. The other seven take 1 or 2 ns.*

```text
$ python3 moments.py
  after  what the program sees                                what it writes
 100 ns  35 at 50: left, on to 30                             -
 200 ns  35 at 30: right, on to 40                            -
 300 ns  35 at 40: left, empty                                -
 302 ns  35 gets the free place                               node 35, 40.left = 35
 303 ns  65 at 50: right, on to 70                            -
 403 ns  65 at 70: left, on to 60                             -
 503 ns  65 at 60: right, empty                               -
 504 ns  50 has two children                                  -
 506 ns  one right to 70, left to 60, no further left         -
 507 ns  60 lets go of its old place                          70.left = none
 509 ns  60 takes both sides of 50                            60.left = 30, 60.right = 70
 510 ns  the gate leads to 60                                 root = 60
```

- **Five nodes from far away are 500 of the 510 ns.** All comparisons and writes together take the other 10. That's why this level counts nodes, and not comparisons.
- **The missing key costs less than the new one**, 201 against 302 ns, almost only because 50 was already in the cache.
- **The deletion writes four links**: `70.left`, `60.left`, `60.right` and the root link. In between, the tree is broken: after 507 ns nobody can find 60. A second thread that reads at that moment goes wrong. So readers and writers need a lock, or a tree that's made for reading during a change.

<a id="ed-15"></a>
## `ED-15` Expected Depth & Height
<!-- Expected Depth | A million keys in shuffled order | Where 2 ln n and 4.311 ln n come from, and what they mean for a real tree -->
How many signs does a search read if the roses came out of a hat? Look at one pair of names. **Iceberg stands on the way to Peace only if Iceberg was planted before Peace and before every name between the two.** Otherwise the one that came first has sent them to different sides, or Peace itself stands higher.

With d steps between two names in the alphabet, d + 1 names take part, and each is equally likely to be the first. So the chance is 1/(d + 1). Add this up for all other names:

- **One sum by hand** (**calc**): Peace is the fourth of seven, with three neighbors on each side. It reads its own sign, plus 2 × (1/2 + 1/3 + 1/4) = 2.17 others: 3.17 signs on average.
- **For n keys** the sums 1/2 + 1/3 + 1/4 + ... grow like ln n, once for each side. That's the **2 ln n** in the books [[1]](#r1), or 1.39 × log₂ n: 39 % more than the best tree could promise.
- **The exact mean** is 2 × (1 + 1/n) × H − 3 signs, with H = 1 + 1/2 + ... + 1/n. For seven keys that's 2.93, for a million **25.8**. The simple 2 ln n says 27.6. This counts signs. The **depth** in [Binary Trees & Traversals](../binary-trees-traversals/README.md) counts the steps between them, which is one less.

For 1,048,576 shuffled keys the formula says 25.9, and five trees grown by [shapes.c](shapes.c) had 26.3 on average.

It's the same sum as in quicksort, and for the same reason: there the first key of each part is compared with all others of its part, here with all others that pass it.

![Three rows of dots on two logarithmic axes. Shuffled keys stay below 60 levels up to a million. Sorted keys have as many levels as keys. Keys shuffled only within blocks of 100 rise just as steeply, about twenty times lower](./figures/depth.svg)
*Figure 16: The levels of real trees by the order of arrival, computed by shapes.c. Both axes grow by factors.*

**Nearly sorted is still a disaster.** The dots in the middle are sorted lists in which only each 100 neighbors were shuffled, like messages that arrive a little late. Each block is later than all blocks before it, so the tree still grows to the right. A block adds one sign to the rightmost path whenever a key beats all earlier ones of its block, on average 1 + 1/2 + ... + 1/100 = 5.2 times (**calc**). With 16,384 keys that's 164 × 5.2 = 850 levels, and the trees had 868.5. That's 19 times fewer than sorted, but 26 times more than shuffled, and it doubles whenever the number of keys doubles.

**And the longest way?** The average hides it. Count how many of the million keys can be expected on each level:

![A curve of the expected number of keys per level on a logarithmic axis. It doubles until level 10, reaches its top near level 26 and falls below one key at level 53](./figures/levels.svg)
*Figure 17: On average a search ends near level 26. The curve falls below one key at level 53, and around there the trees end. Computed by shapes.c.*

- **Read the end of the curve.** On level 52 there are 1.35 keys to be expected, on level 53 only 0.63. If the mean is 0.63, at most 63 of 100 trees can have a key there. The trees with 1,048,576 keys had 50.2 levels on average.
- **The formula behind it**: deep down, level k holds about (2 ln n)ᵏ / (k! × n) keys. Set k = c × ln n and ask where this becomes 1. What remains is c × ln(2e / c) = 1, and c = **4.311** [[2]](#r2). Reed gave the next terms: 4.311 ln n − 1.953 ln ln n, plus or minus a constant [[3]](#r3). For a million, 4.311 ln n alone says 59.6, and with the second term 54.4 (**calc**). So the famous number is a limit for huge n, and an estimate that's too high for a real tree.
- **All of this holds only for shuffled keys, and before the first deletion.**

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3). Program: [shapes.c](shapes.c)

<a id="ed-16"></a>
## `ED-16` Hibbard Deletion
<!-- Expected Depth |  | Why a fair-looking rule for deleting slowly bends the tree -->
The deletion with the next key is named after Thomas Hibbard and his paper of 1962 [[4]](#r4)[[5]](#r5). It keeps the rule. Does it also keep the shape? Take a shuffled tree and let one key go and a new one come, again and again. The number of keys stays the same.

![Two curves for 2,048 keys over the number of exchanges. Always taking the next key, the average first falls a little, then climbs from 14 to about 20 signs. Taking turns, it falls below 12 and stays there](./figures/hibbard.svg)
*Figure 18: One line of the program makes the difference. Computed by hibbard.c, average of only two trees, so the small waves are chance.*

- **First it gets better, then worse.** With 2,048 keys the average rises to 19.4 signs after 2 × 2,048² = 8.4 million exchanges. An early study stopped too soon and saw only the first part. Jeffrey Eppinger went on in 1983 and found the turn [[5]](#r5). For 2,048 keys he measured ways that are 49 % longer in the end than in a shuffled tree, counted in links.
- **Why?** The rose that takes the place always comes from the right side. So the right sides lose keys, the sign at the fork moves toward later names, and the tree leans to the left.
- **The control run**: let the next and the previous key take turns. Then the lean is gone, and the tree even gets better than a shuffled one, 11.7 signs. Eppinger saw this too.
- **Does it matter?** The bend needs about n² exchanges. For a million keys that's 10¹², and at 1,000 a second that takes 32 years (**calc**). Eppinger himself expected little effect in practice. A sorted delivery does more harm in one morning. What stays is the lesson for a test: a short run would have praised this deletion.

Sources: [[1]](#r1)[[4]](#r4)[[5]](#r5). Program: [hibbard.c](hibbard.c)

<a id="mh-17"></a>
## `MH-17` Bytes & Cache Lines
<!-- Memory & Time | What one sign costs | Eight nodes in memory, and the lines that a search touches -->
Here is the garden with Lady Emma, as a C program holds it, nodes side by side in the order of arrival. Each field has 8 bytes. The last three are always zero here, so only five are printed. The smallest byte comes first: `2800000080` is the address 0x8000000028.

```text
$ python3 bytes.py
address       key          value        left         right        count
0x8000000000  3200000000  0032000090  2800000080  5000000080  0800000000
0x8000000028  1e00000000  001e000090  7800000080  a000000080  0400000000
0x8000000050  4600000000  0046000090  c800000080  f000000080  0300000000
0x8000000078  1400000000  0014000090  0000000000  0000000000  0100000000
0x80000000a0  2800000000  0028000090  1801000080  0000000000  0200000000
0x80000000c8  3c00000000  003c000090  0000000000  0000000000  0100000000
0x80000000f0  5000000000  0050000090  0000000000  0000000000  0100000000
0x8000000118  2300000000  0023000090  0000000000  0000000000  0100000000
search 35:  node 50 line 0  node 30 line 0 and 1  node 40 line 2  node 35 line 4  found
search 65:  node 50 line 0  node 70 line 1  node 60 line 3  not here
50 is deleted. Two nodes change, here in []. The root link was 0x8000000000 and is 0x80000000c8
address       key          value        left         right        count
0x8000000050  4600000000  0046000090 [0000000000] f000000080 [0200000000]
0x80000000c8  3c00000000  003c000090 [2800000080][5000000080][0700000000]
```

![Five lines of 64 bytes with eight nodes of 40 bytes. The nodes 50, 30, 40 and 35 are colored. They touch lines 0, 1, 2 and 4. Node 30 crosses the border between lines 0 and 1](./figures/lines.svg)
*Figure 19: The search for 35 needs four of the five lines. The eight keys alone would fit into one.*

- **Follow a link**: 50 lies at `0x8000000000`. Its left link is `0x8000000028`, 0x28 = 40 bytes further on: node 30, the second one planted.
- **A node can cross a border.** In 30 the key lies in line 0 and the right link in line 1. With 40 bytes per node, 3 of 8 nodes have their key and their right link in different lines (**calc**). If the key and both links come first and the value after them, it's 2 of 8. That's why programs put the fields that a search reads side by side.
- **The deletion** writes the four links of the slow motion and two counts. The bytes of 50 are still there afterwards. If another part of the program kept a link to it, it still works for a while, and shows an old garden. In C this is one of the hardest faults to find.
- **Only the key matters for the way.** Of each line of 64 bytes that arrives, the search uses 16: one key and one link.

<a id="mh-18"></a>
## `MH-18` Time per Search
<!-- Memory & Time |  | Tree, sorted array, hash table and wide nodes, measured up to a million keys -->
Twenty-six signs or twenty looks: that sounds nearly equal. Is it? (The tree measured here got 27.5 on average, a little more than expected.)

```text
$ python3 bench.py
one addition after another: 0.41 ns = 1 cycle
     keys   tree   array   table    wide  ns per search | signs in the tree, ns each | tree   array  ns to exchange a key
      100   31.7    26.9     5.1    44.6                |       7.1             4.5 |   60      83
     1000   49.1    37.2     7.0    63.6                |      11.8             4.2 |   99     209
    10000   82.8    52.8    11.2    82.7                |      16.2             5.1 |  184    1491
   100000  150.8    88.0    17.1   100.0                |      21.8             6.9 |  336   18904
  1000000  633.3   232.9   116.2   200.4                |      27.5            23.0 | 1256  198200
```

![Dots for four structures from 100 to a million keys, both axes logarithmic. The hash table is lowest everywhere. Tree, array and wide nodes lie close together for small sizes, and at a million the tree is far above the others](./figures/time.svg)
*Figure 20: The time of one search if each one waits for the answer of the one before. Measured by bench.c on LAB-MAC, fastest of 60 rounds in which the four take turns.*

- **What was compared.** The same shuffled keys of 8 bytes and the same questions for all four, and all keys that are asked for exist. The tree has nodes of 40 bytes in the order of arrival. The hash table has at most half of its places filled. "Wide" is a tree with 16 keys side by side in each node of 128 bytes, so 17 ways lead on. Every answer was checked.
- **A sign gets more expensive as the tree grows**: 4.5 ns with 100 keys, 23.0 ns with a million. The small tree fits into the cache. The large one has 40 MB, more than three times the L2 cache of 12 MiB. The signs near the root are read by every search and stay in the cache, the later ones often come from main memory.
- **The array is smaller, and with many keys it's faster**: a million keys are 8 MB and fit into L2. It needs 232.9 instead of 633.3 ns.
- **But changing it is expensive.** To take one key out and put another one in, the array moves half of its values twice, 8 MB in all: 198,200 ns. The tree walks down twice and needs 1,256.
- **Wide nodes need fewer signs**: five levels for a million keys, since 16 × (1 + 17 + 17² + 17³ + 17⁴) = 1.4 million. At this size they're much faster than the tree. With up to 10,000 keys they gain nothing: there no sign is far away, and each node still costs 16 comparisons. The sorted array is clearly faster than they are up to 10,000 keys. From 100,000 on the gap is too small for a conclusion.
- **How exact is it?** Other programs were running on the computer. The values are the smallest of many short runs and move by some percent from day to day. Don't build on gaps under a third.

![A drawer of an old library catalog with a brass frame. The label says HOUSEA and, below it, HOW TO L. The next drawer begins with HOW TO M](./figures/catalog-drawer.jpg)
*Figure 21: A sign with more than two ways. This is drawer 741, and with forks of two you'd need ten decisions to choose among so many. In front of the cabinet one look at a row of labels does it. Card catalog of the Indiana State Library. Photo: TBurmeister (WMF), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Card_catalog_at_the_Indiana_State_Library_-_headings_Housea_through_How_to_L.jpg). Scaled down, lower part cut off.*

**What follows.** If a sign is far away, ask it for more than one decision. Rust's `BTreeMap` does this in memory. Its manual says why: a search tree with one key per node is best in theory, because it needs the fewest comparisons, but there every single comparison should be a cache miss [[6]](#r6). On a drive a sign costs a thousand times more, so a node there holds hundreds of keys: [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md).

Sources: [[6]](#r6). Program: [bench.c](bench.c)

<a id="cc-19"></a>
## `CC-19` Contradicting Comparisons
<!-- Comparisons | The fault that takes hours | How a key can be in the tree and nobody finds it, and how to track that down -->
"Étoile" was lost because two people used two alphabets. The same happens in a program when its comparison contradicts itself. The tree trusts it blindly. No error is raised, and the fault shows days later, as one booking that "disappears".

**Two kinds of time.** On October 25, 2026, the clocks in Berlin went back from 3:00 to 2:00, so the hour from 2 to 3 happened twice. Python compares two times of the **same** zone by what the clock shows, and two times of **different** zones by the real moment. PEP 495, the document that defines this, keeps the first rule so that old programs get the same results as before. It admits that the two rules together can be paradoxical, and shows it with differences between times [[7]](#r7). Now take three times:

![A time line in UTC with a at 0:30, b at 0:50 and c at 1:10. Above it the Berlin clock shows 2:30 for a and 2:10 for c. Arrows: a is before b, b is before c, and c is before a](./figures/circle.svg)
*Figure 22: Each single comparison has a reason. Together they form a circle, and a circle has no first element.*

```text
$ python3 two_times.py
a 2026-10-25T02:30:00+02:00 = 00:30 UTC
b 2026-10-25T00:50:00+00:00 = 00:50 UTC
c 2026-10-25T02:10:00+01:00 = 01:10 UTC
a < b: True | b < c: True | c < a: True
arrive as a b c -> in order c a b
arrive as b a c -> in order a b c
arrive as c a b -> in order b c a
a is called off. In the garden: c b | can't be found: c
circles: ['a b c', 'b c a', 'c a b']
all in UTC, circles: [] | in order: 00:30 00:50 01:10
nan, 1, 2 planted. In the garden: nan
1, nan, 2 planted. In the garden: 1.0 2.0
```

- **The same three times stand in a different order each time**, depending on who came first.
- **Lost after a deletion.** At first each time can be found, because the search makes the same turns as the insertion did. Then a is called off, and b takes its place. c stands on the left of b, but the comparison says b < c. So the search turns right, and c is gone. A tree that repairs its shape moves signs all the time, so there it happens even without a deletion.
- **NaN** ("not a number", the result of 0/0 in many languages) is neither smaller nor larger nor equal to anything. Our program takes "neither" for "already here". With NaN at the root, every later key vanishes without a message.

**How to find it.** Two checks, both in the program above:

```python
def lost(root):                                           # everything that stands there and can't be found
    return [name for name in in_order(root) if find(root, name) is None]

def circles(things):                                      # x before y, y before z, but z before x (or equal to it)
    return [(x, y, z) for x, y, z in permutations(things, 3) if x < y and y < z and not x < z]
```

`lost` asks the tree for each of its own keys. If one can't be found, either the comparison is at fault or a key was changed while it stood in the tree. `circles` tells which: it tries all triples of a few dozen suspicious keys, without any tree. Take keys from the edges: the hour that happens twice, empty values, the largest numbers.

| Cause | Example | Cure |
|---|---|---|
| Two rules in one comparison | clock time and real moment | turn all keys into **one** form before they go in, here UTC |
| A value outside of the order | NaN | refuse it at the door, or give it a fixed place. Java's `Double.compare` puts NaN above all other numbers [[8]](#r8) |
| Subtraction as comparison | `a - b` with 32 bits: 2,000,000,000 − (−2,000,000,000) comes out as −294,967,296 in Java. In C the result isn't defined at all | compare with `<` and `>` |
| Two versions of the rule | the alphabet of a new system release | build the tree again when the rule changes |
| The key was changed inside the tree | a price is corrected in place | take the entry out, change it, put it in again |

The languages leave the damage open. The C++ standard demands a consistent order (a "strict weak ordering") for its ordered collections [[9]](#r9). Rust's manual lists for a key that's changed inside a `BTreeMap`: panics, incorrect results, aborts, memory leaks, and loops that never end [[6]](#r6).

Sources: [[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9). Program: [two_times.py](build/two_times.py)

<a id="rc-20"></a>
## `RC-20` FreeBSD's tsearch, December 2015
<!-- Real Cases | Two trees that were replaced | A function of the C library that needed a minute for 100,000 sorted keys -->
Every C library on a Unix system can have a function called `tsearch`. The standard POSIX describes it as a way to "manage a binary search tree" [[10]](#r10). It says nothing about the shape.

**What people saw.** Ed Schouten, a FreeBSD developer, put 100,000 keys in sorted order into such a tree. It took about one minute on his system [[11]](#r11).

**What happened inside.** The library made no attempt at all to keep the tree in shape, he writes, and most other BSD systems didn't either. Sorted keys make one path. Key number i is compared with the i − 1 keys before it, together 100,000 × 99,999 / 2 = 5.0 billion comparisons. In 60 seconds that's 12 ns for each (**calc**).

![A path of sorted keys. Key 5 is compared with the four before it, key 100,000 with 99,999. Below it two bars: 60 seconds before the change, 0.015 seconds after it](./figures/chain.svg)
*Figure 23: Each new key walks past all others. Times as given in the commit.*

**What was changed.** On December 22, 2015, he replaced it by a tree that repairs its shape after each insertion and deletion. The same 100,000 keys then took 0.015 seconds. He names two libraries that already did better: glibc with a red-black tree and musl with an AVL tree. Both kinds repair their shape.

**Is it over?** Not everywhere. Apple's published C library still contains the old function: its comment names Algorithm T from Donald Knuth's book, the plain search tree of this page [[12]](#r12). Whether a system still runs it can be counted. This is how often `tsearch` calls the comparison on LAB-MAC with macOS 27.3:

```text
$ python3 tsearch.py
     keys   comparisons, sorted   comparisons, shuffled
     1000                499500                   12429
     5000              12497500                   70876
    20000             199990000                  333496
```

1,000 sorted keys need 1,000 × 999 / 2 = 499,500 comparisons, exactly the sum of the chain. With 20,000 it's 600 times as many as in shuffled order. So this version doesn't repair the shape. Other versions weren't tried, and no time was measured.

**In the garden**: the nursery's delivery note came in alphabetical order, and the gardener's handbook never promised that the paths would be short. Before you use an ordered collection, look for one word in its manual: does it guarantee log n, or does it only say "tree"? If it says nothing, test it with sorted keys.

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12). Program: [tsearch.c](tsearch.c)

<a id="rc-21"></a>
## `RC-21` Linux 6.1 and the Maple Tree
<!-- Real Cases |  | Why the kernel gave up a search tree that kept its shape -->
Linux keeps a list for each program of which areas of memory it uses: the program itself, its libraries, its stack. Such an area has a start and an end. When a program touches an address, the kernel may have to find the area that it lies in ([Virtual Memory & Paging](../../../operating-systems-virtualization/memory-management/virtual-memory-paging/README.md)).

**How it was.** Up to version 6.0 the areas stood in a search tree with two ways per node, sorted by address. It was a red-black tree, which repairs its shape, so sorted arrivals were no problem. Each node also carried a note about its subtree, as in [OQ-10](#oq-10): the largest free gap, for the question "where is room for a new area?" And because walking from area to area was slow, all of them hung on a second chain of links to the next and previous one [[13]](#r13).

**What people saw.** LWN reported in 2021 what the developers disliked: such trees don't support ranges well, they're hard to read without a lock because one repair changes several nodes, and walking through them is inefficient [[14]](#r14).

**What was changed.** Version 6.1 brought the **maple tree**, by Liam Howlett and Matthew Wilcox. It's a relative of the B-tree. A node has at most 256 bytes. It has up to 16 entries at the lowest level and 10 ways in the nodes above, where it also keeps the gaps [[14]](#r14)[[15]](#r15). The commit "mm: remove rb tree" took the old tree out [[16]](#r16).

![Left ten forks one below the other, each on its own line of memory. Right three wide nodes with ten ways each and sixteen at the bottom](./figures/maple.svg)
*Figure 24: The way to the farthest of 1,000 areas. With two ways per node it leads through at least ten nodes. With full wide nodes three are enough, since 10 × 10 × 16 = 1,600 (**calc**).*

**What it brought.** Less than one might think in speed alone. The note with which Andrew Morton handed the change on calls the tree apparently slightly more efficient in its own right. The main aim was to make work possible that reduces the waiting for one lock, `mmap_lock` [[17]](#r17). The first tests from 2021 were mixed: some small ones got faster, a smaller number slower [[14]](#r14).

**What it cost.** In 2023 a hole became known under the name StackRot, in versions 6.1 to 6.4. When a stack grew, the new tree could replace a node while the program held only the read lock. The old node was thrown away as soon as all readers of one special kind (RCU) had left. But these readers had announced themselves only with the read lock, so the node could vanish under them. A user without rights could take over the kernel this way. The repair makes the growing stack take the write lock [[20]](#r20). It's in 6.1.37, 6.3.11 and 6.4.1, since July 1, 2023 [[18]](#r18).

**In the garden**: no path could get longer than about twice the shortest possible. What was missing were signs that send you on in ten or sixteen directions at once, and a way to change a sign while visitors are walking.

Sources: [[13]](#r13)[[14]](#r14)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)[[20]](#r20)

# Build your own
The garden in five short programs. Each one imports the ones before it, so put them all into one folder. You need Python 3.9 or later and nothing else. Open a terminal, go to the folder with `cd`, ask `python3 --version`, and start a step with `python3 step1.py`.

<a id="by-22"></a>
## `BY-22` The Garden in Five Steps
<!-- Build Your Own | From one loop to a tested tree | Plant, find, walk, delete, ask for ranges and ranks, and compare everything with a list -->
**Step 1: plant and find** is the program in [SO-06](#so-06), and `path` is its whole idea. Save it as `step1.py`. The outputs of the other steps stand in Level 2 too, next to their pictures.

**Step 2: walk and look around.** `in_order` keeps the roses that it still has to come back to in a list of its own. `yield` hands out one name and pauses there until the next one is wanted. `next_name` and `previous_name` remember the last candidate. Output in [SO-07](#so-07).

```python
# All names in order, and the neighbors of any name. python3 step2.py
from step1 import FIRST, find, garden

def in_order(root):                                       # left side, the rose itself, right side
    waiting = []                                          # roses whose left side we're in
    while waiting or root:
        while root: waiting.append(root); root = root.left
        root = waiting.pop()
        yield root.name
        root = root.right

def next_name(root, name):                                # the first name later than this one
    best = None
    while root:
        if name < root.name: best, root = root, root.left      # a candidate: is there an earlier one?
        else: root = root.right
    return best and best.name

def previous_name(root, name):                            # the mirror image
    best = None
    while root:
        if name > root.name: best, root = root, root.right
        else: root = root.left
    return best and best.name

if __name__ == "__main__":
    root = garden(FIRST + ["Lady Emma"])
    print(*in_order(root), sep=", ")
    for name in "Peace", "Mermaid", "Sally Holmes", "Charlotte":
        print(f"{name:13} previous: {previous_name(root, name)!s:11} next: {next_name(root, name)}")
```

**Step 3: a rose dies.** `lift_next` is the case with two paths. Its `if` covers the special case in which the next name is the right child itself. Output in [SO-08](#so-08).

```python
# A rose dies: no path behind it, one path, two paths. python3 step3.py
from step1 import FIRST, garden
from step2 import in_order

def dig_out(root, name):                                  # returns the rose at the gate
    parent, node = None, root
    while node and node.name != name:
        parent, node = node, node.left if name < node.name else node.right
    if not node: return root                              # not in this garden
    if node.left and node.right: heir = lift_next(node)   # two paths: the next name takes the place
    else: heir = node.left or node.right                  # one path or none: what's behind it moves up
    if not parent: return heir
    if parent.left is node: parent.left = heir
    else: parent.right = heir
    return root

def lift_next(node):
    parent, heir = node, node.right                       # one step right
    while heir.left: parent, heir = heir, heir.left       # then always left
    if parent is not node:
        parent.left = heir.right                          # the heir's own right side stays behind
        heir.right = node.right
    heir.left = node.left
    return heir

def show(root):                                           # the shape on one line
    if not root: return "-"
    return root.name if not (root.left or root.right) else f"{root.name}({show(root.left)} {show(root.right)})"

if __name__ == "__main__":
    root = garden(FIRST + ["Lady Emma"])
    print("before".ljust(21), show(root))
    for name, why in ("Zéphirine", "no path"), ("Mermaid", "one path"), ("Peace", "two paths"):
        root = dig_out(root, name)
        print(f"{name:10} {why:10}", show(root))
    print(*in_order(root), sep=", ")
```

**Step 4: a range.** New is only the line that skips a left side, and the one that stops. Output in [OQ-09](#oq-09).

```python
# All names from one up to, but without, another. The rest isn't read. python3 step4.py
from step1 import FIRST, garden

def between(root, first, last, read=None):                # first <= name < last, in order
    waiting = []
    while waiting or root:
        while root:
            if read is not None: read.append(root.name)
            if root.name < first: root = root.right       # this rose and its whole left side are too early
            else: waiting.append(root); root = root.left
        if not waiting: return
        root = waiting.pop()
        if root.name >= last: return                      # everything still waiting is later
        yield root.name
        root = root.right

if __name__ == "__main__":
    root, read = garden(FIRST + ["Lady Emma"]), []
    print("K to P:", *between(root, "K", "Q", read), sep="  ")
    print("signs read:", *read, sep="  ")
```

**Step 5: numbers on the signs.** Planting and digging change the numbers along their way, and `lift_next` from step 3 stays as it is. Output in [OQ-10](#oq-10).

```python
# A number on every sign: how many roses stand from here on. Then "the k-th name" is one walk. python3 step5.py
from step1 import FIRST, path
from step3 import lift_next

class Rose:
    __slots__ = ("name", "left", "right", "count")
    def __init__(self, name): self.name, self.left, self.right, self.count = name, None, None, 1

def count(node): return node.count if node else 0

def plant(root, name):
    signs = path(root, name)
    if signs and signs[-1].name == name: return root      # already here: no number changes
    for sign in signs: sign.count += 1
    if signs and name < signs[-1].name: signs[-1].left = Rose(name)
    elif signs: signs[-1].right = Rose(name)
    return root or Rose(name)

def dig_out(root, name):
    signs = path(root, name)
    if not signs or signs[-1].name != name: return root   # not here: no number changes
    for sign in signs: sign.count -= 1
    node, parent = signs[-1], signs[-2] if len(signs) > 1 else None
    if node.left and node.right:
        step = node.right
        while step.left: step.count -= 1; step = step.left     # the heir leaves this path
        heir = lift_next(node)
        heir.count = node.count
    else: heir = node.left or node.right
    if not parent: return heir
    if parent.left is node: parent.left = heir
    else: parent.right = heir
    return root

def kth(root, k):                                         # k = 1 is the first name
    while root:
        here = count(root.left) + 1
        if k == here: return root.name
        if k < here: root = root.left
        else: k, root = k - here, root.right              # skip the left side and this rose
    return None

def rank(root, name):                                     # how many names come before this one
    before = 0
    while root:
        if name <= root.name: root = root.left
        else: before, root = before + count(root.left) + 1, root.right
    return before

if __name__ == "__main__":
    root = None
    for name in FIRST + ["Lady Emma"]: root = plant(root, name)
    print("numbers:", *[f"{n} {path(root, n)[-1].count}" for n in FIRST], sep="  ")
    print("5th name:", kth(root, 5), "| before Peace:", rank(root, "Peace"), "| 9th name:", kth(root, 9))
    root = dig_out(root, "Peace")
    print("without Peace:", root.name, root.count, "| 5th name:", kth(root, 5))
```

**Does it work?** A tree has few special cases, but they hide well. So [check.py](build/check.py) tries **all** orders in which up to seven keys can arrive, and deletes each key from each of these trees. After every change it compares the answers with those of a plain sorted list. Then come 30,000 random steps, with a full comparison after every tenth.

```text
$ python3 check.py
5,914 orders, 40,319 deletions: the same as the list
30,000 random steps, 184 names left: the same as the list
```

The numbers can be checked by hand: 1 + 1 + 2 + 6 + 24 + 120 + 720 + 5,040 = 5,914 orders, and 1 × 1 + 2 × 2 + 3 × 6 + ... + 7 × 5,040 = 40,319 deletions.

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | The sorted delivery, and the check that calls a wrong garden right -->
**The sorted delivery** is [sorted_delivery.py](build/sorted_delivery.py), with its output in [SH-11](#sh-11). `middle_first` in it is the cure for keys that are already sorted.

A path isn't only slow. A function that calls itself has one open call per level, and Python stops at about 1,000 of them. In C the program crashes at some depth. So `in_order` keeps its own list, and so should everything that walks through a tree whose shape nobody guarantees:

```python
# Break it: a path isn't only slow. A function that calls itself needs one open call per level. python3 too_deep.py
from step1 import garden
from step2 import in_order

def levels(node): return 1 + max(levels(node.left), levels(node.right)) if node else 0

for roses in 200, 5_000:
    path = garden(range(roses))                           # in the order of the delivery note
    try: answer = levels(path)
    except RecursionError as error: answer = f"RecursionError: {error}"
    print(roses, "roses, levels:", answer)
    print(roses, "roses, in_order with its own list:", sum(1 for _ in in_order(path)))
```

```text
$ python3 too_deep.py
200 roses, levels: 200
200 roses, in_order with its own list: 200
5000 roses, levels: RecursionError: maximum recursion depth exceeded
5000 roses, in_order with its own list: 5000
```

`is_right` below calls itself as well: fine for a test with small trees, wrong for a tree from outside.

**The wrong check.** Its output stands in [SO-05](#so-05). `looks_right` is what most people write first ([wrong_check.py](build/wrong_check.py)):

```python
def looks_right(node):                                    # wrong: it asks only the two children
    if not node: return True
    if node.left and node.left.name >= node.name: return False
    if node.right and node.right.name <= node.name: return False
    return looks_right(node.left) and looks_right(node.right)

def is_right(node, low=None, high=None):                  # right: it keeps every sign on the way
    if not node: return True
    if low is not None and node.name <= low: return False
    if high is not None and node.name >= high: return False
    return is_right(node.left, low, node.name) and is_right(node.right, node.name, high)
```

**The circle of times** is [two_times.py](build/two_times.py), with its output in [CC-19](#cc-19). Move the three times to any day in July: the circle is gone. A test that only uses times in July can't find this fault. On Windows, Python first needs `pip install tzdata`.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Three problems from easy to hard, with programs as answers -->
**1. Easy.** A visitor asks for the last name that isn't later than "Sally Holmes". Write `up_to(root, name)`. What does it answer for "Zzz"?

<details><summary>Answer</summary>

```python
# Exercise 1: the last name that isn't later than the one asked for. python3 ex1.py
from step1 import FIRST, garden

def up_to(root, name):
    best = None
    while root:
        if root.name == name: return name
        if root.name < name: best, root = root.name, root.right    # good, but perhaps there's a later one
        else: root = root.left
    return best

root = garden(FIRST)
for name in "Sally Holmes", "Peace", "Zzz", "Abraham Darby": print(f"up to {name:14}", up_to(root, name))
```

```text
$ python3 ex1.py
up to Sally Holmes   Rosa Mundi
up to Peace          Peace
up to Zzz            Tuscany
up to Abraham Darby  None
```

"Zzz" gives Tuscany and not Zéphirine. A computer stores each letter as a number, and Python compares these numbers: é is 233 and comes after z, which is 122. To a person that's the wrong alphabet, but the garden is consistent: planting and searching use the same rule.

</details>

**2. Medium.** How many names lie in a range? Don't visit them. Use the numbers of step 5, and think of a range that ends before it begins.

<details><summary>Answer</summary>

```python
# Exercise 2: how many names lie in a range, without visiting them. python3 ex2.py
import random
from step5 import plant, rank

def how_many(root, first, last):                          # first <= name < last
    return max(0, rank(root, last) - rank(root, first))

root, names = None, random.Random(20).sample(range(1_000_000), 20_000)
for name in names: root = plant(root, name)
for first, last in (250_000, 750_000), (0, 1_000_000), (min(names), max(names)), (7, 3):
    assert how_many(root, first, last) == sum(first <= name < last for name in names)
    print(first, "to", last, "->", how_many(root, first, last))
```

```text
$ python3 ex2.py
250000 to 750000 -> 9888
0 to 1000000 -> 20000
39 to 999999 -> 19999
7 to 3 -> 0
```

The rank of the end minus the rank of the beginning. Two walks answer it, no matter how many names lie between. The end itself isn't counted, as in step 4, so the third question gives 19,999 and not 20,000.

</details>

**3. Hard.** 10,000 bookings, each with a start and an end. Which ones overlap 14:00 to 14:30 on one day? Sorting by start isn't enough, since a long booking may have begun much earlier. Put the latest end of each subtree on its sign.

<details><summary>Answer</summary>

The whole program is [ex3.py](build/ex3.py). Planting a booking is the walk that you know, and on the way each sign raises its `latest` if the new end is later. The search is the core. `read` only collects the signs for the count at the end.

```python
def overlapping(root, start, end, read):                  # a booking that ends at 14:00 doesn't overlap one from 14:00
    found, todo = [], [root]
    while todo:
        node = todo.pop()
        if not node: continue
        read.append(node)
        if node.latest <= start: continue                 # everything behind this sign is over by then
        if node.start < end:                              # else this one and its right side begin too late
            if node.end > start: found.append((node.start, node.end))
            todo.append(node.right)
        todo.append(node.left)
    return sorted(found)
```

```text
$ python3 ex3.py
found:  12:59 to 14:12  13:02 to 14:22
29 of 10,000 signs read
```

Two questions cut the search short. If everything behind a sign ends too early, skip it whole. If this booking begins too late, so does everything on its right. The program compares 500 random questions with a plain walk through all bookings.

</details>

More to run in this folder: `python3 moments.py`, `python3 shapes.py`, `python3 hibbard.py`, `python3 bytes.py`, `python3 tsearch.py` and `python3 bench.py`. The last five compile a C program with `cc`, and `bytes.py` needs macOS.

# Reference
To look up: what people get wrong, the formulas, the words, and the sources.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right, and what's true -->
| You hear | What's true |
|---|---|
| "A search tree finds everything in log n steps." | Only if its shape is good. Sorted keys give n levels ([SH-11](#sh-11)) |
| "Each node is larger than its left child and smaller than its right one, so the tree is right." | The rule is about whole sides ([SO-05](#so-05)) |
| "My keys aren't sorted, so I'm safe." | A zigzag is as bad as sorted, and with shuffled blocks of 100 the depth still grows in step with n ([ED-15](#ed-15)) |
| "A million shuffled keys need 20 signs." | About 26 on average, and about 50 on the longest way ([ED-15](#ed-15)) |
| "The height is 4.311 ln n." | For a million that says 60, and real trees have about 50 ([ED-15](#ed-15)) |
| "Tree and sorted array are both log n, so equally fast." | At a million keys the array was more than twice as fast to search, and more than a hundred times slower to change ([MH-18](#mh-18)) |
| "It's in the tree, so a search finds it." | Not if the comparison contradicts itself, or if the key was changed inside ([CC-19](#cc-19)) |
| "Random deletions keep a random tree random." | They bend it, but only after about n² exchanges ([ED-16](#ed-16)) |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | Counts to look up, and the topic that explains each word -->
| For n different keys | Value |
|---|---|
| Fewest levels | log₂(n + 1), rounded up |
| Most levels | n |
| Empty links | n + 1 |
| Comparisons to build from sorted keys | n(n − 1) / 2 |
| Signs on average, shuffled | 2(1 + 1/n)H − 3, about 2 ln n |
| Levels, shuffled | 4.311 ln n − 1.953 ln ln n + a constant |
| Range with m answers | m + the signs on two ways down, at most |

| Word | Meaning | Topic |
|---|---|---|
| **Search tree rule** (invariant) | everything left is smaller, everything right is larger | [SO-05](#so-05) |
| **Successor, predecessor** | the next and the previous key | [SO-07](#so-07) |
| **Hibbard deletion** | the next key takes the place of a node with two children | [ED-16](#ed-16) |
| **Floor, ceiling** | the largest key up to x, the smallest from x on | [OQ-09](#oq-09) |
| **Interval tree** | a search tree with the latest end on every sign | [OQ-10](#oq-10) |
| **Strict weak ordering** | a comparison without contradictions, in the words of the C++ standard | [CC-19](#cc-19) |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Sedgewick, Wayne, "Algorithms", 4th edition, section 3.2, Binary Search Trees [link](https://algs4.cs.princeton.edu/32bst/) | `read` |
| <a id="r2"></a>2 | Devroye, "Branching processes in the analysis of the heights of trees", Acta Informatica 24, 1987 [link](https://luc.devroye.org/devroye_1987_branch_process_analysis_height_trees.pdf) | `read` |
| <a id="r3"></a>3 | Reed, "The height of a random binary search tree", Journal of the ACM 50(3), 2003 abstract [link](https://api.crossref.org/works/10.1145/765568.765571) | `read` |
| <a id="r4"></a>4 | Hibbard, "Some combinatorial properties of certain trees with applications to searching and sorting", Journal of the ACM 9(1), 1962 [link](https://doi.org/10.1145/321105.321108) | `lit` |
| <a id="r5"></a>5 | Eppinger, "An empirical study of insertion and deletion in binary search trees", Communications of the ACM 26(9), 1983 [link](https://www.cse.unr.edu/~bebis/CS477/Papers/EppingerCACM83.pdf) | `read` |
| <a id="r6"></a>6 | Rust 1.90.0, `BTreeMap` [link](https://doc.rust-lang.org/1.90.0/std/collections/struct.BTreeMap.html) | `read` |
| <a id="r7"></a>7 | PEP 495, Local Time Disambiguation [link](https://peps.python.org/pep-0495/) | `read` |
| <a id="r8"></a>8 | Java 25, class `Double` [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Double.html) | `read` |
| <a id="r9"></a>9 | Working draft of the C++ standard, N5008, containers [link](https://raw.githubusercontent.com/cplusplus/draft/n5008/source/containers.tex) | `read` |
| <a id="r10"></a>10 | POSIX.1-2024, `tsearch` [link](https://pubs.opengroup.org/onlinepubs/9799919799/functions/tsearch.html) | `read` |
| <a id="r11"></a>11 | FreeBSD, commit 459d04a5, "Let tsearch()/tdelete() use an AVL tree", December 22, 2015 [link](https://github.com/freebsd/freebsd-src/commit/459d04a5eecbe8ea330ef9c6cbba6392b16d317e) | `read` |
| <a id="r12"></a>12 | Apple, Libc, `tsearch.c` [link](https://raw.githubusercontent.com/apple-oss-distributions/Libc/71bbe350ab79eef58113991d817ccc6165061a64/stdlib/FreeBSD/tsearch.c) | `read` |
| <a id="r13"></a>13 | Linux 6.0, `mm_types.h`, `struct vm_area_struct` [link](https://raw.githubusercontent.com/torvalds/linux/v6.0/include/linux/mm_types.h) | `read` |
| <a id="r14"></a>14 | LWN, "Introducing maple trees", February 2021 [link](https://lwn.net/Articles/845507/) | `read` |
| <a id="r15"></a>15 | Linux 6.1, `maple_tree.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.1/include/linux/maple_tree.h) | `read` |
| <a id="r16"></a>16 | Linux, commit 524e00b3, "mm: remove rb tree", September 2022 [link](https://github.com/torvalds/linux/commit/524e00b36e8c547f5582eef3fb645a8d9fc5e3df) | `read` |
| <a id="r17"></a>17 | Linux, commit 27bc50fc, merge of the memory management changes for 6.1 [link](https://github.com/torvalds/linux/commit/27bc50fc90647bbf7b734c3fc306a5e61350da53) | `read` |
| <a id="r18"></a>18 | "StackRot", report on the list oss-security, July 5, 2023 [link](https://www.openwall.com/lists/oss-security/2023/07/05/1) | `read` |
| <a id="r19"></a>19 | Java 25, class `TreeMap` [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeMap.html) | `read` |
| <a id="r20"></a>20 | Linux, commit 9471f1f2, "Merge branch 'expand-stack'" [link](https://github.com/torvalds/linux/commit/9471f1f2f50282b9e8f59198ec6bb738b4ccc009) | `read` |
