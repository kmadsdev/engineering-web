<!-- AD-07.22 | deep | M -->
# Monolith
`AD-07.22` [System Design](../../README.md) › Architecture Styles › Single-Deployment Styles · about 69 minutes

One program does everything: it shows the shop, counts the stock, takes the order and books the money. It's built as one piece and brought to the customers as one piece. After this page you can say what a company gets for free that way, what breaks all at once, how to compute the day on which the program becomes too tight, and why that day has more to do with people than with computers.

**Needs**: nothing. **Leads to**: [Modular Monolith](../modular-monolith/README.md), [Microservices](../../distributed-styles/microservices/README.md), [Merge Queues](../../../devops-platform/continuous-integration/merge-queues/README.md), [Vertical vs Horizontal Scaling](../../scaling-techniques/vertical-vs-horizontal-scaling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Van with Everything Inside</a></td><td>What's so good about having everything within one step</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Coffee over the Switchboard</a></td><td>What one cup of coffee stops, and what it can't damage</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Second Van, Built Alike</a></td><td>How a van grows, although nothing in it can grow alone</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Sixty People at the Workshop</a></td><td>What gets tight first, and it isn't the engine</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Van to Web Shop</a></td><td>The same van as a program</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- One Program -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>One Program</h3>
    <h8>What you get for free</h8></td>
    <td nowrap><code>OP-06</code></td><td><a href="#op-06">In-Process Calls</a></td><td>What a call inside costs, and what it can't do wrong</td></tr>
    <tr><td nowrap><code>OP-07</code></td><td><a href="#op-07">One Transaction</a></td><td>How stock, order and payment change together or not at all</td></tr>
    <!-- Growth -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Growth</h3>
    <h8>More customers, more people</h8></td>
    <td nowrap><code>GR-08</code></td><td><a href="#gr-08">Identical Copies</a></td><td>How one program serves more customers than one server can</td></tr>
    <tr><td nowrap><code>GR-09</code></td><td><a href="#gr-09">Process Roles</a></td><td>One program that works as web server, worker and timer</td></tr>
    <tr><td nowrap><code>GR-10</code></td><td><a href="#gr-10">Release Queue</a></td><td>How long a finished change waits, for 14, 40 and 60 engineers</td></tr>
    <tr><td nowrap><code>GR-11</code></td><td><a href="#gr-11">Staying or Cutting</a></td><td>Which signs speak for a cut, and which only sound like it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Inside -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Inside</h3>
    <h8>One order, one crash</h8></td>
    <td nowrap><code>IN-12</code></td><td><a href="#in-12">Order 5001 in Slow Motion</a></td><td>What is left when the program dies in the middle of an order</td></tr>
    <tr><td nowrap><code>IN-13</code></td><td><a href="#in-13">What the Log Remembers</a></td><td>Why taking back half an order costs 34 bytes</td></tr>
    <tr><td nowrap><code>IN-14</code></td><td><a href="#in-14">Stack Trace against Six Logs</a></td><td>Why the night shift finds a mistake in one program sooner</td></tr>
    <!-- Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>Where one program really ends</h8></td>
    <td nowrap><code>LI-15</code></td><td><a href="#li-15">Shared Database Ceiling</a></td><td>Why more copies help, until all want the same row</td></tr>
    <tr><td nowrap><code>LI-16</code></td><td><a href="#li-16">Shared Failure Domain</a></td><td>How a small helper stops the checkout, and which walls help inside one program</td></tr>
    <tr><td nowrap><code>LI-17</code></td><td><a href="#li-17">Release Trains & Three Clocks</a></td><td>How long a train may get before it carries less, and what makes a release long</td></tr>
    <tr><td nowrap><code>LI-18</code></td><td><a href="#li-18">Two Versions Side by Side</a></td><td>Why "everybody gets the change at once" is not quite true</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Stack Overflow, 20 July 2016</a></td><td>How one post with 20,000 spaces switched off a whole site</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">GitHub's Trains, 2016 to 2023</a></td><td>Eight hours in a train, and what came after it</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Netscape's New Beginning, 1998 to 2002</a></td><td>What it costs to replace a program instead of repairing it</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>One file, one database</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Shop in Four Steps</a></td><td>From three functions to a program with three roles</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It & Measure It</a></td><td>A comment with 20,000 spaces, and the checkout next to it</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four questions with programs as answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>"It doesn't scale" and six other claims, each with a number</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The sums of the page with one worked example each</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A family in a camper van. No computer needed.

<a id="id-01"></a>
## `ID-01` Van with Everything Inside
<!-- The Idea | A scene | What's so good about having everything within one step -->
Oskar and Leni travel in a camper van, with their daughter Pia and a dog called Waffle. The van is kitchen, bedroom and car in one.

![The open back of a silver camper van at a desert lake. Inside are a bed with pillows, a folding table and crates. Water canisters, a cool box and a pair of sandals still stand on the sand](./figures/camper-van.jpg)
*Figure 1: One vehicle with a bed, a table and boxes full of things. Look at the right: the water, the cool box and the sandals are still outside, so nobody drives off yet. Oskar's van is invented, this one stood at a lake. Photo: Daniel Schwen, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Camper_Van.jpg). Scaled down.*

Much of what makes this life easy is so ordinary that nobody mentions it:

- **Everything is one step away.** Oskar stands at the stove and needs the milk. He turns around. He doesn't write to the fridge, he doesn't wait for an answer, and he needs no address for it.
- **They leave together or not at all.** Before Leni turns the key, everything has to be in: the table, the chairs, the dog. There's no moment on the road in which the table is already in the next town and the dog isn't.
- **There's one of each to look after.** One engine, one key, one insurance.

![A camper van cut open. Bed, stove, fridge, cupboard and switchboard stand within one step, with Oskar, Leni, Pia and the dog Waffle. One engine and one key move all of it](./figures/van.svg)
*Figure 2: Nothing in here has an address, because nothing is far away.*

<a id="id-02"></a>
## `ID-02` Coffee over the Switchboard
<!-- The Idea |  | What one cup of coffee stops, and what it can't damage -->
One morning they pack for the next campsite. It wants its money in advance, so Leni pays for pitch 14 by phone. Then the table goes in, then the dog. Oskar puts his cup down for a second, on the cupboard above the switchboard.

![Four pictures of a small camper van. Leni pays for pitch 14 by phone while table and dog stand outside. Oskar has put the table in. The dog is in too, and a cup of coffee runs over the switchboard: light, stove and engine are out. That evening table and dog are outside again, and pitch 14 is still paid](./figures/coffee.svg)
*Figure 3: The van stops as a whole. But no piece of the family is left behind on the road.*

Look at it from two sides.

**The bad side**: coffee has nothing to do with the engine. Still the engine is dead, and the light, and the stove. They all hang on one switchboard, so one cup reaches them all.

**The good side**: nothing is half done. The key was never turned, so the family simply isn't gone. In the evening the table stands outside again, as it did in the morning, and they eat. They don't have to search for anything.

One thing doesn't go back by itself: the money for pitch 14. It lies with *somebody else*, far away, and the campsite knows nothing about coffee. Leni has to call again and ask for it.

<a id="id-03"></a>
## `ID-03` Second Van, Built Alike
<!-- The Idea |  | How a van grows, although nothing in it can grow alone -->
People at the campsites love the waffles that Oskar bakes, and the family makes a business out of them. Soon the line in front of the one stove is too long.

They don't need a second engine and they don't need a second bed. They need a second stove. But a stove alone can't drive to a campsite. So they buy a second van, *built exactly like the first*, with everything in it, also the things that nobody asked for. Then a third and a fourth.

![Four camper vans that are built alike. Coffee runs over the switchboard of the second one, and it stands still. The other three go on baking, and all write into one cash book](./figures/vans.svg)
*Figure 4: More of the same van, and still only one cash book.*

That's a waste, and it works very well:

- Four vans bake four times as many waffles.
- If coffee runs over one switchboard, three go on baking.
- Whoever can work in one of them can work in all of them.

What all vans share is the cash book at home, in which every sale and every sack of flour is written down. A second book would be no help: then nobody would know what's really left. So everybody writes into the same one, and remember it for later, because this is where the vans can get in each other's way.

<a id="id-04"></a>
## `ID-04` Sixty People at the Workshop
<!-- The Idea |  | What gets tight first, and it isn't the engine -->
The vans stay equal only if every change is made in all of them. So the business has a rule. A new shelf, a new lamp or another color goes into the workshop first, where somebody builds it in and tries out *the whole van*: does it still drive, does the stove still burn? That takes half an hour. Then all vans get it. One change after the other, so that everybody knows whose shelf it was if something rattles. One in twenty does go wrong, and then the workshop is blocked for two more hours.

The workshop is open 40 hours a week. With the blocked hours counted in, it manages about 67 changes. Each person in the business has three ideas in two weeks. With 14 people, that's 21 changes a week, and nobody thinks about the workshop.

Then there are 60 people. They aren't slower or more careless than the 14, and each of them still has three ideas in two weeks. Together that's 90 changes a week, for a workshop that manages 67. The other 23 are left over, and next week 23 more.

![Two pictures of the same workshop, which can test 67 changes a week. With 14 people, one lamp waits in front of it. With 60 people a long line of lamps, shelves and colors waits, and 23 more are left over each week](./figures/workshop.svg)
*Figure 5: The engine is as strong as ever. What's full is the door through which every change has to go.*

Whoever wants to paint a cupboard now waits for somebody else's lamp. It sounds like a reason to give up the vans. But look at what's really too small: neither the vans nor their engines, but the one workshop, and the rule "one at a time". So the first cure is cheap: up to four changes go in together and share one test.

![The changes of the sixty people, now in groups of four. The workshop tests four changes at a time and can do 184 a week, so the line stays short](./figures/together.svg)
*Figure 6: Same workshop, same people. The price is a search among four, when a test fails.*

There's a second cure, which is much bigger: no longer one kind of van, but a house for each trade, with a workshop of its own. Greta has done it with her restaurant, and she tells that side of the story in [Microservices](../../distributed-styles/microservices/README.md): what it costs when the milk isn't one step away any more, but at the other end of a hall.

<a id="id-05"></a>
## `ID-05` From Van to Web Shop
<!-- The Idea |  | The same van as a program -->
A web shop can be built like the van. One program shows the pages, knows the stock, writes the orders and books the payments. Such a program is called a **monolith**, from the Greek for "a single stone".

![Nine things of the van and what each is in the program: the table is one stove out of the stock, the dog is the order, the call to the campsite is asking the bank, a step is a function call, the key is the commit, coffee is a crash, a second van is an instance, the cash book is the database, the workshop is the pipeline](./figures/mapping.svg)
*Figure 7: On the left what you've seen, on the right what engineers call it. The words on the right stand in the table below.*

Now it's Oskar's turn to be a customer. After the coffee he needs a new camping stove, and he orders one in a web shop, for 49.00. The shop's program asks his bank to set the money aside. That's Leni's call to the campsite. It takes one stove from the stock, that's the table. It writes his order, that's the dog. If it falls over at this moment, the stove is back in the stock and the order was never there. Only the bank still keeps 49.00 aside, and somebody has to tell it.

| Word | In the scene | In plain words |
|---|---|---|
| **Monolith** | the van | one program that does everything and is brought to the customers in one piece |
| **Function call** | one step to the fridge | one part of the program asks another part, without leaving the program |
| **Transaction** | everything is in before the key turns | several changes that count together or not at all |
| **Crash** | coffee over the switchboard | the program stops at once, with everything that it was doing |
| **Instance** | a second van, built alike | one more copy of the whole program, running at the same time |
| **Database** | the cash book at home | the place where all copies write down what must not be lost |
| **Pipeline** | the workshop | builds and tests the program after each change, and brings it to the customers |
| **Release** | the change goes into all vans | a new version of the program begins to work |

**Where the picture stops being true.** A second van costs as much as the first and is delivered in months. A second copy of a program starts within a minute, and you can throw it away in the evening. A van with coffee in it stands still for the whole day, while a program that falls over is started again within seconds. And nobody sees four changes in one van as clearly as you'd like: in a program they can disturb each other in places where nobody looks.

**Where you've met it.** Many programs on your own computer are monoliths: if one corner of your word processor crashes, the whole window is gone, and with it the text that you hadn't saved. Websites as well: Stack Overflow, where programmers ask each other questions, was asked for a page or a piece of a page 209 million times on one day in February 2016, and one program did most of that work. And perhaps you know the other side from work: a form that can only be changed when everybody else's changes are ready too.

**In one breath**: a monolith is one program that does everything, so its parts talk to each other instantly, and an order is either complete or it never happened. It grows by running the whole program several times. What gets tight first is usually not the computer but the one door through which everybody's changes have to go.

Sources: [[15]](#r15)

How long is one step in numbers, how many people fit in front of that door, and how would you notice that it's time for something else?

# Level 2: How it works
The web shop in which Oskar orders his stove is called Maré. It's invented, and it's built like his van. In 2021 it's one program, written by 14 people, and it takes 100,000 orders on an ordinary day. In [Microservices](../../distributed-styles/microservices/README.md) you meet the same shop some years later, with ten times as many orders and 40 people.

These words come up all the time from here on:

- A **server** is a computer that answers others over a network. A **request** is one question to it, for example "show me this page" or "buy this".
- A **process** is a program while it runs, with its own piece of memory. If it crashes, everything in this memory is gone. Other processes don't notice.
- A **core** is the part of a processor that works on one thing at a time. A server with 4 cores can compute 4 things at once.
- A **load balancer** stands in front of several equal servers and gives each request to one of them. It asks each of them every few seconds whether it's still well. That's the **health check**.
- A **database** keeps data in tables on a disk. One line of a table is a **row**, and an instruction to the database is a **statement**. **PostgreSQL** is a widely used database.
- A **connection** is an open line from a process to the database. It costs memory on the other side, so a database allows only a certain number of them.
- A **commit** is the moment from which the changes of a transaction count, also after a crash. The opposite is a **rollback**: everything since the beginning is dropped.
- A **lock** keeps a row for one transaction. Whoever wants to change the same row waits until that transaction has ended.
- **ms** is a millisecond, a thousandth of a second. **ns** is a nanosecond, a millionth of a millisecond.

![Oskar's request goes to a load balancer, which picks one of four servers. Each runs the whole program with stock, orders and payment inside. web-2 asks the bank and then writes to the one PostgreSQL](./figures/parts.svg)
*Figure 8: Four vans and one cash book. Every server can do everything, and every order ends in the same database.*

The way of Oskar's order, number 5001:

1. Oskar clicks "Buy". The request arrives at the **load balancer**.
2. It chooses **web-2**, one of the four servers. The program there checks the address, computes price and tax, and notes in the database that attempt 5001 begins.
3. It asks the **bank** to set 49.00 aside. The bank is another company, so this is the only long way of the whole order.
4. In **one transaction** it lowers the stock, writes the order and writes the payment. With the commit all three count, and Oskar sees "Thank you".

In the food hall of the other page, three programs with three databases do the work of steps 2 to 4. Here it's one program and one commit. That is the difference between the two pages.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| People | 14 engineers in 2021. The page asks what happens with 40 and with 60 | set |
| Program | 220,000 lines, 40 MB when it's built | set |
| Orders | 100,000 on an ordinary day, that's 1.2/s on average. In the busiest hour of the year 11.6/s, ten times as many | set, a tenth of the later shop |
| Page views | 900/s on the strongest evening of an ordinary week, 8 ms of one core each | set |
| Servers | 4, each with 4 cores and 16 GB of memory, $0.192 an hour | set |
| Processes | 4 on each server for customers, 16 in all, and 5 more for work in the background. 400 MB each, with up to 5 connections to the database | set |
| Oskar's order | 20 ms of own work, 160 ms for the bank, 0.5 ms per statement with its answer, and 5 ms more until a commit is safely on disk | set |
| Product 77 | the camping stove, in 5 % of all orders | set |
| One function call | 2 ns | set |
| One call to another program over the network | 0.5 ms with its answer | set |
| Changes | 1.5 per engineer and week, in 40 working hours | set |
| One release | 30 min: build 4, tests 18, new version on 4 servers 8 | set |
| Bad releases | 1 in 20. It blocks the pipeline for 120 min more | set |
| One hour of an engineer | $100, 160 hours a month | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Release, bad releases and changes are the same as in Microservices, so that the two pages can be compared.

<a id="op-06"></a>
## `OP-06` In-Process Calls
<!-- One Program | What you get for free | What a call inside costs, and what it can't do wrong -->
Oskar turns around, and there's the milk. In the program, that's one line:

```python
take_stock(db, product)
```

The processor jumps to another place in the same memory and comes back. That takes about 2 ns. The same question to another program, over the network and back, takes 0.5 ms, which is 500,000 ns / 2 ns = **250,000 times as long** (calc). If the step to the fridge took one second, the other way would take almost three days.

For a single order, half a millisecond doesn't matter much. What matters more is everything that this line *doesn't* need:

| Question | Inside one program | Between two programs |
|---|---|---|
| Where is the other part? | known from the start, it's in the same program | an address that can change |
| How long do I wait? | until it's done, there's no silence | a time limit that somebody has to choose |
| Did it happen? | it returned or it threw an error | perhaps, if the answer was lost |
| Does the other side understand me? | both sides are from the same version | an old and a new version can meet |
| May this question be asked? | yes, it's my own code | the other side has to check who's asking |

**A rename is one change.** Somebody wants `take_stock` to be called `reserve`, because it's a better word. In one program they change the function and all its callers in one go, the tests run, and it's done in an hour. If the callers live in other programs, with other owners, the old name has to go on working until the last caller has changed. That's three releases instead of one, spread over weeks. So a young program, in which half of the names are still wrong, is easiest to repair in one piece.

One thing isn't covered by this: a column in the *database*. A release reaches one server after the other. If the new program renames the column, the old one, still running next door, asks for a name that no longer exists. Level 3 shows the way around it.

<a id="op-07"></a>
## `OP-07` One Transaction
<!-- One Program |  | How stock, order and payment change together or not at all -->
The key turns only when table, chairs and dog are in. In the database the key is the word `COMMIT`:

```sql
CREATE TABLE stock (product int PRIMARY KEY, pieces int CHECK (pieces >= 0));   -- once, long ago

BEGIN;
UPDATE stock SET pieces = pieces - 1 WHERE product = 77;
INSERT INTO orders (id, product) VALUES (5001, 77);
INSERT INTO payments (order_id, cents) VALUES (5001, 4900);
COMMIT;
```

Until the last line, nobody else sees any of it. If the program dies in between, the database drops everything since `BEGIN`. The same happens if the stock would fall below zero, but only because of the `CHECK` in the first line. It's a rule that the database applies to every change of the table: `pieces` may never be less than 0, and a statement that breaks the rule fails. Without it, the database sells the sixth of five stoves and commits. This property is called [atomicity](../../../data-storage/acid/atomicity/README.md), and you get it for free as long as all three tables lie in *one* database. With three programs and three databases you have to build it yourself, out of steps that take each other back. The other page needs a good part of its Level 3 for that.

**What never belongs between `BEGIN` and `COMMIT`: a question to somebody outside.** There are two reasons.

- **The database can't take it back.** A rollback puts the stove back on the shelf. It doesn't reach into the bank. So the program notes the attempt *first*, then asks the bank, then opens the transaction. If something goes wrong, the note says what has to be cleared up.
- **Everybody else waits.** From the `UPDATE` to the `COMMIT`, the row of product 77 is locked. That's 6.5 ms. With the bank in the middle it would be 6.5 + 160 = 166.5 ms.

What do these milliseconds mean? Only one order at a time can hold the row. So product 77 can be sold at most 1,000 / 6.5 = 154 times a second, or with the bank inside 1,000 / 166.5 = **6 times a second**. In 2021, in the busiest hour, 5 % of 11.6 orders are 0.58 a second, so both versions work, and nobody notices the mistake. With ten times as many orders it's 5.8 a second for a door that lets 6 through: 97 % busy, and a long line. The mistake is made in a small shop and found in a big one.

<a id="gr-08"></a>
## `GR-08` Identical Copies
<!-- Growth | More customers, more people | How one program serves more customers than one server can -->
A second van, built alike. If 900 pages a second need 8 ms each, then 900 × 0.008 = 7.2 cores are busy. On the busiest day of the year, suppose that 2.5 times as many people come. Then it's 18.

| | Servers | Cores | Busy | How busy |
|---|---:|---:|---:|---:|
| Strong evening | 4 | 16 | 7.2 | 45 % |
| The same, one server has failed | 3 | 12 | 7.2 | 60 % |
| Busiest day of the year | 4 | 16 | 18 | 113 %, the shop falls over |
| The same, with four more servers | 8 | 32 | 18 | 56 % |

The answer to the third row is one number in a configuration: eight servers instead of four, for that week. The four more cost $0.192 × 24 × 7 = $32 each.

Three conditions make this possible:

1. **No server remembers anything that the others need.** The shopping cart lies in the database, or in a store that all servers share. Otherwise a customer whose next request lands on web-3 has an empty cart. How to do this is worked out in [Stateless vs Stateful Services](../../core-trade-offs/stateless-vs-stateful-services/README.md).
2. **The load balancer knows who's well.** It stops sending requests to a server that doesn't answer its health check. What this check asks matters more than it seems: in a real case below, it switched off a whole site.
3. **The database can carry them all.** Each process brings its own connections, up to 21 × 5 = 105 today, and 80 more with eight servers. PostgreSQL usually allows 100 if nobody changes that in its configuration file, and keeps 3 of them for its administrators. [[1]](#r1) So on a day on which all processes are busy, the shop can already run out. That's a frequent surprise: the first thing that stops you from adding servers is a number in a file. The cure is a [connection pool](../../../data-storage/query-performance/connection-pooling/README.md), a small program in front of the database. It keeps a few dozen lines open and lends one to a process only for the milliseconds of a transaction.

**The waste is real, but look at its size.** To have more of the checkout, you also start more of the search, the reports and the help pages. For ordinary code that costs memory: 16 × 400 MB = 6.4 GB, over four servers with 64 GB together. That's hardly worth a thought. It's another matter if one part needs 12 GB in every process, for example a search index. The next topic has the first answer to that.

<a id="gr-09"></a>
## `GR-09` Process Roles
<!-- Growth |  | One program that works as web server, worker and timer -->
Four vans are built alike, but they don't all have to do the same. One bakes, one only delivers flour, and one drives to the bank on Mondays.

A program can be started the same way in different **roles**. The code is the same, the release is the same, only the first word of the command differs:

```mermaid
flowchart LR
  A["one build<br/>of the shop"] -->|"shop web"| W["16 processes<br/>answer customers"]
  A -->|"shop worker"| K["4 processes<br/>send mail and receipts"]
  A -->|"shop timer"| T["1 process<br/>asks what is due"]
  W --> D[("PostgreSQL")]
  T --> D
  D --> K
```
*Figure 9: One release, three jobs. The worker takes its tasks out of the same database into which the others write them.*

- **web** answers customers. It must be quick, so it leaves everything that can wait to somebody else.
- **worker** does what can wait: the mail, the receipt, the smaller pictures of a new product. If it falls behind, no customer stands in line.
- **timer** starts what's due: the report on Monday, and clearing up attempts whose order never came.

The way of a task is the nicest part. The web process writes the task "receipt for order 5001" *in the same transaction* as the order. So there's never an order without its task, and never a task without its order. Between two programs with two databases you need a pattern of its own for this, the [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).

Roles are recommended by the [Twelve-Factor App](../../code-organization-styles/twelve-factor-app/README.md), a well-known list of rules for programs on the web: each kind of work becomes a "process type" that can be multiplied alone. [[2]](#r2) They solve two problems without a single new network call:

- **Different needs.** Start two groups of `web`, let one of them answer only searches, and let only that one load the 12 GB index.
- **Different dangers.** If a huge picture makes a worker run out of memory, the worker dies and the checkout goes on.

**Two limits.** All roles still share the release and the database. And a worker can die after it has sent the mail and before it has noted that. Then the next one sends it again, so a task has to be harmless when it's done twice: [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

<a id="gr-10"></a>
## `GR-10` Release Queue
<!-- Growth |  | How long a finished change waits, for 14, 40 and 60 engineers -->
Now to the door of the workshop. Releases go one after the other: if two changes went out together and something broke, nobody would know at once which one it was.

A release takes 30 minutes. One in 20 is bad and blocks the pipeline for 120 more. On average that's 30 + 0.05 × 120 = **36 minutes** per change. A week has 40 × 60 = 2,400 minutes, so 2,400 / 36 = **67 changes** fit in, the bad ones counted too. At 1.5 changes each, that's the work of 44 people.

```text
$ python3 release_queue.py
engineers  changes/week  pipeline busy  wait in line   simulated
       14            21            32%       13 min       13 min
       30            45            68%       57 min       57 min
       40            60            90%      248 min      244 min
       60            90           135%   grows by 23 changes a week

...
```

Read the column "wait in line". It says how long a *finished* change waits before its release even begins. With 14 people it's 13 minutes. With 40, still below the limit, it's more than four hours. And with 60 the line has no end: each Friday 23 more changes stand there than the Friday before.

Why so long, when the pipeline still has free time? Because changes don't come in a neat order. Three arrive on Tuesday at ten, and one of them is bad. The formula for such a line, worked out for 40 people with their 60 changes a week, is

> wait = changes per minute × mean of (duration²) / (2 × free share of the time)
>
> = 60 / 2,400 × 1,980 / (2 × 0.1) = 247.5 minutes

Piece by piece:

- **Changes per minute**: 60 changes in 2,400 minutes.
- **The mean of the squares**: 0.95 × 30² + 0.05 × 150² = 1,980. Squares, because a long release hurts twice: more changes arrive while it runs, and each of them waits longer.
- **The 2**: whoever arrives in the middle of a release has, on average, half of it still to wait.
- **The free share**: the pipeline works 60 × 36 = 2,160 of the 2,400 minutes. That leaves 240, a tenth, 0.1. A line can only get shorter in free time, so this number stands below. With half the free time, you wait twice as long.

If you'd rather not compute, remember the last sentence. The program also plays the weeks through with random arrivals, and that's the last column of its table. More about this curve in [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md).

![Waiting time against the number of engineers. One change at a time: 13 minutes with 14 engineers, 4.1 hours with 40, without end from 45 on. With trains of up to four changes it's 38 minutes with 60 engineers](./figures/wait.svg)
*Figure 10: The blue line is what people mean when they say "we've become slow". The orange one is the same program with the same people. Computed by release_queue.py from the set values, a model and not a measurement.*

40 people is where you meet Maré on the other page, and its 248 minutes are these. Three cures leave the program in one piece. This is what each of them makes out of the 67:

| Cure | Changes a week | 60 people with 90 changes wait |
|---|---:|---:|
| **Trains**: up to 4 changes share one release | 184 | 38 min |
| **Quicker tests**: the 18 minutes run on 4 machines at once, so a release takes 4 + 4.5 + 8 = 16.5 min | 107 | 143 min |
| **Fewer bad ones**: 1 in 50 instead of 1 in 20 | 2,400 / (30 + 0.02 × 120) = 74 | no end |

The model has a gap that you should know: it lets everybody work on without a break. In real life people start something new while they wait, and a week later they have to remember what the old change was about. That cost isn't in the minutes.

<a id="gr-11"></a>
## `GR-11` Staying or Cutting
<!-- Growth |  | Which signs speak for a cut, and which only sound like it -->
When should Oskar give up the van? Not when it's full of coffee, and not when the stove is too small. When people wait for each other more than they work, and the cheap cures are used up.

```mermaid
flowchart TB
  Q1{"Do finished changes wait<br/>for each other for hours?"} -->|no| STAY["Stay. Look again<br/>when the team has doubled"]
  Q1 -->|yes| Q2{"Trains, quicker tests,<br/>modules: all done?"}
  Q2 -->|no| DO["Do these first"]
  Q2 -->|yes| Q3{"Is there a part that rarely<br/>changes together with the rest?"}
  Q3 -->|yes| CUT["Cut out this one part"]
  Q3 -->|no| MOD["Draw better borders<br/>inside first"]
```
*Figure 11: Every way through this picture begins with a measurement, how long a finished change waits, and not with an opinion.*

| What you hear | What it's a sign of | First answer |
|---|---|---|
| "The servers are full" | too few copies | more copies, or a quicker page |
| "The database is full" | too many or too long statements | shorter transactions. A second database that follows the first and answers questions. A [cache](../../caching-strategies/cache-aside/README.md), which keeps frequent answers in memory. Services alone don't make a statement cheaper |
| "Nobody understands this code" | missing borders | a [Modular Monolith](../modular-monolith/README.md): still one program, with checked borders inside |
| "We wait half a day for each release" | the queue | trains and quicker tests, then a cut |
| "One part needs 12 GB, or a graphics card, or may be seen by few people only" | really different needs | a role of its own, then a cut around exactly this part |

**The bill for 14 people.** Four servers cost 4 × 0.192 × 730 hours = $561 a month. 14 engineers cost 14 × 160 × $100 = $224,000. So nearly all of the money is people, and the question is what they spend their hours on. On the other page, twelve services need the work of about 4.2 people just to stay alive. Out of 40 that's a tenth. Out of 14 it would be 4.2 / 14 = **30 %**, or $67,200 a month, to cure a wait of 13 minutes that nobody has complained about. What the other page does recommend from about ten people on are checked borders *inside* the one program. They cost hardly anything, and a later cut runs along them.

**What a cut is**: one part, for example the search, becomes a program of its own, with its own pipeline and its own data. Where the shop called a function before, it now sends a question over the network.

How do you leave, if you must? Not with a new program that replaces the old one on a certain day. Piece by piece, while the old one goes on working: [Strangler Fig](../../system-evolution/strangler-fig/README.md). The last case of this page shows what the other way costs.

So far the van was locked, the key turned and everything went well. What does the database really do in the milliseconds in which the coffee runs?

# Level 3: Under the hood
One morning in the van, millisecond by millisecond. Then the places at which one program really ends.

<a id="in-12"></a>
## `IN-12` Order 5001 in Slow Motion
<!-- Inside | One order, one crash | What is left when the program dies in the middle of an order -->
On the campsite nothing was lost, because the key had never been turned. Here are the same four pictures of the comic again, with real times. Oskar buys the stove, and web-2 dies in the worst moment: the stock is already lower, the order is written, the payment isn't.

![Seven steps. web-2 notes attempt 5001, the bank sets 49.00 aside, the stock goes from 5 to 4 and is locked, order 5001 is written, web-2 is killed, the database goes back to 5 stoves and no order, and later the timer has the 49.00 released](./figures/order.svg)
*Figure 12: The database clears up within a millisecond. The bank on the left has to be told. Times from order_time.py, set values.*

| Time | What happens | In the van |
|---:|---|---|
| 25.5 ms | web-2 has checked address and price. Its note "attempt 5001 begins" is on disk | not in the comic: Leni writes "pitch 14" on a piece of paper |
| 25.5 to 185.5 ms | The bank sets 49.00 aside. No lock is held | Leni's call to the campsite |
| 186.5 ms | `BEGIN` and `UPDATE`: the stock goes from 5 to 4, and the row of product 77 is locked | the table goes in |
| 187.0 ms | `INSERT`: order 5001 is written. Only web-2 can see it | the dog goes in |
| **187.3 ms** | **web-2 is killed.** The payment was never written and `COMMIT` never sent | coffee |
| about 187.6 ms | The connection closes. The database rolls back and lets the lock go: 5 stoves, no order | that evening the table is outside again |
| up to 15 min later | The timer finds an attempt without an order and has the 49.00 released | Leni calls the campsite |

Without the crash, the payment is written at 187.5 ms, and at 193.0 ms the commit is on disk. Oskar sees "Thank you" a moment later.

**Three questions that a strong colleague asks here.**

- **What if web-2 dies *after* the commit, but before Oskar gets his answer?** Then the order counts, and Oskar sees an error. If he clicks again, he must not get a second stove. So the page with the "Buy" button gets a long random key when it's shown, and sends it with every click. web-2 stores this key with attempt 5001, in a column in which no key may occur twice. The second click finds it, and gets the answer of attempt 5001 instead of a stove. One program doesn't save you from this, because the way to Oskar's browser is a network too. More in [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).
- **What if the timer is quicker than a slow web-2?** Both want to finish attempt 5001, one with "sold" and one with "given back". So both change the row of the attempt only if it still says "begun", and web-2 does it in the same transaction as the order. One of them wins, the other one stops. Exercise 3 builds this.
- **What if not the program dies, but the whole server loses its power?** Then nobody closes the connection. PostgreSQL waits for the next statement of a client that no longer exists, *and keeps the lock*. By default, Linux only begins to check a silent connection after two hours [[3]](#r3), and the setting that ends such sessions, `idle_in_transaction_session_timeout`, is off. [[4]](#r4) For so long nobody could buy a camping stove. Set it to a few seconds: no healthy transaction of this shop pauses longer than a millisecond.

<a id="in-13"></a>
## `IN-13` What the Log Remembers
<!-- Inside |  | Why taking back half an order costs 34 bytes -->
How does the database put the table back outside? It doesn't. That's the elegant part.

PostgreSQL writes every change into a log before it changes the tables on disk, the [write-ahead log](../../../data-storage/engine-internals/write-ahead-log/README.md). The program `crash.py` plays our morning on a real PostgreSQL 17. web-2 lowers the stock and writes its order. web-3 wants a stove at the same moment. Then web-2 is killed with `SIGKILL`, a signal against which no program can defend itself.

```text
$ python3 crash.py

web-2 has lowered the stock and written its order. web-3 wants a stove too
  stoves, orders, payments: 5, 0, 0
  web-2  idle in transaction
  web-3  active               waits for a lock

web-2 is killed. web-3 goes on
  stoves, orders, payments: 4, 1, 1
  order numbers: 5002

the log of the database (pg_waldump)
  tx 739  Heap         HOT_UPDATE   stock            161 bytes
  tx 739  Sequence     LOG          orders_id_seq     99 bytes
  tx 739  Heap         INSERT       orders            67 bytes
  tx 739  Btree        NEWROOT      orders_pkey       90 bytes
  tx 739  Btree        INSERT_LEAF  orders_pkey       64 bytes
  tx 739  Transaction  ABORT                          34 bytes
  tx 740  Heap         HOT_UPDATE   stock             71 bytes
  tx 740  Heap         INSERT       orders            67 bytes
  tx 740  Btree        INSERT_LEAF  orders_pkey       64 bytes
  tx 740  Heap         INSERT       payments          67 bytes
  tx 740  Heap         LOCK         orders            54 bytes
  tx 740  Transaction  COMMIT                         34 bytes
```

**Read the upper half first.** While web-2 is in the middle, everybody else still sees 5 stoves and no order. web-3 stands in front of the locked row. As soon as web-2 is dead, web-3 goes on by itself, and one stove is sold.

**Then the log.** `tx` is the number of the transaction. 739 belongs to web-2, and 740 to web-3.

- **The change of the stock and the new row of the order are there**, although web-2 never came to its commit. The log is written as the work goes on.
- **`ABORT`, 34 bytes.** That's the whole rollback. PostgreSQL doesn't overwrite a row, it writes a new version of it next to the old one, with the number of the transaction. Whoever reads later looks up what became of 739, finds "aborted", and skips everything with that number. The old version with 5 stoves was there all the time. The dead rows are removed later by a cleaner called vacuum. The idea is called [MVCC](../../../data-storage/isolation-locking/multi-version-concurrency-control/README.md).
- **`COMMIT`, also 34 bytes.** This one line decides about everything above it. If the *database* loses its power, it reads the log from the last safe point after the restart. Whatever has no `COMMIT` in it counts as never happened.
- **The order of web-3 is 5002.** Number 5001 is gone for good. The numbers come from a counter, and what it has given out it doesn't take back, or every order would have to wait for the one before it. [[5]](#r5) So a gap in the order numbers isn't a lost order. If a tax office asks for invoice numbers without gaps, this counter is the wrong tool. In this small test the orders table gives out the number. In Maré's shop it's given out one step earlier, for the attempt, and the gap is the same.
- **`Sequence LOG` appears only once.** The counter writes 32 numbers ahead into the log and then gives them out without another line. [[6]](#r6) After a crash of the database, up to 32 numbers can be missing.
- **161 bytes and 71 bytes for the same `UPDATE`.** After each safe point, the first change of a page of the table brings a copy of the whole page along, without its empty middle, in case the power fails while the page is being written. [[7]](#r7) web-3 changed the same page as the second one and was cheaper.
- **`LOCK orders`** comes from the payment. It refers to order 5002, so the database holds that row for a moment. Otherwise somebody could delete the order while its payment is being written.

<a id="in-14"></a>
## `IN-14` Stack Trace against Six Logs
<!-- Inside |  | Why the night shift finds a mistake in one program sooner -->
If something falls over in the van, you turn around and see it. A program can do that too. When a function fails, it can say who called it, and who called that one, up to the beginning. This list is the **stack trace**. Here somebody buys the last stove, and then somebody wants another one:

```text
$ python3 step1.py
order 1 | stoves, orders, payments: (0, 1, 1)
Traceback (most recent call last):
  File "step1.py", line 49, in <module>
    place_order(db, "stove", 4900)
  File "step1.py", line 28, in place_order
    take_stock(db, product)
  File "step1.py", line 17, in take_stock
    db.execute("UPDATE stock SET pieces = pieces - 1 WHERE product = ?", (product,))
sqlite3.IntegrityError: CHECK constraint failed: pieces >= 0
after the second order: (0, 1, 1)
```

Read it from the bottom. The database refused a stock below zero. That happened in `take_stock`, called by `place_order` in line 28, called from line 49. Three layers, each with its file, its line and its statement, in one piece, and nobody had to prepare anything for it. (Newer versions of Python also put a row of small marks under some of the lines.)

Now the same mistake in a shop of six services. This log is made up, but every line is of the kind that you find there:

```text
web        14:03:07.412  500 POST /buy 71 ms
checkout   14:03:07.409  ERROR reserve failed: upstream returned 409
checkout   14:03:07.408  ERROR reserve failed: upstream returned 409
stock      14:03:07.391  WARN  constraint stock_pieces_check
payments   14:03:07.377  INFO  hold released
mail       14:03:07.120  INFO  sent
```

Which of the two errors in `checkout` belongs to this customer? Did the 409 come from this line of `stock`, or from another one? Is `payments` part of the story, or is that somebody else's money? The clocks of six servers don't agree to the millisecond either. The lines are all there, and the thread that connects them is missing.

Nothing is lost for good: if every service passes a common number along, the thread comes back, and that's called [Distributed Tracing](../../../reliability-performance/telemetry/distributed-tracing/README.md). It has to be built, in every service, and kept alive. In one program you have it on the first day.

**Where a monolith loses this advantage**: at the border between roles. The receipt that a worker sends ten seconds later has a stack trace that begins in the worker. The order in which it all started doesn't stand in it. So the task carries the number of the order along, here as well.

<a id="li-15"></a>
## `LI-15` Shared Database Ceiling
<!-- Limits | Where one program really ends | Why more copies help, until all want the same row -->
Any number of vans can be built alike, but all of them write into one cash book. How far does that go? The program `bench.py` measures it: 1 to 8 processes of a small shop, one PostgreSQL. Each order costs 1 ms of its own work and five statements, with a pause of 0.5 ms before each, as if the database stood in another building.

```text
$ python3 bench.py
orders a second    different products    all product 77    all 77, bank inside
1 processes                  203                205                 30
2 processes                  367                348                 30
4 processes                  807                365                 30
6 processes                1,210                398                 32
8 processes                1,613                398                 32
77    lock held   2.5 ms, so at most   400 a second. Of this, pauses:  2.3 ms
bank  lock held  31.0 ms, so at most    32 a second. Of this, pauses: 30.4 ms
```

![Orders a second against the number of processes. Different products grow with each process. Orders for one product stop at the limit that the lock sets. With the bank inside the transaction the line stays at the bottom](./figures/ceiling.svg)
*Figure 13: The same program, the same database, the same computer. What differs is only what the orders have in common. Measured by bench.py on an Apple M1 Max with PostgreSQL 17, the middle one of five runs.*

**Different products** grow with the number of processes. One process takes 1 + 5 × 0.5 = 3.5 ms per order at least, which would be 286 a second. It's 203, so about 5 ms: the database needs some time as well, and short pauses on this Mac come out too long. Eight processes make 1,613, about eight times as much. (The rows vary by several percent from run to run: with two processes it was a bit less than twice as much.)

**All want product 77**, and beyond two processes only little is gained, up to the limit. The lock is held from the `UPDATE` until the commit, 2.5 ms: three pauses, which were asked for 0.5 ms each and came out as 2.3 ms together, and the answers of the database. And 1,000 divided by that is the 400 in the last lines. More servers can't change that. They only make the line longer.

**With the bank inside**, here with a pause of 20 ms, one single process is nearly as fast as eight. The lock is held for 31.0 ms. That's more than 20 + 2.5, because the long pause came out too long as well: all pauses together took 30.4 ms instead of 21.5. What counts is the ratio: about a twelfth of the sales, for one line of code in the wrong place.

**What this measurement can't tell you**: how much *your* database can take. A commit is cheap here, because by default PostgreSQL on macOS doesn't force the data through the disk's own cache. [[8]](#r8) With the 5 ms of the reference shop the ceiling for one product is 154, not 400. The shape stays the same, the numbers don't.

So look for the ceiling in this order:

| Ceiling | How you notice | What moves it |
|---|---|---|
| **One hot row** | statements wait for locks while the processor is idle | shorter transactions, nothing foreign inside, split the stock of 77 into several rows |
| **Connections** | "too many clients", at 100 by default | a pool |
| **Too much reading** | the processor of the database is busy with `SELECT` | better indexes, [caches](../../caching-strategies/cache-aside/README.md), copies for reading |
| **Too much writing** | the log can't be written any faster | a bigger server, then a database of its own for one part, then [sharding](../../../distributed-systems/sharding-strategies/hash-partitioning/README.md) |

Services aren't on this list. A cut *with a database of its own* takes its share of the last three along: connections, reading and writing. It does nothing for the hot row, which only moves to another building. And a cut that leaves the database shared moves none of the four.

<a id="li-16"></a>
## `LI-16` Shared Failure Domain
<!-- Limits |  | How a small helper stops the checkout, and which walls help inside one program -->
Coffee on the switchboard reaches the light, the stove and the engine, because all of them hang on it. What hangs together like this is a **failure domain**.

![An opened electrical panel. Below a large main switch, about thirty small switches sit in two columns, each with its own wires](./figures/breaker-panel.jpg)
*Figure 14: This is how a house handles it. One short circuit in the kitchen throws one of the small switches, and the light in the hall stays on. The big switch at the top is the failure domain that all of them still share. Photo: 4300streetcar, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Eaton_BR_circuit_breaker_panel_without_cover.jpg). Scaled down.*

Copies protect you from some kinds of coffee, and not at all from others. It depends on whether all copies get the same cup:

| What goes wrong | What it takes along | Do 16 processes help? |
|---|---|---|
| **One process crashes**, by chance | the requests in it, and 1/16 = 6 % of the strength until it's started again | yes |
| **A leak**: every page keeps 1 MB of memory | all servers, nearly in the same minute | hardly |
| **A poisoned entry**: something in the database makes the code run for ever | every process that shows it | no |
| **A bad release** | every server that gets it | only if not all of them get it at once |

*The leak by hand*: each server has 16 − 4 × 0.4 = 14.4 GB free, the few workers not counted. It serves 900 / 4 = 225 pages a second, so 225 MB disappear every second. After 14,400 / 225 = 64 seconds it's full, and because the load balancer treats all servers alike, so are the other three.

*The poisoned entry by hand*: Step 4 of the program below tidies one comment for about two seconds. Eight such pages a second keep 8 × 2 = 16 cores busy, and those are all that Maré has. The first real case below is exactly this one.

The small switches, from cheap to expensive:

1. **A limit on everything**: time for each request, length for each input, memory for each process. A process that ends itself at 1 GB comes back in seconds.
2. **Separate groups of the same program**, as in Process Roles: the checkout doesn't answer comments. Step 4 shows how much this helps. The general idea is called [Bulkheads](../../../reliability-performance/resilience-patterns/bulkheads/README.md).
3. **One server first.** A new version gets a small part of the customers, and only then the rest: [Canary Releases](../../../devops-platform/release-strategies/canary-releases/README.md).
4. **A switch for each new part**, so that it can be turned off without a release: [Feature Flags](../../../devops-platform/release-strategies/feature-flags/README.md).

None of them splits the program. What stays shared is the database: a statement that eats all its strength still reaches everybody.

<a id="li-17"></a>
## `LI-17` Release Trains & Three Clocks
<!-- Limits |  | How long a train may get before it carries less, and what makes a release long -->
Four changes that go into the workshop together share one test. Why not thirty? Because one bad change spoils the train, and a long train is more likely to have one on board. The chance is 1 − 0.95ⁿ: 19 % for 4 changes, 54 % for 15.

What happens then decides about everything. There are two rules:

```text
$ python3 release_queue.py
...
                      arrive in a week, if a bad train  wait in line
train of  bad trains   loses one    goes back whole    with 60 people
       1         5%           63               63        no end
       2        10%          109              104         101 min
       4        19%          175              150          38 min
       8        34%          259              181          29 min
      10        40%          292              184          29 min
      15        54%          362              177          28 min
      30        79%          551              124          28 min
```

- **"Loses one"**: somebody finds the bad change and throws it out, and the others go on. Then longer is always better, although less and less so.
- **"Goes back whole"**: everybody gets off, and all of them have to stand in line again. Then a train of 10 carries the most, 184 changes a week, and one of 30 carries only 124.

Both columns count the good changes that arrive. That's why a train of one has 63 here and 67 in Level 2, where the bad ones were counted too, and a train of 4 has 175 here and 184 there. (The best train of the second rule also comes to 184, but that's chance.) The model is kind to the first rule in one point: the search takes 120 minutes, however many bad changes sit in the train. In a train of 30 that's 1.5 on average.

By hand, for 15: a train holds the pipeline for 30 + 0.54 × 120 = 94 minutes on average, so 25.4 trains with 381 changes run in a week. By the first rule 95 % of these changes arrive, 362. By the second one 46 % of the trains arrive, with 177.

![Changes a week against the length of a train. If a bad train loses only the bad changes, longer is better. If the whole train goes back, the best length is about ten, and longer trains bring fewer changes](./figures/trains.svg)
*Figure 15: The two lines differ in one thing only: whether somebody finds the guilty one. Computed by release_queue.py from set values.*

The last column of the output holds for the first rule. From 8 on, it hardly gets shorter: with 60 people there are seldom more than a few waiting, and the train leaves with whoever is there. So don't wait until a train is full. More about all this in [Merge Queues](../../../devops-platform/continuous-integration/merge-queues/README.md).

**The three clocks.** Before you talk about cutting, measure these three. They are the half hour:

| Clock | Maré | What it tells you | What shortens it |
|---|---:|---|---|
| **Build** | 4 min | how much is made again although nothing changed there | keep the results of earlier builds |
| **Tests** | 18 min | how much is tested that the change can't have touched | several machines, only the tests of the affected modules |
| **Start**, inside the 2 min per server | 4 × 2 = 8 min | how quickly you recover after a crash, too | load less at the beginning. Two servers at a time only if there are more than four: without two, the other two are 90 % busy on a strong evening |

The third one is the one that people forget. If the program takes one minute longer to start, a release takes 34 instead of 30 minutes, and 2,400 / 40 = 60 changes fit in instead of 67. And every crash of a process lasts a minute longer.

A real value for comparison: Stack Overflow wrote in 2016 that a change needs under 9 minutes from the first push until it runs on all sites. About 15 people worked on that code and brought it to the customers 5 to 10 times a day. [[9]](#r9) In our model, releases of 9 minutes would give 2,400 / (9 + 6) = 160 changes a week.

<a id="li-18"></a>
## `LI-18` Two Versions Side by Side
<!-- Limits |  | Why "everybody gets the change at once" is not quite true -->
"All vans get the new shelf" takes a while, and until then some have the old one and some the new one. At Maré that's 8 minutes per release. During this time old and new programs work on **the same tables**. So the easy rename of Level 2 ends at the database.

Suppose that the column `pieces` shall be called `on_hand`. If you rename it at the beginning, every old server fails until its turn comes, up to 8 minutes. If you rename it at the end, the new ones fail instead. The way out takes several releases, each of which can live next to the one before it:

| Release | Table | Program | Can live next to the one before? |
|---|---|---|---|
| 0 | `pieces` | reads and writes `pieces` | |
| 1 | both columns, `on_hand` may be empty | reads `pieces`, writes both | yes |
| between | the old rows are filled up in small groups | | |
| 2 | both | reads `on_hand`, writes both | yes, both columns are right |
| 3 | both | reads and writes only `on_hand`, `pieces` may be empty | yes, release 2 doesn't read `pieces` any more |
| 4 | only `on_hand` | the same as 3 | yes |

Stack Overflow describes the short form of this for its own database: to remove a column, first release the code that no longer uses it, then remove it. To add one, add it in a form in which the old code doesn't mind it. [[9]](#r9)

**The lock that nobody expects.** Adding an empty column takes a moment, but for this moment PostgreSQL needs the whole table for itself. The lock is called `ACCESS EXCLUSIVE`, and not even a reader gets along with it. Every form of `ALTER TABLE` takes it, unless the documentation names a weaker one for that form. Adding, renaming and dropping a column all need it. [[19]](#r19)

If a long report is reading `stock` right now, the change waits for the report. And every order that comes later waits behind the change, although it wouldn't disturb the report at all: a new request also has to wait if it conflicts with one that's *already waiting*. [[20]](#r20) So the shop stands still, although nothing is wrong with either of them. Set a `lock_timeout` in the session that makes the change, for example one second. Then the change gives up, the orders go on, and it tries again later. By default there's no limit. [[4]](#r4)

The method is called [Expand & Contract](../../system-evolution/expand-contract/README.md), and it's the same one that the services of the other page need for their questions to each other. One program needs it only for its database, and for the tasks that an old `web` writes and a new `worker` reads.

It has a useful side effect. Whoever can always go back by one version can also take back a bad release in minutes.

<a id="rc-19"></a>
## `RC-19` Stack Overflow, 20 July 2016
<!-- Real Cases | What really happened | How one post with 20,000 spaces switched off a whole site -->
**What people saw.** At 14:44 UTC Stack Overflow was gone, and it stayed away for 34 minutes: 10 to find the cause, 14 to write the repair, 10 to bring it to the servers. [[10]](#r10)

**What happened inside.** Somebody had written a post with about 20,000 spaces in a row, in the middle of a line. It came onto the home page. For each view of that page, the program cut off spaces at the beginning and the end of texts, with this pattern:

```text
^[\s\u200c]+|[\s\u200c]+$
```

The right half means "one or more spaces, and then the end". The machine that searches for it starts at the first space, walks over all 20,000, and finds a letter instead of the end. So it starts again at the second space and walks 19,999 steps. And so on. That's 20,000 + 19,999 + … + 1 = 20,000 × 20,001 / 2 = **200,010,000** steps for one text. (The report says 199,990,000, a small slip: that's the sum from 19,999 down.)

```mermaid
sequenceDiagram
  participant V as Visitors
  participant L as Load balancer
  participant W as Web servers
  V->>L: show me the home page
  L->>W: home page
  Note over W: 200 million steps<br/>for each view
  L->>W: are you well?<br/>(asks for the home page)
  W--xL: no answer in time
  Note over L: takes servers out<br/>until none is left
  V->>L: show me any other page
  L-->>V: nobody is there
```
*Figure 16: The spaces made one page slow. The question "are you well?" made it the whole site.*

**The cause** has two halves. The first is the pattern, and copies couldn't help: all servers had the same code and got the same post. The second is the health check. The load balancer asked for the home page, of all pages. The report says that everything but the home page would probably have stayed up without this check.

**What was changed.** The pattern was replaced by a simple function that cuts the text. An audit of the other patterns and a way to turn off the health check were announced.

**The rule**: a health check asks "can this process answer at all?", and never for a page that depends on what customers write. And if *all* servers seem ill at the same time, it's rarely the servers: a careful load balancer then goes on sending requests. In the language of the scene: somebody had ordered a waffle on which every stove got stuck. The rest of each van was fine. But the man at the gate judged a van by its waffles alone, so he sent all of them home.

<a id="rc-20"></a>
## `RC-20` GitHub's Trains, 2016 to 2023
<!-- Real Cases |  | Eight hours in a train, and what came after it -->
**What people saw.** In 2016, nearly 1,000 changes a month went into the largest code collection of GitHub, the company where many programmers keep their code. So they were put together into trains, and one engineer was the conductor. At first that helped. Then releasing became "the most painful part" of a developer's day in the company's own surveys. In bad cases people sat in a train for 8 hours and more, only to be thrown out at the end because their change didn't fit with another one. [[11]](#r11)

**What happened inside.** Trains grew up to 15 changes, and large ones "frequently derailed".

| When | What |
|---|---|
| 2016 | nearly 1,000 changes a month, trains with a conductor |
| 2020 | the decision: one tool for all, built into the product itself |
| mid-2021 | a few small, internal collections begin to test the merge queue |
| 2022 to 2023 | the large one moves over step by step. Releases may stand still for about an hour at most |
| March 2024 | over 500 engineers, 2,500 changes a month, 30 or more in a group if needed, the average wait is 33 % shorter |

**The cause**, as GitHub tells it: long trains fail often, through a problem in the release, through two changes that don't fit together, or because somebody has to take a change out again. How often, and how much of a train was lost then, isn't in the report. In our model it comes closest to the lower line in Figure 15, where one bad change costs the others their turn. That's our reading. With our set values, 54 % of the trains with 15 changes would have a bad one.

**What was changed.** A **merge queue** builds the groups by itself, tests them, throws out a change that doesn't fit, and forms the group again without it. In our model that's the way from the lower line to the upper one.

**What it says about staying in one piece**: 2,500 changes a month from 500 people are 5 each, or a bit more than one a week. That's close to the 1.5 with which this page computes. GitHub also has many other services besides this large one, so it isn't a pure monolith. But with 500 people around one big collection of code, the door was made wider, and the van stayed.

In the language of the scene: they still go into the workshop in groups. Only now somebody at the door takes out the one shelf that rattles, and the others don't have to go home.

<a id="rc-21"></a>
## `RC-21` Netscape's New Beginning, 1998 to 2002
<!-- Real Cases |  | What it costs to replace a program instead of repairing it -->
**What people saw.** Netscape made the browser with which many people first saw the web. When its version 6.0 went into a first public test in April 2000, the last big version, 4.0, was almost three years old. Until the release it took seven more months. There never was a version 5.0. [[12]](#r12)[[13]](#r13)

| When | What | Since the decision |
|---|---|---|
| 31 March 1998 | the source code of the browser is published | |
| **26 October 1998** | the new plan: the next browser gets the new layout engine and a new surface | 0 |
| 6 April 2000 | Joel Spolsky, a programmer and author, writes "Things You Should Never Do". Netscape 6.0 is only now going into its first public test version | 1 year, 5 months |
| 14 November 2000 | Netscape 6 is released | 2 years, 19 days |
| 5 June 2002 | Mozilla 1.0, from the same code | 3 years, 7 months |

[[12]](#r12)[[13]](#r13)[[14]](#r14)

**What happened inside.** The old way of drawing pages, and all the old surfaces for each operating system, were put aside. The new parts had to learn everything again that the old ones already knew. During this time the old line had no new main version to offer. Spolsky's best sentence about it explains what the strange lines in an old function are: "those are bug fixes". Each of these mistakes was found only after weeks of real use, he writes, and whoever starts anew throws the repairs away.

**The cause** was the decision to put the new work into the new parts, so that the next main version had to wait until all of them were ready. Spolsky calls the decision to start from scratch the worst strategic mistake that a software company can make.

**What speaks against the legend.** The plan of October 1998 says itself that most of the inner modules go on working with the new parts. [[14]](#r14) So it wasn't all thrown away. Microsoft gave its rival browser away for free, and put it into Windows at no extra charge, as a US court found in 1999. [[21]](#r21) So nobody knows how much of the market would have been lost anyway. And from this code came Firefox. What can be said for certain is the time: two years without a new main version, on a plan of its own making.

**The rule**: [cut out one part at a time](../../system-evolution/strangler-fig/README.md), and keep the old program able to be released on every single day. In the language of the scene: they stopped improving the van and began to build a new one from the wheels up. For two years, the customers saw the old one.

# Build your own
A shop in one program, with an order that can't be half done. Then you kill it, give it three jobs, and pour coffee into it.

<a id="by-22"></a>
## `BY-22` Shop in Four Steps
<!-- Build Your Own | One file, one database | From three functions to a program with three roles -->
You need Python 3.9 or later and nothing else. The database is SQLite, which comes with Python and lives in one file.

**Step 1: three calls, one transaction.** Save it as `step1.py`:

```python
"""Step 1: a shop in one program. An order is three function calls in one transaction."""
import os, sqlite3, sys, tempfile, traceback

TABLES = """
CREATE TABLE IF NOT EXISTS stock    (product TEXT PRIMARY KEY, pieces INTEGER CHECK (pieces >= 0));
CREATE TABLE IF NOT EXISTS orders   (id INTEGER PRIMARY KEY, product TEXT);
CREATE TABLE IF NOT EXISTS payments (order_id INTEGER, cents INTEGER);
CREATE TABLE IF NOT EXISTS jobs     (name TEXT UNIQUE, done_by TEXT);
"""

def connect(path):
    db = sqlite3.connect(path, isolation_level=None, timeout=10)
    db.executescript(TABLES)
    return db

def take_stock(db, product):
    db.execute("UPDATE stock SET pieces = pieces - 1 WHERE product = ?", (product,))

def write_order(db, product):
    return db.execute("INSERT INTO orders (product) VALUES (?)", (product,)).lastrowid

def take_payment(db, order, cents):
    db.execute("INSERT INTO payments VALUES (?, ?)", (order, cents))

def place_order(db, product, cents, also=None):
    db.execute("BEGIN IMMEDIATE")               # from here on: all of it, or nothing
    try:
        take_stock(db, product)
        order = write_order(db, product)
        take_payment(db, order, cents)
        if also:
            also(db, order)
        db.execute("COMMIT")                    # the key turns
        return order
    except BaseException:
        db.execute("ROLLBACK")
        raise

def count(db):
    return tuple(db.execute(q).fetchone()[0] for q in (
        "SELECT pieces FROM stock", "SELECT count(*) FROM orders", "SELECT count(*) FROM payments"))

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        db = connect(os.path.join(folder, "shop.db"))
        db.execute("INSERT INTO stock VALUES ('stove', 1)")
        print("order", place_order(db, "stove", 4900), "| stoves, orders, payments:", count(db))
        try:
            place_order(db, "stove", 4900)
        except sqlite3.IntegrityError:
            print(traceback.format_exc().replace(os.path.dirname(os.path.abspath(__file__)) + os.sep, ""), end="")
        print("after the second order:", count(db))
```

`place_order` is the van. The three functions put things in, and `COMMIT` turns the key. If anything goes wrong, `ROLLBACK` takes everything out again and passes the error on.

```text
$ python3 step1.py
order 1 | stoves, orders, payments: (0, 1, 1)
...
```

The first order goes through: no stove left, one order, one payment. Behind it comes the stack trace that you know from Level 3, for the second customer, and then the most important line:

```text
$ python3 step1.py
...
after the second order: (0, 1, 1)
```

The same numbers as before. The failed order has left nothing in any table. (`BEGIN IMMEDIATE` is SQLite's way to take the lock at once, and not only at the first change.)

**Step 2: kill it in the middle.** Save this one as `step2.py` in the same folder, and the next ones as `step3.py` and `step4.py`: each uses the ones before. The program starts a second copy of itself, its child process, and the child kills itself right after one of the three calls. Each time in two versions: all in one transaction, and each call saved on its own.

```python
"""Step 2: kill the program in the middle of an order, and look at what is left."""
import os, signal, subprocess, sys, tempfile
import step1 as shop

def in_pieces(db, product, cents):              # the same three calls, each one saved on its own
    shop.take_stock(db, product)
    order = shop.write_order(db, product)
    shop.take_payment(db, order, cents)

def die_after(name, place, path):               # runs in a process of its own, only to be killed
    work = getattr(shop, name)
    def last_act(*args):
        work(*args)
        os.kill(os.getpid(), signal.SIGKILL)
    setattr(shop, name, last_act)
    place(shop.connect(path), "stove", 4900)

if __name__ == "__main__" and len(sys.argv) == 4:
    die_after(sys.argv[1], {"together": shop.place_order, "pieces": in_pieces}[sys.argv[2]], sys.argv[3])
elif __name__ == "__main__":
    print("stoves, orders, payments. Before: (5, 0, 0)")
    print("killed after    one transaction    in pieces")
    for name in ("take_stock", "write_order", "take_payment"):
        left = []
        for way in ("together", "pieces"):
            with tempfile.TemporaryDirectory() as folder:
                path = os.path.join(folder, "shop.db")
                db = shop.connect(path)
                db.execute("INSERT INTO stock VALUES ('stove', 5)")
                child = subprocess.run([sys.executable, __file__, name, way, path])
                assert child.returncode == -signal.SIGKILL
                left.append(shop.count(db))
                db.close()
        print(f"{name:15} {str(left[0]):18} {left[1]}")
        assert left[0] == (5, 0, 0)
```

```text
$ python3 step2.py
stoves, orders, payments. Before: (5, 0, 0)
killed after    one transaction    in pieces
take_stock      (5, 0, 0)          (4, 0, 0)
write_order     (5, 0, 0)          (4, 1, 0)
take_payment    (5, 0, 0)          (4, 1, 1)
```

Read the rows with "in pieces". After the first call a stove is missing that nobody bought. After the second one there's an order without a payment. The last row looks right, but by luck: the death came after all the work. In the middle column there's always the state of the morning.

**Step 3: one file, three jobs.** The same program is started as `web`, `worker` or `timer`. The order now also writes a task, in its own transaction.

```python
"""Step 3: one file, three jobs. python3 step3.py web FILE, worker FILE or timer FILE. Without words: a demonstration."""
import os, subprocess, sys, tempfile, time, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import step1 as shop

def ask_for_receipt(db, order):                 # in the same transaction as the order
    db.execute("INSERT INTO jobs VALUES (?, NULL)", (f"receipt for order {order}",))

class Shop(BaseHTTPRequestHandler):
    def do_POST(self):
        db = shop.connect(self.server.file)
        self.answer(f"order {shop.place_order(db, 'stove', 4900, also=ask_for_receipt)}")
        db.close()
    def answer(self, text):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(text.encode())
    def log_message(self, *args):
        pass

def web(file, pages=Shop):
    server = ThreadingHTTPServer(("127.0.0.1", 0), pages)    # port 0: any free one
    server.file = file
    print(server.server_port, flush=True)
    server.serve_forever()

def worker(file):                               # does what no customer has to wait for
    db = shop.connect(file)
    while True:
        db.execute("BEGIN IMMEDIATE")
        db.execute("UPDATE jobs SET done_by = 'worker' WHERE rowid = "
                   "(SELECT min(rowid) FROM jobs WHERE done_by IS NULL)")
        db.execute("COMMIT")
        time.sleep(0.05)

def timer(file):                                # asks for what has to happen once a day
    db = shop.connect(file)
    while True:
        db.execute("INSERT OR IGNORE INTO jobs VALUES ('report for Monday', NULL)")
        time.sleep(0.05)

def start(program, role, file):
    child = subprocess.Popen([sys.executable, program, role, file], stdout=subprocess.PIPE, text=True)
    return child, (int(child.stdout.readline()) if role == "web" else None)

def post(port, page, text=""):
    return urllib.request.urlopen(f"http://127.0.0.1:{port}/{page}", text.encode(), timeout=30).read().decode()

if __name__ == "__main__" and len(sys.argv) == 3:
    role = {"web": web, "worker": worker, "timer": timer}[sys.argv[1]]
    role(sys.argv[2])
elif __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        file = os.path.join(folder, "shop.db")
        db = shop.connect(file)
        db.execute("PRAGMA journal_mode = WAL")
        db.execute("INSERT INTO stock VALUES ('stove', 5)")
        first, port = start(__file__, "web", file)
        print("web answers:", post(port, "order"), "|", post(port, "order"))
        others = [start(__file__, role, file)[0] for role in ("worker", "timer")]
        while db.execute("SELECT count(done_by) FROM jobs").fetchone()[0] < 3:
            time.sleep(0.05)
        for name, by in db.execute("SELECT * FROM jobs ORDER BY rowid"):
            print(f"{by} did: {name}")
        for child in (first, *others):
            child.kill()
            child.wait()
        print("stoves, orders, payments:", shop.count(db))
```

```text
$ python3 step3.py
web answers: order 1 | order 2
worker did: receipt for order 1
worker did: receipt for order 2
worker did: report for Monday
stoves, orders, payments: (3, 2, 2)
```

`journal_mode = WAL` lets several processes read while one of them writes. Three things to look at. The two receipts are done although the worker only started *after* the orders: the tasks had waited in the database. The timer asks for its report twenty times a second, and it's written once, because the name of a task may exist only once. So two timers wouldn't do any harm either. And `ask_for_receipt` is handed into the transaction: no order without a receipt, no receipt without an order.

This worker only marks the task as done, in one step. A real one sends a mail first, and between the mail and the mark it can die.

<a id="by-23"></a>
## `BY-23` Break It & Measure It
<!-- Build Your Own |  | A comment with 20,000 spaces, and the checkout next to it -->
**Step 4: coffee.** The shop now also takes comments, and cuts off the spaces at their end. It does that with the simplified pattern from the report on Stack Overflow, `\s+$`: "one or more spaces, then the end". Such patterns are called **regular expressions**, and nearly every language has them. While one comment is being tidied, somebody buys a stove.

```python
"""Step 4: one comment with 20,000 spaces stops the checkout. Then the same program runs twice."""
import os, re, sys, tempfile, threading, time
import step1 as shop
from step3 import Shop, post, start, web

class WithComments(Shop):
    def do_POST(self):
        if self.path != "/comment":
            return super().do_POST()
        text = self.rfile.read(int(self.headers["Content-Length"])).decode()
        self.answer(re.sub(r"\s+$", "", text))  # cut the spaces at the end

def order_during(comment, comment_port, order_port):
    other = threading.Thread(target=post, args=(comment_port, "comment", comment))
    other.start()
    time.sleep(0.1)                             # the comment is being tidied now
    began = time.perf_counter()
    post(order_port, "order")
    took = (time.perf_counter() - began) * 1000
    other.join()
    return took

if __name__ == "__main__" and len(sys.argv) == 3:
    web(sys.argv[2], WithComments)
elif __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        file = os.path.join(folder, "shop.db")
        shop.connect(file).execute("INSERT INTO stock VALUES ('stove', 9)")
        (one, port1), (two, port2) = (start(__file__, "web", file) for _ in range(2))
        post(port1, "order"), post(port2, "order")          # warm up
        bad = "nice stove" + " " * 20_000 + "!"
        print("somebody orders while a comment is tidied          the order takes")
        for title, text, where in (("20 spaces, one program for both", "nice stove" + " " * 20 + "!", port1),
                                   ("20,000 spaces, one program for both", bad, port1),
                                   ("20,000 spaces, comments have their own copy", bad, port2)):
            print(f"{title:48} {order_during(text, where, port1):8,.0f} ms")
        one.kill(), two.kill(), one.wait(), two.wait()
```

```text
$ python3 step4.py
somebody orders while a comment is tidied          the order takes
20 spaces, one program for both                         3 ms
20,000 spaces, one program for both                 1,881 ms
20,000 spaces, comments have their own copy             2 ms
```

- **20 spaces**: nobody notices anything.
- **20,000 spaces**: the order has nothing to do with the comment, and it waits for about two seconds. Both share one process. The web server handles each customer in a **thread**, a line of work inside the process, and in the usual Python only one thread of a process computes at a time. In a language without this rule, one comment would cost one core, and as many comments as cores would have the same effect.
- **The same program, started twice**: comments go to the one, orders to the other. No line of the shop was changed, and the order is quick again.

Those are the small switches from the panel. The third row isn't a second service: it's the same code, the same release and the same database.

**Measure it.** The other tables of this page come from programs in the same folder: `python3 release_queue.py` (the line in front of the pipeline), `python3 order_time.py` (one order with its times, and the bill), `python3 crash.py` and `python3 bench.py` (only these two need more than Python: PostgreSQL 17, and the second one a C compiler too. You find both at postgresql.org and with your system's own tools). Put your own numbers into the first lines of `release_queue.py`: how long does a release take in your team, and how many changes a week does each of you have?

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four questions with programs as answers -->
The answers are parts of one file, `answers.py`, that lies next to the steps. It begins with these lines:

```python
"""Answers to the exercises. Run: python3 answers.py 1   or 2, 3, 4"""
import os, re, sqlite3, sys, tempfile, threading, time
import step1 as shop
```

And it ends with this one, which starts the answer whose number you give:

```python
globals()[{"1": "one", "2": "two", "3": "three", "4": "four"}[sys.argv[1]]]()
```

**1. (easy) A team of 25.** Each has 1.5 changes a week, a release takes 45 minutes, 1 in 20 is bad and costs 120 minutes more. How busy is the pipeline, how long does a finished change wait, and with how many people is it full?

<details><summary>Answer</summary>

25 × 1.5 = 37.5 changes a week, each 45 + 0.05 × 120 = 51 minutes. That's 1,912.5 of 2,400 minutes, 80 %. The mean of the squares is 0.95 × 45² + 0.05 × 165² = 3,285, so the wait is 37.5 / 2,400 × 3,285 / (2 × 0.203) = 126 minutes.

```python
def one():                                                  # 25 engineers, a release takes 45 min
    rate, mean = 25 * 1.5 / 2400, 45 + 0.05 * 120
    square = 0.95 * 45**2 + 0.05 * 165**2
    busy = rate * mean
    print(f"busy {busy:.0%}, wait {rate * square / (2 * (1 - busy)):.0f} min, full with {2400 / mean / 1.5:.0f} engineers")
```

```text
$ python3 answers.py 1
busy 80%, wait 126 min, full with 31 engineers
```

Seven more people, 32 in all, and the line has no end.

</details>

**2. (medium) The bank in the wrong place.** Five customers buy a stove at the same moment, and the bank takes 160 ms. How long does it take until all five are done, if the program asks the bank before `BEGIN`? And if it asks inside the transaction? Guess first.

<details><summary>Answer</summary>

Before `BEGIN`, all five ask at the same time: a bit more than 160 ms. Inside, one after the other: at least 5 × 160 = 800 ms.

```python
def two():                                                  # five customers at once, the bank takes 160 ms
    bank = lambda *_: time.sleep(0.16)
    def outside(db):
        bank()
        shop.place_order(db, "stove", 4900)
    def inside(db):
        shop.place_order(db, "stove", 4900, also=bank)
    for title, order in (("bank before BEGIN", outside), ("bank inside the transaction", inside)):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "shop.db")
            shop.connect(path).execute("INSERT INTO stock VALUES ('stove', 9)")
            def customer():
                db = shop.connect(path)
                order(db)
                db.close()
            crowd = [threading.Thread(target=customer) for _ in range(5)]
            began = time.perf_counter()
            for c in crowd: c.start()
            for c in crowd: c.join()
            print(f"{title:28} five orders after {time.perf_counter() - began:.1f} s")
```

```text
$ python3 answers.py 2
bank before BEGIN            five orders after 0.2 s
bank inside the transaction  five orders after 1.0 s
```

It's more than the 0.8 seconds, because SQLite has no line for those who wait. Each one tries again after a pause, and sometimes sleeps while the door is open. In SQLite the lock covers the whole database, in PostgreSQL only the row of the product. With PostgreSQL, only customers who want the *same* product would wait.

</details>

**3. (hard) Give the money back.** Build the last step of the slow motion: the note about the attempt, a bank in a second file, a crash after the bank's yes, and a timer that clears up. Make sure that a slow program and the timer can't both win.

<details><summary>Answer</summary>

```python
def three():                                                # the program dies after the bank has said yes
    with tempfile.TemporaryDirectory() as folder:
        db = shop.connect(os.path.join(folder, "shop.db"))
        bank = sqlite3.connect(os.path.join(folder, "bank.db"), isolation_level=None)
        db.execute("INSERT INTO stock VALUES ('stove', 5)")
        db.execute("CREATE TABLE attempts (id INTEGER PRIMARY KEY, state TEXT)")
        bank.execute("CREATE TABLE holds (attempt INTEGER PRIMARY KEY, cents INTEGER)")

        def buy(number, dies=False):
            db.execute("INSERT INTO attempts VALUES (?, 'begun')", (number,))
            bank.execute("INSERT INTO holds VALUES (?, 4900)", (number,))
            if dies:
                return                                      # from here on nobody works on it
            def sold(db, order):                            # in the same transaction as the order
                if db.execute("UPDATE attempts SET state = 'sold' WHERE id = ? AND state = 'begun'", (number,)).rowcount == 0:
                    raise RuntimeError("the timer was quicker")
            shop.place_order(db, "stove", 4900, also=sold)

        def timer():                                        # a real one leaves attempts of the last 15 min alone
            for (number,) in db.execute("SELECT id FROM attempts WHERE state = 'begun'").fetchall():
                db.execute("UPDATE attempts SET state = 'giving back' WHERE id = ? AND state = 'begun'", (number,))
            for (number,) in db.execute("SELECT id FROM attempts WHERE state = 'giving back'").fetchall():
                bank.execute("DELETE FROM holds WHERE attempt = ?", (number,))      # twice does no harm
                db.execute("UPDATE attempts SET state = 'given back' WHERE id = ?", (number,))

        def look(when):
            print(f"{when:17} attempts {db.execute('SELECT * FROM attempts').fetchall()}  bank holds {bank.execute('SELECT * FROM holds').fetchall()}")
        buy(5000)
        buy(5001, dies=True)
        look("after the crash:")
        timer()
        look("after the timer:")
        print("stoves, orders, payments:", shop.count(db))
```

```text
$ python3 answers.py 3
after the crash:  attempts [(5000, 'sold'), (5001, 'begun')]  bank holds [(5000, 4900), (5001, 4900)]
after the timer:  attempts [(5000, 'sold'), (5001, 'given back')]  bank holds [(5000, 4900)]
stoves, orders, payments: (4, 1, 1)
```

Both sides change the attempt only `WHERE state = 'begun'`. If the timer was quicker, `sold` finds no row and raises an error, and with that the whole order is rolled back. The state "giving back" is written down *before* the timer calls the bank. If the timer dies in between, the next one finds it and asks the bank once more, and that does no harm. It's the first small piece of what the services of the other page need for every order.

</details>

**4. (medium) Repair the comment.** Replace the pattern, so that 20,000 spaces cost nothing. How does the time of the old one grow when the number of spaces doubles?

<details><summary>Answer</summary>

```python
def four():                                                 # the same work without a pattern
    print(" spaces     pattern    rstrip")
    for n in (5_000, 10_000, 20_000):
        text, took = "nice stove" + " " * n + "!", []
        for cut in (lambda: re.sub(r"\s+$", "", text), text.rstrip):
            began = time.perf_counter()
            assert cut() == text
            took.append((time.perf_counter() - began) * 1000)
        print(f"{n:7,} {took[0]:8,.0f} ms {took[1]:6.0f} ms")
```

```text
$ python3 answers.py 4
 spaces     pattern    rstrip
  5,000      124 ms      0 ms
 10,000      493 ms      0 ms
 20,000    1,969 ms      0 ms
```

Twice as many spaces take four times as long, because both the number of starts and the length of each walk double. `rstrip` begins at the end, sees the "!" and is done. A limit on the length of a comment would have been the second wall.

</details>

# Reference
The claims with their numbers, the sums, the words and the sources, to look things up.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look things up | "It doesn't scale" and six other claims, each with a number -->
| People say | What the numbers say |
|---|---|
| "A monolith doesn't scale." | On 9 February 2016 Stack Overflow answered 209,420,973 requests, on average 2,424 a second. Nine web servers did the main work, and by its own account one would have been enough. Beside them stood four database servers, and a few servers for search, cache and tags. [[15]](#r15) |
| "You can't release often with it." | Shopify, 2019: over 1,000 developers, about 400 commits and 40 releases a day [[16]](#r16) |
| "It's only for small companies." | Shopify's main program had over 2.8 million lines of Ruby in September 2020 and hundreds of developers. They put checked borders inside it. [[17]](#r17) |
| "One mistake takes everything down." | True for mistakes that all copies share: 34 minutes at Stack Overflow. Not true for a crash by chance: 1 of 16 processes, 6 % |
| "To scale one part, you have to scale everything." | True, and for ordinary code it costs 400 MB per process. For an index of 12 GB, use a role of its own |
| "Monolith means tangled code." | The word says how a program is *released*, not how tidy it is inside. Tangled services exist too, with a network in between |
| "We have to cut it before it's too late." | David Heinemeier Hansson of Basecamp put it like this in 2016: the pain of services is worth it when you have no choice, but most people do have one. [[18]](#r18) Measure the wait in front of your pipeline. That's the number that decides |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The sums of the page with one worked example each -->
| Formula | Example |
|---|---|
| busy cores = requests per second × work per request | 900 × 0.008 = 7.2 of 16, 45 % |
| sales of one product per second ≤ 1 / time for which its row is locked | 1 / 0.0065 = 154, with the bank inside 1 / 0.1665 = 6 |
| changes a week, bad ones included = working minutes / (release + share of bad ones × repair) | 2,400 / 36 = 67 |
| people whom one pipeline carries = changes a week / changes per person | 66.7 / 1.5 = 44 |
| wait = rate × mean of (duration²) / (2 × free share) | 60 / 2,400 × 1,980 / (2 × 0.1) = 247.5 min |
| chance of a bad train = 1 − (1 − p)ⁿ | 1 − 0.95¹⁵ = 54 % |
| connections = processes × connections each | 21 × 5 = 105 |

The wait formula is named after Pollaczek and Khinchine. It assumes that changes arrive at random times and are released one by one in their order.

| Word | Everyday picture | Exactly |
|---|---|---|
| **Monolith** | the van | one program that is built, tested and released as a whole |
| **Instance, copy** | a second van, built alike | one more process or server with the same program |
| **Process role** | one van bakes, one delivers flour | the same build, started for another job |
| **Failure domain** | everything that hangs on one switchboard | whatever fails together |
| **Rollback** | the table stands outside again | dropping all changes of a transaction |
| **Hot row** | the page of the cash book that all want | a row that many transactions want to change at once |
| **Release train** | four changes, one test | several changes that go through the pipeline together |
| **Merge queue** | somebody at the door who takes out the shelf that rattles | a program that forms, tests and repairs such groups |
| **Rolling release** | one van after the other gets the new shelf | servers get the new version one by one |
| **Big-bang rewrite** | selling the van before the house is built | a new program that replaces the old one on one day |
| **Modular monolith** | a van with labeled cupboards | one release, with checked borders inside |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | PostgreSQL 17 documentation, "Connections and Authentication", `max_connections` [link](https://www.postgresql.org/docs/17/runtime-config-connection.html) | `read` |
| <a id="r2"></a>2 | Adam Wiggins, "The Twelve-Factor App", VIII. Concurrency [link](https://12factor.net/concurrency) | `read` |
| <a id="r3"></a>3 | Linux kernel documentation, "IP Sysctl", `tcp_keepalive_time`, read in December 2026 [link](https://docs.kernel.org/networking/ip-sysctl.html) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17 documentation, "Client Connection Defaults", `idle_in_transaction_session_timeout` [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17 documentation, "Sequence Manipulation Functions" [link](https://www.postgresql.org/docs/17/functions-sequence.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17.2 source code, `sequence.c`, `SEQ_LOG_VALS` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_2/src/backend/commands/sequence.c) | `read` |
| <a id="r7"></a>7 | PostgreSQL 17 documentation, "Write Ahead Log", `full_page_writes` [link](https://www.postgresql.org/docs/17/runtime-config-wal.html) | `read` |
| <a id="r8"></a>8 | PostgreSQL 17 documentation, "Reliability" [link](https://www.postgresql.org/docs/17/wal-reliability.html) | `read` |
| <a id="r9"></a>9 | Nick Craver, "Stack Overflow: How We Do Deployment, 2016 Edition", 3 May 2016 [link](https://nickcraver.com/blog/2016/05/03/stack-overflow-how-we-do-deployment-2016-edition/) | `read` |
| <a id="r10"></a>10 | Stack Exchange Network Status, "Outage Postmortem, July 20, 2016", archived copy [link](http://web.archive.org/web/20160721170000id_/http://stackstatus.net/post/147710624694/outage-postmortem-july-20-2016) | `read` |
| <a id="r11"></a>11 | "How GitHub uses merge queue to ship hundreds of changes every day", GitHub, 6 March 2024 [link](https://github.blog/engineering/engineering-principles/how-github-uses-merge-queue-to-ship-hundreds-of-changes-every-day) | `read` |
| <a id="r12"></a>12 | Joel Spolsky, "Things You Should Never Do, Part I", 6 April 2000 [link](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/) | `read` |
| <a id="r13"></a>13 | Mozilla, "Mozilla Timeline", archived page [link](https://www-archive.mozilla.org/about/timeline) | `read` |
| <a id="r14"></a>14 | Mozilla, "Mozilla Development Roadmap", 26 October 1998 [link](https://www-archive.mozilla.org/roadmap/roadmap-26-Oct-1998.html) | `read` |
| <a id="r15"></a>15 | Nick Craver, "Stack Overflow: The Architecture, 2016 Edition", 17 February 2016 [link](https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/) | `read` |
| <a id="r16"></a>16 | Jack Li, "Successfully Merging the Work of 1000+ Developers", Shopify Engineering, 14 November 2019 [link](https://shopify.engineering/successfully-merging-work-1000-developers) | `read` |
| <a id="r17"></a>17 | Philip Müller, "Under Deconstruction: The State of Shopify's Monolith", Shopify Engineering, 16 September 2020 [link](https://shopify.engineering/shopify-monolith) | `read` |
| <a id="r18"></a>18 | David Heinemeier Hansson, "The Majestic Monolith", 29 February 2016 [link](https://signalvnoise.com/svn3/the-majestic-monolith/) | `read` |
| <a id="r19"></a>19 | PostgreSQL 17 documentation, "ALTER TABLE" [link](https://www.postgresql.org/docs/17/sql-altertable.html), and "Explicit Locking", which lock gets along with which [link](https://www.postgresql.org/docs/17/explicit-locking.html) | `read` |
| <a id="r20"></a>20 | PostgreSQL 17.2 source code, `src/backend/storage/lmgr/README`, the rules of the wait queue [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_2/src/backend/storage/lmgr/README) | `read` |
| <a id="r21"></a>21 | United States v. Microsoft, Findings of Fact, 5 November 1999, paragraph 136, archived copy [link](http://web.archive.org/web/2010/http://www.justice.gov/atr/cases/f3800/msjudgex.htm) | `read` |
