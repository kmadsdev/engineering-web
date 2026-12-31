<!-- HP-05.30 | deep | M -->
# High Cohesion & Low Coupling
`HP-05.30` [Low-Level Design](../../README.md) › Design Principles › Coupling & Cohesion · about 59 minutes

A large program is cut into parts, and it matters a great deal where. After a good cut, most wishes are done in one part, and a large one in three. After a bad cut the same large one takes seven, and something breaks in an eighth that nobody had thought of. After this page you can tell a good cut from a bad one by counting, in any program whose history you can read, and you have written the two programs that do the counting.

**Needs**: [Dependency](../../class-relationships/dependency/README.md), [Encapsulation](../../four-pillars/encapsulation/README.md). **Leads to**: [Deep vs Shallow Modules](../deep-vs-shallow-modules/README.md), [Separation of Concerns](../separation-of-concerns/README.md), [Modular Monolith](../../../system-design/single-deployment-styles/modular-monolith/README.md), [Principle of Least Astonishment](../../simplicity/principle-of-least-astonishment/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Eight Boxes for One Cup of Tea</a></td><td>Why perfect order can make the simplest wish slow</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Cord behind the Cupboard</a></td><td>How the milk turns sour because somebody moved a lamp</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Tea Box</a></td><td>What a better cut looks like, and what it costs</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Boxes to Modules</a></td><td>The same move inside a program, its seven words, and where you met it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Kinds of Coupling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Kinds of Coupling</h3>
    <h8>From a shared drawer to a plain value</h8></td>
    <td nowrap><code>KC-05</code></td><td><a href="#kc-05">Kinds of Coupling</a></td><td>Five ways to be tied to another module, from worst to best</td></tr>
    <tr><td nowrap><code>KC-06</code></td><td><a href="#kc-06">Connascence</a></td><td>What exactly must agree, so that both sides still work</td></tr>
    <tr><td nowrap><code>KC-07</code></td><td><a href="#kc-07">Hidden Coupling</a></td><td>Four cords that no import shows, and how to find each</td></tr>
    <!-- Kinds of Cohesion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Kinds of Cohesion</h3>
    <h8>What belongs into one box</h8></td>
    <td nowrap><code>KI-08</code></td><td><a href="#ki-08">Kinds of Cohesion</a></td><td>Seven reasons to put two things together, and why "utils" is the weakest</td></tr>
    <tr><td nowrap><code>KI-09</code></td><td><a href="#ki-09">Folders by Layer or by Feature</a></td><td>How many folders a wish opens in each, and when the answer turns around</td></tr>
    <!-- Measuring & Deciding -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Measuring & Deciding</h3>
    <h8>Count before you argue</h8></td>
    <td nowrap><code>ME-10</code></td><td><a href="#me-10">Three Questions, Three Numbers</a></td><td>Which number answers which question, and why 8 modules can have 28 connections</td></tr>
    <tr><td nowrap><code>ME-11</code></td><td><a href="#me-11">When Tight Is Fine</a></td><td>What to leave alone, when to join two modules, and how to move a border</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- One Change in Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>One Change in Slow Motion</h3>
    <h8>Waiting is the larger part</h8></td>
    <td nowrap><code>GC-12</code></td><td><a href="#gc-12">Gift Card, Day by Day</a></td><td>Why the same five days of work take 7 days in one shop and 11 in the other</td></tr>
    <!-- Change Coupling -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Change Coupling</h3>
    <h8>What git prints, and what's counted</h8></td>
    <td nowrap><code>CC-13</code></td><td><a href="#cc-13">Commits as Witnesses</a></td><td>From the bytes of a log to "these two files belong together"</td></tr>
    <tr><td nowrap><code>CC-14</code></td><td><a href="#cc-14">The Commit That Touches Everything</a></td><td>How five harmless commits produce 605 wrong pairs, and the rule against it</td></tr>
    <!-- Reach -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reach</h3>
    <h8>Following the arrows</h8></td>
    <td nowrap><code>RE-15</code></td><td><a href="#re-15">Reach</a></td><td>How three innocent imports double the share of the shop that a change can touch</td></tr>
    <!-- A Fault That Takes Hours -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>A Fault That Takes Hours</h3></td>
    <td nowrap><code>TR-16</code></td><td><a href="#tr-16">One Helper, Two Reasons</a></td><td>How a repaired mail stops 212 invoices nine hours later</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Four programs that somebody counted</h8></td>
    <td nowrap><code>RC-17</code></td><td><a href="#rc-17">Parnas's Index Program, 1972</a></td><td>The most famous small program about cutting, as code that runs</td></tr>
    <tr><td nowrap><code>RC-18</code></td><td><a href="#rc-18">Mozilla's Redesign, 1998</a></td><td>How a browser's reach fell from 17.35 to 2.78 %, and what exactly was counted</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Two Companies and Their Failures, 2009</a></td><td>Which kind of coupling goes along with bugs that customers report</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Ten Strongest Pairs of a Real Library</a></td><td>What 4,868 commits of Requests say, and why most of the list isn't about design</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From five commits to your own repository</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">Two Counters in Four Steps</a></td><td>Pairs in a list, pairs in git, the rule for huge commits, and the reach</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It</a></td><td>Move all files into another folder, and the history forgets who they were</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Three questions, from a circle to a safe move</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Ten sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Formulas & Glossary</a></td><td>Five sums with an example each, and the words that the tables above don't explain</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Two people move house. No computer needed.

<a id="id-01"></a>
## `ID-01` Eight Boxes for One Cup of Tea
<!-- The Idea | A scene | Why perfect order can make the simplest wish slow -->
On a Saturday, Ifeoma and Radu move into a new flat. Their friend Marguerite, who loves order, has packed for them: 24 boxes, sorted by what things are made of. Metal, paper, porcelain, cloth, glass, wood, and one box for "round things". Every label is correct.

![Open, empty cardboard moving boxes on the wooden floor of a bright living room, more boxes folded flat against the wall](./figures/moving-boxes.jpg)
*Figure 1: Each box has a line for its contents. What you write on that line decides how the first evening goes. Photo: MoveON moving, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Moving-boxes.jpg). Scaled down.*

At ten in the evening they want a cup of tea. The kettle is in the first metal box, its lid is a round thing. The spoons are metal too, but in the second box. Tea is packed in paper, so it's with the paper. Then the cups, the tea towel, the honey in its glass, the wooden tray.

