<!-- AD-07.47 | deep | M -->
# Service Decomposition
`AD-07.47` [System Design](../../README.md) › Service Boundaries › Microservice Patterns · about 69 minutes

A program that has grown too big for one team is cut into several programs. Where the cut goes decides whether the teams get faster or slower, and moving it later is expensive. After this page you can count what a cut would cost before anybody makes it, find the best cut in the history of a real program, say which parts must never be separated, and take the first part out in small steps, with a way back for as long as possible.

**Needs**: [Bounded Contexts](../../domain-driven-design/bounded-contexts/README.md), [Microservices](../../distributed-styles/microservices/README.md). **Leads to**: [Database per Service](../database-per-service/README.md), [Distributed Monolith](../distributed-monolith/README.md), [Strangler Fig](../../system-evolution/strangler-fig/README.md), [Functional Partitioning](../../scaling-techniques/functional-partitioning/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Houses, One Street</a></td><td>Why the same toy crosses the street four times, or not at all</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">A Locomotive Two Centimeters Longer</a></td><td>What a street does to people who have to change something together</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">One Week of Marks</a></td><td>How a sheet of paper decides better than two opinions</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Workshop to Web Shop</a></td><td>Which part of a computer system is the bench, the house and the street</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 21 minutes</td></tr>
    <!-- Evidence -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Evidence</h3>
    <h8>Three lists to read before you cut</h8></td>
    <td nowrap><code>EV-05</code></td><td><a href="#ev-05">Change Coupling</a></td><td>How many of 1,900 changes would need two teams</td></tr>
    <tr><td nowrap><code>EV-06</code></td><td><a href="#ev-06">Call & Join Coupling</a></td><td>What crosses the network after the cut, and which crossings can be cured</td></tr>
    <tr><td nowrap><code>EV-07</code></td><td><a href="#ev-07">Rules That Can't Be Cut</a></td><td>Which two rows have to change in the same instant</td></tr>
    <!-- Where to Cut -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Where to Cut</h3>
    <h8>Five reasons for a line</h8></td>
    <td nowrap><code>CU-08</code></td><td><a href="#cu-08">Capability, Not Layer</a></td><td>Why screens, rules and tables belong into the same service</td></tr>
    <tr><td nowrap><code>CU-09</code></td><td><a href="#cu-09">Volatility, Load & Compliance</a></td><td>When a part has a reason of its own to leave</td></tr>
    <!-- Judging a Cut -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Judging a Cut</h3>
    <h8>Before anybody writes code</h8></td>
    <td nowrap><code>EA-10</code></td><td><a href="#ea-10">Candidate Scoring</a></td><td>Which of six candidates leaves first, and whether it pays</td></tr>
    <tr><td nowrap><code>EA-11</code></td><td><a href="#ea-11">Shared Table Split</a></td><td>Who owns <code>orders</code>, if three parts write into it</td></tr>
    <!-- Size & Order of Work -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Size & Order of Work</h3>
    <h8>Too small is worse than too big</h8></td>
    <td nowrap><code>GS-12</code></td><td><a href="#gs-12">Service Size & Consolidation</a></td><td>How to see that two services are really one</td></tr>
    <tr><td nowrap><code>GS-13</code></td><td><a href="#gs-13">Extraction in Steps</a></td><td>How the first part leaves, and where you can still turn around</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Under the Microscope -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Under the Microscope</h3>
    <h8>Slow motion</h8></td>
    <td nowrap><code>MH-14</code></td><td><a href="#mh-14">One Order, Two Cuts</a></td><td>What four crossings leave behind when the last one fails</td></tr>
    <tr><td nowrap><code>MH-15</code></td><td><a href="#mh-15">What a Commit Really Holds</a></td><td>How git knows which files changed, although it never wrote it down</td></tr>
    <tr><td nowrap><code>MH-16</code></td><td><a href="#mh-16">Matrix of a Real Shop</a></td><td>What 1,031 changes to Saleor say about layers and subjects</td></tr>
    <tr><td nowrap><code>MH-17</code></td><td><a href="#mh-17">Search for the Best Cut</a></td><td>Why the cheapest cut is useless, and how good a simple method gets</td></tr>
    <tr><td nowrap><code>MH-18</code></td><td><a href="#mh-18">What the Log Can't See</a></td><td>Five ways in which history misleads, and what helps</td></tr>
    <tr><td nowrap><code>MH-19</code></td><td><a href="#mh-19">Moving Rows while People Buy</a></td><td>How an address gets lost between the copy and the switch</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three cuts that somebody described honestly</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Parnas and His Two Cuts, 1971</a></td><td>The scene of this page, fifty years earlier</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Istio Puts It Back Together, 2020</a></td><td>A cut that suited its builders and not its users</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">GitLab Cuts Its Database, 2021 to 2022</a></td><td>A year of work for a split that took 93 minutes</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>About 140 lines</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">From Paper to a Cut in Four Steps</a></td><td>A program that reads a history and proposes where to cut</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It</a></td><td>How one shared library ties ten services together</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four questions with programs as answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eight sentences that cost companies years</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas & Glossary</a></td><td>Everything to look up in one place</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A workshop for wooden toys. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Houses, One Street
<!-- The Idea | A scene | Why the same toy crosses the street four times, or not at all -->
Hanne and Abdou run a workshop for wooden toys. It makes two things: locomotives and puppets. The house has become too small, so they rent a second one across the street, and half of the workbenches will move.

![Many painted wooden toys lie close together in the sun: cars and carts with wheels in front, dolls and other figures behind them](./figures/wooden-toys.jpg)
*Figure 1: Wooden toys from Channapatna in India. Things with wheels in front, figures behind: two kinds of toy, and both need wood and paint. Photo: Pratheepps, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Wooden_toys_%28cropped%29.JPG). Scaled down.*

But which half? Hanne wants to cut **by craft**. Everything with wood stays, and everything with a brush or a needle moves. That looks tidy, and all the paint is in one place. Abdou wants to cut **by toy**. Locomotives stay, puppets move.

Now follow one locomotive. It's sawn, painted, gets its wheels, is varnished, and goes back to the wheels for a test run and its box.

![Two plans of two houses with a street between them. In Hanne's plan a locomotive crosses the street four times between saw, paint and wheels. In Abdou's plan it stays in the old house](./figures/plans.svg)
*Figure 2: The same benches, the same work, the same street. Blue benches make locomotives, orange ones make puppets, and the green one is used by both.*

In Hanne's plan the locomotive crosses the street four times. Each time takes three minutes, so a toy with 50 minutes of work is finished after 62. That's annoying, but it isn't the worst part. Each crossing is also a moment at which something can go wrong.

![Four pictures. A locomotive is sawn, painted and gets its wheels, crossing the street each time. Suri uses a tin of varnish and carries it back in the rain, and the door of the old house is locked for the break](./figures/locked.svg)
*Figure 3: Three crossings went well and the fourth didn't. Now a tin is missing, and there's no finished toy in the book.*

Suri stands in the rain with a locomotive. The varnish is used up, and the book in the old house says nothing about a finished toy. Whoever counts the tins in the evening finds one too few and doesn't know why. In a workshop under one roof, Suri would have turned around and put it on the next table.

<a id="id-02"></a>
## `ID-02` A Locomotive Two Centimeters Longer
<!-- The Idea |  | What a street does to people who have to change something together -->
A street doesn't only slow the toys down. It also separates people who have to know the same thing. One Monday the locomotive becomes two centimeters longer.

![Three pictures. Piet saws a locomotive that is two centimeters longer. Suri paints with the old stencil across the street. Thirty locomotives have a stripe that ends too early](./figures/longer.svg)
*Figure 4: Nobody worked badly. The new length was known in one house, and it was needed in both.*

Piet at the saw knows the new length. Suri paints the red stripe with a stencil, a sheet with a slot in the right length, and hers is the old one. By Tuesday thirty locomotives have a stripe that's too short.

They could agree on a rule: nobody changes anything before both houses have talked about it and are ready on the same day. That works, and it's slow. With every new model the two houses wait for each other, as if they were still one workshop, but with a street in the middle.

In Abdou's plan Piet and Suri work in the same room.

![Two pictures. In the train house Piet tells Suri about the new length, and she cuts a new stencil. In the puppet house nobody has to know](./figures/together.svg)
*Figure 5: A good cut goes between things that change for different reasons. Then one house can change, and the other one doesn't have to hear about it.*

<a id="id-03"></a>
## `ID-03` One Week of Marks
<!-- The Idea |  | How a sheet of paper decides better than two opinions -->
Hanne and Abdou don't argue any longer. They hang up a sheet of paper. For one week, everybody who walks to somebody else's bench makes a mark: from where, to where. On Friday there are 235 marks, and Abdou draws them as lines between the benches, thicker for more marks.

![Eight benches joined by lines, thicker for more walks. Trains form one cluster, puppets another. Two thin lines join them: 10 walks for paint and 15 for screws](./figures/list.svg)
*Figure 6: Nobody has to have an opinion about where the street goes. It goes where the lines are thin.*

The drawing shows two clusters, with thick lines inside and thin ones between them. Hanne's plan would send 200 of the 235 walks across the street. Abdou's sends 25. There and back takes six minutes, so that's 20 hours of walking a week against two and a half.

Two thin lines are left, and each gets its own answer:

- **The screws.** The box stands at the wheels, and the puppets need screws too: 15 walks. A second box costs a few coins, so they buy one. Now somebody has to fill two boxes, and nobody crosses the street for a screw.
- **The paint store.** Paint is expensive and dries up, so there's only one store: 10 walks. That isn't worth a second one. The puppets don't run over for each pot. In the evening they leave a slip by the door with the colors for tomorrow. Whoever passes takes it over, and in the morning the tins are there.

