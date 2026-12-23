<!-- AD-07.24 | deep | M -->
# Modular Monolith
`AD-07.24` [System Design](../../README.md) › Architecture Styles › Single-Deployment Styles · about 69 minutes

One program, but with strict borders inside: each part has its own data, and the others may only ask it. It's still built and brought out in one piece. After this page you can draw such borders, let a tool guard them, say which failures they don't prevent, and move one part out into a program of its own without a rebuild.

**Needs**: [Monolith](../monolith/README.md). **Leads to**: [Microservices](../../distributed-styles/microservices/README.md), [Bounded Contexts](../../domain-driven-design/bounded-contexts/README.md), [Service Decomposition](../../microservice-patterns/service-decomposition/README.md), [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">House without Doors</a></td><td>Why Tobias misses his train although nobody did anything wrong</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Door with a Slot</a></td><td>How everybody can sort again, and Tobias still gets his key</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Mirela's Sunday Round</a></td><td>Who sees to it that the doors stay shut, and what doors don't help against</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Joost Moves across the Street</a></td><td>Why moving out is easy after the doors, and what's lost all the same</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From House to Program</a></td><td>The same house as the program of a web shop</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Borders in the Code -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Borders in the Code</h3>
    <h8>What others may see</h8></td>
    <td nowrap><code>MB-06</code></td><td><a href="#mb-06">Public Module Interface</a></td><td>What belongs on the sign at the door, and what must never stand there</td></tr>
    <tr><td nowrap><code>MB-07</code></td><td><a href="#mb-07">Direction & Circles</a></td><td>Why 41 arrows are harmless or deadly, depending on where they point</td></tr>
    <tr><td nowrap><code>MB-08</code></td><td><a href="#mb-08">Border Checks & the Old List</a></td><td>Four ways to say no, and how to begin with 400 old crossings</td></tr>
    <!-- Borders in the Data -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Borders in the Data</h3>
    <h8>Whose drawer is it</h8></td>
    <td nowrap><code>MD-09</code></td><td><a href="#md-09">One Owner per Table</a></td><td>How a page shows orders and stock together without a join across the wall</td></tr>
    <tr><td nowrap><code>MD-10</code></td><td><a href="#md-10">Together, or a Note</a></td><td>When two modules may share a transaction, and what replaces it</td></tr>
    <!-- Teams & Growth -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Teams & Growth</h3>
    <h8>One front door</h8></td>
    <td nowrap><code>TE-11</code></td><td><a href="#te-11">Limits of the Doors</a></td><td>How much sooner a change gets out, and what no door can cure</td></tr>
    <tr><td nowrap><code>TE-12</code></td><td><a href="#te-12">Choosing the Borders</a></td><td>Where to put the walls, who gets which room, and when to leave it all alone</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Under the Doors -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Under the Doors</h3>
    <h8>One order, one commit or two</h8></td>
    <td nowrap><code>IN-13</code></td><td><a href="#in-13">Order 6001, Once at Home & Once across the Street</a></td><td>Which guarantee gets lost, and at which millisecond</td></tr>
    <tr><td nowrap><code>IN-14</code></td><td><a href="#in-14">What to Hide, 1971</a></td><td>Why rooms should be cut around decisions and not around work steps</td></tr>
    <tr><td nowrap><code>IN-15</code></td><td><a href="#in-15">What a Guard Reads</a></td><td>How a border check finds a crossing, and the five things it can't see</td></tr>
    <tr><td nowrap><code>IN-16</code></td><td><a href="#in-16">Files of a Real Guard: Packwerk</a></td><td>The rule, the alarm and the old list, as Shopify's tool writes them</td></tr>
    <tr><td nowrap><code>IN-17</code></td><td><a href="#in-17">Compiler & Database as Walls</a></td><td>Two walls that nobody can walk through by mistake, with their real error messages</td></tr>
    <tr><td nowrap><code>IN-18</code></td><td><a href="#in-18">Price of a Question</a></td><td>What the slot costs, and what the street costs, measured</td></tr>
    <tr><td nowrap><code>IN-19</code></td><td><a href="#in-19">Moving Out Step by Step</a></td><td>Six steps in which shipping leaves, and after each of them the shop works</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it cost others</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Shopify, 2017 to 2024</a></td><td>Seven years of doors in a huge Ruby program, and what its builders say today</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">GitLab's Second Wardrobe, 2021 to 2022</a></td><td>Why a year of work stood before a switch that took 93 minutes</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Istio Moves Back In, 2020</a></td><td>Four services that were one house all along</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 13 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">House with Three Rooms</a></td><td>Three modules, one transaction, and nothing left behind after a crash</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Guard, Break-In & Move</a></td><td>A check that finds four crossings, and shipping in a program of its own</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four tasks from easy to hard, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas & Glossary</a></td><td>Everything to compute with, and the words of the page</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Four people share a house. No computer needed.

<a id="id-01"></a>
## `ID-01` House without Doors
<!-- The Idea | A scene | Why Tobias misses his train although nobody did anything wrong -->
Mirela, Tobias, Anouk and Joost move into an old house together. It has one front door, one roof and one fuse box. Inside there are four rooms, but no doors yet. In the first year that's wonderful. Whoever needs something goes and takes it.

Tobias rides to the station by bicycle every morning. The bicycle key lies in Anouk's room, in her top drawer. He takes it out, and in the evening he puts it back. He has never asked, and she has never minded.

![Four pictures. Tobias takes the bicycle key out of Anouk's top drawer. Anouk sorts her drawers, and the key goes to the bottom. On Friday Tobias finds socks in the top drawer. The 7:52 train leaves without him](./figures/drawer.svg)
*Figure 1: Anouk changed something in her own room, and it broke something in Tobias' morning.*

On Thursday evening Anouk sorts her drawers. They're hers, so she tells nobody. On Friday at 7:40 Tobias finds socks where the key should be, and the 7:52 train leaves without him.

Who made the mistake? Neither of them. Anouk couldn't know that Tobias' morning depends on *which drawer* the key lies in. Tobias never told her, because he had never noticed it himself. So Anouk learns something from it: from now on, it's safer not to sort anything. And that's the real damage. After a few years nobody in the house dares to move a chair.

<a id="id-02"></a>
## `ID-02` Door with a Slot
<!-- The Idea |  | How everybody can sort again, and Tobias still gets his key -->
The four put in doors. Each door has a slot, as in the photo, and next to it hangs a sign: *what you may ask for here*. On Anouk's door it says "bicycle key, stamps". What isn't on the sign isn't to be had.

![Two front doors in a white wall, numbers 152 and 150. The door on the right has a brown panel and below it a metal letter slot](./figures/doors.jpg)
*Figure 2: Two doors in Lübeck. Look at the right one, below the brown panel: through the slot something can go in and out, but nobody sees what's behind it. Our house is invented, this one stands in Germany. Photo: Dietmar Rabich, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:L%C3%BCbeck,_An_der_Mauer_150-152_--_2017_--_0454.jpg). Scaled down.*

Now the same days once more:

![The same four pictures with a door. Tobias asks for the bicycle key through a slot. Anouk sorts her drawers behind her door. On Friday Tobias asks again and gets the key, although it lay in another drawer. He sits in the 7:52 train](./figures/slot.svg)
*Figure 3: Tobias knows the question. Where the key lies, only Anouk knows.*

Compare the third pictures. Before, Tobias knew *where the key lies*. Now he only knows *how to ask for it*. Anouk can sort as often as she likes, as long as she still answers this one question.

It costs something, too. Tobias has to ask, and Anouk has to answer. And if he needs something that isn't on the sign, he has to talk to her first.

<a id="id-03"></a>
## `ID-03` Mirela's Sunday Round
<!-- The Idea |  | Who sees to it that the doors stay shut, and what doors don't help against -->
A door that isn't locked is only a request. One evening Joost is in a hurry, Anouk isn't at home, and the drawer is only three steps away. Just this once. Two months later, everybody does it again.

So Mirela walks through the house every Sunday, with one question: does somebody have something from another room that they didn't get through the slot? On her first round she finds a lot. If she asked for everything to be put right the same day, they'd stop her rounds. So she hangs a list of the old things on the fridge. Old things may stay for now. *New* ones have to go back at once. That way the list can only get shorter.

![A house with four rooms and doors with slots between them. In the roof hangs one fuse box for all. Next to it is Mirela's list on the fridge: Joost's skis in Tobias' room are known, and there's nothing new](./figures/house.svg)
*Figure 4: The rooms are separate now. The front door, the roof and the fuse box still aren't.*

Look at the roof, too. There's still *one* fuse box. If Joost's old heater makes the fuse blow, all four sit in the dark, doors or no doors. And there's still one front door: if it's being painted, nobody gets out. Doors order who may touch what. They don't make four houses.

<a id="id-04"></a>
## `ID-04` Joost Moves across the Street
<!-- The Idea |  | Why moving out is easy after the doors, and what's lost all the same -->
One day Joost has had enough of the shared fuse box, and moves into a small house across the street.

In the first year that would have been a disaster: half of his things lay in other rooms, and half of what he used wasn't his. Now nobody has anything of his any more, and everybody is used to asking through the slot. Before he goes, they agree on one more thing: if he isn't at home, they leave him a slip of paper, and he sees to it later. After that, carrying his things over takes an afternoon. Getting that far took much longer.

![Joost lives in a small house across the street, with his own roof and his own fuse box. The others ask him the same question through a slot, but somebody has to cross the street and come back](./figures/move.svg)
*Figure 5: The questions stayed the same. The way got longer, and it can fail.*

Three things are different, though:

- Before, an answer took a moment. Now somebody has to cross the street and come back.
- Joost may not be at home. Inside the house he was always there when the others were.
- Before, they could settle things with one another at the kitchen table: "I give you this, you give me that, done." Now one half can be done while the other half still lies on the street.

Whoever has doors can move out. But they don't *have* to, and most of the time nobody should without a good reason. The other three stay, and they're fine.

<a id="id-05"></a>
## `ID-05` From House to Program
<!-- The Idea |  | The same house as the program of a web shop -->
A web shop is often one big program. One part of it counts what's on the shelf, one writes down orders, one packs parcels. In a young program there are no doors: every part takes what it needs from wherever it lies.

Then the people who look after the shelf change how they write down their numbers. They try out everything that belongs to them, and it works. An hour later, nobody can buy anything any more. The part for the orders had looked into their table directly, and there it now found socks.

![Nine things of the house and what each is in the program: the house is one program, a room is a module, the slot with its sign is the interface, Anouk's drawers are the tables of the stock, reaching into the drawer is reading those tables, Mirela's round is a check with every change, the fuse box is a crash that stops all, Joost's move is a module that becomes a service](./figures/mapping.svg)
*Figure 6: On the left what you've seen, on the right what engineers call it.*

A program with doors is called a **modular monolith**. "Monolith" means a single stone: it's still one piece. "Modular" means that there are rooms in it.

| Word | In the scene | In plain words |
|---|---|---|
| **Monolith** | the house | one program that does everything and is brought out in one piece |
| **Module** | a room | a part of the program with one job and its own data |
| **Interface** | the slot and the sign beside it | the few questions that a module answers to others |
| **Table** | a drawer | a place in the shop's database where one kind of thing is written down |
| **Dependency** | Tobias needs something from Anouk | one module can't work without another |
| **Border check** | Mirela's round | a small program that looks for modules that reach past an interface |
| **Release** | everybody goes out by the one front door | a new version of the whole program begins to work |
| **Service** | Joost's house across the street | a part that has become a program of its own |

**Where the picture stops being true.** Mirela needs an hour on Sunday, a border check needs seconds and runs with every single change. Asking Anouk takes Tobias a minute, and a program can ask through its slot millions of times a second. And the walls: a wall in a house is really there. In most programming languages nothing stands between the modules unless you set up a tool that says no.

**Where you've met it.** Any large office works like this: you don't take a form out of the drawer of the payroll department, you ask at the desk. And many online shops don't have a program of their own. They rent one, for example from the company Shopify. If you've bought something in such a shop, you've used one of the best-known modular monoliths. The people who build it chose the same picture as this page: they compared their program to a house without walls. [[4]](#r4)

**In one breath**: a modular monolith is one program with rooms in it, and each room is asked through a slot instead of being searched. So each team can change its own room without breaking the others, as long as a tool guards the doors. It's still one house: one release, one fuse box, and if a room really has to leave one day, it can.

How do you say "ask through the slot" in code, what does a guard look for, and how much waiting do the doors really save?

# Level 2: How it works
The web shop from the page [Monolith](../monolith/README.md) is called Maré, and it's invented. In 2021 it was one program written by 14 people. Now it's 2023, 26 people work on it, and its program has got doors. Tobias' part is the module `orders`, Anouk's is `stock`, and Joost's is `shipping`.

These words come up all the time from here on:

- A **process** is a program while it runs, with its own piece of memory. If it crashes, everything in it stops.
- A **database** keeps data in tables. **SQL** is the language in which a program asks it. One line of a table is a **row**. **PostgreSQL** is a widely used database.
- A **join** is one SQL question that reads two tables together.
- A **schema** is a folder for tables inside one database. The table `items` in the schema `stock` is called `stock.items`.
- A **transaction** bundles several changes, so that all of them count or none. The **commit** is the moment from which they count.
- An **import** is the line in which one file of code gets access to another.
- A **compiler** translates a program before it can run, and refuses if something in it doesn't fit. Java and Go have one that checks a lot, Python hardly checks anything in advance.
- The **pipeline** builds and tests the program after each change, and brings it to the servers. That last step is the **release**.
- **ms** is a millisecond, a thousandth of a second. **ns** is a nanosecond, a millionth of a millisecond.

![One program with the modules stock, orders and shipping, each with its slot. Orders calls take in stock and prepare in shipping. Below is one PostgreSQL with three schemas, and each module has an arrow only to its own](./figures/parts.svg)
*Figure 7: Two kinds of arrows are allowed: down to your own tables, and sideways to the slot of another module. An arrow from orders to the tables of stock isn't there.*

The way of order 6001, one key rack for 19.00:

1. The customer clicks "Buy". The bank has already set the 19.00 aside.
2. `orders` begins a transaction and calls `stock.take("key rack")`. How `stock` counts, `orders` doesn't know.
3. `stock` lowers the number in *its* table and says yes.
4. `orders` writes the order into *its* table.
5. `orders` calls `shipping.prepare(...)`, and `shipping` writes a parcel into *its* table.
6. One commit. Stock, order and parcel count together.

Three modules, three wardrobes, still one commit: that's what the whole style is about. The module `payments` writes one more row in the same transaction, which takes 0.5 ms. It's left out on this page, to keep the picture small.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| People | 26 engineers in 4 teams | set |
| Program | 1, with 9 modules: web, search, orders, shipping, payments, catalog, customers, stock, mail | set |
| Database | 1 PostgreSQL, with 9 schemas | set |
| Modules that use one another | 41 of 72 possible pairs before the doors, 13 after | set, listed in pairs.py |
| Order 6001 | one key rack, 5 on the shelf before | set |
| One SQL statement with its answer | 0.5 ms, and 5 ms more until a commit is safely on disk | set, as in Monolith |
| One call to another program over the network | 0.5 ms with its answer, 0.25 ms each way | set, as in Monolith |
| Changes | 1.5 per engineer and week, in 40 working hours | set, as in Monolith |
| One release | 30 min: build 4, tests 18, new version on 4 servers 8 | set, as in Monolith |
| Tests of one module | 18 / 9 = 2 min | calc, all modules alike |
| Bad releases | 1 in 20. It blocks the pipeline for 120 min more | set, as in Monolith |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The page [Microservices](../../distributed-styles/microservices/README.md) shows Maré some years later, with 40 people. The part that takes orders is called `checkout` there, and `orders` here, like its tables.

<a id="mb-06"></a>
## `MB-06` Public Module Interface
<!-- Borders in the Code | What others may see | What belongs on the sign at the door, and what must never stand there -->
The sign at Anouk's door names what you can ask for. In code, that's a small set of functions, and everything else is hidden:

```python
# shop/stock/__init__.py      the slot
def take(db, item, pieces=1):
    """True if the pieces are yours, False if there aren't enough."""

# shop/stock/inside.py        behind the door
def lower(db, item, pieces):
    db.execute("UPDATE stock.items SET pieces = pieces - ? ...")
```

A good slot answers a *question of the shop*, and gives nothing away about how it finds the answer:

| At the door | Good or bad | Why |
|---|---|---|
| `take(item, pieces)`, answers yes or no | good | `stock` can count pieces, shelves or whole warehouses behind it |
| `get_items_table()` | bad | it hands out the drawer. Every caller now depends on what's in it |
| `set_pieces(item, 4)` | bad | the caller does the arithmetic, so the rule "never below zero" lives in every caller |
| `take(..., from_shelf=3, skip_check=True)` | bad | the inside is leaking out through the parameters |

One question helps to decide: *if we changed the way we store this, would the caller have to change too?* If yes, it doesn't belong on the sign.

One leak stands in our own slot: the parameter `db`. The caller hands over its open transaction, so that both write in the same one. That's convenient, and it's the reason why this slot works only inside the house. `MD-10` comes back to it.

<a id="mb-07"></a>
## `MB-07` Direction & Circles
<!-- Borders in the Code |  | Why 41 arrows are harmless or deadly, depending on where they point -->
Doors alone aren't enough. If each of the four asks each other one all the time, nobody can change a question on their sign, because three others rely on it. What matters is *who depends on whom*, and that it goes in one direction.

![Two tables with nine modules each. A filled square means that the module of this row uses the module of this column. Before the doors, 41 of 72 squares are filled, on both sides of the diagonal. Afterwards 13 are filled, all to the right of the diagonal](./figures/matrix.svg)
*Figure 8: Read a row from left to right: whom does this module use? On the right, nothing is filled below the diagonal, so no arrow ever comes back. Counted by pairs.py, the arrows are set values.*

Nine modules can form 9 × 8 = 72 pairs. In the old program 41 of them are used (set: Maré is invented, and so are its arrows. What follows from them is computed). That alone would be a lot of work. Deadly are the **circles**: `orders` uses `stock`, `stock` uses `catalog`, `catalog` uses `orders`. Whoever changes one of them has to look at all three, and through the third at everything that hangs on it. In the old program all nine modules are part of one big circle, so every change concerns all nine.

```text
$ python3 pairs.py
before  41 of 72 pairs = 57 %, each knows 4.6 of the 8 others, 9 modules in cycles, a change concerns 9.0 of 9 modules
after   13 of 72 pairs = 18 %, each knows 1.4 of the 8 others, 0 modules in cycles, a change concerns 2.9 of 9 modules
```

After the cleanup, 13 arrows are left, and all of them point in the same direction. If `stock` changes, `orders` and `web` have to be tested with it, 3 of 9 with `stock` itself. `mail` is used by `shipping` and `payments`, those by `orders`, and that by `web`: 5 of 9. On average it's 2.9.

**How to turn an arrow around.** `web` should show it at once when something is sold out. So `stock` has to tell `web`. But `web` already uses `stock`, and an arrow back would close a circle. Then don't let `stock` call. Let it announce "sold out: key rack", without knowing who's listening, and `web` listens. The information flows from `stock` to `web`, but in the code only `web` knows `stock`. This is called **inversion of control**. It has a price: you no longer see in the code of `stock` what happens next.

Shopify learned the order of these two topics the hard way. They began with clean interfaces around each part, and only then looked at the arrows. In 2020 they wrote that "every component depended on over half of all the other components", and where the arrows had been ignored, an interface was often just one more layer on top of the old tangle. [[1]](#r1)

Sources: [[1]](#r1)

<a id="mb-08"></a>
## `MB-08` Border Checks & the Old List
<!-- Borders in the Code |  | Four ways to say no, and how to begin with 400 old crossings -->
In most languages, a module can import whatever it likes. So somebody has to do Mirela's round. There are four places for it, from soft to hard:

| Who says no | When you notice | What it doesn't see | For example |
|---|---|---|---|
| People, in the review | when somebody looks closely | what they overlook | "please go through the slot" |
| A check in the pipeline | minutes after the change | code that's put together only at run time | ready-made ones: Packwerk for programs in Ruby, Spring Modulith and ArchUnit for Java, import-linter for Python |
| The compiler | while you type | the tables in the database | `internal` folders in Go, `module-info.java` in Java |
| The database | when the statement runs, best in a test | calls between modules | a role for each module, which may see only its own schema |

The check in the pipeline is where nearly everybody starts, because it works with a program that's already full of crossings. That's Mirela's list on the fridge:

1. Write all crossings of today on a list, say 400 of them.
2. From now on, the check fails for each crossing that *isn't* on the list.
3. If somebody repairs an old one, its line has to go as well. Otherwise it could come back unnoticed.

GitLab gave the reason for this order in one sentence: they knew that new problems would come in faster than they could remove the old ones. [[7]](#r7) Without step 2, cleaning up is bailing out a boat with a hole in it.

**What the list isn't**: a plan. It says how many crossings there are, not which of them hurt. Start with those that close a circle, and with those into the module that changes most often.

Sources: [[5]](#r5)[[7]](#r7)[[15]](#r15)[[18]](#r18)

<a id="md-09"></a>
## `MD-09` One Owner per Table
<!-- Borders in the Data | Whose drawer is it | How a page shows orders and stock together without a join across the wall -->
Of all crossings, the one in SQL is the easiest to overlook. No import betrays it, just a name in a piece of text:

```sql
SELECT o.order_no, i.pieces
FROM orders.orders o JOIN stock.items i ON i.item = o.item;   -- two wardrobes, one question
```

It's quick, it's correct, and from now on `stock` can't rename `pieces` any more. So the rule is: **each table belongs to exactly one module, and only its code reads or writes it**. What do you do if a page needs both?

```mermaid
flowchart TB
  A["orders needs something<br/>that belongs to stock"] --> B{"How often, and<br/>how many rows?"}
  B -->|"a few, now"| C["Ask: call the slot<br/>with all items at once"]
  B -->|"all the time,<br/>may be seconds old"| D["Copy: stock announces changes,<br/>orders keeps its own copy"]
  B -->|"big reports<br/>over everything"| E["View: stock publishes<br/>a view with fixed columns"]
```
*Figure 9: Three ways past the join. All three have a slot, only its shape is different.*

| Way | Price | Fits |
|---|---|---|
| **Ask** | one more statement for each question | nearly always the first choice |
| **Copy** | the copy is behind, and it has to be repaired if a message gets lost | lists that are shown often, or a module that will move out |
| **View** (a stored SQL question that can be read like a table) | the view is a promise: its columns must stay, and both have to be in the same database | reports |

**The trap in "ask".** A page shows 50 orders. If it asks `stock.left(item)` once per order, that's 50 statements × 0.5 ms = 25 ms, where the join needed one. That doesn't speak for the join, but for a better question: `stock.left_of([50 items])` is one statement. Then it's 2 × 0.5 = 1 ms (calc). A question for a whole list belongs on nearly every sign.

**A foreign key across the wall** is a crossing too. That's a rule in the database such as "every order names an item that exists". It lets `orders` forbid something to `stock`: `IN-16` shows the error message.

<a id="md-10"></a>
## `MD-10` Together, or a Note
<!-- Borders in the Data |  | When two modules may share a transaction, and what replaces it -->
At the kitchen table, two people can settle something in one go. In one program with one database that's possible between modules too, and it's the biggest gift of the monolith: stock, order and parcel in one commit.

But each shared transaction ties two modules together. So ask for each pair: *would it be wrong if the second one came a second later?*

| Pair | A second later | So |
|---|---|---|
| order and stock | wrong: two customers could get the last key rack | one transaction |
| order and parcel | fine, nobody packs within a second | a note |
| order and thank-you mail | fine | a note |

That **note** is the slip of paper for Joost: a row in a table of `orders` itself, "prepare parcel for 6001". It's written in the *same* transaction as the order. A courier, a small loop in the program, picks up open notes, calls `shipping.prepare`, and crosses the note off afterwards. This pattern is called the [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).

**Why not simply announce it, without writing it down?** Many ready-made toolkits for web programs offer **events**. `orders` says "order placed", without knowing who listens. `shipping` has signed up as a listener, so its function is called after the commit. Between the commit and that call there's a gap. If the process dies there, the order counts, and nobody will ever pack it. Spring Modulith, such a toolkit for Java, says so in its own documentation: if a listener fails, the event is lost, unless there's a safety net. That's why it can write each event into a table as part of the original transaction. Two things to know about that: sending open events again after a restart has to be switched on, and it is a table of notes too, just written by the framework. [[16]](#r16)

**The other side has to live with doubles.** If the courier falls over after handing over a note but before crossing it off, it hands it over again. So `shipping` tells its database that no order number may occur twice in its table of parcels (a **unique key**). The second attempt then changes nothing.

Sources: [[16]](#r16)

<a id="te-11"></a>
## `TE-11` Limits of the Doors
<!-- Teams & Growth | One front door | How much sooner a change gets out, and what no door can cure -->
There's still one front door. Each change goes out with a release of the whole program. The sister page computed when that gets tight. Do modules help?

Yes, in one place: **the tests**. If only `stock` has changed, and the arrows are known, then only `stock`, `orders` and `web` have to be tested. That's 3 × 2 = 6 minutes instead of 18. Averaged over all nine modules it's 2.9 × 2 = 5.8 min, and the release takes 4 + 5.8 + 8 = 17.8 min instead of 30.

![Two curves. The wait of a finished change grows with the number of engineers, slowly at first and then steeply. With all tests it passes two hours at about 36 people, with the affected tests only at about 55. With 26 people it's 39 against 17 minutes](./figures/wait.svg)
*Figure 10: Doors push the wall to the right. They don't take it away. Computed by wait.py, with the set arrows of Figure 8.*

```text
$ python3 wait.py
a release takes 30 min with all tests, 17.8 min on average with the affected ones (14 to 22)
engineers   all tests   affected only
       14      13 min       7 min
       26      39 min      17 min
       40     248 min      39 min
       60    too many     217 min
       80    too many    too many
all tests: 67 changes a week fit, that's 44 engineers
affected only: 101 changes a week fit, that's 67 engineers
```

**The row for 26 people by hand, with all tests.** You need three numbers:

- *How often a change comes*: 26 × 1.5 = 39 in a week of 2,400 minutes, so 0.01625 a minute.
- *How busy the pipeline is*: a change holds it for 30 min, and one in 20 for 120 min more, 36 min on average. 0.01625 × 36 = 0.585, so 58.5 % of the time.
- *How uneven the times are*: the rare 150 minutes hurt more than their number suggests, because many wait behind them. So the times are squared before they're averaged: 0.95 × 30² + 0.05 × 150² = 1,980.

The wait is 0.01625 × 1,980 / (2 × (1 − 0.585)) = **39 min**. Look at the lower part: the closer the pipeline gets to "always busy", the closer it gets to zero, and the longer the wait. This is the Pollaczek-Khinchine formula, for one line, one place, and changes that come at random moments.

Leaving out tests is only safe if the check has really seen all arrows. A crossing in SQL that nobody noticed means: the test that would have failed doesn't run. So run all tests anyway, once each night.

[Monolith](../monolith/README.md) shows a cure that helps more, the **release train**: up to four waiting changes are tested together and go out in one release. That makes 184 changes a week instead of 67. Both can be combined.

**What doors don't change at all:**

- **A crash.** If `search` eats all the memory, the process dies, and `orders` with it. Only a second process helps.
- **Load.** The nine modules share the same computers and the same database. One slow report in `web` slows down `stock`.
- **The release.** A bad change in `mail` still stops the change in `payments` behind it.
- **One language, one version** of each library, for all.

<a id="te-12"></a>
## `TE-12` Choosing the Borders
<!-- Teams & Growth |  | Where to put the walls, who gets which room, and when to leave it all alone -->
Put a wall where things change for different reasons. If a change in the shop nearly always touches two modules at once, the wall between them stands in the wrong place, however clean its slot is.

You can measure this. Take the last 200 changes, and count how many modules each one touched. Shopify's team called it *change locality*, and wrote that the number of touched components should go down over time. At first they had only looked at separating parts, and in some cases they had "reinforced a broken state". [[1]](#r1)

| You have | Do | Because |
|---|---|---|
| up to about 10 people, a young product | one program. Folders by subject (`stock/`, `orders/`), no tools yet | you don't know the borders yet, and a wrong wall is more work than none |
| 10 people and more, "who changed my table?" | doors, a check in the pipeline, the old list | that's what this page is about |
| many teams, and finished changes wait for hours, with trains and quick tests in place | doors, and *one* module moves out | [Microservices](../../distributed-styles/microservices/README.md) has the bill |
| one part with really different needs: 12 GB of memory, or secrets that few may see | that part moves out, the rest stays | a door doesn't limit memory |

**When doors lose.** Every new field that has to go from the page through three slots into a table is changed in four places instead of one. In a program for five people that's friction without a gain. And a module that only passes on calls to another one isn't a module, but a corridor.

**Who gets which room**: one team owns each module, and its people have to approve each change to it ([Code Ownership](../../../engineering-craft/code-review/code-ownership/README.md)). A module with two owners has none.

**The room that swallows the house.** Nearly every program has a module called `common` or `shared`. It's the only one that everybody may use, so everything lands there that would be forbidden elsewhere, and one day it knows orders, prices and customers. Three rules keep it small: it may use no other module, it knows no word of the shop (a date is fine, an order isn't), and whoever puts something in needs two modules that use it today.

Sources: [[1]](#r1)

When Joost moved, one thing got lost: settling something at one table. What exactly gets lost, in which millisecond?

# Level 3: Under the hood
From here on it's about the real thing: what lies in which database at which millisecond, what a guard reads, and where it's blind.

| Measured with | Version |
|---|---|
| Computer | Apple M1 Max, macOS |
| Python, SQLite | the ones of this computer, nothing installed |
| Java | OpenJDK 26 |
| PostgreSQL | 17, fresh, with its default settings |

<a id="in-13"></a>
## `IN-13` Order 6001, Once at Home & Once across the Street
<!-- Under the Doors | One order, one commit or two | Which guarantee gets lost, and at which millisecond -->
At the kitchen table everything was settled in one go. Here is the same order twice: first with `shipping` as a module in the house, then as a service with a database of its own. The clock starts at `BEGIN`, when the bank has long said yes.

**At home:**

| Time | What happens | Who sees it |
|---:|---|---|
| 0.0 ms | `orders` opens the transaction | |
| 1.0 ms | `stock.take`: 5 becomes 4. The row is locked for everybody else | only this transaction |
| 1.5 ms | `orders` writes order 6001 | only this transaction |
| 2.0 ms | `shipping.prepare` writes the parcel | only this transaction |
| **7.5 ms** | `COMMIT` is on disk | everybody, all three at once |

If the program dies at any moment before the commit arrives at the database, the database takes everything back. Nobody has to write a line of code for it.

**Across the street**, with the same code: `orders` calls `shipping` in the middle of its transaction, as it always did, only over the network.

![Eight steps. orders opens a transaction, stock goes from 5 to 4, the order is written, the question crosses the street, shipping commits its own parcel at 8.25 ms, the answer comes back, the shop's program dies at 8.70 ms, and its database takes back stock and order while the parcel stays packed](./figures/crossing.svg)
*Figure 11: The last picture is the damage: a packed parcel for an order that doesn't exist. Times from order_times.py, set values.*

| Time | What happens | In the scene |
|---:|---|---|
| 0.00 ms | `orders` opens the transaction | Tobias begins to settle something |
| 1.00 ms | 5 becomes 4, the row is locked | Anouk holds the key in her hand and waits |
| 1.50 ms | the order is written, without `COMMIT` | |
| 1.75 ms | the question reaches `shipping` | somebody has crossed the street |
| **8.25 ms** | `shipping` has done its own `COMMIT`. **From here on, nobody can take the parcel back by a rollback** | Joost has packed |
| 8.50 ms | the answer is back | |
| **8.70 ms** | the shop's program dies before its `COMMIT` | the fuse blows |
| 9.00 ms | the shop's database takes back stock and order | in the house it's as if nothing had been, but across the street stands a parcel |

What's lost is lost at 8.25 ms: from then on there are two databases with two commits, and between them there's always a moment in which one is done and the other isn't. Turning the order around doesn't help. If the shop commits first and dies before the call, there's an order without a parcel.

**No crash is needed for this.** The more ordinary case is an answer that's lost on the way, or comes later than `orders` is willing to wait. Then `orders` doesn't know whether the parcel exists. If it rolls back, there may be a parcel without an order. If it commits, there may be an order without a parcel. Neither choice is right, and asking again is safe only if `shipping` recognizes the second question.

There's a second loss, which happens to *every* order:

![Three bars. In one house the stock row is locked for 6.5 ms. With a call across the street inside the transaction it's 13.0 ms. With a note it's 6.5 ms, and the parcel follows within a second](./figures/locked.svg)
*Figure 12: Whoever calls across the street inside a transaction makes Anouk stand there with the key. From order_times.py.*

The row of the key rack stays locked while the question is on its way. At most 1 / 0.0065 s = 153 orders a second for the same product become at most 1 / 0.013 s = 76 (calc). And that's with a healthy `shipping`. If it takes 2 seconds one day, each order locks its product for 2 seconds.

**The cure is the note of `MD-10`**, and it goes in *before* the move:

```mermaid
sequenceDiagram
  participant O as orders
  participant D as database
  participant C as courier
  participant S as shipping
  O->>D: stock 4, order<br/>and note 6001
  O->>D: COMMIT
  C->>D: which notes are open?
  D-->>C: 6001
  C->>S: prepare 6001
  Note over S: parcel 6001 written
  Note over C: dies before crossing off
  C->>D: started again:<br/>which are open?
  D-->>C: 6001
  C->>S: prepare 6001
  Note over S: 6001 is known,<br/>still one parcel
  S-->>C: done
  C->>D: cross off 6001
```
*Figure 13: With COMMIT, order and note are safe and the key rack is unlocked. Everything below may fail and be repeated until it's done.*

| Time | What happens |
|---:|---|
| 0.0 to 1.5 ms | `BEGIN`, stock, order, as before |
| 2.0 ms | `orders` writes the note "parcel for 6001" into its own table |
| 7.5 ms | one `COMMIT`: order *and* note count, or neither |
| at the latest 1,007.5 ms | the courier, who looks once a second, finds the note |
| 7.5 ms later | `shipping` has written the parcel, and its answer is back |
| 5.5 ms later | the note is crossed off |

If something dies now, a note is still open, and it's handed over again.

**More than one courier.** Maré runs its program on 4 servers, so four couriers read the same table. Without care all four carry the same note. PostgreSQL has a way of asking for this: `FOR UPDATE` locks the row that a courier takes, and `SKIP LOCKED` makes the others pass over it. [[21]](#r21)

```text
$ python3 couriers.py
SELECT order_no FROM notes WHERE NOT done ORDER BY order_no LIMIT 1 FOR UPDATE SKIP LOCKED;
courier 1 takes 6001 and is on its way
courier 2 takes 6002
courier 1 has died. The next one takes 6001
```

When courier 1 dies, its connection closes, its lock goes, and the next one finds 6001 again. Four things to know:

- **An open transaction.** Each courier holds one while it's on the way, so its call needs a short time limit.
- **A server that vanishes.** If the whole computer of courier 1 loses its power, nobody closes the connection. The lock stays until PostgreSQL notices. The setting `idle_in_transaction_session_timeout` ends such a session after a time that you choose. By default it's off. [[22]](#r22)
- **The order** of the notes is no longer kept.
- **Doubles.** If courier 1 died *after* handing over, `shipping` gets 6001 twice, so the unique key is still needed.

**What you give up**: for about a second there's an order without a parcel, and somebody who asks for it in that second gets "not yet". When a step in the middle can also say *no*, for example the bank, more is needed: [Sagas](../../../distributed-systems/transaction-protocols/sagas/README.md).

Sources: [[21]](#r21)[[22]](#r22)

<a id="in-14"></a>
## `IN-14` What to Hide, 1971
<!-- Under the Doors |  | Why rooms should be cut around decisions and not around work steps -->
What belongs behind one door together? David Parnas gave the answer in 1971, when data still came on punched cards. He took a small program that prints an index: read lines, shift each line around so that each word comes first once, sort, print. And he cut it into modules twice.

![A hall full of wooden boxes, stacked up to the height of a person as far as one can see. In the boxes are punched cards](./figures/card-storage.jpg)
*Figure 14: Stored record cards at the Federal Records Center in Alexandria, Virginia, November 1959. A program that knows everywhere in its code how a card is laid out can never read anything else. Photo: NARA, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:IBM_card_storage.NARA.jpg). Scaled down.*

The first cut follows the work: one module per step, reading, shifting, sorting, printing, and one that calls the others. The second cut gives each module one *decision* to hide, for example "how lines are stored". Then he asked which modules have to change if a decision changes:

| What changes | Cut by steps | Cut by decisions |
|---|---|---|
| the format of the input | 1 module | 1 module |
| not all lines are kept in memory | every module | 1 module |
| characters are packed differently | every module | 1 module |
| the shifted lines are stored, or only an index of them | 3 modules | 1 module |
| sorting everything at once, or only when it's asked for | sorting and printing | 1 module |

Both programs do the same thing. The advice he drew from it: begin with a list of the decisions that are difficult or likely to change, and give each to one module, which hides it from the others. [[11]](#r11)

At Maré that means: not `read-input`, `validate`, `save`, but `stock` ("how do we count what's there?") and `shipping` ("which carrier, which label?"). And for the slot it means: `take(item, pieces)` survives the change from one shelf to three warehouses. `UPDATE stock.items SET pieces = pieces - 1` in the code of `orders` doesn't.

Sources: [[11]](#r11)

<a id="in-15"></a>
## `IN-15` What a Guard Reads
<!-- Under the Doors |  | How a border check finds a crossing, and the five things it can't see -->
Mirela doesn't search in the text for the word "stock". That would also find comments and the shop's stockings. A border check reads code as Python itself does, as a **syntax tree**: each line taken apart into its pieces, each piece with its job.

![The line from shop.stock.inside import lower as a tree. The top is ImportFrom, below are module, names and level, and below module is shop.stock.inside, which is marked](./figures/tree.svg)
*Figure 15: For this line, two things are enough: which file am I in, and what stands under "module"? For `from ..stock import inside`, the guard also needs "names" and "level".*

For the line in the picture, in the file `shop/orders/__init__.py`, the check takes these steps:

1. The folder of the file says who's asking: `orders`.
2. `shop.stock.inside` is cut at the dots. The second part says who's being asked: `stock`.
3. May `orders` ask `stock`? The rules say yes.
4. Is there anything behind the module's name? Yes, `inside`. That's **past the slot**.

A second search goes through all pieces of text that begin like SQL, and looks for names such as `stock.items`. If the owner isn't the module of the file, it's a **foreign table**. A third search looks for `stock.inside` and `shop.stock.inside` in the code itself: whoever may import `stock` could otherwise go on from there to `inside`, without a second import. It makes no difference whether an import stands at the top of the file or inside a function, because the tree holds both. `BY-24` shows the whole check, in about 70 lines.

**What it can't see:**

| Blind spot | Example | Who sees it |
|---|---|---|
| a room under another name | `s = stock`, then `s.inside.lower(...)` | a compiler, or people in the review |
| tables without the name of their room, or with a name that's put together at run time | `SELECT pieces FROM items`, or `"SELECT ... FROM " + "st" + "ock.items"` | the database (`IN-17`) |
| things loaded by their name | `import_module("shop.stock.inside")`, `getattr(stock, "inside")` | a test of the module alone. In Java also the running program (`IN-17`) |
| agreements that stand nowhere | both know that status 3 means "paid" | people |
| the direction of data | `orders` stores a copy of an address and never updates it | people |

So "no crossings found" doesn't mean that a module could live alone. The proof is to run it alone: start `stock` with its own tables and nothing else, and run its tests. The case of Shopify shows how far apart these two are.

Sources: [[3]](#r3)

<a id="in-16"></a>
## `IN-16` Files of a Real Guard: Packwerk
<!-- Under the Doors |  | The rule, the alarm and the old list, as Shopify's tool writes them -->
Shopify's tool for Ruby is called Packwerk. It's open, and it works with three kinds of text. All three are worth reading, because every other guard has the same three.

**The rule.** A file `package.yml` makes a folder a package, and says whom it may ask:

```yaml
# components/shop_identity/package.yml
enforce_dependencies: true
dependencies:
  - components/platform
```

- `enforce_dependencies: true`: crossings are reported. `strict` goes further: then no new ones can be put on the old list either.
- `dependencies`: who's on the list may be used. Everybody else may not. This is `MAY_ASK` in our own check.

**The alarm.** The example from Packwerk's documentation:

```
/Users/JaneDoe/src/github.com/sample-project/billing/app/jobs/document_processing_job.rb:48:6
Dependency violation: ::Edi::Source belongs to 'edi', but 'billing' does not specify a dependency on 'edi'.
Are the constant and its references in the right packages?

Inference details: 'Edi::Source' refers to ::Edi::Source which seems to be defined in edi/app/models/edi/source.rb.
```

- `48:6` is line and column of the crossing.
- `::Edi::Source` is a class, and Ruby calls its name a constant. Ruby code usually has no import lines, so Packwerk has to find out from the *name* in which file the class is defined. That's the "inference" in the last line, and "seems to be" is meant honestly.
- The question in the third line is the best part. The documentation adds that the right answer is unlikely to be "one more dependency". Perhaps the class lies in the wrong room.

**The old list.** A command of Packwerk writes all crossings of today into the file `package_todo.yml`:

```yaml
components/merchant:
  "::Checkouts::Core::CheckoutId":
    violations:
    - dependency
    files:
    - components/merchant/app/public/merchant/generate_order.rb
```

It names the class and the *files*, but no line numbers. Those would change with every edit. There's a gap in that: whoever uses the same class once more in the same file isn't reported. [[20]](#r20)

**The accident that happens most often**: somebody gets the alarm, has the list written again, and the new crossing is an old one. The check is green, and the list grows. So each change to a `package_todo.yml` needs the approval of the team that owns the module, or `strict` for modules that are already clean.

Sources: [[5]](#r5)[[6]](#r6)[[20]](#r20)

<a id="in-17"></a>
## `IN-17` Compiler & Database as Walls
<!-- Under the Doors |  | Two walls that nobody can walk through by mistake, with their real error messages -->
**The compiler.** Since version 9, Java knows modules with a list of what's visible from outside. `module mare.stock { exports mare.stock; }` opens the package `mare.stock` and nothing else, so `mare.stock.inside` stays hidden. Here `orders` tries it four ways:

```text
$ python3 walls.py
--- through the slot
taken: true
--- past the slot
orders/mare/orders/Orders.java:2: error: package mare.stock.inside is not visible
import mare.stock.inside.Shelf;
                 ^
  (package mare.stock.inside is declared in module mare.stock, which does not export it)
1 error
--- past the slot, at run time
java.lang.IllegalAccessException: class mare.orders.Orders (in module mare.orders) cannot access class mare.stock.inside.Shelf (in module mare.stock) because module mare.stock does not export mare.stock.inside to module mare.orders
--- past the slot, on the class path
taken: true
```

- **Past the slot** doesn't get as far as a program. The compiler points at the line and says why: the package is there, but its module "does not export it".
- **At run time**, the third way asks Java for the class by its name, which a guard that reads imports doesn't see. The running program refuses that as well, and names both modules and the rule.
- **On the class path** the wall is gone. That's how Java programs were started before version 9, and many still are: with `-cp` instead of `-p` and `-m`. The list of `stock` is still in its folder, but nobody reads it, and the break-in succeeds. For such a program, use a check in the pipeline.

Go has a simpler wall, a folder with the name `internal`: what's in it can only be imported by code in the tree above it. [[18]](#r18) Python has nothing of the kind. A leading `_` in a name is only a request.

Neither knows anything about SQL. That needs another wall.

**The database.** Each module gets a role, the name under which statements run, and may see only its own schema. The program logs in once, as `mare`, and changes the role from module to module, within the same transaction:

```text
$ python3 grants.py
--- a role and a schema per module
CREATE ROLE stock; CREATE ROLE orders; CREATE ROLE shipping;
CREATE SCHEMA AUTHORIZATION stock; CREATE SCHEMA AUTHORIZATION orders; CREATE SCHEMA AUTHORIZATION shipping;
CREATE ROLE mare LOGIN;
GRANT stock, orders, shipping TO mare WITH INHERIT FALSE, SET TRUE;
--- one transaction, three roles
BEGIN;
SET LOCAL ROLE stock;
UPDATE stock.items SET pieces = pieces - 1 WHERE item = 'key rack' RETURNING pieces;
4
SET LOCAL ROLE orders;
INSERT INTO orders.orders VALUES (6001, 'key rack');
SET LOCAL ROLE shipping;
INSERT INTO shipping.parcels VALUES (6001, 'Mill Lane 4');
COMMIT;
--- shipping looks into the wardrobe of orders
SET ROLE shipping;
SELECT item, address FROM shipping.parcels JOIN orders.orders USING (order_no);
ERROR:  permission denied for schema orders at character 49
--- a foreign key is a way through the wall
SET ROLE stock; GRANT USAGE ON SCHEMA stock TO orders; GRANT REFERENCES ON stock.items TO orders;
SET ROLE orders; ALTER TABLE orders.orders ADD FOREIGN KEY (item) REFERENCES stock.items;
SET ROLE stock; DELETE FROM stock.items WHERE item = 'key rack';
ERROR:  update or delete on table "items" violates foreign key constraint "orders_item_fkey" on table "orders"
--- not a wall against somebody who wants to get through
SET ROLE shipping;
SELECT current_user;
shipping
RESET ROLE; SET ROLE orders;
SELECT count(*) FROM orders.orders;
1
```

Four things stand in this output:

1. **`INHERIT FALSE`** is the line that everything depends on. A new membership takes the setting of the member, and a role normally inherits. [[13]](#r13) Then `mare` could read every table without changing its role, and a forgotten `SET ROLE` would go unnoticed. With `FALSE`, it ends in an error.
2. **One transaction, three roles.** The kitchen table stays: `SET LOCAL ROLE` holds until the end of the transaction, and the commit covers all three schemas. The `4` is the answer to `RETURNING pieces`.
3. **The foreign key** is a crossing that the owner of the tables allowed himself. `stock` can't delete its own row any more, because `orders` says no. That may be wanted. But it has to be on the list of what must go before one of the two moves out.
4. **It's a wall against mistakes, not against attackers.** Whoever can send any SQL he likes can also send `RESET ROLE`. For a part that has to be protected from the others, it takes a login of its own, in a process of its own.

`SET LOCAL ROLE` costs a statement for each change of the module. At 0.5 ms each, the three in this order add 1.5 ms, unless you send them together with the next statement (calc). So many teams switch this wall on only in their tests. It finds the same mistakes there, as long as a test runs that statement.

Sources: [[13]](#r13)[[14]](#r14)[[17]](#r17)[[18]](#r18)

<a id="in-18"></a>
## `IN-18` Price of a Question
<!-- Under the Doors |  | What the slot costs, and what the street costs, measured -->
"All these detours make the program slow" is said against slots. How slow? The same question, "how many key racks are left?", asked in four ways:

```text
$ python3 call_cost.py
directly                                    53 ns
through the slot                            76 ns
slot that checks its input                 104 ns
another process, HTTP, same machine     93,582 ns
the slot adds 24 ns, the street is 1,224 times as long as the slot
```

![Dots on a scale in which each line is ten times the one before. A direct call, a call through the slot and a slot that checks its input lie close together, far to the left. The call to another process on the same machine and the one to another computer lie far to the right](./figures/price.svg)
*Figure 16: The step from the first to the third dot is the price of the doors. The step to the fourth is the price of the street. Measured by call_cost.py on an Apple M1 Max with Python. The last dot is the set value of the reference shop.*

- **The slot** adds some tens of nanoseconds, one more function call in Python, a slow language. The exact number changes with the computer and the version, so only its size counts. A hundred slots at 100 ns are 0.01 ms, and the order takes 7.5 ms in the database (calc). In a compiled language a call takes about 2 ns, the value in [Monolith](../monolith/README.md), and the compiler often removes it altogether.
- **Another process on the same computer** takes roughly a thousand times as long as the slot. Nothing there crosses a cable. It's the packing and unpacking of the question, and the way through the operating system twice.
- **Another computer** adds the way there and back. The 0.5 ms are set, not measured: some thousands of times as long as the slot in Python, and 250,000 times as long as a compiled call of 2 ns.

So the speed of the program is no reason against doors. The price of doors is paid by people: writing the slot, and agreeing on it.

<a id="in-19"></a>
## `IN-19` Moving Out Step by Step
<!-- Under the Doors |  | Six steps in which shipping leaves, and after each of them the shop works -->
Joost needed an afternoon because everything was prepared. This is the preparation, in an order in which you can stop after any step:

```mermaid
flowchart TB
  A["1 Nobody past the slot,<br/>into or out of shipping"] --> B["2 Notes instead of<br/>shared transactions"]
  B --> C["3 Foreign keys<br/>across the wall are gone"]
  C --> D["4 Own database,<br/>still the same program"]
  D --> E["5 Own process,<br/>the courier gets an address"]
  E --> F["6 Own pipeline,<br/>own people on call"]
```
*Figure 17: Steps 1 to 4 happen inside the house. The street between the two modules appears only in step 5.*

| Step | What you do | How you know that it's done |
|---|---|---|
| 1 | repair every import past a slot and every foreign table, in both directions | the check passes, and `shipping` runs its tests alone |
| 2 | each call that was inside a foreign transaction becomes a note. Then take away `orders → shipping` in the rules | the check still passes. Kill the courier in the middle: no parcel is missing, none comes twice |
| 3 | drop foreign keys. If something has to be deleted on both sides, that's a note as well | no `REFERENCES` from one schema into the other |
| 4 | give the module its own connection, first to the same server. Copy the tables to the new one, and let the copy follow every change (**replication**). Then stop writing, wait until the copy has caught up, switch | both sides have the same rows. Nobody reads the old schema any more, and there's a tested way back |
| 5 | start the same code as a program of its own. The courier gets its address, a time limit, and may try again | turn `shipping` off for an hour: orders still come in, and the notes wait |
| 6 | its own releases. From now on an old `orders` can meet a new `shipping`, so changes to the slot go in two steps ([Expand & Contract](../../system-evolution/expand-contract/README.md)) | one team can bring out `shipping` on a Tuesday without asking anybody |

**Which step takes long?** Not the one with the network. At GitLab, whose story follows, changing the code took almost a year. The copy of the data was running beforehand, and the switch took 93 minutes. [[7]](#r7)[[8]](#r8)

**What comes on top afterwards**: on the page Microservices each service needs 4 hours of care a week. And the page "My orders", which shows the state of the parcel, now needs an answer from across the street, or a copy.

**If you stop after step 3**, you have a module that could leave on short notice, and pay nothing for it. For most modules that's the best place to stop.

Sources: [[7]](#r7)[[8]](#r8)

<a id="rc-20"></a>
## `RC-20` Shopify, 2017 to 2024
<!-- Real Cases | What it cost others | Seven years of doors in a huge Ruby program, and what its builders say today -->
**What people saw.** Shopify's shop system is one program in Ruby on Rails, a widely used framework. In 2016 it had become hard to change. Harmless-looking edits could set off whole chains of failing tests in places that had nothing to do with them. Their own illustration: if the code for shipping rates calls the code for tax rates, a change in the taxes can change the price of a parcel, and it isn't obvious why. [[2]](#r2)

| When | What happened |
|---|---|
| 2016 | the program has outgrown its form. A survey among the developers names the worst places |
| early 2017 | a small team starts. Around 6,000 classes are sorted by hand in a spreadsheet, and one single large change, written by scripts, moves the files from folders by technique into folders by subject |
| 2019 | the first report. Each part is to have an interface and own its data. A tool called Wedge records calls during the tests and shows the crossings |
| September 2020 | 2.8 million lines of Ruby, hundreds of developers. The second report: the arrows had been neglected. Packwerk is published |
| later, version 3.0 | Packwerk loses its check for private classes |
| January 2024 | the team that built Packwerk looks back |

**What happened inside.** Sorting the files showed where the rooms are, but it didn't build walls. The team first pushed for clean interfaces. When they drew the dependencies, each component depended on more than half of the others, with many circles. Their conclusion in 2020: where the graph had been ignored, an interface was often only one more layer, and the bad design behind it was now spread over more files. [[1]](#r1)

**What they took back.** Packwerk could check two things: "may you depend on this package at all?" and "is this class public?" The second is easier to understand, so everybody used it. But people then polished their public classes instead of asking whether the dependency should exist. That check was removed in version 3.0, and in 2024 they wrote that the debt it had left was "still a long way from being paid off". [[3]](#r3)

**What zero crossings are worth.** The team cut a new, small package out of the lowest layer of the graph, and worked until Packwerk reported nothing any more. Then they started it alone, and it didn't run: some code was loaded in ways that Packwerk doesn't track, and setup files knew other parts. After that was repaired, its tests brought up still more. For this one package, with no dependencies at all, it took "many months of hard work". [[3]](#r3)

**What was changed.** They now rely more on running code than on sorted code: a step in the pipeline starts that package's tests in isolation. They have talked about removing Packwerk, but credit it with keeping new dependencies out of the bottom layer. [[3]](#r3)

**What they still have**: one program. None of the reports takes back the decision against a move to microservices.

In the language of the house: they hung beautiful signs on every door, then noticed that everybody was still visiting everybody, and in the end tried to live in one room for a week with the door locked. Only then did they see what was missing.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)

<a id="rc-21"></a>
## `RC-21` GitLab's Second Wardrobe, 2021 to 2022
<!-- Real Cases |  | Why a year of work stood before a switch that took 93 minutes -->
**What people saw.** GitLab.com kept everything in one PostgreSQL: projects, users, and the data of the automatic builds that run after each change (CI, for continuous integration). One server with 96 virtual processors took all writes. It was close to its limits, and the big database was a common source of incidents. The tables for CI made up 49 % of the writes and 36 % of the size. [[7]](#r7)

**The plan**: the same program, but two databases, one for CI and one for the rest. On paper, that's step 4 of `IN-19`.

**What happened inside.** The code relied on all tables being in one place: joins, transactions and foreign keys crossed the line between CI and the rest. Changing this took almost a year, while many other engineers went on writing new code. So they built guards. One read the SQL queries and raised an error if a query touched both sides. One did the same for transactions. Old places went on a list, new ones failed in the pipeline. [[7]](#r7) How they chose the cut, and what took the place of each join and foreign key, stands in [Service Decomposition](../../microservice-patterns/service-decomposition/README.md).

**The move.** What was left after that was the switch:

| Step | What happened |
|---|---|
| Long before | a second group of servers holds a copy of the whole database, and follows the first one |
| Rehearsals | on a test system, seven times with the way back and once without |
| Announced | GitLab.com will be offline for up to two hours, on 2 July 2022 [[10]](#r10) |
| The switch | stop all writes, let the copy catch up, allow it to take writes itself, test, open again |
| Result | 93 minutes, with small delays from surprises that no rehearsal had shown [[8]](#r8) |

**One of these surprises.** To stop the writes, they had to put a small guard on each table, and for that PostgreSQL needs a lock. On one of their largest CI tables an automatic cleaning job (autovacuum) happened to be running, and as long as it runs, the lock isn't granted. They switched the cleaning off for these tables and ended the job by hand. [[9]](#r9)

**The rule**: the check for tables belongs at the beginning, `MB-08` and `MD-09`. The move itself is the short part.

In the language of the house: a copy of the wardrobe already stood across the street. From "everybody hands off" to "use the new one" it took one and a half hours. Finding out whose socks were in it took almost a year.

Sources: [[7]](#r7)[[8]](#r8)[[9]](#r9)[[10]](#r10)

<a id="rc-22"></a>
## `RC-22` Istio Moves Back In, 2020
<!-- Real Cases |  | Four services that were one house all along -->
**What people saw.** Istio is a system that steers the network traffic between the services of a company. Its control part was itself built as services: Pilot for finding addresses, Galley for configuration, Citadel for certificates, and others. Whoever wanted to run Istio had to install all of them, connect them and upgrade them in the right order. [[12]](#r12)

**What happened inside.** In March 2020 the team compared the reasons for services with their own case, one after the other:

| A reason for services | At Istio |
|---|---|
| different languages | all of these parts are written in Go |
| different teams run them | in nearly every company, one team or one person installs them all |
| separate releases | they were always released together, and other combinations were never tested |
| separate growth | the costs come from one single feature |
| separate secrets | several of the parts had almost the same rights, so breaking into one was almost as bad as into another |

**What was changed.** With version 1.5 the parts moved into one program, `istiod`. The report calls it "just a packaging and optimization change": the same code, and the same agreements between the parts as before.

![On the left four servers: Pilot, Galley, Citadel and the sidecar injector. On the right one program istiod with the same four parts inside](./figures/istiod.svg)
*Figure 18: The rooms stayed, the streets between them are gone. After the report of March 2020.*

**What it brought**, in the words of the report: fewer settings, faster start because nobody waits for anybody, and less memory because the parts can share their caches. It gives no numbers for that. [[12]](#r12)

**The rule**: a border in the code doesn't need a street. The row "separate releases" alone would have decided it: whoever always releases together has one house, only with streets in it. That's called a [Distributed Monolith](../../microservice-patterns/distributed-monolith/README.md).

In the language of the house: four people lived in four houses, had one key ring for all of them, and always moved on the same day.

Sources: [[12]](#r12)

# Build your own
A shop with three rooms, a guard who walks through it, and a move across the street. Only Python 3.9 or later, nothing to install.

<a id="by-23"></a>
## `BY-23` House with Three Rooms
<!-- Build Your Own | Five steps | Three modules, one transaction, and nothing left behind after a crash -->
Make a folder `build` and in it this tree. `__init__.py` is always the slot, `inside.py` is behind the door. Run all programs from the folder `build`:

```
build/
  shop/
    __init__.py            the house: opens the database
    stock/     __init__.py  inside.py
    orders/    __init__.py  inside.py
    shipping/  __init__.py  inside.py
  step1.py
```

**Step 1: the house.** SQLite is a small database that comes with Python and keeps everything in files. Each room gets a wardrobe of its own, that is a file of its own. `ATTACH` opens such a file in addition, under the name of the room, so the tables are called `stock.items` and `orders.orders`, as with schemas in PostgreSQL. `isolation_level=None` tells Python not to begin transactions by itself: we write `BEGIN`. This is `shop/__init__.py`:

```python
"""The house: one program, one front door. Each room keeps its tables in a file of its own."""
import os, sqlite3


def open_house(folder, rooms=("stock", "orders", "shipping")):
    from importlib import import_module
    db = sqlite3.connect(os.path.join(folder, "house.db"), isolation_level=None)
    for room in rooms:
        db.execute(f"ATTACH ? AS {room}", (os.path.join(folder, room + ".db"),))
        import_module("shop." + room).build(db)
    return db
```

Two of the rooms. First `shop/stock/__init__.py`, the slot, and `shop/stock/inside.py`:

```python
"""The slot of the stock. Whoever wants something from this room asks here."""
from shop.stock import inside


def build(db):
    inside.build(db)

def take(db, item, pieces=1):
    """True if the pieces are yours, False if there aren't enough."""
    return inside.lower(db, item, pieces)

def left(db, item):
    return inside.count(db, item)
```

```python
"""Behind the door. Only shop.stock may import this file or name these tables."""

def build(db):
    db.execute("CREATE TABLE IF NOT EXISTS stock.items (item TEXT PRIMARY KEY, pieces INT CHECK (pieces >= 0))")
    db.execute("INSERT OR IGNORE INTO stock.items VALUES ('key rack', 5)")

def lower(db, item, pieces):
    done = db.execute("UPDATE stock.items SET pieces = pieces - ? WHERE item = ? AND pieces >= ?", (pieces, item, pieces))
    return done.rowcount == 1

def count(db, item):
    return db.execute("SELECT pieces FROM stock.items WHERE item = ?", (item,)).fetchone()[0]
```

`shipping` is built the same way. Look at `ON CONFLICT ... DO NOTHING`: that's the promise that asking twice packs one parcel.

```python
"""The slot of shipping."""
from shop.shipping import inside


def build(db):
    inside.build(db)

def prepare(db, order, address):
    """Packs one parcel for this order. Asking twice is allowed and packs one."""
    inside.pack(db, order, address)

def parcels(db):
    return inside.count(db)
```

```python
"""Behind the door. Only shop.shipping may import this file or name these tables."""

def build(db):
    db.execute("CREATE TABLE IF NOT EXISTS shipping.parcels (order_no INT PRIMARY KEY, address TEXT NOT NULL)")

def pack(db, order, address):
    db.execute("INSERT INTO shipping.parcels VALUES (?, ?) ON CONFLICT (order_no) DO NOTHING", (order, address))

def count(db):
    return db.execute("SELECT count(*) FROM shipping.parcels").fetchone()[0]
```

`orders` is the only room that asks others. Again slot and inside, for now without the parts for step 4:

```python
"""The slot of the orders. This room may ask two others: stock and shipping."""
from shop import shipping, stock
from shop.orders import inside


def build(db):
    inside.build(db)

def count(db):
    return inside.count(db)

def place(db, order, item, address):
    with db:                                    # leaves with COMMIT, or with ROLLBACK after an error
        db.execute("BEGIN")
        if not stock.take(db, item):
            return "sold out"
        inside.write(db, order, item)
        shipping.prepare(db, order, address)
    return "thank you"
```

```python
"""Behind the door. Only shop.orders may import this file or name these tables."""

def build(db):
    db.execute("CREATE TABLE IF NOT EXISTS orders.orders (order_no INT PRIMARY KEY, item TEXT)")
    db.execute("CREATE TABLE IF NOT EXISTS orders.notes (order_no INT PRIMARY KEY, address TEXT, done INT DEFAULT 0)")

def write(db, order, item):
    db.execute("INSERT INTO orders.orders VALUES (?, ?)", (order, item))

def count(db):
    return db.execute("SELECT count(*) FROM orders.orders").fetchone()[0]
```

And `step1.py`, which tries it out:

```python
# Step 1: three rooms, one transaction. Run: python3 step1.py [crash]
import os, subprocess, sys, tempfile
from shop import open_house, orders, shipping, stock

def show(db):
    print(f"   stock {stock.left(db, 'key rack')}   orders {orders.count(db)}   parcels {shipping.parcels(db)}")

if __name__ == "__main__":
    if sys.argv[1:2] == ["child"]:                       # this process dies in the middle of the order
        shipping.prepare = lambda *any: os._exit(1)
        orders.place(open_house(sys.argv[2]), 6001, "key rack", "Mill Lane 4")
    with tempfile.TemporaryDirectory() as folder:
        db = open_house(folder)
        print("before"); show(db)
        if sys.argv[1:] == ["crash"]:
            db.close()
            subprocess.run([sys.executable, __file__, "child", folder])
            db = open_house(folder)
            print("the program died between the order and the parcel. Started again:")
        else:
            print("order 6001:", orders.place(db, 6001, "key rack", "Mill Lane 4"))
        show(db)
        db.close()
```

```text
$ python3 step1.py
before
   stock 5   orders 0   parcels 0
order 6001: thank you
   stock 4   orders 1   parcels 1
```

```text
$ python3 step1.py crash
before
   stock 5   orders 0   parcels 0
the program died between the order and the parcel. Started again:
   stock 5   orders 0   parcels 0
```

In the second run the process kills itself after the stock and the order are written, and before the parcel is. Nothing is left of it. SQLite promises this across several attached files too, even if the whole computer fails in the middle of a commit. There are two conditions: the main database, here `house.db`, is a real file, and SQLite isn't set to its other way of writing its log, called WAL. We've changed neither. [[19]](#r19)

Sources: [[19]](#r19)

<a id="by-24"></a>
## `BY-24` Guard, Break-In & Move
<!-- Build Your Own |  | A check that finds four crossings, and shipping in a program of its own -->
**Step 2: the guard**, `check.py`. This is Mirela. `MAY_ASK` is the note on her door: who may ask whom.

```python
# Step 2: the Sunday round. Looks for crossed borders in all files of a shop. Run: python3 check.py [folder]
import ast, os, re, sys

MAY_ASK = {"orders": {"stock", "shipping"}, "stock": set(), "shipping": set()}
SQL = re.compile(r"\s*(SELECT|INSERT|UPDATE|DELETE|REPLACE|CREATE|ALTER|DROP|WITH)\b", re.I)
TABLE = re.compile(r'\b(' + "|".join(MAY_ASK) + r')"?\."?(\w+|\?)', re.I)          # also "stock".items and STOCK.ITEMS

def imports(tree, package):
    """(line, full name) of everything that this file imports"""
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for name in node.names:
                yield node.lineno, name.name
        elif isinstance(node, ast.ImportFrom):
            home = package[:len(package) - node.level + 1] if node.level else []     # from . import x
            start = ".".join(home + ([node.module] if node.module else []))
            for name in node.names:
                yield node.lineno, start + "." + name.name

def past_the_slot(tree, rooms):
    """(line, room) wherever code writes stock.inside instead of a function of the slot"""
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and node.attr == "inside":
            room = getattr(node.value, "attr", getattr(node.value, "id", None))      # shop.stock.inside or stock.inside
            if room in rooms:
                yield node.lineno, room

def texts(tree):
    """(line, text) of each piece of text. In f"SELECT {x} FROM y" a ? stands for {x}"""
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            yield node.lineno, node.value
        elif isinstance(node, ast.JoinedStr):
            yield node.lineno, "".join(str(part.value) if isinstance(part, ast.Constant) else "?" for part in node.values)

def crossings(root, may_ask=MAY_ASK):
    """(file, line, kind, from, to, what) for each crossed border"""
    found = []
    for folder, _, files in os.walk(os.path.join(root, "shop")):
        for file in sorted(f for f in files if f.endswith(".py")):
            path = os.path.relpath(os.path.join(folder, file), root)
            package = path.split(os.sep)[:-1]
            if len(package) < 2:
                continue                                                             # the house itself belongs to no room
            me = package[1]
            with open(os.path.join(root, path), encoding="utf-8") as text:
                tree = ast.parse(text.read())
            for line, name in imports(tree, package):
                part = name.split(".")
                if part[0] != "shop" or len(part) < 2 or part[1] == me or part[1] not in may_ask:
                    continue
                if part[1] not in may_ask[me]:
                    found.append((path, line, "not allowed", me, part[1], name))
                if part[2:3] == ["inside"]:
                    found.append((path, line, "past the slot", me, part[1], name))
            for line, room in past_the_slot(tree, set(may_ask) - {me}):
                found.append((path, line, "past the slot", me, room, room + ".inside"))
            for line, text in texts(tree):
                if SQL.match(text):
                    for owner, table in TABLE.findall(text):
                        if owner.lower() != me:
                            found.append((path, line, "foreign table", me, owner.lower(), f"{owner}.{table}"))
    return sorted(set(found))

def report(found):
    for path, line, kind, me, other, what in found:
        print(f"{path}:{line}: {kind}: {me} touches {what}, which belongs to {other}")
    print(f"{len(found)} crossed border{'s' if len(found) > 1 else ''}" if found else "All rooms clean.")
    return 1 if found else 0

if __name__ == "__main__":
    sys.exit(report(crossings(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))))
```

```text
$ python3 check.py
All rooms clean.
```

`imports` yields what a file imports, `past_the_slot` finds `stock.inside` in the code, and `texts` puts pieces of SQL together. `crossings` compares all that with the rules, and `report` ends with 1 if there's something, so that a pipeline stops.

**Step 3: break it.** `break_it.py` copies the shop into a temporary folder, crosses borders there, and sees what happens. First Tobias opens the drawer himself: `orders` reads `stock.items` directly. Then Anouk sorts: `stock` gives its column `pieces` a new name.

```python
# Step 3: cross the borders, in a copy of the shop. Run: python3 break_it.py [drawer | slot | round]
import os, shutil, subprocess, sys, tempfile
import check

HERE = os.path.dirname(os.path.abspath(__file__))
WAY = sys.argv[1] if len(sys.argv) > 1 else "drawer"

def change(copy, file, old, new):
    path = os.path.join(copy, "shop", file)
    with open(path) as f:
        text = f.read()
    assert old in text, (file, old)
    with open(path, "w") as f:
        f.write(text.replace(old, new))

ORDER = """import tempfile
from shop import open_house, orders
with tempfile.TemporaryDirectory() as folder:
    db = open_house(folder)
    try:
        print("order 6001:", orders.place(db, 6001, "key rack", "Mill Lane 4"))
    except Exception as error:
        print("order 6001:", type(error).__name__ + ":", error)
    db.close()
"""

with tempfile.TemporaryDirectory() as copy:
    shutil.copytree(os.path.join(HERE, "shop"), os.path.join(copy, "shop"), ignore=shutil.ignore_patterns("__pycache__"))
    if WAY in ("drawer", "round"):               # Tobias opens Anouk's drawer himself
        change(copy, "orders/__init__.py", "if not stock.take(db, item):",
               "if inside.pieces_left(db, item) < 1 or not stock.take(db, item):")
        change(copy, "orders/inside.py", "def count(db):", 'def pieces_left(db, item):\n    return db.execute("SELECT pieces FROM stock.items WHERE item = ?", (item,)).fetchone()[0]\n\ndef count(db):')
    if WAY == "round":                           # and three more ways to cross a border
        change(copy, "orders/__init__.py", "def count(db):", "def quick(db, item):\n    return stock.inside.count(db, item)\n\ndef count(db):")
        change(copy, "shipping/inside.py", "def count(db):", 'def label(db, order):\n    return db.execute("SELECT item, address FROM shipping.parcels JOIN orders.orders USING (order_no) WHERE order_no = ?", (order,)).fetchone()\n\ndef count(db):')
        change(copy, "shipping/__init__.py", "from shop.shipping import inside", "from shop.shipping import inside\nfrom shop.stock.inside import count as pieces_left")
        print("the guard ends with", check.report(check.crossings(copy)))
        sys.exit()
    change(copy, "stock/inside.py", "pieces", "on_shelf")   # Anouk sorts: another name for her column
    print("stock has renamed its column, in its own room only", flush=True)
    subprocess.run([sys.executable, "-c", ORDER], cwd=copy)
```

```text
$ python3 break_it.py drawer
stock has renamed its column, in its own room only
order 6001: OperationalError: no such column: pieces
```

That's Friday, 7:40. `stock` changed only its own room, and the error appears in `orders`. Now the same renaming, but `orders` asks through the slot:

```text
$ python3 break_it.py slot
stock has renamed its column, in its own room only
order 6001: thank you
```

And what does the guard say to four crossings at once?

```text
$ python3 break_it.py round
shop/orders/__init__.py:10: past the slot: orders touches stock.inside, which belongs to stock
shop/orders/inside.py:11: foreign table: orders touches stock.items, which belongs to stock
shop/shipping/__init__.py:3: not allowed: shipping touches shop.stock.inside.count, which belongs to stock
shop/shipping/__init__.py:3: past the slot: shipping touches shop.stock.inside.count, which belongs to stock
shop/shipping/inside.py:10: foreign table: shipping touches orders.orders, which belongs to orders
5 crossed borders
the guard ends with 1
```

Five lines for four crossings, because the import in `shipping` breaks two rules: it may not ask `stock` at all, and it went past the slot. In the first line, `orders` never imported `inside`. It came in through `stock`, which it may use. The join in the last line is found only by the search in the SQL.

**Step 4: a note instead of a call.** `orders` gets three more functions at the end of its slot, and three at the end of its inside. The old `place` stays for now, so that step 1 still runs:

```python
# Step 4: from here on, orders no longer needs shipping
def place_with_note(db, order, item, address):
    with db:
        db.execute("BEGIN")
        if not stock.take(db, item):
            return "sold out"
        inside.write(db, order, item)
        inside.leave_note(db, order, address)   # the same transaction as the order
    return "thank you"

def open_notes(db):
    return inside.open_notes(db)

def note_done(db, order):
    inside.note_done(db, order)
```

```python
# Step 4: notes for shipping
def leave_note(db, order, address):
    db.execute("INSERT INTO orders.notes (order_no, address) VALUES (?, ?)", (order, address))

def open_notes(db):
    return db.execute("SELECT order_no, address FROM orders.notes WHERE done = 0 ORDER BY order_no").fetchall()

def note_done(db, order):
    db.execute("UPDATE orders.notes SET done = 1 WHERE order_no = ?", (order,))
```

The courier belongs to no room. It gets a function `send`, and doesn't know where that leads. This is `step4.py`:

```python
# Step 4: a note instead of a call. Run: python3 step4.py
import tempfile
from shop import open_house, orders, shipping
from step1 import show

def deliver(db, send):
    """The courier: hands over each open note, and crosses it off only after that."""
    for order, address in orders.open_notes(db):
        send(order, address)
        orders.note_done(db, order)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        db = open_house(folder)
        print("order 6001:", orders.place_with_note(db, 6001, "key rack", "Mill Lane 4"))
        show(db)

        def dies(order, address):
            shipping.prepare(db, order, address)
            raise KeyboardInterrupt                # handed over, but not crossed off
        try:
            deliver(db, dies)
        except KeyboardInterrupt:
            print("the courier fell over after handing over. Notes still open:", len(orders.open_notes(db)))
        deliver(db, lambda order, address: shipping.prepare(db, order, address))
        print("the courier went again. Notes still open:", len(orders.open_notes(db)))
        show(db)
        db.close()
```

```text
$ python3 step4.py
order 6001: thank you
   stock 4   orders 1   parcels 0
the courier fell over after handing over. Notes still open: 1
the courier went again. Notes still open: 0
   stock 4   orders 1   parcels 1
```

The courier falls over at the worst moment, after handing over and before crossing off. The note is handed over twice, and there's still one parcel.

**Step 5: across the street.** The room `shop/shipping` isn't touched. It gets a front door of its own, `shipping_house.py`, in the folder `build` next to the others:

```python
# Step 5a: the house across the street. The room shop/shipping moves in as it is. Started by step5.py with a folder.
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from shop import open_house, shipping

class Slot(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            note = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            shipping.prepare(db, int(note["order"]), str(note["address"]))
            self.answer(201, {"parcels": shipping.parcels(db)})
        except (KeyError, TypeError, ValueError):
            self.answer(400, {"error": "a note needs an order and an address"})

    def answer(self, code, body):
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *any):
        pass

if __name__ == "__main__":
    db = open_house(sys.argv[1], rooms=["shipping"])       # takes only its own wardrobe along
    house = HTTPServer(("127.0.0.1", int(sys.argv[2])), Slot)
    print(house.server_port, flush=True)
    house.serve_forever()
```

In the shop, the courier gets an address instead of a function. `place_with_note` doesn't notice anything. This is `step5.py`, which also starts and stops the other house:

```python
# Step 5b: shipping lives across the street. Run: python3 step5.py
import json, os, subprocess, sys, tempfile, urllib.error, urllib.request
from shop import open_house, orders, stock
from step4 import deliver

def over_the_street(address_of_house):
    def send(order, address):
        body = json.dumps({"order": order, "address": address}).encode()
        call = urllib.request.Request(address_of_house, body, {"Content-Type": "application/json"})
        with urllib.request.urlopen(call, timeout=2) as answer:
            print(f"   note {order} handed over: {answer.status} {answer.read().decode()}")
    return send

def open_shipping(folder, port=0):
    house = subprocess.Popen([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "shipping_house.py"), folder, str(port)],
                             stdout=subprocess.PIPE, text=True)
    return house, int(house.stdout.readline())

def show(db):
    print(f"   stock {stock.left(db, 'key rack')}   orders {orders.count(db)}   notes open {len(orders.open_notes(db))}")

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as here, tempfile.TemporaryDirectory() as there:
        db = open_house(here, rooms=["stock", "orders"])   # no shipping in this house any more
        house, port = open_shipping(there)
        try:
            send = over_the_street(f"http://127.0.0.1:{port}/parcels")
            print("order 6001:", orders.place_with_note(db, 6001, "key rack", "Mill Lane 4")); show(db)
            deliver(db, send); show(db)
            house.kill(); house.wait()
            print("shipping is closed")
            print("order 6002:", orders.place_with_note(db, 6002, "key rack", "Station Road 9")); show(db)
            try:
                deliver(db, send)
            except urllib.error.URLError as error:
                print("   nobody there:", type(error.reason).__name__)
            house, port = open_shipping(there, port)
            print("shipping is open again")
            deliver(db, send); show(db)
        finally:
            house.kill(); house.wait()
            db.close()
```

```text
$ python3 step5.py
order 6001: thank you
   stock 4   orders 1   notes open 1
   note 6001 handed over: 201 {"parcels": 1}
   stock 4   orders 1   notes open 0
shipping is closed
order 6002: thank you
   stock 3   orders 2   notes open 1
   nobody there: ConnectionRefusedError
shipping is open again
   note 6002 handed over: 201 {"parcels": 2}
   stock 3   orders 2   notes open 0
```

Look at order 6002. `shipping` is closed, and the customer still gets "thank you". The note waits until somebody opens again. If `orders` had called directly, there would have been no order. The request itself looks like this:

```
POST /parcels HTTP/1.1
Content-Type: application/json

{"order": 6002, "address": "Station Road 9"}
```

**What this toy leaves out.** A note that `shipping` refuses with 400 stays at the front and stops the courier for good. A real one counts the attempts and puts such a note aside. And two couriers at once would hand over everything twice: `IN-13` shows the cure in PostgreSQL.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that have run -->
All four answers are functions in one file, `answers.py`. This is its head:

```python
# Answers to the exercises. Run: python3 answers.py 1 (or 2, 3, 4)
import os, shutil, sqlite3, sys, tempfile
import check
from shop import open_house, orders, shipping

HERE = os.path.dirname(os.path.abspath(__file__))
```

**1. Easy.** `orders` writes notes now. Take away its permission to ask `shipping`. What does the guard report, and what has to go?

<details><summary>Answer</summary>

```text
$ python3 answers.py 1
shop/orders/__init__.py:2: not allowed: orders touches shop.shipping, which belongs to shipping
1 crossed border
```

The old function `place` still needs that import. As soon as `place` and the import are deleted, the check passes. That's the end of step 2 of moving out: take away the permission, and the guard tells you what's left to do.

```python
def one():
    """orders may no longer ask shipping"""
    rules = {**check.MAY_ASK, "orders": {"stock"}}
    check.report(check.crossings(HERE, rules))
```

</details>

**2. Medium.** Build the list on the fridge: known crossings pass, new ones fail. What should happen to a line on the list that nobody needs any more?

<details><summary>Answer</summary>

It has to fail as well, so that somebody crosses it off. Otherwise the crossing could come back later, and the list would excuse it. Packwerk had a bug of exactly this kind, which nobody had noticed until the first package reached zero. [[3]](#r3) For the example, `orders` may ask nobody, and two crossings are on the list, one of them long repaired:

```python
def two():
    """old crossings are on a list. New ones fail, and so do lines of the list that nobody needs any more"""
    rules = {**check.MAY_ASK, "orders": set()}
    now = {(path, me, other, what) for path, _, _, me, other, what in check.crossings(HERE, rules)}      # no line numbers: they move
    old = {("shop/orders/__init__.py", "orders", "stock", "shop.stock"),
           ("shop/orders/inside.py", "orders", "stock", "stock.items")}
    for word, some in (("known", now & old), ("NEW", now - old), ("GONE, cross it off", old - now)):
        for path, me, other, what in sorted(some):
            print(f"{word}: {path}: {me} -> {what}")
    print("fails" if now != old else "passes")
```

```text
$ python3 answers.py 2
known: shop/orders/__init__.py: orders -> shop.stock
NEW: shop/orders/__init__.py: orders -> shop.shipping
GONE, cross it off: shop/orders/inside.py: orders -> stock.items
fails
```

</details>

**3. Medium.** Write a function that finds a circle in `MAY_ASK`. Then `shipping` wants to ask `orders` for the address. Is that allowed?

<details><summary>Answer</summary>

Walk from room to room, and remember the way. If a room comes up that's already on it, that's a circle.

```python
def three():
    """a cycle in the rules, found by walking until a room comes up twice"""
    def cycle(rules):
        def walk(room, way):
            if room in way:
                return way[way.index(room):] + [room]
            for other in sorted(rules[room]):
                found = walk(other, way + [room])
                if found:
                    return found
        for room in sorted(rules):
            found = walk(room, [])
            if found:
                return found
    print("today:", cycle(check.MAY_ASK))
    print("shipping asks orders for the address:", " -> ".join(cycle({**check.MAY_ASK, "shipping": {"orders"}})))
```

```text
$ python3 answers.py 3
today: None
shipping asks orders for the address: orders -> shipping -> orders
```

It closes a circle. The way out is already in the code: `orders` hands the address over with the question, so `shipping` never has to ask back.

</details>

**4. Hard.** Hide a foreign table from the guard, and then build a wall that finds it all the same.

<details><summary>Answer</summary>

The guard reads text. If the name is put together only at run time, it finds nothing. But you can hand SQLite a function of your own, an **authorizer**. Before SQLite runs a statement, it calls this function for each table and column that the statement wants, and the function answers yes or no. That's the counterpart of the roles in `IN-17`. The answer copies the shop, adds a sneaky function to `shipping`, lets the guard search, and then sets the wall. The last two lines of the file start the function that you ask for:

```python
def four():
    """what the round can't see, and a guard that stands at the wardrobe itself"""
    with tempfile.TemporaryDirectory() as folder:
        shutil.copytree(os.path.join(HERE, "shop"), os.path.join(folder, "shop"), ignore=shutil.ignore_patterns("__pycache__"))
        with open(os.path.join(folder, "shop", "shipping", "inside.py"), "a") as f:
            f.write('\ndef sneaky(db):\n    return db.execute("SELECT count(*) FROM " + "st" + "ock.items").fetchone()\n')
        check.report(check.crossings(folder))
        db = open_house(folder)
        def guard(action, a, b, room, trigger):                    # SQLite asks this before it runs a statement
            foreign = action in (sqlite3.SQLITE_READ, sqlite3.SQLITE_UPDATE, sqlite3.SQLITE_INSERT, sqlite3.SQLITE_DELETE) and room not in ("shipping", None)
            return sqlite3.SQLITE_DENY if foreign else sqlite3.SQLITE_OK
        db.set_authorizer(guard)
        print("own table:", shipping.parcels(db))
        try:
            db.execute("SELECT pieces FROM " + "st" + "ock.items").fetchone()
        except sqlite3.DatabaseError as error:
            print("foreign table:", error)
        db.close()

if __name__ == "__main__":
    {"1": one, "2": two, "3": three, "4": four}[sys.argv[1]]()
```

```text
$ python3 answers.py 4
All rooms clean.
own table: 0
foreign table: access to stock.items.pieces is prohibited
```

"All rooms clean" stands right above the forbidden access. So a pipeline should have both: the check for all code, and the wall for all statements that the tests run.

</details>

The other programs of this page: `pairs.py` (with `matrix`, it prints Figure 8 as text), `wait.py`, `order_times.py`, `call_cost.py`, `walls.py` for Java, `grants.py` and `couriers.py` for PostgreSQL.

# Reference
Mistakes, formulas, words and sources to look up.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | To look up | Seven sentences that sound right -->
| What people say | What's true |
|---|---|
| "We have folders for each subject, so we're modular" | Folders show where the rooms are. Without a check, everybody still walks through all of them. Shopify was at this point in 2017 |
| "Each module has an interface, so they're independent" | Not if the arrows form circles. Then a change in one concerns all |
| "Modules give us independent releases" | No. There's one program and one release. Only the tests get shorter |
| "A crash in one module doesn't touch the others" | It does, they share one process. Rooms aren't fuse boxes |
| "The check is green, so we could move the module out" | It sees imports and some of the SQL. Run the module alone, then you know |
| "Slots make the program slow" | They cost nanoseconds, a statement costs half a million of them |
| "It's only a stop on the way to microservices" | It can be. But most modules never have a reason to leave, and Istio's went back in |

<a id="rf-27"></a>
## `RF-27` Formulas & Glossary
<!-- Reference |  | Everything to compute with, and the words of the page -->
| Quantity | Formula | Here |
|---|---|---|
| Possible pairs of n modules | n × (n − 1) | 9 × 8 = 72 |
| Share of tests after a change | (1 + modules that use it, directly or not) / n | 3 / 9 for `stock`, 2.9 / 9 on average |
| Wait for the release | λ × E[S²] / (2 × (1 − λ × E[S])) | 0.01625 × 1,980 / (2 × 0.415) = 39 min |
| Orders a second for one product | 1 / time that its row is locked | 1 / 6.5 ms = 153, 1 / 13 ms = 76 |

λ is the number of changes per minute, S the time that one change holds the pipeline, and E[...] the average.

| Word | Means |
|---|---|
| **Border check** | a program that finds imports and tables that cross from one module into another |
| **Circle (cycle)** | modules that depend on each other in a ring, so that none can be changed or tested alone |
| **Coupling** | how much one part has to know about another |
| **Inversion of control** | the lower module only announces something, and the upper one listens. The arrow in the code points the other way than the information |
| **Modular monolith** | one program, one release, checked borders inside |
| **Outbox (note)** | a row in the sender's own table, written in the same transaction, that a courier hands over later |
| **Schema** | a named folder for tables inside one database |
| **Slot (public interface)** | what the sign at the door names: the functions of a module that others may call |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Philip Müller, Shopify, "Under Deconstruction: The State of Shopify's Monolith", 16 September 2020 [link](https://shopify.engineering/shopify-monolith) | `read` |
| <a id="r2"></a>2 | Kirsten Westeinde, Shopify, "Deconstructing the Monolith: Designing Software that Maximizes Developer Productivity", 21 February 2019 [link](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity) | `read` |
| <a id="r3"></a>3 | Gannon McGibbon, Chris Salzberg, "A Packwerk Retrospective", Rails at Scale, 26 January 2024 [link](https://railsatscale.com/2024-01-26-a-packwerk-retrospective/) | `read` |
| <a id="r4"></a>4 | Maple Ong, Shopify, "Enforcing Modularity in Rails Apps with Packwerk", 23 September 2020 [link](https://shopify.engineering/enforcing-modularity-rails-apps-packwerk) | `read` |
| <a id="r5"></a>5 | Packwerk 3.4.0, USAGE.md [link](https://raw.githubusercontent.com/Shopify/packwerk/v3.4.0/USAGE.md) | `read` |
| <a id="r6"></a>6 | Packwerk 3.4.0, TROUBLESHOOT.md [link](https://raw.githubusercontent.com/Shopify/packwerk/v3.4.0/TROUBLESHOOT.md) | `read` |
| <a id="r7"></a>7 | GitLab, "Decomposing the GitLab backend database, Part 1: Designing and planning", 4 August 2022 [link](https://about.gitlab.com/blog/2022/08/04/path-to-decomposing-gitlab-database-part1/) | `read` |
| <a id="r8"></a>8 | Dylan Griffith, GitLab, "Part 2: Final migration and results", 4 August 2022 [link](https://about.gitlab.com/blog/2022/08/04/path-to-decomposing-gitlab-database-part2/) | `read` |
| <a id="r9"></a>9 | Dylan Griffith, GitLab, "Part 3: Challenges and surprises", 4 August 2022 [link](https://about.gitlab.com/blog/2022/08/04/path-to-decomposing-gitlab-database-part3/) | `read` |
| <a id="r10"></a>10 | GitLab, "We are splitting our database into Main and CI", 2 June 2022 [link](https://about.gitlab.com/blog/2022/06/02/splitting-database-into-main-and-ci/) | `read` |
| <a id="r11"></a>11 | D. L. Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules", Carnegie Mellon University, 1971, printed in Communications of the ACM in 1972 [link](https://prl.khoury.northeastern.edu/img/p-tr-1971.pdf) | `read` |
| <a id="r12"></a>12 | Craig Box, "Introducing istiod: simplifying the control plane", 19 March 2020 [link](https://istio.io/latest/blog/2020/istiod/) | `read` |
| <a id="r13"></a>13 | PostgreSQL 17, GRANT [link](https://www.postgresql.org/docs/17/sql-grant.html) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17, SET ROLE [link](https://www.postgresql.org/docs/17/sql-set-role.html) | `read` |
| <a id="r15"></a>15 | Spring Modulith, "Verifying Application Module Structure", version 2.2 [link](https://docs.spring.io/spring-modulith/reference/verification.html) | `read` |
| <a id="r16"></a>16 | Spring Modulith, "Working with Application Events", version 2.2 [link](https://docs.spring.io/spring-modulith/reference/events.html) | `read` |
| <a id="r17"></a>17 | OpenJDK, JEP 261: Module System, for Java 9 [link](https://openjdk.org/jeps/261) | `read` |
| <a id="r18"></a>18 | Go, documentation of the go command, "Internal Directories" [link](https://pkg.go.dev/cmd/go@go1.27.0) | `read` |
| <a id="r19"></a>19 | SQLite, ATTACH DATABASE [link](https://www.sqlite.org/lang_attach.html) | `read` |
| <a id="r20"></a>20 | Packwerk 3.4.0, lib/packwerk/package_todo.rb, `listed?` [link](https://raw.githubusercontent.com/Shopify/packwerk/v3.4.0/lib/packwerk/package_todo.rb) | `read` |
| <a id="r21"></a>21 | PostgreSQL 17, SELECT, "The Locking Clause" [link](https://www.postgresql.org/docs/17/sql-select.html) | `read` |
| <a id="r22"></a>22 | PostgreSQL 17, Client Connection Defaults, `idle_in_transaction_session_timeout` [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
