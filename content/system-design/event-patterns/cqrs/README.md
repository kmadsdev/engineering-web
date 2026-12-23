<!-- AD-07.53 | deep | M -->
# CQRS
`AD-07.53` [System Design](../../README.md) › Service Boundaries › Event Patterns · about 66 minutes

One place where things are written down correctly, and other places where they're easy to look at. That's the whole idea behind four letters that stand for *Command Query Responsibility Segregation*. It's used by shops, banks and news sites, and often by teams who didn't need it. After this page you can build a second place, keep it true, repair it, and say when an index would have been enough.

**Needs**: [Access Patterns & Read/Write Ratio](../../requirements/access-patterns-read-write-ratio/README.md). **Leads to**: [Event Sourcing](../event-sourcing/README.md), [Views & Materialized Views](../../../data-storage/sql/views-materialized-views/README.md), [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Read-Your-Writes](../../../distributed-systems/consistency-models/read-your-writes/README.md), [Consumer Lag](../../../distributed-systems/delivery-guarantees/consumer-lag/README.md), [Command-Query Separation](../../../low-level-design/coupling-cohesion/command-query-separation/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Scorer's Book & Scoreboard</a></td><td>Why 3,000 people don't ask the person who writes</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Second Yellow Card</a></td><td>How a referee who trusts the board lets the wrong player stay</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Storm & Second Board</a></td><td>Why a lost board is a nuisance and a lost book is a disaster</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Stadium to Web Shop</a></td><td>Which part of a shop is the book, the board and the ladder</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 21 minutes</td></tr>
    <!-- Two Models -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Two Models</h3>
    <h8>What is stored</h8></td>
    <td nowrap><code>TM-05</code></td><td><a href="#tm-05">One Order in Two Shapes</a></td><td>Why the shape that is good for writing is bad for a list</td></tr>
    <tr><td nowrap><code>TM-06</code></td><td><a href="#tm-06">Commands & Queries</a></td><td>What the four letters ask for, and what they don't</td></tr>
    <!-- Before You Split -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Before You Split</h3>
    <h8>Cheaper cures</h8></td>
    <td nowrap><code>CU-07</code></td><td><a href="#cu-07">Index, Replica, Cache First</a></td><td>What an index does for nine joins, measured</td></tr>
    <!-- Keeping It True -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Keeping It True</h3>
    <h8>How the board is filled</h8></td>
    <td nowrap><code>KT-08</code></td><td><a href="#kt-08">Read Table, Same Transaction</a></td><td>The second model without any lag, and what every order pays for it</td></tr>
    <tr><td nowrap><code>KT-09</code></td><td><a href="#kt-09">Projector & Checkpoint</a></td><td>The loop that carries changes across, and the one number it must not lose</td></tr>
    <!-- Living with It -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Living with It</h3>
    <h8>What the customer sees</h8></td>
    <td nowrap><code>LV-10</code></td><td><a href="#lv-10">Hiding the Lag</a></td><td>Four ways to answer "where's my order?"</td></tr>
    <tr><td nowrap><code>LV-11</code></td><td><a href="#lv-11">Decisions Ask the Book</a></td><td>What happens to a cancel button that believes the list</td></tr>
    <tr><td nowrap><code>LV-12</code></td><td><a href="#lv-12">Do I Need This?</a></td><td>Six symptoms, the cheapest cure for each, and when a second model pays</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 23 minutes</td></tr>
    <!-- Projections -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Projections</h3>
    <h8>One order, one projector</h8></td>
    <td nowrap><code>PR-13</code></td><td><a href="#pr-13">300 Milliseconds, Slowly</a></td><td>Where the order is while the customer looks for it</td></tr>
    <tr><td nowrap><code>PR-14</code></td><td><a href="#pr-14">The Number That Commits Late</a></td><td>How a projector without any error skips an order for ever</td></tr>
    <tr><td nowrap><code>PR-15</code></td><td><a href="#pr-15">Crash after the Row</a></td><td>Two saves, three orders, and only one of them is right</td></tr>
    <tr><td nowrap><code>PR-16</code></td><td><a href="#pr-16">Shipped before Paid</a></td><td>What the board does with version 3 when version 2 is missing</td></tr>
    <!-- Running It -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Running It</h3>
    <h8>Lag, rebuild, comparison</h8></td>
    <td nowrap><code>RU-17</code></td><td><a href="#ru-17">Black Friday</a></td><td>How 63 events a second too many become 44 minutes</td></tr>
    <tr><td nowrap><code>RU-18</code></td><td><a href="#ru-18">Rebuild beside the Living One</a></td><td>How long 1.095 billion cards take, and how to switch without a gap</td></tr>
    <tr><td nowrap><code>RU-19</code></td><td><a href="#ru-19">Nightly Comparison</a></td><td>What finds the mistakes that no program reports</td></tr>
    <tr><td nowrap><code>RU-20</code></td><td><a href="#ru-20">CQRS & Event Sourcing</a></td><td>Two ideas that are often sold together, and what their authors say</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three reports</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">Netflix Tudum, 2021 to 2025</a></td><td>Why an editor waited minutes for a preview of their own page</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">iconik, January 2020</a></td><td>A week of late search results, and a first suspicion that was wrong</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Ironclad's Green Rebuild</a></td><td>A new index with nothing in it, and a checkpoint that said "done"</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Four steps</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">Book, Board & Checkpoint</a></td><td>The smallest shop with two models</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Where's My Order?</a></td><td>A list that knows how late its board is, and a board that is built again</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Break It</a></td><td>Count twice, by dying at the right moment or by running twice</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Exercises</a></td><td>Four questions, from easy to hard</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-28</code></td><td><a href="#rf-28">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Formulas & Glossary</a></td><td>The sums of this page, and every word with an everyday image</td></tr>
    <tr><td nowrap><code>RF-30</code></td><td><a href="#rf-30">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A small stadium on a windy Saturday. No computer needed.

<a id="id-01"></a>
## `ID-01` Scorer's Book & Scoreboard
<!-- The Idea | A scene | Why 3,000 people don't ask the person who writes -->
Yusuf sits at the scorer's table and writes down the match, in ink. Each thing that happens gets the next line: goal, card, change of players. He never erases anything, and he never leaves out a line. His book decides what counts.

3,000 people want to know the score. If each of them asked him, and each answer took five seconds, he'd be talking for more than four hours. The match takes less than two, and he couldn't write a single line in that time.

![A stadium. Hugo and other fans stand in line at the scorer's table and ask for the score, the scorer and the cards. Yusuf says that he hasn't written the goal yet](./figures/crowd.svg)
*Figure 1: One person can't write the match down and tell it to everybody. The questions get in the way of the book.*

So the club has a big board, and Livia stands on a ladder in front of it. She reads Yusuf's new lines and hangs up numbers.

![Three large white digits on black plates, 254, under the painted word TARGET. Each digit consists of two halves with hinges](./figures/scoreboard.jpg)
*Figure 2: Digits at the cricket club of Highgate in London. Somebody changes them by hand, by turning over one half. The board shows the result and not how it came about. Photo: Acabashi, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), [source](https://commons.wikimedia.org/wiki/File:Highgate_Cricket_Club_manual_scoreboard_detail_at_Crouch_End,_London_1.jpg).*

The two hold the same match in two shapes. The book is made for writing: one line after the other, nothing twice. The board is made for looking: two large numbers, readable from the last row. Livia has worked out the score once, so that 3,000 people don't have to count goals.

![Yusuf writes line 27 at his table. Livia reads his new lines and stands on a ladder at the big board, which shows two to one](./figures/board.svg)
*Figure 3: Everybody looks at the board now. Yusuf has one reader left, and she only asks for the lines after the last one she has hung up.*

Two rules make this work:

- **The board knows nothing that isn't in the book.** Nobody hangs up a number because they saw a goal themselves.
- **Livia remembers which line she has reached.** After line 27 she looks for line 28, and nothing else.

<a id="id-02"></a>
## `ID-02` Second Yellow Card
<!-- The Idea |  | How a referee who trusts the board lets the wrong player stay -->
The board has a price: it's always a little late. For Hugo in the last row that's fine. He sees the goal on the board half a minute after he has cheered for it.

For the referee it isn't fine. In football a player who gets a second yellow card in one match gets a red one and has to leave. In this small league the referee, Ms. Okoro, doesn't keep her own list of cards. Now watch number 4.

![Three pictures. Yusuf writes the yellow card of number 4 as line 28 while the board still shows one to one. Livia hangs up the goal first. Number 4 fouls again, the board shows no card, and the referee gives him only a yellow one](./figures/yellow.svg)
*Figure 4: Nobody made a mistake in their own work. The referee took a decision from a board that was one line behind.*

1. Number 4 fouls. Yusuf writes "yellow, 4" as line 28. Livia is still busy with line 27, the goal.
2. She hangs up the goal.
3. Number 4 fouls again. The referee looks at the board, sees no card, and shows him yellow. He should have had to leave.

The cure isn't a faster Livia. However fast she is, there's always a moment in which the book knows more than the board. The cure is a rule: **whoever decides asks the book. Whoever only wants to know looks at the board.**

![Two pictures. The referee asks Yusuf whether number 4 has a card. He says yes, line 28. She shows red, which becomes line 29, while the board still shows no card](./figures/ask-the-book.svg)
*Figure 5: One question at the table, and the late board can't do any harm. There are few decisions in a match, so Yusuf has the time.*

<a id="id-03"></a>
## `ID-03` Storm & Second Board
<!-- The Idea |  | Why a lost board is a nuisance and a lost book is a disaster -->
In the second half a gust tears the board down. All numbers lie on the grass. How much of the match is lost? Nothing. Livia opens the book at line 1 and hangs everything up again.

![Three pictures. The board lies on the ground. Livia starts again at line 1 and has reached line 8. Ten minutes later she has reached line 32 and the board shows two to two](./figures/storm.svg)
*Figure 6: The board can be made again from the book at any time. The book can't be made again from the board, which doesn't know who got a card in which minute.*

It takes her ten minutes, and in these ten minutes 3,000 people see an empty or an old board. A club that has the space puts a second board next to the first, fills it in peace, and then turns the audience around.

At the beer stand there's another board, with another question: who has scored how often this season? Livia fills it from the same book. She makes one stroke for each goal. That board is more delicate than the big one. On the big board she hangs "2 : 1", and if she does it twice, it still says 2 : 1. At the beer stand a goal that she marks twice counts twice. So after an interruption she has to know exactly which line she had finished.

<a id="id-04"></a>
## `ID-04` From Stadium to Web Shop
<!-- The Idea |  | Which part of a shop is the book, the board and the ladder -->
You order a kettle in a web shop. Somewhere the order has to be written down carefully: is there one left, has it been paid, where does it go? A minute later you open "my orders" and want to see a picture of the kettle, the status and the parcel number, in one glance.

Those are the book and the board again. Two programs share the work: one takes orders and checks them, the other only shows lists.

![A phone orders through the order program, which writes to the tables of the book. A projector carries each change a moment later into the table my_orders, and the list program reads only from there](./figures/web-shop.svg)
*Figure 7: The order goes the upper way, and the list goes the lower one. Between them runs a program that does Livia's work. It's called a projector.*

| Word | In the stadium | In plain words |
|---|---|---|
| **Write model** | Yusuf's book | the place where changes are checked and stored. It's right by definition |
| **Read model** | the big board | the same facts, laid out for one kind of question |
| **Command** | "write down: yellow for number 4" | a request to change something. It can be refused |
| **Query** | "what's the score?" | a request to see something. It changes nothing |
| **Projector** | Livia | the program that carries changes from the write model to a read model |
| **Checkpoint** | "I've reached line 27" | the number of the last change that was carried over |
| **Lag** | the half minute until the goal hangs | how far the read model is behind |
| **Rebuild** | after the storm, from line 1 | throw a read model away and make it again |

**Where the picture stops being true.** Livia can always keep up with one match. A shop has evenings on which orders arrive faster than its projector works, and Level 3 computes one that ends 44 minutes behind. Yusuf writes one line at a time, while in a shop thousands of customers write at once, and their lines aren't always finished in the order of their numbers. And a board costs wood. A read model costs a program that somebody has to run, watch and repair for years.

**Where you've met it.** A search engine is a board for the web: it answers from its own copy of the pages, and a page that was changed this morning can still show up with yesterday's words. And if you've placed an order and didn't find it in your list right away, you may have been faster than the ladder.

**In one breath**: CQRS means that changes go to one place, which is careful, and questions go to another, which is laid out for the answer. A program carries the changes across, so the second place is a little late, and it can always be made again from the first. Whoever only looks may look there, and whoever decides asks the first place.

When does a shop really need the second place, and how is it kept true?

# Level 2: How it works
Maré is a web shop with a million orders a day. Its book is a database, and its fans are customers who open "my orders" 200 times a second.

The words for this level:

- **Server**: a computer that answers other computers. A **core** is one of the units in it that calculate, and "0.3 cores" means that one of them is busy for a third of the time.
- **Database**: a program on a server that keeps tables of rows and lets many others read and change them. Maré's is **PostgreSQL**, a widely used one. One speaks to it in **SQL**: `INSERT` adds a row, `UPDATE` changes rows, `SELECT` reads them.
- **Join**: putting rows of several tables together, such as an order with its customer's address.
- **Index**: a sorted list next to a table, like the one at the end of a book. With it the database finds rows without reading all of them.
- **Transaction**: several changes that become valid together or not at all. The moment they do is the **commit**.
- **Event**: a small record that says what has happened: "order 7,431,882 was placed". Maré's database keeps them in a table with increasing numbers, Yusuf's lines.
- **Replica**: a second server that copies every change of the first. **Cache**: a fast memory for copies of answers that were asked for before.
- **Queue**: a program that takes messages from one side and keeps them until the other side has fetched them. Kafka is a well-known one.
- **Service**: a program with its own task and often its own database, such as payments. Several services make up the shop.
- **HTTP**: the language in which phone and server talk. `POST` sends something, `GET` asks for something, and the answer begins with a number such as `201 Created`.
- **Median**: half of all looks were faster, half were slower. "1 in 100" is the time that only one look in a hundred exceeds.

```mermaid
flowchart TB
    P["phone"] -- "command" --> C["order program<br/>checks the rules"]
    P -- "query" --> Q["list program<br/>only reads"]
    C -- "one transaction" --> B[("tables of the book<br/>+ table events")]
    B -- "new events" --> J["projector<br/>with its checkpoint"]
    J -- "row + checkpoint" --> R[("table my_orders")]
    Q -- "reads 20 rows" --> R
```
*Figure 8: The parts. Commands go to the order program, queries to the list program, and only the projector connects the two sides.*

One order goes through it like this:

1. The phone sends the **command**: order these three things.
2. The order program checks the rules (is it in stock, does the bank hold the money?) and writes the order **and an event** in one transaction. The event gets number 9,001.
3. The phone gets its answer. For the customer the order is done.
4. The **projector** asks twice a second for events after its checkpoint. It finds number 9,001.
5. It writes one row into `my_orders` and moves its checkpoint to 9,001, again in one transaction.
6. The phone sends the **query**: my orders, please. The list program reads up to 20 rows from one table.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Orders | 1 M (million) a day = 11.6/s on average. 46.3/s in the busiest evening of a normal week, 116/s on Black Friday, the sale day in November on which the shop sells most | set, calc |
| Events | 4 for each order (placed, paid, shipped, delivered) = 185/s in that evening, 463/s on Black Friday | set, calc |
| "My orders" | opened 200 times a second in that evening, 500 on Black Friday. 20 orders with 3 things each | set, calc |
| Kept | 3 years = 1.095 B (billion) orders | set, calc |
| Projector | asks every 500 ms (milliseconds, thousandths of a second). One event for each commit: 5 trips to the database of 0.5 ms (begin, lock the checkpoint, card, new checkpoint, commit) = 2.5 ms, so 400 events/s | set, calc |
| The same with 100 events in one commit | 25 ms: the same 5 trips, and 22.5 ms (set) for 100 cards. So 4,000 events/s | set, calc |
| Goal for the lag | at most 1 s | set |
| Way from phone to server | 20 ms in each direction | set |
| Replica | 20 ms behind | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Maré is invented. Its orders and list views are those of [Access Patterns](../../requirements/access-patterns-read-write-ratio/README.md).

<a id="tm-05"></a>
## `TM-05` One Order in Two Shapes
<!-- Two Models | What is stored | Why the shape that is good for writing is bad for a list -->
Yusuf writes each fact once, because a fact that stands in two places can be corrected in one and forgotten in the other. A database for orders does the same, and a design in which each fact stands in exactly one place is called **normalized**. The name of the kettle stands in `product_texts`, its picture in `pictures`, the parcel number in `shipments`. It's the right design for changes: a new parcel number is one row in one table.

The screen wants the opposite. One line of "my orders" shows the name, the picture, the status, the city and the parcel number together, and they come from ten tables.

![Ten tables of the book, among them orders, order_lines, products, pictures, payments and shipments, are put together into one row for order 7,431,882](./figures/shapes.svg)
*Figure 9: The left side stores every fact once. The right side stores the finished answer.*

This is order 7,431,882 of 14 March 2026 in both shapes. The customer bought a kettle, a garden hose and a tea tin for 58.81 (59.90 for the things, minus 5.99 for a voucher, plus 4.90 for shipping), in cents 5881:

```text
$ python3 pg.py rows
THE BOOK
orders | 7431882 | 88213 | 51 | 2026-03-14 20:19:40+00 | 5881 | shipped
order_lines | 7431882 | 1 | 4711 | 1990
order_lines | 7431882 | 2 | 120034 | 2500
order_lines | 7431882 | 3 | 88 | 1500
payments | 7431882 | paid
shipments | 7431882 | 3 | MA-204-118

THE LINES FOR THE PROJECTOR, table events: number | order | version | what | facts
9001 | 7431882 | 1 | OrderPlaced | {"total": 5881, "things": ["kettle", "garden hose", "tea tin"], "customer_id": 88213}
9190 | 7431882 | 2 | OrderPaid | {}
3871204 | 7431882 | 3 | OrderShipped | {"carrier": "Rapid", "tracking": "MA-204-118"}

THE BOARD, table my_orders
88213 | 7431882 | version 3
{
    "at": "2026-03-14T20:19:40+00:00",
    "city": "Porto",
    "paid": "paid",
    "total": 5881,
    "status": "shipped",
    "things": [
        {
            "name": "kettle",
            "picture": "p/4711.jpg"
        },
        {
            "name": "garden hose",
            "picture": "p/120034.jpg"
        },
        {
            "name": "tea tin",
            "picture": "p/88.jpg"
        }
    ],
    "carrier": "Rapid",
    "tracking": "MA-204-118"
}
the card takes 345 bytes
```

The upper part is what a rule needs: has it been paid, is it shipped already? The middle part is Yusuf's lines about this order: what happened, in order. The lower part is one **denormalized** row: it repeats facts that already stand elsewhere, so that nobody has to collect them. It's called a card here. The list program reads 20 such cards and sends them on nearly as they are. The names are copied into the card on purpose. If the kettle is renamed next year, the card still shows what the customer bought, which for an order is even the better answer.

<a id="tm-06"></a>
## `TM-06` Commands & Queries
<!-- Two Models |  | What the four letters ask for, and what they don't -->
The referee and Hugo ask different things of the same match. In a program that means two separate parts:

- A **command** says what somebody wants: `PlaceOrder`, `CancelOrder`. It's checked against the rules, it can be refused, and it answers with little: "done, number 9,001" or "no, already shipped".
- A **query** says what somebody wants to see. It checks no rules except who may see it, and it changes nothing.

That's all the name asks for. Greg Young, who made the pattern known, wrote in 2010 that CQRS "is simply the creation of two objects where there was previously only one" [[1]](#r1). Separate tables, events and projectors are things it makes *possible*. There are four degrees, and each contains the one before:

| Degree | What is separate | Lag | What it costs |
|---|---|---|---|
| 1. Two parts of the code | the code for changes and the code for lists. Same tables | none | almost nothing |
| 2. A read table in the same transaction | also the tables | none | every command writes more, and waits for it |
| 3. A read table behind a projector | also the moment | a fraction of a second, or minutes | a program with a checkpoint, an alarm, a rebuild |
| 4. A separate store | also the database, such as a search index | the same | all of that, and one more system to run |

Most programs should have degree 1 and stop there. The same split inside a single class is [Command-Query Separation](../../../low-level-design/coupling-cohesion/command-query-separation/README.md).

At Maré the two look like this from outside:

```http
POST /orders                                   a command
{"customer": 88213, "things": [4711, 120034, 88], "voucher": "MARCH10"}

201 Created
{"order": 7431882, "status": "placed", "position": 9001}

GET /my-orders?at_least=9001                   a query
```

The number in `position` and `at_least` is the event's number. [Hiding the Lag](#lv-10) shows what it's good for.

<a id="cu-07"></a>
## `CU-07` Index, Replica, Cache First
<!-- Before You Split | Cheaper cures | What an index does for nine joins, measured -->
Before the club buys a board, Yusuf could turn his table around so that people can read along. The first cure for a slow list is nearly always a better way to ask the same tables. Here is the query of "my orders" in PostgreSQL 17, with nine joins, in a small copy with 400,000 orders that fit in memory:

| "My orders", 20 orders with 3 things each | Median | 1 in 100 | Cores for 200 looks/s |
|---|---:|---:|---:|
| Nine joins, no index on the customer | 18.73 ms | 20.75 ms | 3.773 |
| Nine joins, with that index | 1.17 ms | 1.43 ms | 0.237 |
| Read table, one row per order | 0.09 ms | 0.12 ms | 0.018 |

![Bars for one look at my orders. The way from the phone to the server and back takes 40 ms. Nine joins without an index take half of that, with an index about one millisecond, and the read table a fraction of one](./figures/look.svg)
*Figure 10: After the index, the database is the smallest part of the wait. The way of 40 ms is set, the rest is measured by pg.py on an Apple M1 Max. The whole output stands at the start of Level 3.*

Read it from top to bottom:

- **No index on the customer**: the database reads all 400,000 orders to find 20. This small table alone would keep 3.773 cores busy, and three years of orders are 2,700 times as many rows.
- **With the index** `(customer_id, created_at)` it goes straight to the 20 newest and does the nine joins only for them: 1.17 ms. For 200 looks a second that's 0.237 of one processor core.
- **The read table** needs only 0.09 ms. It's many times faster, and what it saves is a fraction of one core and about a millisecond, which nobody notices next to 40 ms of way.

The small copy lies in memory, and three years of orders don't. So here is the worst case by hand, in which nothing of an order is in memory. Its rows lie in five tables: one page of 8 KB for the order, and about seven more for its lines, payment, parcel and returns with their indexes. For 20 orders that's 160 pages. A flash drive takes about 0.1 ms for one (typ), so a look takes 16 ms, one page after the other, and 200 looks a second need 32,000 pages. The read table needs one page for each card, 20 in all: 2 ms, and 4,000 pages a second. Eight times fewer is worth something, but one modern flash drive delivers several hundred thousand a second (typ), and new orders, which are looked at most, are in memory anyway.

So at 200 looks a second the load of this list is **no reason** for a second model. At a hundred times as many it might be. That's the most common mistake with CQRS: nine joins look frightening, and nobody measures them on tables of the real size.

| Cure | What it does for the list | What it costs to keep true |
|---|---|---|
| **Index** on what is asked for | from reading everything to reading 20 rows | every new order writes one more entry. The database does it by itself |
| **[Cache](../../caching-strategies/cache-aside/README.md)** | an answer in 0.25 ms (set), if it's there | a delete after each of the 4 events. Each list belongs to one customer, so a copy is seldom read twice |
| **Materialized view**: the database stores a query's result | as fast as the read table | it's as old as its last refresh, and a refresh computes everything again: 4.3 hours for three years of orders, at the pace of this small copy (400,000 orders in 5.6 s) |
| **Replica** | nothing for a single look. It takes the looks away from the main server | one more server, 20 ms behind |
| **View**: a query with a name | nothing for the speed. The nine joins stand in one place in the code | nothing. PostgreSQL puts the query in the place of the name |

Try them from top to bottom when a single look is slow. The last two don't make it any faster. The stored result of a materialized view is only as new as its last refresh [[2]](#r2). PostgreSQL 17 can't refresh only what has changed: with `REFRESH MATERIALIZED VIEW CONCURRENTLY` readers can go on meanwhile, but the query still runs as a whole [[3]](#r3). A materialized view fits a sales report that may be a day old.

<a id="kt-08"></a>
## `KT-08` Read Table, Same Transaction
<!-- Keeping It True | How the board is filled | The second model without any lag, and what every order pays for it -->
Suppose the list needs its own table after all. The simplest way has no Livia: Yusuf hangs up the number himself before he writes the next line. In a database, the command writes the order and the card in **one transaction**.

```sql
BEGIN;
INSERT INTO orders ...;  INSERT INTO order_lines ...;  UPDATE products SET stock = ...;
INSERT INTO my_orders (customer_id, order_id, version, card) VALUES (88213, 7431882, 1, '{...}');
COMMIT;                                        -- the book and the board, together or not at all
```

There's no lag, no checkpoint and no "where's my order?". What does it cost? The same small copy, placing one order after the other:

| Placing one order | Median | 1 in 100 | Log |
|---|---:|---:|---:|
| The order alone | 0.12 ms | 0.18 ms | 1,093 bytes |
| With a read row in the same transaction | 0.15 ms | 0.20 ms | 1,590 bytes |
| With an event for a projector | 0.15 ms | 0.21 ms | 1,608 bytes |

*Log* is what the database writes down for each order to survive a crash and to feed its replicas. With the read row it's 1,590 bytes for each order instead of 1,093. The event for a projector costs the order about as much as the finished row does, so a projector doesn't make ordering cheaper. Right after a checkpoint it's far more, 15,694 bytes: a checkpoint is the moment at which PostgreSQL has brought its files up to date (a different thing from a projector's checkpoint). It stores rows in pages, blocks of 8 KB, and copies each whole page into the log when it's changed for the first time after that, and at first nearly every order meets such pages. The times are for programs on the same computer. A server that reaches its database over a network adds a trip of 0.5 ms for each statement.

It ends in three places:

- **The board is in another database.** A transaction covers one database. A search index can't take part in it.
- **There are many boards.** With six of them every order writes to six more tables, and a mistake in the sixth refuses an order that was fine.
- **One card holds what many write.** A row "sales today" is changed by every order, so they all wait for each other. An order's own card has no such line.

Until one of these is true, this is the better design. It has the speed of a read model and no lag. Two duties stay: every command that changes an order has to change its card too, and a new field on the card means filling all old cards once ([Rebuild](#ru-18)).

<a id="kt-09"></a>
## `KT-09` Projector & Checkpoint
<!-- Keeping It True |  | The loop that carries changes across, and the one number it must not lose -->
When the board can't be part of the transaction, somebody has to climb the ladder. The command writes only an event next to the order, in the same transaction, so there's never an order without an event ([Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md)). The projector is a loop. This is its outline, and [Build your own](#by-24) has the real one in 8 lines:

```python
while True:
    events = events_after(checkpoint, limit=100)          # WHERE seq > 9000 ORDER BY seq LIMIT 100
    for seq, event in events:
        begin()
        if lock_checkpoint() < seq:                       # SELECT ... FOR UPDATE: a second copy of this program waits here
            apply(event)                                  # write or change the card
            save_checkpoint(seq)                          # in the same database as the card
        commit()                                          # both, or neither
        checkpoint = seq
    if len(events) < 100:                                 # a full round means that more is waiting: go on at once
        sleep_until_the_next_half_second()
```

- **The checkpoint lives with the board**, in the same database and the same transaction. If the projector dies in the middle, both changes are gone, and the next start reads the same event again. [Crash after the Row](#pr-15) shows what happens otherwise.
- **`apply` is written so that twice is as good as once.** "Status = shipped" can be done twice. "Number of orders + 1" can't, like the strokes at the beer stand.
- **There's one projector for each board.** Every board has its own checkpoint, so a slow one holds up nobody else.
- **Two copies of it must not count twice.** When a new version is installed, the old and the new program often run side by side for a few seconds. Both have read the same events. That's why the checkpoint is read again under a lock, inside the transaction: whoever comes second sees that the line is done. [Break It](#by-26) shows a board with 20 orders instead of 10 without that line.
- **It's a program of its own.** It can run on any server that reaches both databases. If it stops, orders still come in, and only the board gets older.
- **The projector contains no rules.** It doesn't decide whether an order may be shipped. That has been decided when the event exists.

This outline has one trap. Picture two people who write in the same book. One takes line 9,001 and is still writing, the other takes line 9,002 and is done. Whoever reads now sees 9,002, notes it, and never comes back for 9,001. [The Number That Commits Late](#pr-14) shows it and repairs it.

The events can also travel through a queue such as Kafka, or be read from the log in which the database notes all its own changes ([Change Data Capture](../../../data-engineering/pipelines/change-data-capture/README.md)). Somebody still has to turn them into cards, so the projector remains. The loop stays the same, only the checkpoint has another name. Kafka calls it the *offset*.

<a id="lv-10"></a>
## `LV-10` Hiding the Lag
<!-- Living with It | What the customer sees | Four ways to answer "where's my order?" -->
Hugo doesn't mind a board that's half a minute late. But if he had scored the goal himself, he'd look at once. A customer who has just ordered is in that position: they notice a lag that nobody else sees. This wish is called [read-your-writes](../../../distributed-systems/consistency-models/read-your-writes/README.md), and there are four usual ways to grant it:

| Way | How | Where it fails |
|---|---|---|
| **Show the answer of the command** | after `201 Created` the phone puts the order into the list itself | on the customer's second device, and after the app was closed |
| **Bring the number, fill the gap** | the phone asks for "at least 9,001". If the board is behind, the list program fetches this customer's orders that have changed since the board's checkpoint from the book, and puts them in the place of the old cards | if the phone has lost the number. Works however late the board is |
| **Bring the number, wait** | the same, but the list program waits until the checkpoint has reached 9,001. In the slow motion of Level 3 that's 184 ms | when the lag is longer than the time limit. Then it needs one of the others |
| **Read from the book for a while** | for 10 s after a command this customer's lists come from the book | when the lag is longer than those 10 s. The old query has to stay in the code |

The first is free and enough for many apps. The second is the most robust one, and step 3 of [Build your own](#by-25) has it. It has three traps:

- **Read the checkpoint before the cards.** The other way round, the projector can save the order between the two: the cards are still without it, the checkpoint already says 9,001, and the list believes that it's complete.
- **Fetch all changed orders of this customer, not only the one with the number.** Whoever orders twice in a minute has kept only the second number.
- **Look for the customer's own orders, never for "the order of event 9,001".** The number comes from the phone, and anybody can send another one. It may only say how fresh the answer has to be.

What doesn't help is a longer pause in the app: the lag has no upper limit.

<a id="lv-11"></a>
## `LV-11` Decisions Ask the Book
<!-- Living with It |  | What happens to a cancel button that believes the list -->
The list says "paid" and shows a button: cancel. While the customer thinks about it, the warehouse has handed over the parcel. If the program believed the list, it would pay the money back for a parcel that's on its way. That's the second yellow card.

So the button only sends a command, and the command asks the book, in the same statement that makes the change:

```sql
UPDATE orders SET status = 'cancelled'
WHERE order_id = 7431882 AND status IN ('placed', 'paid');   -- 1 row: cancelled. 0 rows: too late, say so
```

The check and the change are one step here, so nothing can happen between them. The list may be as late as it likes: at worst it shows a button that answers "sorry, it's already on its way".

The same goes for the stock. How many people would buy the last piece of a popular product again, if the shop decided from a late board?

```text
$ python3 lag.py stock
product 77, in 5 % of all orders     sold/s     board late by     sold in that time
busiest evening of a week              2.31           0.37 s                   0.8
Black Friday, 100 in one commit        5.79           0.28 s                   1.6
Black Friday, one by one               5.79       2,636.67 s              15,258.5
```

In the last row the board is 2,637 s late, because on that evening more events arrive than the projector can carry ([Black Friday](#ru-17) computes it). By hand: 5.787 sales a second × 2,636.67 s = 15,258. Even on a good evening it's about one sale too many each time a product runs out. A faster projector makes that number smaller, and only the question to the book makes it zero.

A board may still show "only 3 left". That's information. It becomes a decision when the shop takes the money.

<a id="lv-12"></a>
## `LV-12` Do I Need This?
<!-- Living with It |  | Six symptoms, the cheapest cure for each, and when a second model pays -->
Most teams can stop early. Look for your symptom, try the cure next to it, and measure before you go on.

| Symptom | Cheapest cure | A second model pays when |
|---|---|---|
| The list is slow, and the database reads far more rows than it returns | an [index](../../../data-storage/index-types/composite-indexes/README.md) | never for this reason alone |
| The code for rules and the code for lists get in each other's way | two parts of the code, the same tables (degree 1) | the two shapes still fight over the same tables |
| The main server is busy with questions that may be a little old | a replica | the replica is busy too, because every single question is expensive |
| A report over millions of rows | a materialized view, made new at night | the refresh takes longer than the report may be old |
| Another kind of question: search for words, sums per customer | an index for words in the same database, or a read table in the same transaction | the store for this question is another system |
| The list needs data of several services with their own databases | ask each service and put the answers together in the program | you have to **sort or filter** by a field of another service, or the services' failures add up |

The last row is the strongest reason in practice, because a join across the databases of separate services doesn't exist. If "my orders" asks four services and each answers 99.9 % of the time, all four answer in 0.999⁴ = 99.6 % of cases, so 4 of 1,000 lists have a hole instead of 1. And "all my orders that are out for delivery, newest first" can't be asked at all if the status lives in one service and the date in another. A read table whose projector reads the events of all four has both in one row, and it still answers when they don't, with old data.

Three costs stand against it, for each read model and for as long as it lives: a program with an alarm ([Black Friday](#ru-17)), a way to build it again ([Rebuild](#ru-18)), and a program that compares the board with the book each night, because nothing else finds a wrong card ([Nightly Comparison](#ru-19)). A team that doesn't want to run these three should stay with the join.

We've seen that the board is late by a fraction of a second, and that it depends on one number. What happens inside this fraction, and how can that number lie?

# Level 3: Under the hood
The same half second again, now with a clock, and then the four ways in which a board goes wrong.

All measurements on this page come from this machine:

| Part | Value |
|---|---|
| Computer | Apple M1 Max, macOS. Other programs were kept away while a measurement ran |
| Database | PostgreSQL 17, 1 GB of shared buffers, one connection, no parallel workers, everything in memory |
| Repeated | every measurement ran three times, and the lowest value is shown. The slowest looks of a real evening are slower |
| What it can't show | a network, a full disk, a power cut. With PostgreSQL's default on macOS (`wal_sync_method = open_datasync`) a commit may still lie in the drive's own cache. Only `fsync_writethrough` prevents that [[13]](#r13). So safe commits take longer |

The three measurements in full. Level 2 has used the first two:

```text
$ python3 pg.py all
my orders, 20 orders with 3 things each         median   1 in 100  cores for 200/s
nine joins, no index on the customer          18.73 ms   20.75 ms            3.773
nine joins, with that index                    1.17 ms    1.43 ms            0.237
read table, one row per order                  0.09 ms    0.12 ms            0.018
read table: 540 B a row with its page, 49 B in the index, so three years take 644 GB
materialized view of these 400,000 orders, made new: 5.6 s = 71,291 orders/s
at that pace the 1,095,000,000 orders of three years take 4.3 hours

placing one order                               median   1 in 100         log
the order alone                                0.12 ms    0.18 ms     1,093 B
+ read row in the same transaction             0.15 ms    0.20 ms     1,590 B
+ event for a projector                        0.15 ms    0.21 ms     1,608 B
right after a checkpoint, with the read row and copies of whole pages: 15,694 B

the projector, one connection                 one commit    events/s
    1 events in one commit                         0.11 ms       8,920
   10 events in one commit                         0.13 ms      73,425
  100 events in one commit                         0.43 ms     228,387
 1000 events in one commit                         3.45 ms     284,011
```

<a id="pr-13"></a>
## `PR-13` 300 Milliseconds, Slowly
<!-- Projections | One order, one projector | Where the order is while the customer looks for it -->
Livia's half minute is 304 ms here. The customer orders, sees "thank you", opens the list, and the order isn't there. Nothing is broken: the order has been safe since the first moment.

![Slow motion in nine steps. The order becomes line 9001 in the book. The phone asks the board, which has reached 9000, and shows no order. After 300 ms the projector carries the line to the board, and the second look finds it](./figures/slow.svg)
*Figure 11: The list fails between 0 and 304 ms, and only for the one person who knows that there should be something.*

The times come from step 3 of [Build your own](#by-25), on a clock that the program moves by hand:

```text
$ python3 step3.py
   0 ms  the order is saved as line 9001, the board has reached 9000
  21 ms  the phone shows "thank you"
 100 ms  the customer taps "my orders"
 120 ms  the list is read (board): nothing
 141 ms  the phone shows it: where's my order?
 300 ms  the projector asks for new lines
 304 ms  row and checkpoint are saved, the board has reached 9001
 400 ms  the customer pulls the list down again
 420 ms  the list is read (board): [7431882]
 441 ms  the phone shows it: there it is
```

| Time | Who | What happens |
|---:|---|---|
| 0 ms | order program | commits the order and event 9,001 in one transaction |
| 21 ms | phone | shows "thank you", after 20 ms of way and 1 ms of work |
| 100 ms | customer | taps "my orders" |
| 120 ms | list program | reads the board, which has reached 9,000. No order |
| 141 ms | phone | shows the list without it |
| 300 ms | projector | wakes up and asks for events after 9,000 |
| 304 ms | projector | has saved the card and the checkpoint 9,001. That's 2.5 ms for the five trips, rounded up with its own work |
| 420 ms | list program | reads the board again, for the second tap at 400 ms. The order is there |

Where do the 300 ms come from? The projector asks every 500 ms, so an event waits 250 ms on average until somebody comes for it. At 185 events a second each round brings 93 of them, which takes 231 ms at 2.5 ms each, and on average half of that stands before you: together 250 + 116 = 366 ms, the 0.37 s of the table below. Asking more often helps with the first part only. PostgreSQL can also wake the projector itself (`LISTEN` and `NOTIFY`), which removes nearly the whole first part. The projector still has to ask now and then: the database forgets who was listening as soon as the connection ends [[14]](#r14), so a call during that time is lost.

With the number in its pocket the phone gets another answer in the same half second:

```text
$ python3 step3.py remember
   0 ms  the order is saved as line 9001, the board has reached 9000
  21 ms  the phone shows "thank you" and keeps the number 9001
 100 ms  the customer taps "my orders"
 120 ms  the list is read (board + own order from the book): [7431882]
 141 ms  the phone shows it: there it is
 300 ms  the projector asks for new lines
...
```

The board is as late as before. The list program noticed it, because 9,000 is less than 9,001, and fetched the customer's newer orders from the book.

![A person seen from behind copies numbers from a sheet of paper onto a large blackboard with American shares, at the stock exchange in Amsterdam](./figures/exchange.jpg)
*Figure 12: A projector in Amsterdam, 1938. The sheet in the left hand is the source, the blackboard is the read model with "previous price" and "today", and the row under the chalk is the checkpoint. Most rows below it are still empty. Photo: Ben van Meerendonk, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/), [source](https://commons.wikimedia.org/wiki/File:Effectenbeurs_van_Amsterdam_00-00-1938_-7106.jpg).*

<a id="pr-14"></a>
## `PR-14` The Number That Commits Late
<!-- Projections |  | How a projector without any error skips an order for ever -->
Yusuf writes line 28 after line 27 is finished. In a database many people write at once. Suppose two of them take the numbers 2 and 3, and the one with number 3 is finished first. Livia reads line 3, notes "I've reached 3", and never looks at line 2 again.

A `bigserial` column takes its number from a *sequence*, and a sequence hands out numbers when a row is **written**, not when it's **committed**. The number is never given back either, so the documentation says that a sequence can't promise numbers without gaps [[5]](#r5). Here it is on a real PostgreSQL 17, with three connections:

```text
$ python3 pg.py late
Ana        BEGIN, her order gets number 2. No COMMIT yet
Ben        BEGIN, his order gets number 3, COMMIT
projector  what is newer than 1?   3 order of Ben.  Checkpoint = 3
careful    what is finished?       nothing new. Somebody older is still writing
Ana        COMMIT
projector  what is newer than 3?   nothing. Number 2 will never be read
careful    what is finished?       2 order of Ana, 3 order of Ben

The number and the transaction can also run against each other:
Ben        older number, younger transaction: 4. No COMMIT yet
Ana        younger number, older transaction: 5, COMMIT
careful    with the checkpoint (transaction, number): first 5 Ana again, then 4 Ben again
by number  with the checkpoint 5: nothing. Number 4 is lost, in spite of the guard
```

![Four lanes over time. Ana's order gets number 2 and stays open. Ben's order gets number 3 and commits. The projector asks for everything newer than 1 and sees only 3. Ana's order commits. The projector asks for everything newer than 3 and sees nothing](./figures/late.svg)
*Figure 13: The projector can't see that number 2 exists. From its place, a number that's still being written looks the same as one that was never used.*

How often does it happen? Set that 1 transaction in 1,000 stays open for 100 ms after it took its number, because it waits for a lock:

```text
$ python3 lag.py lost
185 events/s, 1 in 1000 stays open 100 ms, the projector asks every 500 ms
simulated: 13,482 slow ones in 20 hours, 2,485 never read = 18% = 124 an hour
formula:   100/500 x (1 - (1 - e^-18.5) / 18.5) = 19% = 126 an hour
```

By hand: the projector asks once in 500 ms, so it comes by during the open 100 ms in 1 of 5 cases, and nearly always another event has been committed by then. That makes 19 % of the slow ones, about 126 orders' events in an hour of the evening. No error is logged, and the lag looks perfect.

Three cures, all in use:

| Cure | How | What it costs |
|---|---|---|
| **Wait for the oldest writer** | store the transaction's own number `tx` in each event, and read only events whose transaction is older than every one that's still open: `tx < pg_snapshot_xmin(pg_current_snapshot())` [[6]](#r6). That's the "careful" reader above | one forgotten transaction that has written something stops all boards, even if it's in another database of the same server: they all share one counter for transactions [[15]](#r15). One that has only read does no harm |
| **Remember the holes** | note "2 is missing" and look for it again for a while. The Axon framework keeps such a list of gaps, with a limit of 60 s and 10,000 numbers by default in version 4.10 [[8]](#r8) | a writer that's slower than the limit is still lost |
| **Read the database's log** | [Change Data Capture](../../../data-engineering/pipelines/change-data-capture/README.md) delivers transactions in the order of their commits | one more system, and a log that grows if the reader stops |

**The checkpoint of the careful reader is a pair**, transaction and number, and it reads `ORDER BY tx, seq`. The second half of the output shows why. A transaction gets its own number when it writes for the first time, and the event may come much later. So Ana's older transaction can hold the younger event number. A checkpoint that remembers only the event number loses number 4 even with the guard. For the customer's "at least 9,001" this means that the phone gets the pair as well, and the lock in the loop compares pairs. The number `tx` belongs to this one server: if the tables are copied to a new one, its counter starts elsewhere, and the checkpoint has to be set anew. And two events of one order can still come in the wrong order, which [versions](#pr-16) sort out.

The Marten library does the first for .NET and calls the safe number the *high water mark*. When a hole stays open, it asks whether any running transaction could still fill it, and moves on only if there's none [[7]](#r7). If you write your own projector, this is the test to run first.

<a id="pr-15"></a>
## `PR-15` Crash after the Row
<!-- Projections |  | Two saves, three orders, and only one of them is right -->
Livia marks a goal at the beer stand and then notes the line. A gust catches her between the two. When she comes back, her note says that this goal is still to do. The order of the two saves decides what a crash does:

| Order | After a crash in between |
|---|---|
| Checkpoint first, then the row | the change is **missing**, for ever |
| Row first, then the checkpoint | the change is done **twice** |
| Both in one transaction | neither has happened, and the next start repeats it |

Here a projector dies three times between the two saves. First the row is saved before the checkpoint, then the checkpoint before the row, and then both in one transaction:

```text
$ python3 break.py apart
died at line 3: board shows 3 orders, checkpoint 2
died at line 6: board shows 7 orders, checkpoint 5
died at line 9: board shows 11 orders, checkpoint 8
in the end: board 13 orders and 130.00, book 10 orders and 100.00, counted twice: 3
```

```text
$ python3 break.py first
died at line 3: board shows 2 orders, checkpoint 3
died at line 6: board shows 4 orders, checkpoint 6
died at line 9: board shows 6 orders, checkpoint 9
in the end: board 7 orders and 70.00, book 10 orders and 100.00, missing: 3
```

```text
$ python3 break.py together
died at line 3: board shows 2 orders, checkpoint 2
died at line 6: board shows 5 orders, checkpoint 5
died at line 9: board shows 8 orders, checkpoint 8
in the end: board 10 orders and 100.00, book 10 orders and 100.00, counted twice: 0
```

The board of the first run shows 130.00 for a customer who spent 100.00, and that of the second shows 70.00. Nothing will ever correct them: every line of the book was read, and the checkpoint is at the end.

If the board lies in a store that can't put the row and the checkpoint into one transaction, save the row first and make it harmless to repeat. That works for "status = shipped". For sums it takes a note of what has been counted, which is exercise 2.

<a id="pr-16"></a>
## `PR-16` Shipped before Paid
<!-- Projections |  | What the board does with version 3 when version 2 is missing -->
Livia reads one book from top to bottom, so she never sees a second half before the first. Two helpers who share the pages can overtake each other. The same happens to events if several projectors share the work, if a failed event is tried again later, or if payments and parcels send their events on different ways.

So each event carries a **version** of its order: placed is 1, paid is 2, shipped is 3. Now 1, 3, 2 arrive. Three rules, and what the card says at the end (the program is in the answers to exercise 3):

```text
$ python3 answers.py versions
as_it_comes {'status': 'paid', 'version': 2, 'tracking': 'MA-204-118', 'paid_at': '20:21'}
newer_only  {'status': 'shipped', 'version': 3, 'tracking': 'MA-204-118'}
in_order    {'status': 'shipped', 'version': 3, 'paid_at': '20:21', 'tracking': 'MA-204-118'}
```

- **As it comes** ends with "paid" for a parcel that's on its way. The old event overwrote the new one.
- **Newer only** has the right status. But version 2 was thrown away, and with it the time of the payment.
- **In order** keeps version 3 aside until version 2 is there. It's complete, and it needs a place for the waiting ones and an alarm if one waits too long.

Which one is right depends on what an event contains. If each carries the **whole order**, "newer only" is perfect, because the newest one contains everything. If it carries only the **change**, you need the order. The two kinds are compared in [Event Notification vs State Transfer](../event-notification-vs-state-transfer/README.md).

It's easier not to get there: give all events of one order to the same projector, for example by the remainder of its number. Order between *different* orders matters to nobody on this board.

<a id="ru-17"></a>
## `RU-17` Black Friday
<!-- Running It | Lag, rebuild, comparison | How 63 events a second too many become 44 minutes -->
Livia has one pair of hands. As long as fewer lines arrive than she can hang up, she's half a minute behind. If more arrive, she isn't "a little slower": she falls behind further with every minute, until the match calms down.

Maré's projector manages 400 events a second. The evening of Black Friday brings 463.

![Minutes behind the book over the evening. On a normal evening the line stays at zero. On Black Friday it climbs from about a quarter to five to 44 minutes at 22 o'clock, turns around a little later and is back at zero just after midnight](./figures/friday.svg)
*Figure 14: Customers who order at 22:00 see their order at 22:44. Computed by lag.py from the set course of the day.*

```text
$ python3 lag.py friday
the evening from 18 to 22          arrive   can do  waiting at 22:00  delay at 22:00  caught up at
busiest of a normal week            185/s    400/s                 0          0.37 s        always
Black Friday                        463/s    400/s         1,054,666      2,636.67 s         24:04
Black Friday, 100 in one commit     463/s   4000/s                 0          0.28 s        always
by hand, the four hours alone: (462.96 - 400) x 14,400 s = 906,667 events, / 400 = 38 minutes
```

By hand: from 18 to 22 o'clock 63 events a second are left over, which makes 906,667 in four hours, and at 400 a second they need 38 minutes. The 6 minutes on top were already waiting at 18:00, because the rise in the afternoon crosses the limit of 400 at about 16:42, before the evening begins. The longest delay, 45 minutes, comes only at about 22:20, when fewer events arrive again than the projector can do. The shop has been quiet for a while when the line is finally back at zero, four minutes after midnight.

The cure stands in the last row but one: put 100 events into one commit. The five trips to the database are then paid once instead of a hundred times. The projector on this Mac, without any network, shows the same direction:

| Events in one commit | Time of the commit | Events a second |
|---:|---:|---:|
| 1 | 0.11 ms | 8,920 |
| 10 | 0.13 ms | 73,425 |
| 100 | 0.43 ms | 228,387 |
| 1,000 | 3.45 ms | 284,011 |

Here a single commit is cheap, because the trips are missing, so one can't size a server with it. What it shows is where the time goes: ten events in one commit take hardly longer than one, so most of it is the commit itself. Two things to watch: a batch that fails is repeated as a whole, and one broken event stops the other 99. After a few tries it has to be put aside, with an alarm.

**Alarm on time, not on number.** "1,000 events are waiting" means 2.5 s if the projector does 400 a second, and for ever if it's dead. Measure the age of the oldest event that hasn't been carried over. One case escapes: a projector that dies on a quiet night has nothing waiting, so its lag is zero until the next order comes. So let it also report every minute that it's alive. More about both in [Consumer Lag](../../../distributed-systems/delivery-guarantees/consumer-lag/README.md).

<a id="ru-18"></a>
## `RU-18` Rebuild beside the Living One
<!-- Running It |  | How long 1.095 billion cards take, and how to switch without a gap -->
After the storm the board stays empty for ten minutes. A shop can't do that, so it builds the new board next to the old one. The reason is seldom a storm. Usually somebody wants one more field on the card, or found a mistake in `apply`.

```mermaid
sequenceDiagram
    participant B as book
    participant N as my_orders_v2 (new)
    participant O as my_orders (old)
    Note over B,O: customers read the old board all the time
    B->>N: 1. note the number P that is safe now
    B->>N: 2. copy all orders, in small steps
    B->>N: 3. read the events after P, until caught up
    N->>B: 4. compare with the book
    O->>N: 5. swap the names in one transaction
    Note over O,N: 6. keep the old one for a week, still fed
```
*Figure 15: The old board is right until the last moment, and the way back stays open for a week.*

1. **Note the number first, then copy.** An order that changes during the copy is then in both the copy and the events, and with versions twice does no harm. The other way round leaves a hole. P has to be a *safe* number in the sense of [The Number That Commits Late](#pr-14). For the versions, the row in `orders` has to carry the number of its last event, and the copy takes it along.
2. **Copy from the tables, in small steps**, such as 5,000 orders for each transaction. One transaction for the whole copy would stay open for days, and since it writes on the same server, the careful reader of every living board would wait for it. Why not from the events? Maré deletes them after a week, so line 1 of the book is long gone. A system that keeps all its events can start there instead, as in step 4 of Build your own.
3. **Catch up**, until the checkpoint is as close as on the living board.
4. **Compare**, see the next topic.
5. **Switch** by swapping two names in one short transaction, and the names of the two checkpoints with them. Otherwise a projector goes on with the other board's number. In PostgreSQL a rename waits until every running query on the table has ended, and all new ones stand in line behind it. So set `lock_timeout` to a second, and try again if it fails.
6. **Keep feeding the old one** for a week. If the new one is wrong, swap back.

How long does it take? The copy reads from the server on which customers are ordering at the same moment, so it isn't allowed to run at full speed.

```text
$ python3 lag.py rebuild
rows/s     days     orders placed meanwhile
   500     25.3        25,347,222
 1,000     12.7        12,673,611
 2,000      6.3         6,336,806
 5,000      2.5         2,534,722
10,000      1.3         1,267,361
20,000      0.6           633,681
50,000      0.3           253,472
copy at 5,000/s: 2.53 days, meanwhile 10.1 M events, read at 4,000/s in 43 minutes
```

![Days against rows a second, both axes with unequal steps. The line falls from 25 days at 500 rows a second to about 6 hours at 50,000. Maré's point lies at 5,000 rows and 2.5 days](./figures/rebuild.svg)
*Figure 16: Ten times the speed is a tenth of the time. The question is how much the book can spare. Computed by lag.py.*

By hand: 1,095,000,000 / 5,000 = 219,000 s = 2.53 days (5,000 is set). The copy also has a deadline. The events after P are needed at the end, and Maré deletes them after 7 days: 1,095,000,000 / (7 × 86,400 s) = 1,811 rows a second is the least. The first two rows of the table end with a hole, unless the events are kept longer.

Reading the copy from a replica would spare the main server and allow more, if the replica has got as far as P before the copy begins. During these days both boards need space, 644 GB each at the size measured above. And the time is a number to know *before* a board breaks: whoever has never rebuilt it learns it on the worst day.

<a id="ru-19"></a>
## `RU-19` Nightly Comparison
<!-- Running It |  | What finds the mistakes that no program reports -->
After the match Yusuf and Livia go through the board together. It's the only way to find a goal that nobody hung up, because an error message exists only for things that somebody noticed. The lost number of [PR-14](#pr-14), a double count, an `apply` with a mistake: in all three the projector is healthy and the lag is fine.

The comparison takes orders from the book, works out what the card should say, and compares. Three rules decide whether it's worth anything:

- **Leave out what's too young.** An order with an event after the checkpoint isn't wrong, only late. `compare` in step 4 of Build your own does that with `e.seq > checkpoint`. Read the checkpoint, the book and the board in one transaction that sees a single moment (`REPEATABLE READ` in PostgreSQL), or the projector moves on in between.
- **Work it out from the tables, with other code.** If the comparison calls the same `apply` as the projector, it has the same mistake and finds nothing. If it reads a copied column, it checks a copy against a copy.
- **Compare the content, not only the number of rows.** The same count can hold a wrong status. Compare the fields, or a checksum over them.

Not everything has to be read every night. Four million events touch at most four million orders a day, which is 13 minutes at 5,000 rows a second (4,000,000 / 5,000 = 800 s). Another 1 % of the old orders, 10.95 million, takes 37 minutes, and after 100 nights each order has had its turn.

A difference is repaired by writing the card anew from the book. But count the differences and look for their cause. Repairing in silence hides a mistake that makes new ones every day.

<a id="ru-20"></a>
## `RU-20` CQRS & Event Sourcing
<!-- Running It |  | Two ideas that are often sold together, and what their authors say -->
In the stadium the book *is* a list of events: nobody writes down "2 : 1". Maré's book is different. Its truth is the row in `orders` with the current status, and the events are only messages for Livia, deleted after a week. Both are CQRS, and only the stadium is [event sourcing](../event-sourcing/README.md).

| | CQRS with tables (Maré) | CQRS with event sourcing (the stadium) |
|---|---|---|
| The truth is | the current row | the list of all events, for ever |
| "What was the status on Tuesday?" | not known, unless somebody stored it | read the events until Tuesday |
| A rule needs the current state | read the row | add up the events of this order |
| Rebuild a board | copy the tables, then the events since | read from line 1 |
| Each can live without the other | yes | hardly: nobody wants to add up events for a list |

Young drew that line himself in 2010: CQRS isn't eventual consistency, isn't events and isn't event sourcing [[1]](#r1). Martin Fowler warned a year later that "you should be very cautious about using CQRS". Most of the cases he had met until then had not gone well, and he wants it only for single parts of a system, never for the whole [[4]](#r4). Microsoft's guide says today that it might not suit a domain with simple rules, or screens that just show and change records [[9]](#r9).

For Maré this means: "my orders" and perhaps the search get a board of their own. The address book, the vouchers and the opening hours don't.

<a id="rc-21"></a>
## `RC-21` Netflix Tudum, 2021 to 2025
<!-- Real Cases | Three reports | Why an editor waited minutes for a preview of their own page -->
Tudum is the fan site of Netflix, with more than 20 million members a month. Editors write pages in one system, visitors read them from another. At the end of 2021 its team chose something "similar to" CQRS, for good reasons: the editors' side keeps comments, revisions and schedules, and a visitor only needs the newest finished page [[10]](#r10).

**What people saw.** An editor changed a page, opened the preview, and saw the old one. As the site grew, the wait grew too, to minutes.

**What happened inside.** A change took five steps, and each had its own delay:

```mermaid
flowchart TB
    A["editor saves in the editing system"] -- "webhook: something has changed" --> C["ingestion service builds the page"]
    C --> D["Kafka"] --> E[("Cassandra")]
    E -- "refreshed key by key" --> F["copy in the memory of each server"]
    F --> G["page or preview"]
```
*Figure 17: The path of a change in the first design. The measurement pointed at the last copy, not at Kafka.*

**The cause.** Measuring showed that the delay came from the service that delivers page data. It kept a full copy in memory (a *near cache*) and refreshed it in the background, key by key. The report gives an example: with 60 keys and a cycle of 60 seconds, one key is renewed each second. More content means more keys, so a cycle takes longer.

**What was changed.** The team took out the page data service, the database behind it and Kafka, and put RAW Hollow in their place, a store that keeps the whole data set compressed in the memory of each server that reads it. Three years of page data, before the details are filled in, take 130 MB there, a quarter of the uncompressed size. Previews now take seconds instead of minutes, and building the home page fell from about 1.4 s to about 0.4 s. How long a preview took exactly isn't public.

They kept the two models, as the title of the report says. What went away were the stations between them, and with them the second board behind the first. In the stadium: Livia was fast, but between her and the audience stood somebody who repainted the board one digit at a time.

<a id="rc-22"></a>
## `RC-22` iconik, January 2020
<!-- Real Cases |  | A week of late search results, and a first suspicion that was wrong -->
iconik is a service in which companies manage their videos and images. The files' data is stored in one place, and a search index is filled from it through queues of messages: a board for the question "where's that clip?" [[11]](#r11).

**What people saw.** New files didn't appear in the search, and lists showed old information. At the end of the week more than an hour passed between an action and its result.

| Date in 2020 | What happened |
|---|---|
| January 23 | first reports. The queues are long and then empty again. Support blames "bulk actions" (customers who change many files at once), as in earlier cases |
| January 25 and 26 | staff see many tasks for the index and start more workers by hand. That helps for a while |
| January 27 | work begins on separating bulk actions from single ones |
| January 28 | the delays become more frequent, more customers notice |
| January 30 | the cause is found: one customer's cloud storage is being scanned. The scan is stopped, and the backlog takes a few more hours |

**The cause.** The scan produced large numbers of updates in short bursts, more than the workers could handle. It took a week to find, because the system had lost the information about who had started a task, and because the bursts looked like bulk actions.

**What was changed.** Updates by a person's click got their own way, separate from the masses. The team had planned that already. It also announced that it would move the queue servers to machines of their own and make the origin of such a load visible.

For your own projector: each event needs to say **who caused it**, and a mass of old changes must not stand in the same line as one fresh order. In the stadium: a second match was read out to Livia on the same ladder, and nobody could tell her whose lines they were.

<a id="rc-23"></a>
## `RC-23` Ironclad's Green Rebuild
<!-- Real Cases |  | A new index with nothing in it, and a checkpoint that said "done" -->
Ironclad makes software for contracts. Its search index is a board made from PostgreSQL, and a program they call the *watcher* carries changes across and remembers the number it has reached. The report dates it only to "this summer" [[12]](#r12).

**What people saw.** No customer saw anything. While the team moved part of the index into a new one, somebody compared the number of rows in PostgreSQL with the number of documents in the index by hand, and they didn't match.

**What happened inside.** The watcher had moved its checkpoint past every row and reported success. But to decide what belongs into the new index, the program read a copied column in the row instead of the original table. For thousands of rows that copy was empty, and empty meant "write nothing for this one".

**The cause.** A copy was used as if it were the source. An empty copy raised no error, and a checkpoint says how far somebody has *read*, not what they have *written*.

**What they advise.** Count the new board against the source on a separate way, allow a small difference, and never trust a copied column. The same report describes the race of [The Number That Commits Late](#pr-14) as one way in which their index can lose a row, with the same two cures: hold the checkpoint behind the oldest open transaction, or follow the order of the commits.

In the stadium: Livia turned every page to the end and noted the last line. Her glasses were in the car.

# Build your own
A shop with a book, a board, a projector and a storm, in Python and SQLite. SQLite is a database in a single file or in memory, and Python brings it along.

<a id="by-24"></a>
## `BY-24` Book, Board & Checkpoint
<!-- Build Your Own | Four steps | The smallest shop with two models -->
**Step 1: the book.** Two commands, `place` and `ship`, and one query. Save it as `step1.py`:

```python
"""Step 1: the book. Every fact is stored once, and the list is put together at each look."""
import json, sqlite3

BOOK = """
CREATE TABLE products  (product_id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE orders    (order_id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, total_cents INTEGER);
CREATE TABLE lines     (order_id INTEGER, product_id INTEGER);
CREATE TABLE shipments (order_id INTEGER PRIMARY KEY, tracking TEXT);
CREATE TABLE events    (seq INTEGER PRIMARY KEY AUTOINCREMENT, order_id INTEGER, kind TEXT, facts TEXT);
INSERT INTO products VALUES (4711, 'kettle'), (120034, 'garden hose'), (88, 'tea tin');"""

def open_book(path=":memory:"):
    db = sqlite3.connect(path, isolation_level=None)            # we write BEGIN and COMMIT ourselves
    db.executescript(BOOK)
    return db

def record(db, order_id, kind, **facts):                        # one more line in ink, returns its number
    return db.execute("INSERT INTO events (order_id, kind, facts) VALUES (?, ?, ?)", (order_id, kind, json.dumps(facts))).lastrowid

def place(db, order_id, customer_id, total_cents, products):    # a command: it changes the book
    db.execute("BEGIN")
    db.execute("INSERT INTO orders VALUES (?, ?, 'placed', ?)", (order_id, customer_id, total_cents))
    db.executemany("INSERT INTO lines VALUES (?, ?)", [(order_id, p) for p in products])
    names = [db.execute("SELECT name FROM products WHERE product_id = ?", (p,)).fetchone()[0] for p in products]
    seq = record(db, order_id, "OrderPlaced", customer_id=customer_id, total_cents=total_cents, names=names)
    db.execute("COMMIT")
    return seq

def ship(db, order_id, tracking):
    db.execute("BEGIN")
    db.execute("UPDATE orders SET status = 'shipped' WHERE order_id = ?", (order_id,))
    db.execute("INSERT INTO shipments VALUES (?, ?)", (order_id, tracking))
    seq = record(db, order_id, "OrderShipped", tracking=tracking)
    db.execute("COMMIT")
    return seq

def list_from_book(db, customer_id):                            # a query: it changes nothing
    return db.execute("""SELECT o.order_id, o.status, o.total_cents, group_concat(p.name, ', '), s.tracking
        FROM orders o JOIN lines l USING (order_id) JOIN products p USING (product_id) LEFT JOIN shipments s USING (order_id)
        WHERE o.customer_id = ? GROUP BY o.order_id ORDER BY o.order_id DESC""", (customer_id,)).fetchall()

if __name__ == "__main__":
    db = open_book()
    print("line", place(db, 7431882, 88213, 5881, [4711, 120034, 88]), "written")
    print("line", ship(db, 7431882, "MA-204-118"), "written")
    print(list_from_book(db, 88213))
```

```text
$ python3 step1.py
line 1 written
line 2 written
[(7431882, 'shipped', 5881, 'kettle, garden hose, tea tin', 'MA-204-118')]
```

There's no second model yet. The list is right at every moment, and it puts four tables together at each look. For many programs you can stop here.

**Step 2: the board.** One table with finished rows, one with the checkpoint, and Livia as a function of eight lines. Save it as `step2.py` in the same folder, because it takes `place` and `ship` from step 1:

```python
"""Step 2: the board. A projector reads the new lines, and notes how far it has come."""
import json
from step1 import open_book, place, ship

BOARD = """
CREATE TABLE my_orders  (order_id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, total_cents INTEGER, names TEXT, tracking TEXT);
CREATE INDEX by_customer ON my_orders (customer_id, order_id);
CREATE TABLE checkpoint (board TEXT PRIMARY KEY, seq INTEGER);
INSERT INTO checkpoint VALUES ('my_orders', 0);"""

def apply(db, order_id, kind, facts, table="my_orders"):        # what one line of the book means for this board
    if kind == "OrderPlaced":
        db.execute(f"INSERT INTO {table} VALUES (?, ?, 'placed', ?, ?, NULL) ON CONFLICT DO NOTHING",
                   (order_id, facts["customer_id"], facts["total_cents"], ", ".join(facts["names"])))
    if kind == "OrderShipped":
        db.execute(f"UPDATE {table} SET status = 'shipped', tracking = ? WHERE order_id = ?", (facts["tracking"], order_id))

def reached(db, board="my_orders"):
    return db.execute("SELECT seq FROM checkpoint WHERE board = ?", (board,)).fetchone()[0]

def project(db, board="my_orders", limit=100):                  # Livia: read on from the checkpoint
    news = db.execute("SELECT * FROM events WHERE seq > ? ORDER BY seq LIMIT ?", (reached(db, board), limit)).fetchall()
    for seq, order_id, kind, facts in news:
        db.execute("BEGIN")
        apply(db, order_id, kind, json.loads(facts), board)
        db.execute("UPDATE checkpoint SET seq = ? WHERE board = ?", (seq, board))
        db.execute("COMMIT")                                    # the row and the checkpoint, together or not at all
    return len(news)

def list_from_board(db, customer_id):                           # one table, one index, no join
    return db.execute("SELECT * FROM my_orders WHERE customer_id = ? ORDER BY order_id DESC LIMIT 20", (customer_id,)).fetchall()

if __name__ == "__main__":
    db = open_book()
    db.executescript(BOARD)
    place(db, 7431882, 88213, 5881, [4711, 120034, 88])
    print("before the projector ran:", list_from_board(db, 88213), "checkpoint", reached(db))
    print("lines read:", project(db))
    print("after it ran:", list_from_board(db, 88213), "checkpoint", reached(db))
    ship(db, 7431882, "MA-204-118")
    project(db)
    print("after the next line:", list_from_board(db, 88213), "checkpoint", reached(db))
```

```text
$ python3 step2.py
before the projector ran: [] checkpoint 0
lines read: 1
after it ran: [(7431882, 88213, 'placed', 5881, 'kettle, garden hose, tea tin', None)] checkpoint 1
after the next line: [(7431882, 88213, 'shipped', 5881, 'kettle, garden hose, tea tin', 'MA-204-118')] checkpoint 2
```

`isolation_level=None` in step 1 tells Python to leave `BEGIN` and `COMMIT` to us. `ON CONFLICT DO NOTHING` means: if this order already has a row, leave it alone. That makes an event harmless that comes twice.

The first line of the output is the lag: the order exists, and the board doesn't know it. New is that `BEGIN` and `COMMIT` stand around the row *and* the checkpoint. The simple question "newer than my checkpoint" is safe here, because SQLite lets only one connection write at a time, so numbers and commits have the same order. In PostgreSQL it isn't ([The Number That Commits Late](#pr-14)).

<a id="by-25"></a>
## `BY-25` Where's My Order?
<!-- Build Your Own |  | A list that knows how late its board is, and a board that is built again -->
**Step 3: the customer's own number.** `my_orders` gets the number of the customer's last command. If the board isn't there yet, it fetches this customer's newer orders from the book. This is `step3.py`:

```python
"""Step 3: where's my order? The same half second twice, on a clock that we move by hand."""
import sys
from step1 import open_book, place, ship
from step2 import BOARD, list_from_board, project, reached

def own_from_book(db, customer_id, seq):                        # this customer's orders that have changed since the board's checkpoint
    return db.execute("""SELECT order_id, customer_id, status FROM orders o WHERE customer_id = ?
        AND EXISTS (SELECT 1 FROM events e WHERE e.order_id = o.order_id AND e.seq > ?) ORDER BY order_id DESC""", (customer_id, seq)).fetchall()

def my_orders(db, customer_id, at_least=0):                     # at_least: the number that the customer's last command got
    here = reached(db)                                          # the checkpoint first, then the rows. Never the other way round
    rows = [r[:3] for r in list_from_board(db, customer_id)]
    if here >= at_least:
        return rows, "board"
    own = own_from_book(db, customer_id, here)
    return own + [r for r in rows if r[0] not in {o[0] for o in own}], "board + own order from the book"

def half_second(remember):
    db = open_book()
    db.executescript(BOARD)
    db.execute("INSERT INTO events VALUES (9000, 1, 'Older', '{}')")
    project(db)
    say = lambda ms, text: print(f"{ms:4} ms  {text}")
    seq = place(db, 7431882, 88213, 5881, [4711, 120034, 88])
    say(0, f"the order is saved as line {seq}, the board has reached {reached(db)}")
    say(21, f"the phone shows \"thank you\"" + (f" and keeps the number {seq}" if remember else ""))
    say(100, "the customer taps \"my orders\"")
    for ms in (120, 420):
        if ms == 420:
            say(300, "the projector asks for new lines")
            project(db)
            say(304, f"row and checkpoint are saved, the board has reached {reached(db)}")
            say(400, "the customer pulls the list down again")
        rows, source = my_orders(db, 88213, seq if remember else 0)
        say(ms, f"the list is read ({source}): {[r[0] for r in rows] or 'nothing'}")
        say(ms + 21, "the phone shows it: " + ("there it is" if rows else "where's my order?"))
        assert bool(rows) == (remember or ms == 420)
    seq = ship(db, 7431882, "MA-204-118")                       # the board still says "placed": one row, with the status of the book
    assert my_orders(db, 88213, seq)[0] == [(7431882, 88213, "shipped")]
    assert my_orders(db, 4, seq)[0] == []                       # somebody else's number shows nobody's orders

if __name__ == "__main__":
    half_second(remember="remember" in sys.argv)
```

```text
$ python3 step3.py remember
   0 ms  the order is saved as line 9001, the board has reached 9000
  21 ms  the phone shows "thank you" and keeps the number 9001
 100 ms  the customer taps "my orders"
 120 ms  the list is read (board + own order from the book): [7431882]
 141 ms  the phone shows it: there it is
 300 ms  the projector asks for new lines
 304 ms  row and checkpoint are saved, the board has reached 9001
 400 ms  the customer pulls the list down again
 420 ms  the list is read (board): [7431882]
 441 ms  the phone shows it: there it is
```

Without the word `remember` it prints the run of [300 Milliseconds, Slowly](#pr-13). The two `assert` lines at the end check two of the traps from [Hiding the Lag](#lv-10): after the order was shipped, the late board and the book together show it once and not twice, and another customer who sends the same number sees nothing.

**Step 4: the storm and the night.** A second board with its own checkpoint, the comparison, and the switch, as `step4.py`:

```python
"""Step 4: the storm and the night. A second board is built beside the first, compared with the book, and then switched."""
import hashlib, json
from step1 import list_from_book, open_book, place, ship
from step2 import BOARD, apply, list_from_board, project, reached

def rebuild(db, new="my_orders_v2"):
    db.execute(f"CREATE TABLE {new} (order_id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, total_cents INTEGER, names TEXT, tracking TEXT)")
    db.execute(f"CREATE INDEX by_customer_v2 ON {new} (customer_id, order_id)")
    db.execute("INSERT INTO checkpoint VALUES (?, 0)", (new,))      # its own checkpoint: line 1 of the book
    return new

def switch(db, new="my_orders_v2"):                                 # one short transaction, readers see the old or the new
    db.executescript(f"""BEGIN; ALTER TABLE my_orders RENAME TO my_orders_old; ALTER TABLE {new} RENAME TO my_orders;
        UPDATE checkpoint SET board = 'my_orders_old' WHERE board = 'my_orders'; UPDATE checkpoint SET board = 'my_orders' WHERE board = '{new}'; COMMIT;""")

def compare(db, board="my_orders"):                                 # the nightly comparison, straight from the tables
    truth = {r[0]: r[1:] for r in db.execute("""SELECT o.order_id, o.customer_id, o.status, o.total_cents, s.tracking
        FROM orders o LEFT JOIN shipments s USING (order_id)
        WHERE NOT EXISTS (SELECT 1 FROM events e WHERE e.order_id = o.order_id AND e.seq > ?)""", (reached(db, board),))}   # younger than the board: not its fault
    shown = {r[0]: r[1:] for r in db.execute(f"SELECT order_id, customer_id, status, total_cents, tracking FROM {board}")}
    return {"missing": sorted(truth.keys() - shown.keys()), "wrong": sorted(o for o in truth.keys() & shown.keys() if truth[o] != shown[o])}

if __name__ == "__main__":
    db = open_book()
    db.executescript(BOARD)
    for i in range(1, 1001):
        place(db, i, 1 + i % 50, 100 * i, [4711, 88])
        if i % 2: ship(db, i, f"MA-{i}")
    while project(db): pass
    db.execute("DELETE FROM my_orders WHERE order_id = 500")        # damage that no error message ever told
    db.execute("UPDATE my_orders SET status = 'placed' WHERE order_id = 777")
    print("old board:", compare(db))
    new, rounds = rebuild(db), 1
    while project(db, new) == 100:                                  # a round that isn't full: the end of the book is reached
        place(db, 1000 + rounds, 7, 4900, [88])                     # the shop stays open: an order after each 100 lines
        rounds += 1
    print("new board: line", reached(db, new), "after", rounds, "rounds", compare(db, new))
    switch(db)
    print("customer 7 sees", len(list_from_board(db, 7)), "of", len(list_from_book(db, 7)), "orders, 20 to a page")
    place(db, 2000, 8, 4900, [88])                                  # one more order, and both boards are fed: the way back stays open
    project(db), project(db, "my_orders_old")
    print("after the switch: new board at line", reached(db), "and old board at line", reached(db, "my_orders_old"), compare(db, "my_orders_old"))
```

```text
$ python3 step4.py
old board: {'missing': [500], 'wrong': [777]}
new board: line 1515 after 16 rounds {'missing': [], 'wrong': []}
customer 7 sees 20 of 35 orders, 20 to a page
after the switch: new board at line 1516 and old board at line 1516 {'missing': [500], 'wrong': [777]}
```

The damage was found by the comparison alone. The new board needed 16 rounds of up to 100 lines. After each full round another order came in, 15 in all, and it caught up with them too: 1,000 orders, 500 parcels and 15 new orders are 1,515 lines. Look at the end of the loop, too. "Until nothing is left" would never end in a shop that stays open, because each round finds the order that came in during the last one. The loop stops when a round isn't full.

The last line shows the way back. The switch has swapped the checkpoints' names too, so both boards still follow the book. The old one keeps its two wrong cards, because feeding a board doesn't repair it.

<a id="by-26"></a>
## `BY-26` Break It
<!-- Build Your Own |  | Count twice, by dying at the right moment or by running twice -->
Move the checkpoint into a transaction of its own and let the program die in between. The child process ends itself at a chosen line, so the result is the same each time:

```python
"""Break it: the checkpoint is saved apart from the row, and the program dies in between. Or two copies of it run at once.
python3 break.py apart | together | first | twins        The child ends itself at the chosen place, so nothing depends on the clock."""
import json, os, sqlite3, subprocess, sys, tempfile
from step1 import open_book, place
from step2 import reached

SEASON = """CREATE TABLE season (customer_id INTEGER PRIMARY KEY, orders INTEGER, spent_cents INTEGER);
CREATE TABLE checkpoint (board TEXT PRIMARY KEY, seq INTEGER); INSERT INTO checkpoint VALUES ('season', 0);"""

def count_up(db, mode, die_at=None, meanwhile=None):            # the board at the beer stand: it adds instead of writing a value
    news = db.execute("SELECT * FROM events WHERE seq > ? ORDER BY seq", (reached(db, "season"),)).fetchall()
    if meanwhile: meanwhile()                                   # here a second copy of this program gets its turn
    for seq, _, _, facts in news:
        f = json.loads(facts)
        stroke = ("""INSERT INTO season VALUES (?, 1, ?) ON CONFLICT (customer_id) DO UPDATE
            SET orders = orders + 1, spent_cents = spent_cents + excluded.spent_cents""", (f["customer_id"], f["total_cents"]))
        note = ("UPDATE checkpoint SET seq = ? WHERE board = 'season'", (seq,))
        one, two = (note, stroke) if mode == "first" else (stroke, note)
        db.execute("BEGIN IMMEDIATE")                           # IMMEDIATE: from here on nobody else can write
        if mode == "locked" and reached(db, "season") >= seq:   # the other copy has done this line already
            db.execute("ROLLBACK")
            continue
        db.execute(*one)
        if mode in ("apart", "first"):
            db.execute("COMMIT")
            db.execute("BEGIN IMMEDIATE")
        if seq == die_at: os._exit(1)                           # the program ends between the two saves
        db.execute(*two)
        db.execute("COMMIT")

def crashes(db, path, mode):
    for line in (3, 6, 9):                                      # three crashes, a new start after each
        subprocess.run([sys.executable, __file__, mode, path, str(line)])
        print(f"died at line {line}: board shows {db.execute('SELECT orders FROM season').fetchone()[0]} orders, checkpoint {reached(db, 'season')}")
    count_up(db, mode)
    shown = db.execute("SELECT orders, spent_cents FROM season").fetchone()
    wrong = f"missing: {10 - shown[0]}" if shown[0] < 10 else f"counted twice: {shown[0] - 10}"
    print(f"in the end: board {shown[0]} orders and {shown[1] / 100:.2f}, book 10 orders and 100.00, {wrong}")
    assert shown[0] == {"together": 10, "apart": 13, "first": 7}[mode]

def twins(db, path):
    other = sqlite3.connect(path, isolation_level=None)
    for mode, name, expected in (("together", "read before the transaction", 20), ("locked", "read again inside it", 10)):
        db.executescript("DELETE FROM season; UPDATE checkpoint SET seq = 0;")
        count_up(db, mode, meanwhile=lambda: count_up(other, mode))
        shown = db.execute("SELECT orders FROM season").fetchone()[0]
        print(f"two copies, checkpoint {name}: board {shown} orders, book 10")
        assert shown == expected
    other.close()

if __name__ == "__main__":
    mode = sys.argv[1]
    if len(sys.argv) > 2:                                       # the child: open the file, count, die at the given line
        count_up(sqlite3.connect(sys.argv[2], isolation_level=None), mode, int(sys.argv[3]))
        sys.exit()
    with tempfile.TemporaryDirectory() as d:
        db = open_book(d + "/shop.db")
        db.executescript(SEASON)
        for i in range(1, 11): place(db, i, 88213, 1000, [88])
        twins(db, d + "/shop.db") if mode == "twins" else crashes(db, d + "/shop.db", mode)
```

Run it with `apart`, `first` and `together`. The outputs stand in [Crash after the Row](#pr-15): 13, 7 and 10 orders, and the book has 10.

The fourth way needs no crash. One copy of the projector has fetched its ten events, and before it writes, a second copy does all the work:

```text
$ python3 break.py twins
two copies, checkpoint read before the transaction: board 20 orders, book 10
two copies, checkpoint read again inside it: board 10 orders, book 10
```

In the first line each copy keeps row and checkpoint together, exactly as it should, and every order still counts twice. A transaction protects what's read *inside* it, and the checkpoint was read before. The second line reads it again after `BEGIN IMMEDIATE`, when nobody else can write.

<a id="by-27"></a>
## `BY-27` Exercises
<!-- Build Your Own |  | Four questions, from easy to hard -->
**1. Book or board?** Which one should answer: (a) "How many parcels are on their way?" on the start page, (b) "May this voucher be used once more?", (c) the list of a support worker who then presses "refund"?

<details><summary>Answer</summary>

(a) The board. Nobody decides anything with it. (b) The book. It's a decision, and a voucher that was used 200 ms ago looks unused on the board. (c) Both: the list comes from the board, and the refund is a command that checks in the book whether a refund has already been paid.

</details>

**2. Count once.** The projector at the beer stand can't store its checkpoint together with the count. Change it so that an event that comes twice counts once.

<details><summary>Answer</summary>

It notes each order that it has counted, in the same transaction as the stroke. If the note exists already, there's no stroke:

```python
"""Answers to the exercises. python3 answers.py season | versions | friday"""
import sys

def season():                                                   # exercise 2: the counting board remembers whom it has counted
    import sqlite3
    db = sqlite3.connect(":memory:")
    db.executescript("CREATE TABLE season (customer_id INTEGER PRIMARY KEY, orders INTEGER); CREATE TABLE counted (order_id INTEGER PRIMARY KEY);")
    def count(order_id, customer_id):
        with db:                                                # one transaction: the note and the stroke
            if db.execute("INSERT INTO counted VALUES (?) ON CONFLICT DO NOTHING", (order_id,)).rowcount:
                db.execute("INSERT INTO season VALUES (?, 1) ON CONFLICT (customer_id) DO UPDATE SET orders = orders + 1", (customer_id,))
    for order_id in (1, 2, 3, 3, 4, 2, 5): count(order_id, 88213)
    print("events seen: 7, orders counted:", db.execute("SELECT orders FROM season").fetchone()[0])
    assert db.execute("SELECT orders FROM season").fetchone()[0] == 5
```

```text
$ python3 answers.py season
events seen: 7, orders counted: 5
```

The notes need space, one for each order. They can be deleted when an event can't come back any more, for example after the week for which Maré keeps its events.

</details>

**3. Out of order.** The versions 1, 3, 2 arrive. Write the three rules of [Shipped before Paid](#pr-16) and find out what each loses.

<details><summary>Answer</summary>

```python
def versions():                                                 # exercise 3: shipped arrives before paid
    arriving = [(1, {"status": "placed"}), (3, {"status": "shipped", "tracking": "MA-204-118"}), (2, {"status": "paid", "paid_at": "20:21"})]
    def as_it_comes(card, waiting, version, facts): card.update(facts, version=version)
    def newer_only(card, waiting, version, facts):
        if version > card.get("version", 0): card.update(facts, version=version)
    def in_order(card, waiting, version, facts):
        waiting[version] = facts                                # keep it until its turn has come
        while card.get("version", 0) + 1 in waiting:
            v = card.get("version", 0) + 1
            card.update(waiting.pop(v), version=v)
    for rule in (as_it_comes, newer_only, in_order):
        card, waiting = {}, {}
        for version, facts in arriving: rule(card, waiting, version, facts)
        print(f"{rule.__name__:12}{card}")
    assert card == {"status": "shipped", "tracking": "MA-204-118", "paid_at": "20:21", "version": 3}
```

```text
$ python3 answers.py versions
as_it_comes {'status': 'paid', 'version': 2, 'tracking': 'MA-204-118', 'paid_at': '20:21'}
newer_only  {'status': 'shipped', 'version': 3, 'tracking': 'MA-204-118'}
in_order    {'status': 'shipped', 'version': 3, 'paid_at': '20:21', 'tracking': 'MA-204-118'}
```

Only the last card has the status, the parcel number and the time of the payment. In a real projector the waiting events lie in a table and not in memory, because the program can die between 3 and 2.

</details>

**4. Two ladders.** Maré can't change its commits before Black Friday. It starts a second projector instead, and each takes the orders with an even or an odd number. Is that enough, and what does it cost?

<details><summary>Answer</summary>

```python
def friday():                                                   # exercise 4: two projectors, each with half of the orders
    arrive, one = 1_000_000 / 86400 * 10 * 4, 400
    for n in (1, 2):
        print(f"{n} projector(s): {arrive / n:.0f} events/s for each, {arrive / n / one:.0%} busy, backlog grows by {max(0, arrive - n * one):.0f}/s")

if __name__ == "__main__":
    {"season": season, "versions": versions, "friday": friday}[sys.argv[1]]()
```

```text
$ python3 answers.py friday
1 projector(s): 463 events/s for each, 116% busy, backlog grows by 63/s
2 projector(s): 231 events/s for each, 58% busy, backlog grows by 0/s
```

Yes, no backlog builds up. Each projector needs its own checkpoint, so "has the board reached 9,001?" becomes "has the projector of this order reached 9,001?". The two write to the same table, but never to the same row. The database now gets 463 small transactions a second for the board instead of 400, on the evening on which it has the most to do. 100 events in one commit would have been the better answer.

</details>

The page's other programs print the tables of Level 2 and 3: `python3 lag.py friday`, `stock`, `lost` and `rebuild`, and with PostgreSQL 17 `python3 pg.py rows`, `late` and `all`.

# Reference
The mistakes, sums, words and sources of this page in one place.

<a id="rf-28"></a>
## `RF-28` What People Get Wrong
<!-- Reference | To look up | Seven sentences that sound right -->
| People say | In fact |
|---|---|
| "CQRS needs two databases" | It needs two parts of the code. Two tables in one transaction are the next step, and often the last |
| "CQRS means event sourcing" | Maré's truth is ordinary rows. Its events are messages that are deleted after a week |
| "Nine joins are too slow" | With the right index they took about a millisecond here. Without it, a read table only hides the missing index |
| "The lag is 300 ms" | On a good day. It has no upper limit, and one evening made it 44 minutes |
| "The projector has no errors, so the board is right" | A number that commits late, a double count and an empty copy produce no error at all |
| "A command returns nothing" | It may answer "refused, already shipped", and it should give back the event's number |
| "If the board is wrong, we just rebuild it" | At 5,000 rows a second that takes 2.5 days here, and only if somebody has practiced it |

<a id="rf-29"></a>
## `RF-29` Formulas & Glossary
<!-- Reference |  | The sums of this page, and every word with an everyday image -->
| What | Formula | Here |
|---|---|---|
| Lag while the projector keeps up | half a pause × (1 + arriving / possible) | 250 ms × (1 + 185 / 400) = 366 ms |
| Backlog | (arriving − possible) × time | (462.963 − 400) × 14,400 s = 906,667 |
| Lag with a backlog | backlog / possible | 1,054,666 / 400 = 2,637 s |
| Rebuild | rows / rate | 1.095 B / 5,000 = 2.5 days |
| Lost late numbers | share of slow ones × open time / pause, if many events arrive | 100 ms / 500 ms = nearly 1 in 5 |
| Services that must all answer | availability to the power of their number | 0.999⁴ = 99.6 % |

| Word | Everyday image |
|---|---|
| Write model, command side | the scorer's book |
| Read model, view, projection (the table) | the scoreboard |
| Projector, projection (the program), denormalizer | the person on the ladder |
| Checkpoint, offset, watermark, position | a finger on the last line that was read |
| Lag | the time until the goal hangs |
| Outbox | the lines of the book that are meant for the ladder |
| Idempotent | hanging up "2 : 1" twice. It still says 2 : 1 |
| Denormalized | the player's name on the board and not only a number that one has to look up |
| Eventual consistency | when nobody scores for a minute, the board is right |

<a id="rf-30"></a>
## `RF-30` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Greg Young, "CQRS, Task Based UIs, Event Sourcing agh!", 16 February 2010 [link](https://web.archive.org/web/2020/http://codebetter.com/gregyoung/2010/02/16/cqrs-task-based-uis-event-sourcing-agh/) | `read` |
| <a id="r2"></a>2 | PostgreSQL 17 documentation, 39.3 Materialized Views [link](https://www.postgresql.org/docs/17/rules-materializedviews.html) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17 documentation, REFRESH MATERIALIZED VIEW [link](https://www.postgresql.org/docs/17/sql-refreshmaterializedview.html) | `read` |
| <a id="r4"></a>4 | Martin Fowler, "CQRS", 14 July 2011 [link](https://martinfowler.com/bliki/CQRS.html) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17 documentation, 9.17 Sequence Manipulation Functions [link](https://www.postgresql.org/docs/17/functions-sequence.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17 documentation, 9.27 System Information Functions [link](https://www.postgresql.org/docs/17/functions-info.html) | `read` |
| <a id="r7"></a>7 | Marten documentation, Async Projections Daemon, opened in December 2026 [link](https://martendb.io/events/projections/async-daemon.html) | `read` |
| <a id="r8"></a>8 | Axon Framework 4.10.0, `JdbcEventStorageEngine.java` [link](https://raw.githubusercontent.com/AxonFramework/AxonFramework/axon-4.10.0/eventsourcing/src/main/java/org/axonframework/eventsourcing/eventstore/jdbc/JdbcEventStorageEngine.java) and `GapAwareTrackingToken.java` [link](https://raw.githubusercontent.com/AxonFramework/AxonFramework/axon-4.10.0/messaging/src/main/java/org/axonframework/eventhandling/GapAwareTrackingToken.java) | `read` |
| <a id="r9"></a>9 | Microsoft, Azure Architecture Center, "CQRS pattern" [link](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs) | `read` |
| <a id="r10"></a>10 | Yemelyanau, Grice, "Netflix Tudum Architecture: from CQRS with Kafka to CQRS with RAW Hollow", 10 July 2025 [link](https://netflixtechblog.com/netflix-tudum-architecture-from-cqrs-with-kafka-to-cqrs-with-raw-hollow-86d141b72e52) | `read` |
| <a id="r11"></a>11 | Parham Azimi, iconik, "Post-Mortem: US Indexing Delays During January 23-30, 2020", 17 February 2020 [link](https://www.iconik.io/blog/post-mortem-us-indexing-delays-during-january-23-30-2020) | `read` |
| <a id="r12"></a>12 | Ironclad, "Four Ways a Zero-Downtime Reindex Can Betray You" [link](https://ironcladapp.com/resources/articles/four-ways-a-zero-downtime-reindex-can-betray-you) | `read` |
| <a id="r13"></a>13 | PostgreSQL 17 documentation, 28.1 Reliability [link](https://www.postgresql.org/docs/17/wal-reliability.html) and 19.5 Write Ahead Log [link](https://www.postgresql.org/docs/17/runtime-config-wal.html) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17 documentation, LISTEN [link](https://www.postgresql.org/docs/17/sql-listen.html) | `read` |
| <a id="r15"></a>15 | PostgreSQL 17 documentation, 66.1 Transactions and Identifiers [link](https://www.postgresql.org/docs/17/transaction-id.html) | `read` |
