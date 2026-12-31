<!-- HP-05.13 | deep | M -->
# Composition
`HP-05.13` [Low-Level Design](../../README.md) › Object-Oriented Design › Class Relationships · about 67 minutes

Composition means that a thing is built out of parts that belong to it alone: a boat and its stove, an order and its lines. The whole makes its parts, changes them, takes them along and throws them away. Getting this wrong is behind some of the most expensive mistakes in software: two owners for one part, or a part that somebody still uses after the whole is gone. After this page you can say of every "has a" in a program who cleans up and who may change it, copy and move such an object safely, and find out why deleting one customer from a large shop can take almost a minute.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md). **Leads to**: [Composition Over Inheritance](../../coupling-cohesion/composition-over-inheritance/README.md), [Composite](../../structural-patterns/composite/README.md), [Aggregates](../../../system-design/domain-driven-design/aggregates/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">What Belongs to the Boat?</a></td><td>Why "it has a stove" and "it has a guitar" are two different sentences</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Families, One Stove</a></td><td>What goes wrong when a copy only says where the original is</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Sweep at the Empty Berth</a></td><td>Why a note about a part gets wrong when the whole moves, and why the hull comes last</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Boat to the Program</a></td><td>The same questions inside a computer, their nine words, and where you met them today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Ownership -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Ownership</h3>
    <h8>Who frees it, who changes it</h8></td>
    <td nowrap><code>OW-05</code></td><td><a href="#ow-05">Owner or Reference</a></td><td>How to tell a part from a note, and how each language writes it</td></tr>
    <tr><td nowrap><code>OW-06</code></td><td><a href="#ow-06">Changes Through the Whole</a></td><td>Why visitors get copies, and how one returned list breaks the total</td></tr>
    <tr><td nowrap><code>OW-07</code></td><td><a href="#ow-07">Shallow & Deep Copy</a></td><td>What "order again" must copy, and what it must share</td></tr>
    <tr><td nowrap><code>OW-08</code></td><td><a href="#ow-08">Move</a></td><td>How the parts get a new owner without being copied</td></tr>
    <tr><td nowrap><code>OW-09</code></td><td><a href="#ow-09">Cleanup in Reverse Order</a></td><td>Who takes out the gas bottle, in C++, Java and Python</td></tr>
    <tr><td nowrap><code>OW-10</code></td><td><a href="#ow-10">When a Part Becomes a Thing of Its Own</a></td><td>How to notice that the stove needs its own service book</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 29 minutes</td></tr>
    <!-- Memory -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Memory</h3>
    <h8>Where the bolts are</h8></td>
    <td nowrap><code>MB-11</code></td><td><a href="#mb-11">The Third Line</a></td><td>Why one more blanket makes an old note wrong, in slow motion</td></tr>
    <tr><td nowrap><code>MB-12</code></td><td><a href="#mb-12">An Order in Bytes</a></td><td>What "inside" means in C++, and why Java needs seven blocks for the same order</td></tr>
    <tr><td nowrap><code>MB-13</code></td><td><a href="#mb-13">Adding Up a Million Orders</a></td><td>How much faster parts inside the whole are read, and when it doesn't matter</td></tr>
    <!-- Lifetime & Size -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lifetime & Size</h3>
    <h8>Beginning, end and growth</h8></td>
    <td nowrap><code>LS-14</code></td><td><a href="#ls-14">Half-Built Wholes</a></td><td>What happens to the first two parts when the third one can't be built</td></tr>
    <tr><td nowrap><code>LS-15</code></td><td><a href="#ls-15">Back References</a></td><td>How a line can know its order without owning it</td></tr>
    <tr><td nowrap><code>LS-16</code></td><td><a href="#ls-16">Large Wholes & Locks</a></td><td>What to do when one order owns 40,000 lines and thirty people work on it</td></tr>
    <!-- In the Database -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>In the Database</h3>
    <h8>Parts as rows</h8></td>
    <td nowrap><code>DB-17</code></td><td><a href="#db-17">ON DELETE CASCADE</a></td><td>How a database deletes the parts, and what it costs with and without an index</td></tr>
    <tr><td nowrap><code>DB-18</code></td><td><a href="#db-18">A Delete That Takes Almost a Minute</a></td><td>How to find a cost that the plan doesn't show</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two owners who had to change</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">GitLab's Loose Foreign Keys, 2022</a></td><td>Why a company replaced cascading deletes with a list and a helper</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Chromium's MiraclePtr, 2022</a></td><td>What to do with thousands of old notes that nobody can check any more</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From the box to the proof</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">An Order That Counts Its Parts</a></td><td>Four steps: own, count, copy and move, prove</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It</a></td><td>Freed twice, used too late, never freed: in Python and in C++</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Four tasks from a split order to a slow delete, with complete answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">Common Mistakes</a></td><td>What people believe about parts and owners, and what's true</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>Every term with its picture from the harbor</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A houseboat is sold, and somebody asks what belongs to it. No computer needed.

<a id="id-01"></a>
## `ID-01` What Belongs to the Boat?
<!-- The Idea | A scene | Why "it has a stove" and "it has a guitar" are two different sentences -->
In April, Ludivine and Dmitri sell their houseboat. Marit wants to buy it, and she asks the simplest question in the world: "What belongs to it?"

![A black houseboat with red stripes and a wheelhouse lies on dry ground at a wooden footbridge. On its deck stand two green garden chairs and a red bottle, beside it red cloths hang on a line](./figures/houseboat.jpg)

*Figure 1: A houseboat on the English coast. Try Marit's question on the picture: the wheelhouse surely belongs to the boat. And the garden chairs, the footbridge, the solar panels? Nobody can see that from the outside. Photo: Acabashi, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Shoreham-by-Sea_houseboat_%27Rebus_Stone%27,_Riverside_Moorings,_West_Sussex.jpg). Scaled down.*

They walk through the boat together. The stove is bolted to the floor, so it belongs to the boat. The bunk too. The guitar on the bunk belongs to Obi from the next boat. The bicycle on the roof is rented. And the thick cable to the quay belongs to the harbor.

![A houseboat at berth 4. Inside are a stove and a bunk, both bolted. On the bunk lies Obi's guitar, on the roof stands a rented bicycle, and a cable leads to the harbor's post on the quay](./figures/belongs.svg)

*Figure 2: The boat "has" all five things. Only the stove and the bunk are bolted to it, and only they go wherever the boat goes.*

So Ludivine writes two lists. The first says **what's bolted to the boat**. The second says **what's only here**, and whose it is.

Then the boat is sold, and that takes a minute. Nobody carries the stove out and in again. One sheet of paper gets another name, and with the boat goes everything that's bolted to it. Obi takes his guitar home, and he'd have been angry if the paper had sold it too.

The two lists answer two questions about each thing: **who gets rid of it when the time comes, and who may change it?** For the stove both answers are "the owner of the boat". For the guitar both are "Obi". Why is Ludivine so careful about it? Because of what happened last October.

<a id="id-02"></a>
## `ID-02` Two Families, One Stove
<!-- The Idea |  | What goes wrong when a copy only says where the original is -->
Last October Obi had a boat of his own built. "Exactly like Ludivine's," he told the carpenter. The carpenter made a drawing, and to save work he wrote on it: "stove: see Ludivine's boat". It was true, and it was short.

![Three pictures. The carpenter's drawing says stove: see Ludivine's boat. On the first cold evening Obi and Ludivine stand in front of the same stove. Obi turns it off when he leaves, and Ludivine's boat is cold](./figures/one-stove.svg)

*Figure 3: The drawing looks like a second boat, but there's only one stove. What Obi does with "his" stove, he does with Ludivine's.*

Until it got cold, nobody noticed anything. Both boats "had a stove", and both drawings were right. Then two families stood in front of one stove, and whatever one family changed, the other one found. The worst was still to come: had Obi's boat been broken up one day, the workers would have followed the drawing and taken out "its" stove. **One part had two owners, and both of them believed they were the only one.**

![Two pictures. The new drawing lists a stove of its own, new, and says guitar: Obi's, as before. In the evening each boat has its own fire](./figures/own-stove.svg)

*Figure 4: The cure. What's bolted is built once more. What belongs to somebody else is only written down once more: nobody builds Obi a second guitar.*

Obi went to a second carpenter, who asked for the two lists and went through them line by line. A stove like that one, but a new one. A bunk like that one, but a new one. And for the things that are only here, a note is enough.

<a id="id-03"></a>
## `ID-03` The Sweep at the Empty Berth
<!-- The Idea |  | Why a note about a part gets wrong when the whole moves, and why the hull comes last -->
In June, Marit has a third cabin built. Now her boat is too long for berth 4, so it moves to berth 9, which has more room. The stove moves with it, bolted as it is.

Nobody told Yusuf, the chimney sweep. In his notebook stands: "stove: berth 4, first door on the left".

![Three pictures. Yusuf notes stove, berth 4, first door on the left. Marit's boat gets a third cabin and moves to berth 9. Yusuf stands at berth 4 and looks at water](./figures/sweep.svg)

*Figure 5: Yusuf's note was right on the day he wrote it. He wrote down the place of a part, and the whole has moved since.*

So Yusuf writes a better note. It doesn't name a place any more, but the owner. She always knows where her boat is.

![Two pictures. Yusuf's new note says stove: Marit's boat, ask Marit. Marit answers that it's at berth 9 and takes him along](./figures/sweep-cure.svg)

*Figure 6: The way to a part leads through its whole. The whole moved the part, so it knows the new place.*

Meanwhile, at the end of the quay, lies an old barge that nobody can save. Dmitri takes it apart, and his first helper reaches for the big saw, to begin with the hull. "Stop," says Dmitri. "Backwards!" When the barge was built, the hull came first, then the stove, then the gas bottle that feeds it, and last the cable. Each part was put in when the ones it needs were already there. So he takes them out the other way round: **cable, gas bottle, stove, hull**. Whoever starts with the hull gets wet, and with the gas still connected it can even bang.

![Two rows of four parts. Building goes from hull to stove, gas bottle and cable. Breaking up goes from cable to gas bottle, stove and hull](./figures/backwards.svg)

*Figure 7: What was put in last goes out first. At each moment every part still has everything that it needs.*

<a id="id-04"></a>
## `ID-04` From the Boat to the Program
<!-- The Idea |  | The same questions inside a computer, their nine words, and where you met them today -->
A program is full of wholes with parts. Marit's boat needs a kettle, two blankets and firewood, so she orders them in the harbor's online shop. In the shop's computer there's now an order, number 1007, and it has three lines. The lines are bolted to it: without the order, "2 blankets" means nothing. The order also has a customer, Marit. But she's only noted there, like the guitar. If the order is deleted, the lines go, and Marit stays.

![Order 1007 as a box. Inside are its address and three lines: kettle, blanket and firewood. Outside, connected by dashed arrows, are the customer Marit and the shop's product list](./figures/program.svg)

*Figure 8: Marit's order, drawn like the boat. What's inside the box lives and dies with it. The dashed arrows are notes about things that belong to somebody else.*

| At the harbor | In the program | In one sentence |
|---|---|---|
| The boat | **Whole**, or owner | The object that makes its parts and is responsible for them. |
| The bolted stove | **Part** | It belongs to exactly one whole. |
| "Bolted to" | **Composition** | One owner: the part is changed through it and goes when it goes. |
| The guitar: "Obi's" | **Reference** | A note that says where something is. This one leads to something that belongs to somebody else. |
| Another name on the paper | **Move** | The parts get a new owner, and nobody copies them. |
| "See Ludivine's boat" | **Shallow copy** | A second whole with notes that lead to the same parts. |
| A new stove like that one | **Deep copy** | A second whole with parts of its own. |
| Taking out the gas bottle | **Cleanup** | What has to be done before a part disappears. |
| Yusuf's old note | **Dangling reference** | A note about a place where the part no longer is. |

- **Where the picture stops being true.** Yusuf sees at once that there's water at berth 4. A program doesn't look. It goes to the old place, takes whatever lies there now, and calls it "stove". That may be the old value, a part of a stranger's order, or nothing sensible, and often nobody notices for a long time. And copying a stove takes a carpenter a week, while a computer copies a line in a few billionths of a second. So programs copy often, and by accident too.
- **Where you've met it.** Delete a photo album on your phone: on most phones the photos stay, because the album only refers to them. Delete a text message, and its words are gone, because they're part of it. Some apps ask "Delete the folder and everything in it?". That's Marit's question.
- **The same word, another question.** You may hear engineers say "prefer composition over inheritance". Inheritance makes a new kind of thing by extending an old one: a sailboat is a boat with a sail. The advice is about which way to build new kinds of things, and it has [its own page](../../coupling-cohesion/composition-over-inheritance/README.md). This page is about who owns the parts.

**In one breath**: "It has a" can mean two things: bolted to it, or only here. What's bolted has one owner, who changes it, takes it along and clears it away in the end, last in and first out. What's only here is a note, and a note doesn't notice when the thing moves or disappears.

How do you write "bolted" in a program, when every variable looks the same?

# Level 2: How it works
The harbor shop has grown: ten million orders and thirty million lines. Nobody walks through and looks at the bolts any more, so the program itself has to know what belongs to what.

**Words of this level.** A **class** is the form from which **objects** are made, and an object keeps its values in **fields**. A **reference** is the value that says where an object is. A **method** is a function that belongs to a class. An **array** is a row of values directly side by side, and a **list** is an array that can grow. **Memory** is a long row of numbered places in which a running program keeps its values, and each place holds one **byte**, a number from 0 to 255. To **free** something means to give its places back, so that they can be used for something else. The bytes often stay there until somebody writes over them. In C++ a reference is often a **pointer**, simply the number of the place. A **destructor** is a function that runs by itself when an object comes to its end. A **lock** lets only one part of a program work on a thing, and the others wait. A **database** stores data in **tables** on disk, a **row** is one entry of a table, and **SQL** is the language in which you ask it. Money is counted in **cents**, as whole numbers.

The way of one order, from birth to deletion:

1. The shop makes order 1007 with a note about its customer, Marit.
2. Marit adds lines. The order makes each one and is the only one who holds it.
3. The shop asks for the total. The order goes through its lines and answers 116.00.
4. The order goes to the packing program. It gets a new owner, and its lines go along.
5. Next winter Marit clicks "order again". Order 1008 gets three new lines with the same values, and a note about the same customer.
6. One day 1007 is deleted. Its lines go with it. Marit and 1008 stay.

![Order 1007 as objects. Solid arrows lead from the order to its address and its list of lines, and from there to three lines. Dashed arrows lead to the customer Marit and to the products](./figures/objects.svg)

*Figure 9: Solid means owned, dashed means only noted. If the order goes, everything on a solid arrow goes too.*

## Reference order
| Parameter | Value | Origin |
|---|---|---|
| Order | number 1007, later the reorder 1008 | set |
| Customer, a reference | Marit, number 501 | set |
| Address, a part | berth 4, postcode 1019 | set |
| Line 1 | product 31, kettle, 1 × 4,200 cents | set |
| Line 2 | product 32, blanket, 2 × 2,500 cents | set |
| Line 3, added last | product 33, firewood, 3 × 800 cents | set |
| Total with two lines, with three | 4,200 + 5,000 = 9,200, and + 2,400 = 11,600 cents | calc |
| The whole shop | 10,000,000 orders, 30,000,000 lines | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ow-05"></a>
## `OW-05` Owner or Reference
<!-- Ownership | Who frees it, who changes it | How to tell a part from a note, and how each language writes it -->
Marit's question has to be asked of every field: is this bolted, or only here? In most languages the code doesn't show the answer. In Python, `order.lines` and `order.customer` are both references, and nothing says that one of them is owned.

| Question | Line of the order | Customer of the order |
|---|---|---|
| Who makes it? | the order | the registration |
| Who may change it? | only the order | the customer's own page |
| What happens to it when the order is deleted? | it goes | it stays |
| What does a copy of the order get? | a new line with the same values | a reference to the same customer |
| Can two orders have the same one? | never | of course |

**One "never" and one "it goes" make a part.** If the answers point in both directions, the thing isn't a clear part, and [`OW-10`](#ow-10) says what to do with it. In class diagrams, drawings of classes as boxes with lines between them (the usual notation is called **UML**), a filled diamond at the end of the whole stands for ownership [[26]](#r26).

In code it looks like this. Read the row of the language that you know, the others say the same:

| Language | A part | A reference to somebody else's |
|---|---|---|
| C++ | `std::vector<Line> lines;` or `std::unique_ptr<Line>` | `const Customer*` or `const Customer&` |
| Rust (not run here) | `lines: Vec<Line>` or `Box<Line>` | `&Customer`, or the customer's number |
| Java | `private final List<Line> lines`, never handed out | the same kind of field: only the name and the comment tell |
| Python | `self._lines`, never handed out | the same |
| SQL | a row with `REFERENCES orders ON DELETE CASCADE` | `REFERENCES customers` in the row of the order: deleting the order never touches the customer |

Rust has the rule built in: each value has one owner at a time, and when the owner goes, the value is dropped [[4]](#r4). C++ offers types that own (`vector`, `unique_ptr`) and trusts you to use them. The Core Guidelines, a collection of advice edited by leading C++ people, ask for clear signs: a plain pointer or reference should never own [[8]](#r8). Where the language shows nothing, the habit has to: one place that makes parts, and no method that gives one away.

Sources: [[4]](#r4)[[8]](#r8)[[26]](#r26)

<a id="ow-06"></a>
## `OW-06` Changes Through the Whole
<!-- Ownership |  | Why visitors get copies, and how one returned list breaks the total -->
Whoever wants to change something on the boat asks Marit. In a program that means: the order has methods to add and remove lines, and nobody else ever holds a line. Then the order can promise something about all of them together, such as "the total is the sum of the lines" or "no line without a price".

```python
# Step 1: an order that owns its lines. Nobody else ever holds one.
class Order:
    def __init__(self, number, customer):
        self.number = number
        self.customer = customer               # somebody else's: only the name
        self._lines = []                       # parts: made here, changed here

    def add(self, product, cents, quantity):
        if cents < 0 or quantity < 1:
            raise ValueError("a line needs a price and at least one piece")
        self._lines.append([product, cents, quantity])

    def lines(self):
        return [tuple(line) for line in self._lines]        # copies for the visitor

    def total(self):
        return sum(cents * quantity for _, cents, quantity in self._lines)

if __name__ == "__main__":
    order = Order(1007, "Marit")
    order.add("kettle", 4200, 1)
    order.add("blanket", 2500, 2)
    order.add("firewood", 800, 3)
    print("total", order.total())
    order.lines().clear()                      # the visitor's own list, not the order's
    print("after a visitor emptied his list:", len(order.lines()), "lines, total", order.total())
```

```text
$ python3 step1.py
total 11600
after a visitor emptied his list: 3 lines, total 11600
```

`lines()` gives the visitor copies. The visitor can tear them up, and the order doesn't notice. Now a careless order: it keeps its total in a field, and it gives out the list itself instead of copies. A visitor adds firewood to that list ([copies.py](copies.py)):

```text
$ python3 copies.py escape
the order says 9200 | its lines say 11600
```

![Two pictures. On the left the visitor holds copies, and the order's own three lines still add up to 11600. On the right the visitor holds the real list and has added firewood. The field total says 9200, the lines add up to 11600](./figures/escape.svg)

*Figure 10: On the left the visitor can do anything with the copies. On the right the visitor works inside the order, and its total knows nothing about it.*

Nobody made a mistake in arithmetic. The visitor added a line past the order's methods, so the order never learned of it. This is called an **escaping reference**: a part got out through the door.

- **What to give out**: a copy, a value that can't be changed, or an answer ("total", "has a kettle?") instead of the parts.
- **It costs something.** Copying three lines is nothing. For an order with 40,000 lines, give out one page of them, or a view that can only be read. Java's `Collections.unmodifiableList` is such a view: it stops the visitor from adding, but shows later changes, and a line inside that can be changed still can.
- **It also works inward.** If a caller hands you a list and you keep it, the caller still holds it too. Copy it when it comes in. What a list that was handed out does to a class, and which designs withstand it, is in [Encapsulation](../../four-pillars/encapsulation/README.md).
- **It's the reason for one lock per order.** If all changes go through the whole, one lock at the whole protects all parts: whoever holds it is alone with the order and all its lines. How far that carries is in [`LS-16`](#ls-16).

<a id="ow-07"></a>
## `OW-07` Shallow & Deep Copy
<!-- Ownership |  | What "order again" must copy, and what it must share -->
"Order again" is Obi's new boat. The new order needs lines of its own, and it needs the same customer. No standard function can know that, because it can't see which field is bolted.

![Three pairs of orders. Shallow copy: 1007 and 1008 point to the same line. Deep copy: each has a line of its own. Move: 1007 is empty and the new owner has the line](./figures/copies.svg)

*Figure 11: The three ways from one order to a second one. Only in the first does a line have two owners.*

Python's module `copy` offers two ways, and here both are wrong. The last row is a method of our own, `reorder`:

```python
class Order:
    def __init__(self, number, customer, lines): self.number, self.customer, self.lines = number, customer, lines
    def reorder(self, number):
        return Order(number, self.customer, [Line(l.product, l.cents, l.quantity) for l in self.lines])
```

```text
$ python3 copies.py copy
                    list      line 1    customer
copy.copy           shared    shared    shared
copy.deepcopy       its own   its own   its own
reorder             its own   its own   shared
```

- `copy.copy` makes a new order with the same references [[6]](#r6). Even the list is shared, so a line added to one order appears in both. That's "see Ludivine's boat".
- `copy.deepcopy` copies everything that it can reach [[6]](#r6), so there's a second Marit now. If she changes her name, one of the two orders keeps the old one.
- `reorder` says it field by field: new lines, the same customer.

Two cases where a copy surprises people. If each line also knows its order, `deepcopy` leads the new lines to the new order, while our `reorder` would have to set that by hand ([`LS-15`](#ls-15) is about such lines). And a list that somebody shortens while it's being copied comes out with gaps: the loop steps over lines that slid forward. So the copy is made under the same lock as the changes.

**So a copy is a decision about each field**, and the table of [`OW-05`](#ow-05) already holds the answers. Two more things belong in the decision. Values that can't change, such as a text in Python or Java, can be shared without any danger, because nobody can turn that stove off. And "order again" isn't only a copy: the number is new, and the price should be today's.

Sources: [[6]](#r6)

<a id="ow-08"></a>
## `OW-08` Move
<!-- Ownership |  | How the parts get a new owner without being copied -->
When the boat was sold, one sheet of paper got another name. A move does the same: the new owner gets the reference to the parts, and the old one lets go of it. For our order that's one block of memory that changes hands, no matter whether it holds 3 lines or 40,000.

| | Copy | Move |
|---|---|---|
| What it does with 40,000 lines of 24 bytes | copies 960,000 bytes | passes on three addresses, 24 bytes |
| Owners afterwards | two, each of its own lines | one |
| The old order | unchanged | empty |

The second half is the important one: **the old owner has to let go**. If it doesn't, the move was a shallow copy. Languages differ in who watches over that:

- **C++**: `std::move(a)` says "you may empty `a`", so `Order b = std::move(a);` takes over the lines instead of copying them. The program may go on using `a`. If its lines were in a `std::vector`, that list is now empty, while the number 1007 still stands there. A `std::unique_ptr` can only be moved: the compiler refuses to copy it.
- **Rust** (not run here): after `let b = a;` the compiler refuses every line that still uses `a`.
- **Python and Java** have no move. `b = a` gives a second name for the same order. You let go by hand, as step 3 of [`BY-21`](#by-21) does.

Two traps. If you write a move constructor in C++, the function that builds a new object by emptying an old one, mark it `noexcept` ("never fails"). A growing `std::vector` of orders must be able to undo a failure halfway, and a move that may fail can't be undone. So it copies every order instead, with all its lines, if it can. And whoever still held a reference to a part has it as before, but it now leads into somebody else's order.

Sources: [[4]](#r4)[[8]](#r8)

<a id="ow-09"></a>
## `OW-09` Cleanup in Reverse Order
<!-- Ownership |  | Who takes out the gas bottle, in C++, Java and Python -->
Some parts need more than being forgotten: a file has to be closed, a connection ended, a gas bottle disconnected. Dmitri's rule holds for them too. The last one built may need the earlier ones, so it goes first. Here is the barge in three languages ([ends.py](ends.py), [ends.cpp](ends.cpp), [Ends.java](Ends.java)):

| | How the four parts are written down |
|---|---|
| Python, one `with` | `with Part("hull"), Part("stove"), Part("gas bottle"), Part("cable"):` |
| C++, the fields of a class | `struct Boat { Part hull{"hull"}, stove{"stove"}, gas{"gas bottle"}, cable{"cable"}; };` |
| Java, the brackets of a `try` | `try (Part hull = new Part("hull"); Part stove = new Part("stove"); ...) { ... }` |

This is what they print, `+` for built and `-` for cleaned up:

```text
$ python3 ends.py order
Python: with     + hull, + stove, + gas bottle, + cable, boat ready, - cable, - gas bottle, - stove, - hull
C++: members     + hull, + stove, + gas bottle, + cable, boat ready, boat closes, - cable, - gas bottle, - stove, - hull
Java: try (...)  + hull, + stove, + gas bottle, + cable, boat ready, - cable, - gas bottle, - stove, - hull
```

- **C++** does it for the fields of an object. It builds them in the order in which the class names them, and destroys them in the reverse order [[1]](#r1). Nobody has to write a line for it. That's why the order of the fields in a class isn't a matter of taste.
- **Java** does it for a `try` with resources, a block that closes what stands in its brackets when it ends: closed in the reverse order of their opening [[7]](#r7). For the fields of an object it does nothing. No object owns another one here: the **garbage collector**, a helper that looks for objects nobody can reach any more, takes their memory back at some later moment, and it closes nothing. So a class that owns something closable has to be `AutoCloseable` itself, which means that it has a method `close()`, and it closes its parts there.
- **Python** does it with `with`. Several things in one `with` are cleaned up from right to left.
- **Rust** (from its reference, not run here) drops local variables in reverse order, but the fields of a struct in the order in which they're declared [[3]](#r3). There the hull would go first. If one field needs another, it has to stand above it.

Python also has a method `__del__`, and it looks like a destructor. This is what it does to the barge:

```text
$ python3 ends.py del
Python 3.15.3
del boat, but a second name still leads to it:
  nothing happens
the second name goes too:
  - cable
  - gas bottle
  - hull
  - stove
```

It doesn't run at `del`, but when the last reference is gone, and one forgotten second name is enough to delay it. The order in which the four parts then went isn't promised, and it depends on the version: Python 3.9 on the same computer begins with the hull. Neither of the two is backwards. And for objects that still exist when the program ends, the manual doesn't promise that it's called at all [[5]](#r5). So `__del__` is a safety net at best. The cleanup itself belongs in a `with`.

Sources: [[1]](#r1)[[3]](#r3)[[5]](#r5)[[7]](#r7)

<a id="ow-10"></a>
## `OW-10` When a Part Becomes a Thing of Its Own
<!-- Ownership |  | How to notice that the stove needs its own service book -->
Suppose Marit lends her stove to a neighbor for the summer, and it gets a service book of its own. Now it's no longer simply "a part of the boat". Parts of programs grow up in the same way. In the shop it happened to the payment. At first it was three fields of the order. Then one payment was split in two, one covered two orders, and one was refunded after its order had been deleted.

```mermaid
flowchart TB
    A["Does anybody outside need<br/>to name this one part?"] -- no --> B["Does it have to survive<br/>its whole?"]
    A -- yes --> D["A thing of its own:<br/>its number, its table,<br/>its owner"]
    B -- yes --> D
    B -- no --> C["Can two wholes<br/>share it?"]
    C -- yes --> D
    C -- no --> E["A part: inside,<br/>changed through the whole,<br/>deleted with it"]
```

*Figure 12: Three questions, and one yes is enough. A line of an order gets three times no. A payment gets at least one yes.*

- **Signs in the code**: a function that gets an order only to reach one line in it. A web address like `/lines/88231` without an order. A field "deleted" on the order, only because its payments are still needed.
- **What changes**: the thing gets its own number, its own place and its own rules for its end. The order then keeps only the number.
- **What it costs**: the order can no longer promise anything about it alone. "The payments add up to the total" now concerns two things that change at different times. So don't do it in advance. A line that nobody ever asked for by its own number is better off as a part.

The next question is what "inside" really means. Where do the three lines lie in memory, what happens to somebody's note when a line more needs room, and what does the database do when an order goes?

# Level 3: Under the hood
The same order, byte by byte. Then the third line, which moves the whole block, a million orders in four layouts, and the database, where one missing index turns a small delete into almost a minute (computed from a measurement). At the end, two companies that had to change how their programs own things.

**Words of this level.** An **address** is the number of a place in memory, and a **pointer** is a reference that's simply such an address. The **heap** is the part of memory from which a program takes blocks of any size at any time, and the **allocator** is the piece of program that hands them out and takes them back. **Hexadecimal** writes a byte as two characters, 0 to 9 and a to f, so `1f` is 1 × 16 + 15 = 31. A **transaction** is a group of changes in a database that happens as a whole or not at all, and **commit** is its end. An **index** is a sorted list that leads to the rows with a given value ([B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md)). A **trigger** is a function that the database starts by itself when a row changes.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer, **LAB-MAC** | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. 64 GB of memory | the computer used |
| Languages | clang (C++20), Java 26, Python 3.9 or newer | the computer used |
| Line in C++ | 8 for the product, 8 for the price, 4 for the quantity, 4 empty: 8 + 8 + 4 + 4 = 24 bytes | calc |
| Order in C++ | 8 for the number, 8 for the customer's address, 8 for berth and postcode, 24 for the list: 8 + 8 + 8 + 24 = 48 bytes | calc |
| Database | PostgreSQL 17, everything in memory, no parallel workers, no waiting for the disk (`fsync=off`) | set |
| Wholesale order 2001 ([`LS-16`](#ls-16)) | 40,000 lines, 30 packers, each ticks off a line every 6 s. 50 ms pass between reading and writing | set |
| Tables for the measurement | 100,000 orders with three lines each, so 300,000 lines. Customer 501 has 40 of the orders | set |

<a id="mb-11"></a>
## `MB-11` The Third Line
<!-- Memory | Where the bolts are | Why one more blanket makes an old note wrong, in slow motion -->
This is June at the harbor: a third cabin, a longer berth, and Yusuf's note. Order 1007 has two lines and room for exactly two. Another part of the program has kept the address of line 1, because it wants to print it later. Then Marit adds firewood.

A list in memory is one block without gaps, so it can't grow where something else follows. It takes a larger block, moves, and gives the old one back. Why it doubles, and what that costs in the long run, is in [Arrays & Dynamic Arrays](../../../data-structures-algorithms/linear-structures/arrays-dynamic-arrays/README.md). Here it's about the owner and the note.

```text
$ python3 native.py third
before: 2 lines, room for 2, block at 0140, total 9200
kept:   the address of line 1, 0140
  take   96 bytes at 0170
  free   48 bytes at 0140
after:  3 lines, room for 4, block at 0170, total 11600
kept:   still 0140, but line 1 is at 0170
later:  another order puts its first line at 0140. Kept now reads product 77 for 99900 cents
```

The addresses are the last four hexadecimal digits. An allocator of our own hands them out, so that they're the same in every run.

![Slow motion. Order 1007 points to block 0140 with kettle and blanket, and a kept pointer leads there too. A block of four places appears at 0170, firewood is written, kettle and blanket move, the order points to 0170, the old block is freed and later filled with a stranger's line. The kept pointer still leads to 0140](./figures/third.svg)

*Figure 13: The order knows about the move, because it did it. Nobody tells the kept pointer. Times measured by sum.py, the last step can come at any later moment.*

| Done after | What happens | At the harbor |
|---:|---|---|
| 0 ns | two lines, room for two, block at `0140`. Somebody keeps this address | berth 4 is full, and Yusuf has his note |
| 7.8 ns | the allocator gives a block of 96 bytes at `0170`, 4 × 24 | berth 9 is free |
| 8.3 ns | line 3 is written into its place | the third cabin is built |
| 9.2 ns | lines 1 and 2 are moved, 48 bytes, and the order now notes `0170` | stove and bunk move, Marit knows her new berth |
| 19.2 ns | the block at `0140` is given back. **The kept address now leads to nothing** | berth 4 is water |
| later | another order gets the block at `0140` and writes product 77 into it | a stranger's boat lies at berth 4 |

Each of the four steps, measured alone for 500 orders at a time, the smallest of 4,000 rounds:

```text
$ python3 sum.py third
take a block of 96 bytes     7.8 ns, done after   7.8 ns
write line 3                 0.4 ns, done after   8.3 ns
move 48 bytes                0.9 ns, done after   9.2 ns
free the old block          10.0 ns, done after  19.2 ns
```

Back to the first output: its last line is the bad one. The kept address doesn't fail. It reads "product 77 for 99900 cents" and prints a stranger's line on Marit's invoice. The C++ standard says it in one sentence: such a move makes all references, pointers and [iterators](../../behavioral-patterns/iterator/README.md) into the list invalid [[2]](#r2).

The same mistake with the normal allocator of this Mac, first with nobody watching, then with **AddressSanitizer**, a switch of the compiler that checks every access (`-fsanitize=address`):

```text
$ python3 native.py unwatched
line 1 costs 4 cents
```

```text
$ python3 native.py stale
ERROR: AddressSanitizer: heap-use-after-free on address 0x... at pc 0x... bp 0x... sp 0x...
READ of size 8 at 0x... thread T0
0x... is located 8 bytes inside of 48-byte region [0x...,0x...)
```

Without the switch, a kettle costs 4 cents and the program ends as if all were well. Another allocator could just as well leave the right price in place, and then the mistake survives every test. With the switch it stops at the first wrong read and names the place: 8 bytes inside of a block of 48, the price of line 1.

- **Keep the way, not the place**: the order and "line 1", and ask each time. If lines can be removed before it, give each line a number that never changes.
- **Reserving room helps only as long as the room lasts.** `reserve(3)` would have saved this case, and not the one with a fourth line.
- **Java and Python don't have this fault.** Their list holds references, and a line itself never moves for the list. They have the milder one: the note leads to a line that was removed from the order long ago, and nobody notices either.

Sources: [[2]](#r2). Programs: [order.cpp](order.cpp), started by [native.py](native.py), and [sum.cpp](sum.cpp), started by [sum.py](sum.py).

<a id="mb-12"></a>
## `MB-12` An Order in Bytes
<!-- Memory |  | What "inside" means in C++, and why Java needs seven blocks for the same order -->
"Bolted" can be meant literally. In C++ the address isn't somewhere else: its 8 bytes lie between the other fields of the order. These are all the bytes of order 1007, and below them its three lines, one in each row:

```text
$ python3 native.py bytes
customer at 0100, order at 0110, lines at 0170
order +0    ef 03 00 00 00 00 00 00  00 01 00 00 80 00 00 00  04 00 00 00 fb 03 00 00
order +24   70 01 00 00 80 00 00 00  b8 01 00 00 80 00 00 00  d0 01 00 00 80 00 00 00
lines +0    1f 00 00 00 00 00 00 00  68 10 00 00 00 00 00 00  01 00 00 00 02 00 00 00
lines +24   20 00 00 00 00 00 00 00  c4 09 00 00 00 00 00 00  02 00 00 00 02 00 00 00
lines +48   21 00 00 00 00 00 00 00  20 03 00 00 00 00 00 00  03 00 00 00 02 00 00 00
```

![The 48 bytes of the order: number, customer's address, berth and postcode, and three addresses of the list. An arrow leads from the list to the block with three lines and one free place. A dashed arrow leads to the customer](./figures/bytes.svg)

*Figure 14: Two blocks belong to the order: its own 48 bytes and the 96 bytes of its lines. The dashed arrow is the guitar, eight bytes about somebody else.*

| Bytes | Read backwards, the smallest part comes first | Meaning |
|---|---|---|
| `ef 03 00 ...` | `03ef` = 3 × 256 + 239 = 1007 | the number |
| `00 01 00 00 80 ...` | `8000000100` | where the customer is, at `0100` |
| `04 00 00 00`, `fb 03 00 00` | 4, and 3 × 256 + 251 = 1019 | berth and postcode: the part itself, no address |
| `70 01 ...`, `b8 01 ...`, `d0 01 ...` | `0170`, `01b8`, `01d0` | the list: start of the lines, end of the used places (72 bytes later), end of the block (96 bytes later) |
| `68 10` in a line | `1068` = 4,200 | the price of the kettle |
| the last four bytes of each line | | empty, so that the next line starts at a multiple of 8. Here `02 00 00 00` is left over from before. **Never compare or send raw objects**: such leftovers go along |

An owned part can thus lie in two ways: **inside** the whole, like the address, or in a block of its own that only the whole knows, like the lines. Both are composition. The first needs a size that's fixed in advance.

In Java 26, an object can't lie inside another one: a field holds either a number or a reference. So the same order is spread over seven blocks. This counts what the program really took from the heap:

```text
$ python3 weigh.py
Order                              32 bytes
Address                            24 bytes
ArrayList with 3 places filled     80 bytes
3 lines                            96 bytes
all together                      232 bytes
```

By hand, with a header of 12 bytes for each object and 4 bytes for each reference ([Classes & Objects](../../building-blocks/classes-objects/README.md) has the details): the order 12 + 8 + 3 × 4 = 32. The address 12 + 2 × 4 = 20, rounded to 24. The list 24, and its array 16 + 10 places × 4 = 56, together 80. Each line 12 + 4 + 8 + 4 = 28, rounded to 32, three of them 96. The sum is 32 + 24 + 80 + 96 = **232 bytes in 1 + 1 + 2 + 3 = 7 blocks**. In C++ it's 48 + 96 = **144 bytes in 2 blocks**, for the same 48 + 72 = 120 bytes of order. The list in Java makes room for ten when the first line comes, which costs 28 bytes for the seven empty places. With `new ArrayList<>(3)` the array takes 32 bytes instead of 56.

The customer isn't in either sum. It isn't a part.

Programs: [OrderBytes.java](OrderBytes.java), started by [weigh.py](weigh.py).

<a id="mb-13"></a>
## `MB-13` Adding Up a Million Orders
<!-- Memory |  | How much faster parts inside the whole are read, and when it doesn't matter -->
If the stove stands in the boat, one visit is enough. If each boat keeps its things in sheds all over the harbor, you walk. The processor walks to the memory in the same way: on this Mac it fetches 128 bytes at a time, and a part that lies in those 128 bytes is already there.

The program adds up the total of all orders in four layouts. All four give the same sum.

```text
$ python3 sum.py orders
ns per order                1000     10000    100000   1000000 orders
inside the order             2.1       2.1       2.3       2.2
one block per order          2.2       2.2       2.4       2.3
single, neighbors            2.8       2.6       3.1       3.0
single, scattered            3.7       3.5       7.0      16.3
scattered against inside: 1.8 times as long at 1000 orders, 7.2 times at 1000000
```

![Nanoseconds per order against the number of orders, for four layouts. Three lines stay low, the line of the scattered parts rises steeply once the orders no longer fit into the caches](./figures/sum.svg)

*Figure 15: What stands out is the distance. Only the scattered blocks take much longer, and more so the more orders there are. Both axes have unequal steps. Measured by sum.py on LAB-MAC, the smallest of 9 rounds.*

Compare the last two rows. Both have an address and a block of its own for each single line, and the only difference is where these blocks lie: in the order in which they're read, or shuffled over the heap. With a million orders that makes 3.0 against 16.3 ns per order. The first three rows differ by about a third at most, too little for a conclusion from this measurement. So following an address isn't what's expensive, as long as the part lies next door. So "avoid pointers" is only half of the advice. A program that has just started has its parts side by side anyway. One that has been adding and removing orders for weeks is nearer to the last row.

- **With a thousand orders** everything fits into the caches, the small fast memories beside the processor, and scattered parts take 1.8 times as long as parts inside. With a million it's 7.2 times. Measure with the size that you'll have.
- **Inside has its price.** This layout has room for four lines in every order, needed or not, so it takes 128 bytes for each. An order with a fifth line doesn't fit, and a program that only looks at the order numbers drags all the lines through the cache.
- **The middle way** is one block per order, the plain `std::vector<Line>`. Take it, and change it only after a measurement.

Programs: [sum.cpp](sum.cpp), started by [sum.py](sum.py).

<a id="ls-14"></a>
## `LS-14` Half-Built Wholes
<!-- Lifetime & Size | Beginning, end and growth | What happens to the first two parts when the third one can't be built -->
Backwards is easy when everything stands. But suppose the gas bottle turns out to be broken on the day it's built in. Hull and stove are there, the boat isn't finished, and nobody will ever "break up a boat" that never was one. Somebody still has to take out the stove.

```text
$ python3 ends.py half
Python: with     + hull, + stove, gas bottle: failed, - stove, - hull, caught: no gas bottle
C++: members     + hull, + stove, gas bottle: failed, - stove, - hull, caught: no gas bottle
Java: try (...)  + hull, + stove, gas bottle: failed, - stove, - hull, caught: no gas bottle
```

![A wooden boat on a slipway at the water, half taken apart. In front only the bare ribs stand, the stern still has its deck, and timber lies around](./figures/opened-hull.jpg)

*Figure 16: A boat being broken up in Cape Town. In front, deck and planks are gone and only the ribs stand. The stern still waits. Photo: HelenOnline, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Shipbreaking_at_V%26A_1.jpg). Scaled down.*

The gas bottle can't be built, and all three languages clean up exactly the parts that were finished, backwards. The broken part isn't cleaned up, because it never came to be. Now compare the C++ row with the one in [`OW-09`](#ow-09): "boat closes" is missing. The destructor of the whole doesn't run, because the whole never existed. Only its finished parts are destroyed.

From this follows a rule that saves many leaks: **each part cleans up after itself, and the whole doesn't do it for them.** A C++ class that takes two blocks with `new` in its constructor and frees them in its destructor loses the first one if the second fails. With a `std::vector` or `std::unique_ptr` per part it can't happen. The Core Guidelines go one step further: if the parts look after themselves, don't write a destructor, a copy or a move at all, and if you have to write one of them, think about all [[8]](#r8).

Breaking up a real ship takes a list too, though another one than Ludivine's. Under the Hong Kong Convention, a ship that's sent to be recycled carries an inventory of its hazardous materials, and the yard writes a plan for that single ship [[24]](#r24).

Sources: [[1]](#r1)[[7]](#r7)[[8]](#r8)[[24]](#r24)

<a id="ls-15"></a>
## `LS-15` Back References
<!-- Lifetime & Size |  | How a line can know its order without owning it -->
The stove may carry a plate: "belongs to Marit's boat". That's useful, and it doesn't make the stove the owner of the boat. In a program the plate is a reference from the line back to its order. If it's an owning one, whole and part hold each other, and neither ever goes.

```text
$ python3 copies.py back
strong  back reference: after del still there, after the collector gone
weak    back reference: after del gone, after the collector gone
```

The program had switched off Python's collector, the helper that searches for such circles, to show what the counters alone can do. CPython frees an object when its counter of references falls to 0. With a strong back reference the line keeps the order at 1, and the order keeps the line. Only the collector finds the pair [[23]](#r23). With `weakref` the plate doesn't count, and the order goes at once.

| Language | The line refers to its order with |
|---|---|
| C++ | a plain pointer or reference, never a `shared_ptr`. It gets wrong when the order moves: a move has to correct it, or the order isn't movable |
| Rust, Swift (not run here) | `Weak` and `weak`, because both count references where ownership is shared |
| Java, JavaScript | a normal reference: their collectors find circles by themselves |
| Database | the column `order_id`, a number and no owner |

The cheapest back reference is none. If a method of the line needs the order, the caller can hand it over, because whoever reached the line came through the order.

Sources: [[23]](#r23)

<a id="ls-16"></a>
## `LS-16` Large Wholes & Locks
<!-- Lifetime & Size |  | What to do when one order owns 40,000 lines and thirty people work on it -->
A boat with three rooms is easy to own. Now think of a cruise ship with one key. The harbor's wholesale order 2001 has 40,000 lines, and thirty packers tick them off, each one line every six seconds. That's 30 / 6 = 5 changes per second on one order.

Both advantages of composition turn around here:

- **Everything is loaded together.** The order has to be complete to promise its total. In the database of [`DB-17`](#db-17) a line takes about 68 bytes with everything around it (2,500 pages of 8,192 bytes for 300,000 lines). 40,000 × 68 = 2.7 MB, five times per second: about 14 MB/s of reading for 5 ticks.
- **Everything is locked together.** Many programs give each order a version number: read version 7, write only if it's still 7, otherwise start again. If 50 ms pass between reading and writing, a change is refused when another one is written in these 50 ms. While one change is under way, rate × 0.05 others come on average, and all of them are refused. So of 1 + rate × 0.05 changes one gets through.

```text
$ python3 conflicts.py
changes/s   by hand   simulated
      0.1      0.5%        0.5%
        1      4.8%        4.7%
        5     20.0%       20.1%
       20     50.0%       50.0%
```

By hand for 5 per second: 5 × 0.05 = 0.25 others, and 0.25 / 1.25 = 20 % are refused. For an order with one change every ten seconds it's 0.5 %, and nobody thinks about it. The model leaves out that a change which has to start again comes once more, so under heavy load it's worse.

| Way out | What it gives up | When it loses |
|---|---|---|
| Lock each line, and check the total at the end | the total is wrong for a while | if a rule needs all lines at every moment, such as a credit limit |
| Give the whole only a running total, and change it together with the line in one transaction | the lines are no longer loaded, but the row with the total is still changed by everybody | with many changes per second on one order: the row of the total is the new narrow place |
| Cut the whole: one "packing list" of 200 lines per packer | the order can't promise anything about all lists at one moment | if lines wander between lists |

The third is usually the right one, and Marit's question finds the cut: what do the lines of one list promise each other? Only that belongs in one whole. How architects draw this border between services and tables has a name, [Aggregates](../../../system-design/domain-driven-design/aggregates/README.md).

Program: [conflicts.py](conflicts.py).

<a id="db-17"></a>
## `DB-17` ON DELETE CASCADE
<!-- In the Database | Parts as rows | How a database deletes the parts, and what it costs with and without an index -->
A database can bolt things together too. Either the lines lie inside the row of the order, as one value (`jsonb` in PostgreSQL, an embedded array in MongoDB). Or they're rows of their own, with a rule: when the order goes, they go.

```sql
CREATE TABLE order_lines (
    order_id bigint NOT NULL REFERENCES orders ON DELETE CASCADE,   -- bolted
    place    int    NOT NULL,
    product  bigint NOT NULL REFERENCES products,                   -- only noted: a product with lines can't be deleted
    cents    bigint NOT NULL,
    quantity int    NOT NULL,
    PRIMARY KEY (order_id, place)
);
```

The words after `ON DELETE` say what happens to the lines. Each rule was run once on an order with three lines:

```text
$ python3 cascade.py rules
ON DELETE                delete the order                 first the order, then its lines, in one transaction
CASCADE                  done, 0 lines                    done, 0 lines
SET NULL                 done, 3 lines, 0 with a number   done, 3 lines, 0 with a number
SET NULL (NOT NULL)      refused                          refused
RESTRICT                 refused                          refused
NO ACTION                refused                          done, 0 lines
```

- **`CASCADE`** is for parts. **`SET NULL`** keeps the line and empties its note, so it needs a column that may be empty.
- **`RESTRICT` and `NO ACTION`** protect what's only noted. `NO ACTION` is what you get if you write nothing, as for `product` above. The difference shows in the last column: with a constraint that's declared `DEFERRABLE INITIALLY DEFERRED`, `NO ACTION` waits until the commit, and by then the lines are gone too. `RESTRICT` never waits [[9]](#r9).

Even a refusal has to search: whoever deletes a product makes the database look through all lines for it, so `product` needs an index too, if products are ever deleted.

PostgreSQL carries out the cascade with a trigger that belongs to the constraint. It runs one `DELETE` on the lines for every deleted order. To find them, it needs an index that begins with `order_id`. Here the primary key is one. If the lines have a key of their own instead (`id bigint PRIMARY KEY`), there's none, and **PostgreSQL doesn't create it for you** and doesn't warn: its manual only calls it "often a good idea" [[9]](#r9).

```text
$ python3 cascade.py speed
ms for the delete of    1 order        10       100     1,000    10,000 orders
rows, no index            12.89     114.26    1174.78          -          -
rows and index             0.35       0.40       0.85       4.50      41.09
inside the order           0.11       0.10       0.13       0.43       3.24
one look through 300,000 lines: 11.7 ms, 39 ns per line
30,000,000 lines and a customer with 40 orders: 47 s
lines without an order: 0
```

![Milliseconds for a delete against the number of deleted orders, for three layouts. Without an index the line begins at more than ten milliseconds and climbs steeply. With an index and with the lines inside the order it stays flat for a long time](./figures/cascade.svg)

*Figure 17: Without the index every single deleted order costs one look through all lines. Both axes have unequal steps. The large dots are measured. The line without an index is computed, the number of orders times one look. Measured by cascade.py on LAB-MAC with 300,000 lines, the smallest of 3 rounds.*

By hand: without an index, one order costs one look through 300,000 lines, 11.7 ms. A thousand orders cost a thousand looks, 11.7 seconds. PostgreSQL doesn't collect them into one.

| | Lines inside the order's row | Rows with a cascade |
|---|---|---|
| Delete an order | one row | one row per line as well, and each has to be found |
| Change one quantity | writes the whole value again | writes one row |
| "Who bought blankets?" | needs a special index into the values | a normal index on `product` |
| Rules for each line (`NOT NULL`, reference to a product) | the program has to check them | the database checks them |
| Largest size | MongoDB: 16 MiB per document [[15]](#r15) | as many rows as you like |

**What's locked meanwhile?** The delete and its cascade belong to one transaction. Until it commits, this is what others see:

```text
$ python3 cascade.py locks
session 1: deleted, not committed
order_lines: RowExclusiveLock
orders: RowExclusiveLock
session 2: a new line for order 1008: stored
session 2: a new line for order 1007: canceling statement due to lock timeout
after the commit, the same line for 1007: insert or update on table "order_lines" violates foreign key constraint "order_lines_order_id_fkey"
```

On the tables lies only a `RowExclusiveLock`, which any normal change takes and which lets other changes pass [[25]](#r25). So order 1008 gets its line. The new line for 1007 waits for a **row**: before a line is stored, the check of the foreign key locks its order's row with `FOR KEY SHARE`, and the `DELETE` holds that row with `FOR UPDATE`. These two exclude each other [[25]](#r25). After the commit the line is refused: no line without an order. Two inserts for the same order don't disturb each other, because key-share locks get along.

Other databases do it differently. If the column has no index, Oracle locks the **whole** table of the parts for the duration of the statement that deletes the whole [[13]](#r13). Others can still read the lines, but nobody can change one. There the missing index doesn't only make you slow, it holds up all other writers.

Sources: [[9]](#r9)[[13]](#r13)[[15]](#r15)[[25]](#r25). Program: [cascade.py](cascade.py).

<a id="db-18"></a>
## `DB-18` A Delete That Takes Almost a Minute
<!-- In the Database |  | How to find a cost that the plan doesn't show -->
A customer asks to be deleted. It's one row, found by its key. In a shop with thirty million lines it takes almost a minute: 47 seconds, computed below from a measured look through a smaller table. The first look at the plan says that nothing is wrong.

In this shop the request takes the customer's orders along, because `orders.customer_id` has `ON DELETE CASCADE` as well. So here the customer owns the orders, and each order owns its lines. (Where invoices have to be kept by law, don't cascade: refuse the delete, and make the customer's row anonymous.) This is the small copy of the case: the customer has 40 orders, the table has 300,000 lines, and the index on `order_id` is missing.

```text
$ python3 cascade.py plan
Delete on customers  (cost=0.29..8.30 rows=0 width=0) (actual time=0.077..0.079 rows=0 loops=1)
  ->  Index Scan using customers_pkey on customers  (cost=0.29..8.30 rows=1 width=6) (actual time=0.015..0.015 rows=1 loops=1)
        Index Cond: (id = 501)
Planning Time: 0.262 ms
Trigger for constraint orders_customer_id_fkey on customers: time=0.421 calls=1
Trigger for constraint order_lines_order_id_fkey on orders: time=483.226 calls=40
Execution Time: 483.816 ms
```

This is `EXPLAIN ANALYZE`, which really runs the statement. `EXPLAIN` alone shows only the first three lines, without the actual times: one row, cost 8.30, no word about orders or lines. But below the plan stand two lines that begin with **Trigger for constraint**: PostgreSQL lists the time of each trigger separately, because these triggers run after the plan is finished [[10]](#r10). The second line holds nearly all of the time, in `calls=40`: one for each order.

`EXPLAIN ANALYZE` on a `DELETE` deletes. Put it between `BEGIN;` and `ROLLBACK;`, and remember that the rows stay locked until then.

**What does one of the 40 calls do?** The module `auto_explain` can write down the plans of statements inside of triggers, if `log_nested_statements` is on, which it isn't by default [[11]](#r11):

```text
$ python3 cascade.py inside
LOG:  duration: ... ms  plan:
Query Text: DELETE FROM ONLY "public"."order_lines" WHERE $1 OPERATOR(pg_catalog.=) "order_id"
Query Parameters: $1 = '1007'
Delete on order_lines  (cost=0.00..6250.00 rows=0 width=0) (actual rows=0 loops=1)
  ->  Seq Scan on order_lines  (cost=0.00..6250.00 rows=3 width=6) (actual rows=3 loops=1)
        Filter: ('1007'::bigint = order_id)
        Rows Removed by Filter: 299997
```

"Rows Removed by Filter: 299997": it read all 300,000 lines to find three.

**From half a second to almost a minute.** The real shop has 30,000,000 lines, a hundred times as many, so each look takes a hundred times as long. One line costs 39 ns in the measurement above. The same customer with 40 orders then waits 40 × 30,000,000 × 39 ns = **47 seconds** (**calc**, if all lines are in memory. From a disk it takes longer). The same delete was fast when the shop was young, and got slower with every order that anybody placed. That's why it's found so late.

**Find all of them.** This question to the catalog lists every foreign key whose columns don't begin any usable index. The program asks it, adds the index, and asks again:

```text
$ python3 cascade.py missing
SELECT c.conrelid::regclass AS child, c.conname AS foreign_key
FROM pg_constraint c
WHERE c.contype = 'f' AND NOT EXISTS (
    SELECT 1 FROM pg_index i
    WHERE i.indrelid = c.conrelid AND i.indisvalid AND i.indpred IS NULL
      AND (i.indkey::int2[])[0:cardinality(c.conkey) - 1] @> c.conkey);

found: order_lines|order_lines_order_id_fkey
after CREATE INDEX CONCURRENTLY: none
Trigger for constraint orders_customer_id_fkey on customers: time=... calls=1
Trigger for constraint order_lines_order_id_fkey on orders: time=... calls=40
```

- **`CREATE INDEX CONCURRENTLY`** lets others write while it runs. It can't stand inside a transaction. If it fails, it leaves an invalid index behind that costs time and helps nobody: drop it and start again [[12]](#r12). The query above doesn't count invalid ones.
- **Not every hit needs an index.** If the orders are never deleted and their numbers never change, it only costs space and slows down each insert. Then leave it out on purpose.
- **Deleting much at once** stays expensive even with the index. Delete in portions of a few thousand, each with its own commit, or let the parts go later, as the next topic does.

Sources: [[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12). Program: [cascade.py](cascade.py).

<a id="rc-19"></a>
## `RC-19` GitLab's Loose Foreign Keys, 2022
<!-- Real Cases | Two owners who had to change | Why a company replaced cascading deletes with a list and a helper -->
**What people saw.** GitLab.com kept everything in one PostgreSQL cluster. For its builds and tests ("CI") it wanted a second one, because the number of writes on the first had to come down. After planning and rebuilding for about a year, the split was announced for July 2, 2022, with up to two hours of downtime [[27]](#r27). The report from August 4 calls it finished: they planned for at most two hours, and the migration itself was done in 93 minutes [[17]](#r17)[[18]](#r18). It doesn't repeat the date.

**What was in the way.** A project owned its pipelines, the records of its test runs, through a foreign key with a cascade. But projects were to stay in one database, and pipelines to move into the other. A foreign key can't reach across two databases [[16]](#r16). And there was a second trouble with the same rule: very large cascading deletes ran into time limits and were felt by users [[17]](#r17).

**What was changed.** They took the bolts out and wrote a list instead. They call it "loose foreign keys".

```mermaid
sequenceDiagram
    participant A as Application
    participant M as Main database
    participant W as Cleanup worker
    participant C as CI database
    A->>M: DELETE project 5
    Note over M: a trigger notes<br/>"projects, 5, pending"
    M-->>A: done, at once
    W->>M: every minute or two:<br/>what's pending?
    M-->>W: projects, 5
    loop until none is left<br/>or its time is up
        W->>C: DELETE at most 1,000<br/>pipelines of project 5
    end
    W->>M: mark "projects, 5" as done
```

*Figure 18: The user no longer waits for the parts. In exchange, for a minute or longer there are pipelines without a project.*

This is the row that a deletion leaves behind, with the columns from their documentation [[16]](#r16) and example values of ours:

| Column | Value | What it's for |
|---|---|---|
| `fully_qualified_table_name` | `public.projects` | which kind of whole is gone |
| `primary_key_value` | 5 | which one |
| `status` | 1, pending | set to processed when no parts are left |
| `consume_after` | now | not before this time. After three tries that weren't enough it's set 10 minutes ahead |
| `cleanup_attempts` | 0 | above 0: it had so many parts that one run wasn't enough |

**The decision behind it** is the trigger. They had also considered callbacks of their web framework, code that runs before a record is deleted. But these can be skipped, by intention or by accident, for example by a bulk delete. A trigger in the database sees every `DELETE` [[16]](#r16)[[17]](#r17).

**What it costs** stands in the same documentation, and that's rare [[16]](#r16). Until the worker comes, leftovers are visible. Their own made-up example: a page still lists a finding of a pipeline that's gone, and the link to it leads nowhere. Nobody checks any more that a new pipeline has an existing project, so the program has to look it up. And whoever fetches a pipeline by its own number, without going through its project, can show data that should be gone. That's [`OW-06`](#ow-06) once more: go through the whole.

*At the harbor*: the boat is towed away at once, and a slip on the board says "berth 5: stove and bunk to be collected". A helper goes round every few minutes. Until then there's a stove on the quay that belongs to nobody.

<a id="rc-20"></a>
## `RC-20` Chromium's MiraclePtr, 2022
<!-- Real Cases |  | What to do with thousands of old notes that nobody can check any more -->
**What people saw.** Chromium, the program behind Chrome, is written mostly in C++. The project looked at 912 security bugs of high or critical severity that had reached the released version since 2015. About 70 % were mistakes with memory, and half of those were **use-after-free**: somebody used a part after it had been freed [[19]](#r19). That's 0.7 × 0.5 = about 35 %, a third of the serious bugs, and all of them are Yusuf at the empty berth.

**What happens inside.** The freed place gets a new tenant, as in [`MB-11`](#mb-11). If an attacker manages to choose what lies there, the old pointer reads the attacker's values. How it comes about is told by the team itself: one programmer makes sensible assumptions about how long something lives, and a later change by somebody else makes them wrong [[20]](#r20). So "be more careful" isn't a cure.

**What was changed.** They couldn't find every old note, so they changed what happens at the berth. More than 15,000 plain pointers in classes were rewritten into a type of their own, `raw_ptr`. It counts itself in a hidden counter of 4 bytes at the block it leads to. When the owner frees the block and the counter isn't 0, the block goes into **quarantine**: it's filled with a pattern (`ef ef ef ...`) and isn't given to anybody until the last `raw_ptr` to it is gone. Plain pointers that were never rewritten aren't counted [[20]](#r20)[[22]](#r22).

![Two rows. Above, a plain pointer: the owner frees the block, a stranger's data moves in, and the old pointer reads it. Below, raw_ptr: the owner frees the block, the counter is 1, the block is filled with ef and stays closed until the old pointer is gone](./figures/quarantine.svg)

*Figure 19: The mistake is still there in the lower row. But the old pointer reads worthless bytes instead of an attacker's.*

| When | What |
|---|---|
| June 2022 | on for the main process of the browser, on Windows and Android [[21]](#r21) |
| September 2022 | on for all processes except those that draw the web pages (renderers) [[21]](#r21) |
| June 2023 | also on ChromeOS, macOS and Linux [[21]](#r21) |
| January 2024 | the count: of 168 reported use-after-free bugs outside the renderers, 57 % were "effectively mitigated". The team had expected 50 % [[21]](#r21) |
| Code of December 2026 | on by default in all processes except renderers, but not yet on iOS and on the smart speakers with CastOS [[22]](#r22) |

**What it costs**: 5.5 to 8 % more memory for the browser process on desktops, about 2 % on Android, mostly for the counters, not for the blocks in quarantine [[20]](#r20)[[21]](#r21). **What it doesn't do**: it's meant for fields of classes. Local variables, parameters and return values stay plain pointers on purpose, for speed. A list may hold `raw_ptr`, but doesn't have to. And reading through an old pointer is still a mistake that the C++ standard gives no meaning [[22]](#r22).

*At the harbor*: a berth isn't let again as long as it still stands in one of the notebooks that the harbor office knows about. Until then a red sign hangs there. Yusuf still comes in vain, but he never again sweeps a stranger's stove.

# Build your own
An order that owns its lines, in a yard that counts every part. In the end you throw thousands of random orders at it and prove that nothing is freed twice and nothing is left lying about. Python 3.9 or newer is enough. Put all files into one folder.

<a id="by-21"></a>
## `BY-21` An Order That Counts Its Parts
<!-- Build Your Own | From the box to the proof | Four steps: own, count, copy and move, prove -->
Save each step under the name in its first line of output, `step1.py` to `step4.py`, because later steps use the earlier ones. **Step 1** is the order from [`OW-06`](#ow-06), so copy the program from there as it stands. It keeps its lines to itself. But Python cleans up behind you, so you can't see whether an owner does its duty.

**Step 2: a yard that counts.** The parts now lie in a yard. Each gets a number when it's taken, and the yard notes how often each number was freed. The order holds only numbers, as a C++ program holds addresses, and has to free its parts itself.

```python
# Step 2: now the parts lie in a yard that counts. Each part is taken once and has to be freed once.
class Yard:
    def __init__(self):
        self.parts, self.freed = {}, []        # what lies here now, and how often each number was freed

    def take(self, values):
        self.freed.append(0)
        self.parts[len(self.freed)] = list(values)
        return len(self.freed)                 # the number of the new part

    def read(self, number):
        if number not in self.parts:
            raise LookupError(f"part {number} is gone")
        return self.parts[number]

    def free(self, number):
        self.freed[number - 1] += 1
        if number not in self.parts:
            raise LookupError(f"part {number} was freed twice")
        del self.parts[number]

class Order:
    def __init__(self, yard, number):
        self.yard, self.number, self.lines = yard, number, []        # lines: numbers of parts

    def add(self, product, cents, quantity):
        self.lines.append(self.yard.take([product, cents, quantity]))

    def remove(self, place):
        self.yard.free(self.lines.pop(place))

    def total(self):
        return sum(cents * quantity for _, cents, quantity in map(self.yard.read, self.lines))

    def destroy(self):
        while self.lines:                      # the last one first
            self.yard.free(self.lines.pop())

if __name__ == "__main__":
    yard = Yard()
    order = Order(yard, 1007)
    order.add("kettle", 4200, 1)
    order.add("blanket", 2500, 2)
    order.remove(1)
    print("in the yard:", yard.parts, "| freed:", yard.freed)
    order.destroy()
    print("in the yard:", yard.parts, "| freed:", yard.freed)
```

```text
$ python3 step2.py
in the yard: {1: ['kettle', 4200, 1]} | freed: [0, 1]
in the yard: {} | freed: [1, 1]
```

`freed: [0, 1]` reads: part 1 is still in use, part 2 was freed once. At the end every number has to be a 1.

**Step 3: copy and move.** `copy` takes new parts with the same values. `move` hands over the numbers and lets go of them. `Shallow` is the carpenter's drawing.

```python
# Step 3: three ways to a second order. Only two of them keep one owner per part.
from step2 import Order, Yard

class Order(Order):
    def copy(self, number):                    # deep: new parts with the same values
        other = type(self)(self.yard, number)
        for part in self.lines:
            other.add(*self.yard.read(part))
        return other

    def move(self, number):                    # the parts get another owner, the old one lets go
        other = type(self)(self.yard, number)
        other.lines, self.lines = self.lines, []
        return other

    def change(self, place, quantity):
        self.yard.read(self.lines[place])[2] = quantity

class Shallow(Order):
    def copy(self, number):                    # wrong: the numbers of the same parts
        other = type(self)(self.yard, number)
        other.lines = list(self.lines)
        return other

if __name__ == "__main__":
    for kind in (Order, Shallow):
        yard = Yard()
        first = kind(yard, 1007)
        first.add("kettle", 4200, 1)
        second = first.copy(1008)
        second.change(0, 2)
        print(f"{kind.__name__:8} parts {first.lines} and {second.lines}, totals {first.total()} and {second.total()}")
        try:
            second.destroy()
            first.destroy()
            print(f"{'':8} freed: {yard.freed}")
        except LookupError as error:
            print(f"{'':8} {error}")
    moved = first = Order(Yard(), 1007)
    first.add("kettle", 4200, 1)
    moved = first.move(1007)
    print("move     parts", first.lines, "and", moved.lines)
```

```text
$ python3 step3.py
Order    parts [1] and [2], totals 4200 and 8400
         freed: [1, 1]
Shallow  parts [1] and [1], totals 8400 and 8400
         part 1 was freed twice
move     parts [] and [1]
```

In the row `Shallow` both orders have part 1. A change in 1008 turned up in 1007 too, 8400 instead of 4200, and the second end finds nothing left to free.

**Step 4: prove it.** One example proves little. So the program plays 5,000 random rows of up to 30 actions with several orders at once. Beside each order it keeps a plain list of the values that should be in it. After each action all totals have to agree, and at the end each part has to have been freed exactly once.

```python
# Step 4: thousands of random rows. At the end of each, every part must have been freed exactly once.
import random
from step2 import Yard
from step3 import Order, Shallow

class Forgetful(Order):
    def remove(self, place):                   # wrong: takes the line off the list, frees nothing
        self.lines.pop(place)

def play(kind, seed, steps):
    """One random row. Returns what went wrong and the row, or None."""
    dice, yard, row = random.Random(seed), Yard(), []
    orders, model = {1: kind(yard, 1)}, {1: []}            # model: the same orders as plain lists of values
    born = 1
    def check():
        for number, order in orders.items():
            if order.total() != sum(cents * quantity for cents, quantity in model[number]):
                return f"order {number} was changed by another one"
    try:
        for _ in range(steps):
            number = dice.choice(list(orders))
            order, lines = orders[number], model[number]
            action = dice.choice(("add", "add", "remove", "change", "copy", "move", "destroy"))
            if action in ("remove", "change") and not lines or action == "destroy" and len(orders) == 1:
                continue
            row.append(f"{action} {number}")
            if action == "add":
                cents, quantity = dice.randint(1, 9000), dice.randint(1, 5)
                order.add("thing", cents, quantity); lines.append((cents, quantity))
            elif action == "remove":
                place = dice.randrange(len(lines))
                order.remove(place); del lines[place]
            elif action == "change":
                place, quantity = dice.randrange(len(lines)), dice.randint(1, 5)
                order.change(place, quantity); lines[place] = (lines[place][0], quantity)
            elif action == "destroy":
                order.destroy(); del orders[number], model[number]
            else:
                born += 1
                orders[born] = order.copy(born) if action == "copy" else order.move(born)
                model[born] = list(lines)
                if action == "move":
                    lines.clear()
            if check():
                return check(), row
        row.append("destroy all")
        for order in orders.values():
            order.destroy()
    except LookupError as error:
        return str(error), row
    if yard.parts or set(yard.freed) - {1}:
        return f"{len(yard.parts)} part(s) never freed", row
    return None

if __name__ == "__main__":
    for kind in (Order, Shallow, Forgetful):
        found = [fault for fault in (play(kind, seed, 1 + seed % 30) for seed in range(5000)) if fault]
        print(f"{kind.__name__:9} 5000 rows, {len(found)} with a fault")
        if found:
            what, row = min(found, key=lambda fault: len(fault[1]))
            print(f"{'':9} the shortest: {', '.join(row)}: {what}")
```

```text
$ python3 step4.py
Order     5000 rows, 0 with a fault
Shallow   5000 rows, 2654 with a fault
          the shortest: add 1, copy 1, change 2: order 1 was changed by another one
Forgetful 5000 rows, 2901 with a fault
          the shortest: add 1, remove 1, destroy all: 1 part(s) never freed
```

Two words that may be new: `lambda fault: len(fault[1])` is a small function without a name, and here it tells `min` to compare the rows by their length. `play` returns `None` if nothing went wrong.

The two wrong versions are there to test the test: a check that never finds anything proves nothing. It finds both, and the shortest row for each is a report that you could send to a colleague. In the first, the copy changes the original. In the second, nothing crashes and every total is right, but a part lies in the yard forever. That's a **leak**.

Nearly half of the rows with `Shallow` show no fault. In those no order with lines was ever copied. One successful run says little about ownership.

<a id="by-22"></a>
## `BY-22` Break It
<!-- Build Your Own |  | Freed twice, used too late, never freed: in Python and in C++ -->
There are three ways to get an end wrong: two owners who both free the part (`twice`), somebody who kept its number and reads it afterwards (`late`), and an order that goes without freeing (`never`). [build/break_it.py](build/break_it.py) does each of them alone. These are its three mistakes. The rest of the file calls them one after the other, each with a new yard:

```python
# Break it: three ways to get an end wrong.
from step2 import Yard
from step3 import Order, Shallow

def twice(yard):                               # two owners, two ends
    first = Shallow(yard, 1007)
    first.add("kettle", 4200, 1)
    second = first.copy(1008)
    first.destroy()
    second.destroy()

def late(yard):                                # somebody kept the number of a part
    order = Order(yard, 1007)
    order.add("kettle", 4200, 1)
    kept = order.lines[0]
    order.destroy()
    yard.read(kept)

def never(yard):                               # the order goes without its parts
    order = Order(yard, 1007)
    order.add("kettle", 4200, 1)
```

```text
$ python3 break_it.py
twice  LookupError: part 1 was freed twice. Still in the yard: {}, freed: [2]
late   LookupError: part 1 is gone. Still in the yard: {}, freed: [1]
never  no error. Still in the yard: {1: ['kettle', 4200, 1]}, freed: [0]
```

Our yard notices the first two because `read` and `free` check every number. A computer's memory checks nothing. The same experiment in C++ needs a compiler (on a Mac: `xcode-select --install`). Without one, just read the output. Here is a class that holds plain pointers and frees them in its destructor. If you forget the copy constructor, the compiler writes one, and it copies the addresses. The lines between `#ifndef` and `#endif` are the repair, and `-DSHALLOW` leaves them out. You can follow it without knowing C++: `Part*` is the address of a part, `new` makes a part, and `delete` frees it. The first of the three lines makes new parts for a copy, the second forbids `a = b`, and the third is the move:

```cpp
struct Owner {
    std::vector<Part*> parts;
    Owner() = default;
#ifndef SHALLOW                                                   // without these two lines the compiler copies the addresses
    Owner(const Owner& o) { for (Part* p : o.parts) parts.push_back(new Part(p->cents)); }
    Owner& operator=(const Owner&) = delete;
    Owner(Owner&& o) noexcept { parts.swap(o.parts); }
#endif
    void add(int64_t cents) { parts.push_back(new Part(cents)); }
    void remove(size_t i) { delete parts[i]; parts.erase(parts.begin() + i); }
    int64_t total() const { int64_t sum = 0; for (Part* p : parts) sum += p->cents; return sum; }
    ~Owner() { while (!parts.empty()) { delete parts.back(); parts.pop_back(); } }
};
```

One part, one copy, and both owners end. AddressSanitizer catches it at the end of the second one. It's a double free, but the report says use-after-free, because our destructor first reads the part's number in the freed block. A part without such a destructor gives `attempting double-free`:

```text
$ python3 native.py shallow
copied
ERROR: AddressSanitizer: heap-use-after-free on address 0x... at pc 0x... bp 0x... sp 0x...
READ of size 8 at 0x... thread T0
0x... is located 0 bytes inside of 16-byte region [0x...,0x...)
```

And with a copy that makes new parts, and a move that empties the old owner, 20,000 random rows of the same kind, under the same guard:

```text
$ python3 native.py rows
20000 rows, 119686 copies, 59523 moves, 399727 parts: each one freed exactly once
```

`python3 native.py rows-shallow` plays the rows with the wrong copy, and the guard stops it as well. In real C++ code you need none of these lines: with a `std::vector<Line>` the copy is deep, the move is right, and the end comes by itself.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Four tasks from a split order to a slow delete, with complete answers -->
**1. Split an order.** The kettle and the firewood go out early. Write `split(order, places, number)`: the named lines move into a new order. None may be copied, none lost, and a place that's named twice or doesn't exist is refused.

<details><summary>Answer</summary>

```python
# Exercise 1: part of an order goes out early. Its lines move, none is copied and none gets lost.
from step2 import Yard
from step3 import Order

def split(order, places, number):
    if len(set(places)) != len(places) or not all(0 <= p < len(order.lines) for p in places):
        raise ValueError("each place once, and only places that exist")
    early = Order(order.yard, number)
    early.lines = [order.lines[p] for p in places]
    order.lines = [part for p, part in enumerate(order.lines) if p not in places]
    return early
```

```text
$ python3 answer1.py
early [1, 3] 6600 | rest [2] 5000 | sum 11600
[0, 0] refused: each place once, and only places that exist
[5] refused: each place once, and only places that exist
[-1] refused: each place once, and only places that exist
freed: [1, 1, 1]
```

[build/answer1.py](build/answer1.py) also holds the calls. The `assert` in it stops the program if what stands behind it isn't true: here, that both totals together are still 11,600. It's a move of some parts. The yard shows that nothing was copied: three numbers, each freed once. The `-1` is refused on purpose, because Python would take it for the last line.

</details>

**2. Take over.** Write `take_over(other)`: an order throws its lines away and gets copies of the other one's. Then call it with the order itself, `first.take_over(first)`.

<details><summary>Answer</summary>

```python
# Exercise 2: an order takes over the lines of another one, and one day the other one is itself.
from step2 import Yard
from step3 import Order

class Wrong(Order):
    def take_over(self, other):
        self.destroy()
        for part in other.lines:
            self.add(*self.yard.read(part))

class Right(Order):
    def take_over(self, other):
        fresh = [self.yard.take(self.yard.read(part)) for part in other.lines]     # first the new ones
        self.destroy()                                                             # then the old ones go
        self.lines = fresh
```

```text
$ python3 answer2.py
Wrong  1008 takes over 1007: 4200 4200 | 1007 takes over itself: 0
Right  1008 takes over 1007: 4200 4200 | 1007 takes over itself: 4200
```

The calls stand below the two classes in [build/answer2.py](build/answer2.py). The wrong version frees first and then copies from what it has just freed. With itself as the source nothing is left. The right one makes the new parts first. It has a second advantage: if making them fails halfway, the old ones are still there. In C++ this is the classic mistake in `operator=`.

</details>

**3. A database that doesn't obey.** Write the two tables with `ON DELETE CASCADE` in SQLite, delete order 1007 and count the lines without an order. Do it with `PRAGMA foreign_keys = OFF` and with `ON`: a `PRAGMA` is SQLite's command for changing a setting.

<details><summary>Answer</summary>

```python
# Exercise 3: the same rule in a database. SQLite knows ON DELETE CASCADE, and by default it doesn't obey it.
import sqlite3

for switch in ("OFF", "ON"):
    db = sqlite3.connect(":memory:")
    db.execute(f"PRAGMA foreign_keys = {switch}")
    db.executescript("""
        CREATE TABLE orders (id INTEGER PRIMARY KEY);
        CREATE TABLE order_lines (order_id INTEGER NOT NULL REFERENCES orders ON DELETE CASCADE,
                                  place INTEGER, product TEXT, PRIMARY KEY (order_id, place));
        INSERT INTO orders VALUES (1007), (1008);
        INSERT INTO order_lines VALUES (1007, 1, 'kettle'), (1007, 2, 'blanket'), (1008, 1, 'kettle');
        DELETE FROM orders WHERE id = 1007;""")
    left = db.execute("SELECT count(*) FROM order_lines WHERE order_id NOT IN (SELECT id FROM orders)").fetchone()[0]
    print(f"foreign_keys {switch:3} lines without an order: {left}")
    db.close()
```

```text
$ python3 answer3.py
foreign_keys OFF lines without an order: 2
foreign_keys ON  lines without an order: 0
```

SQLite accepts the rule and by default doesn't enforce it [[14]](#r14). The setting belongs to each connection, so every program that opens the file has to turn it on.

</details>

**4. On paper.** A shop has 6,000,000 lines and no index on `order_id`. One look through the table costs 40 ns (billionths of a second) per line. How long does it take to delete a customer with 12 orders? And how long if the customer's orders are deleted one after the other by the program, in 12 statements?

<details><summary>Answer</summary>

One look: 6,000,000 × 40 ns = 0.24 s. Twelve orders: 12 × 0.24 = 2.9 s. With 12 statements it takes the same time, because the cascade also looks once per order. It only spreads the wait: each statement takes 0.24 s and can be committed alone. Only the index makes it fast.

</details>

The other programs of this page lie next to it: `native.py` (with `bytes`, `third`, `stale`, `unwatched`, `rows`, `shallow` or `rows-shallow`), `ends.py` (`order`, `half` or `del`), `copies.py` (`copy`, `escape` or `back`), `sum.py` (`orders` or `third`), `cascade.py` (`speed`, `plan`, `inside`, `rules`, `locks` or `missing`), `weigh.py` and `conflicts.py`. `native.py`, `ends.py` and `sum.py` need a C++ compiler, `ends.py` leaves out the Java column if there's no Java, and `cascade.py` starts a PostgreSQL server of its own in a temporary folder and removes it again.

# Reference
What people believe, the terms, and the sources.

<a id="rf-24"></a>
## `RF-24` Common Mistakes
<!-- Reference | Look it up | What people believe about parts and owners, and what's true -->
| What people say | What's true |
|---|---|
| "It has a field for it, so it owns it" | A field can hold a part or a note about somebody else's thing. In Python and Java both look the same |
| "Composition means favoring objects over inheritance" | That's another question with the same word: how to build new kinds of things. Here it's about one owner per part |
| "A copy is a copy" | A shallow one shares the parts, a deep one may copy too much, even the customer. Decide for each field |
| "After the move the old object is gone" | In C++ it's still there and has to be usable or at least destructible. In Rust the compiler forbids its use |
| "I only keep the address for a moment" | One added line is enough to make it wrong |
| "It printed the right value, so it's fine" | Freed memory often still holds the old value. Test with AddressSanitizer |
| "`del` or `__del__` cleans up" | `del` takes away one name. For cleanup use `with` |
| "The destructor runs in any case" | Not if the constructor failed. Then only the finished parts are cleaned up |
| "The foreign key has an index" | The table it points to has one. PostgreSQL doesn't create one on the pointing side |
| "`EXPLAIN` shows what a delete costs" | Not the cascades. `EXPLAIN ANALYZE` lists them as triggers, and really deletes |
| "Everything that belongs together belongs in one whole" | Only what has to be right together at every moment. The rest makes it large, slow to load and often locked |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | Every term with its picture from the harbor -->
The nine words of the scene, from whole to dangling reference, stand in the table of [`ID-04`](#id-04). These came later:

| Term | Meaning | At the harbor |
|---|---|---|
| Escaping reference | a reference to a part that got out of the whole | a key to the stove in a stranger's pocket |
| Destructor | the function that C++ runs at the end of an object | taking the boat apart |
| Dangling pointer | the address of something that's gone | Yusuf's note about berth 4 |
| Use after free | using such an address | sweeping at berth 4 anyway |
| Double free | freeing the same part twice | two crews for one stove |
| Leak | a part that nobody frees any more | a stove on the quay |
| Cascade | the database deletes the parts with the whole | everything bolted goes along |
| Quarantine | a freed block that isn't given out again yet | the red sign at the berth |
| AddressSanitizer | a compiler switch that checks every access | a guard at every berth |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | C++ draft N4950 (C++23), "Destructors", members are destroyed in the reverse order of their construction [link](https://timsong-cpp.github.io/cppwp/n4950/class.dtor) | `read` |
| <a id="r2"></a>2 | C++ draft N4950, "vector capacity", reallocation invalidates references, pointers and iterators [link](https://timsong-cpp.github.io/cppwp/n4950/vector.capacity) | `read` |
| <a id="r3"></a>3 | The Rust Reference, "Destructors" [link](https://raw.githubusercontent.com/rust-lang/reference/e88e83147c199adbf35ebf3619278fb20d310037/src/destructors.md) | `read` |
| <a id="r4"></a>4 | The Rust Programming Language, "What Is Ownership?" [link](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html) | `read` |
| <a id="r5"></a>5 | Python 3 documentation, "Data model", `__del__` [link](https://docs.python.org/3/reference/datamodel.html) | `read` |
| <a id="r6"></a>6 | Python 3 documentation, `copy` [link](https://docs.python.org/3/library/copy.html) | `read` |
| <a id="r7"></a>7 | Java Language Specification 25, chapter 14, `try`-with-resources [link](https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html) | `read` |
| <a id="r8"></a>8 | C++ Core Guidelines, C.20, C.21, R.3, R.4, R.20 [link](https://raw.githubusercontent.com/isocpp/CppCoreGuidelines/5baf9fe252d034e8363217efc6e12c2215f2a442/CppCoreGuidelines.md) | `read` |
| <a id="r9"></a>9 | PostgreSQL 17 documentation, "Constraints" [link](https://www.postgresql.org/docs/17/ddl-constraints.html) | `read` |
| <a id="r10"></a>10 | PostgreSQL 17 documentation, "Using EXPLAIN" [link](https://www.postgresql.org/docs/17/using-explain.html) | `read` |
| <a id="r11"></a>11 | PostgreSQL 17 documentation, `auto_explain` [link](https://www.postgresql.org/docs/17/auto-explain.html) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17 documentation, `CREATE INDEX` [link](https://www.postgresql.org/docs/17/sql-createindex.html) | `read` |
| <a id="r13"></a>13 | Oracle Database 19c, "Data Concurrency and Consistency", locks and foreign keys [link](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/data-concurrency-and-consistency.html) | `read` |
| <a id="r14"></a>14 | SQLite, "SQLite Foreign Key Support" [link](https://www.sqlite.org/foreignkeys.html) | `read` |
| <a id="r15"></a>15 | MongoDB manual, "MongoDB Limits and Thresholds" [link](https://www.mongodb.com/docs/manual/reference/limits/) | `read` |
| <a id="r16"></a>16 | GitLab documentation, "Loose foreign keys", as of December 2026 [link](https://docs.gitlab.com/development/database/loose_foreign_keys/) | `read` |
| <a id="r17"></a>17 | GitLab, "Decomposing the GitLab backend database, Part 1: Designing and planning", August 4, 2022 [link](https://about.gitlab.com/blog/2022/08/04/path-to-decomposing-gitlab-database-part1/) | `read` |
| <a id="r18"></a>18 | GitLab, "Decomposing the GitLab backend database, Part 2: Final migration and results", August 4, 2022 [link](https://about.gitlab.com/blog/2022/08/04/path-to-decomposing-gitlab-database-part2/) | `read` |
| <a id="r19"></a>19 | The Chromium Projects, "Memory safety" [link](https://www.chromium.org/Home/chromium-security/memory-safety/) | `read` |
| <a id="r20"></a>20 | Google Online Security Blog, "Use-after-freedom: MiraclePtr", September 13, 2022 [link](https://security.googleblog.com/2022/09/use-after-freedom-miracleptr.html) | `read` |
| <a id="r21"></a>21 | Google Online Security Blog, "MiraclePtr: protecting users from use-after-free vulnerabilities on more platforms", January 11, 2024 [link](https://security.googleblog.com/2024/01/miracleptr-protecting-users-from-use.html) | `read` |
| <a id="r22"></a>22 | Chromium source, `base/memory/raw_ptr.md` [link](https://raw.githubusercontent.com/chromium/chromium/4a2b414f04665bdf13f7ab4444e6b086f05494ca/base/memory/raw_ptr.md) | `read` |
| <a id="r23"></a>23 | Python 3 documentation, `gc` [link](https://docs.python.org/3/library/gc.html) | `read` |
| <a id="r24"></a>24 | International Maritime Organization, the Hong Kong Convention on the recycling of ships [link](https://www.imo.org/en/About/Conventions/Pages/The-Hong-Kong-International-Convention-for-the-Safe-and-Environmentally-Sound-Recycling-of-Ships.aspx) | `read` |
| <a id="r25"></a>25 | PostgreSQL 17 documentation, "Explicit Locking" [link](https://www.postgresql.org/docs/17/explicit-locking.html) | `read` |
| <a id="r26"></a>26 | uml-diagrams.org, "Composition", the filled diamond at the whole [link](http://www.uml-diagrams.org/composition.html) | `read` |
| <a id="r27"></a>27 | GitLab, "We are splitting our database into Main and CI", June 2, 2022 [link](https://about.gitlab.com/blog/2022/06/02/splitting-database-into-main-and-ci/) | `read` |