![Two pictures. Abdou has two boxes of screws, one for each house. In the puppet house he leaves a slip by the door with the paint that's needed tomorrow, and goes on working](./figures/cures.svg)
*Figure 7: Two ways to live with a thin line: keep the thing twice, or write down what you need and go on working.*

So 10 walks are left of 200, and nobody waits for them. A perfect cut with nothing crossing exists only on paper. A good one has few crossings, and for each of them somebody has decided what to do.

The paper also warns of a trap. The cut with the *fewest* crossings of all moves a single bench and nothing else, for example the paint store: 20 walks. But the old house is then as full as before, and that was the reason for the whole exercise. A cut has to be cheap, and it has to help.

<a id="id-04"></a>
## `ID-04` From Workshop to Web Shop
<!-- The Idea |  | Which part of a computer system is the bench, the house and the street -->
A big web shop is a workshop as well. It has a part that shows the products, one that fills the basket, one that takes the order, one that sends the parcels. At first all of them are one program under one roof. When dozens of people work on it, they stand in each other's way, and the company cuts it into two or more programs. The same question comes up: where does the street go?

![Eight parts of a web shop joined by lines, thicker for more changes that touch both. Shipping and returns hang together with 95. Only 25, 30 and 15 changes join them to the rest](./figures/shop.svg)
*Figure 8: The same drawing for a web shop. A line says how many times in a year somebody had to change both parts together. Shipping and returns are the puppets.*

Search and catalog hang to the rest by no line at all, and still they aren't the first to leave. This drawing counts changes only. While the shop is open, every page with a product asks the stock whether it's there, and those walks aren't in the picture. Level 2 counts both.

Programmers have a sheet of paper too, and they've had it for years without knowing. Every change to a program is written down with the names of the files that were touched. Whoever reads this list sees which parts always change together.

| Word | In the workshop | In plain words |
|---|---|---|
| **Module** | a bench | a part of a program that does one kind of thing |
| **Service** | a house | a program that runs on its own and is changed on its own |
| **Cut** | the plan: who works in which house | the decision which modules become a service together |
| **Network** | the street | the way between two programs. It's slow compared with staying inside, and sometimes it fails |
| **Call** | a walk to another bench | one part asks another part for something |
| **Crossing** | a walk over the street | a call, or a change, that needs both sides of a cut |
| **Coupling** | a thick line | how much two parts have to do with each other |
| **Note** | the slip by the door | a message that's sent off, and the sender goes on without waiting for an answer |
| **Copy** | the second box of screws | the same data kept twice on purpose, so that nobody has to ask |

**Where the picture stops being true.** A person who can't open a door waits, thinks, and comes back later. A program does only what somebody wrote down for this case. A crossing takes three minutes in the workshop, and in a computer about half a thousandth of a second, so in a web shop the lost time is seldom the problem. The failures are: if one crossing in a thousand goes wrong, a badly placed cut leaves about two hundred orders half done every day. And so are the changes that need both houses. And the benches can be moved back in an afternoon. Two programs whose data has been separated for a year can't.

**Where you've met it.** You call your insurance company about one bill, and you're passed on to four departments: that company was cut by craft, and you are the locomotive. In a shop that shows "only 2 left" on one page and "sold out" on the next, two parts keep their own copy of the same number.

**In one breath**: to cut a program in two, look at what has to cross the cut. Things that change together and are used together stay on the same side, even if they look like different crafts. The history of the program shows which ones those are, and for the few crossings that remain, somebody decides on purpose: ask, keep a copy, or send a note.

How do you count crossings in a program that has eight parts, thousands of calls a second and years of history?

# Level 2: How it works
The web shop is called Maré. It's invented, and it's built like the workshop. In [Monolith](../../single-deployment-styles/monolith/README.md) you can visit it in 2021, when 14 people wrote one program. It's 2022 now, there are 25 of them, and they want to cut for the first time. In [Microservices](../../distributed-styles/microservices/README.md) it's some years later, with 12 services.

These words come up from here on:

- A **server** is a computer that answers others over a network. A **request** is one question to it.
- A **database** keeps data in **tables**. One line of a table is a **row**, and an instruction to the database is a **statement**. A **join** is a statement that reads two tables at once and puts the matching rows side by side.
- A **transaction** is a group of statements that count together or not at all. If the program dies in the middle, the database undoes what was done.
- A **change** is one entry in the history of a program: who, when, why, and which files. Programmers keep this history with a tool called **git**, and there a change is called a commit.
- A **release** brings a new version of a program to the customers. A **pipeline** is the row of automatic steps, building and testing, that every release passes through.
- A **process** is a program while it runs, with its own piece of **memory**: the fast place in a computer where a program keeps what it's working with. If one process crashes, the others don't notice.
- **Load** is how much a part has to do, or how much memory it needs.
- A **layer** is all the code of one craft: the screens, or the rules, or the tables.
- **ms** is a millisecond, a thousandth of a second.

This is Maré after a first cut that this level will recommend:

```mermaid
flowchart TB
    A["Ana buys a kettle"] -->|"request"| S
    S["<b>shop</b>, one program<br/>catalog, search, basket,<br/>checkout, payments, stock"]
    L["<b>delivery</b>, a service<br/>shipping, returns"]
    S -->|"note: order 6200,<br/>kettle, address"| L
    S --- D1[("orders, stock,<br/>basket, ...")]
    L --- D2[("shipments,<br/>returns")]
```
*Figure 9: Two houses. Each has its own tables, and what crosses the street is a note that nobody waits for.*

The way of Ana's order, number 6200. She pays by invoice after the parcel has arrived, so no bank is asked:

1. Ana clicks "Buy". `shop` reads her basket and the prices from its own tables.
2. In **one transaction** it takes a kettle out of the stock, writes the order, and writes down a note for `delivery`.
3. Ana sees "Thank you". Nothing has crossed the cut so far.
4. A moment later the note goes to `delivery`. It holds everything that's needed there, the address too. If `delivery` is down, the note waits and is sent again. (This way of sending notes is called a [transactional outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).)
5. `delivery` writes a shipment into its own table and prints the label.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| People | 25 engineers in 4 teams, one program with 8 modules | set |
| Changes | 1,900 a year, 37 a week. That's 1.5 per engineer and week, as in the sister pages | set |
| Orders | 200,000 on an ordinary day, about 10/s in the evening | set |
| Product pages | 900/s in the evening, and each shows whether the product is in stock | set |
| One call to another service | 0.5 ms, there and back | set |
| Every service answers | 99.9 % of its calls | set |
| One statement | 0.5 ms. Until a transaction is safely on disk, 5 ms more | set |
| Own work for one order | 20 ms | set |
| One release | 30 min. 1 in 20 is bad and blocks the pipeline for 120 min more | set |
| Care for one more service | 4 hours a week: updates, access, alarms at night | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ev-05"></a>
## `EV-05` Change Coupling
<!-- Evidence | Three lists to read before you cut | How many of 1,900 changes would need two teams -->
The best single question to ask about a cut is: how many of last year's changes would have needed both sides? Parts that change together are **coupled**, even if neither calls the other. The stencil and the saw never talked to each other either.

For Maré, somebody has gone through the changes of a year. Now and then one change touches the whole program, for example when a function that everybody uses gets a new name. This page calls that a **cleaning day**. These are the ones that concern shipping and returns:

| Touched together | Changes in a year | With a `delivery` service |
|---|---:|---|
| `shipping` alone | 170 | stays inside |
| `returns` alone | 90 | stays inside |
| `shipping` and `returns` | 95 | stays inside |
| `shipping` and `stock` | 30 | crosses |
| `shipping` and `checkout` | 25 | crosses |
| `returns` and `payments` | 15 | crosses |
| all eight modules, on a cleaning day | 30 | crosses |

170 + 90 + 95 = 355 changes stay inside, and 30 + 25 + 15 + 30 = 100 cross. So 100 of 455 changes to these two modules, 22 %, would need both sides. That share is what you compare between candidates. (The 30 cleaning days hit every candidate alike. Without them it's 70 of 425, 16 %, and the order of the candidates stays the same.)

Why is a crossing change expensive? Inside one program it's one release. Over a cut, the two sides are never replaced at the same instant, so it takes three: the receiver learns to understand old and new, then the sender switches to the new form, then the receiver forgets the old one. Martin Fowler describes this as [Parallel Change](#r1), also known as [expand and contract](../../system-evolution/expand-contract/README.md). [[1]](#r1) Skipping the first step is what happened to the thirty locomotives.

Sources: [[1]](#r1)

<a id="ev-06"></a>
## `EV-06` Call & Join Coupling
<!-- Evidence |  | What crosses the network after the cut, and which crossings can be cured -->
The second list counts calls while the shop is running: which part asks which other part, and how often? A call that was a jump inside one program becomes a trip over the network. It takes 0.5 ms and fails 1 time in 1,000.

If an answer needs several crossings, the times add up and the chances multiply:

```
$ python3 order.py crossings
crossings  added ms  all answer  orders hit a day
        0       0.0     100.00%                 0
        1       0.5      99.90%               200
        2       1.0      99.80%               400
        4       2.0      99.60%               799
        8       4.0      99.20%             1,594
       40      20.0      96.08%             7,846
```

By hand, for 4 crossings: 4 × 0.5 ms = 2 ms. All four answer in 0.999⁴ = 99.60 % of the cases, so 0.40 % of 200,000 orders, 799 a day, meet at least one failure. The last column holds if every order makes that many crossings. The 2 ms are nothing in a click. The 799 orders are something. (The model never repeats a failed call. Real programs do, and [that has its own trap](../../distributed-styles/microservices/README.md).)

The row with 40 crossings is the common accident, and it happens to pages more often than to orders. A list shows 40 products, and the program asks for the stock of each one separately. That's 40 crossings, 20 ms, and nearly 4 % of the lists have a hole.

Calls have something that changes don't: most of them can be cured without moving the cut.

| Cure | In the workshop | At Maré | When it's wrong |
|---|---|---|---|
| **Ask once for many** | one walk for all the paint of a day | one call with 40 product numbers | if each answer decides what to ask next |
| **Keep a copy** | the second box of screws | `catalog` keeps "in stock: yes or no", and `stock` sends a note when it changes | if an old answer does harm. The copy may be seconds behind, so `checkout` looks at the real number |
| **Send a note** | the slip by the door | `delivery` hears about the order after Ana has her answer | if the sender needs the answer to go on |

A **join** is a crossing that hides. As long as all tables lie in one database, any part can read the tables of any other part in one statement, and no list of calls shows it. After the cut, such a statement can't run any more. So search the statements for joins between tables of different sides, and count them as calls. The case of [GitLab](#rc-22) shows how much work is in there.

<a id="ev-07"></a>
## `EV-07` Rules That Can't Be Cut
<!-- Evidence |  | Which two rows have to change in the same instant -->
Some rules have to hold at every moment, and a cut through them destroys them. "An order exists only if its kettle has been taken out of the stock" is such a rule. As long as both rows lie in one database, one transaction keeps it. With `stock` and `checkout` in two services with two databases, there's no such transaction any more. If writing the order fails, a program has to notice it and put the kettle back into the stock, and it can itself die before it does. Steps with such a way back are called a saga. ([Sagas](../../../distributed-systems/transaction-protocols/sagas/README.md))

So the third list holds the rules, each with the modules whose rows it needs:

| Rule | Rows in | What a cut does |
|---|---|---|
| An order has its goods | `checkout`, `stock` | tears it, if they're on different sides |
| A basket becomes one order, never two | `basket`, `checkout` | tears it, if they're on different sides |
| Never refund more than was paid | `returns`, `payments` | nothing, if `payments` alone decides: it knows what was paid and what was refunded, and `returns` only asks |
| A canceled order is never shipped | `checkout`, `shipping` | nothing, if `shipping` alone decides: it knows whether the parcel is still there |
| Never sell the last kettle twice | `stock` | nothing, the rule needs one row |

The third and the fourth row are the interesting ones. At first sight they span two modules. But one of them holds everything that the rule needs, so it becomes the only one that decides. Before you call a rule indivisible, look for an owner.

An owner has a price, and people forget to pay it. With `delivery` on the other side, Ana's click on "Cancel" can't cancel any more. The shop can only write "cancel asked" and send the question over. If the parcel is still there, `delivery` stops it and says yes, and only then the order is canceled. If the van has left, the answer is "too late, please send it back". Whoever marks the order as canceled at the click ships canceled orders, because the note and the van are on their way at the same time.

The question can arrive at three moments, because notes can overtake each other:

| The question arrives | `delivery` has | What it does |
|---|---|---|
| before the note about the order | no shipment | writes down "6200: stopped" and says yes. When the order's note comes, it finds this line, and nothing is packed |
| while the parcel is there | a shipment, `packed` | changes it to `stopped` and says yes |
| after the van has left | a shipment, `shipped` | says "too late", and the shop sets the order back to `placed` |

On a yes, the shop sets the order to `canceled` and puts the kettle back, both in one transaction, and only if the order still says `cancel asked`. A note can arrive twice, and the second yes must not bring a second kettle. Before the order is written there's nothing to cancel, and because kettle and order are one transaction, no click can come between the two. [cancel.py](./cancel.py) plays every order of these events, with each note once and twice, and then leaves out one rule at a time:

```
$ python3 cancel.py
rule                           canceled, but shipped  wrong number of kettles
as on this page                                never                    never
  (156 orders of the events, and only two endings)
canceled at the click                        happens                    never
delivery forgets the question                happens                    never
shop believes each yes                         never                  happens
```

What remains is a reason to keep two modules in one house, and it counts for more than the other two lists.

<a id="cu-08"></a>
## `CU-08` Capability, Not Layer
<!-- Where to Cut | Five reasons for a line | Why screens, rules and tables belong into the same service -->
The obvious cut is Hanne's: all screens here, all rules there, all tables in a third place. Each part has one craft, and it's nearly always the wrong cut, because hardly anybody orders a change to "the tables". They want gift wrap, and gift wrap has a screen, a rule and a column.

![Five features as columns of three boxes: screens, rules and tables. Horizontal cuts go through every feature, vertical cuts go between them](./figures/stripes.svg)
*Figure 10: A feature runs from top to bottom. Horizontal cuts go through all of them, vertical cuts go between them.*

The other direction is called **business capability**: what the company does, and not how the program is built. "Send parcels" is a capability. It existed before there was a computer, and it will still exist after the next rewrite, and that makes it a stable place for a border. [[2]](#r2) A capability takes its screens, its rules and its tables with it. The word for the area in which a term has one meaning is [bounded context](../../domain-driven-design/bounded-contexts/README.md), and its border is usually the first candidate for a cut.

Three wrong cuts come back again and again:

- **By layer.** One service for rules and one for data. In a real shop, 34 of 100 changes touched both, and still 27 if the tests aren't counted. [Level 3 measures it](#mh-16).
- **By noun.** `CustomerService`, `OrderService` and `ProductService` each guard one table and offer read and write. Nothing useful can be done with one of them, so each feature calls all three, and the rules end up in the callers.
- **By table.** The tables are shared out, and the program stays whole. That's the noun cut without the services.

The test is the same for all three: say in one sentence what the service *does* for somebody, without the words "manages" and "data". "It brings parcels to people and takes them back" passes.

Sources: [[2]](#r2)

<a id="cu-09"></a>
## `CU-09` Volatility, Load & Compliance
<!-- Where to Cut |  | When a part has a reason of its own to leave -->
Few crossings make a cut *possible*. They don't say what it's good for. That takes a reason, and a part has one if it's different from its neighbors in something that a whole program can only have once:

| Reason | Example at Maré | What the cut brings | What to look at first |
|---|---|---|---|
| **Pace** | `delivery` wants to release three times a day, `payments` once a month after an audit | neither waits for the other | could both release from one program, if tests were faster? |
| **Load** | the search index needs gigabytes of memory in each copy of the program | only the servers that search carry it | [roles of one program](../../single-deployment-styles/monolith/README.md) do the same with less work |
| **Risk** | the maker of invoices as PDF crashes now and then | a crash takes nothing else with it | a second process on the same server is enough for that |
| **Rules from outside** (compliance) | card numbers fall under a strict standard | the auditors look at one small service | a company that keeps the numbers for you takes away more |
| **Team** | 9 people for one capability | they decide without meetings | does the cut follow the capability, or today's chart of the company? |

The last column is there because a service is the most expensive answer to each of these. If the reason is only "it would be cleaner", a module with a strict border inside the program gives you that without a network. ([Modular Monolith](../../single-deployment-styles/modular-monolith/README.md)) Martin Fowler saw a pattern in the stories that he had heard by 2015: almost all successful ones started with one program that got too big, and almost all systems built as microservices from scratch ended up in serious trouble. [[3]](#r3)

Sources: [[3]](#r3)

<a id="ea-10"></a>
## `EA-10` Candidate Scoring
<!-- Judging a Cut | Before anybody writes code | Which of six candidates leaves first, and whether it pays -->
Now the three lists come together. Six parts of Maré could leave, and a small program counts for each what would stay inside, what would cross, and which rules would be torn:

```
$ python3 mare.py
1,900 changes a year
candidate          leave  cross  share  calls/s  torn rules
catalog + search     710     30     4%      970  none
shipping + returns   355    100    22%       22  none
basket + checkout    420    140    25%      100  an order has its goods
payments             120     90    43%       11  none
stock                110    100    48%      921  an order has its goods
search               160    160    50%      400  none
...
```

Read it from right to left:

1. **Torn rules first.** `stock` and `basket + checkout` are out. They'd need a saga for every order.
2. **Then the share of crossing changes.** `search` without `catalog` crosses with every second change, and together they cross with 4 %. The border was in the wrong place, and the part was fine. `payments` alone sits in between with 43 %. It may still leave, but for a reason from outside, and not for speed.
3. **Then the calls, and whether they have a cure.** `catalog + search` has the fewest crossing changes, but 970 calls a second would cross, 900 of them for "in stock". That needs the copy first. `shipping + returns` has 22, and no visitor's page waits for them. Only the click on "Cancel" does.

So `shipping + returns` goes first. It isn't the most valuable part, but it's the one with which a team can learn how to run a second service while no order depends on it. Zhamak Dehghani gives the same advice: warm up with something simple and fairly decoupled. [[4]](#r4) This order loses if something hurts today. If the search index is what fills the servers, then `catalog + search` goes first, and the copy of the stock is part of the price. (The later Maré in [Microservices](../../distributed-styles/microservices/README.md) names `search` as a good first cut: its index takes 12 GB in every copy.)

**Does it pay?** The waiting in front of the pipeline can be computed. 1,900 changes in 52 weeks are 36.5 a week. Each release takes 30 + 0.05 × 120 = 36 minutes on average, so the pipeline is busy 36.5 × 36 / 2,400 = 55 % of 40 hours. A change that arrives finds it busy more often than not, and has to wait. How long follows from a formula for lines of people or programs: 0.0152 × 1,980 / (2 × 0.452) = 33 minutes. [Formulas](#rf-27) says what each number is. The program does the same for the two pipelines after the cut:

```
$ python3 mare.py
...
releases a year: 1,900 before, then 1,595 in the shop and 505 in delivery
wait for the pipeline: 33 min before, then 23 min and 5 min
waiting saved: 394 hours a year. Work added: 52 x 4 h care + 100 x 2 more releases x 0.5 h = 308 hours
```

A crossing change counts as three releases here, half of them on each side. 394 hours of waiting are saved, and 308 hours of work are added. That's no triumph, since a person whose change waits does something else in the meantime. For 25 people the pipeline alone is no reason to cut. With 40 the same pipeline is 90 % busy and a change waits about four hours, and that's the calculation in [Microservices](../../distributed-styles/microservices/README.md).

A last check costs an afternoon and no program: take the ten biggest features of the past half year and play each one through with the new border. Who would have had to talk to whom? Then do the same with the three biggest plans for the *next* half year. History knows only the shop that you've had.

Sources: [[4]](#r4)

<a id="ea-11"></a>
## `EA-11` Shared Table Split
<!-- Judging a Cut |  | Who owns `orders`, if three parts write into it -->
Most cuts don't fail at the code, they fail at one table in the middle. At Maré it's `orders`. Checkout writes it, Shipping writes the address label and the parcel number, Returns writes what came back. All three write into the column `status`.

That's already wrong inside one program. If an order can be *shipped* and *return asked* at the same time, one column can't say so, and the later writer erases what the other one wrote.

```mermaid
erDiagram
    direction LR
    orders ||--o| shipments : "order_id, no foreign key"
    orders ||--o{ returns : "order_id, no foreign key"
    orders {
        int id "owner: shop"
        int total
        text state "placed, cancel asked, canceled"
    }
    shipments {
        int order_id "owner: delivery"
        text address "copy from the note"
        text state "packed, stopped, shipped, arrived"
    }
    returns {
        int order_id "owner: delivery"
        int amount
        text state "asked, arrived, refunded"
    }
```
*Figure 11: One table becomes three, each with one owner and its own state. A foreign key is the database's promise that the other row exists. Between two databases nobody can give this promise.*

The question "who owns the order?" has no answer. "Who decides this column?" has one for each column:

- **A column that one side writes** goes to that side. The others get it in a note, or they ask.
- **A column that several sides write** is really several facts with one name. Split it: `status` becomes three states.
- **A column that nobody writes after the order** can be copied freely. The address *on this parcel* never changes once it has been sent, even if the customer moves. It isn't the customer's address, it's a different fact.

What gets harder is the page "My orders", which showed everything with one join. Now it has to ask twice, or keep a small copy of the parcel's state. [Database per Service](../database-per-service/README.md) has the ways to do it. How the rows get from one table to the other while customers go on buying is in [Level 3](#mh-19).

<a id="gs-12"></a>
## `GS-12` Service Size & Consolidation
<!-- Size & Order of Work | Too small is worse than too big | How to see that two services are really one -->
How big should a service be? Lines of code don't tell. A service is too small if it can't do anything alone, and there are three signs for it:

- **It seldom changes alone.** In the real shop of Level 3, `shipping` changed without another module in only 24 % of the cases. A service of its own would drag a neighbor along three times out of four.
- **It can't answer without asking.** Each request to it leads to a request to its neighbor. The 0.1 % of failures are then paid twice.
- **It's always released together with another one.** Then there's one service with a network in the middle. ([Distributed Monolith](../distributed-monolith/README.md))

This is how often each of the ten modules of that shop changed without any other:

```
$ python3 cuts.py
...
module     changes  alone
account        121   58%
payment        176   56%
attribute      109   55%
giftcard        24   54%
product        236   49%
checkout       271   46%
order          315   46%
discount       121   33%
warehouse       41   24%
shipping        25   24%
```

It's too big if two teams wait for each other inside it although their changes have nothing to do with each other.

The two mistakes don't cost the same. A cut through a big service can be made later, with a year more of history to read. Two services that should be one have separate databases, separate alarms and callers all over the company, and at 4 hours of care a week each costs about 200 hours a year. So if in doubt, leave it whole.

And if it has happened, put them back together. It's no defeat, it's the same calculation with newer numbers. The makers of Istio, a tool that directs the traffic between services, did it with their own services and told everybody why. [Level 3 has the story](#rc-21).

<a id="gs-13"></a>
## `GS-13` Extraction in Steps
<!-- Size & Order of Work |  | How the first part leaves, and where you can still turn around -->
A part that leaves in one weekend takes all its surprises with it. In steps, each surprise comes alone, and up to the fourth step the way back is short:

```mermaid
flowchart TB
    subgraph inside["Inside the old program"]
        direction LR
        A["1. A door"] --> B["2. Own tables"] --> C["3. Own notes"]
    end
    subgraph outside["Across the street"]
        direction LR
        D["4. Own program"] --> E["5. Own database"] --> G["6. Old code<br/>is deleted"]
    end
    inside --> outside
```
*Figure 12: Steps 1 to 3 happen inside the old program. If the border is wrong, moving it is still an ordinary change there.*

1. **A door.** All others call a few functions of `delivery`, and nobody reaches behind them. A test that runs before every release looks for forbidden calls and stops the release.
2. **Own tables.** The joins across the border are replaced, one after another, and `orders` is split. All of it still lies in the same database, so a transaction still helps.
3. **Own notes.** What nobody has to wait for goes out as a note. From now on the part can be late without anybody noticing.
4. **Own program.** The code moves out, the door stays the same. For a while both ways exist, and a switch sends 1 % of the notes to the new one, then all. ([Strangler Fig](../../system-evolution/strangler-fig/README.md))
5. **Own database.** Now the tables move. From here on the way back is work.
6. **The old code is deleted.** A cut whose old half still runs has only added a system.

You can also stop after step 3. Then you have the border, and you don't have the network.

What does all of this look like when one order runs through it, and what does the history of a real shop say about where to cut?

# Level 3: Under the hood
One order through two cuts, the history of a real shop byte by byte, and three famous cuts.

<a id="mh-14"></a>
## `MH-14` One Order, Two Cuts
<!-- Under the Microscope | Slow motion | What four crossings leave behind when the last one fails -->
Order 6200 is the locomotive. This time it runs through two versions of Maré at once. Above, the shop is cut like Hanne's plan: a service `rules` that computes, and a service `data` that owns all tables. Below, `checkout` has its own tables, like Abdou's train house. The work is the same five pieces of 4 ms, with four statements in between.

![Slow motion in six steps. Two shops handle order 6200. Above, each statement crosses the network, the third takes a kettle and the fourth is lost. Below, the same steps stay in one transaction, and the database undoes them](./figures/order.svg)
*Figure 13: The fourth crossing is Suri in the rain. Above, the tin of varnish stays used. Below, the database puts it back. Times from order.py, set values.*

| By layers | By capability | What happens |
|---:|---:|---|
| 0 ms | 0 ms | Ana clicks. One kettle, by invoice, 7 in stock |
| 4 ms | 4 ms | Read the basket. Above, that's crossing 1 |
| 9 ms | 8.5 ms | Read the prices. Crossing 2 |
| 14 ms | 13 ms | Take a kettle. Above it's crossing 3, and `data` commits it at once. Below it's the first statement of a transaction that stays open |
| 24 ms | 17.5 ms | Write the order. Above, crossing 4 gets no answer. Below, the program dies at the same point |
| a moment later | a moment later | Above: 6 kettles and no order. Below: the database notices the lost connection and undoes everything, 7 kettles and no order |

The program prints the times without the failure, then what is left after it:

```
$ python3 order.py
by layers  by capability
   4.0 ms         4.0 ms   read the basket
   9.0 ms         8.5 ms   read the prices
  14.0 ms        13.0 ms   take 1 kettle
  24.0 ms        17.5 ms   write the order
  34.0 ms        27.0 ms   answer to the customer

when the last step fails      kettles  orders
by layers                           6       0
by capability                       7       0

kettle taken and no order: 200000 x 0.999^3 x 0.001 = 199 a day
```

Where do the 7 ms come from? Four crossings are 4 × 0.5 = 2 ms. The other 5 ms are a second commit: above, "take a kettle" and "write the order" are two transactions, and each has to reach the disk. People who worry about the speed of the network look at the smaller part.

And how often does a kettle disappear? That's the last line. Three crossings have to succeed and the fourth has to fail: 200,000 × 0.999³ × 0.001 = 199 times a day. (Sometimes the order was written, and only the answer got lost. From above that looks the same, and the [Microservices page](../../distributed-styles/microservices/README.md) follows it.)

**The tempting repair** is a new call `takeKettleAndWriteOrder` in the service `data`. It works, with one transaction and one crossing. But look at what it is: a rule of the checkout, and it lies in the data service now. A year of such repairs, and `data` holds all the rules, while `rules` passes messages on. The cut has moved to where it should have been, and nobody decided it.

<a id="mh-15"></a>
## `MH-15` What a Commit Really Holds
<!-- Under the Microscope |  | How git knows which files changed, although it never wrote it down -->
The sheet of paper with the marks is the output of one command, `git log --name-only`. Here's a shop with three folders and two changes, made for this page. First the newer change, as git stores it:

```
$ python3 payload.py
$ git cat-file -p HEAD
tree b4e11392315b67fea5ab179d0640618c9361f578
parent 34206a26a92fd05b6bdea597e8bb34e540c8e400
author Ada <ada@example.com> 1651572000 +0000
committer Ada <ada@example.com> 1651572000 +0000

Gift wrap

$ git ls-tree HEAD~1
040000 tree 4dd17118c63cbf52beccebed7fc739f940e5772f	checkout
040000 tree a45f2a9a07aafe73986971ff7317d98b6ebdd575	search
040000 tree 75a912b859f0bbce88e99c25c86db49afdb7c7a5	shipping

$ git ls-tree HEAD
040000 tree 3efde2c030f095c17e546b1f061012c642af8959	checkout
040000 tree a45f2a9a07aafe73986971ff7317d98b6ebdd575	search
040000 tree 934f01f0e3eee7f144507faef7fbfe3a4c238801	shipping

$ git log --no-merges --name-only --format=@%h %cs
@63e58b8 2022-05-03

checkout/main.py
shipping/main.py
@34206a2 2022-05-03

checkout/main.py
search/main.py
shipping/main.py
```

What to see in it:

- **The commit has no list of files.** It has a `tree`, the state of the whole project, and a `parent`, the change before it. `1651572000` is the time in seconds since 1970, and `+0000` is the time zone.
- **A tree is a list of names and hashes.** A **hash** is a fingerprint of 40 hexadecimal digits, computed from the content. Same content, same fingerprint. [[5]](#r5)
- **The names are computed.** `git log` lays the two trees side by side. `search` has `a45f2a9a…` in both, so nothing in this folder has changed, and git doesn't even open it. `checkout` and `shipping` have new fingerprints, so it goes down into them until it finds `main.py`.
- **The first change touches everything.** It has no parent, so every file is new. A history that was loaded only in part has the same effect at its edge: the oldest change seems to touch the whole project. In the history of Istio below there were two such changes, and they're left out.

That's the reason why this kind of measurement is cheap. It needs trees and no file contents. Three years of the shop in the next topic were loaded with `--filter=blob:none`, "leave out the contents", as [collect.sh](./collect.sh) shows.

Sources: [[5]](#r5)[[6]](#r6)

<a id="mh-16"></a>
## `MH-16` Matrix of a Real Shop
<!-- Under the Microscope |  | What 1,031 changes to Saleor say about layers and subjects -->
Maré is invented. Saleor isn't: it's a web shop program with public source code, one program in Python, and its folders are cut in both directions at once. Everything that customers' apps can ask lies in `saleor/graphql/order`, `saleor/graphql/checkout` and so on. That's the door. The rules and tables lie in `saleor/order`, `saleor/checkout` and so on. [[7]](#r7) So the same history can judge both of the plans. It's shortened to the folders that matter here in [saleor.txt](./build/saleor.txt).

From 2023 to 2025, 1,031 changes touched at least one of ten subjects. 55 of them touched more than five subjects and are left out here, so 976 remain. A **module** in this measurement is one subject.

What counts as a change: one commit on the main line. Commits that only merge two lines are left out. A folder counts once, no matter how many files in it were touched. Tests lie inside these folders, so they count too. Files outside them, such as the lists of installed libraries or the shared folder `core`, don't count.

![The same matrix of 20 folders in two orders. Sorted by layer, a dark diagonal runs through the squares off the cut. Sorted by subject, the dark cells lie in blocks along the diagonal](./figures/matrix.svg)
*Figure 14: Each square is a pair of folders, and dark means that they often change together. Left, the darkest squares lie outside the red boxes: each is a change that crosses the cut. Right, they lie inside. Same data, other order. Computed by draw.py from saleor.txt.*

The green boxes are one possible cut into three services: the catalog, the sales, and the rest. 14 % of the changes cross it ([Exercise 2](#by-25)).

The darkest square of all is the door of `checkout` with the rules of `checkout`: 44 of 100 changes that touch one of the two touch both. By layers, exactly this square is cut.

Now some cuts, each held against the same 976 changes. The share is of *all* changes here, and not only of those that touch a candidate as in Level 2, so the two can't be compared:

```
$ python3 step4.py
...
cut                             services  crossing  share
catalog | the rest                     2        90   9.2%
catalog | delivery | the rest          3       113  11.6%
checkout | order | the rest            3       212  21.7%
a service per module                  10       293  30.0%
by layers: door | rules                2       330  33.8%
```

The last two lines are the strongest argument on this page. **Two services by layer have as many crossing changes as ten services by subject.** Everything that's said about too many small services is true, and one wrong cut costs as much in this list.

Don't read more into the gap between 33.8 and 30.0 %. It's 37 changes, and most of it comes from the tests, which lie on both sides of the layer cut. With all folders named `tests` left out (`SKIP=/tests/ sh collect.sh`), 885 changes remain, and it's 26.7 % by layer against 26.2 % by subject.

The line `checkout | order | the rest` is a warning. These two sound like two capabilities, and many diagrams on the web show them as two services. In this shop, 38 % of the changes to `checkout` also touch `order`.

Sources: [[7]](#r7)

<a id="mh-17"></a>
## `MH-17` Search for the Best Cut
<!-- Under the Microscope |  | Why the cheapest cut is useless, and how good a simple method gets -->
Can a program find the cut? For two houses and 8 benches there are 2⁷ − 1 = 127 ways, because each bench but the first goes left or right, and one of the ways leaves a house empty. Ten modules can be divided into any number of services in 115,975 ways. That's a few seconds of work, so [cuts.py](./cuts.py) tries them all for Saleor:

```
$ python3 cuts.py
976 changes, 293 touch more than one module, 115,975 ways to cut
services     ways   best  worst  step4.py
       2      511   1.1%  25.6%    1.1%
       3    9,330   2.9%  29.2%    2.9%
       4   34,105   5.4%  29.9%    5.4%
       5   42,525   9.1%  30.0%    9.1%
       6   22,827  13.5%  30.0%   14.4%
       7    5,880  17.9%  30.0%   17.9%
       8      750  21.5%  30.0%   23.3%
       9       45  26.4%  30.0%   26.4%
      10        1  30.0%  30.0%   30.0%

...
```

![Two curves over the number of services. The best cut rises from 1 percent with two services to 30 percent with ten. The worst cut stays between 26 and 30. A single dot at two services by layers lies at 34 percent](./figures/services.svg)
*Figure 15: Every further service adds crossings, even if each cut is the best one possible. How many services you want is a decision, and this is its price. Computed by cuts.py.*

Three things to know before you trust such a program:

- **Count changes, not pairs.** A change that touches four modules has six pairs. A sum over pairs counts it up to six times, and then a few wide changes outweigh many small ones. The program asks of each change only: does it need more than one service?
- **The best number belongs to a crumb.** With two services, 1.1 % cross, because the smallest module leaves alone and everything else stays together. That's the paint store of Level 1. If each side must have at least three modules, the best is 5.2 %, with `giftcard`, `shipping` and `warehouse` on one side.
- **A simple method is good enough.** Trying everything ends soon: 25 modules have more than 10¹⁸ divisions. The program in [Build your own](#by-23) starts with a service per module and always joins the two that save the most crossings. It finds the best cut for most sizes, and misses it with six services (14.4 % instead of 13.5 %) and with eight.

The method also shows what this shop *is*. With five services, one holds six of the ten modules: `product`, `attribute`, `checkout`, `order`, `payment` and `discount`. Its middle is one lump. Whoever wants to cut there will pay, and should have a strong reason.

<a id="mh-18"></a>
## `MH-18` What the Log Can't See
<!-- Under the Microscope |  | Five ways in which history misleads, and what helps -->
A list of changes is evidence, and evidence can mislead.

- **Cleaning days.** Somebody renames a function in the whole program, and suddenly all modules look related. In Saleor each of the 45 pairs has at least 27 changes in common. Without the 55 widest changes, the weakest pair has none. The authors of an early tool of this kind, ROSE, left out every change with more than 30 parts for the same reason. [[8]](#r8)
- **Work in pieces.** One feature that's delivered as four small changes, one per module, shows no coupling at all. Then count by ticket number instead of by change. The same holds if the parts lie in different repositories.
- **Moved files.** A file that moves from one folder to another counts as a change to both. The option `--no-renames` makes that at least the same for everybody.
- **The past isn't the plan.** The five services that fit 2023 best, out of all 42,525 ways, were held against the two years after. In 2023, 8.4 % of the changes crossed. In 2025 it was 13.8 %, and the best cut for the changes of 2025 has 8.2 %. A border gets old like everything else. ([Exercise 4](#by-25))

![Pairs of bars for three years. The cut found in 2023 has 8.4, 9.5 and 13.8 percent crossing changes. The best cut for each year has 8.4, 7.9 and 8.2](./figures/age.svg)
*Figure 16: The same five services, judged year by year. The cut that was the best for 2023 fits 2025 much worse. Computed by answers.py 4.*

- **Teams leave traces.** If one team looks after two modules, they change together because the same people work on both. The log shows the company as it was, and the reason for the cut is often that it's going to change. ([Conway's Law](../../distributed-styles/microservices/README.md))

And the log knows nothing about calls, about rules, or about money. That's why it's one list of three. How far off a decision by the log alone can be is shown by [Istio](#rc-21), where the log looked good.

Sources: [[7]](#r7)[[8]](#r8)

<a id="mh-19"></a>
## `MH-19` Moving Rows while People Buy
<!-- Under the Microscope |  | How an address gets lost between the copy and the switch -->
The table `orders` gives its delivery columns to a new table `shipments`. The obvious way is to copy the rows, then switch the program to the new table. Between the two, customers go on working. This program plays it with three orders, and customer 6199 corrects the address at the worst moment:

```
$ python3 split.py
one column, two writers: status = return asked (and 'shipped' is gone)
copy, then switch:        [(6199, 'Rua D 4', 'Rua B 2')]
write both first (before the copy): no difference
write both first (after the copy): no difference
```

The first line is the column with two writers. The second is the lost address: the copy was taken, the customer changed `orders`, the program switched. Nobody reported an error, and a parcel goes to Rua B 2.

The cure is an order of steps:

```mermaid
sequenceDiagram
    autonumber
    participant P as shop
    participant O as orders
    participant S as shipments
    P->>O: write as always
    Note over P,S: Release 1: write both,<br/>in one transaction
    P->>O: address = Rua D 4
    P->>S: address = Rua D 4
    Note over P,S: Wait until no old copy of<br/>the program is running
    Note over O,S: Copy the old rows.<br/>Never overwrite one<br/>that is already there
    O->>S: 6198, 6200, ...
    Note over P,S: Compare until nothing differs, for days
    Note over P,S: Release 2: read from shipments
    Note over P,S: Release 3: stop writing the old columns
```
*Figure 17: First write both, then copy. A row that arrived through the new way is never older than its copy, so the copy leaves it alone.*

**The waiting before the copy is easy to forget.** A release replaces one server after another. As long as a single old copy of the program runs, or an old nightly job, it writes only into `orders`. If the rows are copied by then, that's the lost address again, and `DO NOTHING` never repairs it. If the comparison finds a difference all the same, `shipments` is corrected from `orders`, because `orders` is the truth until Release 2.

The two statements that carry it are the double write and the copy:

```
NEW = "CREATE TABLE shipments(order_id INTEGER PRIMARY KEY, address TEXT, state TEXT)"
COPY = "INSERT INTO shipments SELECT id, address, status FROM orders WHERE true ON CONFLICT(order_id) DO NOTHING"

def customer_moves(db, both):
    """A customer corrects an address. `both`: the program already writes old and new in one transaction."""
    db.execute("BEGIN")
    db.execute("UPDATE orders SET address = 'Rua D 4' WHERE id = 6199")
    if both:
        db.execute("""INSERT INTO shipments SELECT id, address, status FROM orders WHERE id = 6199
                      ON CONFLICT(order_id) DO UPDATE SET address = excluded.address""")
    db.execute("COMMIT")
```

`ON CONFLICT ... DO UPDATE` means: if the row is there, replace the address. The copy says `DO NOTHING`, because in a busy database it may have read a row a moment before the customer changed it, and then the row that's already there is the newer one. If the double write said `DO NOTHING`, every correction after the copy would be lost.

**This is why the tables are split before the database is.** Writing both in one transaction works only as long as both tables lie in the same database. Later there's no such transaction, and the double write itself can fail halfway. The move to another server is then done by the database: it keeps a complete copy up to date, writing stops for a moment, and the copy takes over.

What the toy leaves out: a real copy takes hours and has to go in small portions, so that it doesn't hold locks for long. And in a real database several transactions run side by side, so a row can change between the reading and the writing of a portion. A corrected address survives that, because the double write replaces what the copy put there, and the copy never replaces anything. A *deleted* order is the gap: the portion has read it, the shop erases it, and the copy writes a shipment for an order that's gone. In PostgreSQL, reading the portion with `SELECT ... FOR UPDATE` closes it. According to the manual, other transactions can't change, delete or lock the rows that were read until the transaction of the portion ends. [[20]](#r20) So reading and writing belong in the same transaction, and a customer who wants to change one of these rows waits that long. This comes from the manual: the program here has a single connection and doesn't test it.

Sources: [[20]](#r20)

<a id="rc-20"></a>
## `RC-20` Parnas and His Two Cuts, 1971
<!-- Real Cases | Three cuts that somebody described honestly | The scene of this page, fifty years earlier -->
**What it was about.** In August 1971 David Parnas, at Carnegie Mellon University, wrote a report about a small program. [[9]](#r9) (The well-known article with the same title came out in December 1972. What's told and quoted here is the report.) It takes lines of text, moves the first word of each line to its end, again and again, and sorts all the lines that come out. That made an index in which every word of a title can be found. He called it a job of a week or two for a good programmer, and he cut it into modules twice.

**The first cut** follows the steps of the work: read, shift, sort, print, and a master that calls the others in this order. That's Hanne's plan. **The second cut** gives each module one decision that it hides from all others: how lines are stored, how shifts are made, how sorting is done.

Then he asked what happens if a decision changes:

| What changes | Cut by steps | Cut by decisions |
|---|---|---|
| The format of the input | 1 module | 1 module |
| Not all lines are kept in memory | every module | 1, the line storage |
| The characters aren't packed four to a word | every module | 1, the line storage |
| An index of the shifts, or the shifted lines written out | 3: shift, sort, print | 1, the shifter |
| Sorting everything at once, or bit by bit | difficult: the printing module expects a finished index | 1, the sorter |

![A square board seen from above. Four fields of small gray rings, threaded on green, black and red wires, with metal contacts on all four sides](./figures/core-memory.jpg)
*Figure 18: "All lines in core" meant this: magnetic-core memory, in which each gray ring stores a single bit, a 0 or a 1. [[21]](#r21) There was little of it, so how the characters were packed was a decision that was likely to change. Photo: Konstantin Lanzet, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), [source](https://commons.wikimedia.org/wiki/File:KL_CoreMemory.jpg). Scaled down.*

**The cause.** In the first cut, the modules hand each other tables in memory, so all of them have to know how these tables look. The coupling wasn't in the calls. It was in the shared data, as with `orders`.

**What he concluded.** It's "almost always incorrect" to begin with a flowchart, the drawing of the steps. Begin with a list of the decisions that are difficult or likely to change, and hide each in a module. He was also honest about the price: built with ordinary subroutines, the second cut would run slower in most cases, and he sketched a way around it. And he noted that both cuts could end up as the same running program. The difference is only there for the people who change it.

In the workshop: don't ask which way a toy takes. Ask which thing will be different next year, and put everybody who has to know about it into the same room.

Sources: [[9]](#r9)[[21]](#r21)

<a id="rc-21"></a>
## `RC-21` Istio Puts It Back Together, 2020
<!-- Real Cases |  | A cut that suited its builders and not its users -->
**What it was about.** Istio controls the traffic between the services of a company. Small helpers next to each service carry the traffic, and a central part, the [control plane](../../core-trade-offs/control-plane-vs-data-plane/README.md), tells them the rules. This central part was built from the start as several services: Pilot for finding services, Galley for configuration, Citadel for certificates and Mixer for extensions. In March 2020, version 1.5 joined most of it into one program, `istiod`: Pilot, Galley, Citadel and the part that injects the helpers. [[10]](#r10)

```mermaid
flowchart LR
    subgraph before["Before 1.5"]
        P["Pilot"]
        G["Galley"]
        C["Citadel"]
        I["sidecar<br/>injector"]
    end
    subgraph after["From 1.5"]
        D["istiod<br/>one program, same code"]
    end
    P --> D
    G --> D
    C --> D
    I --> D
```
*Figure 19: Four houses become one. Inside, the benches stay where they were.*

**What was wrong.** The report goes through the usual reasons for services and finds that none applied here:

| A reason for services | What the report says about the control plane |
|---|---|
| Different languages | all of it was written in Go |
| Different teams run it | in the vast majority of installations, one team or one person ran everything. The borders followed the teams that *wrote* it |
| Release at different times | always the same version at the same time. Mixed versions were never tested or supported |
| Scale one by one | one feature caused nearly all of the cost, sending configuration to the helpers |
| Separate by risk | several of the parts had nearly the same permissions, so breaking into one was as bad as breaking into another |

**What the history says.** Would a look into the git log have warned them? The changes of 2019 are in [istio.txt](./build/istio.txt), and they can be counted for the services that were joined later: `pilot`, `galley` and `security`, which is Citadel's folder. The injector has no folder of its own among these, and Mixer stayed outside `istiod`. [[11]](#r11)

```
$ python3 istio.py
1,504 changes touch at least one of the three
  1 service : 1,394  92.7%
  2 services:    78   5.2%
  3 services:    32   2.1%
galley     347 changes,  264 of them alone = 76%
pilot      991 changes,  886 of them alone = 89%
security   308 changes,  244 of them alone = 79%
```

93 % of the changes touched one of the three only. (Wide changes aren't left out here. Code that all of them share lies in other folders and isn't counted: 259 of the 1,504 changes, 17 %, touched the shared folder `pkg` as well.) By the measure of this page that's a good cut, and it was still the wrong one for *services*. The report itself explains how both can be true: `istiod` is "just a packaging and optimization change", built on the same code. The borders were good borders for modules. As borders between running programs they gave the users more to install, configure and watch.

So few crossings are the condition for a cut, and not the reason. The reason has to be on the table in [Volatility, Load & Compliance](#cu-09), and here none of them was.

In the workshop: trains and puppets were well separated. But the same person had to run both houses, open them at the same hour and heat them both.

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="rc-22"></a>
## `RC-22` GitLab Cuts Its Database, 2021 to 2022
<!-- Real Cases |  | A year of work for a split that took 93 minutes -->
**What it was about.** GitLab.com stored nearly everything in one PostgreSQL database, on a machine with 96 virtual processors. Reads could go to copies, but every write has to go to the one primary server, and it was getting close to its limit. The team first looked at splitting by "top-level namespace", roughly one per customer. That had some very complicated problems, and they needed something sooner, so they looked for a group of tables that could leave. [[13]](#r13)

![Bars for size, reads and writes. The CI tables have 36 percent of the size, 18 percent of the reads and 49 percent of the writes](./figures/gitlab.svg)
*Figure 20: The tables for CI, the automatic building and testing of programs, caused half of the writes. That's the quantity that was running out. Data: GitLab, [[13]](#r13).*

**The cut.** The CI tables had 49 % of the writes, which made them nearly the perfect half. The team also says that the choice was partly instinct, and that it was convenient: the names already began with `ci_`, and only three CI tables turned out not to have the prefix.

**What had to be done first.** Once the cut was decided, the project took about a year. The program relied everywhere on all tables being in one database. New crossings could be written faster than old ones were removed, so the first tools were guards:

| Crossing | How it was found | What replaced it |
|---|---|---|
| Joins over the cut | every statement is analyzed, and one that spans both sides raises an error. In production, 1 of 10,000 statements was sampled and counted | the statement is rewritten, sometimes just deleted because nobody needed it any more [[14]](#r14) |
| Joins that could not be avoided | the same way | a copy. The tables of projects and their groups are mirrored into the CI database: each change leaves a note in a table, and a job carries it over. That's the second box of screws [[19]](#r19) |
| Transactions over the cut | the same analysis for statements inside one transaction | not told in detail in this report |
| Foreign keys over the cut | known to the database | "loose foreign keys": a trigger writes down each deleted row, and a job that runs every minute or two deletes what belonged to it [[15]](#r15) |

**The move.** The first plan was to switch without closing, with a few seconds of errors. They dropped it for three reasons: going back would have lost data, it would have been hard to tell in those seconds whether the move had worked, and no business reason demanded it. So they closed everything, switched, tested and opened again. Two hours were announced for 2 July 2022. After seven rehearsals with the way back, and one more, it took 93 minutes. [[16]](#r16)[[17]](#r17)

**What it brought.** PostgreSQL has to clean up old versions of rows all the time, which is called vacuuming. How much of its capacity for this was used, the report calls saturation: close to 80 % on average and up to 100 % before the split, and about 15 % in both databases after it. The processor of the main server had room again, and about 9.2 of 22 TiB could be freed there. [[17]](#r17)

What they cut was the database. The program stayed one program that talks to two of them. That's worth remembering when somebody says that the next step has to be microservices.

In the workshop: they needed a year to find everybody who fetched screws from the other side, and one and a half hours to carry the benches.

Sources: [[13]](#r13)[[14]](#r14)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[19]](#r19)

# Build your own
You need Python 3.9 or later, and nothing else for steps 1 to 4. Open a terminal, the window in which you type commands, go into the folder with the files (`cd build`), and type what stands behind the `$`. The files are in [build](./build/). Keep them in one folder and with these names, because each step takes functions from the ones before it.

<a id="by-23"></a>
## `BY-23` From Paper to a Cut in Four Steps
<!-- Build Your Own | About 140 lines | A program that reads a history and proposes where to cut -->
**Step 1: the paper on the wall.** The marks of the week, two plans, and one function that counts what crosses.

```python
# Step 1: the paper on the wall. Who walked to whose bench in one week?  Run: python3 step1.py
WALKS = [("saw", "train paint", 30), ("train paint", "wheels", 90),             # 30 trains, 4 moves each
         ("carving", "face paint", 20), ("face paint", "strings", 20), ("strings", "sewing", 40),    # 20 puppets
         ("train paint", "paint store", 10), ("face paint", "paint store", 10),
         ("strings", "wheels", 15)]                                             # the screws stand at the wheels

HANNE = {"train paint", "face paint", "sewing", "paint store"}                  # by craft: these move across
ABDOU = {"carving", "face paint", "strings", "sewing"}                          # by toy: the puppets move across

def crossing(walks, moved):
    return sum(n for a, b, n in walks if (a in moved) != (b in moved))

if __name__ == "__main__":
    total = sum(n for _, _, n in WALKS)
    for name, moved in (("Hanne, by craft", HANNE), ("Abdou, by toy  ", ABDOU)):
        n = crossing(WALKS, moved)
        print(f"{name}: {n:3} of {total} walks cross the street, {n * 6 / 60:4.1f} hours a week")
```

```
$ python3 step1.py
Hanne, by craft: 200 of 235 walks cross the street, 20.0 hours a week
Abdou, by toy  :  25 of 235 walks cross the street,  2.5 hours a week
```

The function asks one thing of each line: is one end in the new house and the other end in the old one?

**Step 2: try every cut.** Nobody has to have a plan any more.

```python
# Step 2: don't ask Hanne or Abdou, try every cut.  Run: python3 step2.py
from itertools import combinations
from step1 import WALKS, crossing

def cuts(walks, smallest):
    """Every way to move some benches across, if each house keeps at least `smallest` of them. Best first."""
    benches = sorted({b for a, b, _ in walks} | {a for a, _, _ in walks})
    first, rest = benches[0], benches[1:]                    # the first bench stays, or each cut would come twice
    found = [set(c) for r in range(smallest, len(rest) + 1) for c in combinations(rest, r)
             if len(benches) - r >= smallest]
    return sorted(((crossing(walks, m), sorted(m)) for m in found), key=lambda x: (x[0], x[1]))

def show(title, walks, smallest):
    found = cuts(walks, smallest)
    print(f"{title}: {len(found)} cuts, the best and the worst")
    everything = {b for w in walks for b in w[:2]}
    for n, moved in (found[0], found[-1]):
        moved = min(moved, sorted(everything - set(moved)), key=len)          # which half moves doesn't matter
        print(f"  {n:3} cross if these move: {', '.join(moved)}")

if __name__ == "__main__":
    show("Any cut", WALKS, 1)
    show("At least 3 benches in each house", WALKS, 3)
    second_box = [w for w in WALKS if w != ("strings", "wheels", 15)]
    show("The same with a second box of screws", second_box, 3)
```

```
$ python3 step2.py
Any cut: 127 cuts, the best and the worst
   20 cross if these move: carving
  225 cross if these move: face paint, saw, sewing, wheels
At least 3 benches in each house: 91 cuts, the best and the worst
   25 cross if these move: paint store, saw, train paint, wheels
  225 cross if these move: face paint, saw, sewing, wheels
The same with a second box of screws: 91 cuts, the best and the worst
   10 cross if these move: paint store, saw, train paint, wheels
  220 cross if these move: face paint, sewing, train paint
```

The first answer is the trap: a single bench moves, here the carving. (The paint store alone costs 20 as well.) It's cheap, and the old house is as full as before. With at least three benches in each house, Abdou's plan wins. The list names the benches of the train house, since it doesn't matter for the count which half moves. The second box of screws brings 25 down to 10.

**Step 3: a real history.** Now the lines come from `git log`. New are the reading, the filter for cleaning days, and pairs instead of walks.

```python
# Step 3: a real list. Which parts of a program change together?
# Run: python3 step3.py                     saleor.txt, a real web shop, 2023 to 2025
#      python3 step3.py FOLDER [LEVELS]     your own git repository, cut after that many folder names
import subprocess, sys
from collections import Counter
from itertools import combinations
from pathlib import Path

SHOP = "account attribute checkout discount giftcard order payment product shipping warehouse".split()

def changes(lines, module):
    """The output of git log becomes one set of modules per change."""
    found = []
    for line in lines:
        if line.startswith("@"):
            found.append(set())
        elif line.strip() and (m := module(line.strip())):
            found[-1].add(m)
    return [c for c in found if c]

def shop_module(path):                       # graphql/order and order are both "order"
    return path.split("/")[-1] if path.split("/")[-1] in SHOP else None

def saleor(module=shop_module):
    return changes((Path(__file__).parent / "saleor.txt").read_text().splitlines(), module)

def from_git(folder, levels):
    log = subprocess.run(["git", "-C", folder, "log", "--no-merges", "--no-renames", "--name-only", "--format=@%h %cs"],
                         capture_output=True, text=True, check=True).stdout
    return changes(log.splitlines(), lambda p: "/".join(p.split("/")[:-1][:levels]) or "(top)")

def pairs(found):
    alone, both = Counter(), Counter()
    for c in found:
        alone.update(c)
        both.update(combinations(sorted(c), 2))
    return alone, both

def quiet(found, most=5):                    # a change that touches more modules than this is a cleaning day
    return [c for c in found if len(c) <= most]

if __name__ == "__main__":
    found = from_git(sys.argv[1], int((sys.argv[2:] or ["1"])[0])) if sys.argv[1:] else saleor()
    kept = quiet(found)
    alone, both = pairs(kept)
    _, raw = pairs(found)
    print(f"{len(found)} changes, {len(found) - len(kept)} of them touch more than 5 modules and are left out")
    print(f"{sum(len(c) == 1 for c in kept)} of the {len(kept)} others stay inside one module\n")
    print("pair                      all  left  share of the smaller one's changes")
    for (a, b), n in sorted(both.items(), key=lambda x: (-x[1], x[0]))[:8]:
        print(f"{a + ' + ' + b:24} {raw[a, b]:4} {n:5}  {n / min(alone[a], alone[b]):5.0%}")
    if not sys.argv[1:]:
        print(f"weakest of the 45 pairs    all {min(raw.values())}, left {min(both[p] for p in raw)}")
```

```
$ python3 step3.py
1031 changes, 55 of them touch more than 5 modules and are left out
683 of the 976 others stay inside one module

pair                      all  left  share of the smaller one's changes
checkout + order          153   104    38%
order + payment            94    49    28%
checkout + payment         90    46    26%
discount + order           92    46    38%
attribute + product        79    45    41%
checkout + discount        84    39    32%
discount + product         86    39    32%
order + product            89    37    16%
weakest of the 45 pairs    all 27, left 0
```

The column `all` includes the cleaning days, `left` doesn't. `checkout + order` loses a third of its 153 common changes, and still stands at the top. The percentage is measured on the smaller of the two, because a rarely changed module can be completely tied to a busy one without the busy one noticing. With a folder of your own behind the command, the same program reads your project: `python3 step3.py ~/my-project 2`. For that, git has to be installed.

**Step 4: propose a cut.** The program joins the two services that save the most crossings, until one is left. Then it holds some cuts that people would draw against the same changes.

```python
# Step 4: join what changes together, and hold the result against other cuts.  Run: python3 step4.py
from step3 import SHOP, quiet, saleor

def crossing(found, services):
    """How many changes need more than one service?"""
    home = {m: i for i, s in enumerate(services) for m in s}
    return sum(len({home[m] for m in c}) > 1 for c in found)

def join(found, modules):
    """Start with a service per module. Join the two that save the most crossings, again and again."""
    services = [frozenset([m]) for m in modules]
    yield services
    while len(services) > 1:
        tries = [[s for s in services if s not in (a, b)] + [a | b]
                 for i, a in enumerate(services) for b in services[i + 1:]]
        services = min(tries, key=lambda t: (crossing(found, t), sorted(map(sorted, t))))
        yield services

CUTS = {"catalog | the rest": [{"product", "attribute"}],
        "catalog | delivery | the rest": [{"product", "attribute"}, {"warehouse", "shipping"}],
        "checkout | order | the rest": [{"checkout"}, {"order"}],
        "a service per module": [{m} for m in SHOP]}

def layer(path):                             # the same changes by kind of work: the door here, rules and tables there
    name = path.split("/")[-1]
    return ("door/" if path.startswith("graphql/") else "rules/") + name if name in SHOP else None

if __name__ == "__main__":
    kept = quiet(saleor())
    print(f"{len(kept)} changes\nservices  crossing  share  largest service has")
    for services in join(kept, SHOP):
        n, big = crossing(kept, services), max(services, key=len)
        print(f"{len(services):8} {n:9} {n / len(kept):6.1%}  {len(big):2} modules")
        if len(services) == 5:
            five = services
    print("\nThe five:", " | ".join(" + ".join(sorted(s)) for s in sorted(five, key=len, reverse=True)))
    print("\ncut                             services  crossing  share")
    for name, parts in CUTS.items():
        rest = set(SHOP) - set().union(*parts)
        services = parts + ([rest] if rest else [])
        n = crossing(kept, services)
        print(f"{name:31} {len(services):8} {n:9} {n / len(kept):6.1%}")
    split = [c for c in saleor(layer) if len({m.split('/')[1] for m in c}) <= 5]
    assert len(split) == len(kept)           # both cuts are held against the same changes
    n = sum(len({m.split("/")[0] for m in c}) > 1 for c in split)
    print(f"{'by layers: door | rules':31} {2:8} {n:9} {n / len(split):6.1%}")
```

```
$ python3 step4.py
976 changes
services  crossing  share  largest service has
      10       293  30.0%   1 modules
       9       258  26.4%   2 modules
       8       227  23.3%   2 modules
       7       175  17.9%   3 modules
       6       141  14.4%   4 modules
       5        89   9.1%   6 modules
       4        53   5.4%   7 modules
       3        28   2.9%   8 modules
       2        11   1.1%   9 modules
       1         0   0.0%  10 modules

The five: attribute + checkout + discount + order + payment + product | account | giftcard | shipping | warehouse

cut                             services  crossing  share
catalog | the rest                     2        90   9.2%
catalog | delivery | the rest          3       113  11.6%
checkout | order | the rest            3       212  21.7%
a service per module                  10       293  30.0%
by layers: door | rules                2       330  33.8%
```

Read the first table from the bottom up. The step from 1 service to 2 looks nearly free, and it is, because it only splits off a crumb. The size of the largest service tells you so.

<a id="by-24"></a>
## `BY-24` Break It
<!-- Build Your Own |  | How one shared library ties ten services together -->
Ten services by subject, 30 % crossing changes. Now add what every company adds: a library with useful things that all services share. In Saleor that's the folder `core`. This program takes its real changes into the count:

```python
# Break it: ten services and one shared library, taken from the same history.  Run: python3 shared.py
from step3 import SHOP, changes, quiet, saleor

def module(path):
    name = path.split("/")[-1]               # core and graphql/core: what everybody uses
    return name if name in SHOP + ["core"] else None

kept = [c for c in saleor(module) if len(c - {"core"}) <= 5]
library = [c for c in kept if "core" in c]
free = sum(len(c - {"core"}) > 1 for c in kept)
locked = sum(len(c - {"core"}) > 1 or "core" in c for c in kept)
print(f"{len(kept)} changes, {len(library)} of them touch the shared library")
print(f"every service takes a new library when it likes:  {free:4} changes need several services, {free / len(kept):.1%}")
print(f"all ten take it at the same moment:               {locked:4} changes need several services, {locked / len(kept):.1%}")
print(f"releases caused by the library alone, all at once: {len(library)} x {len(SHOP)} = {len(library) * len(SHOP):,}")
```

```
$ python3 shared.py
1120 changes, 308 of them touch the shared library
every service takes a new library when it likes:   293 changes need several services, 26.2%
all ten take it at the same moment:                512 changes need several services, 45.7%
releases caused by the library alone, all at once: 308 x 10 = 3,080
```

If every service takes the new version of the library when it likes, nothing gets worse. If all ten have to take it at the same moment, for example because it describes a message that they send each other, then nearly half of all changes need several services. The library alone causes 3,080 releases in three years. The cut is the same as before, and the services are tied together under the table.

So a shared library may hold what each service could also write itself: dates, logs, a retry. It shouldn't hold what two services have to agree on. And even then a day will come on which all ten need the new version within hours, because there's a security hole in it.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four questions with programs as answers -->
The answers are parts of one file, [answers.py](./build/answers.py). It takes the functions of the four steps:

```python
"""Answers to the exercises. Run: python3 answers.py 1   or 2, 3, 4"""
import sys
from pathlib import Path
from step1 import ABDOU, WALKS, crossing as walks_across
from step2 import cuts
from step3 import SHOP, changes, quiet, saleor, shop_module
from step4 import crossing
```

And it ends with this line, which starts the answer whose number you give:

```python
{"1": one, "2": two, "3": three, "4": four}[sys.argv[1]]()
```

**1. (easy) Music boxes.** The workshop gets a third product, 25 music boxes a week. Each goes from the saw to the face paint and back to the saw. Is Abdou's cut still the best one?

<details><summary>Answer</summary>

```python
def one():                                   # 25 music boxes a week: saw, face paint, saw, and into the box
    walks = WALKS + [("saw", "face paint", 50)]
    print("Abdou's cut now:", walks_across(walks, ABDOU), "of", sum(n for _, _, n in walks))
    for n, moved in cuts(walks, 3)[:2]:
        print(f"{n:3} cross if these move: {', '.join(moved)}")
```

```
$ python3 answers.py 1
Abdou's cut now: 75 of 285
 55 cross if these move: face paint, paint store, saw, train paint, wheels
 55 cross if these move: paint store, sewing, strings
```

No. 50 new walks cross the street, 75 in all. There are two better cuts with 55. The first moves the face paint into the train house. The second puts the paint store, the sewing and the strings together, and that's no workshop that anybody would want: the counting is blind to what things mean. There's a third answer that no program proposes: a second table for face paint in the train house, and the music boxes never cross.

</details>

**2. (medium) A cut that a person would draw.** Put Saleor's modules into three services: `product` and `attribute` as the catalog, `checkout`, `order`, `payment` and `discount` as sales, and the four others together. How good is it, and which service has the most trouble?

<details><summary>Answer</summary>

```python
def two():                                   # three services: catalog, sales, and the rest
    found = quiet(saleor())
    mine = [{"product", "attribute"}, {"checkout", "order", "payment", "discount"}]
    mine.append(set(SHOP) - mine[0] - mine[1])
    n = crossing(found, mine)
    print(f"{n} of {len(found)} changes cross = {n / len(found):.1%}")
    for s in mine:
        touch = [c for c in found if c & s]
        print(f"{' + '.join(sorted(s)):40} {len(touch):4} changes, {sum(not c <= s for c in touch) / len(touch):4.0%} of them cross")
```

```
$ python3 answers.py 2
137 of 976 changes cross = 14.0%
attribute + product                       300 changes,  30% of them cross
checkout + discount + order + payment     652 changes,  19% of them cross
account + giftcard + shipping + warehouse  188 changes,  45% of them cross
```

14.0 %, against 2.9 % for the best three. But the best three are one giant and two crumbs, and these three could each belong to a team. That's the price of a useful size. The third service has the most trouble, since nearly half of its changes cross. "The others" isn't a capability.

</details>

**3. (medium) Forty numbers.** A list shows 40 products, each with its stock from another service. Compare a call per product, one call for all, and a copy: how long, and how many lists have a hole?

<details><summary>Answer</summary>

```python
def three():                                 # a list of 40 products, and each shows how many are left
    for name, calls in (("one call per product", 40), ("one call with 40 numbers", 1), ("a copy in the catalog", 0)):
        print(f"{name:25} {calls * 0.5:5.1f} ms  {1 - 0.999 ** calls:6.2%} of the lists miss at least one number")
```

```
$ python3 answers.py 3
one call per product       20.0 ms   3.92% of the lists miss at least one number
one call with 40 numbers    0.5 ms   0.10% of the lists miss at least one number
a copy in the catalog       0.0 ms   0.00% of the lists miss at least one number
```

40 × 0.5 ms = 20 ms if the calls go one after the other, and 1 − 0.999⁴⁰ = 3.92 %. All at once they'd take about 0.5 ms, and the 3.92 % would stay. The copy never has a hole, but its numbers can be old, and this table doesn't show that.

</details>

**4. (hard) Does a cut last?** Find the best five services with the changes of 2023 only, and judge them by 2024 and 2025.

<details><summary>Answer</summary>

```python
def divide(items, k):                         # every way to put the items into k groups
    if not items:
        return [[]] if k == 0 else []
    first, rest = items[0], items[1:]
    alone = [[{first}] + p for p in divide(rest, k - 1)] if k else []
    return alone + [p[:i] + [p[i] | {first}] + p[i + 1:] for p in divide(rest, k) for i in range(k)]

def four():                                  # find the cut in 2023, judge it by the two years after
    years, year = {"2023": [], "2024": [], "2025": []}, None
    for line in (Path(__file__).parent / "saleor.txt").read_text().splitlines():
        year = line.split()[1][:4] if line.startswith("@") else year
        years[year].append(line)
    years = {y: quiet(changes(text, shop_module)) for y, text in years.items()}
    ways = divide(SHOP, 5)
    assert len(ways) == 42_525
    best = {y: min(ways, key=lambda s: crossing([c for c in found if len(c) > 1], s)) for y, found in years.items()}
    for y in ("2023", "2025"):
        print(f"best in {y}:", " | ".join(" + ".join(sorted(s)) for s in sorted(best[y], key=lambda s: (-len(s), min(s)))))
    for y, found in years.items():
        old, new = (crossing(found, best[x]) / len(found) for x in ("2023", y))
        print(f"{y}: {len(found)} changes, this cut {old:5.1%}, the best cut for this year {new:5.1%}")
```

```
$ python3 answers.py 4
best in 2023: account + checkout + discount + order + payment + product | attribute | giftcard | shipping | warehouse
best in 2025: attribute + checkout + discount + order + payment + product | account | giftcard | shipping | warehouse
2023: 379 changes, this cut  8.4%, the best cut for this year  8.4%
2024: 315 changes, this cut  9.5%, the best cut for this year  7.9%
2025: 282 changes, this cut 13.8%, the best cut for this year  8.2%
```

It gets worse each year, from 8.4 to 13.8 %, while the best cut for 2025 has 8.2 %. The first two lines show what moved: in 2023, `attribute` stood alone, and by 2025 it had moved in with `product`. (The program tries all 42,525 ways for each year and takes some seconds.) That's the case for cutting late and little. Each border is a bet on the changes to come, and with every year you know more about them.

</details>

More programs next to this page: `python3 order.py` (one order, two cuts), `python3 mare.py` (the six candidates), `python3 cuts.py` (all 115,975 ways), `python3 split.py` (the table that moves), `python3 cancel.py` (the click on "Cancel"), `python3 payload.py` (inside a commit) and `python3 build/istio.py`.

# Reference
What to look up when somebody draws a cut on a whiteboard.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference |  | Eight sentences that cost companies years -->
| What people say | What's true |
|---|---|
| "We cut into front end, logic and data. That's clean." | It's clean by craft, and features run across it. In Saleor 34 % of the changes touched both layers, about as many as crossed between ten services by subject |
| "Each noun in our database gets a service." | A noun can't do anything. Cut by what the company does, and the nouns are shared out by themselves |
| "The network makes it slow." | Four crossings cost 2 ms in our example. What hurts are the failures between them, and the changes that need two teams |
| "Few crossings, so it's a good service." | It's a good *module*. 93 % of the changes to three of Istio's services touched only one of them, and they still became one program |
| "Small services are safer. We can join them later." | Later they have two databases, and callers everywhere. Cutting a big one later is the easier direction |
| "Two services never may hold the same data." | A copy with one owner is often the cheapest cure. What must not exist twice is the *decision* |
| "First the new services, then we'll sort out the database." | The shared table is the coupling. As long as both write into it, there's one service with two programs |
| "We'll design all borders now and cut once." | A cut that fitted 2023 had 8.4 % crossings then, and 13.8 % two years later. Cut one part, learn, look again |

<a id="rf-27"></a>
## `RF-27` Formulas & Glossary
<!-- Reference |  | Everything to look up in one place -->
| To compute | Formula | Here |
|---|---|---|
| Crossing share of a candidate | crossing changes / all changes that touch it | 100 / 455 = 22 % |
| Crossing share of a whole cut | crossing changes / all changes | 330 / 976 = 33.8 % for two layers in Saleor |
| Time of n crossings, one after the other | n × time of a call | 4 × 0.5 ms = 2 ms |
| Chance that all answer | pⁿ, if the failures are independent | 0.999⁴ = 99.60 % |
| Changed halfway, then stopped | pᵏ × (1 − p), after k good crossings | 0.999³ × 0.001 = 0.0997 % |
| Ways to cut n modules in two | 2ⁿ⁻¹ − 1 | 127 for 8 |
| Busy share of a pipeline | changes per hour × mean time | 36.5 × 0.6 h / 40 h = 55 % |
| Waiting time in front of it | rate × mean of the squared times / (2 × (1 − busy share)) | 0.0152 × 1,980 / (2 × 0.452) = 33 min |

In the last line, 1,980 is 0.95 × 30² + 0.05 × 150², in square minutes, and 0.0152 is 36.5 changes in 2,400 minutes. The formula holds for changes that arrive at random and are released one by one, in the order of their arrival.

| Term | Meaning |
|---|---|
| **Business capability** | something that a company does for somebody, no matter how |
| **Change coupling** | two parts are often changed in the same commit. Also called logical or evolutionary coupling, a research subject since at least 1998 [[18]](#r18) |
| **Commit** | in git, one change with author, time and reason. In a database, the moment from which a transaction counts |
| **Expand and contract** | first understand old and new, then switch, then forget the old. Also called parallel change |
| **Foreign key** | the database refuses a row whose partner doesn't exist |
| **Information hiding** | a module keeps a decision to itself, so that nobody else depends on it. Parnas's word for the second cut |
| **Invariant** | a rule that holds at every moment |
| **Loose foreign key** | GitLab's replacement: the partner is cleaned up a little later by a job |
| **Nanoservice** | a service that's too small to do anything alone |
| **Seam** | a line along which few calls and few changes cross |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Danilo Sato on Martin Fowler's site, "Parallel Change" [link](https://martinfowler.com/bliki/ParallelChange.html) | `read` |
| <a id="r2"></a>2 | Chris Richardson, "Pattern: Decompose by business capability" [link](https://microservices.io/patterns/decomposition/decompose-by-business-capability.html) | `read` |
| <a id="r3"></a>3 | Martin Fowler, "Monolith First", 3 June 2015 [link](https://martinfowler.com/bliki/MonolithFirst.html) | `read` |
| <a id="r4"></a>4 | Zhamak Dehghani, "How to break a Monolith into Microservices" [link](https://martinfowler.com/articles/break-monolith-into-microservices.html) | `read` |
| <a id="r5"></a>5 | Scott Chacon, Ben Straub, "Pro Git", 2nd edition, chapter "Git Objects" [link](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects) | `read` |
| <a id="r6"></a>6 | Git documentation, `git log` [link](https://git-scm.com/docs/git-log) | `read` |
| <a id="r7"></a>7 | Saleor, source code and history up to 22 December 2026 [link](https://github.com/saleor/saleor/tree/30e96205b5ec2045a8f298aea62f831a296eecfe) | `read` |
| <a id="r8"></a>8 | Zimmermann, Weißgerber, Diehl, Zeller, "Mining Version Histories to Guide Software Changes", ICSE 2004 [link](https://thomas-zimmermann.com/publications/files/zimmermann-icse-2004.pdf) | `read` |
| <a id="r9"></a>9 | David L. Parnas, "On the Criteria to be Used in Decomposing Systems into Modules", Carnegie Mellon University, August 1971. The better known version appeared in Communications of the ACM in December 1972 [link](https://prl.khoury.northeastern.edu/img/p-tr-1971.pdf) | `read` |
| <a id="r10"></a>10 | Craig Box, "Introducing istiod: simplifying the control plane", 19 March 2020 [link](https://istio.io/latest/blog/2020/istiod/) | `read` |
| <a id="r11"></a>11 | Istio, history of the branch `release-1.5`, changes of 2019 [link](https://github.com/istio/istio/tree/25bea56c0eb0df70eb79e4481a40f790ea32377d) | `read` |
| <a id="r12"></a>12 | "Announcing Istio 1.5" [link](https://istio.io/latest/news/releases/1.5.x/announcing-1.5/) | `read` |
| <a id="r13"></a>13 | Dylan Griffith, "Decomposing the GitLab backend database, Part 1: Designing and planning", 4 August 2022 [link](https://about.gitlab.com/blog/path-to-decomposing-gitlab-database-part1/) | `read` |
| <a id="r14"></a>14 | GitLab documentation, "Multiple Databases", opened in December 2026 [link](https://docs.gitlab.com/development/database/multiple_databases/) | `read` |
| <a id="r15"></a>15 | GitLab documentation, "Loose foreign keys", opened in December 2026 [link](https://docs.gitlab.com/development/database/loose_foreign_keys/) | `read` |
| <a id="r16"></a>16 | GitLab, "We are splitting our database into Main and CI", 2 June 2022 [link](https://about.gitlab.com/blog/splitting-database-into-main-and-ci/) | `read` |
| <a id="r17"></a>17 | Dylan Griffith, "Decomposing the GitLab backend database, Part 2: Final migration and results", 4 August 2022 [link](https://about.gitlab.com/blog/path-to-decomposing-gitlab-database-part2/) | `read` |
| <a id="r18"></a>18 | Harald Gall, Karin Hajek, Mehdi Jazayeri, "Detection of Logical Coupling Based on Product Release History", International Conference on Software Maintenance, 1998 | `lit` |
| <a id="r19"></a>19 | GitLab documentation, "CI mirrored tables", opened in December 2026 [link](https://docs.gitlab.com/development/database/ci_mirrored_tables/) | `read` |
| <a id="r20"></a>20 | PostgreSQL 17 documentation, "Explicit Locking", section "Row-Level Locks" [link](https://www.postgresql.org/docs/17/explicit-locking.html) | `read` |
| <a id="r21"></a>21 | Wikipedia, "Magnetic-core memory" [link](https://en.wikipedia.org/wiki/Magnetic-core_memory) | `read` |