![Eight open boxes, labeled by material, with one thing for the tea in each: kettle, spoons, tea, cups, tea towel, honey, tray and the kettle's lid. Beside them stand Radu and Ifeoma](./figures/eight-boxes.svg)
*Figure 2: Nothing is lost and nothing is in the wrong box. Still, one wish opens eight of them.*

Marguerite made no mistake. She answered the question "what is it made of?", and nobody asks that at ten in the evening. They ask for tea. **A good box holds what one wish needs, and not what looks alike.** While the water boils, Ifeoma writes on a slip of paper which boxes stand open, and what for.

<a id="id-02"></a>
## `ID-02` The Cord behind the Cupboard
<!-- The Idea |  | How the milk turns sour because somebody moved a lamp -->
On Sunday at noon Ifeoma wants the lamp in another corner. She pulls a plug out of the wall behind the cupboard, frees the lamp from the cables there, carries it across the room and finds a free socket. Then they both drive to the old flat, to paint its walls, and stay for two nights.

![Three pictures. Ifeoma pulls a plug to move the lamp, but the fridge hangs on the same extension cord. The flat is empty until Tuesday. On Tuesday the milk is sour, and Radu asks who touched the fridge](./figures/cord.svg)
*Figure 3: She took it for the lamp's plug. It was the plug of an extension cord, and the fridge hung on that cord too. The mistake is made on Sunday and found on Tuesday, in another corner of the room.*

A lamp and a fridge have nothing to do with each other. But here they shared a cord, and no label said so. That's worse than the eight boxes. The boxes cost time, and you see at once that they do. The cord costs nothing at all, until somebody changes something. **The dangerous connection is the one that nobody has written down.**

<a id="id-03"></a>
## `ID-03` The Tea Box
<!-- The Idea |  | What a better cut looks like, and what it costs -->
Three years later they move again, and this time Radu packs. He finds the slip from the first evening. What was open together, he puts into one box, and writes "tea" on it. Then he goes on like this: what do we need to make the beds, to take a shower, to work at the desk?

![Three pictures. Radu packs a box for tea with things of six materials. On the first evening one open box is enough. Lamp and fridge get a wall socket each, and the fridge's plug has a label](./figures/tea-box.svg)
*Figure 4: Six materials in one box, and one open box per wish. The cord got its own cure: a plug for each, and a label on the one that matters.*

Is his order simply better? No, and the difference is worth a moment. The insurance company wants a list of everything made of glass. In Marguerite's flat that was one box. Now glasses are with the breakfast, the honey with the tea, the mirror with the bathroom, and Radu opens five boxes. **Each way to pack is good for some wishes and bad for others.** Radu's is better because they drink tea every evening and count their glass once in ten years.

One thing fits nowhere: the scissors. Every box needs them. So they lie in a small box by the door that everybody may open, together with the tape. As long as only scissors and tape are in there, that's fine. The day somebody adds "various", it becomes a box like Marguerite's.

<a id="id-04"></a>
## `ID-04` From Boxes to Modules
<!-- The Idea |  | The same move inside a program, its seven words, and where you met it today -->
A program is a pile of text, often so large that no single person knows all of it. So it's packed into parts, called modules. And then wishes arrive, every week: a new way to pay, another tax, a longer name field. For each one, somebody has to find the places, open the parts and change them without breaking the rest.

```mermaid
flowchart LR
    W["A wish: gift cards<br/>pay for part of an order"] --> S["Find the places"]
    S --> O["Open the modules<br/>(the boxes)"]
    O --> C["Change them"]
    C --> D["Does something else<br/>break? (the cord)"]
```
*Figure 5: The path of every wish through a program. A good cut means that few modules have to be opened, and that the last question is easy to answer.*

| In the flat | In the program | In plain words |
|---|---|---|
| A box | **Module** | A part of the program with a name and a border: a file, a folder, a class. |
| "A cup of tea" | **Change** | One wish, from the first line that's touched to the last. |
| The tea box | **High cohesion** | What lies in one module belongs to the same wishes. |
| Eight boxes for one wish | **Low cohesion** | The module holds things that only look alike. |
| How much one thing notices of another | **Coupling** | The chance that you have to think of B when you change A. |
| The cord behind the cupboard | **Hidden coupling** | Two parts depend on each other, and neither says so. |
| Ifeoma's slip: which boxes were open together | **History** | A program keeps a list of all its changes. It shows what really belongs together. |

- **Where the picture stops being true.** Boxes are unpacked once, and then they're gone. A module is opened again and again for years, and always for the next wish, never for the last one. And boxes stand quietly side by side, while modules work together: they have to be connected, so the goal is few and visible connections, not none. And "together" means changed for the same wish, not used at the same moment: everything that runs when the program starts happens together, and still doesn't belong in one box.
- **Where you've met it.** A supermarket puts the pasta sauce next to the pasta, although one is a jar and the other a bag. A first-aid kit holds scissors, plaster and a blanket. And when an app gets a new camera button and afterwards can't print any more, you've met the cord.

**In one breath**: put together what changes for the same wish, and keep the connections between the parts few and visible. Whether you've managed it is something you can count: how many boxes does the next wish open? There's no perfect order, only one that fits the wishes that really come.

How does that look in a real program, and which connections are worse than others?

# Level 2: How it works
Ifeoma and Radu now run a tea shop on the web. Its program consists of 50 files, and the question of the moving boxes comes back: which file goes into which folder?

**The words of this level.** A **file** holds program text. An **import** is the line with which one file says that it uses another. A **commit** is one saved change, with its date, its author and the names of the files that it touched, and **git** is the program that keeps the list of all commits. A **test** is a small program that runs a piece of the shop and complains if the answer is wrong. A **function** is a named piece of program that can be called. A **table** is where a database keeps rows of data. The **configuration** is the list of values that a program reads when it starts, such as the address of its database. In the shop the tool `config` hands them out. A **team** is the group of people that looks after some of the modules.

The shop does seven things for its customers, its **features**: catalog, cart, checkout, payment, gift cards, shipping, accounts. And every feature needs the same six kinds of code, its **layers**: a page that people see, an api that takes the request, checks of the input, a service with the rules, a model that describes the data, and queries to the database. That's 7 × 6 = 42 files. Four features also write mails, and four small tools serve everybody. 42 + 4 + 4 = 50.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Files | 50: 42 for features, 4 mails, 4 tools (money, dates, log, config) | set |
| Imports | 95, without a circle (following them never leads back to the start) | set |
| Folders | 8, by layer or by feature | set |
| The wish of this page | "gift cards can pay for part of an order", 10 files | set |
| Work on a file | half a day | set |
| Handing a change to another team | 2 days until they get to it | set |
| History for the tests | 150 commits, 40 files, 3 pairs planted on purpose | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

![The same grid of 50 files twice. The ten files of the gift card wish are orange. On the left each column is a folder, and seven folders are touched. On the right each row is a folder, and three are touched](./figures/two-cuts.svg)
*Figure 6: The same 50 files and the same 10 changes. By layer, a folder is a column, and the payment files lie in six of them. By feature, a folder is a row. Computed by shop.py.*

The way of a wish through the shop:

1. Somebody writes down the wish. Until now, a gift card pays for a whole order or not at all.
2. A programmer looks for the places: payment (all six layers), gift cards (its rules and its queries), checkout (the rules, and the mail that confirms the order).
3. They open the folders, and talk to the people who look after them.
4. They change the 10 files and test them.
5. The change is saved, and the history now knows that these 10 files belonged together once.

<a id="kc-05"></a>
## `KC-05` Kinds of Coupling
<!-- Kinds of Coupling | From a shared drawer to a plain value | Five ways to be tied to another module, from worst to best -->
The lamp and the fridge were tied by a cord. Two modules can be tied in several ways, and they differ in one thing: how much A has to know about B's inside. A book of 1979 by Edward Yourdon and Larry Constantine gives the definition that this page measures with. Coupling is the probability that somebody who changes one module will have to take something about another into account. [[1]](#r1)

| Kind | In the shop | What you must know to change it safely |
|---|---|---|
| **Content** | payment writes `giftcards._cards["G-7"] = 0` | everything inside the other module |
| **Common** | both read and write `current_order`, one value that the whole program can reach (a **global**) | everybody who ever touches it, and in which order |
| **Control** | `pay(order, mode=3)`, where 3 means "gift card first" | the branches inside `pay` |
| **Stamp** | `send_mail(order)`, although the mail needs only a name and a sum | that the mail may break when `order` changes |
| **Data** | `reserve(card, cents)` | the name, the two values and the answer |

All five are ordinary. A shared global or a table that everybody writes is the cord behind the cupboard: with 4 users there are 6 pairs who can disturb each other, and none of them is visible in the code of the other. The five names are the usual ones today, and lists differ. The book means something narrower by content-coupling: a piece of one module's text lies inside another. A shared global is "common-environment" there, and it ranks data below control, and control below "hybrid", in which one module changes another's instructions. [[1]](#r1)

The usual repair moves a connection down the table. This is content coupling, and next to it the same wish as data:

```python
# before: payment knows how gift cards are stored
giftcards._cards[card]["cents"] -= part

# after: payment asks, and gift cards may say no
giftcards.reserve(card, part)
```

With the first line, a new rule such as "expired cards can't pay" has to be added wherever somebody subtracts. With the second, it's added once. The price is one more function that somebody has to name, and keep stable for its callers.

Sources: [[1]](#r1)

<a id="kc-06"></a>
## `KC-06` Connascence
<!-- Kinds of Coupling |  | What exactly must agree, so that both sides still work -->
"Strongly coupled" is hard to discuss. A more useful question is: *what do both sides have to agree on?* Meilir Page-Jones gave that agreement a name in 1992, **connascence**, "born together". Two pieces are connascent if some change to one makes a change to the other necessary, or the whole is wrong. [[2]](#r2) His article names agreement on name, type, position and algorithm. The list of nine is the one in use today. [[3]](#r3)

| Both must agree on | Example in the shop | Seen when |
|---|---|---|
| **Name** | the function is called `reserve` | reading the code |
| **Type** | cents are whole numbers | reading the code |
| **Meaning** | status 3 means "partly paid" | reading the code, if you know it |
| **Position** | `reserve(card, cents)`, and not `reserve(cents, card)` | reading the code |
| **Algorithm** | the page and the server compute the tax of an order in the same way | reading both |
| **Order of calls** | `reserve` before `capture` | running it |
| **Timing** | the reservation lasts 15 minutes, the payment page 20 | running it, slowly |
| **Value** | the parts of a payment add up to the total | running it |
| **Identity** | both hold the same `order`, not two copies | running it |

The upper five can be found by reading, the lower four only show when the program runs. So the list is also a list of repairs: turn a lower one into an upper one. `status == 3` becomes `status == PARTLY_PAID`, and the agreement on a meaning becomes an agreement on a name, which tools can check. `reserve(card, cents)` becomes `reserve(card=..., cents=...)`, and the position is gone.

Distance decides how bad it is. Inside one function, ten lines may agree on order, value and position, and nobody suffers. The same agreement between two modules of two teams is a trap. [[3]](#r3)

Sources: [[2]](#r2)[[3]](#r3)

<a id="kc-07"></a>
## `KC-07` Hidden Coupling
<!-- Kinds of Coupling |  | Four cords that no import shows, and how to find each -->
Tools can draw all imports of a program. The cord behind the cupboard isn't an import, so it's missing from the drawing.

| The cord | In the shop | How to find it | How to make it visible |
|---|---|---|---|
| **A shared table** | shipping reads the column `orders.status`, checkout writes it | search the code for the column's name, in all programs | one owner per table. The others ask, see [Shared Table Split](../../../system-design/microservice-patterns/service-decomposition/README.md) |
| **A format** | the mail and the invoice both use `format_date` | ask who *reads* the text in the end, person or program | one function per reader |
| **A copy** | the same tax rate stands in the page and in the service | they change in the same commits | keep one, or test that both are equal |
| **An assumption** | "a reservation has surely ended by midnight" | nobody finds it by reading, only by asking "what if not?" | write it down as a check that fails loudly |

The first question to ask of a module isn't "what does it import?" but "**who would notice if I changed this?**" An import answers it for one kind of coupling. For the others there's a witness, the history: files that nobody connected, and that still keep changing in the same commit. How to question it is in Level 3.

<a id="ki-08"></a>
## `KI-08` Kinds of Cohesion
<!-- Kinds of Cohesion | What belongs into one box | Seven reasons to put two things together, and why "utils" is the weakest -->
Every module is held together by some reason. Yourdon and Constantine sorted these reasons into seven levels, from weakest to strongest. [[1]](#r1)

| Level | Why the things are together | In the flat, or in the shop |
|---|---|---|
| **Coincidental** | they were left over | the box "various" |
| **Logical** | they're of the same kind | all things made of metal, all `queries` |
| **Temporal** | they happen at the same time | everything that runs when the program starts |
| **Procedural** | they're steps of one procedure | "read the form, then save, then send" |
| **Communicational** | they use the same data | everything that reads one order |
| **Sequential** | one's result is the other's input | "add up, then add the tax" |
| **Functional** | together they do one thing | "reserve an amount on a gift card" |

The authors add that these levels are no ruler with equal steps. [[1]](#r1) Use them to find the weak end, not to argue about the fifth against the sixth.

The weak end has a well-known name: `utils`. It begins with `money` and `dates`, the scissors by the door. Then somebody has a function and no better place. After two years everybody imports `utils`, and it imports half of the shop. A module that everybody uses has to be one that seldom changes. So the rule for the shared box is: **general, small, and without any knowledge of gift cards.** `round_cents(x)` may go in. `gift_card_label(card)` belongs to the gift cards, even if two others call it.

Sources: [[1]](#r1)

<a id="ki-09"></a>
## `KI-09` Folders by Layer or by Feature
<!-- Kinds of Cohesion |  | How many folders a wish opens in each, and when the answer turns around -->
Marguerite's boxes are folders called `pages`, `services` and `queries`. Radu's are called `payment` and `shipping`. Here are five wishes, each with the files that it touches:

```text
$ python3 shop.py wishes
wish                                   files  by layer  by feature
gift cards pay for part of an order       10         7           3
a phone number for the driver              7         7           1
price per 100 g in the catalog             5         5           1
a new look for all pages                   7         1           7
another database                           8         2           8
mean of the three feature wishes: 6.33 and 1.67
mean of the two technical wishes: 1.50 and 7.50
both cuts cost the same if 44 % of the wishes are technical
```

The first three come from customers, and for them the folders by feature win clearly. The last two are technical, and there it's the other way round, like the list of all glasses. So neither cut is right by itself. What counts is the mix:

- With only customers' wishes, a wish opens 6.33 folders by layer and 1.67 by feature. The difference is 4.67.
- With only technical wishes it's 1.50 against 7.50. The difference is 6.
- Both cost the same at a share x of technical wishes with 4.67 × (1 − x) = 6 × x. So x = 4.67 / 10.67 = 0.44. (calc)

![Two straight lines cross at 44 percent of technical wishes. Left of it folders by feature are cheaper, right of it folders by layer](./figures/break-even.svg)
*Figure 7: Below 44 % technical wishes, folders by feature open fewer folders. Computed from the five wishes of shop.py. Another shop has other wishes, and its lines cross elsewhere.*

Every folder counts as one here, however much work waits in it. So the number says how many places you must find and whom you must ask, and not how hard the change is.

A shop that sells to people is usually far to the left. A library for one technical job, such as talking to a database, can lie to the right, and its folders by layer are fine.

The folders also decide which connections stay at home. The files import each other exactly as before, 95 times. But look at where the imports go:

![Two tables of 8 by 8 folders with the number of imports from the row's folder to the column's. By layer nearly all numbers are orange, outside the diagonal. By feature most are green, on the diagonal](./figures/arrows.svg)
*Figure 8: Each number counts the imports from the row's folder into the column's. Green ones stay inside. By layer it's 6 of 95, by feature 57 of 95. Computed by shop.py arrows.*

Now count orange squares in place of the numbers in them, which is what many tools do: "which folder uses which other one?" That gives 14 by layer and 13 by feature, nearly the same, and yet a customer's wish opens 6.33 folders in one shop and 1.67 in the other. So the number of connected modules alone doesn't tell you what a wish costs.

<a id="me-10"></a>
## `ME-10` Three Questions, Three Numbers
<!-- Measuring & Deciding | Count before you argue | Which number answers which question, and why 8 modules can have 28 connections -->
How do you find out whether a cut is good? You ask one of three questions, and each has a number of its own.

| Question | Number | Read from | In the shop |
|---|---|---|---|
| How many boxes does a wish open? | modules per change | the history | 7 or 3 |
| Which files belong together, whatever the folders say? | **degree** of change coupling: the number of commits with both files, divided by the mean of the two files' own numbers of commits | the history | 80 % for payment and gift cards, in the test history of Level 3 |
| How far can one change be felt? | **reach**: the share of files that depend on a file, directly or over others | the imports | 15.2 % |

Simpler counts exist too. **Fan-out** is the number of modules that one uses, **fan-in** the number that use it. A high fan-in isn't bad: `money` is used by all seven models, and it's the scissors. High fan-in together with frequent change is bad.

Why not just look at everything? Because the possible connections grow faster than the modules. Among n modules there are n × (n − 1) / 2 pairs:

![A curve that bends upward: 28 possible pairs for 8 modules, 120 for 16](./figures/pairs.svg)
*Figure 9: Twice as many modules, more than four times as many possible pairs: 8 × 7 / 2 = 28, and 16 × 15 / 2 = 120. This is an upper limit, and a good design uses few of them. Computed by draw.py.*

This curve is also the reason not to cut too finely. Fifty files as fifty modules would have 1,225 possible pairs. Folders are there so that most of them never become a question.

<a id="me-11"></a>
## `ME-11` When Tight Is Fine
<!-- Measuring & Deciding |  | What to leave alone, when to join two modules, and how to move a border -->
Kettle and lid are tightly coupled, and nobody wants to loosen that. They lie in one box, and that's the cure. Vlad Khononov weighs a connection by three questions: how much must both sides know (**strength**), how far apart are they (**distance**), and how often does it change? [[4]](#r4)

| | Near: the same file or folder | Far: another team, another program |
|---|---|---|
| **Much must agree**: a meaning, an order, a shared table | good. Kettle and lid in one box, high cohesion | **bad.** Lamp and fridge on one cord |
| **Little must agree**: a name, a value | **bad**, if there's much of it. The box "various", or `utils` | good. Two modules that only call each other |

So strength and distance should be opposites: strong and near, or weak and far. The third question can excuse a bad field. What never changes, like the days of a week, does no harm anywhere. That gives four moves:

- **Join them** if two modules nearly always change together. One module with 200 lines is better than two with 100 that can't live without each other. It loses if two teams own them: then nobody owns the joined one, and the teams have to be arranged first. Programs tend to be cut like the teams that write them ([Conway's Law](../../../system-design/distributed-styles/microservices/README.md)).
- **Weaken the connection** if it's strong and they must stay apart: a function in place of a table, a name in place of a number.
- **Leave it** if it never changes. A strong tie to something that stands still costs nothing.
- **Copy** if two things are equal today and have different reasons to change. It loses when they do have the same reason. Then the import is gone and the drawing looks cleaner, but the coupling is still there: one piece of knowledge stands in two places, nothing connects them, and one day only one of them is changed. That's a new cord behind the cupboard.

A border is moved in small steps, and after each one everything works. The program `build/ex3.py` plays it with a function that moves from `payment` to `giftcards`:

1. Put the function into its new home. The old address stays and passes calls on.
2. Move the callers over one by one, each in a commit of its own.
3. Search for the old address, also in other programs, in configuration and in text that's put together while the program runs.
4. When nobody uses it any more, delete it. Its most common accident is that this step never happens, and then there are two addresses for ever.

If data has to move as well, a table for example, more steps are needed, because old and new are in use at the same time: first add the new form, then move everybody, then remove the old one, see [Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md).

These numbers sound handy. Where do they come from, how does somebody compute them, and when do they lie?

Sources: [[4]](#r4)

# Level 3: Under the hood
First the gift card wish, day by day. Then the two measurements from the inside, down to the bytes that git prints, with the ways in which each of them lies. At the end four real cases, among them a library that you may have used yourself.

**Words of this level.** **Hash**: the long number that names a commit in git. **Byte**: the smallest piece of a file, a number from 0 to 255. Below it's printed as two signs, from `00` to `ff`, and most letters take one byte: `63` is a c. **Zero byte**: the byte `00`. It stands for no letter and can't occur in a file's name, so it's a safe mark between two names. **Graph**: points and the arrows between them, here files and imports. **Reformatting**: a tool changes spaces and line breaks in all files, and nothing else.

<a id="gc-12"></a>
## `GC-12` Gift Card, Day by Day
<!-- One Change in Slow Motion | Waiting is the larger part | Why the same five days of work take 7 days in one shop and 11 in the other -->
The evening with the eight boxes was long because of the walking, not because of the tea. In a program with several teams it's the same. Opening a folder takes a second. Waiting for its owners takes days.

The shop has ten programmers in both cases. By layer, team *data* has the models and queries, *rules* the checks and services, *web* the pages and the api, and *post* the mails and the tools. By feature, team *money* has payment and gift cards, *sale* has catalog, cart and checkout, and a third team has the rest. A file takes half a day. A team that receives a change needs two days until it gets to it.

![The gift card wish day by day. With folders by layer seven folders and four teams follow each other until day 11. With folders by feature three folders and two teams are done on day 7](./figures/gift-card.svg)
*Figure 10: Above, the change wanders through four teams, below through two. Watch the counters: the work is the same, the waiting isn't. Times computed by shop.py days from the set values.*

| Day | Folders by layer | Folders by feature |
|---:|---|---|
| 0 | *data* opens `models` and `queries`, 3 files | *money* opens `payment` and `giftcards`, 8 files |
| 1.5 | done, handed to *rules* | |
| 3.5 | *rules* opens `checks` and `services`, 4 files | |
| 4 | | done, handed to *sale* |
| 5.5 | done, handed to *web* | |
| 6 | | *sale* opens `checkout`, 2 files |
| 7 | | **finished** |
| 7.5 | *web* opens `api` and `pages`, 2 files | |
| 8.5 | done, handed to *post* | |
| 10.5 | *post* opens `mails`, 1 file | |
| 11 | **finished** | |

By hand: 10 files × 0.5 days = 5 days of work in both. By layer there are 3 handovers × 2 days = 6 days of waiting, by feature 1 × 2 = 2. So 11 against 7. (calc)

Three things follow, and one doesn't:

- **The cut changes the waiting and not the work.** If handing over takes no time, because one person does everything, both columns end on day 5. For a program with one author the cut matters for finding things, and hardly for the calendar.
- **It isn't one folder even now.** Gift cards touch checkout as well, because it's a real connection between two features. A cut can only remove the accidental ones.
- **Teams can overlap.** In a real company *web* begins with a draft before *rules* is done. Then the gap is smaller, but they have to agree on what's between them first, and that's coupling again.
- It does *not* follow that a company should have teams by feature. What a team structure does to a program is told in [Conway's Law](../../../system-design/distributed-styles/microservices/README.md).

<a id="cc-13"></a>
## `CC-13` Commits as Witnesses
<!-- Change Coupling | What git prints, and what's counted | From the bytes of a log to "these two files belong together" -->
Ifeoma's slip exists for programs too: git writes down which files were open for each change. The history of this topic is made up. A program of this page set how often each pair changes together, so that the counting can be checked. This is what git prints for one of its commits, and below it the same commit in the form for programs:

```text
$ python3 payload.py
commit 41983ba2c04a8cd4f95ff8da9790c9c59f56b82b
Author: Dev <dev@example.com>
Date:   Fri May 29 12:00:00 2026 +0000

    work

checkout/mails.py
checkout/pages.py

0000  01 34 31 39 38 33 62 61 00 0a 63 68 65 63 6b 6f  .41983ba..checko
0010  75 74 2f 6d 61 69 6c 73 2e 70 79 00 63 68 65 63  ut/mails.py.chec
0020  6b 6f 75 74 2f 70 61 67 65 73 2e 70 79 00 01 31  kout/pages.py..1
0030  30 31 35 34 36 61 00 0a 6f 74 68 65 72 2f 66 69  01546a..other/fi
0040  6c 65 30 34 2e 70 79 00 6f 74 68 65 72 2f 66 69  le04.py.other/fi
0050  6c 65 31 37 2e 70 79 00 6f 74 68 65 72 2f 66 69  le17.py.other/fi
```

The upper part is made for people. The lower part comes from `git log --name-only -z --format=%x01%h`. Byte `01` starts a commit, because the format asks for it. Then come the short hash `41983ba`, a zero byte `00`, a line break `0a`, and the file names, each closed by `00`. At `002e` the next commit begins, again with `01`. The zero byte matters: a file name may contain spaces, quotes and even line breaks. A program that splits the readable form at line breaks works until somebody saves a strange name.

How git finds out which files a commit touched, although it stores no such list, is told in [What a Commit Really Holds](../../../system-design/microservice-patterns/service-decomposition/README.md).

Now the counting. For each pair of files there are three numbers: commits with both, with only the first, with only the second.

![Three bars, one per pair of files. Each has a dark middle for the commits with both files, and light ends for the commits with only one: 6, 24, 6, then 12, 16, 12, then 5, 9, 11](./figures/degree.svg)
*Figure 11: The longer the dark part, the more the two files are one thing. The three planted pairs of the test history, drawn from build/history.py.*

For payment and gift cards: each file was changed in 24 + 6 = 30 commits, and 24 of them are the same ones. The **degree** is the shared commits against the mean of both: 24 / 30 = 80 %. For the checkout's page and its mail it's 16 / 28 = 57 %. (calc) This formula is the one of Code Maat, the open tool by Adam Tornhill. [[5]](#r5)

The same three numbers can be read in other ways, and reports mix them up:

| Reading | Formula | Checkout's page and mail | Answers |
|---|---|---:|---|
| Degree | both / mean | 16 / 28 = 57 % | how close are the two? |
| Share of all commits with either | both / (both + left + right) | 16 / 40 = 40 % | the strictest reading |
| **Confidence** | both / commits of the first | 16 / 28 = 57 % | "you changed A. Will you need B?" |
| **Support** | both | 16 | is that enough to believe it? |

Page and mail never call each other. The mail is sent by a service, the page is shown by the browser. In a real shop such a pair would arise because both list the lines of an order. That's a fact about the *business*, and no import shows it. (A real pair of this kind is among the cases below.)

Confidence has a direction. If A changed 5 times and always together with B, and B changed 100 times, then A tells you to look at B, and B tells you nothing about A. In 2004 Thomas Zimmermann and colleagues built a helper for programmers on support and confidence: change one place, and it names the others that usually follow. [[6]](#r6)

Sources: [[5]](#r5)[[6]](#r6)

<a id="cc-14"></a>
## `CC-14` The Commit That Touches Everything
<!-- Change Coupling |  | How five harmless commits produce 605 wrong pairs, and the rule against it -->
One day somebody runs a tool that puts the spaces in all files in order. That's one commit with 40 files. For the counting it says: every file belongs to every other one. A commit with n files adds one to n × (n − 1) / 2 pairs, and 40 × 39 / 2 = 780. (calc)

```text
$ python3 step3.py
huge     without a rule                    without commits of more than 30 files
commits  pairs seen  reported  false       reported  false   payment + giftcards
      0         180         3      0              3      0   80 % / 80 %
      1         780         3      0              3      0   81 % / 80 %
      3         780        25     22              3      0   82 % / 80 %
      5         780       608    605              3      0   83 % / 80 %
     10         780       772    769              3      0   85 % / 80 %
```

Read it row by row. "False" is a pair that nobody planted.

- **One huge commit** makes the program see all 780 pairs instead of 180, and still reports nothing wrong. The rule "at least 5 shared commits" holds it back. The degree of a real pair rises by a hair, from 80 to 81 %.
- **Three of them** bring 22 wrong pairs: files that had met twice by chance now have five shared commits.
- **Five of them** break the dam. Every pair now has at least five shared commits, and 605 wrong pairs stand in the report.

![The number of wrong pairs is 0 with one huge commit, 22 with three, and jumps to 605 at five. With the limit it stays at 0](./figures/huge.svg)
*Figure 12: The jump comes where the number of huge commits reaches the threshold for shared commits, here 5. Computed by draw.py with the counting of build/step2.py.*

The cure is to leave out commits with more than 30 files. Then all rows are exact. Code Maat has this limit, with 30 as its default, next to 5 shared commits and a degree of 30 %. [[5]](#r5) Zimmermann's helper ignored changes with more than 30 entities too. [[6]](#r6)

The limit has a price. A real change with 31 files is lost, and in a small program 30 files can be nearly everything. So count how many commits fall out, and look at their messages. And it doesn't help against files that are *always* there, such as a list of changes: Exercise 2.

Sources: [[5]](#r5)[[6]](#r6)

<a id="re-15"></a>
## `RE-15` Reach
<!-- Reach | Following the arrows | How three innocent imports double the share of the shop that a change can touch -->
The history looks back. The second measurement looks at the program as it is now: if this file changes, which others can feel it? Everything that imports it, everything that imports those, and so on. In a [graph](../../../data-structures-algorithms/graphs/directed-acyclic-graphs/README.md) of imports, these are the points from which the file can be reached.

Six files are enough to do it by hand. The arrow means "uses":

```mermaid
flowchart LR
    A --> B --> D
    A --> C --> E --> F
```
*Figure 13: A graph with six files. Its counts are those of the example in MacCormack's paper.*

A needs all six (itself included), B needs 2, C needs 3, D needs 1, E needs 2, F needs 1. Together 15 of 6 × 6 = 36 possible, so 42 %. Counted from the other side, "who feels a change here?", it's 1 + 2 + 2 + 3 + 3 + 4 = 15 again, because every pair is counted once either way. This share is called **propagation cost** in the paper that introduced it. [[7]](#r7) On this page it's called reach.

In the tea shop, the reach is 15.2 %: a file can feel changes in 7.6 of the 50 files on average, itself included. (calc) Now three small wishes, each with one import:

```text
$ python3 shop.py reach
added arrow                    arrows   share  the checkout's mail is felt by
as planned                         95  15.2 %  4 of 50 files
log asks accounts for a name       96  17.1 %  4 of 50 files
accounts looks into the cart       97  20.6 %  4 of 50 files
cart opens the checkout            98  30.2 %  23 of 50 files
```

![Four bars: 15.2, 17.1, 20.6 and 30.2 percent, after each added import](./figures/reach.svg)
*Figure 14: Three imports more, 3 % of all, and the reach has doubled. Computed by shop.py reach.*

The third import does the most, although it's as small as the others. The reason is a [circle](../../../data-structures-algorithms/graph-algorithms/depth-first-search/README.md), in which everybody can feel everybody. The first import closes a tiny one: accounts writes to the log, and the log asks accounts. The second widens it to accounts, cart, catalog and log. The third pulls in checkout, payment, gift cards and shipping, and now eight files are in it. The checkout's mail was felt by 4 files: itself, the service that sends it, the api and the page above. Now it's 23.

Two sentences that keep people honest about this number:

- **It's an upper bound, and only for what travels along imports.** A file can be on the list and feel nothing: if `round_cents` gets faster, nobody notices. And a shared table, a format or a copy carries a change to files that aren't on the list at all. For those, ask the history.
- **Moving files into other folders changes nothing.** The 95 imports are the same, and so is the reach. It falls only if an import goes away or turns around. The number of folders per wish is the other way round: it falls by moving alone. So a cleanup should say beforehand which of the two it wants to improve.

How does an import go away if the work still has to be done? The one who already knows both sides brings what's missing:

```python
# before, in the cart: it has to know the checkout
from checkout.services import begin
def order_now(cart):
    begin(cart)

# after, in the cart: no import, the caller hands over the function
def order_now(cart, begin):
    begin(cart)
```

The checkout knows the cart anyway, and calls `order_now(cart, begin)` with its own function. The reach falls from 30.2 back to 20.6 %. The log is cured in the same way: whoever writes a line passes the name along. It isn't free. While the program runs, the cart still calls the checkout, only now you can't read in the cart's text whom it will call.

Sources: [[7]](#r7)

<a id="tr-16"></a>
## `TR-16` One Helper, Two Reasons
<!-- A Fault That Takes Hours |  | How a repaired mail stops 212 invoices nine hours later -->
This is the cord behind the cupboard in ten lines. The shop has one function, `format_date`, and it's used twice: in the mail to the customer and in the list of invoices for the accountant. Both want "04/03/2027", so why write it twice?

Then customers complain. Is 04/03 the fourth of March or the third of April? A programmer repairs it at 14:10, looks at a mail, and it's right.

```text
$ python3 dates.py
before the repair: both use format_date
  mail     Your tea arrives on 04/03/2027
  invoices 212 taken, 0 refused
after the repair: both use format_date
  mail     Your tea arrives on 4 March
  invoices 0 taken, 212 refused, the first: (501, "time data '4 March' does not match format '%d/%m/%Y'")
two functions, one per reason
  mail     Your tea arrives on 4 March
  invoices 212 taken, 0 refused
```

```mermaid
sequenceDiagram
    participant F as format_date
    participant M as Mail
    participant I as Invoice list
    participant A as Accountant
    Note over F: 14:10 repaired:<br/>"4 March"
    F->>M: 14:12
    Note over M: looks right
    F->>I: 23:00
    Note over I: 212 rows<br/>with "4 March"
    I->>A: 23:01
    Note over A: all 212 refused
```
*Figure 15: Nearly nine hours lie between the change and the damage, and the error appears in a program that nobody touched. The clock times are set, the 212 refused rows are printed by dates.py.*

All tests were green, because the test of `format_date` was changed together with it. The error message comes from the accountant's program and names no mail. Whoever searches at 23:01 looks at today's changes to the invoices, and there are none.

The two uses were equal by coincidence. The mail is read by a person and changes when people misunderstand it. The list is read by a program and changes when the accountant says so. **Two reasons to change, so two functions**: `mail_date` and `invoice_date`, each next to its reader. That's the last block of the output. It costs one line that says the same as another today.

Isn't that against the rule not to repeat yourself? That rule is about knowledge: a tax rate that's written twice is one fact in two places, and the copies will drift apart. The formats are two facts that happen to look alike. The question that separates them is: **if one changes, must the other change too?** For the tax rate yes, for the date no.

<a id="rc-17"></a>
## `RC-17` Parnas's Index Program, 1972
<!-- Real Cases | Four programs that somebody counted | The most famous small program about cutting, as code that runs -->
**What it was about.** In December 1972 David Parnas published an article about a program so small that a good programmer could write it in a week or two. [[8]](#r8) It makes an index of titles in which each word gets its turn at the front:

![A list on yellow ground. Each row is a book title, turned so that the sorted word stands at the same place in the middle, and at the right a catalog number](./figures/kwic-index.png)
*Figure 16: Such an index for book titles, called KWIC, "key word in context". Look for "Excel" in the middle column and you find every title that contains it, wherever the word stands. Image: Klever, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:KWIC.png).*

He cut the program twice: once by the steps of the work, once so that each module hides one decision. Then he listed five decisions that are "questionable and likely to change under many circumstances", and asked of each: which modules have to change with it? [[8]](#r8) What he concluded, and what it means for whole systems, is told in [Parnas and His Two Cuts](../../../system-design/microservice-patterns/service-decomposition/README.md). Here is what he didn't print, the program itself, in both cuts.

![Left, four modules with arrows to three open tables: all four reach the lines. Right, storage, shifter and sorter each hide their own table, and all five modules only ask each other questions](./figures/kwic-cuts.svg)
*Figure 17: On the left, the modules meet in open tables. On the right, a table has one owner, and the others ask. Drawn from kwic.py.*

**What happened inside.** In 1972 four characters were packed into one number, to save memory. In the first cut each module that reads the lines has to unpack them, so this line would stand in each of them:

```python
char = lambda i: chr(words[i // 4] >> 8 * (i % 4) & 255)     # for shift, for sort and for output
```

In the second cut the storage packs them in the same way, and nobody else knows it. The shifter asks for `words(n)`. Now we let both programs run, and write down who touches which table:

```text
$ python3 kwic.py
and cords tea
boxes for tea
cords tea and
for tea boxes
tea and cords
tea boxes for

decision                     who has to know it, first cut   second cut
1 format of the input        1: input                        1: input
2 all lines in memory        4: input, output, shift, sort   1: storage
3 four characters a number   4: input, output, shift, sort   1: storage
4 an index of the shifts     3: output, shift, sort          1: shifter
5 sorted once, beforehand    2: output, sort                 1: sorter
```

**The cause**, in numbers: decisions 2 and 3 hit four modules in the first cut and one in the second. Parnas writes that they change "every module". [[8]](#r8) We count four of five, because the fifth, the master, only starts the others. For the fourth decision he names the same three as our program. For the fifth he gives no number, only that it will "prove difficult". [[8]](#r8)

**What it cost.** He also warned that the second cut is much slower if each question becomes a full function call. [[8]](#r8)

In the language of the flat: in the first cut everybody reaches into the same drawer, so everybody has to know how it's sorted. In the second one person stands at the drawer.

Sources: [[8]](#r8)

<a id="rc-18"></a>
## `RC-18` Mozilla's Redesign, 1998
<!-- Real Cases |  | How a browser's reach fell from 17.35 to 2.78 %, and what exactly was counted -->
**What it was about.** In March 1998 Netscape published the code of its browser, and it became Mozilla. In the fall of the same year a group of core developers, most of them at Netscape, redesigned it, to make it more modular and so more attractive for volunteers. They had three aims: remove files that were redundant or obsolete, rewrite large parts, and group the rest into smaller modules with fewer connections. Before, the code had 2,333 files, afterwards 1,508. [[7]](#r7) Alan MacCormack, John Rusnak and Carliss Baldwin of Harvard Business School measured it before and after.

**What was counted.** Each source file is a point. An arrow means that a function in one file calls a function in another, found by a tool that reads the code without running it. Then they computed the reach, as in the topic above. Because so many files had gone, the paper compares the result with an earlier Mozilla of similar size, the one of April.

| | Mozilla, 8 April 1998 | Mozilla, 11 December 1998 | Linux 2.1.105 |
|---|---:|---:|---:|
| Source files | 1,684 | 1,508 | 1,678 |
| Arrows | 6,717 | 3,037 | 9,110 |
| Reach | 17.35 % | 2.78 % | 5.82 % |
| Files that a change can reach, on average (calc) | 292 | 42 | 98 |

![Four bars: Mozilla in April 1998 17.35 percent, in December 1998 2.78 percent, Linux 2.1.105 5.82 percent, Linux 2.1.88 5.65 percent](./figures/mozilla.svg)
*Figure 18: Linux had more arrows than the first Mozilla and a third of its reach. Values from tables 1 to 3 of the paper [[7]](#r7), drawn by draw.py.*

**What it shows.** Linux has a third more arrows than the old Mozilla, and its changes reach a third as far. So the number of connections doesn't decide alone, it matters where they go. In the redesign both changed: against April, 55 % fewer arrows and 84 % less reach. (calc)

**What it doesn't show.**
- **The paper has two numbers for the same Linux.** Its table 1 gives 5.82 % for Linux 2.1.105, next to the counts of files and arrows, and that's the value used here. Its text says 5.16 % for the same version, and an earlier draft has 5.16 % in the table too. [[7]](#r7) [[9]](#r9) The 5.65 % belong to another version, Linux 2.1.88, which table 3 sets beside the Mozilla of December. With each of the three, Linux has about a third of the reach of April's Mozilla.
- **Only calls are arrows.** Shared data, formats and copies are cords, and they aren't in the picture.
- **The paper measured no effort.** A smaller reach says that fewer files *could* be hit. Whether changes became cheaper wasn't measured.

In the flat: they threw out a third of the boxes, packed the rest anew, and took out many cords.

Sources: [[7]](#r7)[[9]](#r9)

<a id="rc-19"></a>
## `RC-19` Two Companies and Their Failures, 2009
<!-- Real Cases |  | Which kind of coupling goes along with bugs that customers report -->
**What it was about.** Marcelo Cataldo and three colleagues asked which kind of dependency goes along with errors. [[10]](#r10) They had the data of two products. Project A came from a company in computer storage: about 5 million lines, 114 developers, three years of work. Project B ran inside a communications device of a large telecommunications company: 1.2 million lines, 40 developers, five years.

**What was counted.** For each file, two kinds of dependency. **Syntactic**: it uses data or functions of another file, which a tool can read from the code. **Logical**: it was changed together with another file for the same request. That's the change coupling of this page, only per request and not per commit. An error counted if the file had to be changed to repair something that a customer had reported.

| | Project A | Project B |
|---|---:|---:|
| Files | 7,737 | 1,224 |
| Odds of a reported error, if a file has 2.7 times as many logical dependencies | × 2.27 | × 2.28 |

**What they found.** If the number of a file's logical dependencies grows by a factor of 2.7, its odds of such an error are 2.27 times as high in project A, and 2.28 times in project B. [[10]](#r10) (The step is 2.7 because they computed with logarithms. Odds are "errors to no errors", not a probability.) The syntactic ones explained much less, and in project B nothing remained of them once the logical ones were in the calculation.

One more result fits the tea box. If the files that change together also form a tight group among themselves, the risk is lower. [[10]](#r10)

**What it doesn't show.** The authors say themselves that they can't claim a cause. [[10]](#r10) Perhaps difficult files are changed together *and* have more errors. So the list of strong pairs is a list of places to look at, not a verdict.

In the flat: what the labels say about a box tells you less than which boxes were open at the same time.

Sources: [[10]](#r10)

<a id="rc-20"></a>
## `RC-20` Ten Strongest Pairs of a Real Library
<!-- Real Cases |  | What 4,868 commits of Requests say, and why most of the list isn't about design -->
Requests is a much-used Python library that fetches web pages. Its history is public, and our program reads it. The state is commit [`c184a0aa`](https://github.com/psf/requests/commit/c184a0aa7339f34552864ca8adcd1b9b5191e9ea) of 28 December 2026, and its license is the [Apache License 2.0](https://github.com/psf/requests/blob/c184a0aa7339f34552864ca8adcd1b9b5191e9ea/LICENSE). [[11]](#r11) Next to this page lies [requests-history.txt](./requests-history.txt) with the names of the files and, for each commit, which of them it touched. It holds no authors, no mail addresses, no messages and no program text, and one file that was called after a person has another name there. So the program runs without a network:

```text
$ python3 tenpairs.py
4,868 commits, 11 of them with more than 30 files left out
degree  together  alone     files
  80 %        18    3   6   requests/packages/urllib3/connection.py + requests/packages/urllib3/contrib/pyopenssl.py
  77 %        85   34  16   docs/_templates/sidebarintro.html + docs/_templates/sidebarlogo.html
  77 %         5    3   0   requests/packages/urllib3/util/__init__.py + requests/packages/urllib3/util/request.py
  74 %        13    3   6   requests/packages/urllib3/contrib/ntlmpool.py + requests/packages/urllib3/request.py
  72 %        29   10  13   requests/packages/urllib3/poolmanager.py + requests/packages/urllib3/response.py
  69 %        23   16   5   requests/packages/urllib3/__init__.py + requests/packages/urllib3/exceptions.py
  67 %        37   32   5   requests/packages/urllib3/connectionpool.py + requests/packages/urllib3/response.py
  65 %        18    9  10   requests/packages/urllib3/_collections.py + requests/packages/urllib3/exceptions.py
  65 %        14    7   8   Pipfile + Pipfile.lock
  65 %        13    8   6   requests/packages/urllib3/filepost.py + requests/packages/urllib3/request.py
8 of these ten pairs lie in requests/packages
```

The list looks like ten findings about design. Then somebody opens the commits, and it's three stories:

1. **Eight pairs are one box that arrived packed.** `requests/packages/urllib3` was another library, copied into this one. Of the 47 commits that these pairs share, 43 name urllib3 in their message, such as "Update urllib3 to 1.20.0". Its files change together because all of them were replaced together. That's coupling to a *delivery*, not between the files. Since 2017 the copy is gone.
2. **One pair is a source and its result.** `Pipfile.lock` is written by a tool from `Pipfile`. Strong, right, and harmless.
3. **One pair is a copy.** `sidebarintro.html` and `sidebarlogo.html` are two sidebars of the manual. No file imports the other. They changed together 85 times, on 43 different days, because both hold the same pieces of text. In commit `0b013558` of August 2020, "Pin more helpful links to sidebar", the same new lines go into both. That's the cord, found by a program with 50 lines. (On one day in March 2018 somebody tried things out and changed both files 15 times. Small commits make a pair look stronger than it is, so look at the days too.)

And the library's own modules?

```text
$ python3 tenpairs.py own
4,868 commits, 11 of them with more than 30 files left out
degree  together  alone     files
  19 %         6   40  10   requests/compat.py + requests/help.py
  19 %         7   27  34   requests/status_codes.py + requests/structures.py
  17 %         8   45  33   requests/exceptions.py + requests/structures.py
  17 %         6   25  35   requests/hooks.py + requests/structures.py
  16 %         7   39  34   requests/compat.py + requests/structures.py
```

No pair reaches the usual 30 %, and the strongest has 19 %. In this history the modules of the library itself mostly change alone, as you'd wish.

The eleven commits that were left out are instructive as well. Two examples are "delete packages" from 2017 with 86 files, and "Add automatic code formatting to Requests" from 2022 with 39. The second one is the reformatting of the topic above, in real life.

So a report of pairs is read in this order: leave out copies of other projects, leave out what a tool writes, then ask of each remaining pair why nobody has joined it. More ways in which a history misleads are in [What the Log Can't See](../../../system-design/microservice-patterns/service-decomposition/README.md).

Sources: [[11]](#r11)

# Build your own
Four steps and about 150 lines, with the history that they're tested on. You need Python 3.9 or newer, and git from step 2 on (`git --version` says whether you have it, git-scm.com has it for every system). At the end you can point the program at your own repository. It only reads.

<a id="by-21"></a>
## `BY-21` Two Counters in Four Steps
<!-- Build Your Own | From five commits to your own repository | Pairs in a list, pairs in git, the rule for huge commits, and the reach -->
**Step 1: count.** A commit is a list of names. Count each file, and count each pair once per commit.

```python
# Step 1: which files change together? Count pairs in a list of commits.
from collections import Counter
from itertools import combinations

def count(commits):
    single, pair = Counter(), Counter()
    for files in commits:
        files = sorted(set(files))
        single.update(files)
        pair.update(combinations(files, 2))      # (a, b) with a before b, once per commit
    return single, pair

def degree(single, pair, a, b):                  # shared commits, in % of the mean of both files
    return 100 * pair[min(a, b), max(a, b)] / ((single[a] + single[b]) / 2)

if __name__ == "__main__":
    commits = [["page", "mail"], ["page", "mail", "price"], ["page"], ["mail"], ["price"]]
    single, pair = count(commits)
    for (a, b), n in sorted(pair.items()):
        print(f"{a:5} {b:5}  together {n}, alone {single[a] - n} and {single[b] - n}, "
              f"degree {degree(single, pair, a, b):.0f} %")
    assert round(degree(single, pair, "page", "mail")) == 67     # by hand: 2 / ((3 + 3) / 2)
```

```text
$ python3 step1.py
mail  page   together 2, alone 1 and 1, degree 67 %
mail  price  together 1, alone 2 and 1, degree 40 %
page  price  together 1, alone 2 and 1, degree 40 %
```

**Step 2: a real history.** To know whether a program finds the right pairs, you need a history whose pairs you know. `history.py` makes one: three planted pairs, and 34 other files that change by chance. Here is its plan. The rest writes it into a throwaway git repository, with an invented person and fixed dates, and without the settings of your computer. Save it as `history.py`:

```python
# Makes a git history in a throwaway folder. Which files change together in it is known beforehand.
import atexit, os, random, shutil, subprocess, tempfile

PLANTED = {("giftcards/services.py", "payment/services.py"): (24, 6, 6),     # together, first alone, second alone
           ("checkout/mails.py", "checkout/pages.py"): (16, 12, 12),
           ("accounts/mails.py", "shared/dates.py"): (9, 5, 11)}
OTHERS = [f"other/file{i:02}.py" for i in range(1, 35)]
FILES = sorted(OTHERS + [f for pair in PLANTED for f in pair])             # 40 files

def plan(huge=0, seed=32):                       # a list of (message, files), always the same for one seed
    rng, commits = random.Random(seed), []
    pick = lambda n: sorted(OTHERS, key=lambda f: rng.random())[:n]
    for (a, b), (both, only_a, only_b) in PLANTED.items():
        for files, times in (([a, b], both), ([a], only_a), ([b], only_b)):
            commits += [("work", files + pick(1 if rng.random() < 0.3 else 0)) for _ in range(times)]
    commits += [("noise", pick(2 + int(rng.random() * 3))) for _ in range(49)]
    commits += [("new formatter for all files", FILES)] * huge
    return sorted(commits, key=lambda c: rng.random())

def git(folder, *args, **more):                  # no settings of this computer, and no GIT_... from outside
    env = {"PATH": os.environ["PATH"], "HOME": folder, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    return subprocess.run(["git", "-C", folder, *args], env=env, check=True, capture_output=True, **more).stdout

def make(huge=0):                                # git reads all commits from one text, which is faster than 150 programs
    folder, text = tempfile.mkdtemp(), []
    atexit.register(shutil.rmtree, folder, ignore_errors=True)
    git(folder, "-c", "init.defaultBranch=main", "init", "-q", "--template=", "--object-format=sha1")
    for number, (message, files) in enumerate(plan(huge)):
        who = f"Dev <dev@example.com> {1767268800 + number * 86400} +0000"          # one a day, from 1 January 2026, 12:00
        text += ["commit refs/heads/main", f"author {who}", f"committer {who}", f"data {len(message)}", message]
        for name in files:
            line = f"changed by commit {number}\n"
            text += [f"M 100644 inline {name}", f"data {len(line)}", line]
    git(folder, "fast-import", "--quiet", input="\n".join(text + [""]).encode())
    return folder
```

Now the reader. It asks git for the names with zero bytes between them, builds a set per commit, and reports what passes both thresholds.

```python
# Step 2: read the commits of a real git history, and report the strong pairs.
# Run: python3 step2.py            a history made for the test
#      python3 step2.py FOLDER     your own repository (it's only read)
import re, subprocess, sys
import history
from step1 import count, degree

def read(folder):                                # one set of file names per commit
    out = subprocess.run(["git", "-C", folder, "-c", "log.showSignature=false", "log", "--no-merges", "--no-renames",
                          "--name-only", "-z", "--format=%x01%H"], check=True, capture_output=True).stdout
    commits = []
    for part in out.decode("utf-8", "surrogateescape").split("\0"):
        head = re.match(r"\n?\x01[0-9a-f]{40,64}(\n|$)", part)      # a commit's name begins a new set
        if head:
            commits.append(set())
            part = part[head.end():]
        if part.strip("\n"):
            commits[-1].add(part.lstrip("\n"))
    return [c for c in commits if c]

def report(commits, min_shared=5, min_degree=30, max_files=None):
    commits = [c for c in commits if max_files is None or len(c) <= max_files]
    single, pair = count(commits)
    strong = [(degree(single, pair, a, b), n, a, b) for (a, b), n in pair.items() if n >= min_shared]
    return sorted((s for s in strong if s[0] >= min_degree), key=lambda s: (-s[0], s[2:])), single, pair

def show(strong, single, top=10):
    print("degree  together  alone     files")
    for d, n, a, b in strong[:top]:
        print(f"{d:4.0f} %  {n:8}  {single[a] - n:3} {single[b] - n:3}   {ascii(a)[1:-1]} + {ascii(b)[1:-1]}")

if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else history.make()
    try:
        commits = read(folder)
    except subprocess.CalledProcessError as problem:
        sys.exit("git says: " + problem.stderr.decode(errors="replace").strip())
    strong, single, pair = report(commits, max_files=30)
    print(f"{len(commits)} commits, {len(single)} files, {len(pair)} pairs seen at least once")
    show(strong, single)
    if len(sys.argv) == 1:
        assert {(a, b): (n, single[a] - n, single[b] - n) for _, n, a, b in strong} == history.PLANTED
        print("exactly the three planted pairs, with the planted counts")
```

```text
$ python3 step2.py
150 commits, 40 files, 180 pairs seen at least once
degree  together  alone     files
  80 %        24    6   6   giftcards/services.py + payment/services.py
  57 %        16   12  12   checkout/mails.py + checkout/pages.py
  53 %         9    5  11   accounts/mails.py + shared/dates.py
exactly the three planted pairs, with the planted counts
```

It found the three planted pairs and nothing else, among 180 that had met at least once. To look at your own program, give it the folder: `python3 step2.py ../my-project`. Before you believe the answer, know what this reader leaves out or can't tell:

| In your history | What the report does with it |
|---|---|
| A merge (a commit that joins two lines of work) | It's skipped. The commits of both lines count, but what somebody repaired in the merge itself is missing. |
| A squash (a whole line of work saved as one commit) | Everything in it counts as changed together, also two wishes that had nothing to do with each other. |
| One wish in several commits | Its files don't count as changed together. Then count by ticket number. |
| A renamed file | Two files, the old and the new name, each with its own part of the history: [Break It](#by-22). |
| A deleted file | Stays in the report, although you can't open it any more. |
| A file that a tool writes from another one | A very strong pair, and no finding. The program can't know who wrote a file. |
| A commit without files | It isn't counted. |
| Letters such as ä in a name | Counted correctly, and printed as a code: `k\xe4se.py`. |

And a pair that isn't in the list isn't proven to be independent. Perhaps nobody has had to change it yet.

**Step 3: somebody reformats everything.** [step3.py](./build/step3.py) makes the history again with 0 to 10 such commits and calls `report` twice, once with `max_files=30` and once without. Its output stands in [The Commit That Touches Everything](#cc-14).

**Step 4: the reach.** Another question, another program. It computes for every file what it needs, directly and over others. Each row is a line of switches, one per file, on or off. A computer stores every whole number as such a line of ones and zeros, its **bits**, so one number can hold the whole row: with six files, `000101`, read from the right, means "the first and the third". `1 << i` is the number in which only switch i is on. Then "also switch on everything that `via` needs" is a single operation, written `|`. The two loops are the method of Stephen Warshall: allow one more file as a stopover each time. To be sure, a second, plain search answers the same question for every graph with up to four files.

```python
# Step 4: if one file changes, how many files can feel it? The share, over all files.
from itertools import product

def reach(needs):                                # needs[a] = the files that a uses
    names = sorted(set(needs) | {b for used in needs.values() for b in used})
    bit = {name: 1 << i for i, name in enumerate(names)}
    row = {a: bit[a] | sum(bit[b] for b in set(needs.get(a, ())) - {a}) for a in names}      # itself and its direct needs
    for via in names:                            # Warshall: may a path also pass through `via`?
        for a in names:
            if row[a] & bit[via]:
                row[a] |= row[via]
    return {a: [b for b in names if row[a] & bit[b]] for a in names}

def share(needs):
    got = reach(needs)
    return sum(map(len, got.values())) / len(got) ** 2 if got else 0.0

def plain(needs, start):                         # the check: walk along the arrows
    seen, todo = {start}, [start]
    while todo:
        for b in needs.get(todo.pop(), ()):
            if b not in seen:
                seen.add(b)
                todo.append(b)
    return sorted(seen)

if __name__ == "__main__":
    small = {"A": "BC", "B": "D", "C": "E", "E": "F"}
    for name, files in reach(small).items():
        print(name, "needs", len(files), "of 6:", " ".join(files))
    print(f"share: {share(small):.0%}")
    assert share(small) == 15 / 36               # by hand: 6 + 2 + 3 + 1 + 2 + 1 = 15
    tested = 0
    for n in range(5):                           # every graph with up to 4 files, also arrows from a file to itself
        cells = list(product(range(n), repeat=2))
        for arrows in product((0, 1), repeat=len(cells)):
            graph = {a: [b for (x, b), on in zip(cells, arrows) if on and x == a] for a in range(n)}
            assert reach(graph) == {a: plain(graph, a) for a in graph}
            tested += 1
    print(f"{tested:,} graphs: the same answer as the plain walk")
```

```text
$ python3 step4.py
A needs 6 of 6: A B C D E F
B needs 2 of 6: B D
C needs 3 of 6: C E F
D needs 1 of 6: D
E needs 2 of 6: E F
F needs 1 of 6: F
share: 42%
66,067 graphs: the same answer as the plain walk
```

An empty program has a reach of 0, and an import from a file to itself changes nothing, because each file already counts itself. The other programs of this page print its tables: [shop.py](./shop.py) with the word `wishes`, `arrows`, `reach` or `days`, then [payload.py](./payload.py), [dates.py](./dates.py), [kwic.py](./kwic.py) and [tenpairs.py](./tenpairs.py).

<a id="by-22"></a>
## `BY-22` Break It
<!-- Build Your Own |  | Move all files into another folder, and the history forgets who they were -->
In August 2023 Requests, the library of the last case, moved its code into a folder named `src`. [[11]](#r11) For a program that counts names, that's a day on which all files disappear and new ones are born. Do the same to the test history, in the middle:

```python
# Break it: halfway through the history all files move into a folder named src. Run: python3 breakit.py
import history
from step2 import report, show

plan = [files for _, files in history.plan()]
moved = [{("src/" if number >= 75 else "") + f for f in files} for number, files in enumerate(plan)]
print("the names as they stand in the history")
strong, single, _ = report(moved, max_files=30)
show(strong, single)
print("the names without src/")
strong, single, _ = report([{f[4:] if f.startswith("src/") else f for f in files} for files in moved], max_files=30)
show(strong, single)
```

```text
$ python3 breakit.py
the names as they stand in the history
degree  together  alone     files
  82 %         9    3   1   src/giftcards/services.py + src/payment/services.py
  79 %        15    3   5   giftcards/services.py + payment/services.py
  69 %        10    2   7   src/checkout/mails.py + src/checkout/pages.py
  67 %         6    2   4   accounts/mails.py + shared/dates.py
  44 %         6   10   5   checkout/mails.py + checkout/pages.py
the names without src/
degree  together  alone     files
  80 %        24    6   6   giftcards/services.py + payment/services.py
  57 %        16   12  12   checkout/mails.py + checkout/pages.py
  53 %         9    5  11   accounts/mails.py + shared/dates.py
```

The history hasn't changed, only the names. The first list has five rows instead of three. Two pairs appear twice, with half of their commits each and with degrees from 44 to 82 %. The third appears only once: its other half has fewer than five shared commits, so it's missing without a word. The second list puts the old and the new name together, and the planted numbers are back.

Git can follow a renamed file by comparing contents, but it guesses, and our reader switches that off with `--no-renames`, so that a result doesn't depend on the guess. The price is that you have to know about the move yourself. Look for commits with very many files: a move is nearly always among them.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Three questions, from a circle to a safe move -->
**1.** Take the shop with the three additional imports, in which the reach had grown from 15.2 to 30.2 %. You may remove one import. The last one made the circle large, so is it the best one to remove?

<details><summary>Answer</summary>

No. Try them all. The program lies in `build/` and needs [shop.py](./shop.py) in the folder above it:

```python
# Exercise 1: three arrows too many. Which single arrow should go first?
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from shop import ARROWS, needs
from step4 import share

added = [(("log", "utils"), ("accounts", "services")), (("accounts", "services"), ("cart", "services")),
         (("cart", "services"), ("checkout", "services"))]
now = ARROWS | set(added)
name = lambda f: "/".join(f)
without = sorted((share(needs(now - {arrow})), arrow) for arrow in now)
print(f"now {share(needs(now)):.1%}")
for value, (a, b) in without[:4]:
    print(f"{value:.1%} without {name(a)} -> {name(b)}")
```

```text
$ python3 ex1.py
now 30.2%
18.9% without accounts/services -> cart/services
20.6% without cart/services -> checkout/services
23.8% without log/utils -> accounts/services
25.4% without checkout/services -> payment/services
```

Without the import from accounts to the cart the reach falls to 18.9 %, without the last one only to 20.6 %. A small circle or two remain in both cases. But without the first one, the log no longer leads into the cart and the checkout, and nearly everybody writes to the log. The import that was added last gets the blame, and that isn't always fair.

</details>

**2.** In many projects each commit also adds a line to `CHANGES.md`. What does our report say then, and which number exposes it?

<details><summary>Answer</summary>

```python
# Exercise 2: every commit also touches the list of changes. Is CHANGES.md coupled to everything?
import history
from step2 import report

commits = [set(files) | {"CHANGES.md"} for _, files in history.plan()]
strong, single, pair = report(commits, max_files=30)
print("degree  lift  files")
for d, n, a, b in strong:
    lift = n * len(commits) / (single[a] * single[b])        # together, against what chance alone would give
    print(f"{d:4.0f} %  {lift:4.1f}  {a} + {b}")
```

```text
$ python3 ex2.py
degree  lift  files
  80 %   4.0  giftcards/services.py + payment/services.py
  57 %   3.1  checkout/mails.py + checkout/pages.py
  53 %   4.8  accounts/mails.py + shared/dates.py
  33 %   1.0  CHANGES.md + giftcards/services.py
  33 %   1.0  CHANGES.md + payment/services.py
  31 %   1.0  CHANGES.md + checkout/mails.py
  31 %   1.0  CHANGES.md + checkout/pages.py
```

`CHANGES.md` passes the 30 % with four files, although it has nothing to do with any of them. The limit for huge commits doesn't help, because these commits are small. **Lift** does: it compares the shared commits with what chance alone would give. `CHANGES.md` is in 150 of 150 commits, so it must meet a file with 30 commits exactly 30 times: 30 × 150 / (30 × 150) = 1.0. A lift of 1 means "no more than chance". The real pairs have 3 to 5. For files with few commits lift jumps wildly, so it's used in addition to the threshold for shared commits, and not in its place.

</details>

**3.** Move the function `balance` from `payment` to `giftcards`, so that the shop runs after every single step.

<details><summary>Answer</summary>

The program [ex3.py](./build/ex3.py) writes four small files, changes them step by step and runs both callers each time:

```text
$ python3 ex3.py
start                                runs, 2 at the old address
1 move it, the old address forwards  runs, 2 at the old address
2 checkout uses the new address      runs, 1 at the old address
3 mails uses it too                  runs, 0 at the old address
4 the old address goes               runs, 0 at the old address
```

Each step is a commit that can go live, and each can be taken back alone. The count of callers says when step 4 is allowed. It only sees these two files. A caller in another repository isn't in the count, and for it the old address has to stay longer.

</details>

# Reference
Where every number comes from, and the sentences that sound right.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | To look things up | Ten sentences that sound right and aren't -->
| The sentence | What's true |
|---|---|
| "Low coupling is always better" | A program whose parts have no connection does nothing, and inside one module strong connections are what you want: they're its cohesion. Few, weak and visible ones between modules are the goal. |
| "We copied the code, so the two are independent now" | The import is gone. If both copies hold the same fact, such as a tax rate, they're still coupled, and now nobody sees it. |
| "The fewer files a change touches, the cheaper it is" | The number says how many places you must find, and whom you must ask. One word in seven files can be quick, and a new rule in a single file can take a week. |
| "Our folders are tidy, so our cohesion is high" | Folders by layer are perfectly tidy, and the gift card opened seven of them. |
| "Folders by feature are always better" | In this shop only below 44 % technical wishes. Changing the database opened all eight. |
| "Fewer arrows between modules means a better cut" | Both cuts have nearly the same number, 14 and 13. Linux had more arrows than Mozilla and a third of its reach. |
| "We moved the files, so a change reaches less" | Reach counts imports, and moving a file leaves them as they are. What falls is the number of folders per wish. |
| "They change together, so one of them is badly designed" | A source and its result do that, and so do files that arrive as one delivery. Open the commits first. |
| "They don't import each other, so they're independent" | Two sidebars of Requests changed together 85 times. |
| "Two equal pieces of code must become one" | Only if a change to one always has to be a change to the other. The date format of the mail and the invoice was two facts. |

<a id="rf-25"></a>
## `RF-25` Formulas & Glossary
<!-- Reference |  | Five sums with an example each, and the words that the tables above don't explain -->
| What | Formula | Example |
|---|---|---|
| Possible pairs | n × (n − 1) / 2 | 8 modules: 28 |
| Degree of change coupling | shared commits / mean of both | 24 / 30 = 80 % |
| Confidence of A for B | shared commits / commits of A | 16 / 28 = 57 % |
| Lift | shared × all commits / (commits of A × commits of B) | 24 × 150 / (30 × 30) = 4.0 |
| Reach | sum of the files that each file needs, itself included / n² | 15 / 36 = 42 % |

| Word | Meaning |
|---|---|
| **Cohesion** | how much the content of one module belongs to the same wishes |
| **Coupling** | how likely it is that a change here makes you think of something there |
| **Connascence** | what two pieces must agree on, so that both work |
| **Change coupling**, also logical coupling or co-change | two files that keep changing in the same commits |
| **Propagation cost** | the name in the literature for what this page calls reach |
| **Fan-in, fan-out** | how many modules use this one, and how many it uses |
| **Layer** | code of one technical kind, such as all pages |
| **Feature** | everything for one thing that a customer can do |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Edward Yourdon, Larry L. Constantine, *Structured Design: Fundamentals of a Discipline of Computer Program and Systems Design*, Prentice-Hall, 1979, chapters 6 and 7 [link](https://archive.decromancer.ca/vtda.org/books/Computing/Programming/StructuredDesign_EdwardYourdonLarryConstantine.pdf) | `read` |
| <a id="r2"></a>2 | Meilir Page-Jones, "Comparing Techniques by Means of Encapsulation and Connascence", Communications of the ACM, September 1992, DOI 10.1145/130994.131004. A copy, which today opens only through the Internet Archive: [link](https://wiki.cfcl.com/pub/Projects/Connascence/Resources/p147-page-jones.pdf) | `read` |
| <a id="r3"></a>3 | connascence.io, the nine kinds, strength and locality [link](https://connascence.io/locality.html) | `read` |
| <a id="r4"></a>4 | Vlad Khononov, "Balance", from his work on balanced coupling [link](https://coupling.dev/posts/core-concepts/balance/) | `read` |
| <a id="r5"></a>5 | Adam Tornhill, Code Maat, README with the defaults, and `logical_coupling.clj` with the formula, at commit 50537ab [link](https://raw.githubusercontent.com/adamtornhill/code-maat/50537abb8dffa1b1ba4e91a605ee5c558c01b224/README.md) [link](https://raw.githubusercontent.com/adamtornhill/code-maat/50537abb8dffa1b1ba4e91a605ee5c558c01b224/src/code_maat/analysis/logical_coupling.clj) | `read` |
| <a id="r6"></a>6 | Thomas Zimmermann, Peter Weißgerber, Stephan Diehl, Andreas Zeller, "Mining Version Histories to Guide Software Changes", ICSE 2004 [link](https://thomas-zimmermann.com/publications/files/zimmermann-icse-2004.pdf) | `read` |
| <a id="r7"></a>7 | Alan MacCormack, John Rusnak, Carliss Baldwin, "Exploring the Structure of Complex Software Designs: An Empirical Study of Open Source and Proprietary Code", Harvard Business School working paper 05-016, marked as forthcoming in Management Science 2006 [link](https://www.hbs.edu/ris/Publication%20Files/05-016.pdf) | `read` |
| <a id="r8"></a>8 | D. L. Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules", Communications of the ACM, December 1972 [link](https://wstomv.win.tue.nl/edu/2ip30/references/criteria_for_modularization.pdf) | `read` |
| <a id="r9"></a>9 | The same authors, an earlier draft of source 7, in which the reach is called "change cost" [link](https://typeset.io/pdf/exploring-the-structure-of-complex-software-designs-an-4dxdxbabyj.pdf) | `read` |
| <a id="r10"></a>10 | Marcelo Cataldo, Audris Mockus, Jeffrey A. Roberts, James D. Herbsleb, "Software Dependencies, Work Dependencies, and Their Impact on Failures", IEEE Transactions on Software Engineering, November 2009 [link](https://herbsleb.org/web-pubs/pdfs/cataldo-software-2009.pdf) | `read` |
| <a id="r11"></a>11 | The history of github.com/psf/requests at commit c184a0aa7339f34552864ca8adcd1b9b5191e9ea, read with git and kept as requests-history.txt [link](https://github.com/psf/requests/commits/c184a0aa7339f34552864ca8adcd1b9b5191e9ea) | `read` |
