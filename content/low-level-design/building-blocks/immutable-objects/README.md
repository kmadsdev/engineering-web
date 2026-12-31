<!-- HP-05.05 | deep | M -->
# Immutable Objects
`HP-05.05` [Low-Level Design](../../README.md) › Object-Oriented Design › Building Blocks · about 62 minutes

An immutable object never changes after it was made. Whoever wants another value makes another object, and everybody who holds the old one keeps exactly what they had. That sounds wasteful, and it removes whole families of errors: a price that's half old and half new, a date that changes under somebody's hands, a change that nobody can take back. After this page you can write such objects in Python and Java, say who can still change what, change one price among a million by copying about 1,200 bytes instead of 8 million, and name the cases in which writing in place is better.

**Needs**: [Classes & Objects](../classes-objects/README.md). **Leads to**: [Object Equality & Hashing](../object-equality-hashing/README.md), [Memory Models & Happens-Before](../../concurrency-basics/memory-models-happens-before/README.md), [Functional Programming](../../../languages-compilers/types-paradigms/functional-programming/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Recipe in Pencil</a></td><td>How a cake gets baked that stands in no recipe</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Numbered Sheets</a></td><td>How nobody has to wait, and nobody bakes half of a change</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Binder of Forty Pages</a></td><td>Why a new version of a thick book costs two sheets of paper</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Sheets to Objects</a></td><td>The same kitchen inside a computer, its eight words, and where you used it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 13 minutes</td></tr>
    <!-- Immutable Objects -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Immutable Objects</h3>
    <h8>One sheet in ink</h8></td>
    <td nowrap><code>IO-05</code></td><td><a href="#io-05">Immutable Class</a></td><td>Which four rules make a class whose objects never change</td></tr>
    <tr><td nowrap><code>IO-06</code></td><td><a href="#io-06">Copy-with & Builders</a></td><td>How to change one field of forty, and how to make something large</td></tr>
    <tr><td nowrap><code>IO-07</code></td><td><a href="#io-07">Shallow Immutability</a></td><td>Why a frozen object with a list inside can still change</td></tr>
    <!-- Sharing -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Sharing</h3>
    <h8>What gets easier</h8></td>
    <td nowrap><code>SH-08</code></td><td><a href="#sh-08">Snapshot Reads</a></td><td>Why you look at the arrow once and then never again</td></tr>
    <tr><td nowrap><code>SH-09</code></td><td><a href="#sh-09">Same Object, Same Content</a></td><td>Why comparing, undoing and looking up become cheap and safe</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Choosing</h3>
    <h8>Ink or pencil?</h8></td>
    <td nowrap><code>CH-10</code></td><td><a href="#ch-10">Where Immutability Loses</a></td><td>When you should write in place</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- Shared Structure -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Shared Structure</h3>
    <h8>Two new sheets of forty-one</h8></td>
    <td nowrap><code>PC-11</code></td><td><a href="#pc-11">Path Copying</a></td><td>How a new version gets by with a few new nodes</td></tr>
    <tr><td nowrap><code>PC-12</code></td><td><a href="#pc-12">Item 417,043 in Base 32</a></td><td>How the number of an item is its own directions, and what bytes a change copies</td></tr>
    <tr><td nowrap><code>PC-13</code></td><td><a href="#pc-13">Cost of One Change</a></td><td>From which size sharing pays, and what it takes from the readers</td></tr>
    <tr><td nowrap><code>PC-14</code></td><td><a href="#pc-14">Git Tree Objects</a></td><td>The binder of forty pages as real files, down to the hashes</td></tr>
    <!-- Threads -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Threads</h3>
    <h8>Eight readers, one arrow</h8></td>
    <td nowrap><code>TH-15</code></td><td><a href="#th-15">Reference Swap in Slow Motion</a></td><td>What each thread sees while a price changes</td></tr>
    <tr><td nowrap><code>TH-16</code></td><td><a href="#th-16">Lost Updates</a></td><td>Why two writers still need a rule although nobody writes over anything</td></tr>
    <!-- Memory -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Memory</h3>
    <h8>Ink, seals and paper bins</h8></td>
    <td nowrap><code>ME-17</code></td><td><a href="#me-17">Final, const & Read-Only Pages</a></td><td>Who stops a write to something that must never change</td></tr>
    <tr><td nowrap><code>ME-18</code></td><td><a href="#me-18">Garbage per Object</a></td><td>When a new object for each row costs something, and when it's free</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three programs in the kitchen</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">JMeter's Timestamps, 2017</a></td><td>How a shared formatter wrote times that never happened</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Clojure's Vector, 2007</a></td><td>How a language could make every list immutable without becoming slow</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Discord's Member List, 2019</a></td><td>When a list of 250,000 names was too large to be made anew</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Ink, arrow, binder</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Shared Price List in Five Steps</a></td><td>Five programs, from one price to a shop with undo</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It & Exercises</a></td><td>Four ways to lose the ink, and four tasks with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>The usual mistakes, each with the reason</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>Every term with its picture from the kitchen</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A kitchen with one recipe, a pencil and two people. No computer needed.

<a id="id-01"></a>
## `ID-01` Recipe in Pencil
<!-- The Idea | A scene | How a cake gets baked that stands in no recipe -->
A recipe for a birthday cake hangs on the fridge. It's written in pencil, so that it can be improved. Who would throw away a good sheet of paper because of one number?

![An open book with handwritten recipes under glass. In several lines single words are crossed out](./figures/cookbook.jpg)

*Figure 1: A handwritten cookbook. Look at the lines with crossed-out words: here somebody changed a recipe on the page itself, and whoever cooked from it had to notice. Photo: Kritzolina, "Handwritten cookbook by Dorothea Grimm exhibited in Grimmwelt Kassel", [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Handwritten_cookbook_by_Dorothea_Grimm.jpg). Scaled down.*

At three o'clock Gideon starts to bake. The sheet has three lines: 200 grams of flour, 100 grams of sugar, 3 eggs. He reads one line, goes to the table, weighs, comes back and reads the next one. At 3:02 flour and sugar are in the bowl, and he goes to look for the whisk.

At 3:03 Freya comes by. More guests are coming, so she wants a cake twice as big. She rubs out all three numbers and writes 400, 200 and 6. Her recipe is right in every line. She leaves.

At 3:10 Gideon is back at the fridge. Next line: 6 eggs. In they go.

![Four pictures. Gideon reads 200 grams of flour and 100 grams of sugar. Freya rubs out all three numbers and writes 400, 200 and 6. Gideon reads the third line, 6 eggs. In the end the cake is flat and tastes of egg](./figures/flat.svg)

*Figure 2: Gideon read three lines correctly, and Freya wrote three lines correctly. Together they made a cake of 200, 100 and 6, and no version of the recipe ever said that.*

Why didn't he notice? Because nothing looked wrong. The sheet was clean, each number on it was right, and the two old ones were already in his bowl. **The mistake isn't in any line. It's between the lines**, because the recipe changed while somebody was in the middle of it.

<a id="id-02"></a>
## `ID-02` Numbered Sheets
<!-- The Idea |  | How nobody has to wait, and nobody bakes half of a change -->
Freya and Gideon try a rule. Whoever is reading puts a red magnet on the sheet, and as long as it's there, nobody may write. The next cake is fine. But at 3:03 Freya stands at the fridge with her pencil and has to wait until 3:20, when Gideon's cake is in the oven and he takes the magnet away. And one day somebody will forget to take it off.

![Three pictures. Gideon has put a red magnet on the recipe. Freya stands there with her pencil and waits. At 3:20 the magnet is off and she may write](./figures/magnet.svg)

*Figure 3: The red magnet keeps the recipe whole. The price is that one person stands around while the other one bakes.*

Then Freya changes one thing. **She never rubs anything out again.** A changed recipe is a new sheet with a new number. She writes it at the table, where nobody reads it yet, and hangs it next to the old one. A green arrow on the fridge points to the newest sheet. When number 4 is complete, she moves the arrow. That's one single move, and before it and after it the arrow points to a whole recipe.

There's one rule for bakers: look at the arrow **once**, at the beginning, and stay with that number. At 3:15 Aunt Oda comes to bake a cake too. She looks at the arrow and takes number 4.

![Four pictures. At 3:00 Gideon looks at the arrow and takes number 3. Freya writes number 4 at the table. At 3:09 she moves the green arrow to number 4. Gideon reads 3 eggs from number 3, and Aunt Oda starts with number 4](./figures/sheets.svg)

*Figure 4: Gideon's cake is a perfect number 3, and Aunt Oda's is a perfect number 4. Freya didn't wait for him, and he didn't wait for her.*

At 3:20 his cake is in the oven. Now nobody needs number 3 any more, and it can go into the paper bin. Or it stays: if the big cake is a disaster, moving the arrow back brings the old recipe home in a second.

One accident is still possible. The next day Freya and Aunt Oda both take number 4 as their model. Freya wants less sugar, Oda fewer eggs, and each of them writes a number 5.

![Three pictures. Freya and Oda both start from number 4. The arrow first goes to Freya's number 5 with 150 grams of sugar. Then it goes to Oda's number 5, which has 200 grams of sugar again](./figures/writers.svg)

*Figure 5: Both sheets are flawless. But the arrow can point to only one of them, so Freya's change is gone, and nobody notices.*

So there's a second rule, for writers: **move the arrow only if it still points to the sheet that you started from.** If it doesn't, take the newest sheet and write your change once more.

![Two pictures. Oda sees that the arrow has moved to 5 and doesn't move it. She writes number 6 from Freya's number 5, and it has 150 grams of sugar and 5 eggs](./figures/writers_cure.svg)

*Figure 6: Oda writes three lines once more. Nobody waited, and both changes are in number 6.*

<a id="id-03"></a>
## `ID-03` Binder of Forty Pages
<!-- The Idea |  | Why a new version of a thick book costs two sheets of paper -->
A new sheet for one changed number is cheap as long as the recipe is one sheet. Over the years it becomes a binder: forty pages, and in front a list of contents that says which sheet is page 1, page 2 and so on. Does Freya have to copy forty pages now because the sugar on page 17 changes?

No. She writes a new page 17. Then she writes a new list of contents, in which 39 lines lead to the same sheets as before and one leads to the new page.

![Two lists of contents, number 3 and number 4. Both lead to the same 39 sheets. For page 17 number 3 leads to the old sheet and number 4 to the new one](./figures/binder.svg)

*Figure 7: Two complete binders out of 40 + 1 + 1 + 1 = 43 sheets. Number 4 cost two new ones, the other 39 belong to both.*

This works only because of the rule from before. If somebody rubbed something out on page 5, both binders would change. **Because no sheet ever changes, any number of binders can share it.** The rule that looked wasteful is what makes the new version cheap.

<a id="id-04"></a>
## `ID-04` From Sheets to Objects
<!-- The Idea |  | The same kitchen inside a computer, its eight words, and where you used it -->
A web shop sells a cake pan for 19.99 euros. In the computer that's a small group of values: 1999 cents, euro, "regular". Hundreds of people look at the page at the same time, and for each of them a part of the program reads those values, one after the other. Then a birthday week begins: 17.99, with the note "birthday week". If the program writes the new values over the old ones, somebody reads the amount before and the note after: "Birthday week! 19.99". That's Gideon's cake, only that his eight minutes are a few millionths of a second here.

If prices are never changed, the program makes a second price next to the first and then moves one arrow.

![On top the version in pencil: the amount was read before the change, the note after it, and the page shows birthday week 19.99. Below the version with two prices: a reader who began with number 3 finishes with number 3, the arrow now leads to number 4](./figures/computer.svg)

*Figure 8: The kitchen once more. Above, one price is written over while somebody reads. Below, there are two prices, and the arrow leads to one of them.*

| In the kitchen | In the computer | In plain words |
|---|---|---|
| A sheet with ink | **Immutable object** | A group of values that never changes after it was made. |
| A sheet in pencil | **Mutable object** | A group of values that can be written over. |
| Sheet number 3 | **Version** | One complete state, from before or after a change. |
| 200, 100 and 6 | **Torn read** | Half of what was read is old, half is new. |
| The red magnet | **Lock** | Whoever holds it works alone, the others wait. |
| The green arrow | **Reference** | It says where the newest version is. Moving it is one single step. |
| 39 sheets in two binders | **Structural sharing** | Two versions use the same unchanged parts. |
| The paper bin | **Garbage collection** | The program finds what nobody needs any more, and uses the space again. |

- **Where the picture stops being true.** Paper stays until somebody throws it away. A computer clears away an old version by itself, but only when nothing leads to it any more: a program that remembers all versions keeps them all. A cook sees two sheets and picks one, while a program follows its arrow blindly, so looking at it twice brings the old mistake back. And some things must be gone from every version, for example a name that somebody wants deleted. For that, sheets in ink are the worst place.
- **Where you've met it.** When you undo a step in a drawing program, when a shared document shows how it looked last Tuesday, or when a bank corrects a wrong booking with a second booking instead of an eraser: somebody kept the old version and made a new one.

**In one breath**: Never change a thing that others may be reading, make a new version and then move one arrow to it. Whoever began with the old version finishes with it, so nobody waits and nobody gets a mix of both. And because the old parts never change, the new version can use nearly all of them again.

How do you make an object that really can't change, and what do you do if it consists of a million parts?

# Level 2: How it works
The cake pan is now one of a million items in a shop. Many parts of the program read its price, and a few change prices.

**Words of this level.** **Class**, **object**, **field**, **method**, **constructor**: explained in [Classes & Objects](../classes-objects/README.md#id-03), here in short: the form, one filled-in card, one box on it, a piece of program that belongs to the form, and the piece that fills in a new card. **Thread**: one of several lines of work that run at the same time in one program and see the same objects. **List**: values in a row, found by their number, which starts at 0. **Dictionary**: values that are found by a **key**, such as a name. **Copy**: a second object with the same content. **Tuple**: Python's list in ink, `(1999, 1799)`: once made, it never changes. **Record**: Java's short form for a class that only holds values. **frozen** (Python) and **final** (Java): words in the program that say "this field is set once and never again". **Node**: a small piece of a large list, with room for a few values or for references to other pieces. **ns**, **µs**, **ms**: a billionth, a millionth and a thousandth of a second. **Byte**: eight bits, the space for one letter.

![Three readers on the left look at the box current. It leads to version 4 of the price list, version 3 is still in memory. On the right a writer makes version 4 and then moves current](./figures/parts.svg)

*Figure 9: The parts. Readers never write, the writer never touches what's already there, and the only thing that ever changes is the box `current`, the green arrow of the kitchen.*

One price change, from the wish to the page:

1. The writer reads `current` and gets version 3 of the price list.
2. It makes a new price from the old one: 1799 cents, "birthday week".
3. It makes version 4 of the list, which shares everything with version 3 except the way to this one price.
4. It looks whether `current` is still version 3 and moves it to version 4, in one go. If somebody was faster, it goes back to step 1.
5. Readers who come now get version 4. Readers who are at work finish with version 3.
6. When the last of them is done, the parts that only version 3 used are cleared away.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| A price | amount in whole cents, currency, label | set |
| The cake pan, before | 1999, `EUR`, "regular" | set |
| The cake pan, after 10 % off | 1799, `EUR`, "birthday week": 1999 × 0.9 = 1799.1, rounded to whole cents | calc |
| Price list | 1,000,000 items, the pan is item 417,043 | set |
| Places in one node of the shared list | 32 | set, as in the language Clojure ([`RC-20`](#rc-20)) |
| Readers at work when the price changes | 8 threads | set |
| Price changes | 100 per second | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Why amounts are whole cents is the subject of [Money & Precision](../../../apis-backend/correctness-patterns/money-precision/README.md).

<a id="io-05"></a>
## `IO-05` Immutable Class
<!-- Immutable Objects | One sheet in ink | Which four rules make a class whose objects never change -->
A sheet in ink needs more than a pen. The rule has to stand in the class, so that nobody has to remember it. Python has a short form for classes that mainly hold values, the **dataclass**: you list the fields, and Python writes the constructor. With `frozen=True` it also refuses to set a field later. In Java a record does the same.

```python
@dataclass(frozen=True)
class Price:
    cents: int
    currency: str
    label: str

    def __post_init__(self):            # runs at the end of the constructor
        if self.cents < 0: raise ValueError(f"cents: {self.cents}")
```

```java
record Price(long cents, String currency, String label) {
    Price { if (cents < 0) throw new IllegalArgumentException("cents: " + cents); }
}
```

Four rules stand behind both of them:

1. **All fields get their value in the constructor**, and none is ever set again.
2. **No method writes.** A method that sounds like a change returns a new object: `price.reduced(10, ...)`.
3. **What the fields lead to doesn't change either.** Numbers and texts are fine. A list isn't, and [`IO-07`](#io-07) shows why.
4. **Nobody can add a writable part**, for example with a **subclass**, a class that takes over everything from this one and adds something of its own. Java allows no subclass of a record. In Python that stays an agreement.

**What you get for it: a check that holds for ever.** The constructor refuses an amount below zero. From then on no ordinary line can make this price wrong, so no other method has to ask again. Whoever goes around the class on purpose still can ([`ME-17`](#me-17)), and two of Python's own tools, `copy` and `pickle` (it saves objects to a file and brings them back), fill in the fields of the new object without calling the constructor, so the check doesn't run. With a mutable object every method that writes has to keep the rule, as in [Encapsulation](../../four-pillars/encapsulation/README.md).

Sources: [[1]](#r1)[[2]](#r2)

<a id="io-06"></a>
## `IO-06` Copy-with & Builders
<!-- Immutable Objects |  | How to change one field of forty, and how to make something large -->
Freya doesn't write number 4 out of her head. She copies number 3 and changes one line. In code this is called **copy-with**: all fields as before, except the ones that you name.

```python
number4 = replace(number3, cents=1799, label="birthday week")
```

`replace` comes with Python's dataclasses. It calls the constructor, so the checks run for the new object too. Java's records have no such function so far (it has only been proposed), so you write a method such as `withCents(...)` yourself.

- **What's copied is the way to each field, not its content.** Both prices lead to the same text `"EUR"`. That's allowed because the text can't change.
- **The cost grows with the number of fields.** With 3 fields one `replace` took 1,228 ns on our computer, with 40 fields 21,599. Python is slow here, in Java it's a matter of nanoseconds. A class with 40 fields is better split into groups anyway: then a change copies one group and the object that holds the groups. That's the binder again.
- **For something large, use a builder.** If you add a million values to an immutable list one by one, you throw away 999,999 lists. Collect them in an ordinary mutable list that nobody else sees, and make the immutable one at the end: `tuple(values)`, `List.copyOf(values)`, or `"".join(parts)` for a text ([Strings](../../../data-structures-algorithms/linear-structures/strings/README.md) has the numbers). For the shared list of this page, where each value that's added copies up to four nodes, the difference is 3,966,176 nodes against 32,259.

**Being mutable in private is no sin.** Freya may use a pencil and an eraser at her table as long as she likes. The rule begins when somebody else can see the sheet.

Sources: [[1]](#r1)[[3]](#r3)

<a id="io-07"></a>
## `IO-07` Shallow Immutability
<!-- Immutable Objects |  | Why a frozen object with a list inside can still change -->
Freya writes "tins: see the list on the door" on her sheet, in ink. The sheet will never change. The list on the door hangs there with a pencil next to it.

That's the mistake that costs hours, because the class says `frozen` or `final`, and you look for the fault everywhere else. `final` in Java and `frozen` in Python protect the **field**: it will always lead to the same list. They say nothing about what's in the list.

![A frozen object with two fields. The name is inside it. The field tins is an arrow that can't be moved, and it leads outside to a list to which somebody adds star](./figures/shallow.svg)

*Figure 10: The arrow is in ink, the list isn't. Whoever made the list, or gets it from the object, can still write on it.*

Here a list of cake tins is packed in different ways. Then the receiver tries to add one, and after that whoever made the list writes on it:

```text
$ python3 who.py
Python                                 receiver   after the maker writes on it
frozen dataclass with a dict           can add    changes for everybody
MappingProxyType(tins)                 refused    changes for everybody
MappingProxyType(dict(tins))           refused    stays as it was
frozendict(tins), new in 3.15          refused    stays as it was

Java                                   receiver   after the maker writes on it
final List<String> tins                can add    changes for everybody
Collections.unmodifiableList(tins)     refused    changes for everybody
List.copyOf(tins)                      refused    stays as it was
record Cake(name, tins)                can add    changes for everybody
record with copyOf in its constructor  refused    stays as it was
```

Read the table from the right. `MappingProxyType` wraps a dictionary, `frozendict` is a dictionary in ink. A **read-only view** (`unmodifiableList`, `MappingProxyType`) stops the receiver, but it's a window onto the same list: when the maker writes, everybody sees it. Only a **copy that can't be written to** is really in ink. Make it in the constructor, as the last Java line does. Python's frozen classes refuse `self.tins = tuple(tins)` even there, so the usual way is `object.__setattr__(self, "tins", tuple(self.tins))` in `__post_init__`, before anybody else can see the object. The refusal is a method that the frozen class adds, and this call goes past it to the plain method that every Python object has. Exercise 1 does it.

**It doesn't go deeper by itself.** `List.copyOf` copies the list, not the things in it. If they are mutable, they still are. An object is immutable when everything that you can reach from it is. The way out is simple: build it from immutable parts, and there's nothing to copy. More about lists that leak out of an object stands in [Encapsulation](../../four-pillars/encapsulation/README.md#at-11), about shallow and deep copies in [Composition](../../class-relationships/composition/README.md#ow-07).

Sources: [[1]](#r1)[[4]](#r4)[[5]](#r5)[[6]](#r6)

<a id="sh-08"></a>
## `SH-08` Snapshot Reads
<!-- Sharing | What gets easier | Why you look at the arrow once and then never again -->
Immutable prices alone don't save the cake. Gideon also has to stay with his number. Look at these two functions:

```python
def right(shop):                        def wrong(shop):
    pan = shop.pan                          amount = shop.pan.cents
    return f"{pan.label}: {pan.cents}"      return f"{shop.pan.label}: {amount}"
```

The right one looks at `shop.pan` once and keeps what it got, a **snapshot**. The wrong one looks twice. Between the two looks the arrow can move, and then the amount comes from one price and the label from the next. We forced exactly this moment 1,000 times each. With the price in pencil 1,000 of 1,000 readings were torn, with immutable prices and one look 0, and with immutable prices and two looks 1,000 again. The zero isn't luck: [`TH-15`](#th-15) goes through every order in which the steps of a reader and a writer can follow each other, and in none of them a price that's looked up once is torn.

- **What belongs together hangs on one arrow.** If the price list and the list of discounts have an arrow each, a reader can get the old one and the new other one. Put both into one object, `Catalog(prices, discounts)`, and move a single arrow.
- **A snapshot can be old.** At 3:10 Gideon still bakes number 3 although number 4 exists. For a page view that's fine. For "is the last pan still in stock?" it isn't: there the decision and the change have to happen in one go, as in [`TH-16`](#th-16).
- **Don't keep it longer than one task.** A thread that takes a snapshot at the start of the day and never looks again sells at yesterday's prices, and holds the old version in memory.

Many databases, the programs that keep a shop's data for many users at once, work the same way: they keep the old version of an entry for a while, so that whoever is reading isn't disturbed by whoever writes.

<a id="sh-09"></a>
## `SH-09` Same Object, Same Content
<!-- Sharing |  | Why comparing, undoing and looking up become cheap and safe -->
If sheet 17 is the same piece of paper in both binders, nobody has to compare its words. With objects that never change, "the same object" always means "the same content", and three things follow.

- **Comparing takes one step.** `old is new` asks in Python whether two names lead to the same object. In JavaScript, the language of web pages, `===` does this. React, a widely used library that draws such pages, relies on it: if you hand it the identical object again, it skips drawing that part of the page. The other side of it is a well-known trap. If you write into the old object and hand it back, it's still the same object, so React sees no change and the screen may stay as it was. Make a new one:

  ```js
  pan.cents = 1799; setPan(pan);
  setPan({ ...pan, cents: 1799 });
  ```

  The first line hands back the same object and may show nothing. The second one makes a new price, and the page is drawn again.
- **It works in one direction only.** Different objects can have the same content. "Not the same object" means "look closer", not "changed".
- **Undo is keeping a reference.** The last hundred versions of a price list are a hundred references plus the parts that differ. To go back, you move the arrow. Nothing has to be computed backwards.
- **Keys stay findable.** A dictionary computes a number from each key, its **hash**, and this number says where the entry lies ([Hash Maps & Sets](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md)). If the key changes afterwards, the entry lies in the wrong place, and nobody finds it. That's why Python refuses a list as a key. For the same reason an immutable object can compute its hash once and keep it, as Java's `String` does. Two keys with the same content also need the same hash ([Object Equality & Hashing](../object-equality-hashing/README.md)).

Sources: [[7]](#r7)

<a id="ch-10"></a>
## `CH-10` Where Immutability Loses
<!-- Choosing | Ink or pencil? | When you should write in place -->
Nobody keeps the score of a card game by writing a new sheet after each point. Ink has a price, and sometimes it buys nothing.

```mermaid
flowchart TB
    A{"Can anybody else see it<br/>while it changes?"} -- "no" --> P["Write in place"]
    A -- "yes" --> B{"What changes?"}
    B -- "a small value as a<br/>whole: price, date" --> V["Immutable object,<br/>move one reference"]
    B -- "one item in a<br/>large collection" --> C{"Do readers need<br/>a stable picture?"}
    C -- "yes" --> S["Shared structure:<br/>copy only the way"]
    C -- "no, one item<br/>at a time" --> L["Mutable list or map<br/>with a lock"]
```

*Figure 11: The first question decides most cases. What only one function sees can be written in place, whatever it is.*

| | Immutable | Writes in place |
|---|---|---|
| Readers in several threads | no lock | lock, or torn reads |
| One change in a list of a million | 3,699 ns with sharing, 4,458,625 ns with a whole copy | 124 ns |
| Reading one item of it | 626 ns | 94 ns |
| Undo, history, comparing versions | nearly free | you have to build it |
| Memory while two versions live | both, minus what they share | one |

The times are from our Python programs, the one for writing in place without its lock, and [`PC-13`](#pc-13) takes them apart. Three cases in which ink is the wrong choice:

- **Many changes to large things that nobody else watches**: the pixels of a picture, a table in a simulation, a sum in a loop.
- **Secrets.** Text in Java (`String`) is immutable. So a password in it can't be overwritten after use, it stays in memory until the space is used again. Java's own security guide says to take a `char` array instead, a plain row of letters that the program can overwrite with zeros afterwards.
- **Data that somebody may order you to delete.** An event log or a backup that never changes still holds the name. Plan that before the first entry ([Right to Erasure](../../../security/privacy/right-to-erasure/README.md)).

Sources: [[8]](#r8)

A new version of a list with a million items costs about as much as a new version of a list with ten thousand. How can that be?

# Level 3: Under the hood
One price among a million changes: first the four small arrays that this costs, then the microseconds in which eight threads read on undisturbed. After that the garbage, the locks on the ink, and three teams who met all this in their own programs.

**Words of this level.** **Node**: a small array that holds values, or references to other nodes. **Root**: the node at the top. **Leaf**: a node at the bottom, which holds the values. **Depth**: how many nodes lie on the way from the root to a value. **Base 32**: numbers written with 32 digits, 0 to 31, so one digit is exactly 5 bits. **Heap**: the part of memory in which objects live. **Hash**: a number computed from content. **Reflection**: a way to look into objects and write to them while a program runs, past the class's own methods.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer, **LAB-MAC** | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Python for the measurements and tables | 3.15.3. The programs in Build your own ran with 3.9.6 | the computer used |
| Java | 26, its memory limited to 1 GB in [`ME-18`](#me-18) | the computer used |
| A Python tuple with 32 places | 48 + 32 × 8 = 304 bytes, in Python 3.9 it's 40 + 256 = 296 | calc, printed by path.py |
| A Java array with 32 references | 16 + 32 × 4 = 144 bytes, with a heap below 32 GB | calc |

<a id="pc-11"></a>
## `PC-11` Path Copying
<!-- Shared Structure | Two new sheets of forty-one | How a new version gets by with a few new nodes -->
Before paper was cheap, people did with whole books what Freya did with her pencil. They scraped the old text off and wrote a new one over it. Such a book is called a palimpsest.

![A double page in false colors. Black lines of a text run across it, and behind them stand the faint red letters of another one](./figures/palimpsest.jpg)

*Figure 12: Update in place. The black lines are a religious text of the 11th century, the red ones a text by the physician Galen in Syriac. Photo: "The Galen Syriac Palimpsest", OPenn, hosted by the University of Pennsylvania Libraries, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Galens%27_Palimpsest_1.jpg).*

A long list in one piece leaves only two choices: scrape, or copy everything. So the list is cut into pieces, like the binder. The values lie in small leaves. Above them stand nodes with references to the leaves, above these further nodes, up to one root.

**To change one value, copy the leaf, then the node that leads to the leaf, and so on up to the root.** Each copy differs from its original in one place. All other places lead to the same nodes as before.

![A tree with four places per node and sixteen values. Changing value 9 makes a new leaf and a new root. The other three leaves belong to both versions](./figures/path.svg)

*Figure 13: Sixteen values with four places per node. A change of item 9 makes two new nodes. Whoever holds the old root still sees the old list, down to the last value.*

Why does the way up have to be copied at all? Because the node above the new leaf has to lead to it. Writing that into the old node would change the old version. The chain ends at the root, and the new root **is** the new version.

For a list of `n` values with `w` places per node the depth is the smallest `d` with `w`<sup>`d`</sup> ≥ `n`. A change copies `d` nodes, so `d × w` places. The cost grows with the logarithm of `n` ([Big O](../../../data-structures-algorithms/asymptotic-analysis/big-o-omega-theta/README.md)). A data structure that keeps its old versions usable is called **persistent**. That has nothing to do with disks.

<a id="pc-12"></a>
## `PC-12` Item 417,043 in Base 32
<!-- Shared Structure |  | How the number of an item is its own directions, and what bytes a change copies -->
In the binder a list of contents says where page 17 is. The shared list needs none, because the number of an item already contains the way. Written in base 32, its first digit is the place in the root, its second the place one level below, and so on.

By hand for the cake pan: 417,043 = 12 × 32,768 + 23,827. Then 23,827 = 23 × 1,024 + 275, and 275 = 8 × 32 + 19. The digits are **12, 23, 8, 19**. For the processor it's even simpler, because 32 = 2<sup>5</sup>: it cuts the number into groups of five bits.

![The number 417,043 as twenty bits in four groups: 01100, 10111, 01000 and 10011, which are 12, 23, 8 and 19. Each group chooses the place in the node of its level, from the root to the leaf with the price 1999](./figures/index.svg)

*Figure 14: Twenty bits are the whole way. A change copies these four nodes and nothing else. Computed by path.py.*

```text
$ python3 path.py
417,043 in base 32: [12, 23, 8, 19]
in bits: 01100 10111 01000 10011
level 1: place 12 of 31, 296 bytes copied, 30 places lead to the same thing
level 2: place 23 of 32, 304 bytes copied, 31 places lead to the same thing
level 3: place  8 of 32, 304 bytes copied, 31 places lead to the same thing
level 4: place 19 of 32, 304 bytes copied, 31 places lead to the same thing
copied in all: 1,208 bytes, a plain list has 8,000,056
nodes made by a million appends, one by one: 3,966,176, built from the bottom up: 32,259

places  levels  places copied
     2      20             40
     4      10             40
     8       7             56
    16       5             80
    32       4            128
    64       4            256
   128       3            384
  1024       2          2,048
```

- **Four nodes instead of 8 MB.** The bytes are those of Python's tuples: 296 + 3 × 304 = 1,208. The root has only 31 places, because a million values need 1,000,000 ÷ 32,768 = 30.5 of them. The new price itself comes on top, in every design.
- **Why 32 places?** The last table shows both sides. With 2 places a change copies only 40 places, but each read takes 20 steps from node to node. With 1,024 a read takes 2 steps, and a change copies 2,048 places. 32 lies between them: 4 steps and 128 places.
- **Clojure does the same in Java**, with two lines of its source for the whole idea: `new Node(node.edit, node.array.clone())` copies a node, and `(i >>> level) & 0x01f` cuts out the next five bits. Its node is an object with two fields, `edit` and `array`. With an object header of 12 bytes that's 12 + 4 + 4 = 20, rounded to 24 bytes, plus 144 for the array. Four of them and a new `PersistentVector` object of 12 + 7 × 4 = 40 bytes make 4 × 168 + 40 = **712 bytes**. We computed this from the source and didn't run Clojure.
- **What this tree can't do** is squeeze a value in. Here the number is the way, so a new item at place 0 would get the way of the old one, and all million values would have to move by one place. Lists for that have nodes that may be partly full and split when they're full. And for prices that are found by a product code instead of a number, there are persistent maps: the hash of the code gives the way, and a change copies this way in the same manner.
- **The end of the list is special there.** Clojure keeps the last 1 to 32 values in an array of their own, the **tail**. A value that's added at the end usually copies only this tail, not the way from the root.

Sources: [[9]](#r9)[[10]](#r10)

<a id="pc-13"></a>
## `PC-13` Cost of One Change
<!-- Shared Structure |  | From which size sharing pays, and what it takes from the readers -->
For one sheet Freya just copies the sheet. For the binder it would be madness. Somewhere in between lies the size from which sharing pays, and here it is, measured:

```text
$ python3 bench.py
ns for one step                  100        1,000       10,000      100,000    1,000,000
whole copy, in ink               481        3,233       42,560      435,958    4,458,625
whole copy, a list               222        1,703       24,033      203,646    2,060,917
copy only the way              2,175        2,339        2,708        3,225        3,699
  its nodes alone                608          767        1,098        1,542        1,929
write in place                    11           11           20           38          124
read, plain list                  11           11           16           22           94
read, shared list                298          295          364          467          626
whole copy / way copied at 1,000: 1.4, at 1,000,000: 1,205
100 changes a second in a million items keep one core busy: 45 % or 0.04 %
replace() with 3 fields: 1,228 ns, with 40 fields: 21,599 ns
```

![Two axes with unequal steps. Copying the whole list grows from half a microsecond at a hundred items to more than four milliseconds at a million. Copying the way stays between two and four microseconds. Writing in place stays far below](./figures/cost.svg)

*Figure 15: Both axes grow by a factor of ten per step. The whole copy grows with the list, the copied way hardly at all. Measured by bench.py on LAB-MAC with Python 3.15.*

- **With 100 items the whole copy wins clearly, with 10,000 the copied way.** Around 1,000 it depends on the version of Python: with 3.15 the way was somewhat faster, with 3.9 the whole copy. For a few hundred items, copy the whole list and enjoy how simple it is.
- **Much of the time isn't the copying.** The row "its nodes alone" leaves out the check of the number and the new `SharedList` object around the root. That costs less than two microseconds, whatever the length: most of the time in a short list, about half in a list of a million.
- **"In ink" costs the plain list a second copy.** Python has to fill a mutable list and then make a tuple of it. The row below it copies only once, and its result can still be changed by anybody.
- **At a million the way costs 1,205 times less.** It copies 128 places instead of 1,000,000, which is about 7,800 times fewer. The measured lead is smaller, because each node also costs a function call, and the list as a whole its wrapping.
- **With 100 changes a second** whole copies would keep one processor core busy 45 % of the time, copied ways 0.04 %.
- **Writing in place stays the fastest by far**, and a plain list is also much faster to read, because it goes straight to the place. That's the price that every reader pays for the stable picture. In Python the gap is wide, since each level is a turn of a loop. In a compiled language it's narrower, but reading four nodes never gets cheaper than reading one.
- **Many changes at once** shouldn't be made one by one. Exercise 4 changes 100,000 prices in one go and makes 31,174 new nodes instead of copying 400,000. At some point the whole copy wins: it touches everything once and is done.

<a id="pc-14"></a>
## `PC-14` Git Tree Objects
<!-- Shared Structure |  | The binder of forty pages as real files, down to the hashes -->
You may have such a binder on your disk. Git stores each version of a project completely, and it still doesn't grow by the whole project with every commit. Here is a folder with forty pages, of which one is changed:

```text
$ python3 git40.py
objects after number 3: 42, after number 4: 45
  new: blob   a1663e6c53  48 bytes
  new: commit 64a1a6b772  207 bytes
  new: tree   e031b06581  1560 bytes
lines of the list of contents that stayed: 39 of 40
  100644 blob 8214201a1fd21ec95ec1e6ffd8ca2ba0b1130609  page-16.txt
  100644 blob c883d6c28d4eb16548a47aa09bc27af00443e228  page-17.txt
  100644 blob 8214201a1fd21ec95ec1e6ffd8ca2ba0b1130609  page-16.txt
  100644 blob a1663e6c538559a40bd9875a522a4f756a2aba22  page-17.txt
```

After the first commit there are 40 pages, 1 list of contents (`tree`) and 1 `commit`. The second one adds exactly three objects: the new page, a new list, and a commit that leads to this list. It's Figure 7 in bytes. The last four lines show pages 16 and 17 in both lists: page 16 has the same long number, page 17 a new one.

**That number is a hash of the content**, so a changed file can't keep its old name. An object that's named by its content is immutable by construction: other content would be another object. The branch `main` is the green arrow, one small file that's moved with each commit. Real projects have folders in folders, and then a change copies one list per level, exactly like the shared list. [Git Objects](../../../engineering-craft/git-internals/git-objects/README.md) shows them byte by byte.

Sources: [[11]](#r11)

<a id="th-15"></a>
## `TH-15` Reference Swap in Slow Motion
<!-- Threads | Eight readers, one arrow | What each thread sees while a price changes -->
Now the afternoon in the kitchen, as a computer lives it. A minute becomes a microsecond (µs). Eight threads each build a page with the cake pan. The first one is Gideon's.

![Slow motion in seven steps. Eight threads hold number 3. Freya's thread makes number 4 and moves the arrow, Gideon's thread finishes with number 3, a new thread gets number 4, and number 3 disappears when nobody holds it](./figures/swap.svg)

*Figure 16: Number 3 never changes and never moves. Only the arrow does. The times are set, the steps are those of story.py.*

```text
$ python3 story.py
 µs  threads that hold number 3   number 3    what happens
  0                           8   in memory   eight threads look at the arrow and get number 3
  2                           8   in memory   Gideon's thread reads the amount: 1999
  3                           8   in memory   Freya's thread makes number 4, nobody else can see it
  9                           8   in memory   one write: the arrow leads to number 4
 10                           8   in memory   Gideon's thread reads the label, still on number 3: regular
 15                           8   in memory   Aunt Oda's thread looks at the arrow: 1799, birthday week
 20                           0   gone        the last of the eight is done with number 3
```

Look at the row for 9 µs. **The whole change is one write of one reference**, and a processor stores a reference in one piece, so nobody can see half of it. Before it, number 4 was complete, but private. After it, the eight old readers still hold their own reference and don't notice.

In pencil the same afternoon has a gap. A reader takes two steps and a writer too, which gives six possible orders. This program plays all of them:

```text
$ python3 orders.py
2 lines:   6 orders, torn in pencil:   2, torn with sheets: 0
3 lines:  20 orders, torn in pencil:  10, torn with sheets: 0
6 lines: 924 orders, torn in pencil: 660, torn with sheets: 0
```

With two lines 2 of 6 orders are torn, with the three lines of the recipe 10 of 20, and with six lines 660 of 924. That's no probability, since a computer doesn't choose its orders evenly. It says something more useful: **with sheets, no order at all is torn**, so there's no rare one to wait for.

- **When does number 3 go?** Python counts the references to each object and frees it at once when the count reaches zero, in the row for 20 µs. Java finds out at one of its next collections.
- **The new object has to arrive complete.** In Java an immutable object may be handed to another thread without a lock if its fields are `final` and it didn't leak out of its own constructor, but a plain reference may still show that thread the old version, so the arrow itself is declared `volatile` or is an `AtomicReference` ([Memory Models & Happens-Before](../../concurrency-basics/memory-models-happens-before/README.md)).

Sources: [[12]](#r12)

<a id="th-16"></a>
## `TH-16` Lost Updates
<!-- Threads |  | Why two writers still need a rule although nobody writes over anything -->
Freya and Aunt Oda both started from number 4, and each hung up a number 5. Every sheet was flawless, and one change was missing. **Immutable objects protect readers. They don't put writers in order.**

```mermaid
sequenceDiagram
    participant F as Freya's thread
    participant C as current
    participant O as Oda's thread
    F->>C: read: list 1
    O->>C: read: list 1
    Note over F,O: both make a new list<br/>from list 1, nobody waits
    F->>C: still list 1? then list 2
    C-->>F: yes, moved
    O->>C: still list 1? then list 2
    C-->>O: no, it's list 2 now
    O->>C: read: list 2
    Note over O: change made<br/>again, from list 2
    O->>C: still list 2? then list 3
    C-->>O: yes, moved
```

*Figure 17: Looking and moving are one step. Whoever comes second repeats a little work, and no change gets lost. It's Oda's second try from the kitchen.*

This step is called [compare-and-swap](../../synchronization-primitives/compare-and-swap/README.md). Processors have an instruction for it, and Java offers it as `AtomicReference.compareAndSet` and, with the repetition built in, `updateAndGet`. Python's standard library has none, so step 5 of our shop puts a [lock](../../synchronization-primitives/mutex/README.md) around these two lines only.

- **The change must be repeatable.** It may run twice, so it only computes a new list. An email or a payment inside it would go out twice.
- **"Still the same object" means "still the same content".** So a list that was computed from it is right. It doesn't mean that nothing happened: somebody may have moved the arrow to list 2 and back to list 1. If that matters, for example for a log of all changes, compare a version number that only grows.
- **With many writers this gets slow**, because most of them repeat. If a hundred threads change prices all the time, collect the changes in a queue and let one thread make the new versions.

Sources: [[13]](#r13)

<a id="me-17"></a>
## `ME-17` Final, const & Read-Only Pages
<!-- Memory | Ink, seals and paper bins | Who stops a write to something that must never change -->
A note "please don't write here" isn't ink. Languages use the same words for very different protections. So we took a master key to four doors:

```text
$ python3 doors.py
Python, object.__setattr__ on a frozen dataclass: now 1799

java Doors.java
  WARNING: Final field cents in class Doors$Price has been mutated reflectively by class Doors
  WARNING: Use --enable-final-field-mutation=ALL-UNNAMED to avoid a warning
  WARNING: Mutating final fields will be blocked in a future release unless final field mutation is enabled
  class with a final field: now 1799
  record: refused
java --illegal-final-field-mutation=deny Doors.java
  class with a final field: refused
  record: refused

const int *look: the value behind it is now 1799
write to "EUR": stopped by SIGBUS
```

| Protection | Who stops the write | Who gets past it |
|---|---|---|
| Python `frozen=True` | a method of the class that refuses to set fields | `object.__setattr__`, in one line |
| C and C++ `const int *` | the compiler, and only through this name | whoever has another name for the same memory (1999 became 1799), or a cast that takes the `const` away |
| Java `final` field | compiler and runtime | reflection, with a warning since Java 26 |
| Java record | compiler and runtime | not reflection; native code still can, and the runtime assumes that it doesn't |
| Text constant in C | the processor: the memory page is marked read-only | the owner of the process, who can change the mark |

- **The third door is closing.** For many years a library could quietly write to a `final` field in Java. Java 26 warns, a later version is announced to refuse by default, and the option `--illegal-final-field-mutation=deny` lets you try that today. The reasons that its authors give are safer programs and possibly faster ones: a compiler can rely on a value only if it truly never changes.
- **`const` in C and C++ is a promise about a name**, not about the object. "I won't write here" isn't "nobody will write here".
- **The last door is the hardest.** The program was stopped by a signal from the system (`SIGBUS` on this Mac, usually `SIGSEGV` on Linux). It protects whole memory pages, of 16 KB on this Mac, so it's used for constants and program code, not for single prices.

For everyday work the first level is enough: it stops accidents, and accidents are what you have. Against an attacker who runs code inside your program, no `final` helps.

Sources: [[1]](#r1)[[14]](#r14)

<a id="me-18"></a>
## `ME-18` Garbage per Object
<!-- Memory |  | When a new object for each row costs something, and when it's free -->
Each new sheet sooner or later lands in the paper bin, and somebody has to carry it down. How bad is that? Here Java adds up 20 million rows, once with a plain number and twice with a new `Money` object per row:

```text
$ python3 garbage.py
Java 26 as usual
  one number, written in place    0.70 ns a row    0.0 bytes a row
  a new Money inside each row     0.70 ns a row    0.0 bytes a row
  the total is a new Money        2.95 ns a row   24.0 bytes a row
  collections: 79, together 68 ms
without escape analysis
  one number, written in place    0.70 ns a row    0.0 bytes a row
  a new Money inside each row     2.61 ns a row   24.0 bytes a row
  the total is a new Money        3.00 ns a row   24.0 bytes a row
  collections: 122, together 90 ms
```

A `Money` here takes 24 bytes: a header of 12, 8 for the amount and 4 for the reference to the currency.

- **The middle row is free in the usual run.** Each object lives only inside its row, the compiler sees that, and it never builds the object (**escape analysis**). The control run below switches this off, and the same line costs 24 bytes and about four times as long.
- **The last row is never free.** The running total passes from one row to the next, and here the compiler didn't manage to avoid the object. It costs 2.95 ns a row instead of 0.70.
- **Is that much?** 20 million rows make 480 MB of garbage and take 0.06 s instead of 0.014 s. In a program that also asks a database, nobody will ever notice. In the inner loop of a price engine it's a factor of four.
- **Dead objects are cheap, living ones aren't.** A collector of the usual kind visits what's still alive and skips the rest ([Tracing Garbage Collection](../../../languages-compilers/runtime-memory/tracing-garbage-collection/README.md)). The expensive habit is to keep many old versions, not to make many short-lived ones.

So make values immutable first and measure afterwards. If the profile shows such a loop, sum up in a local number and make one `Money` at the end.

<a id="rc-19"></a>
## `RC-19` JMeter's Timestamps, 2017
<!-- Real Cases | Three programs in the kitchen | How a shared formatter wrote times that never happened -->
**What people saw.** Apache JMeter sends test load to servers and writes a line with a time stamp for each answer. In March 2017 a user reported that the saved time stamp was "sometimes incorrect". No crash, just a wrong time in a file from which people read how fast their servers are.

**What happened inside.** JMeter runs many threads, and all of them used the same `SimpleDateFormat` object to turn a time into text. This class from Java's early days doesn't only know the pattern. It also has a field `calendar`, and formatting a date means writing it into that field first and then reading year, month and day back out, one by one. That's a recipe in pencil. We made Gideon's cake out of it, with a calendar that waits between the year and the month until the other thread is done:

```text
$ python3 start.py TornDate.java
he asked for 2026-12-31 and got 2026-06-15
she asked for 2027-06-15 and got 2027-06-15
```

Nobody asked for June 15, 2026. The year is his, month and day are hers.

**How often?** The next program gives one shared formatter to 1 to 16 threads. Each has its own date, reads it from text and writes it back, 32,000 times in all, and we repeated that 20 times:

```text
$ python3 dates.py
shared object      threads   wrong date (%)          exception (%)
                             least  middle  most     least  middle  most
SimpleDateFormat       1         0.0     0.0    0.0      0.0     0.0    0.0
SimpleDateFormat       2        31.9    43.2   49.9      0.0     0.1    0.6
SimpleDateFormat       4        70.0    78.4   82.7      0.0     0.1    2.8
SimpleDateFormat       8        76.7    83.9   90.0      0.1     0.1    4.7
SimpleDateFormat      16        76.9    85.5   89.3      0.1     0.1    0.2
DateTimeFormatter      1         0.0     0.0    0.0      0.0     0.0    0.0
DateTimeFormatter      2         0.0     0.0    0.0      0.0     0.0    0.0
DateTimeFormatter      4         0.0     0.0    0.0      0.0     0.0    0.0
DateTimeFormatter      8         0.0     0.0    0.0      0.0     0.0    0.0
DateTimeFormatter     16         0.0     0.0    0.0      0.0     0.0    0.0
```

![Two curves over the number of threads. The share of wrong dates climbs to far more than half with 4 threads. The share of exceptions stays close to 0. The new formatter stays at 0](./figures/dates.svg)

*Figure 18: Nearly all errors are silent. With 8 threads 83.9 % of the dates were wrong, and 0.1 % of the calls ended with an error message. The middle one of 20 runs each, measured by dates.py on LAB-MAC.*

This test does nothing but dates. In a real program the threads rarely meet in the same microsecond, so it goes wrong rarely, and that's harder to find.

**The cause.** One line: a formatter in a `static final` field, shared by everybody. `final` protected the arrow and not the calendar behind it. The documentation says so: "Date formats are not synchronized."

**What was changed.** Eleven days after the report JMeter kept only the pattern, a text, in the shared field, and used `FastDateFormat` from Apache Commons, which is made for several threads. It was released with version 3.2. Java itself had its answer since version 8: the package `java.time`. The proposal for it calls the missing thread safety of the old formatter "the cause of many hard to track down threading issues", and says that immutable classes should form the core. `DateTimeFormatter` is the row with the zeros.

In the kitchen: everybody baked from one sheet, and each baker first rubbed out what the last one had written.

Sources: [[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)[[19]](#r19)

<a id="rc-20"></a>
## `RC-20` Clojure's Vector, 2007
<!-- Real Cases |  | How a language could make every list immutable without becoming slow -->
**The problem.** Rich Hickey wanted a language for programs with many threads, and his conclusion was that uncontrolled writing in place "simply has to go". So in Clojure all the usual collections are immutable. With whole copies that would be unusable: filling a list with a million values one by one would copy it a million times.

**What's inside.** The vector is the shared list of this page: 32 places per node, five bits per level, and a tail for the end. Its source file carries the date July 5, 2007. The idea of such wide trees came from a paper by Phil Bagwell on hash tables. Hickey's step was to copy the way at each change, so that every old version stays whole.

Here is the change of one value, from Clojure 1.12.0. `level` starts at the number of bits above the leaf and falls by 5 per level:

```java
private static Node doAssoc(int level, Node node, int i, Object val){
	Node ret = new Node(node.edit,node.array.clone());
	if(level == 0)
		ret.array[i & 0x01f] = val;
	else {
		int subidx = (i >>> level) & 0x01f;
		ret.array[subidx] = doAssoc(level - 5, (Node) node.array[subidx], i, val);
	}
	return ret;
}
```

The line with `clone()` copies the sheet of this level. The line with `level - 5` puts the new sheet from below into its list of contents.

**What was missing, and what was added.** Whoever fills a new vector makes many versions that nobody ever sees. Since version 1.1 there are **transients** for this: a function takes a vector, gets a version it may write to, and closes it again at the end. Opening and closing take one step each, whatever the size. The project's own page gives the times for a vector of a million numbers, with Clojure 1.12 on Java 25: 8.4 ms as usual, 5.5 ms with a transient.

**How does the ink come back?** That's what the field `edit` in each node is for. It names the transient that made the node. Such a node may be written in place, any other one is copied first. Closing the transient clears the name, and from then on nobody owns the right to write. In the kitchen: Freya works with a pencil at her own table, and before the sheet goes to the fridge she traces it in ink.

Sources: [[9]](#r9)[[10]](#r10)[[20]](#r20)[[21]](#r21)

<a id="rc-21"></a>
## `RC-21` Discord's Member List, 2019
<!-- Real Cases |  | When a list of 250,000 names was too large to be made anew -->
**What people saw.** On the right side of Discord stands a list of who is there. It's sorted, and it changes whenever somebody comes or goes. The program behind it is written in Elixir, where all data is immutable. In a community with 100,000 members each arrival meant building a list with 100,001.

**What happened inside.** The team reported its worst cases for one insertion into 250,000 names, version after version:

| Design | Worst case for 250,000 | What has to be copied, as we read it |
|---|---:|---|
| Plain list, sorted by hand | about 170,000 µs, at the end | all links up to the place |
| `ordsets`, comes with the language | 27,000 µs | the same, with less work per step |
| `OrderedSet`: a list of cells, each a small sorted set | 19,000 µs, at the front | a full cell pushes one name into the next, and so on |
| The same, but a full cell splits in two | 640 µs, at the end | one cell, and the links to the cells before it |
| `SortedSet`, written in Rust | 3.68 µs, with 5,000 to 1,000,000 items | nothing: it writes in place |

![Three pictures of the member list. In one piece everything up to the new name is copied. In cells of fixed size each full cell pushes a name into the next one. With cells that split, one cell becomes two and the others stay](./figures/cells.svg)

*Figure 19: From the binder to its limit. Cutting the list into cells made the change small, and the last version gave up ink altogether.*

**The cause** wasn't a mistake. A list made of links can share only what lies **behind** the changed place, so an insertion at the end copies everything before it. The cells are a relative of the binder, one that can take a new page in the middle: with them the worst case fell from 27,000 to 640 µs, 42 times less.

**What was changed.** That still was the limit for the largest communities. So the team wrote the list in Rust. The rest of the program holds only a reference to it, and the list inside is changed in place. According to the post it then served every community on Discord, from 3 people to 200,000.

What to take from it: they kept immutable data everywhere else and gave it up in **one** place, behind a small interface, after measuring. In the kitchen: the guest list of a wedding with 250,000 guests hangs on a board with chalk, and one person holds the chalk.

Sources: [[22]](#r22)

# Build your own
A price, a race and a list that shares its parts, in five steps. In the end a test compares it with Python's own list more than a million times. You need Python 3.9 or newer. Put all files into one folder.

<a id="by-22"></a>
## `BY-22` Shared Price List in Five Steps
<!-- Build Your Own | Ink, arrow, binder | Five programs, from one price to a shop with undo -->
**Step 1: a price in ink.** Save it as `step1.py`. The class in pencil stays for comparison.

```python
# Step 1: the price of one cake pan, once in pencil and once in ink.
from dataclasses import dataclass, replace

class PencilPrice:                      # everybody may write on it
    def __init__(self, cents, currency, label):
        self.cents, self.currency, self.label = cents, currency, label

@dataclass(frozen=True)                 # ink: no field can be set again
class Price:
    cents: int
    currency: str
    label: str

    def __post_init__(self):            # looked at once, true for ever
        if type(self.cents) is not int or self.cents < 0:
            raise ValueError(f"not a number of cents: {self.cents!r}")

    def reduced(self, percent, label):  # a change is a new price
        if type(percent) is not int or not 0 <= percent <= 100:
            raise ValueError(f"not a percentage: {percent!r}")
        cents = (self.cents * (100 - percent) + 50) // 100      # whole cents, half a cent goes up
        return replace(self, cents=cents, label=label)

if __name__ == "__main__":
    number3 = Price(1999, "EUR", "regular")
    number4 = number3.reduced(10, "birthday week")
    print(number3)
    print(number4)
    print("the same currency object in both:", number3.currency is number4.currency)
    try:
        number3.cents = 1799
    except AttributeError as error:
        print("writing on number 3:", type(error).__name__, "-", error)
```

```text
$ python3 step1.py
Price(cents=1999, currency='EUR', label='regular')
Price(cents=1799, currency='EUR', label='birthday week')
the same currency object in both: True
writing on number 3: FrozenInstanceError - cannot assign to field 'cents'
```

The third line shows the first piece of sharing: both prices lead to one and the same `"EUR"`.

**Step 2: the cake, a thousand times** (`step2.py`)**.** Races are hard to test, because the bad moment is rare. Here two **barriers** force it: a barrier lets nobody through until both threads have arrived. So Freya writes exactly between Gideon's two looks, in every round.

```python
# Step 2: one thread reads a price in two steps, another one changes it in between.
import sys, threading
from step1 import PencilPrice, Price

OLD, NEW = (1999, "regular"), (1799, "birthday week")

class Shop:
    pan = None                          # the green arrow: leads to the newest price

def one_round(way):
    shop, seen = Shop(), []
    shop.pan = (PencilPrice if way == "pencil" else Price)(1999, "EUR", "regular")
    half_read, written = threading.Barrier(2, timeout=10), threading.Barrier(2, timeout=10)

    def gideon():
        pan = shop.pan                  # look at the arrow once
        cents = pan.cents
        half_read.wait(); written.wait()
        if way == "twice":
            pan = shop.pan              # a mistake: look at the arrow again
        seen.append((cents, pan.label))

    def freya():
        half_read.wait()
        if way == "pencil":
            shop.pan.cents = 1799       # rub out and write, field by field
            shop.pan.label = "birthday week"
        else:
            shop.pan = shop.pan.reduced(10, "birthday week")    # a new price, then the arrow
        written.wait()

    threads = [threading.Thread(target=gideon), threading.Thread(target=freya)]
    for t in threads: t.start()
    for t in threads: t.join()
    return seen[0]

if __name__ == "__main__":
    way = sys.argv[1] if len(sys.argv) > 1 else "pencil"
    if way not in ("pencil", "ink", "twice"):
        sys.exit("say pencil, ink or twice")
    results = [one_round(way) for _ in range(1000)]
    torn = [r for r in results if r not in (OLD, NEW)]
    print(f"{way}: {len(torn)} of {len(results)} rounds read a price that never existed")
    print("one of them:" if torn else "every round read:", (torn or results)[0])
```

```text
$ python3 step2.py pencil
pencil: 1000 of 1000 rounds read a price that never existed
one of them: (1999, 'birthday week')
```

```text
$ python3 step2.py ink
ink: 0 of 1000 rounds read a price that never existed
every round read: (1999, 'regular')
```

**Step 3: the binder** (`step3.py`)**.** The list is cut into tuples of 32 values, 32 of these lie in a tuple above them, and so on. The one at the top is `root`. The line `place = i // width ** level % width` cuts one digit out of the number `i`: `//` divides and drops the rest, `**` is "to the power of", and `%` keeps only the rest. For item 417 that's 417 // 32 = 13 in the root and 417 % 32 = 1 in the leaf. `_copy` is the heart: it goes down to the value and on the way back makes one new tuple per level. The same function also adds a value at the end.

```python
# Step 3: a long list of prices. A change makes a new list and shares nearly all of the old one.
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class SharedList:
    root: tuple = ()                    # tuples of tuples, the values lie at the bottom
    size: int = 0
    depth: int = 1                      # how many tuples lie on the way to a value
    width: int = 32                     # places in one tuple

    def __post_init__(self):
        if type(self.width) is not int or self.width < 2:
            raise ValueError("a node needs two places or more")

    @classmethod
    def of(cls, values, width=32):      # builds all levels from the bottom up
        cls(width=width)                # refuses a bad width
        nodes, depth = list(values), 0
        size = len(nodes)
        while depth == 0 or len(nodes) > 1:
            nodes = [tuple(nodes[k:k + width]) for k in range(0, len(nodes), width)]
            depth += 1
        return cls(nodes[0] if nodes else (), size, depth, width)

    def __len__(self):
        return self.size

    def _check(self, i):
        if type(i) is not int or not 0 <= i < self.size:
            raise IndexError(f"no item {i!r} in a list of {self.size}")

    def __getitem__(self, i):
        self._check(i)
        node = self.root
        for level in range(self.depth - 1, -1, -1):
            node = node[i // self.width ** level % self.width]
        return node

    def replaced(self, i, value):
        self._check(i)
        return replace(self, root=self._copy(self.root, self.depth - 1, i, value))

    def appended(self, value):
        root, depth = self.root, self.depth
        if self.size == self.width ** depth:        # full: one more level on top
            root, depth = (root,), depth + 1
        return replace(self, root=self._copy(root, depth - 1, self.size, value), size=self.size + 1, depth=depth)

    def _copy(self, node, level, i, value):         # copies one node on each level
        place = i // self.width ** level % self.width
        if level:
            below = node[place] if place < len(node) else ()
            value = self._copy(below, level - 1, i, value)
        return node[:place] + (value,) + node[place + 1:]

def nodes(shared):                      # the ids of all its tuples
    found, level = set(), [shared.root]
    for depth in range(shared.depth, 0, -1):
        found.update(map(id, level))
        level = [child for node in level for child in node] if depth > 1 else []
    return found

if __name__ == "__main__":
    number3 = SharedList.of([1999] * 1000)
    number4 = number3.replaced(417, 1799)
    before, after = nodes(number3), nodes(number4)
    print("item 417 in number 3:", number3[417], "| in number 4:", number4[417])
    print(f"number 3 has {len(before)} nodes on {number3.depth} levels")
    print(f"number 4 has {len(after - before)} new ones and shares {len(after & before)}")
    million = SharedList.of([1999] * 1_000_000)
    changed = million.replaced(417_043, 1799)
    print(f"a million: {len(nodes(million)):,} nodes, {len(nodes(changed) - nodes(million))} new ones for a change")
```

```text
$ python3 step3.py
item 417 in number 3: 1999 | in number 4: 1799
number 3 has 33 nodes on 2 levels
number 4 has 2 new ones and shares 31
a million: 32,259 nodes, 4 new ones for a change
```

By hand: 1,000 values fill 32 leaves (1,000 ÷ 32 = 31.25) under one root, so 33 nodes. For a million it's 31,250 + 977 + 31 + 1 = 32,259.

**Step 4: prove it** (`step4.py`)**.** The test builds every length from 0 to 1,100, with 4 and with 32 places per node, and compares each place with a plain list. Then it makes 1,000 random changes, keeps all versions, and looks at the end whether any old one has changed. It also counts the new nodes of each step: there have to be exactly as many as the list has levels.

```python
# Step 4: the test. A plain Python list is always right, so the shared list has to agree with it.
import random
from step3 import SharedList, nodes

def lengths(width):
    shared, plain, checks = SharedList(width=width), [], 0
    for n in range(1101):
        assert len(shared) == n and all(shared[i] == plain[i] for i in range(n)), (width, n)
        assert SharedList.of(plain, width) == shared, (width, n)
        checks += n
        longer = shared.appended(n * 7)
        assert len(nodes(longer) - nodes(shared)) == longer.depth and len(shared) == n
        shared, plain = longer, plain + [n * 7]
    return checks

def changes(start, seed=5):
    dice, shared, plain = random.Random(seed), start, list(start)
    kept = [(shared, plain)]
    for step in range(1000):
        i = dice.randrange(1000)
        newer = shared.replaced(i, -step)
        if len(nodes(newer) - nodes(shared)) != shared.depth:
            return f"change {step + 1}: {len(nodes(newer) - nodes(shared))} new nodes instead of {shared.depth}"
        shared, plain = newer, plain[:i] + [-step] + plain[i + 1:]
        kept.append((shared, plain))
    wrong = sum(list(s) != p for s, p in kept)
    return f"{len(kept):,} versions kept, {wrong} of them changed later"

if __name__ == "__main__":
    for width in (4, 32):
        print(f"{width:2} places: {lengths(width):,} reads agree;", changes(SharedList.of(range(1000), width)))
```

```text
$ python3 step4.py
 4 places: 605,550 reads agree; 1,001 versions kept, 0 of them changed later
32 places: 605,550 reads agree; 1,001 versions kept, 0 of them changed later
```

**Step 5: the shop** (`step5.py`)**.** One arrow, all versions, and the rule for writers. The program forces the accident of Figure 17: both writers start from the same list.

```python
# Step 5: the shop. Readers never wait, two writers lose nothing, and every old version can come back.
import sys, threading
from step1 import Price
from step3 import SharedList

class Shop:
    def __init__(self, prices):
        self._versions, self._moving = [prices], threading.Lock()

    @property
    def current(self):                  # the green arrow
        return self._versions[-1]

    def change(self, make):             # make: takes the old list, returns the new one
        while True:
            old = self.current
            new = make(old)             # the long part, and nobody waits for it
            with self._moving:          # look and move in one go
                if self.current is old:
                    self._versions.append(new)
                    return new
            # somebody was faster: once more, with their version

    def go_back(self, number):          # an old version becomes the newest one
        if type(number) is not int or not 1 <= number <= len(self._versions):
            raise ValueError(f"no version {number!r}")
        return self.change(lambda _: self._versions[number - 1])

def cheaper(item, percent):
    return lambda prices: prices.replaced(item, prices[item].reduced(percent, f"-{percent} %"))

if __name__ == "__main__":
    start = SharedList.of([Price(1999 + k, "EUR", "regular") for k in range(1000)])
    if sys.argv[1:] == ["careless"]:    # both start from the same version, nobody looks again
        freya, aunt = cheaper(0, 10)(start), cheaper(1, 20)(start)
        arrow = freya
        arrow = aunt
        print("pan:", arrow[0].cents, "| tin:", arrow[1].cents)
    else:
        shop, meet, calls = Shop(start), threading.Barrier(2, timeout=10), []
        def together(make):             # on the first try both have read the same version
            def slow(prices):
                calls.append(1)
                if prices is start: meet.wait()
                return make(prices)
            return slow
        writers = [threading.Thread(target=shop.change, args=[together(make)])
                   for make in (cheaper(0, 10), cheaper(1, 20))]
        for t in writers: t.start()
        for t in writers: t.join()
        print("pan:", shop.current[0].cents, "| tin:", shop.current[1].cents, "| lists made for 2 changes:", len(calls))
        shop.go_back(1)
        print("back to number 1:", shop.current[0].cents, "| the same object:", shop.current is start)
```

```text
$ python3 step5.py
pan: 1799 | tin: 1600 | lists made for 2 changes: 3
back to number 1: 1999 | the same object: True
```

Three lists were made for two changes, because the second writer had to repeat. And going back to number 1 brings the very same object, not a reconstruction. This shop keeps every version for ever. A real one would keep the last hundred.

<a id="by-23"></a>
## `BY-23` Break It & Exercises
<!-- Build Your Own |  | Four ways to lose the ink, and four tasks with answers -->
**Look at the arrow twice.** The prices are in ink, and the cake is back:

```text
$ python3 step2.py twice
twice: 1000 of 1000 rounds read a price that never existed
one of them: (1999, 'birthday week')
```

**Forget one copy.** The list in `forgetful.py` writes the new value into the old leaf, in the line `node[i % self.width] = value`. If you only look at the new version, everything seems right. The old one gives it away. This is the class, the lines that build and test it stand in [the file](./build/forgetful.py):

```python
class ForgetfulList(SharedList):        # the classic mistake: the lowest node isn't copied
    def replaced(self, i, value):
        self._check(i)
        node = self.root
        for level in range(self.depth - 1, 0, -1):
            node = node[i // self.width ** level % self.width]
        node[i % self.width] = value    # writes on a sheet that older versions share
        return self
```

```text
$ python3 forgetful.py
item 417 in the new version: -1 | in the old one: -1
the test says: change 1: 0 new nodes instead of 2
```

**Forget to look before you move.** Both writers start from list 1, and the last one wins:

```text
$ python3 step5.py careless
pan: 1999 | tin: 1600
```

The pan costs 1999 again. Freya's discount is lost, and there's no error message.

**Extend it: what changed?** Two versions of a million prices differ in two items. Because the same object means the same content, [`diff.py`](./build/diff.py) skips everything that's shared. Its core:

```python
def changed(old, new):
    if (old.size, old.width) != (new.size, new.width):
        raise ValueError("only for two versions of the same size and width")
    looks, found = 0, []
    pairs = [(old.root, new.root, 0)]
    for level in range(old.depth):
        below = []
        for a, b, first in pairs:
            for place, (x, y) in enumerate(zip(a, b)):
                looks += 1
                if x is not y: below.append((x, y, (first + place) * old.width))
        pairs = below
    return [(at // old.width, x, y) for x, y, at in pairs if x != y], looks
```

```text
$ python3 diff.py
[(12, 1999, 1799), (417043, 1999, 1799)]
223 pairs looked at instead of 1,000,000
```

**Exercise 1 (easy).** `Cake` is a frozen dataclass with a name and a list of tins. Can you use a cake as a key in a dictionary? What has to change?

<details><summary>Answer</summary>

Not with a list inside: Python computes the hash of a frozen dataclass from its fields, and a list has none. Take a tuple, and make it in the constructor, so that nobody outside holds the original. `object.__setattr__` is the master key of [`ME-17`](#me-17). Here it's used once, before anybody else can see the object.

```python
@dataclass(frozen=True)
class Cake:
    name: str
    tins: list

@dataclass(frozen=True)
class SafeCake:
    name: str
    tins: tuple

    def __post_init__(self):            # self.tins = ... is refused here too, so this is the usual way
        object.__setattr__(self, "tins", tuple(self.tins))
```

[The file](./build/answer1.py) then adds "star" to the original list and tries both cakes as a key:

```text
$ python3 answer1.py
frozen with a list:  ['round', 'square', 'star']
frozen with a tuple: ('round', 'square')
usable as a key: no, unhashable type: 'list'
usable as a key: True
```

</details>

**Exercise 2 (medium).** Write `without_last(shared)`, which returns the list without its last value. Empty nodes and unneeded levels shall disappear.

<details><summary>Answer</summary>

```python
def without_last(shared):
    if not shared.size:
        raise IndexError("nothing to take away")
    last, width = shared.size - 1, shared.width

    def cut(node, level):
        place = last // width ** level % width
        below = cut(node[place], level - 1) if level else ()
        return node[:place] + ((below,) if below else ())

    root, depth = cut(shared.root, shared.depth - 1), shared.depth
    while depth > 1 and len(root) < 2:              # a level with one child, or none, isn't needed
        root, depth = (root[0] if root else ()), depth - 1
    return replace(shared, root=root, size=last, depth=depth)
```

[The file](./build/answer2.py) takes 1,100 values away one by one, with 4 and with 32 places per node:

```text
$ python3 answer2.py
1,100 times one less, and the full list is still full
```

The comparison `shorter == SharedList.of(...)` is strict: it also compares the depth, so a level too many would be found.

</details>

**Exercise 3 (medium).** A shop with 100,000 prices keeps its last 1,000 versions, each with one change. Estimate the memory for the lists, with sharing and with whole copies. Then measure it.

<details><summary>Answer</summary>

In Python 3.9 a change copies 4 nodes: two of 296 bytes at the bottom, one with 32 places above them, and a root with 4 places, 72 bytes. That's 3 × 296 + 72 = 960 bytes, and 999 changes make 0.96 MB on top of the first list. Whole copies take 1,000 × 0.8 MB = 800 MB. The heart of [`answer3.py`](./build/answer3.py) counts every tuple once, however many versions share it:

```python
def weigh(versions):                    # each tuple counts once, however many versions share it
    seen, total = set(), 0
    for shared in versions:
        level = [shared.root]
        for depth in range(shared.depth, 0, -1):
            level = [node for node in level if id(node) not in seen]
            seen.update(map(id, level)); total += sum(map(sys.getsizeof, level))
            level = [child for node in level for child in node] if depth > 1 else []
    return total
```

```text
$ python3 answer3.py
one list: 0.95 MB
1,000 versions that share: 1.91 MB
1,000 plain copies: 800 MB
```

</details>

**Exercise 4 (hard).** A sale changes 100,000 of a million prices. Write a function that makes the new version in one go and copies no node twice.

<details><summary>Answer</summary>

Group the changes by the place that they take in a node, copy the node once into a mutable list, and go down with each group. The mutable list is private, so it's allowed: this is a builder, and Clojure's transients rest on the same idea.

```python
def replaced_many(shared, changes):
    for i in changes:
        shared._check(i)

    def copy(node, level, items):
        new, groups = list(node), {}                # a node in pencil, that nobody else can see
        for i in items:
            groups.setdefault(i // shared.width ** level % shared.width, []).append(i)
        for place, inside in groups.items():
            new[place] = copy(node[place], level - 1, inside) if level else changes[inside[-1]]
        return tuple(new)                           # and now in ink
    return replace(shared, root=copy(shared.root, shared.depth - 1, list(changes))) if changes else shared
```

[The file](./build/answer4.py) makes 1, 1,000 and 100,000 changes with it and checks each result:

```text
$ python3 answer4.py
      1 changes:      4 new nodes, one by one       4 copies
  1,000 changes:  1,630 new nodes, one by one   4,000 copies
100,000 changes: 31,174 new nodes, one by one 400,000 copies
```

With 100,000 changes nearly every leaf is hit: 31,174 of 32,259 nodes are new. At that point you may as well build the whole list again.

</details>

The other programs next to this page print its tables: `path.py`, `orders.py`, `story.py`, `git40.py` and `bench.py` need only Python. `who.py`, `doors.py`, `garbage.py` and `dates.py` also need Java 26, and `doors.py` a C compiler. They look for both with `start.py`, which says in one sentence what's missing. Keep the folder `build` next to them.

# Reference
The usual mistakes, the words, and where each number comes from.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | Look it up | The usual mistakes, each with the reason -->
| Said or done | What's true |
|---|---|
| "It's `final`, so it can't change." | The field can't. The list behind it can ([`IO-07`](#io-07)). |
| "`unmodifiableList` makes a list immutable." | It's a window. Whoever holds the original still writes, and everybody sees it. |
| "Immutable means thread-safe, so I need nothing else." | Each object is safe. Reading the reference twice, or moving it without looking, still goes wrong ([`SH-08`](#sh-08), [`TH-16`](#th-16)). |
| "Every change copies everything." | Only the way: 4 nodes of 32,259 ([`PC-12`](#pc-12)). |
| "Then it's as fast as writing in place." | No. In our Python programs both reading and changing a million items cost far more than in a plain list ([`PC-13`](#pc-13)). |
| "All those objects will kill the garbage collector." | Short-lived ones are cheap, sometimes free. Keeping every version is what fills the memory ([`ME-18`](#me-18)). |
| "A different object means that something changed." | It can have the same content. Only "the same object, so the same content" is certain. |
| "Our dates are fine, there was never an exception." | With 4 threads on one `SimpleDateFormat` most dates were wrong in the middle run, and in none of the 20 did more than five calls in a hundred complain ([`RC-19`](#rc-19)). |
| "Immutable data can't be deleted, so the law doesn't apply." | It applies. The design has to answer that before the first entry. |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | Every term with its picture from the kitchen -->
The eight words of the scene, from immutable object to garbage collection, stand in the table of [`ID-04`](#id-04). These came later:

| Term | Meaning | In the kitchen |
|---|---|---|
| Snapshot | the version that a reader took at the start and keeps | "I'm baking number 3" |
| Copy-with | a new object that differs in the named fields | copying the sheet, with one new line |
| Builder, transient | a mutable form that nobody else sees, closed at the end | the draft on Freya's table |
| Shallow immutability | the object can't change, things that it leads to can | "tins: see the list on the door" |
| Read-only view | you can't write through it, others can write behind it | the recipe behind a window |
| Path copying | new nodes only on the way from the root to the change | a new page 17 and a new list of contents |
| Persistent data structure | all old versions stay usable | the shelf with all binders |
| Compare-and-swap | move the reference only if it's still the expected one | "does the arrow still point to number 4?" |
| Lost update | two new versions from one old one, and only one survives | two sheets with the number 5 |
| Escape analysis | the compiler finds objects that never leave a function and doesn't build them | a sum in your head instead of on paper |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Python 3.15 documentation, `dataclasses`, frozen instances and `replace` [link](https://docs.python.org/3/library/dataclasses.html) | `read` |
| <a id="r2"></a>2 | Java Language Specification 26, 8.10 "Record Classes" [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-8.html) | `read` |
| <a id="r3"></a>3 | OpenJDK, JEP 468: Derived Record Creation, status "Candidate" on December 31, 2026 [link](https://openjdk.org/jeps/468) | `read` |
| <a id="r4"></a>4 | Java 26 API, `java.util.List`, "Unmodifiable Lists" [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/List.html) | `read` |
| <a id="r5"></a>5 | Python 3.15 documentation, `types.MappingProxyType` [link](https://docs.python.org/3/library/types.html) | `read` |
| <a id="r6"></a>6 | Java 26 API, `java.util.Collections.unmodifiableList` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/Collections.html) | `read` |
| <a id="r7"></a>7 | React documentation, `useState`, the comparison with `Object.is` [link](https://react.dev/reference/react/useState) | `read` |
| <a id="r8"></a>8 | Java 26, Cryptography Architecture Reference Guide, "Using Password-Based Encryption" [link](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) | `read` |
| <a id="r9"></a>9 | Clojure 1.12.0 source, `PersistentVector.java` and `APersistentVector.java` [link](https://raw.githubusercontent.com/clojure/clojure/clojure-1.12.0/src/jvm/clojure/lang/PersistentVector.java) | `read` |
| <a id="r10"></a>10 | J. N. L'orange, "Understanding Clojure's Persistent Vectors, pt. 1", 2013 [link](https://hypirion.com/musings/understanding-persistent-vector-pt-1) | `read` |
| <a id="r11"></a>11 | S. Chacon, B. Straub, "Pro Git", 10.2 "Git Objects" [link](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects) | `read` |
| <a id="r12"></a>12 | Java Language Specification 26, 17.5 "`final` Field Semantics" [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-17.html) | `read` |
| <a id="r13"></a>13 | Java 26 API, `AtomicReference` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/concurrent/atomic/AtomicReference.html) | `read` |
| <a id="r14"></a>14 | OpenJDK, JEP 500: Prepare to Make Final Mean Final, Java 26 [link](https://openjdk.org/jeps/500) | `read` |
| <a id="r15"></a>15 | Apache JMeter, bug 60830, opened March 7, 2017, with its comments [link](https://github.com/apache/jmeter/issues/4322) | `read` |
| <a id="r16"></a>16 | Apache JMeter, the repair of bug 60830, March 18, 2017 [link](https://github.com/apache/jmeter/commit/6f8371cce06d72430017235e7aeca53bfd635389) | `read` |
| <a id="r17"></a>17 | OpenJDK 26 source, `SimpleDateFormat.java`, with the section "Synchronization" [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/text/SimpleDateFormat.java) | `read` |
| <a id="r18"></a>18 | JSR 310: Date and Time API, the proposal [link](https://jcp.org/en/jsr/detail?id=310) | `read` |
| <a id="r19"></a>19 | Java 26 API, `DateTimeFormatter` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/time/format/DateTimeFormatter.html) | `read` |
| <a id="r20"></a>20 | Clojure, "Rationale" [link](https://clojure.org/about/rationale) | `read` |
| <a id="r21"></a>21 | Clojure, "Transient Data Structures" [link](https://clojure.org/reference/transients) | `read` |
| <a id="r22"></a>22 | M. Nowack, Discord, "Using Rust to Scale Elixir for 11 Million Concurrent Users", May 17, 2019 [link](https://discord.com/blog/using-rust-to-scale-elixir-for-11-million-concurrent-users) | `read` |
