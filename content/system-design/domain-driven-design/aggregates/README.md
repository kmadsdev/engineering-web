<!-- AD-07.42 | deep | M -->
# Aggregates
`AD-07.42` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design · about 56 minutes

An aggregate is a small group of data that is guarded by one rule and changed through one door. It decides what a program locks, saves and moves as one piece. After this page you can find the rules of a system that must hold at every moment, draw the smallest boundary around each, and make it hold when many people press the button at once.

**Needs**: [Bounded Contexts](../bounded-contexts/README.md), [Atomicity (All or nothing)](../../../data-storage/acid/atomicity/README.md). **Leads to**: [Domain Events](../domain-events/README.md), [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md), [Lost Updates & Write Skew](../../../data-storage/isolation-locking/lost-updates-write-skew/README.md), [Choosing a Shard Key](../../../distributed-systems/shard-operations/choosing-a-shard-key/README.md), [Event Sourcing](../../event-patterns/event-sourcing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Treehouse for 200 Kilos</a></td><td>Why one child sits at the hatch and counts</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Hatches, Two Counters</a></td><td>How two correct sums make a treehouse that is too heavy</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">One Counter for the Whole Park</a></td><td>Why the opposite mistake is safe and still wrong</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Cards with a Number</a></td><td>How two hatches work together without waiting for each other</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Treehouse to Web Shop</a></td><td>What the tree, the hatch and the card are in a computer</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 11 minutes</td></tr>
    <!-- The Boundary -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Boundary</h3>
    <h8>What belongs inside</h8></td>
    <td nowrap><code>BO-06</code></td><td><a href="#bo-06">Invariant or Wish</a></td><td>Which rules must hold at every moment, and which may come true later</td></tr>
    <tr><td nowrap><code>BO-07</code></td><td><a href="#bo-07">Aggregate Root</a></td><td>Why nobody else may hold a line in their hands</td></tr>
    <tr><td nowrap><code>BO-08</code></td><td><a href="#bo-08">References by ID</a></td><td>How an order knows its customer without loading them</td></tr>
    <!-- Saving -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Saving</h3>
    <h8>Two at a time</h8></td>
    <td nowrap><code>SA-09</code></td><td><a href="#sa-09">Version, Lock or One Statement</a></td><td>Three ways to keep a rule when two people save at once</td></tr>
    <tr><td nowrap><code>SA-10</code></td><td><a href="#sa-10">One Transaction, One Aggregate</a></td><td>What to do when one click changes several things</td></tr>
    <tr><td nowrap><code>SA-11</code></td><td><a href="#sa-11">Reading around the Root</a></td><td>Why a list of orders never loads aggregates</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Concurrency -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Concurrency</h3>
    <h8>Who was faster</h8></td>
    <td nowrap><code>CO-12</code></td><td><a href="#co-12">Two Saves in Slow Motion</a></td><td>What happens in 26 ms when two buyers read the same version</td></tr>
    <tr><td nowrap><code>CO-13</code></td><td><a href="#co-13">Lock Inside the Row</a></td><td>What PostgreSQL does if the second save arrives before the first commit</td></tr>
    <tr><td nowrap><code>CO-14</code></td><td><a href="#co-14">Collisions: Rate × Time</a></td><td>At how many changes a second half of all attempts are for nothing</td></tr>
    <tr><td nowrap><code>CO-15</code></td><td><a href="#co-15">Popular Root</a></td><td>What to do when everybody wants the same treehouse</td></tr>
    <!-- Bigger than One Root -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Bigger than One Root</h3>
    <h8>Rules that no root sees</h8></td>
    <td nowrap><code>BE-16</code></td><td><a href="#be-16">Rules over All Rows</a></td><td>How a rule holds that no single aggregate can see</td></tr>
    <tr><td nowrap><code>BE-17</code></td><td><a href="#be-17">Window past the Root</a></td><td>How a correct version check protects nothing</td></tr>
    <!-- Storage -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Storage</h3>
    <h8>Loading and moving</h8></td>
    <td nowrap><code>ST-18</code></td><td><a href="#st-18">What Size Costs</a></td><td>What an aggregate of 4,000 lines costs with every small change</td></tr>
    <tr><td nowrap><code>ST-19</code></td><td><a href="#st-19">One Key, One Server</a></td><td>How an aggregate looks in three databases, and why it never lies on two machines</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two reports</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Shopify's Reservations, 2026</a></td><td>Why a stock of 50,000 pieces isn't one number</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Flexcoin, March 2014</a></td><td>How thousands of requests at the same moment ended a company</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one hatch to twenty</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">A Root and a Race</a></td><td>The smallest aggregate, and how two buyers break it</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">The Card, the Key and the Window</a></td><td>Two repairs, and one way to break them again</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four questions with programs as answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The six sums, and the words of this page</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A treehouse in a park. No computer needed.

<a id="id-01"></a>
## `ID-01` Treehouse for 200 Kilos
<!-- The Idea | A scene | Why one child sits at the hatch and counts -->
The carpenter who built the treehouse left one rule: it holds 200 kilos. So Ronja sits at the hatch in the floor, next to a board. Whoever wants to come up tells her their weight. She adds it to the number on the board. If the sum stays at 200 or below, she writes the new number and lets them up. If not, they wait until somebody has climbed down.

![A small wooden house with windows high between the trunks of bare trees, on a platform that rests on the trunks](./figures/treehouse.jpg)
*Figure 1: A treehouse is a room with a limit. Everything in it hangs on the same few beams, so its weight counts together. Photo: KarleHorn, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:Baumhaus_2015.jpg). Scaled down.*

Five children are up there now, 30 kilos each. The board says 150. Mia stands at the foot of the ladder and weighs 40.

![A platform in a tree with five children of 30 kilos. Ronja stands at the hatch where the ladder arrives. The board says holds 200 kg, up there now 150 kg. Mia, 40 kilos, stands below, and Ronja calls that 150 and 40 are 190, come up](./figures/hatch.svg)
*Figure 2: One rule, one board, one door. Ronja doesn't have to know who the children are, only what they weigh together.*

This works for three reasons, and all three are needed:

1. The rule is about **all the children together**. No child can check it alone.
2. Everybody passes **the hatch**. If somebody climbs in through the window, the board is wrong from then on, and Ronja can't know it.
3. **One** person counts, one child after the other.

<a id="id-02"></a>
## `ID-02` Two Hatches, Two Counters
<!-- The Idea |  | How two correct sums make a treehouse that is too heavy -->
In summer there's always a line at the ladder. So the children saw a second hatch at the back, and Emil sits there. He knows the rule as well as Ronja does, and he uses the same board.

![Four pictures. Ronja reads 150 and lets Mia up. Emil reads 150 before anything new is written, and lets Jon up. Both write 190. In truth there are 230 kilos in the tree, and a board cracks](./figures/two-hatches.svg)
*Figure 3: Both sums are right. They were made from the same old number, and that's what makes them wrong together.*

1. Mia comes to Ronja. She looks at the board, reads 150 and thinks: 190, fine.
2. In the same minute Jon, who weighs 40 too, comes to Emil. He also reads 150 and thinks: 190, fine.
3. Both children climb up. Both counters write 190.
4. Up there are now 150 + 40 + 40 = 230 kilos. A floorboard cracks. Luckily nobody falls.

Nobody broke the rule on purpose. Between looking at the board and writing on it, a moment passes, and in that moment somebody else looked too. The board even says 190 afterwards, so nobody would find the mistake by reading it.

<a id="id-03"></a>
## `ID-03` One Counter for the Whole Park
<!-- The Idea |  | Why the opposite mistake is safe and still wrong -->
The park has ten treehouses. After the crack the park keeper wants to be careful: from now on one single counter, Ronja, sits at a table and decides about all ten. One child after the other, whichever tree it wants.

![One table with one counter, Ronja, for all ten treehouses. The line of children in front of it reaches the pond, while the treehouses stand half empty](./figures/park.svg)
*Figure 4: Safe, and slow for no reason. A child who wants tree 2 waits for a child who wants tree 9, although the two trees have nothing to do with each other.*

No floor will ever crack. But the line reaches the pond. The rule was "**this** tree holds 200 kilos". Nobody ever said anything about all the trees together. The keeper tied together what no rule ties together.

So the right size is given by the rule, not by caution: **one counter for each treehouse, no fewer and no more.** Where two hatches are really needed, they have to share more than a number.

<a id="id-04"></a>
## `ID-04` Cards with a Number
<!-- The Idea |  | How two hatches work together without waiting for each other -->
Emil has an idea for the two hatches. The board gets a hook, and on the hook hangs a card. Each card has a running number: *card 7, 150 kilos*. Whoever lets a child up hangs a new card, but only if the card they started from still hangs there.

![Four pictures. Both read card 7 with 150 kilos. Ronja finds that 7 still hangs, swaps it for card 8 with 190, and Mia climbs up. Emil finds card 8 instead of 7, throws his sum away and counts again: 190 and 40 are 230. Jon has to wait](./figures/card-number.svg)
*Figure 5: The number on the card tells Emil that his sum is out of date, before Jon climbs up.*

Emil isn't told *who* was faster or what they did. He only sees that 7 is gone, and that's enough: his sum was made for a tree that no longer exists. He counts again with card 8, and now the rule itself says no.

