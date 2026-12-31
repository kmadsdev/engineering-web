<!-- HP-05.06 | deep | M -->
# Object Equality & Hashing
`HP-05.06` [Low-Level Design](../../README.md) › Object-Oriented Design › Building Blocks · about 59 minutes

When are two things the same? People answer without thinking, and a program needs a rule. The rule decides whether a customer is found again, whether a list holds a name twice, and whether a map of a million entries says "not there" about something that lies in it. After this page you can choose the right rule for a class, write it so that every map can trust it, find the entry that a wrong rule has lost, and test the promises of any class with a small checker that you built yourself.

**Needs**: [Classes & Objects](../classes-objects/README.md), [Hash Maps & Sets](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md). **Leads to**: [Immutable Objects](../immutable-objects/README.md), [Flyweight](../../structural-patterns/flyweight/README.md), [Design a Concurrent HashMap](../../concurrency-problems/design-a-concurrent-hashmap/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Cards by Hair Color</a></td><td>How a card gets lost although it lies exactly where it was put</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Lubomirs</a></td><td>How two people end up on one card, and what a number does for both faults</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Ring of Shades</a></td><td>Why "looks the same" can't sort anything into drawers</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Drawers to a Map</a></td><td>The same cupboard inside a computer, its words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 13 minutes</td></tr>
    <!-- Sameness -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Sameness</h3>
    <h8>Decide first</h8></td>
    <td nowrap><code>SA-05</code></td><td><a href="#sa-05">Three Kinds of "The Same"</a></td><td>The same object, the same content or the same number, and which one a class needs</td></tr>
    <!-- The Promises -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Promises</h3>
    <h8>What every map relies on</h8></td>
    <td nowrap><code>PR-06</code></td><td><a href="#pr-06">Five Promises</a></td><td>What an equality has to keep, and what breaks one after the other</td></tr>
    <tr><td nowrap><code>PR-07</code></td><td><a href="#pr-07">Drawer First, Then Equal</a></td><td>Four combinations of two answers, and which of them loses data</td></tr>
    <tr><td nowrap><code>PR-08</code></td><td><a href="#pr-08">Writing Both Rules</a></td><td>Let the language write them, and what to do by hand</td></tr>
    <tr><td nowrap><code>PR-09</code></td><td><a href="#pr-09">Parent & Child</a></td><td>Why a child class with one more field can't keep all promises</td></tr>
    <tr><td nowrap><code>PR-10</code></td><td><a href="#pr-10">Keys That Stay</a></td><td>Three ways to keep a key from moving, and what to do when it has to</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- A Lost Key -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>A Lost Key</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>LK-11</code></td><td><a href="#lk-11">A Key That Moves</a></td><td>One morning, one map, and a server that gets another port</td></tr>
    <tr><td nowrap><code>LK-12</code></td><td><a href="#lk-12">Eight Drawers, Four Questions</a></td><td>How often a lost card is found after all, counted in four maps</td></tr>
    <tr><td nowrap><code>LK-13</code></td><td><a href="#lk-13">Number That Comes Late</a></td><td>Why an object from the database leaves its set at the moment it's saved</td></tr>
    <!-- Bits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bits</h3>
    <h8>Payload</h8></td>
    <td nowrap><code>BT-14</code></td><td><a href="#bt-14">From Letters to a Drawer</a></td><td>How db1 and 5432 become drawer 5, step by step</td></tr>
    <tr><td nowrap><code>BT-15</code></td><td><a href="#bt-15">Zero & NaN</a></td><td>Two zeros that are equal and look different, and a value that isn't equal to itself</td></tr>
    <tr><td nowrap><code>BT-16</code></td><td><a href="#bt-16">Three Languages, One Table</a></td><td>What Java, Python and JavaScript say about 0.0, NaN, 1, 1.0 and true</td></tr>
    <!-- Java -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Java</h3>
    <h8>What the library does</h8></td>
    <td nowrap><code>JV-17</code></td><td><a href="#jv-17">Ten Lines from Java</a></td><td>Small numbers, arrays in records, dates, addresses, amounts and lists, each run once</td></tr>
    <!-- The Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Cost</h3>
    <h8>Measured</h8></td>
    <td nowrap><code>CO-18</code></td><td><a href="#co-18">All in One Drawer</a></td><td>What it costs when all keys have the same hash, or only half of them</td></tr>
    <tr><td nowrap><code>CH-19</code></td><td><a href="#ch-19">Testing the Promises</a></td><td>What a checker finds by itself, and the one mistake that it can't see</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Reports</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Python: Four Minutes for One Line</a></td><td>A count of 100,000 values that nobody could interrupt</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Java: Two Addresses, One Computer</a></td><td>An equals that asks the network, and a manual that admits it</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Go: A Map That Can't Be Emptied</a></td><td>Entries that no key can delete, and a new word in the language</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Step by step</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Map & Checker in Five Steps</a></td><td>Eight drawers, a lost card, the cure, and a test for any class</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four tasks from a sum on paper to a price that's nearly the same</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eleven sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The sums of this page, and its words in one line each</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A hair salon, a cupboard with three drawers, and a customer who comes back with another color. No computer needed.

<a id="id-01"></a>
## `ID-01` Cards by Hair Color
<!-- The Idea | A scene | How a card gets lost although it lies exactly where it was put -->
Roswitha runs a hair salon. She forgets names and faces, but never a head of hair. So she files the cards of her customers by hair color: blond in the first drawer, brown in the second, red in the third. When somebody comes in, one look at the hair is enough. She opens one drawer, leafs through a few cards, and there it is.

![A tall dark shelf seen from below. Its compartments hold small boxes of hair dye, sorted by color: light brown on the left, copper below, yellow in the middle, bright red at the bottom](./figures/dye-shelf.jpg)
*Figure 1: The shelf with the dyes of a hairdresser in Germany. Each shade has its compartment, so nobody has to search the whole shelf. Photo: Pittigrilli, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Photography_from_below_%28floor_level,_oblique_view%29_on_shelf_with_hair_dye_tubes_at_hairdresser_in_Germany.jpg). Scaled down.*

![Roswitha stands in front of a cupboard with three drawers, blond, brown and red. Ximena with brown hair comes in. Roswitha says: brown, so the second drawer](./figures/salon.svg)
*Figure 2: One look at the hair, one drawer, a few cards. Roswitha never has to read the other two drawers.*

It works well, because it asks two short questions instead of one long one. **Which drawer? And there: which card is hers?** The first question saves the work, the second one gives the right card, because many people have brown hair.

In March Ximena comes for the first time. She has brown hair, and she can't stand lavender. Roswitha writes both on a card and puts it into the second drawer. On a Tuesday in April Ximena has her hair dyed red. Roswitha crosses out "brown" on the card, writes "red", and puts it back where she took it from.

![Four pictures. In March the card says Ximena, brown, no lavender, and lies in the brown drawer. In April Roswitha changes brown to red and puts the card back into the brown drawer. In June she opens the red drawer and finds no Ximena. Then a second card without the warning lies in the red drawer, and Ximena asks: is that lavender?](./figures/lost.svg)
*Figure 3: "Then you're new here!", although her card lies one drawer higher. The first card isn't lost for the cupboard, only for everybody who asks.*

In June she comes back. Roswitha looks at her hair and opens the third drawer: no Ximena. "Then you're new here!" She writes a new card and reaches for the lavender shampoo. Now two cards for one person lie in the cupboard, and the warning stands on the other one.

Could she still find the first card? Try it in your head:

- **She goes by the red hair**: the third drawer. The card isn't there.
- **She goes by an old photo with brown hair**: the second drawer. It's the right one, and she even holds the card in her hand. But "red" stands on it, so it isn't the brown Ximena she's looking for. She puts it back.
- **She reads every card in the cupboard**: there it is. But that's the work that the drawers should save.

<a id="id-02"></a>
## `ID-02` Two Lubomirs
<!-- The Idea |  | How two people end up on one card, and what a number does for both faults -->
The opposite happens too. Lubomir has brown hair and likes it very short, as his card says. In May another Lubomir comes in, brown hair, about the same age. Roswitha opens the second drawer, finds "Lubomir, brown" and is pleased: a regular! She takes the clipper, and he wanted a trim.

So there are two ways to be wrong. **Ximena is one person with two cards. The Lubomirs are two people with one card.** Both come from the same place: nobody decided what "the same customer" means. There are three answers, and each is right for somebody.

| "The same" means | Who needs it | The two Lubomirs |
|---|---|---|
| the very same person, whatever is written about them | their mothers | two |
| the same words on the card: name and hair | whoever prints labels for the cards | one label, printed twice |
| the same number, given once and never changed | the salon | two, 318 and 325 |

The third one is the cure. Every customer gets a number on a small plastic card. The new cupboard has ten drawers, and the last digit of the number says which one. Hair is now a line on the card like any other, and it may change as often as it likes.

![Three pictures. Ximena gets the number 214, her card goes into drawer 4. Her hair changes from brown to red on the card, the drawer stays 4. In June Roswitha asks for the number, opens drawer 4, and reads: no lavender](./figures/cure.svg)
*Figure 4: The drawer depends on something that never changes. Ximena's hair can do what it wants, 214 always leads to drawer 4.*

<a id="id-03"></a>
## `ID-03` Ring of Shades
<!-- The Idea |  | Why "looks the same" can't sort anything into drawers -->
One more trap, and it surprises even engineers. On Roswitha's counter lies a ring with twelve samples of hair, from light blond to black. Hold any two neighbors side by side, and she'd swear that they're the same shade.

![Twelve strands in a row, from light blond to black, each only slightly darker than the one before. Between neighbors stands: the same. Between the first and the last stands: not the same](./figures/ring.svg)
*Figure 5: Eleven times "the same", and at the end blond is black. "Looks the same" doesn't carry over from one to the next.*

