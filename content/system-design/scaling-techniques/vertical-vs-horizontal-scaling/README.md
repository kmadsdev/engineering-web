<!-- AD-07.68 | deep | M -->
# Vertical vs Horizontal Scaling
`AD-07.68` [System Design](../../README.md) › Scaling & Caching › Scaling Techniques · about 65 minutes

More people come than your computer can serve. You can buy a larger computer (vertical scaling, "up"), or a second one beside it (horizontal scaling, "out"). The first way changes nothing in your program until there's no larger computer for sale. The second way changes the program. After this page you can say which way fits which part of a system, compute what each one costs, find the part that no second machine makes faster, and build a small shop that loses a shopping cart and gets it back.

**Needs**: [Back-of-the-Envelope Math](../../capacity-estimation/back-of-the-envelope-math/README.md). **Leads to**: [Stateless vs Stateful Services](../../core-trade-offs/stateless-vs-stateful-services/README.md), [Universal Scalability Law](../../../reliability-performance/performance-laws/universal-scalability-law/README.md), [Choosing a Shard Key](../../../distributed-systems/shard-operations/choosing-a-shard-key/README.md), [Functional Partitioning](../functional-partitioning/README.md), [Rightsizing](../../../cloud/finops/rightsizing/README.md), [Static Content Offloading](../static-content-offloading/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Larger Bus</a></td><td>What a larger bus solves, and the three things that end this road</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Three Buses & One Bag</a></td><td>Why the second bus changes the trip for the passengers</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Gate at the Beach</a></td><td>Why the twenty-first bus brings nobody</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Bus Line to Computer</a></td><td>Which part of a web shop is the bus, the bag, the room and the gate</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Up -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Up</h3>
    <h8>Swap the bus</h8></td>
    <td nowrap><code>UP-05</code></td><td><a href="#up-05">Scaling Up Step by Step</a></td><td>How a database moves to a larger machine with seconds of downtime</td></tr>
    <tr><td nowrap><code>UP-06</code></td><td><a href="#up-06">Price per Core</a></td><td>Where twice the machine costs twice the money, and where it doesn't</td></tr>
    <!-- Out -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Out</h3>
    <h8>More buses</h8></td>
    <td nowrap><code>HS-07</code></td><td><a href="#hs-07">Load Balancer & Identical Servers</a></td><td>What shares out the work, and what happens when a server dies</td></tr>
    <tr><td nowrap><code>HS-08</code></td><td><a href="#hs-08">Where the Cart Lives</a></td><td>Four places for state, and what each loses when a server dies</td></tr>
    <tr><td nowrap><code>HS-09</code></td><td><a href="#hs-09">Replicas & Shards</a></td><td>Two ways for a database to be many, one for reads and one for writes</td></tr>
    <tr><td nowrap><code>HS-10</code></td><td><a href="#hs-10">Up or Out</a></td><td>Which way for which part, in one picture</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- The Lost Cart -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Lost Cart</h3>
    <h8>Second by second</h8></td>
    <td nowrap><code>SM-11</code></td><td><a href="#sm-11">Lost Cart in Slow Motion</a></td><td>Ines, three servers and a towel, with measured times</td></tr>
    <tr><td nowrap><code>SM-12</code></td><td><a href="#sm-12">Two Requests, One Cookie</a></td><td>The bytes of the same visitor on two servers, and the cookie that ties her to one</td></tr>
    <!-- Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>The gate</h8></td>
    <td nowrap><code>LI-13</code></td><td><a href="#li-13">The Part That Can't Be Divided</a></td><td>Two formulas for the same gate: many trips, and one job</td></tr>
    <tr><td nowrap><code>LI-14</code></td><td><a href="#li-14">One Counter, Eight Cores</a></td><td>How more cores make a program slower inside a single machine</td></tr>
    <tr><td nowrap><code>LI-15</code></td><td><a href="#li-15">What Stays Single in PostgreSQL</a></td><td>Five gates of a large database that no larger machine opens</td></tr>
    <!-- Fleet & Money -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fleet & Money</h3>
    <h8>Many small or few large</h8></td>
    <td nowrap><code>FL-16</code></td><td><a href="#fl-16">Size of a Server & Price of a Spare</a></td><td>Why 8 vCPUs is the cheapest size here, and when it isn't</td></tr>
    <tr><td nowrap><code>FL-17</code></td><td><a href="#fl-17">Four Years of One Database</a></td><td>When to buy the next size, and when to start cutting</td></tr>
    <tr><td nowrap><code>FL-18</code></td><td><a href="#fl-18">What One Database Gave for Free</a></td><td>Six promises that end with the second primary</td></tr>
    <tr><td nowrap><code>FL-19</code></td><td><a href="#fl-19">One Family, Fifty Times the Speed</a></td><td>Where scaling up comes from</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three companies</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Let's Encrypt Buys a Larger Bus</a></td><td>How one machine for 235 million websites was swapped in 2020</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Notion Cuts Its Database</a></td><td>Five minutes of downtime after months of work, and what they'd do sooner</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Stack Overflow Needs One and Runs Nine</a></td><td>209 million requests a day on 27 servers, and one web server would do</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Start here</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Shop in Five Steps</a></td><td>From a cart in memory to three servers of which one may die</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It</a></td><td>Lose a cart for good, and buy a third server for nothing</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four tasks from easy to hard, with answers that ran</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas & Glossary</a></td><td>The seven sums and the words of this page</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A bus line to the beach. No computer needed.

<a id="id-01"></a>
## `ID-01` A Larger Bus
<!-- The Idea | A scene | What a larger bus solves, and the three things that end this road -->
A small bus line runs from a town to the beach. It has one bus with 50 seats, and a trip there and back takes an hour. So it can bring 50 people an hour to the beach. In spring that's plenty.

In July 120 people want to go every hour.

![One bus with 50 seats. Beside it stand 50 people in green who get a seat, and 70 in gray who have to wait](./figures/stop.svg)
*Figure 1: The bus isn't broken and the driver isn't slow. There are simply more people than seats.*

The first idea is the simple one: **a larger bus**. The driver stays, the timetable stays, the stop stays. The passengers notice nothing, except that they get a seat. No other solution is this easy, and that's why it's a good first one.

![Four buses of growing size. 50 seats cost price 1, 100 seats price 2, 150 seats are a special build at price 4.5, and the bus with 200 seats doesn't fit under the bridge](./figures/larger.svg)
*Figure 2: At first twice the seats cost twice the money. Then the special builds begin, and after them comes the bridge.*

A bus with 100 seats costs exactly twice as much as one with 50. That's a fair price, but 120 people want to go. A bus with 150 seats is a special build. It has three times the seats and costs four and a half times the money. And after that one the road ends, because anything larger doesn't fit under the bridge.

Two more things come with a single large bus. On the day on which the old bus is swapped for the new one, the line doesn't run. And then there's this day:

![A red double-decker bus is pulled along a wintry street by a tow truck](./figures/towed-bus.jpg)
*Figure 3: The day on which one large bus is the whole line. Nobody travels, however many seats it has. Photo: elysia, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Double_decker_bus_being_towed_in_Ottawa.jpg). Scaled down.*

<a id="id-02"></a>
## `ID-02` Three Buses & One Bag
<!-- The Idea |  | Why the second bus changes the trip for the passengers -->
The second idea: **three buses** like the old one. One leaves every 20 minutes. Together they have 150 seats an hour for 120 people, so four of five seats are taken and there's a little room. They cost three times the price of one bus, not four and a half. And if one breaks down, the other two still bring 100 of the 120.

But three buses aren't one bus with more seats. Each one needs a driver of its own, whether it's full or empty. And somebody has to share out the people, or 120 of them crowd round the first door while two buses drive half empty. That's Tom. He makes the timetable, at the stop in town and at the beach, and sends each group to the bus whose turn it is: bus 1, bus 2, bus 3, bus 1 again.

Then there's Ines. For years she's had a habit: in the morning she leaves a bag with dry clothes on the rack in the bus. She doesn't need it at the beach, only on the way home. With one bus that always worked.

![Four pictures. At 9:20 Ines puts her bag on the rack in bus 2. At 17:00 she gets into bus 3, and the rack is empty. At 17:20 bus 1 has no bag either. At 17:40 bus 2 comes, and the bag is there](./figures/bag.svg)
*Figure 4: Nothing was stolen and no bus is broken. The bag lies in one of three buses, and Tom doesn't know in which.*

Look at what has gone wrong. Each bus does its work well, and so does Tom. The trouble is a thing that *one* bus keeps for Ines while *any* bus may come for her. And if bus 2 breaks down at noon, her bag goes to the workshop with it.

Tom could remember that Ines belongs to bus 2, and send her there each time. That helps until bus 2 is full, or in the workshop. The better cure is to keep no bags in buses at all:

![Beside the beach stop there's a room with shelves for bags. Ines takes her bag from it and gets into the next bus, bus 3 at 17:00. Buses 1 and 2 come later](./figures/room.svg)
*Figure 5: The buses keep nothing now. So they're all alike, and Ines takes whichever comes next.*

The line rents a small room at the beach stop. In the morning Ines takes her bag out of the bus and leaves it there, and in the evening she fetches it. Now it doesn't matter which bus comes, whether there are three or seven, or whether one of them is in the workshop. In return there's a new thing that must never be closed: the room.

<a id="id-03"></a>
## `ID-03` Gate at the Beach
<!-- The Idea |  | Why the twenty-first bus brings nobody -->
The beach becomes famous. The line buys a fourth bus, a tenth, a fifteenth. Each new one brings another 50 people an hour. Then it buys a twenty-first, and not one more person arrives.

![Four full buses wait in front of a gate that lets one bus pass every three minutes. Bus 20 has just passed](./figures/gate.svg)
*Figure 6: Before this gate, more buses mean more people. From the twenty-first on they only mean a longer line.*

At the entrance of the car park there's a gate. It opens for one bus, closes, and opens for the next. That takes 3 minutes. An hour has 60, so 20 buses an hour can pass, with 20 × 50 = 1,000 people. The twenty-first bus stands in line, with a driver and fuel and 50 passengers.

With one bus nobody had ever noticed the gate. It's busy for 3 minutes of each trip of 60, and that's 5 %. But this small part can't be shared out: there's one gate, and all buses need it. **The part that can't be divided decides how far you get**, and not the number of buses. To go further, somebody has to make the gate faster, build a second gate, or put more people into each bus that passes.

<a id="id-04"></a>
## `ID-04` From Bus Line to Computer
<!-- The Idea |  | Which part of a web shop is the bus, the bag, the room and the gate -->
A web shop runs on a computer that does nothing but answer visitors. It's called a server. It can work for a certain number of people at once, as a bus has a certain number of seats. When more come, they wait, and in the end they give up.

Then the shop has the same two ways. It can move to a larger computer. The program stays as it is, it only runs on more parts of the same kind. Or it can put a second and a third computer beside the first. Then something has to share out the visitors, and the shopping cart is Ines's bag: if the first computer keeps it in its own memory, the second one shows an empty cart.

| Word | At the beach line | In plain words |
|---|---|---|
| **Scaling up**, or vertical | a larger bus | one computer is swapped for a stronger one |
| **Scaling out**, or horizontal | more buses | more computers of the same kind, side by side |
| **Server** | a bus | a computer that works for many visitors |
| **Load balancer** | Tom at the stop | it decides which server gets the next visitor |
| **State** | the bag | what has to be remembered from one click to the next |
| **Shared store** | the room for bags | one place outside the servers where state is kept |
| **Spare** | a fourth bus that isn't needed today | what you pay so that a breakdown hurts nobody |
| **Bottleneck** | the gate | the part through which everything has to go, one after the other |

**Where the picture stops being true.** Bags are heavy, so Ines's bag is in one place at a time. A cart in a computer can be copied, and that's a way out that a bus line doesn't have. It's also a new kind of trouble, because two copies can differ. Buses keep to a timetable, but visitors click when they like. So in a computer the line at the gate begins earlier, long before the twentieth bus. A bus takes an hour for its trip, but a server answers in a fraction of a second, so a server that breaks takes many visitors' work with it at once. And the largest computers that can be rented are far beyond a bus of three times the size: they're more than a hundred times as strong as an ordinary small one.

**Where you've met it.** A supermarket that opens a second checkout scales out, and a baker who buys a larger oven scales up. When your phone is too slow, you buy a faster phone and not a second one, because your photos and your habits live in one. And if a website ever forgot your cart or asked you to log in again in the middle of a visit, you may have been sent to another bus.

**In one breath**: if one computer isn't enough, you can take a larger one or several. The larger one is simple and changes nothing, but it ends somewhere, and when it breaks everything stands still. Several go further and survive a breakdown, but then nothing may be kept in just one of them, somebody has to share out the visitors, and whatever can't be divided decides how far you get.

How large is the largest computer, what does it cost, and what exactly has to change in the program for the second one?

# Level 2: How it works
The bus line is now a web shop called Maré. On the strongest evening of an ordinary week it doesn't have 120 people an hour but 9,000 page views a second.

The words of this level:

- **Core**: the part of a processor that computes. A core does one thing at a time, so 8 cores do 8 things at a time. They're the seats of the bus.
- **vCPU**: the unit in which cloud providers rent out cores. On many machines two vCPUs share one real core [[21]](#r21), so the second one brings less than the first. Where this page says "8 vCPUs busy", it counts as the bill does.
- **Memory** (GiB, about a billion bytes): what a computer can keep at hand while it runs. After a restart it's empty.
- **Disk**: keeps data when the power is off. It's far slower than memory, so what's needed often is kept in both.
- **Process**: a program that's running, with its own memory. Two processes can't see each other's.
- **Database**: a program that keeps data so that it survives a restart, and answers questions about it. Maré uses PostgreSQL. The data lies in tables, and one line of a table is a **row**, for example one order. A **read** looks at rows, a **write** adds or changes some.
- **Commit**: the moment from which a change in the database counts and survives a crash. All changes up to it are one **transaction**: either all of them happen or none.
- **Cookie**: a small text that a website gives your browser. The browser sends it back with each click, and that's how the shop knows that it's you again.
- **Lock**: a sign "occupied" on a piece of data. While one program changes it, all others that want to change it have to wait.
- **Cache**: a store for copies that are needed often, so that nobody has to fetch or compute them again. Redis is a widely used program for that. It keeps its data in memory and all servers can ask it.
- **Index**: a sorted list beside a table, like the one at the end of a book. With it the database finds a row without reading all of them.
- **Stateless**: a server that keeps nothing between two clicks. Any other server could answer the next one.

![Visitors come to the load balancer, which sends them to one of three web servers. The servers ask the shared store for carts and one large database for orders](./figures/parts.svg)
*Figure 7: The web servers in the middle are the buses, and there are many small ones. The database on the right is one large machine. Most systems use both ways at once.*

One click on "my cart" goes like this:

1. The browser sends the click with its cookie to the **load balancer**. That's the only address that the world knows.
2. The balancer picks the server whose turn it is, and passes the click on.
3. The server knows nothing about this visitor. It reads the name in the cookie and asks the **shared store** for the cart.
4. It asks the **database** for what has to be right and has to last, such as prices and orders. Then it builds the page, sends it back, and forgets everything.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Page views on the strongest evening of an ordinary week | 9,000/s | set |
| Work per page on a web server | 8 ms of one vCPU, so 9,000 × 0.008 = 72 vCPUs busy | set, calc |
| How full web servers may be | 60 %, so 72 / 0.6 = 120 vCPUs are needed | set, calc |
| What each machine needs for itself | 0.5 vCPU for its operating system and its monitoring | set |
| Orders | 1 million a day. 46/s on the strongest evening of an ordinary week, 116/s on Black Friday, the yearly peak | set |
| Work of the database at that yearly peak | 16 vCPUs busy, searches and lists of all visitors included | set |
| How full the database may be then | 50 % | set |
| Growth | everything doubles each year, and today is year 2 | set |
| Database machines | two of the same size: one works, one follows as its copy | set |
| Price of a machine with 8 vCPUs and 64 GiB | $0.529 an hour | Azure, East US, December 2026 [[1]](#r1) |
| An hour of an engineer | $100 | set |
| One question to the shared store | 0.25 ms | set |
| Of the database's 16 busy vCPUs | 12 with reads, 4 with writes | set |
| A commit in the database | 5 ms | set |
| Transactions that write | 20 per order, for the order itself, the cart, stock and visits | set |
| Copying a database | 1 GB/s | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Machines aren't filled to 100 %, because lines get long well before that, as at a till where one customer comes just as another one leaves. The database gets more room, 50 %, because it can't be made larger within minutes. And since the load doubles each year, a machine that's half full at this year's peak would be completely full at the next one.

<a id="up-05"></a>
## `UP-05` Scaling Up Step by Step
<!-- Up | Swap the bus | How a database moves to a larger machine with seconds of downtime -->
Scaling up means that the same program gets more seats. First comes the question which seats are missing, because a machine has four kinds: vCPUs, memory, disk and network. A larger machine helps only with the one that's full.

| What's full | How it shows | What a larger machine does |
|---|---|---|
| vCPUs | busy over 70 or 80 % for many minutes | more work at a time |
| Memory | the database reads from disk what it used to have at hand | more data stays at hand |
| Disk | reads and writes wait for each other | often nothing: larger disks are a separate order, though small machines may use only a part of a fast one |
| Network | the line is full of bytes, vCPUs are bored | larger machines come with a wider line |
| None of them | everything's idle, and pages are slow | nothing at all. Somebody waits for a lock or for another service |

Then comes the swap, the day on which the line doesn't run. Azure rents out [virtual machines](../../../cloud/compute/virtual-machines/README.md), slices of a real computer that look like whole ones, and says of them: if one is running, changing its size causes a restart [[2]](#r2). For a web server that's no event. For a database it's minutes without a shop, and after the restart its memory is empty.

So nobody swaps the bus that's carrying people. You let the new one drive behind it for a while:

```mermaid
sequenceDiagram
    autonumber
    participant S as Web servers
    participant A as Old database<br/>32 vCPUs
    participant B as New database<br/>64 vCPUs
    A->>B: a full copy, for hours
    A->>B: every new change, all the time
    Note over S,A: Now: writes stop for a moment
    A->>B: the last changes
    Note over B: This one takes over
    S->>B: reads and writes go on
```
*Figure 8: The new machine drives behind the old one until both hold the same. The hours lie in steps 1 and 2, and the pause only between the note and step 4.*

Two things belong to the switch that a picture doesn't show. The old database is stopped for good, so that no server can go on writing there. And the new one has to be warmed up before, because its memory holds only what the *changes* touched, not what visitors read. If it takes over cold, nearly every question goes to the disk at first. So it gets a part of the reads some hours before, or the most used tables are loaded on purpose, in PostgreSQL with `pg_prewarm` [[20]](#r20).

The copy that follows is called a **replica**, and the database that takes the writes is the **primary**. The line stands still only between the moment when writes stop and step 4, for seconds (**typ**). The order matters, because the copy normally follows a little behind. PostgreSQL first makes a change count on the primary, and only then sends it on [[3]](#r3). If the replica took over while a few changes were still on their way, those would be missing. So the writes stop first, then the last changes arrive, and only then does the replica take over.

<a id="up-06"></a>
## `UP-06` Price per Core
<!-- Up |  | Where twice the machine costs twice the money, and where it doesn't -->
Up to a certain size, a larger machine isn't more expensive per seat. Many people believe that it is, so here's a real price list. All rows are machines that you could rent from Microsoft's cloud, Azure, in December 2026, by the hour, without a contract. The names are Azure's. The first number in them is the number of vCPUs.

```text
$ python3 money.py prices
size            vCPU  memory GiB   $/hour  $ per vCPU  against E8s
E2s_v6             2          16    0.132      0.0660        1.00x
E4s_v6             4          32    0.265      0.0663        1.00x
E8s_v6             8          64    0.529      0.0661        1.00x
E16s_v6           16         128    1.058      0.0661        1.00x
E32s_v6           32         256    2.117      0.0662        1.00x
E64s_v6           64         512    4.234      0.0662        1.00x
E96s_v6           96         768    6.350      0.0661        1.00x
E128s_v6         128       1,024    8.467      0.0661        1.00x
E192is_v6        192       1,832   13.971      0.0728        1.10x
M416s_6_v3       416       5,696   55.301      0.1329        2.01x
M832is_16_v3     832      15,200  163.856      0.1969        2.98x
M896ixds_32_v3   896      30,400  410.400      0.4580        6.93x
```

By hand, for the first and the seventh row: $0.529 / 8 = 6.6 cents per vCPU and hour, and $8.467 / 128 = 6.6 cents. Sixteen times the machine costs sixteen times the money, to a tenth of a percent.

![Bars of the price per vCPU. 6.6 cents for machines with 8, 32 and 128 vCPUs, 7.3 cents at 192, then 13.3 at 416, 19.7 at 832 and 45.8 at 896](./figures/prices.svg)
*Figure 9: The price per vCPU is flat for as long as the machine is an ordinary one. The largest of the family costs 10 % more per vCPU, and the special builds cost two to seven times as much. Drawn from the output of `money.py prices`.*

What the list says:

- **From 2 to 128 vCPUs** size is free of charge. The choice between one large machine and many small ones isn't a question of the price list there.
- **At 192** the family ends. A machine of this size is the only one on its computer at the provider [[22]](#r22).
- **A vCPU isn't a core.** Of the series before this one Azure says that its processors run hyper-threaded, so two vCPUs share one core [[26]](#r26). The page of this series doesn't mention it.
- **Above it** come machines built for databases that keep everything in memory. The last one has 30,400 GiB. Part of the high price per vCPU pays for that memory: the last row has 34 GiB per vCPU instead of 8. But per GiB it's still 1.6 times as expensive as the first row, 1.35 cents against 0.83 (**calc**).

This is one provider and one family. Other lists have other steps, but the question to put to each of them is the same: up to which size is the price flat, and what's the largest?

Sources: [[1]](#r1)[[4]](#r4)[[5]](#r5)[[6]](#r6)

<a id="hs-07"></a>
## `HS-07` Load Balancer & Identical Servers
<!-- Out | More buses | What shares out the work, and what happens when a server dies -->
Tom's job is done by a program, the load balancer. The simplest rule is his: one after the other, in turn. It's called *round robin*. It works well if all servers are equal and all clicks cost about the same. Other rules send the next click to the server with the fewest open ones. They're compared in [Balancing Algorithms](../../../networking/load-balancing/balancing-algorithms/README.md).

Tom also sees when a bus is missing. The balancer has to ask: every few seconds it calls each server, "are you there?". A server that doesn't answer several times gets no more visitors. Until then some clicks run into it and fail. How often to ask and when to believe the silence is the subject of [Load Balancer Health Checks](../../../networking/load-balancing/load-balancer-health-checks/README.md).

For Maré's evening 120 vCPUs are needed. With servers of 8, each has 7.5 left for the shop, so it takes 120 / 7.5 = 16. One more is the spare: 17 servers, 136 vCPUs, 17 × $0.529 = $8.99 an hour. What does that buy?

| | One machine with 128 vCPUs | Two of them | 17 servers with 8 |
|---|---|---|---|
| Price per hour | $8.47 | $16.93 | $8.99 |
| One machine dies | no shop | the other one goes on | the other 16 go on |
| A new version of the program | the shop is closed for the restart | one after the other | one after the other |
| Black Friday, 2.5 times as many visitors | not enough: 303 vCPUs are needed | four, with the spare | 42 servers for a week, then back to 17 |

The last row is worth a second look. Out also means *back in again*. 116 orders/s instead of 46 are 2.52 times the evening, and the page views are assumed to grow as much. 72 × 2.52 = 182 busy vCPUs need 303, and that's 41 servers of 7.5, or 42 with the spare (**calc**). They're rented for the week and given back.

So for web servers the answer is nearly always "out", and with two servers from the first day on. Not because one couldn't carry the load, but because one can die. The price for this freedom is the next topic.

<a id="hs-08"></a>
## `HS-08` Where the Cart Lives
<!-- Out |  | Four places for state, and what each loses when a server dies -->
A web server may be one of many only if it keeps nothing. Everything that Ines would miss in another bus has to go somewhere else: carts, logins, half-filled forms, uploaded files, the count of wrong passwords. There are four places for it.

| Place | How it works | When a server dies | Price |
|---|---|---|---|
| **Memory of one server**, any server answers | the bag on the rack | the cart is gone, and until then it's there on one click in three | wrong from the second server on |
| **Memory of one server, and always that server** ([sticky sessions](../../../networking/load-balancing/sticky-sessions/README.md)) | the balancer writes the server's name into a cookie | a third of the visitors lose their carts | servers fill unevenly, and none can be taken away without a loss |
| **In the cookie** | the browser carries the bag | nothing is lost | a browser needs to accept only 4 KB for each cookie [[7]](#r7), it travels with every click, and it needs a signature, a number that only the shop can compute, so that a changed cookie is noticed |
| **Shared store** | the room at the stop | nothing is lost | one more call per click, 0.25 ms (**set**), and one more thing that must not fail |

The shared store is the usual choice: Redis, or a table in the database. Sticky sessions aren't wrong as such: a server may well keep a *copy* of something that it can fetch again. The mistake is to keep there what exists nowhere else.

The harder finds aren't carts. They're a file on the server's own disk, a list in memory that prevents double work, and a job that runs at midnight, now on 17 servers at once. So before the second server starts, somebody reads the program with three questions. What does it keep in memory after an answer has been sent? Which files does it write to its own disk? What does it start by itself, by the clock? [Stateless vs Stateful Services](../../core-trade-offs/stateless-vs-stateful-services/README.md) goes through all of them.

<a id="hs-09"></a>
## `HS-09` Replicas & Shards
<!-- Out |  | Two ways for a database to be many, one for reads and one for writes -->
Nobody can put Maré's orders into a room at the stop, because the orders database *is* the room. It consists of state. It can be many machines all the same, in two ways that solve different problems.

![On the left a primary with two replicas, all with the customers 1 to 9. On the right two shards, one with the customers 1 to 4 and one with 5 to 9](./figures/replicas-shards.svg)
*Figure 10: Replicas hold the same rows several times and help with reading. Shards hold each row once and help with writing too.*

- **Replicas** are copies. Every machine has all rows. Reads can be shared out, writes can't: each write has to be done on the primary *and* on every copy. A copy also lags behind a little, so somebody who has just ordered may not see the order yet.
- **Shards** are parts. Each machine has some of the customers and all that belongs to them. Reads and writes are both shared out. But the database can no longer do everything in one step that touches two customers.

By hand, for a primary with 16 busy vCPUs, 12 of them with reads and 4 with writes (**set**):

| | Work on each machine | Together |
|---|---|---|
| Primary alone | 12 + 4 = 16 | 16 |
| Three machines with all rows | 12 / 3 + 4 = 8 | 24 |
| Three shards | 16 / 3 = 5.3 | 16 |
| Very many machines with all rows | never below 4 | grows with each one |

The writes are the gate of the replicas: every machine has to do all of them. The rule by which rows go to shards is a decision for years, see [Choosing a Shard Key](../../../distributed-systems/shard-operations/choosing-a-shard-key/README.md).

<a id="hs-10"></a>
## `HS-10` Up or Out
<!-- Out |  | Which way for which part, in one picture -->
The question isn't "up or out" for a system. It's asked for each part, and most systems end up like Figure 7: the part without state goes out, the part with state goes up for as long as that works.

```mermaid
flowchart TB
    A["A part is full"] --> B{"Can work be<br/>left out? Index,<br/>cache, slow query"}
    B -->|"yes"| C["Do that first"]
    B -->|"no"| D{"Does it keep<br/>state?"}
    D -->|"no"| E["Out: servers<br/>behind a balancer"]
    D -->|"yes"| F{"Are two larger<br/>sizes left?"}
    F -->|"yes"| G["Up, and plan<br/>a replica"]
    F -->|"no"| H{"Is it full<br/>of reads?"}
    H -->|"yes"| I["Replicas"]
    H -->|"no"| J["Shards: start<br/>the project now"]
```
*Figure 11: The first question is the cheapest one, and it's often forgotten. Shards stand at the end because they cost the most work.*

| | Up | Out |
|---|---|---|
| What changes in the program | nothing | state moves out, all steps across machines have to be thought through again |
| How fast it's done | hours | servers without state: minutes. A database: months |
| Where it ends | at the largest machine, 192 vCPUs in this family | at the part that can't be divided |
| When one machine dies | everything stands still, unless a replica waits | a part of the capacity is missing |
| Price of a spare | 100 %, a second one of the same size | 100 % divided by the number of machines needed |
| Price per vCPU | flat up to 128, then up to seven times as much | flat, plus what each machine needs for itself |
| Good for | databases, single long computations, young companies | web servers, workers, everything that has to survive a failure |

Why does the twenty-first bus really bring nothing, is that also true for programs, and what does the cart look like while it gets lost?

# Level 3: Under the hood
Ines's evening again in milliseconds, then the gate as a formula and as a measurement, down to 128 bytes that eight cores want at once. At the end stand the bills and three companies.

| For the measurements and products of this level | Value |
|---|---|
| Computer of all measurements | Apple M1 Max with 8 fast and 2 slow cores, macOS, Python 3.9 |
| Toy shop in `build/` | each click keeps a server busy for 20 ms (**set**), Ines clicks about every 130 ms |
| Versions | PostgreSQL 17, HAProxy 3.2 |

<a id="sm-11"></a>
## `SM-11` Lost Cart in Slow Motion
<!-- The Lost Cart | Second by second | Ines, three servers and a towel, with measured times -->
At 17:00 Ines stood in bus 3 and her bag was in bus 2. Here's the same evening in a program: three processes called server-1 to server-3, a balancer that takes them in turn, and a towel. A visitor named Otto was there before Ines, so she begins with server-2.

![Slow motion in nine steps. The towel goes into the memory of server-2. The next two clicks land on server-3 and server-1, where the cart is empty, and the fourth finds the towel again. Then the same clicks with a shared store: every server finds the towel](./figures/lost-cart.svg)
*Figure 12: In the first half the answer depends on whose turn it is. In the second half it doesn't. Times from one run each of `build/step3.py` and `build/step4.py`.*

| ms | Who | Carts in memory | Carts in the shared store | On the beach |
|---:|---|---|---|---|
| 0 | server-2 gets "add a towel" | writes it into its own memory | writes it into the store | 9:20, bus 2 |
| 141 | server-3 gets "show my cart" | **empty** | towel | 17:00, bus 3 |
| 283 | server-1 gets "show my cart" | **empty** | towel | 17:20, bus 1 |
| 411 | server-2 gets "show my cart" | towel | towel | 17:40, bus 2 |

(The times are those of the run with memory. The other run differs by a few milliseconds.)

This is the most confusing kind of error. Nothing is written into a log, because no server did anything wrong. The programmer tests with one server and never sees it. The visitor reloads the page, and the towel is back. "Sometimes my cart is empty" with N servers means: right on one click in N. When you hear "sometimes", ask how many servers there are.

There's a second danger that the picture doesn't show. If Ines adds sunscreen on server-3, there are two carts with her name. From then on no server is right, and there's nothing left that could tell which one is.

<a id="sm-12"></a>
## `SM-12` Two Requests, One Cookie
<!-- The Lost Cart |  | The bytes of the same visitor on two servers, and the cookie that ties her to one -->
What does the server know about Ines? Only what stands in the request. Here are both, byte by byte as they went over the line in the toy shop. `>` was sent, `<` came back.

```text
$ python3 wire.py
> POST /cart/towel HTTP/1.1
> Host: shop.example
> Cookie: visitor=ines
> Content-Length: 0
< HTTP/1.0 200 OK
< X-Served-By: server-2
< Content-Length: 5
<
< towel

> GET /cart HTTP/1.1
> Host: shop.example
> Cookie: visitor=ines
< HTTP/1.0 200 OK
< X-Served-By: server-3
< Content-Length: 7
<
< (empty)
```

- **`Cookie: visitor=ines`** is the same in both requests. The browser did everything right. A real shop puts a long random number there instead of a name, or anybody could be Ines.
- **`X-Served-By`** is the line that solves the riddle. The name is this page's own. The `X-` in front is an old habit for names that stand in no standard. Since 2012 the advice is to leave it out [[23]](#r23), but you'll still meet it everywhere. If each answer names its server, "sometimes" turns into "always on server-3".
- **No other line differs** between a visitor who has a cart and one who hasn't. HTTP itself remembers nothing. So the memory has to be somewhere, and the only question is where.

A balancer can tie Ines to a server. In HAProxy it takes one line for the rule and one word per server:

```text
backend shop
    balance roundrobin
    cookie SRV insert indirect nocache
    server server-1 10.0.0.1:8080 check cookie s1
    server server-2 10.0.0.2:8080 check cookie s2
    server server-3 10.0.0.3:8080 check cookie s3
```

The first answer then has one more line, `Set-Cookie: SRV=s2; path=/` [[24]](#r24), and the browser sends `Cookie: visitor=ines; SRV=s2` from then on. `insert` means that the balancer adds the cookie, and `indirect` that it takes it out again before the request goes to the server, so the program never sees it [[8]](#r8). `nocache` keeps a cache on the way from storing such an answer. Otherwise everybody who gets the page from there gets the cookie of server-2 too. That's Tom with a list. When server-2 dies and the checks have noticed it, the balancer sends Ines to another server, and the cart that only server-2 had is gone.

<a id="li-13"></a>
## `LI-13` The Part That Can't Be Divided
<!-- Limits | The gate | Two formulas for the same gate: many trips, and one job -->
Twenty buses can pass the gate, and the twenty-first can't. This rule has a formula, and a famous sister that's often mistaken for it. In both, *s* is the share of the time that can't be divided. For the bus it's 3 of 60 minutes, so s = 5 %.

- **Many separate trips.** Each bus is on its own, and they meet only at the gate. If they keep to a timetable and never meet there, each new bus brings its full share. N buses do N times the work, up to 1/s = 1 / 0.05 = 20. That's the best case. Clicks come at random, some meet at the gate, and then 20 machines give about 17 times.
- **One job for all.** Think of a bus company that moves house with N trucks. Somebody packs for 3 minutes, and the trucks can't start before that. The other 57 minutes are shared out. With 20 trucks it takes 3 + 57/20 = 5.85 minutes instead of 60, so it's 10.3 times as fast, and not 20.

The second one is [Amdahl's Law](../../../reliability-performance/performance-laws/amdahls-law/README.md), after a talk that Gene Amdahl gave in 1967. The talk has no formula, only the result for one case: the housekeeping in a program can't be divided, and that leaves room for five to seven times the speed [[9]](#r9). The formula was written down later: speedup = 1 / (s + (1 − s)/N). It has the same ceiling of 1/s, but it gets there far more slowly.

![Curves of the speedup for up to 60 machines. With 1 % undivided the curve reaches 38, with 5 % it reaches 15, with 10 % it stays below 9. The line for separate trips with a 5 % gate climbs straight to 20 and stays there. With random times it bends below that line and reaches 17 at 20 machines](./figures/limits.svg)
*Figure 13: The line with the kink is the bus line with a timetable. With random times the same gate takes its share earlier. A small share decides about a large number of machines. Computed with the formulas of `money.py gate`.*

```text
$ python3 money.py gate
machines   1 % job   5 % job  10 % job   5 % gate   the same, random times
       1       1.0       1.0       1.0          1          1.0
       2       2.0       1.9       1.8          2          2.0
       4       3.9       3.5       3.1          4          4.0
       8       7.5       5.9       4.7          8          7.8
      16      13.9       9.1       6.4         16         14.7
      20      16.8      10.3       6.9         20         17.3
      21      17.5      10.5       7.0         20         17.8
      32      24.4      12.5       7.8         20         20.0
      64      39.3      15.4       8.8         20         20.0
     100      50.3      16.8       9.2         20         20.0
    1000      91.0      19.6       9.9         20         20.0
```

The last column lets road and gate take random times. Around 20 machines it loses the most. From about 32 on it's back at the ceiling, because then somebody always stands in line and the gate never rests.

The last row is the sobering one. A thousand machines do a job with 5 % undivided work 19.6 times as fast as one. The nine hundred machines from 100 to 1,000 bring less than three machines' worth.

Does a real computer do this? Here 25 % can't be divided, so that the ceiling of 4 can be reached with 8 processes. Expected: 2.91 for the job with 8, by 1 / (0.25 + 0.75/8), and exactly 4 for the trips.

```text
$ python3 limits.py
processes  job 0 %  job 10 %  job 25 %  trips 10 %  trips 25 %
        1     1.00      1.00      1.00        1.00        1.00
        2     1.98      1.82      1.56        2.03        1.99
        4     3.56      3.02      2.27        3.73        3.83
        6     5.93      3.89      2.61        5.85        3.94
        8     6.24      4.13      2.56        6.31        3.89
```

![Measured points beside the two computed lines for a share of 25 %. The points of the trips lie close to the line that stops at 4, those of the single job on the curve that reaches 2.9](./figures/measured.svg)
*Figure 14: The points follow the formulas, a little below them. Lines computed, points measured by `limits.py`.*

The points lie a little low, most of all the job with 8 processes: 2.56 instead of 2.91. The column "job 0 %" shows why. There nothing is undivided, and 8 processes still aren't 8 times as fast. The cores share their memory, their power and the attention of the operating system. No formula with one number knows that. What happens when more machines make a system *slower* belongs to the [Universal Scalability Law](../../../reliability-performance/performance-laws/universal-scalability-law/README.md).

**First ask how fast one is.** Three researchers did that in 2015 with well-known systems that compute on many machines. They took the running times from the published papers and wrote the same computation as a plain program for one core of a laptop. The job: 20 rounds of PageRank, a way to rate pages by their links, over 1.5 billion connections between Twitter users [[10]](#r10).

| System | Cores | Seconds |
|---|---:|---:|
| Spark | 128 | 857 |
| GraphX | 128 | 419 |
| GraphLab | 128 | 249 |
| A plain program, data read from an SSD | 1 | 300 |
| The same with a better order of the data, in memory | 1 | 110 |

They named the measure **COST**: the number of cores that a system needs before it beats one good core. For some systems no published size was large enough. The systems had scaled well, and that was the trap: whatever wastes the same time on every machine scales beautifully. A curve that climbs says nothing until you know where it starts.

<a id="li-14"></a>
## `LI-14` One Counter, Eight Cores
<!-- Limits |  | How more cores make a program slower inside a single machine -->
A larger machine has more seats, but inside it there are gates too, which its cores can only pass one after the other. The smallest one is 128 bytes long.

A core doesn't work in main memory. It copies a piece into its own small store beside it, the cache, always a whole **cache line**: 128 bytes on this Mac, 64 on most servers. Many cores may read the same line at once. But a core that wants to *change* it must be the only one that has it. So the line moves: core 2 takes it from core 1, adds one, and core 3 already asks for it.

The program has threads, lines of work that run at the same time inside one process. All they do is add one, 20 million times each. Three versions: all threads count in one number, each has its own number in the same line, or each has a line to itself.

```text
$ python3 line.py
threads  one number  own number, same line  own line   (million a second, all threads together)
      1         329                    359       358
      2         151                    123       717
      4          59                     59      1311
      8          35                     37      2842
```

![Two lines on a log axis. With a line of its own each, the threads together get faster, from about 360 to about 2,800 million additions a second. With one shared number they get slower, from about 330 to under 40](./figures/line.svg)
*Figure 15: The same work and the same cores. The upper line is work that's really divided, and the lower one is a gate that gets narrower with every bus. Measured by `line.py`, each step up the grid is ten times as much.*

One thread alone needs about 3 ns for an addition. Eight threads at one number need almost 30 ns for each addition, all of them together. They'd be about nine times as fast if seven of them went home. The middle column is the nasty one: no thread ever touches another one's number, the program looks perfectly divided, and it's just as slow, because the numbers are neighbors in one line. That's called [false sharing](../../../hardware-silicon/memory-hierarchy/cache-lines-false-sharing/README.md).

So 128 cores aren't 16 times 8. Every lock, every counter and every list that all threads share is such a line. A program that has run well on 8 cores can meet its first gate on 64. [Lock Contention](../../../low-level-design/concurrency-challenges/lock-contention/README.md) shows how to find it.

<a id="li-15"></a>
## `LI-15` What Stays Single in PostgreSQL
<!-- Limits |  | Five gates of a large database that no larger machine opens -->
Maré's database can have 128 vCPUs, and most of its work spreads over them nicely: each visitor's question is its own trip. But some things exist only once per database, however large the machine is.

| Gate | Why there's only one | Where it ends | What helps |
|---|---|---|---|
| **One hot row** | who changes a row keeps it locked until the commit | a commit of 5 ms (**set**) allows 1 / 0.005 = 200 changes a second, with 8 vCPUs and with 128 | fewer steps while the lock is held, stock split over several rows |
| **The change log** (WAL) | every change goes into one log, in one order | 8 processes can copy their entries into it at the same time, a fixed number in the source code of version 17 and still of version 19 [[11]](#r11) | several changes per commit, fewer indexes |
| **Transaction numbers** | they have 32 bits, and one row of numbers serves the whole system | about 2 billion until old rows must have been cleaned up | cleaning that keeps up |
| **Connections** | one process for each | hundreds, not tens of thousands (**typ**) | a pool in front of the database |
| **Getting it back** | it's one piece | 2 TB at 1 GB/s (**set**) take 2,000 s = 33 minutes to copy, before the first question can be asked | a replica that's already running, and smaller pieces |

The third row can stop a whole company. On July 20, 2015, Sentry, a service that collects error reports, was down for most of the American working day because of it [[25]](#r25). So here it is by hand. Each transaction that writes gets the next number. PostgreSQL compares numbers in a circle, so it can only tell old from new within 2³¹ = 2.147 billion. A cleaner, VACUUM, walks through the tables and marks old rows as "visible to everybody", and then their numbers don't matter any more. If it can't keep up, PostgreSQL protects the data by the harshest means: with fewer than three million numbers left, it refuses every new transaction that writes [[12]](#r12).

```text
$ python3 money.py numbers
1,000,000 orders a day x 20 = 20 M transactions a day: stop after 107 days, forced vacuum after 10.0
4,000,000 orders a day x 20 = 80 M transactions a day: stop after 27 days, forced vacuum after 2.5
...
```

20 writing transactions per order are **set**. In normal operation a forced cleaning starts after 200 million numbers [[13]](#r13), so there's room for ten of them before the stop. But the cleaning of a huge table takes long: on one of Sentry's test machines it was still running after almost 24 hours. And at four times the orders the time that's left has shrunk to a quarter. That's how a database gets into trouble while its vCPUs are half idle. How cleaning works stands in [Vacuum & Dead Rows](../../../data-storage/day-to-day-operations/vacuum-dead-rows/README.md).

<a id="fl-16"></a>
## `FL-16` Size of a Server & Price of a Spare
<!-- Fleet & Money | Many small or few large | Why 8 vCPUs is the cheapest size here, and when it isn't -->
If a vCPU costs the same in every size, how large should each of the web servers be? Two things pull in opposite directions. Each bus needs a driver, so few large ones are better. And a spare is one whole bus, so many small ones are better.

```text
$ python3 money.py size
vCPU  machines + spare  bought  systems  rounded up  spare
   2        80 + 1          162     40.0         0.0      2
   4        35 + 1          144     17.5         2.5      4
   8        16 + 1          136      8.0         0.0      8
  16         8 + 1          144      4.0         4.0     16
  32         4 + 1          160      2.0         6.0     32
  64         2 + 1          192      1.0         7.0     64
  96         2 + 1          288      1.0        71.0     96
 128         1 + 1          256      0.5         7.5    128
smallest sum near 8.2 vCPU
```

![Stacked columns for machine sizes from 2 to 128 vCPUs. The shop's own work is always 120. Small machines add much for themselves, large ones a large spare. The lowest column is the one with 8 vCPUs](./figures/size.svg)
*Figure 16: The lowest column is in the middle. On its left you pay for operating systems, on its right for a spare that's idle. Computed by `money.py size`.*

By hand, for 8 vCPUs: each has 8 − 0.5 = 7.5 for the shop, 120 / 7.5 = 16, one spare makes 17, and 17 × 8 = 136. Of the 16 that aren't the shop's work, 8 go to the systems and 8 to the spare.

- **The price of a spare is 100 % / N.** N is the number of machines needed. One large machine: 100 %. Three buses: 33 %. Sixteen servers: 6 %.
- **There's a formula for the lowest point.** Larger servers save systems and cost spare, and the sum is smallest where one more vCPU per server saves as much as it costs. That's at own need + √(shop's work × own need) = 0.5 + √(120 × 0.5) = 8.2. Five times the shop doesn't want five times the server, only about twice: `python3 money.py size 600` finds the lowest sum at 16.
- **At 64 and 96** rounding up bites. Two servers of 96 are needed where 1.26 would do.
- **Real life adds** that a whole building can fail. Servers in three zones must carry the evening with two, so a third of all servers is spare, whatever their size. [Availability Math](../../../reliability-performance/reliability-targets/availability-math/README.md) computes that.

**With many machines, something is always broken.** A study of more than 100,000 servers at Microsoft counted 20 repairs per 100 servers in 14 months. They fell on about 9 of the 100, a yearly rate of 8 %. More than half of those needed a single repair, and a few came back again and again. 70 % of the server failures began with a hard disk [[14]](#r14). It's from 2010, and disks have changed, so take it as an order of magnitude.

```text
$ python3 money.py failures
machines  repairs a year   one every
       1            0.17   2,129.2 days
      10            1.71   212.9 days
     100           17.14   21.3 days
   1,000          171.43   2.1 days
  10,000        1,714.29   0.2 days
```

One machine needs a repair about every sixth year, and somebody comes with a tow truck. A thousand give work every second day. At that size nobody may have to get up at night for it: the balancer leaves the dead one out, and a program orders a new one. That's the other half of the price of going out, and it's paid in programs rather than in machines.

<a id="fl-17"></a>
## `FL-17` Four Years of One Database
<!-- Fleet & Money |  | When to buy the next size, and when to start cutting -->
Maré's orders double each year. The database started with 8 vCPUs, today in year 2 it has 32, and the rule is: at most half full in the busiest minutes of the year.

![Dots on a log axis, one pair for the peak of each year. Busy vCPUs double from 4 to 64 in year 4, and the machine bought for each peak is twice as large, from 8 to 128. In year 5 128 are busy and 256 needed, above the line at 192 for the largest machine of the family](./figures/years.svg)
*Figure 17: Each size goes in before the peak of its year and is half full there. In year 5 that would take 256 vCPUs, and the family ends at 192. Each step up the axis is ten times as much. Computed by `money.py years`.*

```text
$ python3 money.py years
year  orders/day  busy at peak  machine      vCPU  2 machines, $ a year
   0     250,000             4 E8s_v6          8                 9,268
   1     500,000             8 E16s_v6        16                18,536
   2   1,000,000            16 E32s_v6        32                37,090
years 0 to 2, so far                              64,894
   3   2,000,000            32 E64s_v6        64                74,180
   4   4,000,000            64 E128s_v6      128               148,342
years 0 to 4                                     287,416
year 5 needs 256 vCPU: 2 x M416s_6_v3 968,881, or 2 shards of 2 x E128s_v6 296,684: 3.3 times
cutting it in two: 4 people x 6 months x 160 h x $100 = 384,000
E192is_v6 at the peak of year 5: 67% busy
```

This table answers the question that teams argue about: shouldn't we have built it with shards from the beginning?

- **It wouldn't have saved a cent on machines.** The price per vCPU is flat, so 16 small databases cost what one large one costs.
- **The work costs more than the machines of five years.** The project is set at 4 people for 6 months: $384,000. The machines of years 0 to 4 cost $287,416, and those up to today only $64,894. Whoever does it in year 0 pays that for 250,000 orders a day that a machine for $4,634 a year carries, and afterwards lives with the limits of the next topic every day.
- **In year 5 it pays quickly.** The next machine outside the family costs $968,881 a year for two, and two shards cost $296,684. The difference of $672,197 pays for the project in seven months.

So the plan is: up now, out later, and *later has a date*. The two shards have to work before the peak of year 5, because there 128 vCPUs would be busy, and the machine has 128. The project takes six months. So it starts right after the peak of year 4 at the latest, which leaves half a year for everything that goes wrong. The size with 192 is the way out if it's late: 128 / 192 = 67 % busy at that peak, above the rule but alive.

**What to prepare early, because it costs little**: put the customer number into every table that belongs to a customer, and into every question. Don't join tables across customers in the shop's own pages. Then the later cut goes along a line that already exists.

A sign that a team cut too early: more machines than the load needs, each nearly idle, and the first months of work went into joining data that used to lie in one table.

<a id="fl-18"></a>
## `FL-18` What One Database Gave for Free
<!-- Fleet & Money |  | Six promises that end with the second primary -->
The second bus took away the rack. The second *database* takes away more, and it's all things that nobody had ever written down as a feature. Maré cuts by customer number: even numbers to shard A, odd ones to shard B.

| Promise of one database | After the cut | What people do |
|---|---|---|
| "Each mail address only once" | each shard only knows its own customers, and both accept the same address | a third table, divided by mail address, that's asked first |
| Money leaves one account and reaches another, or neither | the two accounts can lie on two machines, and one can crash in between | a [saga](../../../distributed-systems/transaction-protocols/sagas/README.md) with a step back, or a shared commit of both |
| Orders are numbered 7001, 7002, 7003 | two machines count at the same time | numbers with the shard in them, or random ones. The order is lost |
| "Orders with the names of their products" in one question | products are on both shards or on one of them | copy small tables to all shards, join in the program |
| "The 50 newest orders of the shop" | each shard has its own 50 newest | ask all, merge, throw half away. The slowest shard sets the pace |
| A backup shows one moment | two backups show two moments | stop writes shortly, or repair the edges after a restore |

The first row can be tried out in exercise 3. None of this is unsolvable. But each row is a week of somebody's work, and later a page that's a little slower. That's what "the program changes" means.

There's a step in between that's often enough: cut by *subject* and not by customer. Carts, orders and the product search get a database each. That's [Functional Partitioning](../functional-partitioning/README.md), and it can win a year or two before the first real shard.

<a id="fl-19"></a>
## `FL-19` One Family, Fifty Times the Speed
<!-- Fleet & Money |  | Where scaling up comes from -->
"Buy a larger one and keep your program" sounds natural. It had to be invented. Before 1964 a company that outgrew its computer often got a new one that couldn't run its old programs.

![A red and gray cabinet about as tall as a person, with a control panel full of lamps and dials at its end](./figures/system-360-model-30.jpg)
*Figure 18: Model 30 was one of the small ones of IBM's System/360. Look at the panel: programs written for this machine could move to a larger model of the family. Photo: ArnoldReinhold, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:IBM_System_360_model_30_profile.agr.jpg). Scaled down.*

On April 7, 1964, IBM announced six models with one common design. They covered a fiftyfold range in performance, and software that was written for one could run on the others [[15]](#r15). Today's price list from 2 to 192 vCPUs is the same idea, and the range is nearly a hundredfold. The chief architect was Gene Amdahl, who three years later gave the talk about the part that can't be divided. So the person who designed the ladder was also the one who reckoned how far the other road goes.

<a id="rc-20"></a>
## `RC-20` Let's Encrypt Buys a Larger Bus
<!-- Real Cases | Three companies | How one machine for 235 million websites was swapped in 2020 -->
**What people saw.** Let's Encrypt gives out the certificates with which websites prove who they are, for more than 235 million websites at that time. If its database is slow, requests fail or run into time limits. In 2020 the middle one of all requests took about 90 ms.

**What happened inside.** Everything lies in one MariaDB database, on purpose: one database is simpler. Replicas take over a part of the reads, but all writes go to one primary on one server. In the week before the swap its processors were busy for more than 90 % on average.

**What the cause was.** The processors were at their limit. The report shows this for them alone. It doesn't say that memory or disks had run out, but the new machine was chosen to more than double nearly every figure.

**What was changed.** The database wasn't divided. The report says that this may have to happen one day, and that better hardware has let them avoid it so far. They bought a larger machine:

| | Before | After |
|---|---|---|
| Cores | 24, for 48 threads | 64, for 128 threads |
| Memory | 1 TB | 2 TB |
| Disks | 24 SSDs on SATA, about 0.5 GB/s each | 24 SSDs on NVMe, 3.2 GB/s each |
| Processors busy | over 90 % | about 25 % |
| Middle request | about 90 ms | about 9 ms |
| Average question to the database | about 0.45 ms | about 0.15 ms |

The new server had first run along as a replica, and on September 15, 2020, it became the primary. That's the sequence from Level 2.

The two lines about the processors can't be subtracted: the new ones are a later design, and each thread does more. But compare the last two rows. A single question became three times as fast, and a whole request ten times. The report doesn't take the difference apart. A usual reason is waiting: over 90 % busy, most of a request's time goes by in line.

**In the language of the bus line**: they bought a bus with nearly three times the seats, let it drive behind the old one for a while, and changed over at a stop.

Sources: [[16]](#r16)

<a id="rc-21"></a>
## `RC-21` Notion Cuts Its Database
<!-- Real Cases |  | Five minutes of downtime after months of work, and what they'd do sooner -->
**What people saw.** In 2021 Notion, a program for notes and documents, announced maintenance and was away for five minutes. Before that, the engineers on call had often been woken up by peaks in the work of the database's processors.

**What happened inside.** Everything lay in one PostgreSQL. It had carried the company for five years, while its use grew by four orders of magnitude, ten thousand times. Then VACUUM began to stall again and again. Old rows weren't cleaned up. That fills the disk, but the greater worry was the third gate from the table above: the transaction numbers. At the end of that road PostgreSQL stops all writes.

**What the cause was.** Use was growing beyond what one database could do, and the report names two signs of it: the peaks of the processors, and a cleaner that couldn't keep up. It also says why they didn't simply go on buying larger machines. Pressing that button is no lasting plan, even for somebody who has the money, because questions and cleaning often get worse long before a table reaches what the hardware can hold.

**What was changed.** They cut by workspace, the space that a team shares, since nearly every question stays inside one.

![One PostgreSQL on the left becomes 32 databases on the right, each with 15 of the 480 shards](./figures/notion.svg)
*Figure 19: 480 parts from the first day, on 32 machines. More machines later means moving parts, not cutting again.*

480 can be divided by many numbers. From 32 machines the next step can be 40 or 48. With 512 parts it would have to be 64 at once, if all are to be equally full.

| Step | What happened |
|---|---|
| Mid-2020 | it's clear that growth will exceed the one database |
| Double writes | every new change goes to the old database and, by a log and a script, to the new ones |
| Copying the old rows | about three days, on a machine with 96 vCPUs |
| Comparing | samples, and reads that ask both sides and note each difference. A second person wrote the check |
| The switch | five minutes of downtime, until the script had caught up |

**What they'd do differently**: cut sooner. They had waited until the old database was so strained that every step of the move had to be careful not to add load.

**In the language of the bus line**: the bus was crowded, and it could no longer be swept between two trips. A larger bus isn't swept any faster.

Sources: [[17]](#r17)

<a id="rc-22"></a>
## `RC-22` Stack Overflow Needs One and Runs Nine
<!-- Real Cases |  | 209 million requests a day on 27 servers, and one web server would do -->
**What people saw.** On February 9, 2016, the question-and-answer sites of Stack Overflow answered 209,420,973 requests. On average that's 2,424 a second (**calc**).

**What happened inside.** The list of machines was short:

| Part | Machines | Way |
|---|---:|---|
| Load balancers | 4 | out |
| Web servers | 9 for the main sites, 2 for tests and the sites about the sites | out |
| Databases, SQL Server | 4 in two pairs. The pair for Stack Overflow itself: 24 cores and 384 GB each | up |
| Redis, the shared store | 2 | up |
| Search by tag, full-text search | 3 and 3 | out |

That's 27 servers. A second data center in Colorado stands ready for the day on which this one fails.

**What the reason was.** The company went up *and* out, each where it fits. The web servers were alike. And the author writes that one web server was enough to run everything. They had tried that, "unintentionally", a few times.

**Why nine, then?** Not for load. The report gives three reasons: new versions can be rolled out server by server, there's room for peaks, and one may fail. In the words of this page: one is needed, and eight are spare. That's a price of 800 % for the spare, and for eight servers it can still be less than one bad evening costs.

What it teaches isn't "you need only a few machines". It's to know both numbers: how many the load needs, and how many you run for other reasons.

**In the language of the bus line**: one bus would carry everybody. Nine drive, so that one can be in the workshop, one at the car wash, and nobody ever waits.

Sources: [[18]](#r18)[[19]](#r19)

# Build your own
A shop with a cart, first as one server, then as a larger one, then as three. It needs Python 3.9 or later and nothing else. On a Mac or Linux it's often there already, otherwise it's on python.org. `python3 --version` tells you which one you have.

<a id="by-23"></a>
## `BY-23` Shop in Five Steps
<!-- Build Your Own | Start here | From a cart in memory to three servers of which one may die -->
Put all files into one folder, open a terminal there, and start with `python3 step1.py`. Each step imports the ones before it, so keep the old files.

**Step 1: one server.** It keeps carts in a dictionary, which is its memory. `seats` is the number of clicks that it can work on at once, and each keeps a seat busy for 20 ms. The program plays both sides: it starts the shop, and then `ines` clicks four times.

```python
# Step 1: one server, and the carts lie in its memory. Run: python3 step1.py
import http.client, re, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

WORK = 0.020                                    # seconds for which one click keeps a seat busy

class Shop(BaseHTTPRequestHandler):
    name, seats = "server-1", threading.Semaphore(1)
    carts = {}                                  # visitor -> list of things

    def cart(self, visitor, thing):             # the only place that knows where carts are kept
        mine = self.carts.setdefault(visitor, [])
        if thing:
            mine.append(thing)
        return mine

    def do_GET(self):                           # GET /cart shows the cart, POST /cart/towel adds a towel
        visitor = who(self)
        with self.seats:
            time.sleep(WORK)
            cart = self.cart(visitor, self.path[len("/cart/"):])
        reply(self, self.name, " + ".join(cart) or "(empty)")
    do_POST = do_GET

    def log_message(self, *words):              # no line in the terminal for each request
        pass

def who(handler):                               # the browser sends the name with each request
    found = re.search(r"visitor=(\w+)", handler.headers["Cookie"] or "")
    return found[1] if found else "guest"

def reply(handler, name, text):
    handler.send_response_only(200)
    handler.send_header("X-Served-By", name)    # who answered? You want to know that later
    handler.send_header("Content-Length", str(len(text)))
    handler.end_headers()
    handler.wfile.write(text.encode())

ThreadingHTTPServer.request_queue_size = 64     # how many may stand at the door

def serve(handler):                             # starts a server on a free port, returns the port
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port

def click(port, method, path, visitor):         # one click: (who answered, what is in the cart)
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:
        line.request(method, path, headers={"Cookie": "visitor=" + visitor})
        answer = line.getresponse()
        return answer.getheader("X-Served-By"), answer.read().decode()
    finally:
        line.close()

def ines(port):                                 # Ines goes shopping, and prints what she sees
    start = time.perf_counter()
    for method, path in [("POST", "/cart/towel"), ("GET", "/cart"), ("GET", "/cart"), ("GET", "/cart")]:
        ms = (time.perf_counter() - start) * 1000
        server, cart = click(port, method, path, "ines")
        print(f"{ms:4.0f} ms  {method:4} {path:11}  {server}  cart: {cart}")
        time.sleep(0.1)

if __name__ == "__main__":
    ines(serve(Shop))
```

```text
$ python3 step1.py
   0 ms  POST /cart/towel  server-1  cart: towel
 130 ms  GET  /cart        server-1  cart: towel
 267 ms  GET  /cart        server-1  cart: towel
 396 ms  GET  /cart        server-1  cart: towel
```

All is well. Notice the method `cart`: it's the only place that knows where carts are kept. That decides how much work step 4 will be.

**Step 2: a larger machine.** The shop gets more seats, and 16 visitors click as fast as they can.

```python
# Step 2: a larger machine. The shop stays as it is, only the number of seats changes. Run: python3 step2.py
import threading, time
from concurrent.futures import ThreadPoolExecutor
from step1 import Shop, click, serve

def rush(port, clicks=120, visitors=16):        # 16 visitors click as fast as they get answers
    start = time.perf_counter()
    with ThreadPoolExecutor(visitors) as crowd:
        list(crowd.map(lambda n: click(port, "GET", "/cart", f"v{n}"), range(clicks)))
    return clicks / (time.perf_counter() - start)

if __name__ == "__main__":
    for seats in (1, 2, 4):
        Shop.seats = threading.Semaphore(seats)
        print(f"seats: {seats}  {rush(serve(Shop)):4.0f} clicks/s, at most {seats / 0.020:.0f}")
```

```text
$ python3 step2.py
seats: 1    41 clicks/s, at most 50
seats: 2    82 clicks/s, at most 100
seats: 4   170 clicks/s, at most 200
```

Twice the seats, twice the clicks, and not one line of the shop has changed. That's all there is to scaling up. The rate stays a little below the limit, because the 20 ms are really a bit more and each click has its own overhead.

**Step 3: three servers.** Each one is a process of its own, so none can see another one's memory. In front of them stands a balancer.

```python
# Step 3: three small servers and a balancer. Each server is a process with its own memory. Run: python3 step3.py
import itertools, multiprocessing, time
from http.server import BaseHTTPRequestHandler
from step1 import Shop, click, ines, reply, serve, who

def server(shop, name, pipe):                   # runs in a process of its own
    shop.name = name
    pipe.send(serve(shop))                      # tells the balancer its port
    time.sleep(60)

def start(shop, count):                         # returns [(name, port, process), ...]
    fleet = []
    for n in range(1, count + 1):
        here, there = multiprocessing.Pipe()
        process = multiprocessing.Process(target=server, args=(shop, f"server-{n}", there), daemon=True)
        process.start()
        fleet.append((f"server-{n}", here.recv(), process))
    return fleet

class Balancer(BaseHTTPRequestHandler):         # the person at the bus stop
    fleet, turn = [], itertools.count()

    def do_GET(self):
        name, port, _ = self.fleet[next(self.turn) % len(self.fleet)]      # round robin: 1, 2, 3, 1, ...
        visitor = who(self)
        reply(self, *click(port, self.command, self.path, visitor))
    do_POST = do_GET

    def log_message(self, *words):
        pass

if __name__ == "__main__":
    Balancer.fleet = start(Shop, 3)
    port = serve(Balancer)
    click(port, "GET", "/cart", "otto")         # somebody was here before Ines and got server-1
    ines(port)
```

```text
$ python3 step3.py
   0 ms  POST /cart/towel  server-2  cart: towel
 141 ms  GET  /cart        server-3  cart: (empty)
 283 ms  GET  /cart        server-1  cart: (empty)
 411 ms  GET  /cart        server-2  cart: towel
```

There's the evening at the bus stop. The shop's code is the same as in step 1, and now it's wrong.

**Step 4: a room for the bags.** Carts move into SQLite, a small database that comes with Python and keeps everything in one file. Only the method `cart` changes.

```python
# Step 4: a room for the bags. All servers keep the carts in one database file. Run: python3 step4.py
import os, sqlite3, tempfile
from step1 import Shop, click, ines, serve
from step3 import Balancer, start

class SharedShop(Shop):
    def cart(self, visitor, thing):             # the only method that changes
        db = sqlite3.connect(os.environ["CARTS"], timeout=10)
        with db:                                # one transaction
            if thing:
                db.execute("INSERT INTO cart VALUES (?, ?)", (visitor, thing))
            rows = db.execute("SELECT thing FROM cart WHERE visitor = ? ORDER BY rowid", (visitor,)).fetchall()
        db.close()
        return [thing for (thing,) in rows]

def room():                                     # an empty store that every server can open
    os.environ["CARTS"] = os.path.join(tempfile.mkdtemp(), "carts.db")
    db = sqlite3.connect(os.environ["CARTS"])
    db.execute("CREATE TABLE cart (visitor TEXT, thing TEXT)")
    db.close()

if __name__ == "__main__":
    room()
    Balancer.fleet = start(SharedShop, 3)
    port = serve(Balancer)
    click(port, "GET", "/cart", "otto")
    ines(port)
```

```text
$ python3 step4.py
   0 ms  POST /cart/towel  server-2  cart: towel
 135 ms  GET  /cart        server-3  cart: towel
 269 ms  GET  /cart        server-1  cart: towel
 399 ms  GET  /cart        server-2  cart: towel
```

**Step 5: a server dies.** The balancer learns one more thing: if nobody opens, it asks the next one. That's safe here even for "add a towel". The connection was refused, so the click can't have been carried out. After a connection that broke in the *middle* it wouldn't be safe, and Ines might get two towels.

```python
# Step 5: a server dies. Run: python3 step5.py memory   or   python3 step5.py shared
import sys
from step1 import Shop, click, serve
from step3 import Balancer, start
from step4 import SharedShop, room

class CarefulBalancer(Balancer):
    def do_GET(self):
        while True:
            try:
                return super().do_GET()
            except ConnectionRefusedError:      # nobody opened, so nothing was done: safe to ask the next one
                print("       balancer: no answer, next server")
    do_POST = do_GET

if __name__ == "__main__":
    room()
    fleet = CarefulBalancer.fleet = start(SharedShop if sys.argv[1:] == ["shared"] else Shop, 3)
    port = serve(CarefulBalancer)
    click(port, "GET", "/cart", "otto")
    print("before", *click(port, "POST", "/cart/towel", "ines"))
    fleet[1][2].kill()                          # server-2 is gone, with everything in its memory
    fleet[1][2].join()
    for n in range(4):
        print("after ", *click(port, "GET", "/cart", "ines"))
```

```text
$ python3 step5.py shared
before server-2 towel
after  server-3 towel
after  server-1 towel
       balancer: no answer, next server
after  server-3 towel
after  server-1 towel
```

server-2 is dead, and Ines doesn't notice. The line of the balancer shows the moment at which she would have.

<a id="by-24"></a>
## `BY-24` Break It
<!-- Build Your Own |  | Lose a cart for good, and buy a third server for nothing -->
**1. The bag in the workshop.** The same death, but with the carts in memory:

```text
$ python3 step5.py memory
before server-2 towel
after  server-3 (empty)
after  server-1 (empty)
       balancer: no answer, next server
after  server-3 (empty)
after  server-1 (empty)
```

In step 3 the towel came back on every third click. Now it never does. The only copy was in the memory of a process that no longer exists.

**2. The gate.** The store gets slow: 15 ms per visitor, one at a time, for all servers together. Each click also needs 15 ms of the server's own work. Before you run it, say what the third server will bring.

```python
# Break it: a slow room for the bags. One visitor at a time, 15 ms each. Run: python3 break1.py
import multiprocessing, time
import step1
from step2 import rush
from step3 import Balancer

class SlowStore(step1.Shop):
    door = None
    def cart(self, visitor, thing):
        with self.door:                         # one door for all servers together
            time.sleep(0.015)
        return []

def server(door, pipe):
    step1.WORK, SlowStore.door = 0.015, door    # 15 ms of its own work, then 15 ms in the store
    pipe.send(step1.serve(SlowStore))
    time.sleep(60)

if __name__ == "__main__":
    door, base = multiprocessing.Lock(), 0
    for count in (1, 2, 3, 4):
        Balancer.fleet = []
        for n in range(count):
            here, there = multiprocessing.Pipe()
            process = multiprocessing.Process(target=server, args=(door, there), daemon=True)
            process.start()
            Balancer.fleet.append((n, here.recv(), process))
        rate = rush(step1.serve(Balancer), clicks=90)
        base = base or rate
        print(f"servers: {count}  {rate:3.0f} clicks/s, {rate / base:.1f} times one server")
```

```text
$ python3 break1.py
servers: 1   28 clicks/s, 1.0 times one server
servers: 2   54 clicks/s, 1.9 times one server
servers: 3   54 clicks/s, 1.9 times one server
servers: 4   54 clicks/s, 1.9 times one server
```

By hand: a click takes 15 + 15 = 30 ms, and half of it is the gate. So s = 50 %, the ceiling is 1 / 0.5 = 2, and the second server reaches it. The third and the fourth are buses in line. In clicks: one server can do 1 / 0.030 = 33 a second, and the store never more than 1 / 0.015 = 67. The run stays below both, because waiting on this computer always takes a little longer than asked for.

Now change the 15 ms in `cart` to 5 and keep the server's own work. The ceiling becomes (15 + 5) / 5 = 4. A faster gate does what a fourth bus couldn't.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that ran -->
**1. Always the same server.** Write a balancer that sends each visitor to the same server, by computing with the name. (`zlib.crc32` turns any text into a number, the same text always into the same one. The remainder after dividing by 3 then names the server.) Does step 3 work then without a shared store? What happens when a fourth server is added?

<details><summary>Answer</summary>

```python
# Exercise 1: each visitor always goes to the same server. Run: python3 answer1.py
import zlib
from step1 import Shop, click, ines, reply, serve, who
from step3 import Balancer, start

def home(visitor, servers):                     # the same name always gives the same number
    return zlib.crc32(visitor.encode()) % servers

class StickyBalancer(Balancer):
    def do_GET(self):
        visitor = who(self)
        name, port, _ = self.fleet[home(visitor, len(self.fleet))]
        reply(self, *click(port, self.command, self.path, visitor))
    do_POST = do_GET

if __name__ == "__main__":
    StickyBalancer.fleet = start(Shop, 3)
    ines(serve(StickyBalancer))
    crowd = [f"visitor-{n}" for n in range(9000)]
    print("carts per server:", [sum(home(v, 3) == s for v in crowd) for s in range(3)])
    moved = sum(home(v, 3) != home(v, 4) for v in crowd)
    print(f"a fourth server: {moved} of 9000 visitors now go to another server than before")
```

```text
$ python3 answer1.py
   0 ms  POST /cart/towel  server-1  cart: towel
 131 ms  GET  /cart        server-1  cart: towel
 261 ms  GET  /cart        server-1  cart: towel
 392 ms  GET  /cart        server-1  cart: towel
carts per server: [3052, 2914, 3034]
a fourth server: 6722 of 9000 visitors now go to another server than before
```

Ines always lands on the same server, and the towel stays. The visitors spread evenly. But with a fourth server three of four visitors are sent somewhere else, away from their carts: the remainder of a division changes for nearly everybody. So the day on which you scale out is the day on which carts get lost. [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md), where each server owns a stretch of a circle of numbers, moves only about a quarter: the visitors that the new server takes over. The shared store moves none.

</details>

**2. How far will it go?** You measured your system: 2 servers were 1.9 times as fast as one, 4 were 3.4 times, 8 were 5.6 times. It's one job, so Amdahl's formula fits. How large is the part that can't be divided, and are 16 servers worth it?

<details><summary>Answer</summary>

s is the share that can't be divided, N the number of servers, and speedup how many times as fast they are as one. Amdahl's formula gives the speedup if you know s. Here it's the other way round, so solve it for s: s = (1/speedup − 1/N) / (1 − 1/N).

```python
# Exercise 2: from a measured speedup to the share that can't be divided. Run: python3 answer2.py
def share(speedup, n):                          # Amdahl's formula, solved for s
    return (1 / speedup - 1 / n) / (1 - 1 / n)

for n, speedup in ((2, 1.9), (4, 3.4), (8, 5.6)):
    print(f"{n} servers, {speedup} times as fast: {share(speedup, n):.1%} can't be divided")
s = share(5.6, 8)
print(f"at most {1 / s:.0f} times, and 16 servers give {1 / (s + (1 - s) / 16):.1f}")
```

```text
$ python3 answer2.py
2 servers, 1.9 times as fast: 5.3% can't be divided
4 servers, 3.4 times as fast: 5.9% can't be divided
8 servers, 5.6 times as fast: 6.1% can't be divided
at most 16 times, and 16 servers give 8.3
```

By hand for 8: (0.1786 − 0.125) / 0.875 = 6.1 %. Twice the money buys 8.3 instead of 5.6. And look at the three shares: they rise. If s were a fixed part of the job, they'd be equal. Something also gets worse with each server, so 16 will probably stay below 8.3.

</details>

**3. Each address once.** Two people sign up with the same mail address. Show that one database refuses the second, that two databases accept both, and find a way to cut that refuses again.

<details><summary>Answer</summary>

```python
# Exercise 3: "each mail address only once", on one database and on two. Run: python3 answer3.py
import sqlite3, zlib

def sign_up(databases, choose, orders):
    for customer, mail in orders:
        db = databases[choose(customer, mail) % len(databases)]
        try:
            db.execute("INSERT INTO customer VALUES (?, ?)", (customer, mail))
            print(f"  customer {customer} {mail}: accepted")
        except sqlite3.IntegrityError as error:
            print(f"  customer {customer} {mail}: refused, {error}")

def databases(count):
    fleet = [sqlite3.connect(":memory:") for _ in range(count)]
    for db in fleet:
        db.execute("CREATE TABLE customer (id INTEGER, mail TEXT UNIQUE)")
    return fleet

two = [(7001, "ines@example.com"), (7002, "ines@example.com")]
print("one database")
sign_up(databases(1), lambda customer, mail: 0, two)
print("two, divided by customer number")
sign_up(databases(2), lambda customer, mail: customer, two)
print("two, divided by mail address")
sign_up(databases(2), lambda customer, mail: zlib.crc32(mail.encode()), two)
```

```text
$ python3 answer3.py
one database
  customer 7001 ines@example.com: accepted
  customer 7002 ines@example.com: refused, UNIQUE constraint failed: customer.mail
two, divided by customer number
  customer 7001 ines@example.com: accepted
  customer 7002 ines@example.com: accepted
two, divided by mail address
  customer 7001 ines@example.com: accepted
  customer 7002 ines@example.com: refused, UNIQUE constraint failed: customer.mail
```

A rule can only be kept by a machine that sees all rows to which it applies. Divided by mail address, the same address always meets the same machine. But then a question for customer 7001 no longer knows where to look. You can cut a table along one line, and each further rule needs a table of its own.

</details>

**4. A shop five times as large.** 600 vCPUs are needed instead of 120, and each server still needs 0.5 for itself. Which size is the cheapest, and what does the spare cost?

<details><summary>Answer</summary>

```text
$ python3 money.py size 600
vCPU  machines + spare  bought  systems  rounded up  spare
   2       400 + 1          802    200.0         0.0      2
   4       172 + 1          692     86.0         2.0      4
   8        80 + 1          648     40.0         0.0      8
  16        39 + 1          640     19.5         4.5     16
  32        20 + 1          672     10.0        30.0     32
  64        10 + 1          704      5.0        35.0     64
  96         7 + 1          768      3.5        68.5     96
 128         5 + 1          768      2.5        37.5    128
smallest sum near 17.8 vCPU
```

16 vCPUs: 600 / 15.5 = 38.7, so 39 and one spare, 640 together. The formula says 0.5 + √(600 × 0.5) = 17.8, and 16 is the nearest size on the list. The spare is one of 39, 2.6 %. With 8 vCPUs it's 648, almost the same, so other reasons may decide.

</details>

The other programs of this page lie one folder up: `money.py` with `prices`, `gate`, `size`, `years`, `failures` or `numbers` prints the tables of Levels 2 and 3. `limits.py` and `line.py` are the two measurements, and `build/wire.py` shows the bytes.

# Reference
Sentences to unlearn, the sums of the page, its words, and where the facts come from.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right, and what's true instead -->
| People say | True is |
|---|---|
| "Large machines cost more per core" | Not up to 128 vCPUs in the list on this page: 6.6 cents each, from the smallest to there. After that they do, up to seven times as much |
| "Scaling out is the modern way, up is for beginners" | Let's Encrypt carried 235 million websites on one primary, and its requests became ten times as fast when it bought a larger one |
| "We have two servers, so we can take twice as much" | If you want to survive the loss of one, you can take as much as one |
| "Twice the servers, twice the speed" | Up to the gate for separate requests, and never quite for one job. With 5 % undivided, 20 machines are 10.3 times as fast |
| "Sticky sessions solve the state problem" | They hide it until a server dies or is added |
| "Replicas make the database faster" | They take over reads. Each write has to be done on all of them |
| "Our system scales linearly, so it's good" | Ask how fast it is on one core. A waste that's the same everywhere scales very well |
| "Let's use shards now, we'll need them later" | Machines cost the same either way. The work doesn't, and the limits hurt from the first day. Later needs a date, though |

<a id="rf-27"></a>
## `RF-27` Formulas & Glossary
<!-- Reference |  | The seven sums and the words of this page -->
| Sum | Formula | Here |
|---|---|---|
| Speedup of separate requests | at most the smaller of N and 1/s | 21 buses, 5 %: 20 |
| Speedup of one job (Amdahl) | 1 / (s + (1 − s)/N) | 20 machines, 5 %: 10.3 |
| Share that can't be divided | (1/speedup − 1/N) / (1 − 1/N) | 5.6 times with 8: 6.1 % |
| Machines for a load | busy vCPUs / allowed share / (size − own need), rounded up, plus one | 72 / 0.6 / 7.5 + 1 = 17 |
| Price of a spare | 100 % / machines needed | 16 needed: 6 % |
| Cheapest size of a server | own need + √(work × own need) | 0.5 + √(120 × 0.5) = 8.2 |
| Work of a primary's copy | reads / machines + all writes | 12/3 + 4 = 8 |

| Word | Meaning | At the beach line |
|---|---|---|
| **Cache line** | the piece of memory that cores pass around as a whole | the smallest gate |
| **Primary** | the database that takes the writes | |
| **Replica** | a copy that follows the primary | the new bus that drives behind the old one |
| **Round robin** | one after the other, in turn | Tom's rule |
| **Shard** | a part of the data on a machine of its own | |
| **Shared store** | state outside the servers | the room for bags |
| **Speedup** | how many times as fast as one | |
| **Stateless** | keeps nothing between two requests | a bus without a rack |
| **Sticky session** | a visitor always gets the same server | Tom remembers that Ines belongs to bus 2 |
| **Throughput** | work done per second | people per hour |
| **vCPU** | the unit in which cores are rented | a seat |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Microsoft, Azure Retail Prices API, region eastus, Linux, pay as you go, Esv6 and Msv3 series, read on December 23, 2026, kept in `prices.csv` [link](https://prices.azure.com/api/retail/prices?$filter=armRegionName%20eq%20%27eastus%27%20and%20priceType%20eq%20%27Consumption%27%20and%20startswith%28armSkuName%2C%27Standard_E%27%29%20and%20endswith%28armSkuName%2C%27s_v6%27%29) | `read` |
| <a id="r2"></a>2 | Microsoft, "Change the size of a virtual machine", read in December 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/resize-vm) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17 documentation, 26.2 Log-Shipping Standby Servers [link](https://www.postgresql.org/docs/17/warm-standby.html) | `read` |
| <a id="r4"></a>4 | Microsoft, "Esv6 sizes series", vCPUs and memory, read in December 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/memory-optimized/esv6-series) | `read` |
| <a id="r5"></a>5 | Microsoft, "Msv3 and Mdsv3 High Memory series" [link](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/memory-optimized/msv3-mdsv3-high-memory-series) | `read` |
| <a id="r6"></a>6 | Microsoft, "Mdsv3 Very High Memory series" [link](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/memory-optimized/mdsv3-very-high-memory-series) | `read` |
| <a id="r7"></a>7 | RFC 6265, HTTP State Management Mechanism, April 2011, section 6.1 [link](https://www.rfc-editor.org/rfc/rfc6265.txt) | `read` |
| <a id="r8"></a>8 | HAProxy 3.2 Configuration Manual, `cookie` [link](https://docs.haproxy.org/3.2/configuration.html) | `read` |
| <a id="r9"></a>9 | Gene M. Amdahl, "Validity of the single processor approach to achieving large scale computing capabilities", AFIPS 1967, DOI 10.1145/1465482.1465560, read as reprinted in IEEE SSCS News, Summer 2007, whose editors note that it has no equations [link](https://www3.cs.stonybrook.edu/~rezaul/Spring-2012/CSE613/reading/Amdahl-1967.pdf) | `read` |
| <a id="r10"></a>10 | Frank McSherry, Michael Isard, Derek G. Murray, "Scalability! But at what COST?", HotOS 2015, tables 1, 2 and 4 [link](https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf) | `read` |
| <a id="r11"></a>11 | PostgreSQL 17.5, `xlog.c`, `NUM_XLOGINSERT_LOCKS` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_5/src/backend/access/transam/xlog.c), and the same line in the branch of version 19 on December 23, 2026 [link](https://raw.githubusercontent.com/postgres/postgres/0651a364904a21553afe6a6d249710e07b68e62d/src/backend/access/transam/xlog.c) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17 documentation, 24.1 Routine Vacuuming, section 24.1.5 [link](https://www.postgresql.org/docs/17/routine-vacuuming.html) | `read` |
| <a id="r13"></a>13 | PostgreSQL 17 documentation, 19.10 Automatic Vacuuming [link](https://www.postgresql.org/docs/17/runtime-config-autovacuum.html) | `read` |
| <a id="r14"></a>14 | Kashi Venkatesh Vishwanath, Nachiappan Nagappan, "Characterizing Cloud Computing Hardware Reliability", SoCC 2010 [link](https://www.microsoft.com/en-us/research/wp-content/uploads/2010/06/socc088-vishwanath.pdf) | `read` |
| <a id="r15"></a>15 | IBM, "The IBM System/360" [link](https://www.ibm.com/history/system-360) | `read` |
| <a id="r16"></a>16 | Josh Aas, James Renken, "The Next Gen Database Servers Powering Let's Encrypt", January 21, 2021 [link](https://letsencrypt.org/2021/01/21/next-gen-database-servers.html) | `read` |
| <a id="r17"></a>17 | Garrett Fidalgo, "Herding elephants: Lessons learned from sharding Postgres at Notion", October 6, 2021 [link](https://www.notion.com/blog/sharding-postgres-at-notion) | `read` |
| <a id="r18"></a>18 | Nick Craver, "Stack Overflow: The Architecture, 2016 Edition", February 17, 2016 [link](https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/) | `read` |
| <a id="r19"></a>19 | Nick Craver, "Stack Overflow: The Hardware, 2016 Edition", March 29, 2016 [link](https://nickcraver.com/blog/2016/03/29/stack-overflow-the-hardware-2016-edition/) | `read` |
| <a id="r20"></a>20 | PostgreSQL 17 documentation, F.28 pg_prewarm [link](https://www.postgresql.org/docs/17/pgprewarm.html) | `read` |
| <a id="r21"></a>21 | AWS, "CPU options for Amazon EC2 instances", read on December 23, 2026 [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-optimize-cpu.html) | `read` |
| <a id="r22"></a>22 | Microsoft, "Isolation for VMs in Azure", read on December 23, 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-machines/isolation) | `read` |
| <a id="r23"></a>23 | RFC 6648, Deprecating the "X-" Prefix and Similar Constructs in Application Protocols, June 2012 [link](https://www.rfc-editor.org/rfc/rfc6648.txt) | `read` |
| <a id="r24"></a>24 | HAProxy 3.2.0, `http_ana.c`, the lines that write `Set-Cookie` [link](https://raw.githubusercontent.com/haproxy/haproxy/v3.2.0/src/http_ana.c) | `read` |
| <a id="r25"></a>25 | David Cramer, "Transaction ID Wraparound in Postgres", Sentry, July 23, 2015 [link](https://blog.sentry.io/transaction-id-wraparound-in-postgres/) | `read` |
| <a id="r26"></a>26 | Microsoft, "Esv5 size series", read on December 23, 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/memory-optimized/esv5-series) | `read` |