There's a second way: a single key that lies next to the board. Only the holder of the key may look and write. Then nobody ever counts twice, but Emil waits while Ronja counts.

<a id="id-05"></a>
## `ID-05` From Treehouse to Web Shop
<!-- The Idea |  | What the tree, the hatch and the card are in a computer -->
Maré is a web shop. A sports club orders there, and its treasurer has approved **$2,000** for this order. Five pairs of shoes for $300 each are in it already, $1,500 together. Now Mia adds jerseys for $400 on her phone, and in the same second Jon adds balls for $400 on his. Each kilo of the treehouse has become ten dollars.

![Mia's phone talks to server 1, which is Ronja, and Jon's phone to server 2, which is Emil. Both servers read and save the same order 8,414,126 in one database, with version 7 and total 1,500, next to its 5 lines of 300](./figures/web-shop.svg)
*Figure 6: Two servers are two hatches. Both ask the same database for the same order, and each does its own sum.*

A shop has many **servers**, computers that answer the customers. Mia and Jon land on different ones. Both servers read "1,500" from the **database**, where the shop keeps its data. Both find that 1,900 is allowed. Without a card number the club has an order for $2,300.

The order with its lines and its limit is what engineers call an **aggregate**.

| Word | In the park | In plain words |
|---|---|---|
| **Aggregate** | one treehouse with its children and its board | a group of data that is kept right together and changed as one piece |
| **Invariant** | "it holds 200 kilos" | a rule that must be true at every moment |
| **Root** | the counter at the hatch | the one part of the group that others may talk to |
| **Method** | the hatch | the way to ask the root for a change. It can say no |
| **Transaction** | swapping the card in one move | several changes that happen together or not at all |
| **Version** | the number on the card | a counter that shows whether somebody else was faster |
| **Lock** | the key next to the board | only its holder may read and change, the others wait |
| **Event** | the note to the ice cream man: "one more child" | news for others, who may act on it a little later |

**Where the picture stops being true.** A real floor doesn't break at 201 kilos, and a program refuses at exactly one dollar too many. Children leave a treehouse, while an order mostly grows. Ronja needs a minute for a sum, a server needs a fiftieth of a second, so two people seldom meet in that gap. But a shop serves thousands at a time, and at the popular places somebody always does. And a computer has no crack that you can hear: the order for $2,300 looks like any other.

**Where you've met it.** Two people book the last seat in the same second, and one of them reads "sorry, this seat was just taken". A shared document tells you that it has changed since you opened it. A prepaid card refuses the second of two payments that together are more than what's on it.

**In one breath**: an aggregate is a treehouse with one rule and one door: everything that has to be right *together* is changed together, through one place that can say no. Make it too small and two people break the rule at the same moment. Make it too large and everybody waits for everybody. And if two work on it at once, a number on it tells the slower one to look again.

How does a program find the right size, and what does it say to Jon?

# Level 2: How it works
The shop grows: 46 orders a second instead of one child a minute. Each order is a treehouse of its own.

Some words first. A **row** is one line of a table in a database. A **query** is a question to the database, written in the language SQL: `SELECT` reads rows, `INSERT` adds one, `UPDATE` changes those that fit the condition after `WHERE`, and the database answers how many that were. **0 rows** means that none fitted. A transaction starts with `BEGIN`. A **commit** is the moment at which it becomes valid for everybody, and a **rollback** throws it away instead. An **ID** is a number that names one thing, such as order 8,414,126. A **connection** is an open line from a server to the database. There are often only some hundred of them (typ), so nobody should keep one for long. A **line** is one position of an order: "jerseys, $400". A **millisecond** (ms) is a thousandth of a second.

![The aggregate as a frame. Inside it the Order, which is the root and holds budget, total and version, and its lines. The web page enters through the root by calling add_line. A clean-up script that knows the table points at a line directly, and this way is crossed out](./figures/boundary.svg)
*Figure 7: The frame is the aggregate. One arrow enters it, at the root. The dashed one is the window: a script that changes a line and never asks the rule.*

The way of one change through these parts:

1. Mia's phone sends "add jerseys, $400, to order 8,414,126".
2. The server loads the **whole aggregate**: the order and what it needs of its lines, and the version, 7.
3. It calls the method `add_line` of the root. The root compares 1,500 + 400 with 2,000.
4. The server saves in one transaction: the new line, the new total, and version 8. It adds the condition "only if the version is still 7".
5. If somebody was faster, the condition isn't met and nothing is saved. The server starts again at step 2.
6. After the commit, others hear about it: the warehouse, the statistics, the mail to the treasurer.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Order in the example | number 8,414,126, version 7, budget $2,000, 5 lines of $300 | set |
| New orders at the evening peak | 46/s, on the busiest day of the year 116/s | set, shared by all pages about Maré |
| Lines in one order | at most 100 | set |
| Time from reading an order to its commit | 20 ms = 1 load + 17 for price and stock + 2 save | set |
| Changes at one single order | at most 1/s, with several people working on it | set |
| Card payment at the bank | 160 ms | set |
| Best-selling shoe on the busiest day | 116/s, as if every order held it | set |
| Commit that waits for the disk | 1 ms. If it also waits for a copy in another region, 60 ms | typ |
| Database | PostgreSQL 17, a widely used free database program | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The 17 ms are calls to two other programs of the shop, which know the price and the stock.

<a id="bo-06"></a>
## `BO-06` Invariant or Wish
<!-- The Boundary | What belongs inside | Which rules must hold at every moment, and which may come true later -->
Which data belongs into one treehouse? What one rule ties together, and nothing else. So the work starts with a list of rules, and with one question about each: **what happens if it's broken for five seconds?**