If 1 is the same as 2, and 2 the same as 3, then 1 should be the same as 3. That's what the word promises. "Nearly the same" breaks the promise, and then no drawer is right: shade 6 belongs to 5 and to 7, and step by step everything lands in one drawer. Roswitha helps herself with borders: 1 to 4 counts as blond, 5 to 8 as brown, and 9 to 12 as black, which gets a drawer of its own. Now each shade has exactly one drawer. The price: 4 and 5 look the same and lie in different ones.

<a id="id-04"></a>
## `ID-04` From Drawers to a Map
<!-- The Idea |  | The same cupboard inside a computer, its words, and where you used it today -->
Computers have such a cupboard too. It's called a **map**, and nearly every program uses it: a card with something to look for, and behind it something to remember. Out of the thing it's asked for, the program calculates a number, and the number says which drawer to open. There it compares card by card.

![Four boxes from left to right. The key, Ximena with red hair. Its hash, the color, says drawer 3. In the drawer each card is compared. The answer is either the value or: not there](./figures/map.svg)
*Figure 6: The two questions of the salon as a program asks them. The key is all it has. If the first answer leads to the wrong drawer, the second question is never asked about the right card.*

| In the salon | In the computer | In one sentence |
|---|---|---|
| The cupboard | **Map** | It finds something again without reading everything. |
| What she goes by: name and hair | **Key** | The thing you ask with. |
| "No lavender" | **Value** | What the map remembers for this key. |
| Hair color | **Hash** | A number calculated from the key. Equal keys must give the same one. |
| Drawer | **Bucket** | The place in the map to which the hash leads. This page keeps saying drawer. |
| "Is this her card?" | **Equality** | The rule by which two things count as the same. |
| The very same person | **Identity** | It's one and the same thing, not another one that says the same. |
| Dyeing | **Changing a key** | The hash changes, and the entry stays where it was. |

- **Where the picture stops being true.** Roswitha would have wondered: "Weren't you here in March?" A map wonders about nothing. It says "not there" and is sure of it, no error appears, and the program writes the second card. Also, a customer can forget her number at home. Then Roswitha looks into the appointment book, while a program without the number has to read all cards.
- **Where you've met it.** Two entries for the same friend in your contacts. A shop that greets you as a new customer because you typed your address differently. A song that's twice in a playlist, because one of them has a live version's title. Each time a rule for "the same" was missing or too narrow.

**In one breath**: A map first asks which drawer, and then which card is equal. If a card changes the thing that chose its drawer, it lies where nobody looks for it any more, and nobody gets an error. So go by something that never changes, and decide beforehand what "the same" means.

How do you write such a rule in a program, and what exactly does it have to promise?

# Level 2: How it works
The salon has become a chain of 40 shops, with a program for the appointments. The program talks to several **database servers**, the computers that store all appointments. Calling one takes time, so it keeps ten open lines to each of them, called a **connection pool**, and a map that says which pool belongs to which server. The key is the address of the server: its name, `db1`, and its **port**, the number of the door at which the database program listens, 5432.

So the cupboard is now the map. What Ximena went by, her name and her hair, is now the server's name and port. The port can change, as her hair did. "No lavender", the thing to remember, is now the pool. And like Ximena in March, the server has no number of its own yet, no 214.

- **Class and object**: a class is the form, an object is one filled-in card. Its boxes are called **fields**, here `host` and `port`.
- **`equals` and `hashCode`** are the names of the two rules in Java, `__eq__` and `__hash__` in Python. This page says "equality" and "hash" when it means both languages.
- **Compiler**: the program that translates the text of a program for the computer and refuses text that breaks the rules of the language.
- **Mutable** is an object whose fields can be changed after it was made, **immutable** one that can't.

![The key db1, port 5432, goes to the hash 3,080,229, then to drawer 5 of eight, where a card db1:5432 is compared, and then to the pool of db1 with ten connections](./figures/lookup.svg)
*Figure 7: One question to the map. Two of its steps are written by you: how the hash is calculated, and when two keys are equal. Everything else belongs to the map.*

1. The program makes a key for the server it wants: `Endpoint("db1", 5432)`.
2. The map asks the key for its hash and gets 3,080,229.
3. It divides by the number of drawers. The rest is 5, so it opens drawer 5 and no other.
4. It asks for each card there: equal to my key? The first yes ends the search.
5. It hands out the pool. If no card said yes, it says "not there".

## Reference key
| Parameter | Value | Origin |
|---|---|---|
| Key | `Endpoint(host, port)`, here `db1` and 5432 | set |
| After the move | the same server listens at port 5433 | set |
| Drawers | 8. Real maps begin with 8 (Python) or 16 (Java) and grow | set |
| Hash of the text `db1` | 99,187, by Java's rule for strings | calc |
| Hash of the key | 31 × 99,187 + 5432 = 3,080,229 | calc |
| Drawer | 3,080,229 mod 8 = 5, and 6 for port 5433 | calc |
| Value | a pool with 10 connections | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. "Mod" is the rest of a division.

<a id="sa-05"></a>
## `SA-05` Three Kinds of "The Same"
<!-- Sameness | Decide first | The same object, the same content or the same number, and which one a class needs -->
The mothers, the printer of labels and the salon each had their own answer. A class needs exactly one of them, and choosing it is a decision about the world, not about programming.

| Kind | Two are equal if | Take it for | Example |
|---|---|---|---|
| **Identity** | they're one and the same object | things that are only used, never compared: a lock, an open file, a pool | the pool of `db1` |
| **Content** | all their fields are equal | values: an amount, a date, an address. Nobody asks *which* 12.00 euros | `Endpoint("db1", 5432)` |
| **Number** | they have the same number, whatever the other fields say | things with a life: a customer, an order, an account | Ximena, 214 |

