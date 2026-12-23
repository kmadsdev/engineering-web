<!-- AD-07.27 | deep | L -->
# Microservices
`AD-07.27` [System Design](../../README.md) › Architecture Styles › Distributed Styles · about 84 minutes

One big program is cut into many small ones, so that many teams can work without waiting for each other. Each small program has its own data and its own owners, and they talk to each other over a network. After this page you can say what a company buys with that, what it pays for it every week, what happens to an order when one of the programs falls silent, and when a company should leave it alone.

**Needs**: [Modular Monolith](../../single-deployment-styles/modular-monolith/README.md), [Fallacies of Distributed Computing](../../../distributed-systems/fundamental-limits/fallacies-of-distributed-computing/README.md). **Leads to**: [Service Decomposition](../../microservice-patterns/service-decomposition/README.md), [Database per Service](../../microservice-patterns/database-per-service/README.md), [Distributed Monolith](../../microservice-patterns/distributed-monolith/README.md), [Cell-Based Architecture](../cell-based-architecture/README.md), [Platform as a Product](../../../devops-platform/internal-platforms/platform-as-a-product/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Kitchen, Forty Cooks</a></td><td>Why more cooks make a kitchen slower</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Food Hall with Twelve Stands</a></td><td>What each stand gets for itself, and what that makes possible</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Soup, Noodles, Cake</a></td><td>What a simple order becomes when three kitchens have to agree</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Slip Number & Money Back</a></td><td>How the runner gets out of the silence without cooking twice</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">Tuesday of the New Trays</a></td><td>What the hall costs, and how twelve stands become one kitchen again</td></tr>
    <tr><td nowrap><code>ID-06</code></td><td><a href="#id-06">From Food Hall to Web Shop</a></td><td>The same three stands as programs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 22 minutes</td></tr>
    <!-- Services -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Services</h3>
    <h8>A program, its data, its people</h8></td>
    <td nowrap><code>SV-07</code></td><td><a href="#sv-07">Service & Owner</a></td><td>Which four things have to move together</td></tr>
    <tr><td nowrap><code>SV-08</code></td><td><a href="#sv-08">Independent Deployment</a></td><td>The one property that everything else serves</td></tr>
    <tr><td nowrap><code>SV-09</code></td><td><a href="#sv-09">Database of Its Own</a></td><td>Why the fridge is locked, and what the lock takes away</td></tr>
    <tr><td nowrap><code>SV-10</code></td><td><a href="#sv-10">Call, Note, or Copy</a></td><td>Three ways to get something from another service</td></tr>
    <!-- Gains -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Gains</h3>
    <h8>What the money buys</h8></td>
    <td nowrap><code>GA-11</code></td><td><a href="#ga-11">Shared Pipeline</a></td><td>How long a finished change waits for the changes of others</td></tr>
    <tr><td nowrap><code>GA-12</code></td><td><a href="#ga-12">Independent Scaling</a></td><td>Why only the ice stand gets a second machine</td></tr>
    <tr><td nowrap><code>GA-13</code></td><td><a href="#ga-13">Fault Isolation</a></td><td>What still works when the pan burns at the pizza stand</td></tr>
    <!-- Costs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Costs</h3>
    <h8>What the hall costs</h8></td>
    <td nowrap><code>CO-14</code></td><td><a href="#co-14">Invoice for 1, 4 & 12 Services</a></td><td>What exists once, once per service, and once per pair</td></tr>
    <tr><td nowrap><code>CO-15</code></td><td><a href="#co-15">Questions across Databases</a></td><td>How "sales by category" becomes a project</td></tr>
    <!-- Decisions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Decisions</h3>
    <h8>Which one, and when</h8></td>
    <td nowrap><code>DE-16</code></td><td><a href="#de-16">One Program, Modules, or Services</a></td><td>Which of three ways fits a company of your size</td></tr>
    <tr><td nowrap><code>DE-17</code></td><td><a href="#de-17">Adoption Signals & First Cut</a></td><td>What to measure before you cut, and where to begin</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 34 minutes</td></tr>
    <!-- Network Boundary -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Network Boundary</h3>
    <h8>What the walk is made of</h8></td>
    <td nowrap><code>NB-18</code></td><td><a href="#nb-18">One Question, Twice</a></td><td>What really travels in a function call and in a network call</td></tr>
    <tr><td nowrap><code>NB-19</code></td><td><a href="#nb-19">Cost of a Call</a></td><td>From 2 ns to half a millisecond, step by step</td></tr>
    <tr><td nowrap><code>NB-20</code></td><td><a href="#nb-20">Chain Availability</a></td><td>What seven good services make together</td></tr>
    <!-- One Order -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>One Order</h3>
    <h8>Order 8001, and a silence</h8></td>
    <td nowrap><code>OR-21</code></td><td><a href="#or-21">Lost Answer in Slow Motion</a></td><td>What every service does while checkout waits</td></tr>
    <tr><td nowrap><code>OR-22</code></td><td><a href="#or-22">Unknown Outcome</a></td><td>Who knows what after 850 ms of silence</td></tr>
    <tr><td nowrap><code>OR-23</code></td><td><a href="#or-23">Taking Back & Notes for Later</a></td><td>How several databases come to an end without one commit</td></tr>
    <!-- Operation -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Operation</h3>
    <h8>Running twelve programs</h8></td>
    <td nowrap><code>OP-24</code></td><td><a href="#op-24">Trace of One Order</a></td><td>How the night shift finds the silent service among twelve</td></tr>
    <tr><td nowrap><code>OP-25</code></td><td><a href="#op-25">Version Skew</a></td><td>Two versions alive at once, at every release</td></tr>
    <tr><td nowrap><code>OP-26</code></td><td><a href="#op-26">Contract Checks</a></td><td>How checkout notices before the release that it would break stock</td></tr>
    <tr><td nowrap><code>OP-27</code></td><td><a href="#op-27">Conway's Law</a></td><td>Why the diagram of the services looks like the chart of the teams</td></tr>
    <tr><td nowrap><code>OP-28</code></td><td><a href="#op-28">Lockstep Releases</a></td><td>How to measure that twelve services have become one again</td></tr>
    <tr><td nowrap><code>OP-29</code></td><td><a href="#op-29">Service Retirement</a></td><td>What happens to a stand that nobody runs any more</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Four companies and their own words</h8></td>
    <td nowrap><code>RC-30</code></td><td><a href="#rc-30">Segment, 2018</a></td><td>How 140 services brought three engineers to a standstill</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Uber, 2020</a></td><td>What 2,200 services do to a simple feature</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Prime Video's Monitoring, 2023</a></td><td>What "Amazon Dumps Microservices" was really about</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">Airbnb, 2018</a></td><td>A company for which the trade was good, with its numbers</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 13 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>One order, two worlds</h8></td>
    <td nowrap><code>BY-34</code></td><td><a href="#by-34">From Kitchen to Hall</a></td><td>Four steps from three functions to services that survive a silence</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Break It</a></td><td>Three failures that one kitchen doesn't know</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Measure It</a></td><td>Kitchen against hall, in microseconds</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Exercises</a></td><td>Four questions, from pencil and paper to two databases</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-38</code></td><td><a href="#rf-38">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Formulas & Glossary</a></td><td>The sums of the page with one worked example each</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A restaurant that has grown too big for its kitchen. No computer needed.

<a id="id-01"></a>
## `ID-01` One Kitchen, Forty Cooks
<!-- The Idea | A scene | Why more cooks make a kitchen slower -->
Greta's restaurant began with eight cooks, one stove, one fridge and one menu. Whoever needed an onion reached over. Whoever had an idea said it out loud, and everybody heard it. It was a wonderful kitchen.

Now she has forty cooks. It's still one kitchen.

![Forty cooks crowd around one stove and one fridge. One can't get to the onions, one asks who burned something, one has to wait until Monday for a new cake. The menu on the wall is printed on Mondays](./figures/kitchen.svg)
*Figure 1: Nobody here is slow or lazy. They're in each other's way.*

- **They wait for the menu.** It's one sheet for the whole restaurant, printed on Mondays. If one new dish has a mistake, all the sheets are thrown away and printed again. So the new cake waits for a soup that it has nothing to do with.
- **They share the fridge.** Somebody moves the butter to another shelf, and three others can't find it any more.
- **They share the smoke.** One burnt pan, and all forty stand in the street.

More cooks don't help. The forty-first makes the crowd bigger.

<a id="id-02"></a>
## `ID-02` Food Hall with Twelve Stands
<!-- The Idea |  | What each stand gets for itself, and what that makes possible -->
Greta closes the restaurant and rents a food hall.

![A wide, bright hall with a glass roof, a tiled floor and many tables. Along the walls lie the lit counters of several food stands](./figures/food-court.jpg)
*Figure 2: One hall, one floor, one roof, and behind each counter a kitchen of its own. Greta's hall is invented, this one is in the Salmon Run Mall in Watertown, New York. Photo: Lallint, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Food_court_in_the_Salmon_Run_Mall.jpg). Scaled down.*

She opens twelve stands. Six crews of six or seven cooks run them, two stands each. A stand has its own stove, its own fridge, its own menu and its own opening hours. And it has a crew that is responsible for all of that, also when something breaks at night.

![Three of the twelve stands: soup with Olga, noodles with Tariq, cake with Cleo. Each has its own fridge, its own pot, its own menu and other opening hours. Rosa stands at the counter, and Kofi carries slip 8001 with soup, noodles and cake](./figures/hall.svg)
*Figure 3: No stand opens the fridge of another one. Whoever wants something asks at the front.*

On a Tuesday at three, Tariq changes the noodle menu. He asks nobody, and the other eleven stands don't notice. When the pan burns at the pizza stand, one stand closes and eleven go on cooking. And when half the town wants ice cream in July, only the ice stand gets a second machine.

That's what Greta wanted. Look at what it was that slowed her down: not the cooking, but forty people who had to agree. A food hall is a cure for *that*.

<a id="id-03"></a>
## `ID-03` Soup, Noodles, Cake
<!-- The Idea |  | What a simple order becomes when three kitchens have to agree -->
The Lindholm family doesn't care about stands. They want soup and noodles together, now, and a cake for afterwards. So Greta has a counter in the middle. Rosa takes the order there, writes slip 8001, and Kofi runs.

In the old kitchen this was one shout across the stove. Now it's a walk from stand to stand.

![Four pictures. At 12:00 the family orders and Rosa writes slip 8001. At 12:02 Olga gives Kofi a soup and crosses out a portion. At 12:12 Kofi stands with the cold soup in front of Tariq's closed curtain and gets no answer. Behind the curtain the noodles have stood ready since 12:08, but Tariq's call was lost in the noise](./figures/family.svg)
*Figure 4: Every stand did its work. The order is stuck all the same, and Kofi can't see why.*

Look at 12:12 through the eyes of each of them:

- **Olga** has given away a soup. For her, the order is done.
- **Tariq** has cooked. He's done too, and he wonders why nobody comes.
- **Cleo** at the cake stand has never heard of slip 8001.
- **Kofi** knows about the soup. About the noodles he knows *nothing*: perhaps they're cooking, perhaps they're ready, perhaps Tariq never heard him.
- **The family** is hungry.

In one kitchen, this moment didn't exist. Either the noodles were on the plate or they weren't, and everybody could see it. The silence behind the curtain is new, and it comes with the walk.

<a id="id-04"></a>
## `ID-04` Slip Number & Money Back
<!-- The Idea |  | How the runner gets out of the silence without cooking twice -->
What should Kofi do? He may not simply order noodles again: then Tariq cooks a second portion, and the family pays twice. He may not give up either: perhaps the noodles stand there, ready and charged.

![Three pictures. With the number, Kofi asks for 8001 once more, and Tariq hands him the noodles that he has already cooked. Without a number, Tariq cooks a second portion. If noodles are sold out, Rosa gives the family the money for the soup back](./figures/slip.svg)
*Figure 5: The number on the slip turns "again, please" into a harmless question.*

- **Ask again, with the number.** At 12:14 Kofi is back: "8001, once more?" Tariq keeps a list of the numbers that he has cooked. He finds 8001, cooks nothing, and hands over what's there.
- **Give back what can't be used.** If Tariq says "sold out", the family doesn't want the soup alone. Soup doesn't go back into the pot, so Rosa does the next best thing: she gives the money for it back.
- **Leave a note for what can wait.** The cake is for afterwards, so nobody has to stand there until it's cut. Kofi pins a note with 8001 to Cleo's board. If she's in the storeroom, the note waits for her.

![Two pictures. At 12:15 Kofi pins a note, 8001 cake, to the board of the empty cake stand and goes on. At 12:25 Cleo has read it and brings the cake to the family](./figures/note.svg)
*Figure 6: The third way out of the silence is not to ask at all.*

At 12:15 the noodles are on the table, and at 12:25 the cake. The soup was cold, though. That part of the price nobody gives back.

<a id="id-05"></a>
## `ID-05` Tuesday of the New Trays
<!-- The Idea |  | What the hall costs, and how twelve stands become one kitchen again -->
The hall needs things that no kitchen ever needed: a plan for electricity, one for fire, a map at the door, somebody for lost children. Three of the forty now look after the hall and don't cook. And every stand has half a day of its own paperwork a week. Together that's the work of about four people out of forty. If the eight cooks from the beginning had moved into twelve stands, it would have been *more than half of them*.

Then comes the Tuesday of the new trays. They're two fingers wider than the old ones, and they don't fit into any of the old shelves. A stand with new trays can't take back old ones. So all twelve have to change on the same day.

![Twelve stands on a Tuesday, from soup to ice. All of them carry a sign that says closed](./figures/trays.svg)
*Figure 7: Twelve kitchens that must all change on the same day are one kitchen, with corridors.*

This is the worst of both worlds. Greta pays for the walks, for the slips and for the hall, and she still waits for everybody. What would have helped is dull: for a month, shelves that take both kinds of tray.

![Three pictures. The old shelf: the new, wide tray doesn't fit between its posts. For a month: a wider shelf has long rails for an old tray and short rails for a new one. After that: there are only wide trays, and the long rails are gone](./figures/shelves.svg)
*Figure 8: With the shelf in the middle, every stand can change on a day of its own.*

<a id="id-06"></a>
## `ID-06` From Food Hall to Web Shop
<!-- The Idea |  | The same three stands as programs -->
A big web shop can be built like Greta's old kitchen: one program that does everything. Or like the hall. Then one small program takes the orders, one knows what's on the shelves, one takes the money, and one sends the parcels. Each writes down its things in a store of its own, and they ask each other questions over cables.

Somebody buys a kettle for 19.90. The program for orders asks for the kettle, then for the money. And there it is again, the silence behind the curtain:

![Three programs with a store each. Orders asks stock for a kettle, and stock says yes and notes 9 kettles left. Orders asks money for 19.90 and gets no answer. Money has noted that 8001 is paid, but its answer got lost. Orders still says 8001 is waiting](./figures/computer.svg)
*Figure 9: Each program is right about what it knows. Only together they're wrong: paid here, waiting there.*

The way out is Kofi's: ask again with the number 8001. And the reason for the hall is Greta's: whoever works on the money program can change it on a Tuesday at three, without asking the others.

| Word | In the scene | In plain words |
|---|---|---|
| **Monolith** | the one big kitchen | one program in which everybody works |
| **Service** | a stand | a small program with one job, and with owners |
| **Database of its own** | the stand's fridge | only this program touches these data, all others ask it |
| **Deploy** | Tariq's new menu on a Tuesday at three | to put a new version of a program to work |
| **Network call** | Kofi's walk to a stand | a question from one program to another one |
| **Unknown outcome** | the silence behind the curtain | no answer, and that doesn't mean "no" |
| **Compensation** | the money back for the soup | a second step that makes up for one that can't be undone |
| **Platform** | the hall's plan and the three who keep it | what all services need and nobody wants to build twelve times |
| **Distributed monolith** | the Tuesday of the trays | many programs that can only change together |

**Where the picture stops being true.** Kofi can look behind the curtain in the end, or ask a neighbor. A program that gets no answer has nothing to look at: a slow stand, a closed stand and a lost answer look the same to it. The walk is longer, too: a question to another program takes a quarter of a million times as long as one *inside* the same program. And a second noodle stand needs a second Tariq, but a program can be started twice in seconds.

**Where you've met it.** On the page of a big shop, the product is there, but where the recommendations should be there's a gap: one stand is closed, and the others go on. An app says "we're checking your payment" and sends the answer by mail later: somebody stands in front of a curtain. And a department in a company that can't change its form before three others have changed theirs knows the Tuesday of the trays.

**In one breath**: many small programs, each with its own data and its own team, let many people change things without waiting for each other. The price is that every question between them becomes a walk that can end in silence, and that somebody has to run the hall. It's a good trade when people wait for each other more than they cook, and a bad one for eight cooks.

How long is the walk in a real shop, what does the hall cost in people, and how do you find out if you need one?

# Level 2: How it works
Greta's hall becomes a web shop called Maré. It's invented, and it's busy: a million orders a day. The slip 8001 is now an order for one kettle. The soup has become the kettle on the shelf, the noodles are the payment, and the cake is the parcel.

These words come up all the time from here on:

- A **server** is a computer, or a program on it, that answers others over a network. A **request** is one question to it. A **call** is a request from one program to another. **HTTP** is the language in which they ask, the same that a browser speaks.
- A **service** is a server program with one job. It usually runs as several equal **copies**, so that one may break.
- An **API** is the list of questions that a service answers, with the form of each. It's also called the service's **contract**.
- A **process** is a program while it runs, with its own piece of memory. If it crashes, everything in it is gone, and other processes don't notice.
- A **database** keeps data in tables on a disk. A **query** is a question to it, and a **`JOIN`** is a query that puts matching rows of two tables together. A **commit** is the moment from which a change counts, also after a crash.
- **ms** is a millisecond, a thousandth of a second. **µs** is a millionth and **ns** a billionth.
- A **repository** is the folder in which a team keeps the source code of a program, with its history. A **library** is code that several programs build in.
- A **pipeline** takes a finished change, builds the program, tests it, and brings it to the customers step by step. Its last part is the **release** or **deploy**.
- **Tracing** follows one request through all services. A **secret** is a password or key that a program needs.
- **On call** is whoever gets woken up if the program fails at night.
- A **key** is a number that travels with a request, such as 8001, so that a repeat is recognized.

![Six teams with two services each, every service with its own database: shop window with web and search, products with catalog and pricing, buying with checkout and loyalty, money with payments and receipt, goods with stock and warehouse, messages with mail and analytics. Order 8001 visits web, checkout, stock, payments, warehouse, receipt and mail, in this order](./figures/parts.svg)
*Figure 10: Maré's food hall. The numbers count the services in the order in which they see order 8001: seven of twelve, until the parcel and the receipt are out.*

The way of order 8001, when all is well:

1. **web** (Rosa's counter) gets the click on "Buy" and asks `checkout`.
2. **checkout** (Kofi) looks at the cart and writes the order into its own database, as "pending".
3. **stock** (Olga) puts one kettle aside, in *its* database, and says yes.
4. **payments** (Tariq) asks the bank, stores that the card was charged, and says yes.
5. **checkout** writes "paid", and in the same commit three notes. The buyer sees "Thank you".
6. **warehouse** (Cleo), **receipt** and **mail** take their notes when they have time. The buyer doesn't wait for them.

Three databases have changed before the "Thank you", and no commit covers all three. Nearly everything that's difficult about microservices is in that sentence.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Company | 40 engineers in 6 teams, 12 services with 12 databases | set |
| Orders | 1,000,000 a day, 46/s on the strongest evening of a week | set |
| One function call | 2 ns | set, measured below: 1.3 ns |
| One call to another service, answer included | 0.5 ms, of which 0.25 ms is the way through the network and back | set |
| Work for an order | `checkout` 20 ms, `stock` 20 ms, `payments` with the bank 160 ms, one commit 5 ms | set, 0.5 ms for the call included |
| Patience with `payments` | 250 ms per attempt, at most 3 attempts and 800 ms in all | set |
| Lost answers of `payments` | 1 in 10,000 calls | set |
| Every service answers | 99.9 % of its requests | set |
| Changes | 10 a week from each team, 60 in all, in 40 working hours | set |
| One release | 30 min. 1 in 20 is bad and blocks the pipeline for 120 min more | set |
| Care | 4 hours a week per service: updates, certificates, alarms, on-call notes | set |
| Platform | the work of 0 people for 1 service, 2 for 4, 3 for 12 | set |
| Search index | 12 GB of memory in every copy that can search | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The order takes 5 ms more than in [Synchronous vs Asynchronous Communication](../../core-trade-offs/synchronous-vs-asynchronous-communication/README.md), because here it's written down once *before* the payment. Level 3 shows what these 5 ms are good for. The 0.5 ms of a call lie between two values of [Latency Numbers](../../capacity-estimation/latency-numbers/README.md): 0.25 ms to a service in the same **zone**, which is one data center or a few close together, and 0.75 ms to one in the next zone.

<a id="sv-07"></a>
## `SV-07` Service & Owner
<!-- Services | A program, its data, its people | Which four things have to move together -->
A stand without a fridge isn't a stand. A service is four things in one hand, and if one of them is missing, it's only a piece of a bigger program that happens to run elsewhere.

| What | In the hall | At Maré, for `stock` | What happens if somebody else has it |
|---|---|---|---|
| **The program** | the stove | one repository, one pipeline | others wait with their change for yours |
| **The data** | the fridge | the database `stock`, with one user: the service itself | nobody dares to rename a column |
| **The promise** | the menu at the front | the API: `/reserve`, `/release` | every change is a surprise for somebody |
| **The people** | the crew | Team Goods, also at night | the alarm rings at people who can't repair it |

Amazon's chief technology officer put the last row into six words in 2006: "You build it, you run it." In the same interview he counts more than 100 services behind one Amazon page. [[2]](#r2)

**How big is a service?** Lines of code are a bad measure. Ask instead *for how many reasons it changes, and who has these reasons*. `stock` changes when the goods team has an idea. If it also changed whenever marketing plans a campaign, two crews would stand at one stove again. The other limit is people: a team can really own only as many services as it can repair at night. At Maré that's 12 services for 6 teams, two each. Where exactly to cut is a subject of its own: [Service Decomposition](../../microservice-patterns/service-decomposition/README.md).

A company with twelve services needs a list of them, or the night shift searches for the owner. This is the entry for `stock` in the format of Backstage, a widely known open-source catalog. It's a **YAML** file: each line is a name and its value, and what's indented belongs to the line above:

```yaml
apiVersion: backstage.io/v1alpha1
kind: Component
metadata:
  name: stock
  description: Knows how many pieces are left, and puts them aside
spec:
  type: service
  lifecycle: production
  owner: team-goods          # a team, never a person who may leave
  system: ordering
  providesApis: [stock-api]
  dependsOn: ["resource:stock-db"]
```

`owner` is the most important line of the file. `providesApis` names the promise, and `dependsOn` the fridge. `lifecycle` says that customers rely on it. `system` names the job that it does together with others, here taking an order, and that isn't always the job of one team.

Sources: [[1]](#r1)[[2]](#r2)[[5]](#r5)

<a id="sv-08"></a>
## `SV-08` Independent Deployment
<!-- Services |  | The one property that everything else serves -->
Tariq changed his menu on a Tuesday at three, and nobody else had to do anything. If you remember one test for microservices, take this one: **can you release this service now, alone, without asking anybody?** James Lewis and Martin Fowler put "independently deployable" into the description that made the word popular in 2014. [[1]](#r1)

It doesn't come by itself with small programs. It needs three things:

1. **The API stays compatible.** A new version of `stock` understands all requests that the old one understood. New fields may come, old ones stay until nobody sends them.
2. **Nobody reads your tables.** Otherwise a renamed column is a broken promise to people you don't know.
3. **Your tests don't need the other eleven.** If a release waits for a shared test environment, that environment is the menu that is printed on Mondays.

The trays show what to do when something incompatible has to change after all: **first take both, then change over, then remove the old**.

| Step | `stock` | `checkout` | Can each be released alone? |
|---|---|---|---|
| Today | knows `quantity` | sends `quantity` | yes |
| 1. Expand | understands `quantity` **and** `count` | sends `quantity` | yes |
| 2. Change over | understands both | sends `count` | yes |
| 3. Contract | knows only `count` | sends `count` | yes, once no request with `quantity` arrives any more |

Three small releases instead of one big one, and no day on which two teams have to be at their desks at the same time. The full method, with databases, is in [Expand & Contract](../../system-evolution/expand-contract/README.md).

<a id="sv-09"></a>
## `SV-09` Database of Its Own
<!-- Services |  | Why the fridge is locked, and what the lock takes away -->
If Kofi may open Olga's fridge, it's quicker today. In a month Olga wants to sort her shelves, and she can't, because she doesn't know who reaches into them.

So only `stock` can read and write the tables of `stock`. A database is easy to share and hard to unshare: a query from another team is a promise that nobody wrote down. The locked fridge has a price, and it's best to know it before:

| In one database | With a database per service | What you do instead |
|---|---|---|
| One commit for order, stock and payment | three commits, and a crash can happen between them | a chain of steps with a way back, Level 3 |
| `JOIN` of orders and products, a query over both tables | the tables live in different databases | ask both services, or keep a copy |
| "This product exists" is guaranteed by the database | a number that points into another service, unchecked | check when you use it, and live with gaps |
| One backup of one moment | twelve backups of twelve moments | after a restore, compare the services with each other |

The last row surprises people on their worst day. If `payments` is brought back to its state of 11:58 and `checkout` isn't, there are orders that are paid here and unknown there. More on this in [Database per Service](../../microservice-patterns/database-per-service/README.md).

<a id="sv-10"></a>
## `SV-10` Call, Note, or Copy
<!-- Services |  | Three ways to get something from another service -->
Kofi can walk over and ask. He can pin a note to the board. Or he can carry a list in his pocket that somebody brings up to date now and then. A service has the same three ways.

```mermaid
flowchart LR
  A["checkout"] -->|"call: is a kettle left?"| B["stock"]
  A -->|"note: order 8001 is paid"| C[("notes")]
  C --> D["warehouse"]
  E["pricing"] -->|"copy: new price"| F[("prices<br/>in checkout")]
  A -->|"reads"| F
```
*Figure 11: Only the first arrow makes checkout wait for another service.*

| | Call | Note | Copy |
|---|---|---|---|
| Use it when | the answer decides what happens next | the work has to be done, but not now | you read something often that others change seldom |
| At Maré | stock, payment | parcel, receipt, mail | prices in `checkout` |
| The other one is down | you're stuck, or you need a plan B | nothing happens, the note waits | nothing happens, the copy gets older |
| What you pay | time, and their failures become yours | "done" comes later, and errors too | old data, and storage |

A rule of thumb: **ask for decisions, note down what follows, copy what you only look at.** Which work can wait, and how a note survives a crash, is worked out in [Synchronous vs Asynchronous Communication](../../core-trade-offs/synchronous-vs-asynchronous-communication/README.md) and [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).

<a id="ga-11"></a>
## `GA-11` Shared Pipeline
<!-- Gains | What the money buys | How long a finished change waits for the changes of others -->
The menu that's printed on Mondays has a number. Take Maré as one program with one pipeline. Releases go one after the other, because if two changes go out together and something breaks, nobody knows which one it was.

One release takes 30 minutes. One in 20 is bad, and then the pipeline stands still for 120 minutes more. On average that's 30 + 0.05 × 120 = **36 minutes** per change. The week has 40 × 60 = 2,400 minutes, so 2,400 / 36 = 67 changes fit into it. The six teams bring 60. It fits, but look at the wait:

```text
$ python3 sizing.py pipeline
one change per release: 67 a week fit. Trains of 4: 184
teams  changes  busy   wait, formula  simulated   trains of up to 4
    1       10   15%          5 min      5 min            4 min
    3       30   45%         23 min     22 min           12 min
    5       50   75%         83 min     83 min           20 min
    6       60   90%        248 min    246 min           24 min
    7       70  105%         no end     no end           28 min
   12      120  180%         no end     no end           64 min
   18      180  270%         no end     no end         1480 min
a pipeline per service: 5 changes a week, 2.2 min
```

A finished change of Maré waits **248 minutes** before its release even begins, half a working day. By hand: at 60 changes a week the pipeline is busy 60 × 36 / 2,400 = 90 % of the time. The formula for such a line is

> wait = changes per minute × mean of (duration²) / (2 × share of time in which the pipeline is free)

Why are the durations squared? A long release hurts twice. More changes arrive while it runs, and each of them waits longer. One release of 150 minutes makes 25 times as much waiting as one of 30, not 5 times. So the bad ones count for more than they seem to. The 2 is there because a change arrives in the middle of a release on average and waits for half of it. And the free share stands below the line because a queue can only shrink in free time: with half as much of it, the wait is twice as long.

The mean of the squares is 0.95 × 30² + 0.05 × 150² = 1,980. So the wait is (60 / 2,400) × 1,980 / (2 × 0.1) = 247.5 minutes. With a seventh team, 70 changes want to go through a door for 67, and the line grows without an end.

![Waiting time against the number of teams that share a pipeline. With one change per release the line climbs steeply, reaches 248 minutes at 6 teams and has no value beyond 6.7. With trains of up to four changes it stays under 100 minutes up to 14 teams. With a pipeline per service it's 2 minutes for any number of teams](./figures/pipeline.svg)
*Figure 12: The blue wall is what companies feel when they say "we've become slow". The orange line is a cheaper way around it than most people expect. Computed by sizing.py from the set values, a model and not a measurement.*

Read the orange line twice. If up to four changes go out together, like wagons of a train, the same single program waits only 24 minutes, and there's room for 184 changes a week, or 18 teams. A bad change now stops three innocent ones, but it's still the better deal. Shopify does this at scale: over 1,000 developers and one big program. That's around 400 commits a day and about 40 deploys a day, each with up to 8 pull requests, which are finished changes of often several commits (2019). [[4]](#r4)

With a pipeline per service, each has 5 changes a week and a wait of 2.2 minutes. The wait no longer depends on the number of teams at all. *That* is what microservices buy: not a shorter line, but no common line. For 6 teams a train would have done, too. For 60 it wouldn't.

**What the model leaves out**: tests that run at the same time, teams that wait with a change until Friday, and the changes that need two services. The last ones come back in Level 3.

<a id="ga-12"></a>
## `GA-12` Independent Scaling
<!-- Gains |  | Why only the ice stand gets a second machine -->
In July, only the ice stand gets a second machine. One big program can't do that: to have more of one part, you start another copy of everything.

Maré's search has an **index**, like the one at the back of a book: for each word, the products in which it occurs. It lies in memory so that it's quick, 12 GB in every copy that can search. Orders need many copies but hardly any memory: 40 of them on a strong evening.

```text
$ python3 sizing.py scaling
search inside every copy: 40 x 12 GB = 480 GB. As a service: 6 x 12 GB = 72 GB
```

As one program, all 40 copies carry the index, although 6 would be enough for the searches. That's 408 GB more, the memory of about 13 servers with 32 GB each (calc). It's a good reason for *one* cut, around `search`. It's no reason for twelve.

Before you cut for this reason, try the cheap way: the same program, started in two groups. One gets only search requests and loads the index, the other one doesn't load it. That saves the same memory without a single new network call.

<a id="ga-13"></a>
## `GA-13` Fault Isolation
<!-- Gains |  | What still works when the pan burns at the pizza stand -->
If the pizza stand burns, eleven others go on cooking. In one kitchen everybody stands in the street. In a program, the burnt pan is a crash, a loop without an end, or memory that fills up: whoever shares the process dies with it.

But walls alone aren't enough. Whether the others go on depends on what they do when the answer doesn't come:

| What `checkout` does when `loyalty` is silent | What the buyer notices |
|---|---|
| It waits as long as it takes | the shop hangs, although only the points are down |
| It gives up after 100 ms and sells without showing points | a line is missing on the page |
| It has pinned a note instead of asking | nothing |

The first row is the usual default. Many HTTP libraries, Python's own among them, wait for ever if you don't tell them otherwise. Then a small service that hangs takes the big ones with it, and twelve services have *more* ways to go down than one program. The rule: **every call has a time limit and a plan B, or it's not isolated.** Choosing the limit is worked out in [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md).

<a id="co-14"></a>
## `CO-14` Invoice for 1, 4 & 12 Services
<!-- Costs | What the hall costs | What exists once, once per service, and once per pair -->
Greta pays for the hall every week, also in weeks in which nothing goes wrong. Few companies write this invoice down before they move in:

| | 1 program | 4 services | 12 services | Grows with |
|---|---:|---:|---:|---|
| Pipelines, databases with backup, dashboards, sets of alarms | 1 | 4 | 12 | services |
| Crews on call | 1 | 2 to 4 | 6 | teams |
| Services that have to run on a laptop for a complete order | 1 | 4 | 7, or fakes of them | services |
| Pairs that *could* talk to each other | 0 | 6 | 66 | services × services |
| Finding each other, tracing, secrets, templates | hardly needed | needed once | needed once, and well | platform |
| Hours of care a week | 4 | 16 | 48 | services |
| People for care and platform | 0.1 | 2.4 | 4.2 | both |

The last row is hours / 40 plus the platform. For 12 services: 12 × 4 / 40 = 1.2 people, plus 3 = **4.2 people**. What that means depends on how many you are:

```text
$ python3 sizing.py invoice
services  pairs  people   of 8   of 40  of 200
       1      0     0.1   1.2%    0.2%    0.1%
       4      6     2.4  30.0%    6.0%    1.2%
      12     66     4.2  52.5%   10.5%    2.1%
```

![Share of a company's engineers that keeps services alive, against the size of the company. For twelve services the line falls steeply: 52.5 % at 8 people, 10.5 % at 40, 2.1 % at 200](./figures/invoice.svg)
*Figure 13: The price of the hall hardly changes with the number of cooks. That's why the same decision is ruin for eight and small change for 200. Computed by sizing.py from set values.*

Of the 66 pairs, only those that really talk need a contract. If you draw them and get a net in which nearly everybody talks to everybody, the cuts are in the wrong places.

<a id="co-15"></a>
## `CO-15` Questions across Databases
<!-- Costs |  | How "sales by category" becomes a project -->
"How much did we sell yesterday, by category?" In one kitchen you open the fridge and count. In the hall, somebody walks from stand to stand with a clipboard.

With one database, it's one query over three tables. At Maré the orders are in `checkout` and the categories in `catalog`. A program could ask for each order of a day: 1,000,000 calls × 0.5 ms = 500 s, more than 8 minutes, in which it keeps `catalog` busy with nothing else. If it asks for 1,000 products per call, that's 1,000 calls and half a second of walking (calc).

```sql
-- one database: one question
SELECT c.name, sum(i.price_cents)
FROM order_items i JOIN products p USING (product_id) JOIN categories c USING (category_id)
WHERE i.sold_on = '2026-12-22' GROUP BY c.name;
-- two databases: this query can't be written. order_items is in checkout, products and categories are in catalog
```

`USING` names the column in which two tables have to agree, `WHERE` keeps yesterday's rows, and `GROUP BY` makes one sum per category.

- **For a page with a few rows**: ask both services and join in the program, with *one* call for all rows, never one per row. See [API Composition](../../microservice-patterns/api-composition/README.md).
- **For reports**: every service sends its changes to one place that is made for counting. At Maré that's `analytics`. The report is then some minutes old, and the services don't notice it.
- **Never**: let the report read the tables of all services. It's the open fridge again, and the report is the first thing that breaks after every change.

The joined answer has another property that surprises people: its parts come from different moments. An order that was paid between the two questions shows up in one half only. Exercise 4 lets you see that.

<a id="de-16"></a>
## `DE-16` One Program, Modules, or Services
<!-- Decisions | Which one, and when | Which of three ways fits a company of your size -->
Between the one kitchen and the hall there's a third way: one kitchen with clear corners. The soup corner has its own shelf in the fridge, and whoever wants something from it asks. That's a **modular monolith**: one program, one release, but strict borders inside.

| | One program | [Modular monolith](../../single-deployment-styles/modular-monolith/README.md) | Microservices |
|---|---|---|---|
| Who may touch what | everybody everything | borders, checked by tools | borders, enforced by the network |
| One order, three parts | one commit | one commit | three commits and a way back |
| Release | together | together, in trains | alone |
| A crash takes with it | everything | everything | one service, if its callers have limits |
| Moving a border | move some files | move some files | a project of weeks with two teams |
| People for care and platform | 0.1 | 0.1 | 4.2 for twelve |
| Fits | 1 to about 10 engineers | up to over 1,000, as Shopify shows | many teams that wait for each other, or parts with very different needs |

**The arithmetic for eight people.** Twelve services would cost 4.2 of the 8. At Maré's pace of 1.5 changes per person they'd bring 12 changes a week, and one shared pipeline would be busy 18 % of the time. They'd pay half of the company for a cure against an illness that they don't have.

**The arithmetic for Maré.** Honest answer: it's close. 4.2 people are 10.5 % of the company, and the wait of half a day could be cured by trains. If Maré started today, one program with modules and three services around it (`search` for its memory, `payments` for its care, `mail` because it's slow) would cost 6 % and give most of the gain. What speaks for twelve is the way ahead: at 18 teams the trains are full as well.

Martin Fowler noticed a pattern in the stories that he had heard: almost all the successful ones began with one program that got too big and was cut up. [[6]](#r6) The reason is in the row "Moving a border". Early on you don't know yet where the borders are, and inside a program a wrong one costs an afternoon. He calls the stories anecdotes himself, and not all of his contacts agree: a team that starts with services is used to working in small, separate groups from the first day.

Sources: [[4]](#r4)[[6]](#r6)

<a id="de-17"></a>
## `DE-17` Adoption Signals & First Cut
<!-- Decisions |  | What to measure before you cut, and where to begin -->
"The kitchen feels full" isn't a reason to rent a hall. Greta should stand at the door with a watch first. Four numbers, all of which you can get out of the tools that you have:

| Measure for a month | Points to services if | Try first |
|---|---|---|
| Time from "finished" to "with the customers" | most of it is waiting for others, and trains are full | trains, faster tests |
| Hours in which the pipeline is blocked | it's blocked by teams that have nothing to do with each other | fast way back, smaller changes |
| Copies that exist for one part only | memory or processors for 10 times more copies than needed | the same program in two groups |
| Failures that took unrelated parts with them | the same part does it again and again | limits inside the program |

If the numbers do point to services, begin with **one**. A good first cut has few arrows to the rest, its own team, and its own reason: at Maré `search`. A bad first cut is the thing in the middle that everybody needs, such as "users" or "products". The first one also pays for the hall: pipeline template, tracing, alarms. If the first service takes four months and the second one four days, the platform is good. How to move without stopping the shop is in [Strangler Fig](../../system-evolution/strangler-fig/README.md).

One question is left. Kofi stood in front of the curtain for ten minutes. How long does `checkout` stand there, what exactly does each of the seven services know at that moment, and how does the order get out of it?

# Level 3: Under the hood
From here on it's about the real thing: registers, bytes, clocks, and what's in each database at each moment.

<a id="nb-18"></a>
## `NB-18` One Question, Twice
<!-- Network Boundary | What the walk is made of | What really travels in a function call and in a network call -->
In the old kitchen, "one kettle, please" was said across the stove. Here is that sentence in a program, `reserve(31007, 1)`, as the compiler clang translates it for the processor of an Apple M1 (`cc -O2 -S call.c`):

```text
mov  x0, x19      ; the product, 8 bytes, goes into register x0
mov  w1, #1       ; the quantity, 4 bytes, goes into register w1
bl   _reserve     ; go there, and remember where to come back to
```

A **register** is one of the few places inside the processor that it can use at once. The answer comes back in register `w0`, another 4 bytes. Nothing was packed or sent, and nothing can get lost: if the processor stops halfway, caller and called stop together.

The same question to another service. `wire.py` catches every byte that leaves:

```text
$ python3 wire.py
--- request: 214 bytes, 30 of them JSON
POST /reserve HTTP/1.1
Host: stock
Content-Type: application/json
Content-Length: 30
Idempotency-Key: 8001
traceparent: 00-e1f8c2b0a4d94c7fb3a6518e90d27c45-5a0c3f9e7b124d68-01

{"item": 31007, "quantity": 1}
--- answer: 89 bytes, 18 of them JSON
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 18

{"reserved": true}
--- function call: 8 bytes for the product, 4 for the quantity, 4 for the answer = 16 bytes in registers
--- network call: 303 bytes, 19 times as many, before TLS, TCP and IP add theirs
```

![One square per byte. The function call has 16 squares. The network call has 303, and 48 of them are the JSON with the question and the answer](./figures/bytes.svg)
*Figure 14: Most of a network call isn't the question. It's what two strangers need so that they can understand each other. Counted by wire.py.*

Read the lines as Kofi's equipment. `Host` says which stand. `Content-Length` says where the question ends. `Idempotency-Key: 8001` is the number on the slip. `traceparent` is a mark that all stands copy, so that somebody can later follow the whole walk. In a real network, encryption and three more layers of addresses come on top.

The number of bytes isn't the problem. What matters is what has to happen to them: pack, hand over to the operating system, send, wake up another program, unpack, and all of that again on the way back.

<a id="nb-19"></a>
## `NB-19` Cost of a Call
<!-- Network Boundary |  | From 2 ns to half a millisecond, step by step -->
How long is the walk? First on one computer, without a cable, between two Python programs. My expectation before the run: 1 to 2 ns for the function, some 100 µs for HTTP.

```text
$ python3 call_cost.py
arm64, Darwin, CPython 3.14.7
function call in C                          1.31 ns
JSON, written and read, both ways            4.7 us   p99     4.9 us       3,594 function calls
bytes to another process and back           23.6 us   p99    95.8 us      18,034 function calls
HTTP call on a line that stays open        131.0 us   p99   223.1 us     100,032 function calls
HTTP call with a new line each time        244.1 us   p99   362.0 us     186,355 function calls
```

Apple M1 Max in low-power mode, the program ran alone. The right column divides each time by that of the function call. Packing and unpacking JSON is the smallest part here. Waking up another process costs five times as much, and a full HTTP server five times as much again. A new connection for each call nearly doubles the time, so services keep their connections open.

Between two computers in one data center, network, encryption and the wait for a free thread come on top. Maré calculates with **0.5 ms** (set). Against a function call of 2 ns that's

> 0.5 ms / 2 ns = 500,000 ns / 2 ns = **250,000 times**

Now the surprise: for order 8001 this hardly matters. It makes three such calls, `web` to `checkout`, then `stock`, then `payments`. That's 1.5 ms next to the 210 ms of the order, less than 1 %. The bank is slow, not the walk. The factor hurts where somebody calls in a **loop**:

| What the program does | As functions | As one call each | As one call for all |
|---|---:|---:|---:|
| 1 price | 2 ns | 0.5 ms | 0.5 ms |
| 40 products on a page | 80 ns | 20 ms | about 0.5 ms |
| 1,000 lines of a list | 2 µs | 500 ms | about 0.5 ms, plus the bytes |

The third column assumes one after the other (calc). An API between services therefore speaks in bigger portions than a function: "the prices of these 40", and not "the price".

**The bill for the processors.** Google measured on more than 20,000 of its machines (published in 2015) that 22 to 27 % of all processor cycles go into plumbing that it calls the "datacenter tax": packing data, calls between services, hashing, compressing, memory and copying. Only the first two come with talking to other services. A single big program pays the others as well, so the whole tax isn't the price of microservices. [[7]](#r7) A research prototype of 2023 shows the other end. An example shop of eleven services needed 78 cores for 10,000 requests a second in the usual way and answered in 5.47 ms (median). With a tighter protocol between the same parts it was 28 cores and 2.66 ms. With all eleven in *one* process it was 9 cores and 0.38 ms. [[8]](#r8) That's a small demo shop whose parts do hardly any work of their own, so the walk weighs more than in real life. The direction is right, the factor is an upper end (`exp`).

Sources: [[7]](#r7)[[8]](#r8)

<a id="nb-20"></a>
## `NB-20` Chain Availability
<!-- Network Boundary |  | What seven good services make together -->
If the family's order needs seven stands and each of them is open on 999 of 1,000 days, on how many days does the family eat?

The order succeeds only if all seven answer. If they fail independently of each other, the shares are multiplied: 0.999 × 0.999 × … seven times = 0.999⁷ = **99.302 %**. That's 993 of 1,000 days. A month has 43,200 minutes, and 0.698 % of them are 301 minutes, five hours. One service alone would have 43 minutes.

```text
$ python3 sizing.py chain
services    99 %   99.9 %  99.99 %   minutes a month at 99.9 %
       1  99.00%  99.900%  99.990%       43
       4  96.06%  99.601%  99.960%      173
       7  93.21%  99.302%  99.930%      301
      12  88.64%  98.807%  99.880%      516
      30  73.97%  97.043%  99.700%     1277
```

![Three curves of the share of orders that succeed, against the number of services that all have to answer. With 99.9 % each, seven services give 99.30 % and thirty give 97.0 %. With 99.99 % each the line stays near 99.7 %. With 99 % each it leaves the picture after three services](./figures/chain.svg)
*Figure 15: Each service is good, and the chain isn't. The vertical axis begins at 97 %. Computed by sizing.py.*

The second row of the output is why Maré's order isn't built as a chain of seven. The buyer waits for `web`, `checkout`, `stock` and `payments` only, and the other three get notes. That's 0.999⁴ = 99.601 %, 173 minutes a month instead of 301. Three notes have saved more than two hours of downtime without making any service better.

**Slowness adds up the same way.** If each of four services is slow in 1 of 100 requests, 1 − 0.99⁴ = 3.9 % of the orders meet at least one slow answer. What's rare in each service is ordinary in the chain.

**Asking again helps against a lost answer, not against a closed stand.** If single requests fail by accident, a second attempt saves nearly all of them: 0.001 × 0.001 is one in a million. But if a service is down for 43 minutes in one piece, every repeat in these minutes fails as well. Then only a plan B or a note helps.

**Independent is a strong word.** The twelve services share a network, a data center and a platform. If the hall loses its electricity, all twelve stands close at the same time, and no formula of this page helps. More on that in [Availability Math](../../../reliability-performance/reliability-targets/availability-math/README.md).

<a id="or-21"></a>
## `OR-21` Lost Answer in Slow Motion
<!-- One Order | Order 8001, and a silence | What every service does while checkout waits -->
Here is 12:12 once more, now with programs and milliseconds. One minute of the scene is 25 ms.

![Slow motion in ten steps. checkout writes 8001 as pending, stock takes one kettle, payments charges the card at 205 ms, but its answer is lost. At 295 ms checkout stops waiting, at 355 ms it asks again with the same key, at 373 ms it gets the old answer, and at 378 ms the order is paid and three notes are written](./figures/order.svg)
*Figure 16: At 205 ms the card is charged, and for 168 ms nobody but payments knows it. Times from order_trace.py.*

| Time | Scene | What happens | What's on disk afterwards |
|---:|---|---|---|
| 0 ms | 12:00 | `checkout` gets the order, looks at the cart for 20 ms | nothing |
| 25 ms | 12:01 | commit of 5 ms: the order exists | checkout: 8001 PENDING |
| 45 ms | 12:02 | `stock` puts a kettle aside and answers | stock: 9 left |
| 45 ms | | `checkout` asks `payments` with key 8001, and its clock starts | |
| 205 ms | 12:08 | `payments` has charged the card. The answer is lost | payments: 8001 paid |
| 295 ms | 12:12 | the clock of 250 ms runs out | |
| 355 ms | 12:14 | after a random pause of 60 ms: the same question, the same key | |
| 373 ms | 12:15 | `payments` finds the key and repeats its answer in 18 ms, without the bank | |
| 378 ms | 12:15 | commit of 5 ms, answer to the buyer | checkout: 8001 PAID, 3 notes |
| later | | `warehouse`, `receipt` and `mail` take their notes | their own lines for 8001 |

Without the lost answer it would have been 20 + 5 + 20 + 160 + 5 = 210 ms. The silence has cost 168 ms and no money.

Three small decisions made that possible, and each has its reason:

- **The order is written down before the first question.** If `checkout` crashes at 200 ms, there's a line "8001 PENDING" that somebody finds. That's what the 5 ms are for. Without it, there'd be a charged card and no trace of an order.
- **The pause is random.** If `payments` stumbles for a moment, 46 orders a second would otherwise all come back in the same instant and knock it over again.
- **The key is the number of the order**, and not a new one per attempt. A new number would be a second portion of noodles.

<a id="or-22"></a>
## `OR-22` Unknown Outcome
<!-- One Order |  | Who knows what after 850 ms of silence -->
What if Tariq's curtain stays closed? `order_trace.py silent` plays it through:

```text
$ python3 order_trace.py silent
trace 385f6620ba1e7229c0dcae1454d045f3, order 8001, silent
span              measured by     from      ms  what
932044374002f692  web            -0.25  850.50  POST /buy to checkout
58039a0b228cf5ab  checkout        0.00  850.00    POST /buy
770f098a51c05893  checkout        0.00   20.00      check cart and prices
2fd3af39542a86a4  checkout       20.00    5.00      commit PENDING
10b15002e4e8bf89  checkout       25.00   20.00      POST /reserve to stock
1392239bc91cd46b  stock          25.25   19.50        POST /reserve
e85eb65debcc6d42  checkout       45.00  250.00      POST /charge to payments, no answer
847aa50236cde6e2  checkout      295.00   60.00      pause
ab9fed134e501933  checkout      355.00  250.00      POST /charge to payments, no answer
0b0942b1d08c8921  checkout      605.00  120.00      pause
044495ba8da1f615  checkout      725.00  120.00      POST /charge to payments, no answer
384512b65a620ac2  checkout      845.00    5.00      commit UNKNOWN
answer after 850 ms: UNKNOWN
```

After three attempts and 800 ms, `checkout` gives up. It has to say something to the buyer. "Paid" may be a lie. "Failed" may be a lie too, and the more expensive one: the buyer orders again and pays twice. So it tells the truth: "We've got your order and we're still checking the payment."

| At 850 ms | Knows | Doesn't know |
|---|---|---|
| **web**, the buyer | the order was received | whether it's paid |
| **checkout** | kettle put aside, three questions without an answer | whether the first question ever arrived |
| **stock** | one kettle is reserved for 8001 | whether anybody will come for it |
| **payments** | one of three: charged, never heard of 8001, or "I've asked the bank and I'm still waiting myself" | that somebody is waiting |
| **warehouse, receipt, mail** | nothing | that 8001 exists |

**A time limit isn't a "no".** It's a third kind of answer beside yes and no, and it needs its own state in the table. The most frequent mistake is an `except` that treats it as a failure and cancels the order.

How often does that happen? If 1 of 10,000 calls loses its answer, that's 100 of a million orders a day (calc). Most are saved by the second attempt. The rest are found by a small program that runs every minute. It takes all orders that have been PENDING or UNKNOWN for more than a minute and carries them through *all* steps again, with the same key: first reserve, then charge. It has to start from the beginning, because `checkout` may have crashed before it even reached `stock`. What's been done already isn't done twice. A clear "no" ends in a cancellation, and a cancellation that has begun is carried to its end, even if the bank would say yes by now. Everything else is tried again, and after an hour a person gets the order on the desk. Without this program, some kettles are reserved for ever.

**The same silence one door further.** `payments` asks the bank over a network, too, and one commit can't cover a bank. So it writes "8001, asking the bank" *before* it asks, and gives the bank a key of its own. If 8001 comes a second time meanwhile, it answers "in progress", which is neither yes nor no. And after a crash it asks the bank what became of it. The small version that you build below has no bank, so this state is missing there.

The rules for keys, how long they're kept and what happens if two attempts arrive at the same time are in [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

<a id="or-23"></a>
## `OR-23` Taking Back & Notes for Later
<!-- One Order |  | How several databases come to an end without one commit -->
The bank says no at last. Now there's a kettle on the side that nobody will buy. In one database, a **rollback** would undo everything as if it had never been. Here `stock` has made its commit long ago. Only a new step can make up for it: `/release`, one kettle back on the shelf. That's Rosa's money for the soup, and it's called **compensation**. A chain of such steps with a way back is a [saga](../../../distributed-systems/transaction-protocols/sagas/README.md).

The order of the steps isn't arbitrary:

| Step | Kind | Why it's at this place |
|---|---|---|
| Write the order | can be taken back, costs nothing | first, so that everything after it can be found |
| Put a kettle aside | can be taken back | before the money: "sold out" after paying is worse |
| Charge the card | can be paid back, but the buyer sees it and waits days for it | as late as possible, but before anything leaves the house |
| Parcel, receipt, mail | can only be repeated until they work | after it, as notes |

Many shops split the third step in two. First the bank only *holds* the amount (**authorize**). No money has moved yet, so the shop can simply let go of it. And a hold that everybody forgets runs out by itself, with the payment service Stripe usually after 7 days for a card online. [[18]](#r18) The money is really taken when the parcel leaves (**capture**), and from then on there's only the refund. Where the point of no return lies is thus a choice of the shop. A mail can't be taken back at all, so it comes last.

**The way back has its own traps.** The network may overtake: `checkout` gives up on a slow "reserve" and sends "release", and the release arrives *first*. A simple `stock` adds a kettle that was never taken, and for a while it sells one that doesn't exist. If the late reserve comes after all, the count is right again, but a kettle is held for an order that was given up. If it never comes, the count stays wrong. So `stock` has to remember a release also when it finds nothing to release, and turn away the reserve that comes after it. Exercise 2 runs this case.

**Notes** are the other half. The guest doesn't stand at the cake stand until the cake is ready:

![A flat black device with red lamps on a wooden table. On its edge and on its top stands the number 178](./figures/restaurant-pager.jpg)
*Figure 17: The pager of a burger restaurant in Napa, California. The guest sits down with it, and it lights up when the food is ready. Look at the number: 178 connects the guest, the order and the kitchen, exactly as the key 8001 does. Photo: star5112, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Restaurant_pager_-_Gott%27s_Roadside_-_2012.jpg). Scaled down.*

The three notes for `warehouse`, `receipt` and `mail` are rows in `checkout`'s own database, written in the same commit as "PAID". Either both are there or neither is. A worker carries them over and repeats until each has been accepted, so each service must expect to get a note twice. If `mail` is down until the evening, the shop goes on selling, and the mails go out in the evening.

Sources: [[18]](#r18)

<a id="op-24"></a>
## `OP-24` Trace of One Order
<!-- Operation | Running twelve programs | How the night shift finds the silent service among twelve -->
If the soup is cold in one kitchen, you turn around and look. In a hall you need Kofi's slip with a time stamp from every stand. That's a **trace**. Each piece of work is a **span**: a name, a begin, an end, and the number of the span that caused it.

![A time axis from 0 to 378 ms with twelve bars. web and checkout run over the whole width. checkout's first call to payments lasts from 45 to 295 ms and has no answer. Below it, the bar of payments itself ends at 205 ms. After a pause of 60 ms, the second call takes 18 ms](./figures/trace.svg)
*Figure 18: The long bar in the middle shows the night shift where to look. In the separate logs of four services it would be a search for lines that belong together. Drawn from order_trace.py.*

This is the long bar as a service sends it to the trace store, in the JSON form of OpenTelemetry, the common standard for traces:

```text
$ python3 order_trace.py late span
...
{
 "traceId": "385f6620ba1e7229c0dcae1454d045f3",
 "spanId": "e85eb65debcc6d42",
 "parentSpanId": "58039a0b228cf5ab",
 "name": "POST /charge",
 "kind": 3,
 "startTimeUnixNano": "1798027200045000000",
 "endTimeUnixNano": "1798027200295000000",
 "status": {
  "code": 2
 },
 "attributes": [
  {
   "key": "order.id",
   "value": {
    "intValue": "8001"
   }
  },
  {
   "key": "error.type",
   "value": {
    "stringValue": "timeout"
   }
  }
 ]
}
```

- `traceId` is the same in all twelve spans. That's how they find each other.
- `parentSpanId` names the piece of work to which this one belongs: `checkout`'s span for the whole order. The steps on the left edge of the figure are built from it.
- `kind` 3 means "client": this span was measured by the one who asked, `checkout`, and not by `payments`. `status.code` 2 means "error". [[16]](#r16)
- The times are nanoseconds since 1970. The difference is 250,000,000 ns, the patience of `checkout`.

The numbers travel in the header `traceparent` that you saw in the bytes above: version, 16 bytes of trace, 8 bytes of the parent span, and a flag that says whether it's recorded. [[9]](#r9) If *one* service doesn't pass it on, the trace is torn there. That's why it belongs in the template from which all services are made, and shouldn't hang on the diligence of twelve teams.

**Two bars, one story.** The blue bar below the long one comes from `payments` itself. It ended well after 159.5 ms, while its caller waited for the full 250. Work done, answer lost: only both bars together say that. If the blue one is missing, you know as little as `checkout`. Then `payments` may be dead, or only its span got lost. For the money you look into the database of `payments`, never into the trace. More in [Distributed Tracing](../../../reliability-performance/telemetry/distributed-tracing/README.md).

Sources: [[9]](#r9)[[16]](#r16)

<a id="op-25"></a>
## `OP-25` Version Skew
<!-- Operation |  | Two versions alive at once, at every release -->
While the trays are being changed, both kinds are in the hall. A release isn't a moment. `checkout` has 40 copies, and they're replaced group by group, so for 30 minutes old and new copies answer side by side. With 60 releases a week, that's up to 30 hours a week in which some service of Maré is alive in two versions (calc, if no two overlap).

So a request can go from a new `checkout` to an old `stock`, and the next one the other way round. Each change has to survive four pairings:

| | old `stock` | new `stock` |
|---|---|---|
| **old `checkout`** | today | must work: `stock` was released first |
| **new `checkout`** | must work: `stock` may go back | the goal |

The lower left field is the one that's forgotten. If the new `stock` is bad, somebody presses "back", and then a `checkout` that already sends `count` meets a `stock` that knows only `quantity`. So a step is finished only when nobody wants to go back behind it.

How serious is this? A study looked at 123 failures during *upgrades* of eight widely used distributed systems. About two thirds of them came from two versions that didn't understand each other, and 63 % were noticed only in production. [[17]](#r17) The authors of the prototype from above have a radical answer: write one program, let the machine cut it, and exchange all parts at once. Until that's usual, the three steps of the trays are the best that we have.

**Data live longer than versions.** A note in a table, a copy in a cache, an event from last year: they were written by a version that no longer runs, and the current one has to read them.

<a id="op-26"></a>
## `OP-26` Contract Checks
<!-- Operation |  | How checkout notices before the release that it would break stock -->
How does the goods team know that nobody sends `quantity` any more? It could ask five teams. Better if a program knows.

Three ways to test that twelve services fit together, from the dearest to the cheapest:

| Way | What runs | Catches | Trouble |
|---|---|---|---|
| Everything together | all twelve, with data | nearly everything | it's broken half of the time, and one team's mistake blocks the others: Mondays again |
| One service with fakes | `checkout` and invented answers | its own mistakes | the fakes say what we *believe* about `stock` |
| Contract check | each side alone, against the same written examples | fields that are missing, renamed or have another type | it doesn't see that a number now means something else |

The third way closes the gap of the second. `checkout` writes down what it sends and what it reads from the answer: "I send `item` and `quantity`, and I read `reserved`". This example is played against the real `stock` in the pipeline of the goods team, before each release. If somebody removes `quantity`, their *own* pipeline turns red and names `checkout`. Nobody had to start twelve programs. The method is in [Contract Tests](../../../engineering-craft/test-levels/contract-tests/README.md).

A few journeys through the real thing remain, such as "buy a kettle". They run all day *in production*, with a test customer, and wake somebody up if they fail.

<a id="op-27"></a>
## `OP-27` Conway's Law
<!-- Operation |  | Why the diagram of the services looks like the chart of the teams -->
Greta didn't draw her stands on paper. She had six crews, and there were two stands for each. That's no accident.

In April 1968 Melvin Conway wrote in the magazine Datamation that every organization that designs a system will produce a design whose structure copies the organization's communication. His example has become famous: eight people were to write two compilers, five of them the one for COBOL and three the one for ALGOL. The first ran in five phases, the second in three. [[10]](#r10)

The reason isn't mysterious. Two parts of a program have to agree on an interface, and somebody has to talk about it. Where people talk every day, the two parts grow into each other, with many small special connections. Where they need a meeting, the connection stays small and formal.

```mermaid
flowchart TB
  subgraph O["The people"]
    G["Team Goods"] <-->|"a meeting"| M["Team Money"]
  end
  subgraph S["The programs"]
    ST["stock, warehouse"] <-->|"a narrow API"| P["payments, receipt"]
  end
  G -->|"builds"| ST
  M -->|"builds"| P
```
*Figure 19: Two teams that only meet now and then build two programs with one narrow API between them. Whoever moves people around moves this border too, wanted or not.*

It cuts both ways:

- **Teams by craft**: one for the web pages, one for the programs, one for the databases. Then every new feature needs all three, whatever the services look like. This hall has a stand for chopping, one for boiling and one for plates.
- **Teams by purpose**: goods, money, messages. Then most features stay inside one team, and *only then* can its service be released alone.

So the question "how do we cut the services?" is really "who should be able to work without whom?". A company that can't change its teams can't use microservices well, because it gets the network calls without the freedom.

<a id="op-28"></a>
## `OP-28` Lockstep Releases
<!-- Operation |  | How to measure that twelve services have become one again -->
The Tuesday of the trays rarely comes with an announcement. It creeps in: a shared library, a shared table, a field that two services must rename at the same time. You can find it in a list that every company has: the times of its releases.

Take two services. `stock` is released 5 times a week, `checkout` too. If they had nothing to do with each other, how often would a `checkout` release have one of `stock` within half an hour before or after it? That's a window of one hour, with 5 releases in 40 hours: 1 − e^(−5/40) = **12 %** (calc). If the list says 80 %, these two aren't two services. Do this for all 66 pairs, and the pairs at the top of the table are your trays.

| What ties them together | How you notice | What unties them |
|---|---|---|
| A shared library with business rules | a rule changes, and twelve services wait for the new version | copy it, or make it a service. Share only plumbing: logs, traces, limits |
| A shared table | a column can't be renamed | one owner, everyone else asks |
| A field changes its meaning | two releases in a fixed order on one evening | the three steps: take both, change over, remove |
| A feature that always touches the same three | the same three names on every ticket | the border is wrong: put them together |

The last row is allowed. **Joining two services isn't a defeat.** It's what Greta should do with a stand for bread and a stand for butter.

**Upgrades that really concern everybody** exist all the same: a library with a security hole is in all twelve. If you leave it to twelve teams, perhaps eight are done in a month, and the last one never is. The British bank Monzo had 2,800 services in 2024 and describes another way. *One* team does the change for everybody. It wraps the old library first, adds the new one behind the same wrapper, and brings it out to all services in a switched-off state, least critical ones first and with an automatic way back. Then it switches over by configuration, for a growing share of requests. [[11]](#r11) The release and the change of behavior are two different things there, so nobody has to change on the same day. It works because all services lie in one repository and are built alike. That's the shelf that takes both kinds of tray.

Sources: [[11]](#r11)

<a id="op-29"></a>
## `OP-29` Service Retirement
<!-- Operation |  | What happens to a stand that nobody runs any more -->
A stand that hasn't sold anything for a year still has electricity, a key and a fridge, and nobody dares to clear it out. Somebody might need it.

Services age quickly. Uber calculated a half-life of 1.5 years: after that time, half of its microservices had churned, as the report puts it. [[12]](#r12) If Maré were like that, only 12 × 0.5² = 3 of its twelve services would be left after three years (calc). Meta counted 18,500 active services on a day in December 2022, with new and discarded ones every day. Read such numbers twice: 11,100 of them were special cases, nearly all from one platform that registers a service for each machine-learning model of its users. 7,400 ordinary services were left. [[13]](#r13)

How to close a stand, here `receipt` once the warehouse prints the receipts itself:

1. **Owner.** Every entry in the catalog has a living team. If a team is dissolved, its services move on the same day.
2. **Who still calls?** Not who *should* call: look at the traces and the access log of a whole month, better a whole quarter. The annual report also calls.
3. **Announce, then fail for a short time.** Switch it off for ten minutes at eleven in the morning, when everybody is there. Whoever screams was missing on the list.
4. **Off, but not gone.** Two weeks without the program, with the data still there.
5. **Then everything**: database, keys, alarms, domain name, entry in the catalog. A forgotten service with a valid key is an open back door.

Sources: [[12]](#r12)[[13]](#r13)

<a id="rc-30"></a>
## `RC-30` Segment, 2018
<!-- Real Cases | Four companies and their own words | How 140 services brought three engineers to a standstill -->
**What people saw.** Segment takes in events from the websites and apps of its customers and forwards them to other companies, its "destinations". A small team kept that going. In its report of 10 July 2018 it writes that three full-time engineers spent most of their time only keeping the system alive. A small change that should have taken an hour or two often needed days, up to a week. [[14]](#r14)

**What happened inside.** The cut had a good reason at first. All events stood in one queue. If one destination was slow, its retries filled the queue, and everybody's events were late. So each destination got its own queue and its own service. Later each got its own repository too, because one broken test of one destination held up the releases of all the others.

| | |
|---|---|
| Start | one queue for all destinations, one slow destination delays all |
| Then | one service and one queue per destination: the slow one stands alone |
| Later | more than 50 new destinations bring 50 new repositories. Common code goes into shared libraries |
| Under pressure | engineers update a library only in the one service that they're working on, until all have different versions |
| Growth | three new destinations a month, over 140 services, each with other needs for memory and processor, and somebody is woken up when a small one gets a sudden load |
| The way back | one service for all destinations, one repository, one version of each of the 120 outside libraries |

**The cause** in one line: the services were cut by *destination*, but the reasons for change were common to all of them. One improvement of a shared library meant over 140 releases.

**What was changed.** Before joining, the team built Centrifuge, one system in place of all the separate queues, made so that failing deliveries don't slow down the others. [[19]](#r19) So the original problem stayed solved without 140 services. The tests, which had taken up to an hour, now play recorded answers and take milliseconds. One engineer releases the service in minutes. In the whole of 2016, still with the microservices, the team had made 32 improvements to its shared libraries. In 2018 it was 46 by July. (The years stand only in the first version of the report. The one on the company's site today says "one year later".)

They also say what they lost: one bad destination can crash all of them again, a cache in memory is spread over more than 3,000 processes and hits less often, and a new version of an outside library may break several destinations at once.

**What they concluded** isn't "never again". They had lacked the tools to test and release 140 services whenever a change concerned all of them. In other parts of Segment, they write, microservices work well. Monzo, in the topic "Lockstep Releases", has exactly these tools, and 2,800 services.

**In the food hall**: 140 stands sold the same noodles with 140 sauces. Whenever the noodle recipe changed, 140 menus had to be printed again.

Sources: [[14]](#r14)[[19]](#r19)

<a id="rc-31"></a>
## `RC-31` Uber, 2020
<!-- Real Cases |  | What 2,200 services do to a simple feature -->
**What people saw.** Around 2018, a simple integration at Uber meant touching 10 different points. In one example from the report, engineers had to work through around 50 services of 12 teams to find the root cause of a problem. By July 2020, when the report appeared, the company had around 2,200 critical microservices. [[12]](#r12)

**What happened inside.** The cut had been right: without it, the report says, Uber couldn't have reached its size. In 2012 and 2013 it had mainly two big programs. As it grew from tens to hundreds of engineers, the teams held each other up in them. Services solved that. Then the company grew from hundreds into the thousands, and calls went many layers deep. The report warns of "networked monoliths": services that look independent and still have to be released together.

| | |
|---|---|
| 2012, 2013 | two big programs, one mistake can take everything down |
| Tens to hundreds of engineers | services: each team releases alone |
| Hundreds to thousands | calls many layers deep, 10 points for one integration (2018) |
| July 2020 | the report on DOMA, "domain-oriented microservice architecture" |

**The cause** doesn't stand in the report in one sentence, but it can be read from the cure: there were rules for single services, and none for *groups* of them, above all none for who may call whom.

**What was changed.** 2,200 services were sorted into 70 **domains**, such as "map search" or "fares". Outsiders talk to a domain through one door, its **gateway**. Five layers decide who may call whom: only downward. At the time of the report about half of the domains had been built like that. Uber reports 25 to 50 % less time to bring a new feature onto its platforms, and one early case that went from three days to three hours.

**What they concluded** isn't the way back to one program: the report finds the gains too important for that. But it calls the same trade a strong argument *against* starting with microservices too early, and it tells small companies that they may well wait.

**In the food hall**: 2,200 stands, and no signs. So the hall got streets, and every street got one counter.

Sources: [[12]](#r12)

<a id="rc-32"></a>
## `RC-32` Prime Video's Monitoring, 2023
<!-- Real Cases |  | What "Amazon Dumps Microservices" was really about -->
**What people saw.** On 22 March 2023 a team of Amazon's Prime Video wrote that it had moved "from a distributed microservices architecture to a monolith application" and cut its infrastructure cost by over 90 %. [[15]](#r15) Six weeks later it was news, for example under the headline "Return of the Monolith: Amazon Dumps Microservices for Video Monitoring". [[20]](#r20) The last three words are the important ones.

**What it really was.** One tool of one team. It watches the video streams while customers see them, and looks for faults such as broken blocks in the picture and sound that doesn't match the lips. The report speaks of this tool, and not of Prime Video as a whole.

**What happened inside.** The first version was put together from ready-made building blocks, and that was good for a quick start. One part cut the video into single pictures and stored them in S3, Amazon's file store. Others, the detectors, fetched every picture from there. A workflow service, Step Functions, told each part when it was its turn.

```mermaid
flowchart LR
  subgraph A["After: one process"]
    C2["cut into pictures"] -->|"memory"| D2["detectors"]
    W2["workflow"] -.->|"your turn"| C2
    W2 -.->|"your turn"| D2
  end
  subgraph B["Before: a walk for every picture"]
    C1["cut into pictures"] -->|"store"| S[("S3")]
    S -->|"fetch"| D1["detectors"]
    W["Step Functions"] -.->|"your turn"| C1
    W -.->|"your turn"| D1
  end
```
*Figure 20: The three parts are the same before and after. What disappeared are the walks between them.*

| | |
|---|---|
| Plan | thousands of streams at the same time |
| Limit | at around 5 % of the expected load, because the workflow changed its state several times for each second of video and reached the limits of the account |
| Bill | the two dearest things were the workflow, which is paid by the step, and the passing on of data between the parts |
| After | all parts in one process on rented machines, pictures stay in memory, over 90 % cheaper, thousands of streams |

**The cause** was a loop across the border, the table of the topic "Cost of a Call": something small, many times a second, over the network. The cuts ran right through the middle of the most frequent work.

**The 90 % aren't the price of microservices alone.** Two things changed at once. The parts moved together, and the team went from services that are paid by the step and by the call to rented machines that are paid by time. The report gives one number for both.

**What stayed distributed**: when one machine was no longer enough for all detectors, the team started the same program several times, each copy with a part of the detectors, and put a thin layer in front that hands out the requests. The cutting into pictures now runs more than once for the same video, close to the detectors, and even that was cheaper than doing it once and storing the result. The report ends with the advice to choose "on a case-by-case basis".

**In the food hall**: the noodles were boiled at one stand, drained at the next and salted at the third, one noodle at a time.

Sources: [[15]](#r15)[[20]](#r20)

<a id="rc-33"></a>
## `RC-33` Airbnb, 2018
<!-- Real Cases |  | A company for which the trade was good, with its numbers -->
**What people saw.** In 2015 Airbnb had over 200 engineers and one big Ruby on Rails program, which they called the Monorail. 200 commits a day went into it. For around 15 hours a week, the engineer Jessica Tai told a conference in 2018, the Monorail was blocked: nobody could release because something had to be taken back. She liked to release in the early morning, before the others came. [[3]](#r3)

**What happened inside** is the blue line of the shared pipeline. A bad change stops everybody behind it, and with 200 commits a day there's always somebody behind it. Set against a week of 40 working hours, 15 blocked ones are more than a third (calc).

| | Engineers | Lines in the Monorail | Releases a week | Per engineer and week (calc) |
|---|---:|---:|---:|---:|
| 2015 | over 200 | 1 million | not given | |
| 2017 | around 800 | 3 million | 3,000 | 3.75 |
| 2018 | around 1,000 | 4 million | 10,000 | 10 |

10,000 a week are one every minute, day and night.

**What was changed.** Airbnb moved out service by service, reads before writes, and compared the answers of old and new for real requests before it switched over. Services come from one framework that gives them their API, their alarms and their dashboards, so the hall was built along with the stands. A release now takes minutes instead of hours. The page of a home became over 10 times faster, but the talk doesn't credit the cut for that. The Monorail's Ruby did one thing after the other, and many of the new services are written in Java, which asks several questions at the same time.

**What to be careful with**: these are releases and not features, and the talk doesn't say what exactly it counts as one. It doesn't say what else changed in these years either. And the Monorail wasn't gone. With over 250 services beside it, it had four times as many lines as in 2015, and Tai called the move "in the early stages".

**What they concluded**: a good trade for Airbnb, which calls its style [service-oriented architecture](../service-oriented-architecture/README.md), **SOA**, and releases each service alone. But one of the last slides says "SOA is not for everyone", and in the talk a monolith is "a great place to start, especially for a small team".

**In the food hall**: two hundred cooks at one stove. This is the kitchen for which halls were invented.

Sources: [[3]](#r3)

# Build your own
You build the kitchen, then the hall. Everything runs on your laptop with Python 3.9 or later. Put all files into one folder, because they start each other. Only the measurement at the end needs more, a C compiler.

<a id="by-34"></a>
## `BY-34` From Kitchen to Hall
<!-- Build Your Own | One order, two worlds | Four steps from three functions to services that survive a silence -->
**Step 1: one kitchen.** Three functions, one program, one database. Save it as `step1.py`:

```python
# Step 1: one kitchen. Three functions, one program, one database. Run: python3 step1.py
import sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.executescript("""CREATE TABLE stock(item TEXT PRIMARY KEY, left INT CHECK (left >= 0));
                    CREATE TABLE payments(order_id INT, cents INT);
                    CREATE TABLE orders(order_id INT PRIMARY KEY, state TEXT);
                    INSERT INTO stock VALUES ('kettle', 10);""")

def reserve(item, n): db.execute("UPDATE stock SET left = left - ? WHERE item = ?", (n, item))
def charge(order_id, cents, crash=False):
    db.execute("INSERT INTO payments VALUES (?, ?)", (order_id, cents))
    if crash: raise RuntimeError("the payment code crashed")

def order(order_id, crash=False):
    db.execute("BEGIN")
    try:
        db.execute("INSERT INTO orders VALUES (?, 'PAID')", (order_id,))
        reserve("kettle", 1)
        charge(order_id, 1990, crash)
        db.execute("COMMIT")
    except RuntimeError as error:
        db.execute("ROLLBACK")
        print(f"order {order_id}: {error}, everything is taken back")

def show(): print({t: db.execute(f"SELECT * FROM {t}").fetchall() for t in ("orders", "stock", "payments")})

if __name__ == "__main__":
    order(8001); show()
    order(8002, crash=True); show()
```

```text
$ python3 step1.py
{'orders': [(8001, 'PAID')], 'stock': [('kettle', 9)], 'payments': [(8001, 1990)]}
order 8002: the payment code crashed, everything is taken back
{'orders': [(8001, 'PAID')], 'stock': [('kettle', 9)], 'payments': [(8001, 1990)]}
```

The second order crashes *after* the kettle was taken and the card was charged. One `ROLLBACK`, and all three tables look as if nothing had happened. Remember this output. You'll never get it that cheaply again.

**Step 2: a stand.** Now `stock` and `payments` become programs with their own door and their own database file. `checkout` can reach them only through HTTP. Save it as `service.py`. It's started by the next step.

```python
# Step 2: a stand. One program with its own door (a port) and its own fridge (a database file).
# It's started by hall.py:  python3 service.py stock FOLDER   or   python3 service.py payments FOLDER [late|refuse]
import json, os, sqlite3, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

name, folder, *mood = sys.argv[1:]
db = sqlite3.connect(os.path.join(folder, name + ".db"), isolation_level=None, check_same_thread=False)
db.executescript({"stock": """CREATE TABLE IF NOT EXISTS stock(item TEXT PRIMARY KEY, left INT CHECK (left >= 0));
                              CREATE TABLE IF NOT EXISTS done(key TEXT PRIMARY KEY);
                              INSERT OR IGNORE INTO stock VALUES ('kettle', 10);""",
                  "payments": "CREATE TABLE IF NOT EXISTS payments(key TEXT PRIMARY KEY, cents INT);"}[name])

lock = threading.Lock()                                            # one visitor at a time at the fridge

def seen(key): return db.execute("SELECT 1 FROM done WHERE key = ?", (key,)).fetchone()
def stock(path, key, body):
    taken, freed = seen("/reserve" + key), seen("/release" + key)
    if not seen(path + key):
        db.execute("INSERT INTO done VALUES (?)", (path + key,))    # the slip number is remembered ...
        change = -body["quantity"] if path == "/reserve" else body["quantity"]
        if (path == "/reserve" and not freed) or (path == "/release" and taken):
            db.execute("UPDATE stock SET left = left + ? WHERE item = ?", (change, body["item"]))
    return {"reserved": path == "/reserve" and not freed}

def payments(path, key, body):
    if "refuse" in mood: raise PermissionError("card refused")      # the bank's clear no
    new = db.execute("INSERT OR IGNORE INTO payments VALUES (?, ?)", (key, body["cents"])).rowcount
    return {"paid": True, "first_time": bool(new)}

def handle(path, key, body):
    with lock:
        db.execute("BEGIN IMMEDIATE")
        try: answer = {"stock": stock, "payments": payments}[name](path, key, body); db.execute("COMMIT")
        except Exception: db.execute("ROLLBACK"); raise             # ... together with the work, or not at all
    if "late" in mood and answer.get("first_time"): time.sleep(1)   # paid, but the answer comes too late
    return answer

class Door(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        try: status, answer = 200, handle(self.path, self.headers["Idempotency-Key"], body)
        except KeyError as field: status, answer = 400, {"error": f"field {field} is missing"}
        except PermissionError as no: status, answer = 402, {"error": str(no)}
        except sqlite3.IntegrityError: status, answer = 409, {"error": "sold out"}
        data = json.dumps(answer).encode()
        try:
            self.send_response(status); self.send_header("Content-Length", str(len(data))); self.end_headers()
            self.wfile.write(data)
        except OSError: pass                                       # nobody is waiting any more
    def log_message(self, *_): pass

ThreadingHTTPServer.request_queue_size = 128                        # how many may stand at the door, 5 if you say nothing
server = ThreadingHTTPServer(("127.0.0.1", 0), Door)               # port 0: the system picks a free one
print(server.server_port, flush=True)
server.serve_forever()
```

Four places deserve a second look:

- `done` is Tariq's list of numbers. The number and the work are in **one** commit. If the number were stored first and the work failed, a repeat would hear "reserved", and no kettle would have been put aside.
- In `stock`, a release that finds nothing is remembered as well. That's the trap from the topic about taking back.
- 402 and 409 are clear answers: "the bank says no" and "sold out". Whoever calls must not mix them up with silence.
- `late` and `refuse` are for playing: `payments` charges the card and then sleeps for a second, or it says no.

Knock at the door by hand first, before there's a runner. A **port** is the number of a door on a computer, and `127.0.0.1` is always the computer itself. The stand prints its door number when it's ready, and `knock.py` reads it:

```python
# Knock at one stand by hand. Run: python3 knock.py
import atexit, http.client, json, subprocess, sys, tempfile

with tempfile.TemporaryDirectory() as folder:
    stand = subprocess.Popen([sys.executable, "service.py", "stock", folder], stdout=subprocess.PIPE, text=True)
    atexit.register(stand.kill)                            # if this program falls over, the stand closes too
    port = int(stand.stdout.readline())                    # the first line that the stand prints is its door number
    for number in ("1", "1", "2"):                         # slip 1 comes twice
        line = http.client.HTTPConnection("127.0.0.1", port)
        line.request("POST", "/reserve", json.dumps({"item": "kettle", "quantity": 6}), {"Idempotency-Key": number})
        answer = line.getresponse()
        print("slip", number, "->", answer.status, answer.read().decode()); line.close()
    stand.kill(); stand.wait(); stand.stdout.close()
```

```text
$ python3 knock.py
slip 1 -> 200 {"reserved": true}
slip 1 -> 200 {"reserved": true}
slip 2 -> 409 {"error": "sold out"}
```

Slip 1 came twice, and it counted once. (Twice 6 out of 10 kettles isn't possible, so otherwise the second line would already say no.) Slip 2 wants 6 more, and only 4 are left: 409 is HTTP's number for "that doesn't fit the state of things".

**Step 3: the runner.** `hall.py` starts both services and carries the order from one to the other. The third database, `orders.db`, belongs to the runner:

```python
# Step 3: the runner. It opens two stands and carries an order from one to the next.
# Run: python3 hall.py          all is well        python3 hall.py killed      payments is gone
#      python3 hall.py late     the answer is late python3 hall.py careful     the same, with a repeat
import atexit, http.client, json, os, random, socket, sqlite3, subprocess, sys, tempfile, time
here = os.path.dirname(os.path.abspath(__file__))

def silence(error): return "TimeoutError" if isinstance(error, socket.timeout) else type(error).__name__

class Hall:
    def __init__(self, folder, mood=""):
        self.folder, self.doors, self.port = folder, {}, {}
        for name in ("stock", "payments"): self.open(name, mood if name == "payments" else "")
        self.orders = sqlite3.connect(os.path.join(folder, "orders.db"), isolation_level=None)
        self.orders.execute("CREATE TABLE orders(order_id INT PRIMARY KEY, state TEXT)")
    def open(self, name, mood=""):
        command = [sys.executable, os.path.join(here, "service.py"), name, self.folder] + [mood] * bool(mood)
        self.doors[name] = subprocess.Popen(command, stdout=subprocess.PIPE, text=True)
        atexit.register(self.doors[name].kill)  # if this program falls over, its stands close too
        self.port[name] = int(self.doors[name].stdout.readline())
    def close(self, name): self.doors[name].kill(); self.doors[name].wait(); self.doors[name].stdout.close()
    def end(self):
        for name in self.doors: self.close(name)
        self.orders.close()
    def call(self, name, path, key, body, timeout=0.25):
        line = http.client.HTTPConnection("127.0.0.1", self.port[name], timeout=timeout)
        try:
            line.request("POST", path, json.dumps(body), {"Idempotency-Key": str(key)})
            answer = line.getresponse()
            return answer.status, json.loads(answer.read())
        finally: line.close()
    def state(self, order_id, state): self.orders.execute("INSERT OR REPLACE INTO orders VALUES (?, ?)", (order_id, state))
    def show(self):
        for file, table in (("orders", "orders"), ("stock", "stock"), ("payments", "payments")):
            db = sqlite3.connect(os.path.join(self.folder, file + ".db"))
            print(f"   {file + '.db':12} {db.execute('SELECT * FROM ' + table).fetchall()}"); db.close()

def naive(hall, order_id):
    hall.state(order_id, "PENDING")
    try:
        for name, path, body in (("stock", "/reserve", {"item": "kettle", "quantity": 1}),
                                 ("payments", "/charge", {"cents": 1990})):
            status, answer = hall.call(name, path, order_id, body)
            if status != 200: return f"{name} says {status}, {answer}"
        hall.state(order_id, "PAID"); return "PAID"
    except OSError as error: return f"no answer ({silence(error)})"

STEPS = (("stock", "/reserve", {"item": "kettle", "quantity": 1}), ("payments", "/charge", {"cents": 1990}))

def cancel(hall, order_id, why):           # CANCELING comes first: whoever finds it goes on here and never asks the bank again
    hall.state(order_id, "CANCELING"); hall.call("stock", "/release", order_id, STEPS[0][2])
    hall.state(order_id, "CANCELED"); return f"CANCELED, {why}"

def carry(hall, order_id, tries=3):        # may start again from the beginning: with the same key, repeats change nothing
    for name, path, body in STEPS:
        for attempt in range(1, tries + 1):
            try: status, answer = hall.call(name, path, order_id, body)
            except OSError as error: status, answer = None, silence(error)
            if status == 200 and answer.get("reserved", True): break
            if status in (200, 402, 409):  # a clear no: given back already, refused, sold out. The rest is no answer at all
                return cancel(hall, order_id, f"{name} says {status}, {answer.get('error', answer)}")
            print(f"   {name}, attempt {attempt}: {status or ''}{answer}")
            if attempt < tries: time.sleep(random.uniform(0, 0.05 * 2 ** attempt))
        else: hall.state(order_id, "UNKNOWN"); return "UNKNOWN, somebody has to ask again"
    hall.state(order_id, "PAID"); return f"PAID at attempt {attempt}, {answer}"

def careful(hall, order_id): hall.state(order_id, "PENDING"); return carry(hall, order_id)

if __name__ == "__main__":
    mood = sys.argv[1] if len(sys.argv) > 1 else ""
    with tempfile.TemporaryDirectory() as folder:
        hall = Hall(folder, "late" if mood in ("late", "careful") else "")
        if mood == "killed": hall.close("payments")
        print("order 8001:", (careful if mood == "careful" else naive)(hall, 8001)); hall.show()
        hall.end()
```

```text
$ python3 hall.py
order 8001: PAID
   orders.db    [(8001, 'PAID')]
   stock.db     [('kettle', 9)]
   payments.db  [('8001', 1990)]
```

The same result as in the kitchen, now in three files.

**Step 4: a way out of the silence.** `careful` is already in the file, and its heart is `carry`. It tells three answers apart: yes, a clear no, and silence. After a no it gives the kettle back and cancels. After silence it waits for a short random time and asks again with the same key, at most three times. If everything stays silent, it writes UNKNOWN instead of guessing. A second program tidies up later, by carrying the order through all steps once more. Save it as `repair.py`:

```python
# Step 4: somebody tidies up what hangs. It carries the order through all steps again, with the same key.
# Run: python3 repair.py opens     payments comes back       python3 repair.py refuses   it comes back, and the bank says no
#      python3 repair.py crashed   the runner fell over right after writing PENDING
#      python3 repair.py halfway   it fell over while canceling: the kettle is back, and the order doesn't say so
import sys, tempfile
from hall import Hall, STEPS, cancel, carry, careful

if __name__ == "__main__":
    mood = sys.argv[1]
    with tempfile.TemporaryDirectory() as folder:
        hall = Hall(folder)
        if mood == "crashed": hall.state(8001, "PENDING"); print("order 8001: written down, and then nothing")
        elif mood == "halfway":
            for path in ("/reserve", "/release"): hall.call("stock", path, 8001, STEPS[0][2])
            hall.state(8001, "CANCELING"); print("order 8001: the kettle is back, and then nothing")
        else: hall.close("payments"); print("order 8001:", careful(hall, 8001))
        hall.show()
        if mood in ("opens", "refuses"): hall.open("payments", "refuse" if mood == "refuses" else "")
        for order_id, state in hall.orders.execute("SELECT * FROM orders WHERE state NOT IN ('PAID', 'CANCELED')").fetchall():
            print("tidied up:", cancel(hall, order_id, "as begun") if state == "CANCELING" else carry(hall, order_id))
        if mood == "refuses": hall.call("stock", "/release", 8001, STEPS[0][2])      # once more, as a nervous network would do
        hall.show(); hall.end()
```

```text
$ python3 repair.py opens
   payments, attempt 1: ConnectionRefusedError
   payments, attempt 2: ConnectionRefusedError
   payments, attempt 3: ConnectionRefusedError
order 8001: UNKNOWN, somebody has to ask again
   orders.db    [(8001, 'UNKNOWN')]
   stock.db     [('kettle', 9)]
   payments.db  []
tidied up: PAID at attempt 1, {'paid': True, 'first_time': True}
   orders.db    [(8001, 'PAID')]
   stock.db     [('kettle', 9)]
   payments.db  [('8001', 1990)]
```

`payments` was closed, and the order stayed UNKNOWN. When it opened, the same steps with the same key brought the clear answer, and there are still 9 kettles, not 8. And if the bank says no?

```text
$ python3 repair.py refuses
   payments, attempt 1: ConnectionRefusedError
   payments, attempt 2: ConnectionRefusedError
   payments, attempt 3: ConnectionRefusedError
order 8001: UNKNOWN, somebody has to ask again
   orders.db    [(8001, 'UNKNOWN')]
   stock.db     [('kettle', 9)]
   payments.db  []
tidied up: CANCELED, payments says 402, card refused
   orders.db    [(8001, 'CANCELED')]
   stock.db     [('kettle', 10)]
   payments.db  []
```

The kettle is back, 10 left. The program sends the release twice on purpose, as a nervous network would do, and there are still 10 and not 11.

The third case is the crash for which the order was written down so early. The runner fell over *before* it reached `stock`:

```text
$ python3 repair.py crashed
order 8001: written down, and then nothing
   orders.db    [(8001, 'PENDING')]
   stock.db     [('kettle', 10)]
   payments.db  []
tidied up: PAID at attempt 1, {'paid': True, 'first_time': True}
   orders.db    [(8001, 'PAID')]
   stock.db     [('kettle', 9)]
   payments.db  [('8001', 1990)]
```

If the tidying program had only asked for the money, the buyer would have paid for a kettle that nobody had put aside. It started from the beginning, so both databases are right.

The last place is mean: the middle of a cancellation. The bank has said no, the kettle is back on the shelf, and only the last word, CANCELED, is missing. A tidying program that simply started from the beginning might get a yes from the bank this time, and the buyer would pay for a kettle that's for sale again. That's why `cancel` writes CANCELING *before* it takes anything back. Whoever finds this word goes on with the way back and never asks the bank again:

```text
$ python3 repair.py halfway
order 8001: the kettle is back, and then nothing
   orders.db    [(8001, 'CANCELING')]
   stock.db     [('kettle', 10)]
   payments.db  []
tidied up: CANCELED, as begun
   orders.db    [(8001, 'CANCELED')]
   stock.db     [('kettle', 10)]
   payments.db  []
```

<a id="by-35"></a>
## `BY-35` Break It
<!-- Build Your Own |  | Three failures that one kitchen doesn't know -->
**Kill `payments` in the middle.** `naive` is the version that most people write first:

```text
$ python3 hall.py killed
order 8001: no answer (ConnectionRefusedError)
   orders.db    [(8001, 'PENDING')]
   stock.db     [('kettle', 9)]
   payments.db  []
```

A kettle is gone, nobody has paid, and the order says PENDING. No program is responsible for the difference. In step 1 a crash at this place left nothing behind.

**Let the answer come too late.** This is order 8001 from the slow motion:

```text
$ python3 hall.py late
order 8001: no answer (TimeoutError)
   orders.db    [(8001, 'PENDING')]
   stock.db     [('kettle', 9)]
   payments.db  [('8001', 1990)]
```

Compare the two outputs. What the runner sees is nearly the same, "no answer". But here the card *is* charged. If you write "cancelled" now, you've taken 19.90 for nothing. (The first one even looks clearer than it is: "connection refused" means that this attempt didn't arrive. It says nothing about the attempt before.)

Now with patience and a key:

```text
$ python3 hall.py careful
   payments, attempt 1: TimeoutError
order 8001: PAID at attempt 2, {'paid': True, 'first_time': False}
   orders.db    [(8001, 'PAID')]
   stock.db     [('kettle', 9)]
   payments.db  [('8001', 1990)]
```

`'first_time': False` is Tariq saying "already cooked".

**Rename a field in one service only.** Save as `rename.py`:

```python
# Break it: checkout is released with a new name for a field, stock isn't. Run: python3 rename.py
import tempfile
from hall import Hall

with tempfile.TemporaryDirectory() as folder:
    hall = Hall(folder)
    print("old checkout, old stock:", hall.call("stock", "/reserve", 1, {"item": "kettle", "quantity": 1}))
    print("new checkout, old stock:", hall.call("stock", "/reserve", 2, {"item": "kettle", "count": 1}))
    print("the same order again:   ", hall.call("stock", "/reserve", 2, {"item": "kettle", "quantity": 1}))
    print("both names for a while: ", hall.call("stock", "/reserve", 3, {"item": "kettle", "count": 1, "quantity": 1}))
    hall.show()
    hall.end()
```

```text
$ python3 rename.py
old checkout, old stock: (200, {'reserved': True})
new checkout, old stock: (400, {'error': "field 'quantity' is missing"})
the same order again:    (200, {'reserved': True})
both names for a while:  (200, {'reserved': True})
   orders.db    []
   stock.db     [('kettle', 7)]
   payments.db  []
```

Line two is the Tuesday of the trays. In step 1 the program would have stopped at the first test. Here both services are "green", and customers find the mistake. The third line is the same order with the old name, and it's really reserved, because the failed attempt left no number behind. Line four sends both names during the change, and the old `stock` ignores the one that it doesn't know. The 7 at the end fits: three kettles for orders 1, 2 and 3.

<a id="by-36"></a>
## `BY-36` Measure It
<!-- Build Your Own |  | Kitchen against hall, in microseconds -->
You've already seen the numbers in "Cost of a Call". Now get your own: put `call.c` and `call_cost.py` from this folder next to each other and run `python3 call_cost.py`. It needs a C compiler: `xcode-select --install` brings one to a Mac, the package `gcc` to most Linux systems. Two things to look for:

- **Which step is the biggest?** Between "bytes to another process" and "HTTP call" no network was added. The difference is only software: reading headers, building objects, starting a function. Another language makes this part smaller.
- **How far apart are p50 and p99?** p50 is the middle call, and only 1 of 100 is slower than p99. In a function call you'd never notice the difference. In a chain of calls the slow ones find you.

Here is the function that's being measured. It has to do a little work, or the compiler removes it:

```c
// How long does a function call take? Built and started by call_cost.py. Alone: cc -O2 call.c -o call && ./call
#include <stdio.h>
#include <time.h>
static int left[4] = {1 << 30, 1 << 30, 1 << 30, 1 << 30};
__attribute__((noinline)) int reserve(long item, int quantity) { left[item & 3] -= quantity; return left[item & 3] >= 0; }
int main(void) {
    struct timespec a, b; long n = 400000000, ok = 0;
    clock_gettime(CLOCK_MONOTONIC, &a);
    for (long i = 0; i < n; i++) ok += reserve(31007 + i, 1);
    clock_gettime(CLOCK_MONOTONIC, &b);
    printf("%.2f\n", ((b.tv_sec - a.tv_sec) * 1e9 + (b.tv_nsec - a.tv_nsec)) / n);
    return ok == 0;
}
```

<a id="by-37"></a>
## `BY-37` Exercises
<!-- Build Your Own |  | Four questions, from pencil and paper to two databases -->
Exercises 2 to 4 use one more file, `answers.py`, next to the others. It holds the answers, so think first:

<details><summary>answers.py</summary>

```python
# Answers to the exercises. Run: python3 answers.py 2   or 3, 4
import os, sqlite3, sys, tempfile, threading
from hall import Hall, careful

def overtaken(hall):                       # exercise 2: "give it back" arrives before "reserve"
    kettle = {"item": "kettle", "quantity": 1}
    print("release first:", hall.call("stock", "/release", 8001, kettle))
    print("reserve late: ", hall.call("stock", "/reserve", 8001, kettle)); hall.show()

def crowd(hall):                           # exercise 3: twelve families want the last ten kettles
    got = []
    def family(n): got.append(hall.call("stock", "/reserve", n, {"item": "kettle", "quantity": 1}, timeout=5)[0])
    threads = [threading.Thread(target=family, args=(n,)) for n in range(12)]
    [t.start() for t in threads]; [t.join() for t in threads]
    print("answers:", sorted(got)); hall.show()

def question(hall):                        # exercise 4: which kettles were sold for how much? Two databases, joined by hand
    careful(hall, 1); careful(hall, 2)
    paid = dict(sqlite3.connect(os.path.join(hall.folder, "payments.db")).execute("SELECT key, cents FROM payments"))
    orders = hall.orders.execute("SELECT order_id, state FROM orders").fetchall()
    print("joined in the program:", [(n, state, paid.get(str(n))) for n, state in orders])
    hall.orders.execute("INSERT INTO orders VALUES (3, 'PENDING')")
    print("an order in between:  ", [(n, s, paid.get(str(n))) for n, s in hall.orders.execute("SELECT * FROM orders")])

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        hall = Hall(folder); answer = {"2": overtaken, "3": crowd, "4": question}[sys.argv[1]]
        answer(hall); hall.end()
```

</details>

**1. Loyalty points at once.** (pencil) Maré has 12 services of 99.9 % each. A product manager wants the buyer to see the loyalty points at once, so `checkout` should *call* `loyalty` during the order instead of leaving a note. What does it cost in minutes a month, and what would you propose?

<details><summary>Answer</summary>

Until now the buyer waits for four services: 0.999⁴ = 99.601 %, 172.5 minutes a month without orders. With five it's 0.999⁵ = 99.501 %, 215.6 minutes. So the points cost **43 minutes a month in which nobody can buy**, 43,200 × 0.999⁴ × 0.001.

The proposal: call `loyalty` with a limit of 100 ms, and if nothing comes, show the page without points and leave the note as before. Then a silent `loyalty` costs a line on the page and 100 ms, and no orders.

</details>

**2. The overtaking release.** `checkout` gave up on a slow "reserve" and sent "release". The release arrives first. What should `stock` answer to each, and how many kettles are left?

<details><summary>Answer</summary>

It has to remember the release although there's nothing to give back, and it has to turn away the late reserve. All 10 stay:

```text
$ python3 answers.py 2
release first: (200, {'reserved': False})
reserve late:  (200, {'reserved': False})
   orders.db    []
   stock.db     [('kettle', 10)]
   payments.db  []
```

`reserved: False` twice. A `stock` that only adds and subtracts would also end at 10 here, first 11 and then 10, but with a reservation for an order that has been canceled. If the reserve never arrives at all, it stays at 11: a kettle that doesn't exist.

</details>

**3. Twelve families, ten kettles.** All of them come at the same moment. How many get one, and what keeps the number from falling below zero?

<details><summary>Answer</summary>

Ten get a yes, two a 409, "sold out":

```text
$ python3 answers.py 3
answers: [200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 409, 409]
   orders.db    []
   stock.db     [('kettle', 0)]
   payments.db  []
```

Two things protect the shelf. The lock and the transaction let one request at a time to the fridge, and the rule `CHECK (left >= 0)` in the table refuses the eleventh. `checkout` can't do this check itself: between its question "how many are left?" and its "take one", eleven others can be faster. The decision belongs to the owner of the data.

</details>

**4. One question, two databases.** Write a query that shows for each order what was paid. Orders are in `orders.db`, payments in `payments.db`. What happens with an order that comes in between your two questions?

<details><summary>Answer</summary>

```text
$ python3 answers.py 4
joined in the program: [(1, 'PAID', 1990), (2, 'PAID', 1990)]
an order in between:   [(1, 'PAID', 1990), (2, 'PAID', 1990), (3, 'PENDING', None)]
```

There's no `JOIN` across two services, so the program reads both lists and joins them by number. Order 3 came in after the payments had been read. It shows up without a payment, and that isn't a mistake in the data, only two different moments. A report must be able to say "not known yet" instead of "unpaid". The function `question` in `answers.py` shows how it's done.

</details>

The other programs of this page print its tables: `sizing.py` (`chain`, `pipeline`, `invoice`, `scaling`), `order_trace.py` (`good`, `late`, `silent`) and `wire.py`.

# Reference
What people get wrong, the sums, the words and the sources, to look things up.

<a id="rf-38"></a>
## `RF-38` What People Get Wrong
<!-- Reference | To look things up | Nine sentences that sound right -->
| People say | It's rather like this |
|---|---|
| "Microservices are faster." | Each single request gets slower, by about 0.5 ms per call. What can get faster is the way of a change to the customers |
| "They make us reliable." | A chain of seven at 99.9 % has 99.3 %. They get more reliable only with limits, plans B and notes |
| "We have twelve small programs, so we have microservices." | The test is whether each can be released alone. If not, it's one program with a network in it |
| "A service should be small." | It should have one owner and one reason to change. The number of lines doesn't matter |
| "Shared database first, we'll split it later." | The shared table is the tray. Later never comes, because everybody reads it by then |
| "The call timed out, so it failed." | Nobody knows. Ask again with the same key |
| "The network is slow, that's the problem." | In Maré's order it's less than 1 % of the time. It hurts in loops |
| "We need them so that we can scale." | Copies of one big program scale very well. Services help if the parts need very different things |
| "Amazon gave them up." | One team rebuilt one tool that looped over the network. Its report says "on a case-by-case basis" |

<a id="rf-39"></a>
## `RF-39` Formulas & Glossary
<!-- Reference |  | The sums of the page with one worked example each -->
| Formula | Example |
|---|---|
| availability of a chain = a₁ × a₂ × … × aₙ, if they fail independently | 0.999⁷ = 99.302 % |
| minutes down a month = (1 − availability) × 43,200 | 0.00698 × 43,200 = 301 |
| share of chains with a slow part = 1 − (1 − p)ⁿ | 1 − 0.99⁴ = 3.9 % |
| capacity of a pipeline = working minutes / (release + share of bad ones × repair) | 2,400 / (30 + 0.05 × 120) = 67 a week |
| wait in front of it = rate × mean of (duration²) / (2 × (1 − busy)) | (60 / 2,400) × 1,980 / (2 × 0.1) = 247.5 min |
| people for services = n × hours of care / 40 + platform | 12 × 4 / 40 + 3 = 4.2 |
| possible pairs = n × (n − 1) / 2 | 12 × 11 / 2 = 66 |
| chance of a release by accident in a window = 1 − e^(−rate × window) | 1 − e^(−5/40 × 1) = 12 % |

The wait formula is named after Pollaczek and Khinchine. It assumes that changes arrive at random times and are released one by one in their order.

| Word | Everyday picture | Exactly |
|---|---|---|
| **Contract, API** | the menu at the front | the requests that a service promises to understand, and the form of its answers |
| **Compensation** | money back for the soup | a new step that makes up for an earlier commit |
| **Saga** | a plan with a way back for each step | a chain of commits in several databases, with compensations |
| **Idempotent** | "8001, once more?" | doing it twice has the same effect as doing it once |
| **Trace, span** | the slip with a time stamp from each stand | the record of one request through all services, and one piece of work in it |
| **Version skew** | two kinds of tray in one hall | old and new versions that are alive at the same time |
| **Expand and contract** | shelves that take both trays, for a month | understand both, change over, remove the old |
| **Gateway, domain** | the counter of a street | one door to a group of services |
| **Modular monolith** | one kitchen with clear corners | one program with checked borders inside |
| **Distributed monolith** | the Tuesday of the trays | services that can only be released together |

**A short history**: 1968 Conway's law. 2006 Werner Vogels tells how Amazon went from one big program to services in about five years. 2014 Lewis and Fowler describe the style and make its name known. 2018 Segment joins 140 services into one again. 2020 Uber puts a map over 2,200 services. 2023 Google researchers propose to write one program and let the machine cut it.

<a id="rf-40"></a>
## `RF-40` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | James Lewis, Martin Fowler, "Microservices", 25 March 2014 [link](https://martinfowler.com/articles/microservices.html) | `read` |
| <a id="r2"></a>2 | "A Conversation with Werner Vogels", ACM Queue 4(4), 30 June 2006 [link](https://queue.acm.org/detail.cfm?id=1142065) | `read` |
| <a id="r3"></a>3 | Jessica Tai, "The Great Migration: from Monolith to Service-Oriented", QCon San Francisco, 6 November 2018, transcript [link](https://www.infoq.com/presentations/airbnb-soa-migration/). Slides, with the period of the 15 hours and the lines of code [link](https://qconsf.com/sf2018/system/files/presentation-slides/qconsf18_-_airbnbs_great_migration_-_jessica_tai.pdf) | `read` |
| <a id="r4"></a>4 | Jack Li, "Successfully Merging the Work of 1000+ Developers", Shopify Engineering, 14 November 2019 [link](https://shopify.engineering/successfully-merging-work-1000-developers) | `read` |
| <a id="r5"></a>5 | Backstage, "Descriptor Format of Catalog Entities", documentation, read in December 2026 [link](https://backstage.io/docs/features/software-catalog/descriptor-format) | `read` |
| <a id="r6"></a>6 | Martin Fowler, "Monolith First", 3 June 2015 [link](https://martinfowler.com/bliki/MonolithFirst.html) | `read` |
| <a id="r7"></a>7 | Kanev et al., "Profiling a Warehouse-Scale Computer", ISCA 2015 [link](https://research.google.com/pubs/archive/44271.pdf) | `read` |
| <a id="r8"></a>8 | Ghemawat et al., "Towards Modern Development of Cloud Applications", HotOS 2023 [link](https://sigops.org/s/conferences/hotos/2023/papers/ghemawat.pdf) | `read` `exp` |
| <a id="r9"></a>9 | W3C, "Trace Context", Recommendation, 23 November 2021 [link](https://www.w3.org/TR/trace-context/) | `read` |
| <a id="r10"></a>10 | Melvin E. Conway, "How Do Committees Invent?", Datamation, April 1968 [link](http://www.melconway.com/Home/Committees_Paper.html) | `read` |
| <a id="r11"></a>11 | Monzo, "How we run migrations across 2,800 microservices", 26 August 2024 [link](https://monzo.com/blog/how-we-run-migrations-across-2800-microservices) | `read` |
| <a id="r12"></a>12 | Adam Gluck, "Introducing Domain-Oriented Microservice Architecture", Uber Engineering, 23 July 2020 [link](https://www.uber.com/blog/microservice-architecture/) | `read` |
| <a id="r13"></a>13 | Huye, Shkuro, Sambasivan, "Lifting the veil on Meta's microservice architecture", USENIX ATC 2023 [link](https://www.usenix.org/system/files/atc23-huye.pdf) | `read` |
| <a id="r14"></a>14 | Alexandra Noonan, "Goodbye Microservices: From 100s of problem children to 1 superstar", Segment, 10 July 2018, archived first version [link](https://web.archive.org/web/20180711170129/https://segment.com/blog/goodbye-microservices/) | `read` |
| <a id="r15"></a>15 | Marcin Kolny, "Scaling up the Prime Video audio/video monitoring service and reducing costs by 90%", 22 March 2023, archived copy [link](https://web.archive.org/web/20240104065626/https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90) | `read` |
| <a id="r16"></a>16 | OpenTelemetry protocol, `trace.proto` at v1.7.0 [link](https://raw.githubusercontent.com/open-telemetry/opentelemetry-proto/v1.7.0/opentelemetry/proto/trace/v1/trace.proto) | `read` |
| <a id="r17"></a>17 | Zhang et al., "Understanding and Detecting Software Upgrade Failures in Distributed Systems", SOSP 2021 [link](https://dl.acm.org/doi/pdf/10.1145/3477132.3483577) | `read` |
| <a id="r18"></a>18 | Stripe, "Place a hold on a payment method", documentation, read in December 2026 [link](https://docs.stripe.com/payments/place-a-hold-on-a-payment-method) | `read` |
| <a id="r19"></a>19 | Calvin French-Owen, "Centrifuge: a reliable system for delivering billions of events per day", Segment, 23 May 2018 [link](https://segment.com/blog/introducing-centrifuge/) | `read` |
| <a id="r20"></a>20 | Joab Jackson, "Return of the Monolith: Amazon Dumps Microservices for Video Monitoring", The New Stack, 4 May 2023, archived copy [link](https://web.archive.org/web/20230601014314/https://thenewstack.io/return-of-the-monolith-amazon-dumps-microservices-for-video-monitoring/) | `read` |