| Rule in the shop | Broken for 5 seconds means | So it is |
|---|---|---|
| an order never exceeds its budget | the club gets goods that nobody approved | an invariant: order and lines in one aggregate |
| the total is the sum of the lines | the club pays a wrong amount | an invariant, same aggregate |
| a line has at least one piece | nonsense in one line | an invariant inside the line, the same aggregate again |
| the club's points grow with each order | the points come a little late | a wish: another aggregate, told by an event |
| the page "my orders" shows the new total | the page is a little old | a wish: a copy for reading |
| two customers never have the same email address | two people share an account | an invariant over *all* customers. No aggregate holds that, see [BE-16](#be-16) |

The people who run the business answer that question, not the programmers. They're often more relaxed than programmers expect: Vaughn Vernon, whose three essays are the usual reference for this subject, writes that they are "sometimes far more comfortable" with a delay than developers, since they know delays from their daily work.

```mermaid
flowchart TB
  A["A rule about<br/>two pieces of data"] --> B{"Harm, if it's broken<br/>for some seconds?"}
  B -->|"no, or it can<br/>be repaired"| C["Two aggregates,<br/>an event between them"]
  B -->|"yes"| D{"Can both pieces<br/>lie in one root?"}
  D -->|"yes, and few people<br/>change it at once"| E["One aggregate"]
  D -->|"no, it's about<br/>all rows"| F["A rule of the database:<br/>each value only once"]
  D -->|"yes, but everybody<br/>wants it at once"| G["The rule inside one UPDATE,<br/>or the limit in parts"]
```
*Figure 8: Only one of the four ends puts more into an aggregate. The other three keep it small.*

Two nouns that sound related aren't a reason. "A customer *has* orders" describes the world. It isn't a rule, so customer and order are two aggregates.

Sources: [[2]](#r2)

<a id="bo-07"></a>
## `BO-07` Aggregate Root
<!-- The Boundary |  | Why nobody else may hold a line in their hands -->
Everybody passes the hatch. In a program this means: code outside may hold the order, and never one of its lines. If the page could write `line.price = 900`, the sum would change and nobody would have asked the rule.

```python
class Order:                                    # the root: the only door to the lines
    def __init__(self, number, budget, lines=()):
        self.number, self.budget, self._lines = number, budget, list(lines)

    @property
    def total(self):
        return sum(price for name, price in self._lines)

    def add_line(self, name, price):            # the hatch: the rule is checked here and nowhere else
        if self.total + price > self.budget:
            raise OverBudget(f"{self.total} + {price} = {self.total + price}, more than {self.budget}")
        self._lines.append((name, price))
```

Four habits keep the door closed:

- **The total is computed, not stored by hand.** `@property` lets others read `order.total` like a value, and not change it.
- **The lines are private.** `_lines` begins with an underscore, which in Python means "don't touch from outside". Other languages enforce it with `private`. If the page wants to show lines, it gets a copy.
- **Methods have the names of what people do**, such as `add_line` or `cancel`, not `set_total`. A `set_total` would let the caller decide what's right.
- **One loader and one saver per aggregate**, called a **repository**. There's one for orders, and none for lines. So nobody can load a line without its order.

Eric Evans described the pattern in his book of 2003. In the short reference to it that he published in 2015 he puts it so: choose one entity as the root, and let outside objects hold references to the root only. An **entity** is a thing with an identity of its own, such as an order.

Sources: [[1]](#r1)

<a id="bo-08"></a>
## `BO-08` References by ID
<!-- The Boundary |  | How an order knows its customer without loading them -->
An order has to know which club it belongs to and which shoes are in it. It keeps their **numbers**, not the things themselves.

| | The order holds the thing | The order holds its ID |
|---|---|---|
| Code | `order.club.points += 400` | `order.club_id = 311` |
| Loading one order brings | the club, its other orders, their products ... | the order and its lines |
| Changing both by accident | easy, one line of code | not possible, the club isn't here |
| Club and order on two servers | breaks | fine |

What is true *at the moment of the order* is copied into the line: the price and the name of the shoe. If the shoe costs $320 tomorrow, the club still pays $300. That isn't a forgotten copy, it's the content of the contract.

Sources: [[2]](#r2)

<a id="sa-09"></a>
## `SA-09` Version, Lock or One Statement
<!-- Saving | Two at a time | Three ways to keep a rule when two people save at once -->
Two servers have read version 7. Now one of three things has to stop the second one:

| | **Version** (the card) | **Lock** (the key) | **One statement** |
|---|---|---|---|
| How | save only if the version is still the one I read | reserve the row before reading it | the database reads, checks and writes in one step |
| SQL | `UPDATE ... WHERE id = 8414126 AND version = 7` | `SELECT ... FOR UPDATE`: read the row and keep the key until the commit | `UPDATE ... SET total = total + 400, version = version + 1 WHERE id = 8414126 AND total + 400 <= budget` |
| The slower one | gets "0 rows", reads and decides again | waits, then reads the new state | waits very briefly, then gets "0 rows" |
| Costs | repeated work | waiting, and a connection that is occupied meanwhile | the rule must fit into one line of SQL |
| Take it when | two people seldom meet. Or a person thinks in between, for minutes | many meet at the same root, and the work inside is short | the rule is a simple limit, and the row is popular |

**Decision for Maré's orders**: the version. At one order at most one change a second arrives, and each takes 20 ms from reading to saving. So the order is "in somebody's hands" for 20 of 1,000 ms, which is 2 % of the time, and whoever saves something else in that time makes them read again: about 2 of 100 attempts (calc, [CO-14](#co-14)). A lock would let the second one wait for up to 20 ms, which is no better than reading again. And it can't cover a form that Mia leaves open for five minutes. The version can: the page keeps the 7 and sends it back with the change.

All three raise the version, also the lock and the single statement. Otherwise somebody who still works with version 7 would notice nothing and write an old total over the new one. And "we use transactions" isn't a fourth way: [BE-17](#be-17) tries it.

**The version loses** at a root that everybody wants at once. There the third way is better, and [CO-15](#co-15) measures by how much.

"0 rows" has two meanings, and a program must tell them apart. With a version it means "look again". With one statement it can also mean "the budget is used up". So the program reads the row again before it answers Jon.

Sources: [[3]](#r3)

<a id="sa-10"></a>
## `SA-10` One Transaction, One Aggregate
<!-- Saving |  | What to do when one click changes several things -->
Mia's click changes the order, the club's points and the warehouse's list. It's tempting to save all three in one transaction. Then one key locks three treehouses, and whoever wants to change any of them waits until all three are done.

The rule is: **a transaction changes one aggregate. Everything else follows from an event.** It follows from four rules by Vernon, here in his words: "Model true invariants in consistency boundaries", "Design small aggregates", "Reference other aggregates by identity" and "Use eventual consistency outside the boundary". [Eventual consistency](../../../distributed-systems/base/eventual-consistency/README.md) means: right a little later. His first essay is strict, one aggregate per transaction "in all cases". The second one then gives reasons to break the rules. So it's a strong default, and no law of nature.

A **worker**, a program that nobody waits for, picks the events up and passes them on.

```mermaid
sequenceDiagram
  autonumber
  participant S as Server
  participant D as Orders<br/>(database)
  participant W as Worker
  participant P as Loyalty<br/>(points)
  S->>D: BEGIN
  S->>D: order: version 7 to 8
  S->>D: event "line added"
  S->>D: COMMIT
  Note over S,D: Mia sees her answer now
  W->>D: any new events?
  D-->>W: line added, 400
  W->>P: add 400 points, once
```
*Figure 9: Order and event are saved together, so the news can't get lost. The points follow in a transaction of their own.*

- The event is a row in a table next to the orders, saved by the same commit. Like a letter in a tray at the door, it's picked up later. This table is called a [transactional outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).
- The worker can crash after step 7 and before it has noted that it's done. Then it sends the event twice. So `loyalty`, the service that keeps the points, stores the event's ID and ignores an ID that it has seen. Doing something twice with the effect of once is called [idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).
- If a later step can *fail*, not only be late, somebody has to undo the earlier one: no shoes left, so the money goes back. A chain of steps, each with its way back, is a [saga](../../../distributed-systems/transaction-protocols/sagas/README.md).

**Honest exceptions.** Two aggregates in one transaction are fine if both lie in the same database, few people meet there, and the alternative is a page of extra code. Vernon discusses four reasons: a user who creates a batch of things at once, a team without tools for messages, an older system that demands one large transaction, and queries that would be too slow. The price stays the same: the two are now locked together, and they can no longer move to different servers.

Sources: [[2]](#r2)[[6]](#r6)

<a id="sa-11"></a>
## `SA-11` Reading around the Root
<!-- Saving |  | Why a list of orders never loads aggregates -->
The hatch is for people who want to climb. Whoever only wants to count the children may look through the window. The same holds in a program: the root protects *changes*. A page that shows the last 20 orders needs number, date and total, and no rule.

- **Reading for show**: a plain query. No aggregate, no version, and a copy of the data that is a second old is fine.
- **Reading to decide**: always through the root, with its version. Many shops have a second copy of the database for reading, which is some milliseconds behind. Don't decide from that one. A decision that was made with the list on the page is Emil's old 150.

```sql
-- for show: the newest 20 orders of the club, no lines, no version
SELECT id, total FROM orders WHERE club_id = 311 ORDER BY id DESC LIMIT 20;
-- to decide: one root, with its version
SELECT version, budget, total FROM orders WHERE id = 8414126;
```

If the two ways grow apart, with tables of their own for reading, the design is called [CQRS](../../event-patterns/cqrs/README.md).

Level 2 ends with a promise: the version catches the slower one. What exactly happens in the 20 milliseconds, who waits for whom inside the database, and how many people can use one hatch before it fails?

# Level 3: Under the hood
The same two buyers, now with their milliseconds, their rows and their bytes. Ronja is server 1 and works for Mia. Emil is server 2 and works for Jon.

<a id="co-12"></a>
## `CO-12` Two Saves in Slow Motion
<!-- Concurrency | Who was faster | What happens in 26 ms when two buyers read the same version -->
This is the story of the cards, played by two servers. Mia's request arrives first, Jon's 6 ms later. Each server needs 18 ms from its first read to the moment it saves, so both work on a copy of version 7.

![Slow motion in seven steps. Ronja's server and Emil's server both read version 7 with a total of 1,500. Ronja saves first, one row is changed and the order becomes version 8 with 1,900. Emil's save finds no row with version 7. He reads again, and 1,900 plus 400 is refused](./figures/two-saves.svg)
*Figure 10: Emil's sum was right for version 7. The database never judges the sum, it only says that version 7 is gone. Times computed by size.py clock.*

```text
$ python3 size.py clock
  0 ms  Ronja reads version 7, total 1500
  6 ms  Emil  reads version 7, total 1500
 18 ms  Ronja UPDATE ... WHERE version = 7: 1 row
 20 ms  Ronja COMMIT, version 8, total 1900
 24 ms  Emil  UPDATE ... WHERE version = 7: 0 rows
 25 ms  Emil  reads again
 26 ms  Emil  has version 8, total 1900: 2300 > 2000, refused
```

| Time | Who | What it means |
|---:|---|---|
| 0 ms | Ronja | reads version 7 and 1,500 for Mia |
| 6 ms | Emil | reads the same for Jon. Nothing is wrong yet |
| 18 ms | Ronja | saves with the condition `version = 7`. One row fits: hers |
| 20 ms | Ronja | commits. The line, the total and version 8 become valid in the same instant |
| 24 ms | Emil | also believes in 1,900. No row fits his condition: 0 rows |
| 25 ms | Emil | throws his copy away and reads again |
| 26 ms | Emil | 1,900 + 400 = 2,300 is more than 2,000. Jon gets the true reason: the budget is used up |

The refusal at the end comes from the **rule**, not from the collision. If Jon had wanted a ball for $100, the same collision would have ended with a saved line: 1,900 + 100 = 2,000. So a program never shows "somebody was faster" to a customer before it has tried again. Three attempts are a usual limit (typ), each after a short random pause.

If a person has looked at version 7 for five minutes, it's different: what they *saw* is no longer true. Then the program shows the new state and lets the person decide.

<a id="co-13"></a>
## `CO-13` Lock Inside the Row
<!-- Concurrency |  | What PostgreSQL does if the second save arrives before the first commit -->
In the slow motion Emil saves 4 ms after Ronja's commit. What if he comes 1 ms *before* it? Then Ronja's change exists, but it isn't valid yet. She could still take it back. The database can't answer him with "0 rows" or with "1 row", so it lets him wait.

These are two real sessions with PostgreSQL 17. Emil's `UPDATE` is sent while Ronja's transaction is open:

```text
$ python3 pg.py race
ronja=> SELECT version, budget, total FROM orders WHERE id = 8414126;
 version | budget | total
---------+--------+-------
       7 |   2000 |  1500
emil=> SELECT version, budget, total FROM orders WHERE id = 8414126;
 version | budget | total
---------+--------+-------
       7 |   2000 |  1500
ronja=> BEGIN;
BEGIN
ronja=> UPDATE orders SET total = 1900, version = 8 WHERE id = 8414126 AND version = 7;
UPDATE 1
ronja=> INSERT INTO order_lines VALUES (8414126, 6, 'jerseys', 400);
INSERT 0 1
emil=> BEGIN;
BEGIN
emil=> UPDATE orders SET total = 1900, version = 8 WHERE id = 8414126 AND version = 7;
(no answer: waits for Lock transactionid)
a third session sees the old row, with the lock inside it:
 xmin | xmax | version | total
------+------+---------+-------
  740 |  742 |       7 |  1500
ronja=> COMMIT;
COMMIT
(emil's answer arrives now)
UPDATE 0
emil=> ROLLBACK;
ROLLBACK
emil=> SELECT version, budget, total FROM orders WHERE id = 8414126;
 version | budget | total
---------+--------+-------
       8 |   2000 |  1900
```

What to look at:

- **Emil gets no answer** until Ronja commits. He waits for the end of a *transaction*, not for a row: `Lock transactionid`.
- **A third session isn't blocked.** It reads the old row, version 7 and 1,500. A reader never waits for a writer here ([MVCC](../../../data-storage/isolation-locking/multi-version-concurrency-control/README.md)).
- **After the commit the condition is checked again**, on the new row. Version 8 isn't 7, so `UPDATE 0`. That's documented behavior for the normal setting, `READ COMMITTED`. With `REPEATABLE READ` he gets an error instead, "could not serialize access due to concurrent update", and has to start again as well.
- **The rule `CHECK (total <= budget)` wouldn't have helped.** Emil writes 1,900, which is allowed. Without the version both saves succeed, the total says 1,900, and the lines add up to 2,300. A `CHECK` sees one row, and the lie is in the relation between rows.

Where is the lock kept? In the row itself. Each row in PostgreSQL begins with 23 bytes for the database's own use, filled up to 24:

![The header of a row, 24 bytes: xmin 4 bytes with 740, xmax 4 bytes with 742, command 4 bytes, ctid 6 bytes, two masks of 2 bytes each, the length of the header 1 byte and 1 byte of padding](./figures/row-header.svg)
*Figure 11: Transaction 740 wrote this row, transaction 742 is changing it. Four bytes, `xmax`, are Ronja's key next to the board. Values from the run above, fields from PostgreSQL's source.*

`xmin` is the number of the transaction that wrote the row, `xmax` the one that locks or replaces it. Emil finds 742 there, sees that 742 is still running, and waits for it. So a million locked rows need no list in memory. And a lock on the root costs a write to its page, also if nothing else is changed.

Sources: [[3]](#r3)[[5]](#r5)

<a id="co-14"></a>
## `CO-14` Collisions: Rate × Time
<!-- Concurrency |  | At how many changes a second half of all attempts are for nothing -->
How often does it happen that two meet at one hatch? Two numbers decide it: **n**, the changes per second that are saved at one root, and **t**, the time from reading to saving. Here t is 20 ms.

Each save spoils everybody who read during the 20 ms before it. They all have an old card. With n saves a second, n × t of each second is spoiled:

- 1 change a second: 1 × 0.020 = 2 % of the attempts fail.
- 25 a second: 25 × 0.020 = **half** of them fail.
- 46 a second: 46 × 0.020 = 92 % fail. Eight of 100 attempts succeed, so each saved change needs 1 / 0.08 = 12.5 attempts.
- 50 a second: 100 %. More can't be saved, since two saves with nothing between them are at least one t apart: 1 / 0.020 = 50/s.

```text
$ python3 size.py table
changes/s at one root | fail | tries per save | lock: wait ms
                    1 |   2% |           1.02 |           0.2
                  4.6 |   9% |           1.10 |           1.0
                   25 |  50% |           2.00 |          10.0
                   46 |  92% |          12.50 |         115.0
                   50 | 100% |         no end |        no end
```

The last column is for a lock instead of a version. The wall is the same, because only one can hold the key for 20 ms. But below the wall people wait instead of repeating: 115 ms on average at 46/s (calc, the queue of a single counter with equal service times). Twelve and a half attempts of 20 ms are 250 ms, and they occupy the database twelve times. That's why **versions suit rare meetings, and locks frequent ones**.

![Attempts per saved change against changes per second. The curve for one root for the whole shop starts at 1, passes 2 at 25 per second, 12.5 at 46 per second and goes straight up at the wall of 50. Five measured points lie a little above it, because their t was longer. The line for ten roots stays close to 1](./figures/tries.svg)
*Figure 12: A single root for the whole shop runs into the wall at 50/s. Ten roots share the load and hardly notice it. The points were measured by hot.py with PostgreSQL 17 on an Apple M1 Max, where t was longer than planned, so they lie above the curve.*

```text
$ python3 hot.py attempts
tried/s  saved/s  real t ms  tried per saved  1/(1 - n t)
   10.1      7.6       29.5             1.33         1.29
   25.2     14.2       27.7             1.77         1.65
   54.1     21.0       27.2             2.58         2.33
  103.1     26.9       25.8             3.84         3.27
  199.5     33.0       24.2             6.05         4.95
```

The points come from a real database: customers arrive at random moments, read, wait for 20 ms and try to save. Nobody tries again, so each row of the table is another crowd. "Tried" are all attempts, "saved" those that found their version. "Real t" is what pgbench, PostgreSQL's own load program, measured between reading and saving. The last column puts it into the formula. Two things to notice. The pause was set to 20 ms, but the real time from reading to saving was 24 to 30 ms, because the computer woke the waiting programs a little late. So the wall of this run stands near 1 / 0.024 = 42/s, and not at 50. **Measure your own t. It's seldom as short as the one in the design.** And in the last three rows the database needed 11 to 22 % more attempts than the formula says for that t.

Most of that comes from the formula and not from the database. Close to the wall, 1 − n × t is a small number, so a small error in n or t grows large. The same law can be written with the attempts instead of the saves. After each save the next winner is the first who *reads* after it. With **a** attempts a second that takes 1/a on average, and then t until they save. So there's one save every 1/a + t seconds, and a × (1/a + t) = **1 + a × t attempts per save**. Nothing in it explodes:

| Tried/s | 1 + a × t (calc) | Measured | Difference |
|---:|---:|---:|---:|
| 54.1 | 1 + 54.1 × 0.0272 = 2.47 | 2.58 | 4 % |
| 103.1 | 1 + 103.1 × 0.0258 = 3.66 | 3.84 | 5 % |
| 199.5 | 1 + 199.5 × 0.0242 = 5.83 | 6.05 | 4 % |

The last 4 to 5 % aren't explained here. The first two rows of the measurement say little, with only 61 and 114 saves in their 8 seconds. For a design both forms are close enough, if you remember that they promise a little too much, and the first one most of all near the wall.

The same choice made of steel:

![A bright hall in a hotel with several elevator doors on both sides, a long carpet and flowers at its end](./figures/elevators.jpg)
*Figure 13: Several elevators and no common limit. Each cabin has a rule for its own weight, so people in one never wait because another is full. Photo: Basile Morin, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Superior_floor_elevators_vestibule_with_flower_bouquets_at_InterContinental_Hotel_Singapore.jpg). Scaled down.*

An elevator that's too full doesn't close its doors. It weighs what is in *its* cabin, and nothing else.

Three sizes for Maré at 46 orders a second:

| One root for | Changes/s at the busiest root | Fail | Like in the park |
|---|---:|---:|---|
| the whole shop | 46 | 92 % | one counter for all trees |
| a tenth of the shop | 4.6 | 9 % | one counter per ten trees, if there were a hundred |
| one order | at most 1 | 2 % | one counter per tree |

**A check without the formula.** size.py also lets the customers arrive one by one and counts, with a random pause of half a second on average before each new try:

```text
$ python3 size.py check
changes/s | tries per save, simulated | 1/(1 - n t)
      4.6 |                      1.10 |        1.10
       25 |                      2.01 |        2.00
       40 |                      5.06 |        5.00
```

If everybody tried again *at once*, the failed would come back together, and again all but one of them would fail. So the pause has to be random.

**Vaughn Vernon's example** shows the same with no load at all. In his essay a team builds a planning tool, at a company that he made up, and puts a product with all its tasks, releases and sprints into one aggregate. Bill plans a task, Joe schedules a release, both from version 1. Joe's save fails, although no rule connects the two. Two users were enough, since a person's t isn't 20 ms but minutes. The team cut the aggregate into four.

Sources: [[6]](#r6)

<a id="co-15"></a>
## `CO-15` Popular Root
<!-- Concurrency |  | What to do when everybody wants the same treehouse -->
Sometimes the rule itself makes the root popular. "Never sell more shoes than there are" is one rule for one stock, and on the busiest day the best shoe is in all 116 orders a second. 116 × 0.020 = 2.32: each second would need 2.32 seconds of holding the key. No version and no lock helps, because the wall stands at 50/s.

It gets worse if something slow stands between reading and saving. With the card payment inside, t is 20 + 160 = 180 ms, and the wall moves to 1 / 0.180 = 5.6 orders a second (calc). So the first question is always what happens *inside* t.

There are two ways through the wall: make t smaller, or have more roots. This is what they bring on a real database:

```text
$ python3 hot.py ceiling
20 buyers without a pause                          saved/s
lock 1 row, 20 ms of work inside                        40
the same, spread over 10 rows                          316
rule inside one UPDATE, 1 row                       10,271
rule inside one UPDATE, 10 rows                     35,848
```

The first row is the wall: 40 a second instead of 50, since 20 ms were again a little more. Ten rows bring 316 and not 400, because the 20 buyers choose their row at random, so that some rows have a line and others stand idle. The largest step is the third row: if the rule stands *inside* the `UPDATE`, nothing has to be carried to the program and back, and t is only the commit. The fourth row shows that both ways add up.

That third number is too good for a real shop. This laptop says "saved" before the data is safely on its disk, while a server waits for the disk, and often for a second server, and holds the row until then. If that takes 1 ms (typ), the wall is at 1 / 0.001 = 1,000/s.

| Cure, sorted by what it brings | Capacity for one product | What it costs |
|---|---:|---|
| **One row per piece**, and each buyer takes a free one | with 1,000 free rows 1,000 / 0.020 = 50,000/s. Something else gives in long before | many rows, and somebody has to refill them. [Shopify](#rc-20) does this |
| **Rule inside one `UPDATE`**, as the last statement before the commit | 1/t with t = the commit. If that takes 1 ms, 1,000/s | the rule must be a simple limit, and stock and order lie in the same database |
| **Split the stock into 10 parts**, each with its own row | 10 × 50 = 500/s, if buyers spread evenly | one part runs empty while others still have shoes. Then the program must ask the next part or move some |

And one that belongs to all three: **take the slow part out**. Reserve the shoes first, with an end after a few minutes. Then charge the card, without any lock. Then turn the reservation into a sale, or let it end. The payment can now take as long as it wants.

The park does the same: if one tree is always full, Emil and Ronja each get 100 of the 200 kilos. Nobody has to look at the other's board. But if each has 25 left, a child of 40 is turned away by both, although 50 kilos are free.

**Decision for the stock of a popular shoe**: the rule inside one `UPDATE`, last before the commit. With 1 ms per commit its wall is 1,000/s, more than 8 times the 116/s of the busiest day. With 5 ms it would be 200/s, which is still enough but no longer comfortable. So measure your commit first. **It loses** if a commit has to wait for a copy in another region: at 60 ms (typ) its wall is 1 / 0.060 = 17/s. Then split the stock as well: ten parts bear 167/s.

Sources: [[7]](#r7)

<a id="be-16"></a>
## `BE-16` Rules over All Rows
<!-- Bigger than One Root | Rules that no root sees | How a rule holds that no single aggregate can see -->
"No two customers have the same email address." Which root guards that? A root for one customer sees only itself. A root that holds all customers would be the counter for the whole park.

Asking first doesn't help either. Two servers ask "is ana@example.com free?", both hear yes, both save. It's the two hatches again, only that this time there's *no* row yet that could carry a version.

Three ways out:

1. **Let the database guard it.** A `UNIQUE` index has one place for each address. The second insert waits for the first, and when that one has committed, it gets the error `23505`. This is right as long as all customers lie in one database.
2. **Give the rule a root of its own.** A small aggregate whose ID *is* the address, `email:ana@example.com`, holding only the number of its owner. Whoever creates it first has it. This also works if customers are spread over many servers. Address and customer are then two aggregates, so take the address first and create the customer second. An address whose customer never came is given back after some minutes.
3. **Accept it and repair it.** If two people very rarely get the same nickname, write to one of them.

The second way is worth remembering for all rules that span many things. "A club spends at most $10,000 a month over all its orders" doesn't need an aggregate with all orders in it. It needs one small root, `budget of club 311 for December`, with two numbers: the limit and what's spent. Each order asks it for its amount, and gets 1 row or 0:

```sql
UPDATE club_budgets SET spent = spent + 400
WHERE club_id = 311 AND month = '2026-12' AND spent + 400 <= monthly_limit;
```

Order and club budget are two aggregates. If they lie in one database, saving both in one transaction is one of the honest exceptions of [SA-10](#sa-10), with the club's row as the last statement. If not, take the amount from the budget first and save the order second. An amount whose order never came is given back after some minutes.

**If a rule has no home, build it a small one.**

A rule between two rows that both sides only *read* is broken in the same way, and version numbers on each row don't notice, since each writer changes a different row. That's [write skew](../../../data-storage/isolation-locking/lost-updates-write-skew/README.md), and [BE-17](#be-17) shows it with our order.

<a id="be-17"></a>
## `BE-17` Window past the Root
<!-- Bigger than One Root |  | How a correct version check protects nothing -->
The version number lies on the root. So it only notices changes that *touch the root*. Three ways past it are common:

- **The script.** Somebody corrects prices with `UPDATE order_lines SET price = 420 WHERE price = 300`. Version 7 stays 7. A server that read before it now saves on top, and no condition fails. [BY-23](#by-23) lets you do it.
- **The library.** Many programs use a library that turns objects into rows, an **ORM**. It raises the version of the objects that it finds changed. If only a line has changed, the order's own row may stay as it was, and with it the version. The Java standard for this has a lock mode for exactly this case, `OPTIMISTIC_FORCE_INCREMENT`, which raises the version of the root although none of its own fields changed. Test yours: change one line in two sessions and see if the second one fails.
- **The second service.** Another team writes to the same tables. Their code knows the columns, not the rule.

**And what if two honest programs only add a line**, and nobody touches the root? Then no two of them ever change the same row. This is the program's own test with PostgreSQL 17. Both buyers read 1,500, both want to add $400, and Ronja commits first. The last column is what the lines add up to afterwards, and 2,300 is a broken budget:

```text
$ python3 levels.py
what both buyers do                isolation level  Emil         lines
insert a line, root untouched      READ COMMITTED   saved         2300
insert a line, root untouched      REPEATABLE READ  saved         2300
insert a line, root untouched      SERIALIZABLE     error 40001   1900
raise version where version = 7    READ COMMITTED   0 rows        1900
raise version where version = 7    REPEATABLE READ  error 40001   1900
FOR UPDATE, root untouched         READ COMMITTED   refused       1900
FOR UPDATE, root untouched         REPEATABLE READ  saved         2300
FOR UPDATE, then raise version     REPEATABLE READ  error 40001   1900
one UPDATE that sums the lines     READ COMMITTED   saved         2300
```

- **A new line alone** gets past `READ COMMITTED`, and past `REPEATABLE READ` too. Only `SERIALIZABLE` finds it: there PostgreSQL also remembers what each transaction has *read*, and ends one of the two with the error 40001. It works only if every writer uses this level, and if reading and saving lie in the same transaction. Then the program starts again, as with 0 rows.
- **Raising the version** makes both want the same row. That's enough at the lowest level already.
- **The key has a trap.** With `REPEATABLE READ` Emil waits for the key, gets it, and then still sees 1,500: his whole transaction looks at the data as they were at its first query, and that was before he waited. If Ronja also raises the version, he gets an error instead, and all is well.
- **One `UPDATE` that sums the lines** fails too. PostgreSQL looks at the locked row again after the wait, but not at the other table. The rule has to read a total that lies in the root's own row.

What closes the window: the total and the version lie on the root, and each honest change raises the version, also if the total stays the same. Only the order's program has the right to write to both tables (`GRANT`). And a query that runs every night compares the totals with their lines:

```sql
SELECT o.id, o.total, coalesce(sum(l.price), 0) AS lines      -- 0 for an order without lines
FROM orders o LEFT JOIN order_lines l ON l.order_id = o.id
GROUP BY o.id HAVING o.total <> coalesce(sum(l.price), 0) OR sum(l.price) > o.budget;
```

It should find nothing. If it finds a row, somebody came through the window.

Sources: [[3]](#r3)[[8]](#r8)

<a id="st-18"></a>
## `ST-18` What Size Costs
<!-- Storage | Loading and moving | What an aggregate of 4,000 lines costs with every small change -->
The second price of a large aggregate has nothing to do with collisions. Whoever changes one line loads all of them, every time.

![Time to load an order against its number of lines, for 1 to 10,000 lines. The curve with all lines rises in a straight line, the one for the root alone stays flat near zero. A mark at 100 lines shows Maré's limit](./figures/loading.svg)
*Figure 14: Up to Maré's 100 lines nobody notices the size. After that the time grows with every line, for a change to a single one. Measured by pg.py with PostgreSQL 17 on an Apple M1 Max, client and server on the same machine.*

```text
$ python3 pg.py load
lines  whole order ms  root only ms
    1            0.03          0.03
   10            0.04          0.04
  100            0.06          0.04
 1000            0.33          0.04
 4000            0.92          0.03
10000            2.17          0.04
```

A hundred lines cost 0.06 ms, 4,000 cost 0.92 ms, about 30 times as much as the root alone, and 10,000 cost 2.17 ms, about a tenth of our t of 20 ms. This is the smallest price there is: one fast machine, no network, and no program that makes 10,000 objects out of the rows. So for an order the size is no problem. For a list that grows for years it is, and it comes slowly.

Larger t means more collisions, so both prices multiply. And the total on the root is worth its 4 bytes: with it, `add_line` needs *no* line at all, only budget, total and version.

Two questions keep a size in check:

- **Does it have an end?** "Lines of an order" ends at 100, because the shop says so. "Messages of a chat" and "bookings of an account" never end. What grows for ever gets a root per part: per day, per month, or one per entry.
- **What is the largest one, not the usual one?** Vernon's team does this sum for a task list: 12 tasks with 12 estimates each make 144 small objects at most, and one change has to load 12 + 12 of them. After this sum they keep both in one aggregate for the time being.

Sources: [[4]](#r4)

<a id="st-19"></a>
## `ST-19` One Key, One Server
<!-- Storage |  | How an aggregate looks in three databases, and why it never lies on two machines -->
An aggregate is loaded, saved and moved as one piece. So a database can keep it in one place:

| | Order 8,414,126 is | Whole in one save by | Largest size |
|---|---|---|---|
| PostgreSQL | one row in `orders`, one per line in `order_lines` | a transaction | no practical limit, only time |
| MongoDB | one document with a list of lines in it | saving the document | 16 MiB per document |
| DynamoDB | one item | saving the item | 400 KB per item |

In DynamoDB, Amazon's database for keys and items, Emil's save looks like this. It's put together from the documentation, not recorded:

```http
POST / HTTP/1.1
Host: dynamodb.us-east-1.amazonaws.com
X-Amz-Target: DynamoDB_20120810.UpdateItem
Content-Type: application/x-amz-json-1.0

{"TableName": "orders",
 "Key": {"id": {"N": "8414126"}},
 "UpdateExpression": "SET #t = #t + :price, #v = #v + :one, #l = list_append(#l, :line)",
 "ConditionExpression": "#v = :seen AND #t <= :room",
 "ExpressionAttributeNames": {"#t": "total", "#v": "version", "#l": "lines"},
 "ExpressionAttributeValues": {":price": {"N": "400"}, ":one": {"N": "1"}, ":seen": {"N": "7"}, ":room": {"N": "1600"},
   ":line": {"L": [{"M": {"name": {"S": "balls"}, "price": {"N": "400"}}}]}}}
```

```http
HTTP/1.1 400 Bad Request
Content-Type: application/x-amz-json-1.0

{"__type": "com.amazonaws.dynamodb.v20120810#ConditionalCheckFailedException",
 "message": "The conditional request failed"}
```

- `"#v = :seen"` is the card, and the `400` is its "0 rows".
- `:room` is 2,000 − 400 = 1,600. The condition can compare but not add, so the program computes beforehand how full the order may be.
- **The failed save isn't free.** It uses up write capacity too, by the size of the item.
- **Each save pays for the whole item**, rounded up to the next 1 KB. A key gets at most 1,000 such units a second. An order with 100 lines of 100 bytes is 10 KB, so at most 1,000 / 10 = 100 saves a second (calc). Size lowers the wall here too.

**And then the shop outgrows one server.** Its orders are spread over several, which is called [sharding](../../../distributed-systems/shard-operations/choosing-a-shard-key/README.md). The cut goes between aggregates, never through one:

![Two servers. Server A holds three whole orders with numbers up to 8,000,000, each with its root and its lines. Server B holds three whole orders with higher numbers, among them 8,414,126 with its 5 lines](./figures/shards.svg)
*Figure 15: Root and lines share one key, so they always lie together. Adding a line never needs two servers.*

That's the deepest reason for "one transaction, one aggregate". Pat Helland described it in 2007 for systems that grow almost without end: a program can rely on changing one such unit at a time, which lives on a single machine at any moment, and never on changing two at once. He calls it an *entity*. Evans gives the same advice in his reference of 2015: use one boundary for transactions and for distribution, and keep an aggregate together on one server. Whoever kept to the rule can spread the data later without touching the code. Whoever saved order and points together has to find each such place first.

Sources: [[1]](#r1)[[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)[[13]](#r13)

<a id="rc-20"></a>
## `RC-20` Shopify's Reservations, 2026
<!-- Real Cases | Two reports | Why a stock of 50,000 pieces isn't one number -->
Shopify runs the shops of many merchants. While a customer pays, their pieces are reserved, so that nobody else can buy them. In May 2026 the company told how it moved these reservations.

**What could go wrong.** For years reservations lay in Redis, a fast store in memory, and the stock itself in MySQL. The last step, "paid, so take it off the stock", had to change both, and nothing could make that one step. Depending on the order, a piece could be sold and never taken off, or taken off and still reserved. The post doesn't say how often that happened.

**What happened inside.** One invariant lay in two databases. That's a tree with two boards. The obvious repair, one row per product with a quantity in MySQL, had been tried: a single row "couldn't handle the contention".

![Two pictures. Left, one row per product: buyer 1 has the row quantity 500, buyers 2 and 3 wait for it. Right, one row per piece: buyers 1, 2 and 3 each have a row of their own at the same time](./figures/unit-rows.svg)
*Figure 16: On the left everybody wants the same row. On the right each buyer takes the next row that is free, and nobody waits as long as there are free rows.*

**What was changed**, step by step:

| Decision in the report | Its number | In the words of this page |
|---|---|---|
| one row per piece. `FOR UPDATE SKIP LOCKED` passes over rows that somebody else holds | | many small roots instead of one popular one |
| not all pieces get a row, only a pool that's refilled from the stock | at most 1,000 per product and location. All would be 500,000 rows for a product with 50,000 pieces in each of 10 locations | the size gets an end. If the pool runs empty, one buyer refills it and the others wait |
| shop and product became part of the primary key, by which the table is sorted | 1 lock per piece instead of 2 | |
| isolation `READ COMMITTED` instead of MySQL's default | | no locks on the gaps where new rows are inserted |
| reserving and selling touch the two tables in the same order | | no two transactions that wait for each other |

Reservations and stock now lie in the same database, so one transaction covers both.

**What it was in the end.** The new version still stayed far below its goal. The queries were fast and the processors not full. The limit was the number of **connections** to the database: other parts of the checkout kept theirs too long. Cleaning up the checkout took 50 % of the reads and 33 % of the transactions off the main database. The company also raised a MySQL setting that had been chosen carefully years before, the number of threads that may work at once. Both together removed the limit. The post doesn't give the number of reservations a second.

In the park: Ronja no longer adds up kilos. There are numbered cushions, and each child takes a free one.

Sources: [[7]](#r7)

<a id="rc-21"></a>
## `RC-21` Flexcoin, March 2014
<!-- Real Cases |  | How thousands of requests at the same moment ended a company -->
Flexcoin called itself "the bitcoin bank". It kept bitcoins, a digital currency, for its customers, and they could send coins to each other inside it.

| When | What Flexcoin wrote on its page |
|---|---|
| 2 March 2014 | The company "was attacked and robbed of all coins in the hot wallet", the part that's connected to the internet: 896 bitcoins |
| 3 March | It can't cover the loss and closes at once. Coins in cold storage, which is offline, are given back |
| 4 March, update | A flaw in the front end made the size of the theft possible, in the code for transfers between customers |

**What happened inside**, by that update: somebody opened a new account and deposited coins. Then they sent thousands of transfer requests at the same moment, from one account to another, until the first was overdrawn, "before balances were updated". They repeated it through several accounts, with a growing amount, and withdrew the coins.

This is Flexcoin's own account. No police report or other investigation was opened for this page. The statement shows no code. With invented numbers, such a hole works like this:

```mermaid
sequenceDiagram
  participant A as Request 1
  participant K as Account X<br/>10 coins
  participant B as Request 2
  A->>K: how much is there?
  B->>K: how much is there?
  K-->>A: 10
  K-->>B: 10
  A->>K: 10 is enough, move 10 to Y
  B->>K: 10 is enough, move 10 to Y
  Note over K: X has -10, Y has 20
```
*Figure 17: Two requests are two hatches. Here somebody opened thousands of them on purpose. Numbers invented for this drawing.*

**The rule that was broken**, in the words of this page: an account is an aggregate, and its invariant is "never below zero". Any of the three ways of [SA-09](#sa-09) holds it, most simply one statement: `UPDATE accounts SET balance = balance - 10 WHERE id = 'X' AND balance >= 10`. Flexcoin didn't say whether its code had any of them.

**What changes in your head**: n × t says how often two people meet *by chance*. An attacker doesn't wait for chance. A gap of 20 ms that a shop hits only now and then is open to everybody who sends a thousand requests together. So for money and for stock, "seldom" isn't an answer.

In the park: thousands of children stand at thousands of hatches, and all of them step up on the word "now".

Sources: [[14]](#r14)

# Build your own
You build Ronja's hatch, then the second one, then the card with its number. Python 3.9 or later is enough. Put all files into one folder.

<a id="by-22"></a>
## `BY-22` A Root and a Race
<!-- Build Your Own | From one hatch to twenty | The smallest aggregate, and how two buyers break it -->
The first step has no database. One object, one rule, one door:

```python
# Step 1: a root that guards its lines
class OverBudget(Exception): pass

class Order:                                    # the root: the only door to the lines
    def __init__(self, number, budget, lines=()):
        self.number, self.budget, self._lines = number, budget, list(lines)

    @property
    def total(self):
        return sum(price for name, price in self._lines)

    def add_line(self, name, price):            # the hatch: the rule is checked here and nowhere else
        if self.total + price > self.budget:
            raise OverBudget(f"{self.total} + {price} = {self.total + price}, more than {self.budget}")
        self._lines.append((name, price))

CLUB = [("shoes", 300)] * 5                     # five lines of $300, like five children of 30 kg

if __name__ == "__main__":
    order = Order(8414126, 2000, CLUB)
    print("start:", order.total)
    for who, name in (("Mia", "jerseys"), ("Jon", "balls")):
        try:
            order.add_line(name, 400)
            print(f"{who} adds {name} for 400: total {order.total}")
        except OverBudget as why:
            print(f"{who} adds {name} for 400: refused, {why}")
```

```text
$ python3 step1.py
start: 1500
Mia adds jerseys for 400: total 1900
Jon adds balls for 400: refused, 1900 + 400 = 2300, more than 2000
```

With one counter all is well: Jon is refused. Now the order moves into a database (SQLite, which comes with Python), and each buyer gets a thread, a worker of their own that runs at the same time as the others. The gate, a `Barrier`, makes sure that all have read before the first one writes. So the bad moment, which would come once in a while, comes every time.

```python
# Step 2: the order lies in a database, and many buyers come at once
import os, sqlite3, sys, tempfile, threading
from step1 import CLUB, Order, OverBudget

NR = 8414126

def connect(path):
    return sqlite3.connect(path, timeout=30, isolation_level=None)     # no hidden transactions

def create(path):
    db = connect(path)
    db.executescript("""CREATE TABLE orders (id INTEGER PRIMARY KEY, version INTEGER NOT NULL, budget INTEGER NOT NULL);
                        CREATE TABLE lines (order_id INTEGER NOT NULL REFERENCES orders, name TEXT NOT NULL, price INTEGER NOT NULL);""")
    db.execute("INSERT INTO orders VALUES (?, 7, 2000)", (NR,))
    db.executemany("INSERT INTO lines VALUES (?, ?, ?)", [(NR, *line) for line in CLUB])
    db.close()

def load(db):                                   # the whole aggregate, and the version it had
    version, budget = db.execute("SELECT version, budget FROM orders WHERE id = ?", (NR,)).fetchone()
    lines = db.execute("SELECT name, price FROM lines WHERE order_id = ?", (NR,)).fetchall()
    return version, Order(NR, budget, lines)

def careless(db, name, price, all_have_read):
    version, order = load(db)
    all_have_read()                             # every buyer has read before the first one writes
    order.add_line(name, price)                 # the rule looks at MY copy
    db.execute("INSERT INTO lines VALUES (?, ?, ?)", (NR, name, price))
    return 0                                    # nobody told me to repeat

def round_of(buy, buyers, price=400):
    """All buyers at once, each with a thread and a connection of its own. Returns saved, refused, repeats, total."""
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "shop.db")
        create(path)
        gate, results = threading.Barrier(buyers), []
        def buyer(i):
            db = connect(path)
            try: results.append(("saved", buy(db, f"line of buyer {i}", price, gate.wait)))
            except OverBudget as why: results.append(("refused", getattr(why, "repeats", 0)))
            finally: db.close()
        threads = [threading.Thread(target=buyer, args=(i,)) for i in range(buyers)]
        for t in threads: t.start()
        for t in threads: t.join()
        assert len(results) == buyers
        saved = sum(kind == "saved" for kind, _ in results)
        db = connect(path); total = load(db)[1].total; db.close()
        return saved, buyers - saved, sum(n for _, n in results), total

def report(buy, buyers, rounds=10):
    broken = 0
    for _ in range(rounds):
        saved, refused, repeats, total = round_of(buy, buyers)
        broken += total > 2000
    print(f"{buy.__name__}: {buyers} buyers at once, last round: {saved} saved, {refused} refused, {repeats} repeats, total {total}")
    print(f"rule broken in {broken} of {rounds} rounds")

if __name__ == "__main__":
    report(careless, int(sys.argv[1]) if len(sys.argv) > 1 else 2)
```

```text
$ python3 step2.py 2
careless: 2 buyers at once, last round: 2 saved, 0 refused, 0 repeats, total 2300
rule broken in 10 of 10 rounds
```

```text
$ python3 step2.py 20
careless: 20 buyers at once, last round: 20 saved, 0 refused, 0 repeats, total 9500
rule broken in 10 of 10 rounds
```

Twenty buyers read 1,500, twenty find that 1,900 is fine, and 1,500 + 20 × 400 = 9,500. The rule in `add_line` ran twenty times and was right twenty times, about an old copy.

<a id="by-23"></a>
## `BY-23` The Card, the Key and the Window
<!-- Build Your Own |  | Two repairs, and one way to break them again -->
Now the card. `load` already returns the version. The save asks for it:

```python
# Step 3: the version number notices that somebody was faster
import sys
from step1 import OverBudget
from step2 import NR, load, report

def with_version(db, name, price, all_have_read):
    repeats = 0
    while True:
        version, order = load(db)
        if repeats == 0: all_have_read()
        try: order.add_line(name, price)
        except OverBudget as why: why.repeats = repeats; raise
        db.execute("BEGIN IMMEDIATE")           # root and line in one transaction, IMMEDIATE = with the lock from the start
        changed = db.execute("UPDATE orders SET version = version + 1 WHERE id = ? AND version = ?", (NR, version)).rowcount
        if changed == 1:                        # rowcount: how many rows fitted the condition
            db.execute("INSERT INTO lines VALUES (?, ?, ?)", (NR, name, price))
            db.execute("COMMIT")
            return repeats
        db.execute("ROLLBACK")                  # 0 rows: my copy is old. Read again, decide again
        repeats += 1

if __name__ == "__main__":
    report(with_version, int(sys.argv[1]) if len(sys.argv) > 1 else 2)
```

```text
$ python3 step3.py 2
with_version: 2 buyers at once, last round: 1 saved, 1 refused, 1 repeats, total 1900
rule broken in 0 of 10 rounds
```

```text
$ python3 step3.py 20
with_version: 20 buyers at once, last round: 1 saved, 19 refused, 19 repeats, total 1900
rule broken in 0 of 10 rounds
```

One buyer wins. The 19 others all find 0 rows, so there are 19 repeats, and all 19 are then refused by the rule itself. That's the slow motion of [CO-12](#co-12), twenty times.

The key instead of the card: lock first, then read.

```python
# Step 4: a lock lets only one buyer read at a time
import sys
from step2 import NR, load, report

def with_lock(db, name, price, all_are_here):
    all_are_here()
    db.execute("BEGIN IMMEDIATE")               # SQLite locks the whole file. PostgreSQL: SELECT ... FOR UPDATE locks one row
    try:
        version, order = load(db)               # read AFTER the lock, so the copy can't get old
        order.add_line(name, price)
        db.execute("INSERT INTO lines VALUES (?, ?, ?)", (NR, name, price))
        db.execute("UPDATE orders SET version = version + 1 WHERE id = ?", (NR,))
        db.execute("COMMIT")
    except BaseException:
        db.execute("ROLLBACK"); raise
    return 0

if __name__ == "__main__":
    report(with_lock, int(sys.argv[1]) if len(sys.argv) > 1 else 2)
```

```text
$ python3 step4.py 20
with_lock: 20 buyers at once, last round: 1 saved, 19 refused, 0 repeats, total 1900
rule broken in 0 of 10 rounds
```

The result is the same, with 0 repeats. But look at the comment: SQLite can only lock the *whole file*. That's the one counter for the park. In this toy nobody notices it, a shop with 46 orders a second would.

**Break it.** Somebody corrects the price of a shoe from 300 to 420, directly in the table of the lines:

```python
# Break it: somebody climbs in through the window
import os, sys, tempfile
from step2 import NR, connect, create, load
from step1 import OverBudget

def through_the_window(db):                     # a price correction by a script that knows only the table of lines
    db.execute("UPDATE lines SET price = 420 WHERE order_id = ? AND price = 300", (NR,))

def through_the_root(db):                       # the same correction, as a method of the order would do it
    version, order = load(db)
    new = sum(420 if price == 300 else price for _, price in order._lines)
    if new > order.budget: raise OverBudget(f"{order.total} would become {new}, more than {order.budget}")
    db.execute("BEGIN IMMEDIATE")
    if db.execute("UPDATE orders SET version = version + 1 WHERE id = ? AND version = ?", (NR, version)).rowcount:
        through_the_window(db)
    db.execute("COMMIT")

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "shop.db"); create(path); db = connect(path)
    change = {"window": through_the_window, "root": through_the_root}[sys.argv[1] if len(sys.argv) > 1 else "window"]
    try: change(db)
    except OverBudget as why: print("refused:", why)
    version, order = load(db); db.close()
    print(f"version {version}, total {order.total} of {order.budget}")
```

```text
$ python3 past_root.py window
version 7, total 2100 of 2000
```

```text
$ python3 past_root.py root
refused: 1500 would become 2100, more than 2000
version 7, total 1500 of 2000
```

Through the window the order costs 5 × 420 = 2,100, and the version is still 7. No server will ever notice. Through the root the same change is refused.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four questions with programs as answers -->
**1.** Twenty buyers want a line of $50 instead of $400. How many get it, with the version of step 3?

<details><summary>Answer</summary>

There's room for 2,000 − 1,500 = 500, so ten of them. Many have to try several times, but the end is always the same:

All four answers are in one file, which begins like this:

```python
# Answers to the exercises: python3 answers.py 1, 2, 3 or 4
import sys
from step1 import OverBudget
from step2 import NR, load, round_of
from step3 import with_version

def one():                                      # 20 buyers of $50 instead of $400
    saved, refused, _, total = round_of(with_version, 20, price=50)
    print(f"{saved} saved, {refused} refused, total {total}")
```

```text
$ python3 answers.py 1
10 saved, 10 refused, total 2000
```

</details>

**2.** Someone puts a call of 160 ms to the bank between reading and saving. From how many changes a second on do half of all attempts fail? And with t = 5 ms?

<details><summary>Answer</summary>

Half fail if n × t = 0.5, so n = 0.5 / t. With 20 + 160 = 180 ms that's 2.8 a second, with 5 ms it's 100. Halving t doubles what a root can bear:

```python
def two():                                      # when does every second attempt fail? n * t = 0.5
    for ms in (5, 20, 50, 180):
        print(f"{ms:>3} ms from reading to saving: half fail at {0.5 / (ms / 1000):.1f}/s, the wall is at {1 / (ms / 1000):.1f}/s")
```

```text
$ python3 answers.py 2
  5 ms from reading to saving: half fail at 100.0/s, the wall is at 200.0/s
 20 ms from reading to saving: half fail at 25.0/s, the wall is at 50.0/s
 50 ms from reading to saving: half fail at 10.0/s, the wall is at 20.0/s
180 ms from reading to saving: half fail at 2.8/s, the wall is at 5.6/s
```

</details>

**3.** Write the third way: one statement that checks the budget and changes the order, with no `if` in Python.

<details><summary>Answer</summary>

The sum of the lines stands in the condition. Nobody has to repeat, because reading and writing are one step:

```python
def one_statement(db, name, price, all_are_here):
    all_are_here()
    db.execute("BEGIN IMMEDIATE")               # line and check in one transaction
    changed = db.execute("""UPDATE orders SET version = version + 1 WHERE id = ?
        AND (SELECT sum(price) FROM lines WHERE order_id = orders.id) + ? <= budget""", (NR, price)).rowcount
    if changed: db.execute("INSERT INTO lines VALUES (?, ?, ?)", (NR, name, price))
    db.execute("COMMIT")
    if not changed: raise OverBudget("the budget is used up")
    return 0

def three():
    print("saved, refused, repeats, total:", *round_of(one_statement, 20))

```

```text
$ python3 answers.py 3
saved, refused, repeats, total: 1 19 0 1900
```

It works because SQLite locks the whole file before the statement looks at the lines. PostgreSQL locks only the order's row, and the sum comes from an older state: the last row of the table in [BE-17](#be-17) shows 2,300. There the total has to lie in that row, as in [SA-09](#sa-09).

</details>

**4.** Ronja and Emil each get half of the budget, $1,000, and $750 is used in each half. What happens to Mia's $400? Repair it without a common board.

<details><summary>Answer</summary>

$500 is left, and Mia is still refused, since no half has 400 left. Ronja has to borrow from Emil first. That's a change of *both* halves, so it needs a transaction, or two steps in the safe order: first take it away from Emil, then give it to Ronja. If the program dies in between, 150 are lost for a while, and the rule still holds.

```python
def four():                                     # the limit of 2,000 in two halves, 750 used in each
    halves = {"Ronja": [750, 1000], "Emil": [750, 1000]}
    used, limit = halves["Ronja"]
    print("left in both halves:", sum(l - u for u, l in halves.values()))
    print("Mia wants 400, Ronja has", limit - used, "->", "saved" if used + 400 <= limit else "refused")
    halves["Emil"][1] -= 150; halves["Ronja"][1] += 150           # Ronja borrows a part of Emil's limit first
    used, limit = halves["Ronja"]
    print("after borrowing 150 she has", limit - used, "->", "saved" if used + 400 <= limit else "refused")
    assert sum(l for _, l in halves.values()) == 2000

{"1": one, "2": two, "3": three, "4": four}[sys.argv[1]]()
```

The last line starts the answer whose number stands in the command.

```text
$ python3 answers.py 4
left in both halves: 500
Mia wants 400, Ronja has 250 -> refused
after borrowing 150 she has 400 -> saved
```

</details>

The other programs of this page: `python3 size.py table`, `check` and `clock` compute the tables of Level 3, `python3 pg.py race` and `load` need PostgreSQL 17, and so do `python3 levels.py` and `python3 hot.py attempts` and `ceiling`.

# Reference
To look something up, or to check what you remember.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference |  | Seven sentences that sound right -->
| What people say | What's true |
|---|---|
| "An aggregate is an object with everything that belongs to it" | It holds what one *rule* ties together. A customer has orders, and still they're two aggregates |
| "Larger is safer" | It's as safe as the right size, and slower: more collisions and more loading |
| "We check the rule in the code, so it holds" | In the race both checks were right. They were made on an old copy |
| "We use transactions, so it can't happen" | With `READ COMMITTED`, the default of PostgreSQL, two transactions can both read 1,500, and with `REPEATABLE READ` as well. A transaction alone isn't a lock. `SERIALIZABLE` finds the conflict, if every writer uses it |
| "The version protects the order" | Only against changes that touch the root's row |
| "0 rows means: show an error" | It means: read again and decide again. Often the second attempt succeeds |
| "The rest must be right at once too" | Ask the people who run the business. A delay of seconds is often fine |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The six sums, and the words of this page -->
| Question | Formula | Example |
|---|---|---|
| Share of attempts that fail | n × t | 46/s × 0.020 s = 92 % |
| Attempts per saved change | 1 / (1 − n × t) | 1 / 0.08 = 12.5 |
| The same, from the attempts a second (a), if nobody tries again | 1 + a × t | 1 + 103.1 × 0.0258 = 3.66 |
| Most changes a second at one root | 1 / t | 1 / 0.020 s = 50/s |
| Mean wait for a lock | n × t² / (2 × (1 − n × t)) | 46 × 0.0004 / 0.16 = 115 ms |
| With the limit in k parts | k / t | 10 / 0.020 = 500/s |

The first three hold if attempts come at random moments, the fifth if each holder keeps the lock for the same time t.

| Word | Meaning |
|---|---|
| **Aggregate** | group of data with common rules, changed and saved as one piece |
| **Aggregate root** | the one object of the group that code outside may use |
| **Contention** | many want the same row at the same moment |
| **Entity** | a thing with an identity of its own. For Helland: the same as an aggregate |
| **Invariant** | a rule that's true after every commit |
| **Optimistic locking** | the version: work first, check when saving |
| **Pessimistic locking** | the lock: reserve first, then work |
| **Repository** | loads and saves whole aggregates of one kind |
| **`SKIP LOCKED`** | take rows that nobody holds, and don't wait for the others |
| **Write skew** | two transactions read the same rows, change different ones, and break a rule together |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Eric Evans, "Domain-Driven Design Reference", March 2015, chapter Aggregates [link](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf) | `read` |
| <a id="r2"></a>2 | Vaughn Vernon, "Effective Aggregate Design, Part II: Making Aggregates Work Together", 2011: domain experts and delay, references by identity, rules three and four, reasons to break them [link](https://www.dddcommunity.org/wp-content/uploads/files/pdf_articles/Vernon_2011_2.pdf) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17 documentation, 13.2 Transaction Isolation [link](https://www.postgresql.org/docs/17/transaction-iso.html) | `read` |
| <a id="r4"></a>4 | Vaughn Vernon, "Effective Aggregate Design, Part III: Gaining Insight Through Discovery", 2011 [link](https://www.dddcommunity.org/wp-content/uploads/files/pdf_articles/Vernon_2011_3.pdf) | `read` |
| <a id="r5"></a>5 | PostgreSQL source, `htup_details.h`, tag REL_17_5 [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_5/src/include/access/htup_details.h) | `read` |
| <a id="r6"></a>6 | Vaughn Vernon, "Effective Aggregate Design, Part I: Modeling a Single Aggregate", 2011: the first two rules, Bill and Joe [link](https://www.dddcommunity.org/wp-content/uploads/files/pdf_articles/Vernon_2011_1.pdf) | `read` |
| <a id="r7"></a>7 | Emilie Noel, "We replaced Redis with MySQL for inventory reservations—and it scaled", Shopify Engineering, 12 May 2026 [link](https://shopify.engineering/scaling-inventory-reservations) | `read` |
| <a id="r8"></a>8 | Java EE 7 API, `LockModeType` [link](https://docs.oracle.com/javaee/7/api/javax/persistence/LockModeType.html) | `read` |
| <a id="r9"></a>9 | Pat Helland, "Life beyond Distributed Transactions: an Apostate's Opinion", CIDR 2007 [link](https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf) | `read` |
| <a id="r10"></a>10 | Amazon DynamoDB Developer Guide, read and write operations: what a write costs [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/read-write-operations.html) | `read` |
| <a id="r11"></a>11 | Amazon DynamoDB Developer Guide, constraints (item size), partition keys (1,000 write units a second), expressions [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Constraints.html) [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-design.html) [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html) | `read` |
| <a id="r12"></a>12 | Amazon DynamoDB Developer Guide, error handling (form of an error answer) and condition expressions (its message) [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Programming.Errors.html) [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html) | `read` |
| <a id="r13"></a>13 | MongoDB manual, limits and thresholds [link](https://www.mongodb.com/docs/manual/reference/limits/) | `read` |
| <a id="r14"></a>14 | Flexcoin, closing statement with its update of 4 March 2014, copy in the Wayback Machine [link](https://web.archive.org/web/20140306000000/http://flexcoin.com/) | `read` |