- **If you say nothing, you get identity** in Java, Python and JavaScript. Two keys with the same content are then strangers, and a map finds an entry only with the very object that was put in. The signs that the languages use for it: [`CR-09`](../classes-objects/README.md#cr-09).
- **Ask what happens if a field changes.** If it's then another thing, it's a value. If it's the same thing with a new phone number, it needs a number. More about this pair: [Entities & Value Objects](../../../system-design/domain-driven-design/entities-value-objects/README.md).
- **One class, one answer.** Whoever wants to count customers by hair color builds a key of its own from the fields they need, such as the text `"brown"`, and leaves the customer's equality alone.
- **Identity by accident.** Java's `==` compares objects by identity. A number in a list or a map is an object too, of the class `Integer`. For two of them with 127 `==` says yes and for 1000 no, because Java keeps an object ready for each number from −128 to 127 and hands out the same one each time. For 1000 it usually makes a new one. A test with small numbers passes, and the first large order number fails. Between objects, use `equals`. The run stands in [`JV-17`](#jv-17).

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="pr-06"></a>
## `PR-06` Five Promises
<!-- The Promises | What every map relies on | What an equality has to keep, and what breaks one after the other -->
"The same" is a strong word. Whoever uses it promises five things, mostly without knowing it. Java's documentation lists them, and every map relies on them blindly.

![Five small drawings. A dot with an arrow to itself. Two dots with an arrow both ways. Three dots in a triangle, the third side follows from the other two. The same question asked twice gives the same answer. Two equal dots lead to one drawer](./figures/promises.svg)
*Figure 8: The five promises. The first four are about equality alone, the fifth ties it to the hash.*

| Promise | In the salon | Its name | Broken by |
|---|---|---|---|
| Equal to itself | Ximena is Ximena | reflexive | NaN, "not a number", the result of a calculation without an answer ([`BT-15`](#bt-15)) |
| Equal both ways | if his card fits him, he fits the card | symmetric | a parent class and its child, in Java ([`PR-09`](#pr-09)) |
| Equal over a third | 1 = 2 and 2 = 3, so 1 = 3 | transitive | "closer than 0.01", the ring of shades |
| Same answer twice | asked again, she says the same | consistent | a comparison that asks the network ([`RC-21`](#rc-21)) |
| **Equal things, equal hashes** | the same customer, the same drawer | the hash rule | two methods that look at different fields |

- **The last one goes in one direction.** Equal keys must have equal hashes. Different keys may share a hash, as many people share brown hair: that costs time and loses nothing ([`CO-18`](#co-18)).
- **"As long as nothing changes"** stands behind the fourth and the fifth promise in Java's text. An object may well get another hash when one of its fields changes. It may do so anywhere except inside a map. So a sixth rule comes from the map and not from equality: **a key doesn't change while it's in there.**
- **Nobody checks.** The compiler can't, and the map doesn't try. A broken promise shows up as a missing entry, a double one, or a very slow program. That's why this page builds a checker ([`CH-19`](#ch-19)).

Sources: [[1]](#r1)

<a id="pr-07"></a>
## `PR-07` Drawer First, Then Equal
<!-- The Promises |  | Four combinations of two answers, and which of them loses data -->
A map never asks "is it equal?" about a card in another drawer. That's its whole speed, and also its whole danger. So there are four cases for each pair of keys.

| | Same hash | Different hash |
|---|---|---|
| **Equal** | found, as it should be | **lost or double.** The right card is never looked at |
| **Not equal** | a neighbor in the drawer: one comparison more | the normal case, never compared |

- **Upper right is the case to fear.** It happens when a class defines equality and forgets the hash. In Java it then keeps the hash of identity, so two equal keys nearly always get two different ones. Python is stricter: a class with its own `__eq__` and without `__hash__` can't be a key at all, and says so with a `TypeError`.
- **Some maps forgive it by chance.** Two different hashes can still lead to the same drawer, and a simple map with eight drawers then finds the card once in eight times. The maps of Java and Python don't: they write the whole hash next to each card and compare it first ([`LK-12`](#lk-12)).
- **Sorted maps play by another rule.** Java's `TreeMap` has no drawers. It keeps its keys in order and asks only `compareTo`, never `equals` or the hash: 0 means "the same". So let `compareTo` give 0 exactly when `equals` says yes, or two maps count the same keys differently ([`JV-17`](#jv-17), item 7).
- **A list never has this problem**, because it compares with every element. "The list finds it, the set doesn't" is the typical sign of a wrong hash.

Sources: [[1]](#r1)[[4]](#r4)

<a id="pr-08"></a>
## `PR-08` Writing Both Rules
<!-- The Promises |  | Let the language write them, and what to do by hand -->
The best rule is one that you don't write. If a class is a value, all fields count, and the language can derive both methods from the list of fields. In Java the short form for such a class is called `record`, in Python `dataclass`.

```java
record Endpoint(String host, int port) { }
```

```python
@dataclass(frozen=True)
class Endpoint:
    host: str
    port: int
```

| Language | What you get | What to look out for |
|---|---|---|
| Java `record` | `equals` and `hashCode` from all fields, and no field can be set again | a field that's an array is compared by identity ([`JV-17`](#jv-17)) |
| Python `@dataclass(frozen=True)` | `__eq__` and `__hash__` from all fields, and changes are refused | without `frozen=True` there's no hash, and the object can't be a key. That's a protection, don't switch it off with `unsafe_hash` |
| JavaScript | nothing. A `Map` compares objects by identity | make one text out of the fields and use that as the key: `JSON.stringify([host, port])` gives `["db1",5432]` |

**By hand**, if not all fields count or the language has no such help, four rules are enough:

1. **Choose the fields once** and use the same ones in both methods.
2. **Begin with the type.** Whoever isn't an `Endpoint` isn't equal, and nobody crashes because of it. Python answers `NotImplemented`, which means "ask the other one".
3. **In Java the parameter is an `Object`.** `equals(Endpoint other)` compiles and is a second method beside the first one, which no map ever calls. Write `@Override` above it, and the compiler refuses the mistake.
4. **Join the hashes of the fields with the language's own function**: `hash((host, port))`, `Objects.hash(host, port)`. Why adding them is a bad idea: [`KB-06`](../../../data-structures-algorithms/hash-based-structures/hash-functions/README.md#kb-06).

What it costs: one question to the map calculates one hash and usually makes one full comparison. A new text of 10,000 letters is read once for its hash, which the text then keeps in Java and Python, and once more when it meets another object with the same letters. The very same object isn't compared at all. Your own class can keep its hash in the same way, but only if it's immutable, or the note goes stale. How a map gets by with less: [`MU-12`](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md#mu-12).

Sources: [[1]](#r1)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)

<a id="pr-09"></a>
## `PR-09` Parent & Child
<!-- The Promises |  | Why a child class with one more field can't keep all promises -->
One of the servers gets an encrypted line, so somebody writes a child class: `Encrypted`, an `Endpoint` with one more field, the secret code `k7`. Is the plain `db1:5432` equal to the encrypted one? The parent knows nothing of the new field and says yes. The child misses it and says no. So somebody repairs the child: when it meets a plain endpoint, it ignores its code and says yes too. Now both directions agree, and this happens:

![A triangle. At the top the plain endpoint db1:5432. Below it on the left the same with the code k7, on the right the same with the key m2. It's equal to both, in both directions, but the two below aren't equal to each other](./figures/child.svg)
*Figure 9: The plain endpoint in the middle is the shade between two others. If it's equal to both, they'd have to be equal to each other, and they aren't.*

| Attempt | Both ways | Over a third | The price |
|---|---|---|---|
| The parent says yes, the child says no | **broken** | kept | a Java map answers differently, depending on which of the two you ask with |
| The child ignores its field when it meets a parent | kept | **broken** | k7 = plain = m2, but k7 ≠ m2 |
| Only objects of exactly the same class are equal | kept | kept | also a child that adds nothing is never equal to its parent |
| **No child**: a class of its own, with an `Endpoint` as one of its fields | kept | kept | one line more to write |

- **There's no fourth way out within inheritance.** As soon as a child adds a field that counts, one of the promises goes, or the child is no longer accepted as its parent. So take the last row where you can. A `record` can't have children at all, and a value class of your own is best marked `final`, which forbids them too.
- **The third row meets tools that make children behind your back.** Hibernate, a library that turns database rows into Java objects, may hand out an object of a generated child class. "Exactly the same class" then says no about the same row.
- **Python asks the child first.** In `parent == child` it calls the child's method if the child has one of its own, so both directions give the same answer. The mistake comes back between two children of one parent: step 5 of [`BY-23`](#by-23) shows it.
- **Java has this mistake in its own library.** `Date` knows milliseconds, its child `Timestamp` also billionths of a second. `date.equals(stamp)` says true, `stamp.equals(date)` says false, and the documentation of `Timestamp` admits that it isn't symmetric.

Sources: [[4]](#r4)[[8]](#r8)[[9]](#r9)

<a id="pr-10"></a>
## `PR-10` Keys That Stay
<!-- The Promises |  | Three ways to keep a key from moving, and what to do when it has to -->
Roswitha's cure was a number that never changes. In a program there are three ways to the same goal, from best to worst.

| Way | How | It loses when |
|---|---|---|
| **An immutable key** | `record`, `frozen=True`, or fields that are set once | a field is itself mutable: a record with a list inside can still change |
| **Only the fields that stay** | equality and hash use the number, the rest may change | the number comes late, for example from the database ([`LK-13`](#lk-13)) |
| **A rule for people** | "please never change `port` while it's in the map" | the first colleague hasn't read it |

- **If the address really changes**, take the entry out with the old key, make a new key, and put it in again. In this order, because after the change the old key is gone. Step 3 of [`BY-23`](#by-23) does it and refuses if the new place is already taken.
- **A copy of the key would help too**, if the map made one. Java, Python and JavaScript don't. They store only where the object lies, so whoever still holds it can change it.
- **How to make a class immutable to its last field** is a subject of its own: [Immutable Objects](../immutable-objects/README.md).

Sources: [[10]](#r10)

Now you can write a rule that a map can trust. But what does the map really do when a key has moved? Which of your questions finds the entry, and why does a map in Java answer differently from one in Python?

# Level 3: Under the hood
The same map with its eight drawers, now card by card, bit by bit, and in three languages. Then the numbers that aren't equal to themselves, the price of a bad hash, and three reports.

## Reference computer
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Languages | Java 26.0.1, Python 3.9.6 and 3.15.3, Node 26.14 for JavaScript. Go wasn't run, its texts are quoted | the versions used |
| Hash in Java | 32 bits, may be negative | [[1]](#r1) |
| Hash in Python | 64 bits here | typ |
| Floating-point number | 64 bits: 1 for the sign, 11 for the exponent, 52 for the rest | [[11]](#r11) |

**Words of this level.** **Bit**: a 0 or a 1. **Hexadecimal**: a short way to write bits, four per character, from `0` to `9` and `a` to `f`. **Floating-point number**: the usual form of numbers with a decimal point (`float` in Python, `double` in Java, `number` in JavaScript). **NaN**: "not a number", the result of a calculation without an answer, such as 0.0 / 0.0 in Java. **DNS**: the service that turns the name of a computer on the internet into its address.

<a id="lk-11"></a>
## `LK-11` A Key That Moves
<!-- A Lost Key | In slow motion | One morning, one map, and a server that gets another port -->
Ximena's story once more, with a database server in her place. In the morning the program puts the pool of `db1:5432` into its map. Then the server moves to port 5433, and somebody writes the new port into the key, while the key lies in the map.

![Slow motion. Eight drawers, the card db1:5432 lies in drawer 5. The card changes to db1:5433 and stays in drawer 5. Questions go to drawer 6, which is empty, and to drawer 5, where the card isn't equal. A second card appears in drawer 6](./figures/film.svg)
*Figure 10: Nothing moves in the map when the key changes. The questions move. The hashes come from build/step2.py, the times are set.*

| Time | What happens | Drawer | Answer |
|---|---|---|---|
| 9:00 | `Endpoint("db1", 5432)` goes in with its pool. Hash 3,080,229 | 5 | stored |
| 9:40 | `key.port = 5433`. The map isn't told. The card now says 5433 and stays | 5 | |
| 9:41 | asked with the changed key itself. Hash 3,080,230 | 6 | not there |
| 9:41 | asked with a new, equal key `db1:5433` | 6 | not there |
| 9:41 | asked with the old words, `db1:5432` | 5 | not there: the card says 5433 |
| 9:42 | "then it's new here": a second pool is opened and stored | 6 | stored |
| 9:43 | somebody walks through all entries | all | two cards, both `db1:5433` |

A map that should hold each key once now holds two equal ones. As long as the card says 5433, no key leads to the first pool, so nobody closes its ten connections. From now on the program works, with the second pool. That's why such a mistake is found late, by somebody who wonders about memory or about the number of connections.

![A square with four fields. The question can go to the old drawer or to the new one, and it can carry the old words or the new ones. New words lead to the new drawer, where no card lies. Old words lead to the old drawer, where the card says something else. Old drawer with new words would find it, but no question goes there](./figures/square.svg)
*Figure 11: Finding the card needs the old drawer and the new words at the same time. A key has only one state, so no key can ask that question.*

<a id="lk-12"></a>
## `LK-12` Eight Drawers, Four Questions
<!-- A Lost Key |  | How often a lost card is found after all, counted in four maps -->
Is a moved key always lost? Roswitha would find Ximena if the new color happened to belong to the same drawer. So let the port change to each of the eight numbers from 5433 to 5440. Each leads to another drawer, and all eight get their turn.

```text
$ python3 questions.py
new port   opens drawer   changed key   equal new key
5433       6              -             -
5434       7              -             -
5435       0              -             -
5436       1              -             -
5437       2              -             -
5438       3              -             -
5439       4              -             -
5440       5              found         found

found                       changed key  equal new key      old words        walking
the 8 drawers of step 1          1 of 8         1 of 8         0 of 8         8 of 8
Python's dict                    1 of 8         0 of 8         0 of 8         8 of 8
Java's HashMap                   0 of 8         0 of 8         0 of 8         8 of 8
JavaScript's Map                 8 of 8         0 of 8         0 of 8         8 of 8
```

**One by hand.** 5440 is 8 more than 5432. So the hash is 8 more as well, 3,080,237, and the rest of the division by 8 stays 5. The question goes to the old drawer with the new words, and that's the one field in Figure 11 where the card lies. Seven other ports miss it.

- **The toy** compares cards with equality only. Both questions with the new words find the card in 1 of 8.
- **Python's dict** writes the hash next to each entry when it's put in, 3,080,229 here. It first asks "is it the same object?" and then "is the noted hash the same?", and compares the fields only after a yes. The changed key itself passes the first question once in eight times. An equal new key fails the second one always, because the note says 3,080,229 and the question 3,080,237.
- **Java's HashMap** asks for the noted hash first: `first.hash == hash && ((k = first.key) == key || ...)`. The note doesn't fit any more, so even the very same object isn't found, not once. It also mixes the upper half of the hash into the lower one before it takes the drawer. The card lies in drawer 2 there instead of 5, which changes nothing about the result.
- **JavaScript's Map** goes by identity. The port isn't part of the question, so the object itself is always found and an equal new one never.
- **Walking finds it in all four**, and it's the only question that does.

**The note also survives growth.** When a map gets more drawers, Java and Python move each entry by its note and never ask the key again. So the lost card doesn't come back ([`BY-24`](#by-24), exercise 3). What helps is a new map from the pairs, `dict(pools.items())` or `new HashMap<>(pools)`: it asks every key afresh. If you still hold the key itself, there's a second way: give it its old port back, take the entry out, and only then change it. `dict(pools)` in Python isn't enough, it copies the notes. And if two cards have become equal, like the two of 9:43, only the later value stays: close the other pool first.

Sources: [[6]](#r6)[[12]](#r12)[[13]](#r13). Run: [questions.py](questions.py) with [Questions.java](Questions.java) and [questions.js](questions.js)

<a id="lk-13"></a>
## `LK-13` Number That Comes Late
<!-- A Lost Key |  | Why an object from the database leaves its set at the moment it's saved -->
"Use the number" was the advice. But a new customer gets the number only at the counter, and what if her card is filed before? In a program that's the normal case: the database gives an order its number when the row is saved, and the object existed before that.

```mermaid
sequenceDiagram
    participant P as Program
    participant S as Set
    participant D as Database
    P->>S: put the new order in, number 0
    Note over S: filed under 0
    P->>D: save the order
    D-->>P: its number is 5018
    P->>S: is this order in you?
    Note over S: looks under 5018
    S-->>P: no
```
*Figure 12: Nobody changed the order on purpose. Saving it did.*

```text
$ python3 late_id.py
               before saving  after saving  another copy  walking  two new orders
ByNumber                True         False         False     True               2
SameForAll              True          True          True     True               2
OnlyTheNumber           True          True          True     True               1
OwnNumber               True          True          True     True               2
```

- **ByNumber** is the usual first try. After saving, the set doesn't know the order any more, although it's in there.
- **SameForAll** gives every order the hash 7. That's legal and always finds the order. But all orders lie in one drawer, so it's fine for a set of 20 and a disaster for 10,000 ([`CO-18`](#co-18)). It needs the first line of `Row.__eq__`: `self is other or ... self.id is not None and self.id == other.id`. An order without a number is equal only to itself.
- **OnlyTheNumber** leaves that out and compares nothing but the numbers. Two new orders both have none, so they're "equal", and the set keeps one of them: the last column says 1.
- **OwnNumber** doesn't wait for the database: the program draws a **UUID** when the object is made, a number of 128 bits, nearly all of them random. All questions are answered with yes. The price is a longer key in the database.
- **A natural number** is another way, something that the thing had before: the ISBN of a book. Hibernate's guide shows this one as its final approach. It loses when the "natural" number turns out to change or to be missing.
- **Or don't put it into a set before it's saved.** Often that's the simplest cure.

Sources: [[9]](#r9). Run: [late_id.py](late_id.py)

<a id="bt-14"></a>
## `BT-14` From Letters to a Drawer
<!-- Bits | Payload | How db1 and 5432 become drawer 5, step by step -->
Where does the 5 come from? Java's documentation writes down how a text gets its hash, so it can be worked out on paper: take the number so far times 31, and add the code of the next letter.

```text
$ python3 bits.py text
d  code 100   31 x     0 + 100 =    100
b  code  98   31 x   100 +  98 =  3,198
1  code  49   31 x 3,198 +  49 = 99,187
port 5432   31 x 99,187 + 5432 = 3,080,229 = 002f0025   last three bits 101 = drawer 5
port 5433   31 x 99,187 + 5433 = 3,080,230 = 002f0026   last three bits 110 = drawer 6
```

- **Port 5433 is one more, so the hash is one more**, and the next drawer opens. Nothing about a hash has to look random. It only has to be the same for equal keys and spread the others.
- **Another text can have the same hash.** `daP` gives 100 × 961 + 97 × 31 + 80 = 99,187, exactly like `db1`. Then the second question decides, and that's what it's there for.
- **Why 31, and how somebody finds such pairs on purpose**: [Hash Functions](../../../data-structures-algorithms/hash-based-structures/hash-functions/README.md).
- **Never store a hash or send it to another program.** Java promises this number for texts, and nothing for a `record`. Python draws a new secret at each start and gives the same text another number.

Sources: [[7]](#r7)[[14]](#r14)[[15]](#r15). Run: [bits.py](bits.py)

<a id="bt-15"></a>
## `BT-15` Zero & NaN
<!-- Bits |  | Two zeros that are equal and look different, and a value that isn't equal to itself -->
Now to the numbers that make trouble. In the salon it would be a customer who says "no" when asked whether he's himself. Computers have such a value, and it's there on purpose.

![Microscope photo of an opened chip. On the left a large even block, on the right long rows of the same pattern, and thin wires all around the edge](./figures/chip-8087.jpg)
*Figure 13: The Intel 8087, a chip that did nothing but floating-point arithmetic. The rules worked out for it went into the draft of the standard IEEE 754, which every language of this page follows for its floating-point numbers. Photo: Pauli Rautakorpi, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:Intel_8087_die.JPG). Scaled down.*

```text
$ python3 bits.py
 0.0  0000000000000000  sign 0  exponent 00000000000  rest 0000000000000  equal to itself: True
-0.0  8000000000000000  sign 1  exponent 00000000000  rest 0000000000000  equal to itself: True
 NaN  7ff8000000000000  sign 0  exponent 11111111111  rest 8000000000000  equal to itself: False
 NaN  7ff8000000000001  sign 0  exponent 11111111111  rest 8000000000001  equal to itself: False
 1.0  3ff0000000000000  sign 0  exponent 01111111111  rest 0000000000000  equal to itself: True
```

![Three rows of 64 bits, divided into sign, exponent and rest. Zero has only zeros. Minus zero has a one as its sign. NaN has eleven ones in the exponent and a rest that isn't zero](./figures/bits.svg)
*Figure 14: The two zeros differ in one bit and count as equal. A NaN can agree in all 64 bits with another one and doesn't count as equal.*

- **Two zeros.** The sign has a bit of its own, so there's a +0 and a −0. As numbers they're equal. But 1 / 0.0 is infinite in Java and 1 / −0.0 is minus infinite, so two "equal" values give different results.
- **Many NaN.** Every pattern with eleven ones and a rest other than 0 is a NaN. That's nearly 2⁵³ different ones, half of them with the sign.
- **Not equal to itself.** 0/0 and ∞ − ∞ both give NaN, and nothing says that the two unknown results are the same. The rule also has a use: in a language without a function for it, `x != x` is the test for NaN. William Kahan, who worked out the arithmetic of the 8087, wrote that a compiler which replaces `x == x` with "true" breaks the standard.
- **So the first promise is broken by design**, and every map has to decide what to do with a key that denies itself.

Sources: [[11]](#r11)[[16]](#r16)[[17]](#r17). Run: [bits.py](bits.py)

<a id="bt-16"></a>
## `BT-16` Three Languages, One Table
<!-- Bits |  | What Java, Python and JavaScript say about 0.0, NaN, 1, 1.0 and true -->
Each language found its own way out. The table asks the same questions everywhere, only the last one is missing in JavaScript, which has no such type. The last entry of each cell is the number of keys that a map makes out of the two values: 1 means "the same", 2 means "different".

```text
$ python3 zero.py
Python: ==, keys          Python 3.9     Python 3.15
0.0 and -0.0                  yes, 1          yes, 1
NaN and itself                 no, 1           no, 1
two NaN                        no, 2           no, 2
1 and 1.0                     yes, 1          yes, 1
1 and true                    yes, 1          yes, 1
2.0 and 2.00                  yes, 1          yes, 1
hash of NaN is 0                 yes              no

==, equals, keys                Java
0.0 and -0.0              yes, no, 2
NaN and itself            no, yes, 1
two NaN                   no, yes, 1
1 and 1.0                 yes, no, 2
1 and true                  -, no, 2
2.0 and 2.00                -, no, 2

===, Object.is, keys      JavaScript
0.0 and -0.0              yes, no, 1
NaN and itself            no, yes, 1
two NaN                   no, yes, 1
1 and 1.0                yes, yes, 1
1 and true                 no, no, 2
```

- **Java has two equalities for numbers.** The sign `==` follows the standard. `equals`, which the maps use, goes by the bits, after every NaN has been given one and the same pattern. So it separates the two zeros, and says that every NaN equals every other. With that all promises hold again. A sum of 0.0 and one of −0.0 are then two keys.
- **Python** keeps to `==`, and its maps ask "the same object?" first. So one NaN is found again with itself (1 key), and two NaN are two keys. A map in Python can hold as many NaN as you like.
- **The last line of Python's table** is a change of 2021. Up to version 3.9 every NaN had the hash 0. What that cost is told in [`RC-20`](#rc-20).
- **JavaScript** has a rule only for its maps: like `===`, but NaN equals NaN. That's why one key comes out in both rows. `Object.is` is the third equality, and separates the zeros.
- **1 and true are one key in Python.** `{1: "x", True: "y"}` has one entry, with the key 1 and the value `"y"`. Java and JavaScript make two.
- **2.0 and 2.00** are the same amount and not equal in Java's `BigDecimal`, because it compares the number of decimals too. So a `HashSet` holds both and a sorted `TreeSet` one. For a map with hashes, bring all prices to the same number of decimals first (`setScale`).

Sources: [[11]](#r11)[[13]](#r13)[[18]](#r18)[[19]](#r19). Run: [zero.py](zero.py), which starts [zero_one.py](zero_one.py), [Zero.java](Zero.java) and [zero.js](zero.js)

<a id="jv-17"></a>
## `JV-17` Ten Lines from Java
<!-- Java | What the library does | Small numbers, arrays in records, dates, addresses, amounts and lists, each run once -->
A few classes of Java's own library surprise nearly everybody once. Each line is a comparison that looks harmless.

```text
$ python3 java.py jdk
Integer 127 == 127, 1000 == 1000, 1000 equals 1000        true, false, true
record Endpoint, two with the same fields: equals         true
  its hashCode                                            3080229
record with a byte[], two with the same bytes: equals     false
equals(Loose): called directly, asked by a list           true, false
Date equals Timestamp, Timestamp equals Date              true, false
URL localhost equals URL 127.0.0.1, and in a set          true, 1
the same two as URI, and in a set                         false, 2
BigDecimal 2.0 and 2.00: in a HashSet, in a TreeSet       2, 1
a list that grew inside a set: set, new HashSet<>(set)    false, true
```

1. **Integer**: `==` compares objects. Java promises the same object for −128 to 127, so 127 is "equal" and 1000 isn't. `equals` gets it right.
2. **Record**: two with the same fields are equal, and the hash is the 3,080,229 from above. That it's this number isn't promised.
3. **Record with an array**: false. An array in Java has only identity, and the record asks its fields. Take a `List` instead and copy it on the way in: `record Packet(List<Byte> bytes) { Packet { bytes = List.copyOf(bytes); } }`. Without the copy, whoever still holds the list can change the key. Or keep the array, copy that, and write both methods with `Arrays.equals` and `Arrays.hashCode`.
4. **`equals(Loose)`**: called directly it works, asked by a list it doesn't, because the list calls `equals(Object)`. The compiler accepts it without a word, unless `@Override` stands above it.
5. **Date and Timestamp**: equal in one direction only, see [`PR-09`](#pr-09).
6. **URL**: `localhost` and `127.0.0.1` are equal, although the texts have nothing in common, and a set keeps only one of the two. The next line shows the same pair as `URI`: two addresses. Why: [`RC-21`](#rc-21).
7. **BigDecimal**: the hash set asks `equals` and holds two amounts, the sorted set asks `compareTo` and holds one.
8. **A list that grew inside a set**: lost, like the key of [`LK-11`](#lk-11). A new set from the old one asks every element for its hash again and finds it.

Sources: [[2]](#r2)[[3]](#r3)[[8]](#r8)[[20]](#r20). Run: [java.py](java.py) with [Jdk.java](Jdk.java)

<a id="co-18"></a>
## `CO-18` All in One Drawer
<!-- The Cost | Measured | What it costs when all keys have the same hash, or only half of them -->
If every customer had brown hair, Roswitha would still find each card. She'd read the whole drawer for it. Equal hashes are allowed, and this is the bill: the time to put N different keys into an empty map, when none, half or all of them have the same hash.

```text
$ python3 speed.py
ms to put N keys          same      1,000      2,000      4,000      8,000
Python 3.15.3              0 %       0.07       0.14       0.28       0.56
Python 3.15.3             50 %       7.71      31.25     127.09     521.51
Python 3.15.3            100 %      29.47     119.30     482.94    1999.81
Java 26, no order          0 %       0.03       0.05       0.11       0.23
Java 26, no order         50 %       0.58       1.77       7.08      33.13
Java 26, no order        100 %       1.67       6.70      31.59     140.30
Java 26, keys in order     0 %       0.03       0.05       0.12       0.25
Java 26, keys in order    50 %       0.13       0.20       0.38       1.22
Java 26, keys in order   100 %       0.14       0.28       0.60       1.29
8,000 keys, Python 3.15.3: all alike take 3,601 times as long as none, half alike 26% of all alike
8,000 keys, Java 26, no order: all alike take 601 times as long as none, half alike 24% of all alike
8,000 keys, Java 26, keys in order: all alike take 5 times as long as none, half alike 94% of all alike
```

![Five curves over the number of keys, both axes logarithmic. With different hashes both languages rise gently. With equal hashes Python and Java without order rise twice as steeply. Java with keys in order stays low, a little above the two lines with different hashes](./figures/speed.svg)
*Figure 15: Twice as many keys take about four times as long if all hashes are equal and the keys have no order, and only about twice as long if the hashes differ. Both axes are logarithmic: upwards each line is ten times the one below, to the right the lines stand at 1,000, 2,000, 5,000 and 10,000 keys. Measured by speed.py.*

- **Why four times.** The second key is compared with one card, the third with two, the last with N − 1. Together that's N × (N − 1) / 2. For 8,000 keys: 8,000 × 7,999 / 2 = 31,996,000 comparisons.
- **Why half costs a quarter.** Half the keys make half the length and half the number: ½ × ½. The measurement says 26 % in Python. A bad hash for a part of the keys is enough to feel it. This sum holds for the two rows without order. With keys in order it doesn't hold: there half the equal hashes cost nearly as much as all, in two runs. Why isn't explained here.
- **Java builds a tree** when a card comes into a drawer that already holds 8, if the map has at least 64 drawers. In a tree it goes left or right at each card, and for that the keys need an order (`Comparable`). With one, 8,000 equal hashes take 1.29 ms, without one 140.30 ms, because then it often has to search both sides. How the tree works: [`LM-22`](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md#lm-22).
- **Don't compare the languages with these numbers.** In Python the comparison is a method written in Python, and that's most of its time.

`python3 speed.py count` counts instead of measuring: 32,001,904 comparisons for 8,000 equal hashes in Python. That's 5,904 more than the sum by hand, because the search jumps through the table and comes past some places twice.

Sources: [[13]](#r13). Run: [speed.py](speed.py) with [Speed.java](Speed.java)

<a id="ch-19"></a>
## `CH-19` Testing the Promises
<!-- The Cost |  | What a checker finds by itself, and the one mistake that it can't see -->
Four of the five promises can be tested without knowing anything about the class. Take a handful of values, and try all pairs and all triples. With 10 values that's 100 pairs and 1,000 triples, done before you notice. The reader's own checker in Python is step 4 of [`BY-23`](#by-23). This is the same idea in Java, with the five classic mistakes, and a pair from Java's own library at the end:

```text
$ python3 java.py promises
1 one more field:
  BROKEN  equal both ways             db1/5432 , db1/5432/k7
2 closer than 0.01:
  BROKEN  equal over a third          Price[euros=1.0] , Price[euros=1.006] , Price[euros=1.012]
3 hash sees more:
  BROKEN  equal things, equal hashes  Host[name=db1] , Host[name=DB1]
4 a field changes:
  BROKEN  the hash stays              after a change
5 wrong parameter:
  BROKEN  equals takes an Object      Loose instead
Java's own Date and Timestamp:
  BROKEN  equal both ways             Thu Jan 01 00:00:01 UTC 1970 , 1970-01-01 00:00:01.0
```

- **The sixth mistake is missing**, and no checker of this kind can find it: a class that forgets the port in **both** methods. `db1:5432` and `db1:5433` are then equal, both ways, over a third, with equal hashes. Every promise is kept, and two servers share one pool, like the two Lubomirs. The checker knows what the word "same" promises. It doesn't know what *you* mean by it.
- **What helps against the sixth**: two lists typed by hand, pairs that must be equal and pairs that must not. For the second list, change one field at a time. That's as many pairs as the class has fields.
- **A checker sees only the values that it gets.** With the prices 1.000 and 1.006 alone, "closer than 0.01" looks perfect. It takes the third one, 1.012.
- **Same answer twice, right after each other**, doesn't find a comparison that asks the network and gets another answer tomorrow. So the fourth promise is only tested weakly.

**It works on real code.** In 2007 the authors of Randoop, a program that makes random calls and checks a few promises, tried it on Java's library, version 1.5. It found a set that said "no" to `s1.equals(s1)`, made by `Collections.unmodifiableSet` around a sorted set. Eight more methods made such collections, and four different errors lay behind them.

Sources: [[21]](#r21). Run: [java.py](java.py) with [Promises.java](Promises.java)

<a id="rc-20"></a>
## `RC-20` Python: Four Minutes for One Line
<!-- Real Cases | Reports | A count of 100,000 values that nobody could interrupt -->
**What people saw.** In March 2021 somebody reported to the makers of Python that NaN as keys pile up in one place. In the discussion a participant gave an example that can happen by accident: an array of 100,000 NaN, the usual sign for "no value" in data analysis, and one line that counts how often each value occurs. It ran for about 4 minutes on their laptop, and Ctrl-C couldn't stop it. The same line with 100,000 random numbers "appears instant".

**What happened inside.** Every NaN had the hash 0, so all went to the same place. And no NaN is equal to another, so each new one was compared with all that lay there: 100,000 × 99,999 / 2, about 5 billion comparisons. 240 s for 5 billion are 48 ns each.

**The cause** were two decisions, each reasonable alone: "NaN isn't equal to itself", and "hash(NaN) is 0". The rule for hashes was even kept. Different things with the same hash are legal.

**What was changed.** Since Python 3.10 the hash of a NaN depends on the object, on its place in memory. Different NaN go to different drawers. They're still different keys, 100,000 of them, only quickly now. Measured here with plain Python numbers:

```text
$ python3 nan.py
ms to build       2,500       5,000      10,000   ns per pair
Python 3.9          41.59      189.99      687.28          13.7
Python 3.15          0.04        0.09        0.14             -
```

In 3.9 twice as many values take about four times as long, in 3.15 about twice as long. The report's 100,000 are ten times the 10,000 of the last time column. Ten times the values take a hundred times as long: 100 × 687 ms, a bit more than a minute here. The report's 48 ns per pair stand against 13.7 ns here. It was another computer, and its numbers came from another library, NumPy.

**In the salon**: 100,000 bald customers in the drawer "no hair", and each of them says "that's not my card" to every card.

Sources: [[18]](#r18)[[22]](#r22). Run: [nan.py](nan.py)

<a id="rc-21"></a>
## `RC-21` Java: Two Addresses, One Computer
<!-- Real Cases |  | An equals that asks the network, and a manual that admits it -->
**What people saw.** Comparing two `URL` objects in Java, or putting one into a set, can take as long as a question to the network. And two different websites can count as the same address. SpotBugs, a program that searches Java code for typical mistakes, has two warnings for it and speaks of "a big performance hit".

**What happened inside.** `URL.equals` compares more than the text:

```mermaid
flowchart TB
    A["equals: protocol, port,<br/>file and part the same?"] -->|no| N["not equal"]
    A -->|yes| D["ask the DNS for<br/>both host names"]
    D -->|"both found"| I["same address:<br/>equal"]
    D -->|"both found"| J["other address:<br/>not equal"]
    D -->|"one not found"| T["compare the names,<br/>capitals don't count"]
```
*Figure 16: Whether two addresses are equal depends on what the network says at this moment. `hashCode` needs the host's address too.*

**The cause** is the rule itself: two names for the same computer mean the same thing. But many websites can share one computer and are told apart by their names. The manual says it itself: the behavior is "known to be inconsistent with virtual hosting in HTTP". And the answer can change. With network, two names of one computer are equal. Without network they're compared as texts and differ. So the fourth promise, the same answer twice, hangs on a cable.

**What was changed.** In `URL` itself nothing: Java 26 still documents and does it, as item 6 of [`JV-17`](#jv-17) shows. SpotBugs recommends `URI`, which compares the parts of the text and asks nobody. Capitals don't count in the scheme (`http`) and in the host, but they do in the path. `URI` in turn knows nothing of the meaning: two spellings of one page are two keys.

**In the salon**: to decide whether two cards belong to the same person, Roswitha calls both telephone numbers and looks whether the same household answers.

Sources: [[20]](#r20)[[23]](#r23)

<a id="rc-22"></a>
## `RC-22` Go: A Map That Can't Be Emptied
<!-- Real Cases |  | Entries that no key can delete, and a new word in the language -->
**What people saw.** Until 2023 Go had no command to empty a map. The usual way was a loop: for each key in the map, delete the key. In October 2022 Russ Cox wrote in a proposal for the language that this only works if no key contains a NaN. The loop from the proposal, not run here:

```go
for k := range m {
    delete(m, k)
}
```

**What happened inside.** The loop walks through all entries, so it gets the NaN too. Then it says "delete the entry with this key". For that the map searches a key that's equal, and a NaN is equal to nothing. The entry stays. It's the last line of the table in [`LK-11`](#lk-11) against the lines above it: walking through all entries sees the card, asking with a key doesn't. Go's own source calls such entries "mostly useless" and gives each NaN a random number as its hash, so that they at least don't pile up in one drawer, the fault of [`RC-20`](#rc-20).

**The cause**: deleting is a question with a key, and here no key can ask it. Go's compiler knew this limit too. It replaces the loop by one fast command, but only if the type of the key is equal to itself in every case. Its comment says why: "Keys where equality is not reflexive can not be deleted from maps."

**What was changed.** Go 1.21, released on 8 August 2023, brought a new built-in function, `clear(m)`. It empties the map without asking for any key. Preventing it is easier: don't use a floating-point number as a key, or refuse NaN before you put it in.

**In the salon**: one card says "I'm not me". It can't be taken out by name. Tip over the drawer.

Sources: [[24]](#r24)[[25]](#r25)[[26]](#r26)[[27]](#r27)[[28]](#r28)[[29]](#r29)

# Build your own
A cupboard with eight drawers, a key that gets lost in it, a key that can't, and a checker that tells you which promise a class breaks. Python 3.9 or later, nothing to install.

<a id="by-23"></a>
## `BY-23` Map & Checker in Five Steps
<!-- Build Your Own | Step by step | Eight drawers, a lost card, the cure, and a test for any class -->
**Step 1: the two questions.** The smallest map that works. `drawer` is question 1, the `==` in `get` is question 2.

```python
"""A map with 8 drawers. It asks two questions: which drawer? And there: which card is equal?"""


def text_hash(text):                       # the rule that Java uses for its strings
    h = 0
    for letter in text:
        h = (31 * h + ord(letter)) % 2**32
    return h


class Endpoint:                            # one database server: its name and its port
    def __init__(self, host, port):
        self.host, self.port = host, port

    def __eq__(self, other):
        if not isinstance(other, Endpoint):
            return NotImplemented          # "I can't say, ask the other one"
        return (self.host, self.port) == (other.host, other.port)

    def __hash__(self):                    # the same two fields as in __eq__
        return 31 * text_hash(self.host) + self.port

    def __repr__(self):
        return f"{self.host}:{self.port}"


class Drawers:
    def __init__(self):
        self.drawers = [[] for _ in range(8)]

    def drawer(self, key):                 # question 1
        return self.drawers[hash(key) % 8]

    def get(self, key):
        for card, value in self.drawer(key):
            if card == key:                # question 2
                return value
        return None

    def put(self, key, value):
        for entry in self.drawer(key):
            if entry[0] == key:
                entry[1] = value
                return
        self.drawer(key).append([key, value])

    def show(self):
        for number, drawer in enumerate(self.drawers):
            for card, value in drawer:
                print(f"  drawer {number}: {card} -> {value}")


if __name__ == "__main__":
    pools = Drawers()
    for host, port in [("db1", 5432), ("db2", 5432), ("db3", 5432)]:
        key = Endpoint(host, port)
        pools.put(key, f"pool of {host}")
        print(f"{key}  hash {hash(key):,}  drawer {hash(key) % 8}")
    pools.show()
    print("asked with a new, equal key:", pools.get(Endpoint("db1", 5432)))
    assert hash(Endpoint("db1", 5432)) == 31 * 99187 + 5432 == 3080229
```

```text
$ python3 step1.py
db1:5432  hash 3,080,229  drawer 5
db2:5432  hash 3,080,260  drawer 4
db3:5432  hash 3,080,291  drawer 3
  drawer 3: db3:5432 -> pool of db3
  drawer 4: db2:5432 -> pool of db2
  drawer 5: db1:5432 -> pool of db1
asked with a new, equal key: pool of db1
```

`db1`, `db2` and `db3` differ by one letter each, so their hashes differ by 31 and their drawers by one: 31 is 4 × 8 − 1. A pool is never `None` here, so `None` can mean "not there".

**Step 2: break it.** The key changes while it lies in the map. This is the morning of [`LK-11`](#lk-11).

```python
"""Break it: a key changes while it lies in the map."""
from step1 import Drawers, Endpoint

pools = Drawers()
key = Endpoint("db1", 5432)
pools.put(key, "first pool")
pools.put(Endpoint("db2", 5432), "pool of db2")

key.port = 5433                            # Ximena dyes her hair, and nobody tells the map
print("after the change, the map looks like this:")
pools.show()


def ask(words, question):
    print(f"{words:<32}{question} opens drawer {hash(question) % 8}: {pools.get(question)}")


ask("1 with the changed key itself", key)
ask("2 with a new, equal key", Endpoint("db1", 5433))
ask("  with the old description", Endpoint("db1", 5432))
found = [value for drawer in pools.drawers for card, value in drawer if card == key]
print(f"{'3 by walking through all':<32}{found}")

print("\nthe program believes the map and opens a second pool:")
if pools.get(key) is None:
    pools.put(key, "second pool")
pools.show()
```

```text
$ python3 step2.py
after the change, the map looks like this:
  drawer 4: db2:5432 -> pool of db2
  drawer 5: db1:5433 -> first pool
1 with the changed key itself   db1:5433 opens drawer 6: None
2 with a new, equal key         db1:5433 opens drawer 6: None
  with the old description      db1:5432 opens drawer 5: None
3 by walking through all        ['first pool']

the program believes the map and opens a second pool:
  drawer 4: db2:5432 -> pool of db2
  drawer 5: db1:5433 -> first pool
  drawer 6: db1:5433 -> second pool
```

The last two lines are the damage: twice the same key in one map, and the first pool has no key any more.

**Step 3: the cure.** The key refuses every change. If the server really moves, `move` takes the entry out with the old key and puts it in with a new one. It looks at both keys before it touches anything.

```python
"""The cure: a key that can't change. Whoever wants another port makes another key."""
from dataclasses import FrozenInstanceError, dataclass

from step1 import Drawers, text_hash


@dataclass(frozen=True)                    # writes __eq__, and refuses every change
class Endpoint:
    host: str
    port: int

    def __hash__(self):                    # only so that the drawers stay those of step 1
        return 31 * text_hash(self.host) + self.port

    def __repr__(self):
        return f"{self.host}:{self.port}"


class Movable(Drawers):
    def take_out(self, key):
        drawer = self.drawer(key)
        for place, (card, value) in enumerate(drawer):
            if card == key:
                del drawer[place]
                return value
        raise KeyError(key)

    def move(self, old, new):              # look at both keys first, then touch the map
        if self.get(old) is None:
            raise KeyError(old)
        if old != new and self.get(new) is not None:
            raise ValueError(f"{new} is taken")
        self.put(new, self.take_out(old))


if __name__ == "__main__":
    pools = Movable()
    old = Endpoint("db1", 5432)
    pools.put(old, "first pool")
    pools.put(Endpoint("db2", 5432), "pool of db2")
    try:
        old.port = 5433
    except FrozenInstanceError as error:
        print("FrozenInstanceError:", error)

    pools.move(old, Endpoint("db1", 5433))
    pools.show()
    print("asked with db1:5433:", pools.get(Endpoint("db1", 5433)))
    print("asked with db1:5432:", pools.get(old))
    try:
        pools.move(Endpoint("db1", 5433), Endpoint("db2", 5432))
    except ValueError as error:
        print("ValueError:", error)
```

```text
$ python3 step3.py
FrozenInstanceError: cannot assign to field 'port'
  drawer 4: db2:5432 -> pool of db2
  drawer 6: db1:5433 -> first pool
asked with db1:5433: first pool
asked with db1:5432: None
ValueError: db2:5432 is taken
```

**Step 4: the checker.** It gets some values and knows nothing about their class. All pairs and triples come from `product`, a function of Python's library, and `setattr` writes a field whose name is in a variable. The last loop gives each field the value that it has in another object. It looks whether the hash moves along, and whether two objects that have become equal have equal hashes.

```python
"""A checker: hand it some values of any class, and it tries every promise of equality."""
from itertools import product

STRANGERS = [None, 0, "db1", object()]


def try_hash(value):
    try:
        return hash(value)
    except Exception:
        return None                        # can't be a key at all


def fields(value):                         # their names, wherever the class keeps them
    names = list(getattr(value, "__dict__", {}))
    for kind in type(value).__mro__:
        slots = kind.__dict__.get("__slots__", ())
        for name in [slots] if isinstance(slots, str) else slots:
            private = name.startswith("__") and not name.endswith("__")
            names.append(f"_{kind.__name__.lstrip('_')}{name}" if private else name)
    return {name: getattr(value, name) for name in names if hasattr(value, name)}


def broken_promises(values):
    broken = {}                            # promise -> the first example that breaks it

    def note(promise, *example):
        broken.setdefault(promise, " , ".join(map(repr, example)))

    def same(a, b):                        # a == b, and a crash is a finding too
        try:
            return bool(a == b)
        except Exception as error:
            note(f"answers everybody ({type(error).__name__})", a, b)
            return False

    for a in values:
        if not same(a, a):
            note("equal to itself", a)
        for stranger in STRANGERS:
            if same(a, stranger) and stranger is None and a is not None:
                note("nothing else equals None", a)
    for a, b in product(values, repeat=2):
        if same(a, b) != same(b, a):
            note("equal both ways", a, b)
        if same(a, b) != same(a, b):
            note("same answer twice", a, b)
        if same(a, b) and try_hash(a) != try_hash(b):
            note("equal things, equal hashes", a, b)
    for a, b, c in product(values, repeat=3):
        if same(a, b) and same(b, c) and not same(a, c):
            note("equal over a third", a, b, c)

    for a, b in product(values, repeat=2):     # last, because it changes the values
        mine = fields(a)
        for field, new in fields(b).items():
            before, name = try_hash(a), repr(a)
            try:
                old = mine[field]
                setattr(a, field, new)
            except Exception:
                continue                   # not there, or it can't be changed: good
            if try_hash(a) != before:
                broken.setdefault("the hash stays", f"{name} , {field} = {new!r}")
            if same(a, b) and try_hash(a) != try_hash(b):
                note("equal things, equal hashes", a, b)
            setattr(a, field, old)
    return broken


def report(name, values):
    broken = broken_promises(values)
    print(f"{name}: {'every promise kept' if not broken else ''}")
    for promise, example in broken.items():
        print(f"  BROKEN  {promise:<36}{example}")


if __name__ == "__main__":
    import step1
    import step3
    for module in (step1, step3):
        E = module.Endpoint
        report(f"Endpoint of {module.__name__}", [E("db1", 5432), E("db1", 5432), E("db1", 5433), E("db2", 5432)])
    report("numbers", [0.0, -0.0, 1, 1.0, True, 2])
    report("not a number", [float("nan"), 1.0])
```

```text
$ python3 step4.py
Endpoint of step1:
  BROKEN  the hash stays                      db1:5432 , port = 5433
Endpoint of step3: every promise kept
numbers: every promise kept
not a number:
  BROKEN  equal to itself                     nan
```

- **Step 1's key** keeps the promises of equality. Its hash can change, so it's a risk as a key.
- **Numbers pass**, also with 1, 1.0 and `True` in one list: Python makes sure that equal numbers have equal hashes, across their types.
- **NaN fails at the first question.**
- **Two small tests have no number among the five.** Nothing but `None` may equal `None`, which Java's text demands too, and a comparison may not crash, whatever it's given.

**Step 5: planted mistakes.** Six mistakes, each in a class of its own, and number 4 in two. `Base` holds what they share:

```python
"""Six classes with a mistake each. The checker finds five of them."""
from step4 import report


class Base:                                # shows its fields, and compares nothing yet
    def __init__(self, **fields):
        self.__dict__.update(fields)

    def __setattr__(self, name, value):    # can't be changed, except in number 4
        raise AttributeError(name)

    def __repr__(self):
        return "/".join(str(value) for value in vars(self).values())


class Server(Base):
    def __eq__(self, other):
        return isinstance(other, Server) and (self.host, self.port) == (other.host, other.port)

    def __hash__(self):
        return hash((self.host, self.port))


class ReadOnly(Server):                    # a child that adds nothing
    pass


class Encrypted(Server):                   # 1: a child with one more field
    def __eq__(self, other):
        return isinstance(other, Encrypted) and vars(self) == vars(other)

    __hash__ = Server.__hash__
```

The classes for numbers 2 to 6 are built in the same way, with a few lines each, and the last part hands two or three objects of each class to `report`. Copy the whole file, [step5.py](build/step5.py), or write them yourself first:

```text
$ python3 step5.py
1 one more field:
  BROKEN  equal both ways                     db1/5432 , db1/5432/k7
  it and its parent: every promise kept
2 closer than 0.01:
  BROKEN  equal over a third                  1.0 , 1.006 , 1.012
3 hash sees more:
  BROKEN  equal things, equal hashes          db1 , DB1
4 a field changes:
  BROKEN  the hash stays                      db1/5432 , port = 5433
  the same in __slots__:
  BROKEN  the hash stays                      db1 , host = 'db2'
5 trusts everybody:
  BROKEN  answers everybody (AttributeError)  db1/5432 , None
6 forgot the port: every promise kept
  but db1:5432 == db1:5433 says True
```

- **Number 1** needs two children of one parent. With the parent itself every promise is kept, because Python asks the child first ([`PR-09`](#pr-09)).
- **Number 4** comes twice, because Python can keep fields in two places, in `__dict__` or in `__slots__`. A checker that looks into only one of them misses the other kind. A note of the hash that has gone stale is found too, if the note or the field can be changed from outside. What it doesn't try at all is a change *inside* a field, such as a list that grows.
- **Number 5** isn't about a wrong answer. It crashes when it meets something else, for example a `None` in the same list.
- **Number 6 passes** and is wrong all the same. The last line shows it, and only somebody who knows what a port is can see it.

More programs of this page: `python3 questions.py`, `python3 zero.py`, `python3 late_id.py`, `python3 bits.py` and `python3 bits.py text`, `python3 speed.py`, `python3 nan.py`, and with Java installed `python3 java.py jdk` and `python3 java.py promises`.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four tasks from a sum on paper to a price that's nearly the same -->
**1. A drawer by hand.** Into which drawer goes `db4:5432`? The code of `4` is 52. And where does `db1:5440` lie?

<details><summary>Answer</summary>

The text: 100 × 961 + 98 × 31 + 52 = 99,190. The key: 31 × 99,190 + 5432 = 3,080,322. Divided by 8 the rest is 2. And `db1:5440` is 8 more than `db1:5432`, so it lies in the same drawer, 5.

```text
$ python3 ex1.py
db4 5432  text 99190  hash 3080322  drawer 2
db1 5440  text 99187  hash 3080237  drawer 5
```

The program: [ex1.py](build/ex1.py)

</details>

**2. Capitals don't count.** Names of servers mean the same in capitals and small letters. Write a class `Host` in which `db1` equals `DB1`, and that still shows the name as it was typed. Test it with the checker.

<details><summary>Answer</summary>

Calculate the form that counts once, at the start, and use it in both methods. Then they can't drift apart.

```python
"""Exercise 2: names of servers don't care about capitals. One helper feeds both methods."""
from step4 import report


class Host:
    __slots__ = ("_plain", "_shown")

    def __init__(self, name):
        object.__setattr__(self, "_shown", name)            # what people see
        object.__setattr__(self, "_plain", name.lower())    # what equality sees

    def __setattr__(self, name, value):
        raise AttributeError("a Host doesn't change")

    def __eq__(self, other):
        return self._plain == other._plain if isinstance(other, Host) else NotImplemented

    def __hash__(self):
        return hash(self._plain)

    def __repr__(self):
        return self._shown


report("Host", [Host("db1"), Host("DB1"), Host("db2")])
print(len({Host("db1"), Host("DB1"), Host("Db1"), Host("db2")}), "different servers")
```

```text
$ python3 ex2.py
Host: every promise kept
2 different servers
```

</details>

**3. The map grows.** The key has changed, and then the map gets 16 drawers and moves all its cards. Is the lost card found again? Try both kinds of maps: one that asks the card for its hash again, and one that wrote the hash next to it.

<details><summary>Answer</summary>

It depends on the note. Whoever asks again puts the card into the right drawer. Python and Java use the note, so the card stays lost, also in `dict(pools)`, which copies the notes along. `pools.items()` hands out only keys and values, without notes. So `dict(pools.items())` has to ask every key for its hash, and finds the card.

```python
"""Exercise 3: the cupboard gets 16 drawers. Does the lost card come back?"""
from step1 import Endpoint

for remembers in (False, True):
    key = Endpoint("db1", 5432)
    note = hash(key)                       # what some maps write next to each card
    key.port = 5433
    used = note if remembers else hash(key)
    placed, looked = used % 16, hash(Endpoint("db1", 5433)) % 16
    print(f"{'moves by the note  ' if remembers else 'asks the card again'}  placed in {placed:2}, "
          f"looked for in {looked:2}: {'found' if placed == looked else 'still lost'}")

pools = {Endpoint("db1", 5432): "first pool"}
key = next(iter(pools))
key.port = 5433
print("Python's dict:      ", pools.get(Endpoint("db1", 5433)))
print("dict(pools):        ", dict(pools).get(Endpoint("db1", 5433)))
print("dict(pools.items()):", dict(pools.items()).get(Endpoint("db1", 5433)))
```

```text
$ python3 ex3.py
asks the card again  placed in  6, looked for in  6: found
moves by the note    placed in  5, looked for in  6: still lost
Python's dict:       None
dict(pools):         None
dict(pools.items()): first pool
```

</details>

**4. Nearly the same price.** "Equal if closer than 0.01" broke the third promise. Write a `Price` that keeps all of them, and name what it costs.

<details><summary>Answer</summary>

Do what Roswitha did with her shades: draw borders. Each price belongs to exactly one cent, and only the cent counts. The cost shows in the last two lines: 0.006 apart can be equal, and 0.002 apart not, if a border lies between them. If you have to know whether two prices are close, ask with a function of its own, `is_close(a, b)`, and never call it equality.

```python
"""Exercise 4: prices in steps of a cent. Equal over a third, and what it costs."""
from step4 import report


class Price:
    __slots__ = ("cents",)

    def __init__(self, euros):
        object.__setattr__(self, "cents", round(euros * 100))

    def __setattr__(self, name, value):
        raise AttributeError("a Price doesn't change")

    def __eq__(self, other):
        return self.cents == other.cents if isinstance(other, Price) else NotImplemented

    def __hash__(self):
        return hash(self.cents)

    def __repr__(self):
        return f"{self.cents / 100:.2f}"


report("Price", [Price(e) for e in (1.000, 1.006, 1.012)])
for a, b in [(1.006, 1.012), (1.004, 1.006)]:
    print(f"{a} and {b}, {b - a:.3f} apart: equal is {Price(a) == Price(b)}")
```

```text
$ python3 ex4.py
Price: every promise kept
1.006 and 1.012, 0.006 apart: equal is True
1.004 and 1.006, 0.002 apart: equal is False
```

</details>

# Reference
Wrong beliefs, the sums, the words, and where every number comes from.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Look it up | Eleven sentences that sound right, and what's true -->
| What people say | What's true |
|---|---|
| "The hash is the same, so the objects are equal" | Only the other way round. `daP` and `db1` have the same hash in Java |
| "I wrote `equals`, that's enough" | Without the hash a map looks into the wrong drawer. A list works, the set doesn't |
| "The entry isn't in the map, `get` says so" | It says that nothing lies where this key leads. Walk through all entries before you believe it |
| "A changed key is found with its old value" | The drawer is right then, and the comparison fails. No key finds it, except by luck in some maps ([`LK-12`](#lk-12)) |
| "The map puts it right when it grows" | Java and Python move entries by the noted hash. A new map from the pairs helps |
| "A constant hash is a bug" | It's legal and right, and slow from a few hundred entries on |
| "Every value is equal to itself" | NaN isn't |
| "Two objects without a number are equal, both have none" | Then a set keeps one of two new orders. Without a number, an object is equal only to itself |
| "Closer than 0.01 is a kind of equality" | It isn't transitive. Round to steps, or call it `is_close` |
| "`==` works for Integer in Java, I tested it" | From −128 to 127 it's promised, above it's usually another object |
| "The test for `equals` is green, so it's right" | A forgotten field keeps all promises. Only pairs typed by hand find it |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The sums of this page, and its words in one line each -->
| Formula | Example |
|---|---|
| Drawer = hash mod number of drawers | 3,080,229 mod 8 = 5 |
| Hash of a text in Java: h = 31 × h + code of the letter | `db1`: 99,187 |
| Comparisons when all N hashes are equal: N × (N − 1) / 2 | 8,000 keys: 31,996,000 |
| Tests for N values: N² pairs, N³ triples | 10 values: 100 and 1,000 |

The words map, key, value, hash, bucket, equality and identity stand in [`ID-04`](#id-04). Later came these:

| Word | Everyday image | Meaning |
|---|---|---|
| Reflexive, symmetric, transitive | to itself, both ways, over a third | the first three promises |
| Immutable | a number on a plastic card | can't be changed after it was made |
| Value and entity | an amount of money and a customer | compared by content and compared by number |
| NaN | a customer who isn't himself | the result of a calculation without an answer |
| UUID | a number that you draw yourself | 128 bits, random, needs no counter |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Java 26, class Object, `equals` and `hashCode` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/lang/Object.html) | `read` |
| <a id="r2"></a>2 | Java Language Specification, Java 26, 5.1.7 Boxing Conversion [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-5.html) | `read` |
| <a id="r3"></a>3 | Java 26, class Record [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/lang/Record.html) | `read` |
| <a id="r4"></a>4 | Python 3.15, Data model, `__eq__` and `__hash__` [link](https://docs.python.org/3.15/reference/datamodel.html) | `read` |
| <a id="r5"></a>5 | Python 3.15, dataclasses [link](https://docs.python.org/3.15/library/dataclasses.html) | `read` |
| <a id="r6"></a>6 | MDN, Map, key equality, opened December 2026 [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map) | `read` |
| <a id="r7"></a>7 | Joshua Bloch, "Effective Java", 3rd edition, 2018, items 10 and 11 | `lit` |
| <a id="r8"></a>8 | Java 26, class java.sql.Timestamp [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.sql/java/sql/Timestamp.html) | `read` |
| <a id="r9"></a>9 | Hibernate ORM 7.1, User Guide, 3.4.7 Implementing equals() and hashCode() [link](https://docs.hibernate.org/orm/7.1/userguide/html_single/) | `read` |
| <a id="r10"></a>10 | Java 26, interface Map, note on mutable keys [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/Map.html) | `read` |
| <a id="r11"></a>11 | Java 26, class Double, equality and equivalence [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/lang/Double.html) | `read` |
| <a id="r12"></a>12 | CPython 3.15.0, dictobject.c, `compare_generic` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Objects/dictobject.c) | `read` |
| <a id="r13"></a>13 | OpenJDK 26, HashMap.java, `getNode` and the constants for trees [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26%2B35/src/java.base/share/classes/java/util/HashMap.java) | `read` |
| <a id="r14"></a>14 | Java 26, class String, `hashCode` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/lang/String.html) | `read` |
| <a id="r15"></a>15 | Python 3.15, command line, `PYTHONHASHSEED` [link](https://docs.python.org/3.15/using/cmdline.html) | `read` |
| <a id="r16"></a>16 | William Kahan, "Lecture Notes on the Status of IEEE 754", 1 October 1997 [link](https://people.eecs.berkeley.edu/~wkahan/ieee754status/IEEE754.PDF) | `read` |
| <a id="r17"></a>17 | "An Interview with the Old Man of Floating-Point" [link](https://people.eecs.berkeley.edu/~wkahan/ieee754status/754story.html) | `read` |
| <a id="r18"></a>18 | What's New In Python 3.10, hashes of NaN [link](https://docs.python.org/3.15/whatsnew/3.10.html) | `read` |
| <a id="r19"></a>19 | Java 26, class BigDecimal, `equals` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/math/BigDecimal.html) | `read` |
| <a id="r20"></a>20 | Java 26, class URL, `equals` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/net/URL.html) | `read` |
| <a id="r21"></a>21 | Pacheco, Lahiri, Ernst, Ball, "Feedback-directed Random Test Generation", ICSE 2007 [link](https://people.csail.mit.edu/mernst/pubs/feedback-testgen-icse2007.pdf) | `read` |
| <a id="r22"></a>22 | CPython, issue 87641 (bpo-43475), "Worst-case behaviour of hash collision with float NaN", 2021, with its comments [link](https://api.github.com/repos/python/cpython/issues/87641/comments?per_page=100) | `read` |
| <a id="r23"></a>23 | SpotBugs 4.10.5, bug descriptions, `DMI_COLLECTION_OF_URLS` [link](https://spotbugs.readthedocs.io/en/stable/bugDescriptions.html) | `read` |
| <a id="r24"></a>24 | Go, issue 56351, "spec: add clear(x) builtin", 20 October 2022 [link](https://github.com/golang/go/issues/56351) | `read` |
| <a id="r25"></a>25 | Go 1.21 Release Notes, `clear` [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/_content/doc/go1.21.md) | `read` |
| <a id="r26"></a>26 | Go 1.25.0, specification, Clear [link](https://raw.githubusercontent.com/golang/go/go1.25.0/doc/go_spec.html) | `read` |
| <a id="r27"></a>27 | Go 1.25.0, runtime/alg.go, hash of a NaN [link](https://raw.githubusercontent.com/golang/go/go1.25.0/src/runtime/alg.go) | `read` |
| <a id="r28"></a>28 | Go 1.25.0, compiler, walk/range.go, `isMapClear` [link](https://raw.githubusercontent.com/golang/go/go1.25.0/src/cmd/compile/internal/walk/range.go) | `read` |
| <a id="r29"></a>29 | Go, release history, Go 1.21.0 on 8 August 2023 [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/internal/history/release.go) | `read` |
