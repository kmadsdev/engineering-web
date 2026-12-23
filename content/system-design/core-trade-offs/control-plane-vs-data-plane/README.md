<!-- AD-07.17 | deep | M -->
# Control Plane vs Data Plane
`AD-07.17` [System Design](../../README.md) › Design Process › Core Trade-offs · about 67 minutes

Large systems have two halves. One decides how things should be, a few times an hour. The other does the work, millions of times a second. If they're built well, the first half can drown for a day and no customer notices. After this page you can draw the line between the two in a system of your own, say how long the working half survives alone, and find the small question that ties them together again.

**Needs**: [Stateless vs Stateful Services](../stateless-vs-stateful-services/README.md), [Layer 4 vs Layer 7 Balancing](../../../networking/load-balancing/layer-4-vs-layer-7-balancing/README.md). **Leads to**: [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md), [Cell-Based Architecture](../../distributed-styles/cell-based-architecture/README.md), [Dynamic Proxy Configuration (xDS)](../../../networking/service-proxies/dynamic-proxy-configuration/README.md), [Control Plane](../../../devops-platform/cluster-architecture/control-plane/README.md), [Staged Configuration Rollouts](../../../devops-platform/release-strategies/staged-configuration-rollouts/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Signs at 400 Crossings</a></td><td>How a million drivers a day are directed by somebody whom they never meet</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Flood in the Office</a></td><td>What stops on the day the office is under water, and what doesn't</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Clever Sign & Empty Order</a></td><td>Two good ideas that stop the whole town, and what Pavel does instead</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Town to Computers</a></td><td>Which part of a computer system is the office, the sign and the ladder</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 12 minutes</td></tr>
    <!-- Two Planes -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Two Planes</h3>
    <h8>Who does what</h8></td>
    <td nowrap><code>TP-05</code></td><td><a href="#tp-05">Two Planes & Their Parts</a></td><td>Which way a request takes, and which way a change</td></tr>
    <tr><td nowrap><code>TP-06</code></td><td><a href="#tp-06">Change Rate vs Request Rate</a></td><td>Why one decision for 144 million requests wants another kind of machine</td></tr>
    <tr><td nowrap><code>TP-07</code></td><td><a href="#tp-07">Sorting Your Own Actions</a></td><td>How to say of any action which half it belongs to</td></tr>
    <tr><td nowrap><code>TP-08</code></td><td><a href="#tp-08">Handing Out a Table</a></td><td>Who calls whom, and what a proxy does with a new version</td></tr>
    <tr><td nowrap><code>TP-09</code></td><td><a href="#tp-09">Stages & Trains</a></td><td>How a bad table is stopped after one proxy, without holding up 30 changes an hour</td></tr>
    <tr><td nowrap><code>TP-10</code></td><td><a href="#tp-10">What Goes On without the Office</a></td><td>What five systems still do without a control plane, and what fails first</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 29 minutes</td></tr>
    <!-- The Way of a Table -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Way of a Table</h3>
    <h8>From the command to the last proxy</h8></td>
    <td nowrap><code>SM-11</code></td><td><a href="#sm-11">One Change in Slow Motion</a></td><td>What happens in the 19 minutes between Ingrid's command and proxy 400</td></tr>
    <tr><td nowrap><code>SM-12</code></td><td><a href="#sm-12">Swap without a Pause</a></td><td>How 50,000 routes change between two requests, without a lock</td></tr>
    <tr><td nowrap><code>SM-13</code></td><td><a href="#sm-13">xDS on the Wire</a></td><td>What Envoy and its control plane write to each other, and how a proxy says no</td></tr>
    <tr><td nowrap><code>SM-14</code></td><td><a href="#sm-14">Snapshots vs Deltas</a></td><td>Send the whole table or only what changed, and what each costs</td></tr>
    <!-- Limits -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>Four ways to lose the independence</h8></td>
    <td nowrap><code>LM-15</code></td><td><a href="#lm-15">Hidden Runtime Dependencies</a></td><td>The question that's asked "just once" for each request, and how to find it</td></tr>
    <tr><td nowrap><code>LM-16</code></td><td><a href="#lm-16">Age of a Table</a></td><td>How long the last good table is good, and what ends it</td></tr>
    <tr><td nowrap><code>LM-17</code></td><td><a href="#lm-17">Reconnect Overload</a></td><td>Why a control plane that comes back is knocked down again</td></tr>
    <tr><td nowrap><code>LM-18</code></td><td><a href="#lm-18">Circular Recovery Dependencies</a></td><td>How the way back can need the thing that's broken</td></tr>
    <tr><td nowrap><code>LM-19</code></td><td><a href="#lm-19">Both Planes in One Box</a></td><td>Where the two words come from, and why a network card can't ask</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>One flood, one empty order, one key in the office</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Cloudflare, November 2, 2023</a></td><td>How the office was dark for hours while the signs stood</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Google Cloud, June 12, 2025</a></td><td>An order with an empty line, in all crossings within seconds</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Facebook, October 4, 2021</a></td><td>The key to the office that hung in the office</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 15 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Start here</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Office, Sign & Copy</a></td><td>From a table in memory to a proxy that starts without its control plane</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Empty Field in a Table</a></td><td>Send the order with the empty line to four proxies, with and without the two rules</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Break It: Just One Question</a></td><td>Put the radio on the sign, then freeze the office and kill it</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>Four tasks: sort, let entries expire, spread a crowd, find a circle</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Formulas & Glossary</a></td><td>The six sums and the words of this page</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
The signs of a small town. No computer needed.

<a id="id-01"></a>
## `ID-01` Signs at 400 Crossings
<!-- The Idea | A scene | How a million drivers a day are directed by somebody whom they never meet -->
Millbrook has 400 crossings and one traffic office. In the office sits Ingrid. She has the map of the town, and about once a week she decides something: Mill Street becomes one-way. Then Pavel takes the ladder, drives to the crossing and changes the sign.

![A wooden post at the edge of a small town with four blue signs. Two name the roads G61 and P53. The arrow under the first points to the left, the arrow under the second to both sides](./figures/street-signs.jpg)
*Figure 1: Two roads and two arrows. The post doesn't know who chose them, and nobody who reads them has to ask. Photo: Eyerlykc, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Street_signs_in_Macksburg.jpg). Cropped and scaled down.*

The drivers of Millbrook look at these signs a million times a day. None of them has ever heard of Ingrid.

![On the left the traffic office with Ingrid and her map, on which Mill Street is one-way. Pavel walks to a crossing with his ladder, about once a week. On the right three cars pass the sign. A million looks a day, and nobody asks the office](./figures/millbrook.svg)
*Figure 2: One decision a week on the left, a million looks a day on the right. The sign stands between them, and it works alone.*

So there are two jobs in this town:

- **Deciding** is rare, and it has to be right. Two people who make Mill Street one-way in opposite directions would be a disaster. That's why there's one office with one map.
- **Directing** happens all the time, and it has to be there. A sign doesn't think. It stands in the rain and says what was painted on it.

Between two decisions lie seven days with a million looks each: seven million looks for one decision.

<a id="id-02"></a>
## `ID-02` Flood in the Office
<!-- The Idea |  | What stops on the day the office is under water, and what doesn't -->
One Monday the river is in the traffic office. The map floats, the telephone is dead, and Ingrid can't get in.

![Three pictures. The traffic office stands in water. A bus passes a sign as on any other day. Pavel's ladder stands next to a sign with a question mark](./figures/flood.svg)
*Figure 3: The office has failed and the town drives on. Only what's new has to wait.*

And in the town? The signs still stand. The bus is on time. A driver who comes to Mill Street turns where the arrow points, as on every other day. Only one thing can't be done today: change something.

With each day that passes, the signs fit a little less. A bridge is closed on Wednesday, and the sign still sends people there. After a day hardly anybody minds. After a few months it would hurt.

There's one more thing that nobody had thought about. To get the pumps going, somebody needs the key to the cellar. It hangs on a hook inside the office.

<a id="id-03"></a>
## `ID-03` Clever Sign & Empty Order
<!-- The Idea |  | Two good ideas that stop the whole town, and what Pavel does instead -->
There are two ways to ruin this quiet arrangement. Both sound like progress.

**The clever sign.** Somebody invents a sign with a radio. For each car it asks the office: "Which way today?" It's only a short question, and changes arrive at once. It works for a year. Then comes the flood.

![Two pictures. In the first a sign with a radio asks the office and a car passes. In the second the office doesn't answer, and three cars wait in front of the sign](./figures/radio-sign.svg)
*Figure 4: The radio sign has made the office part of every single drive. Now the flood is everywhere.*

Nothing is wrong with the 400 signs. They just can't do anything alone any more.

**The empty order.** The town wants new signs everywhere, and Pavel gets helpers, so that all 400 are done in one night. On the order the line for the arrow is empty, by mistake. The helpers are quick and do what the paper says.

![Two pictures. An order for all 400 crossings on which the line for the arrow is empty. The next morning 24 small signs stand on the town map, and all are blank](./figures/empty-line.svg)
*Figure 5: No change was ever done so fast, and no driver was ever directed so badly. 24 signs stand for the 400.*

What helps against it is dull. Pavel reads the order before he takes a sign down. If it makes no sense, the old sign stays up. And he begins with one crossing and watches it for a day.

![Two pictures. Pavel stands in front of signs that all still have their arrow and says: no arrow in it. In the second he watches a single blank sign, and all others have their arrow](./figures/careful.svg)
*Figure 6: The first rule stops the mistakes that can be seen on paper. The second keeps the others small.*

<a id="id-04"></a>
## `ID-04` From Town to Computers
<!-- The Idea |  | Which part of a computer system is the office, the sign and the ladder -->
When you open a web shop, your phone doesn't talk to one computer. A row of machines at the entrance looks at what you want, "show me my basket", and sends it on to a machine that can do that. Each machine at the entrance has a **table** in its memory: basket goes here, payment goes there. That's the sign.

Somewhere else there's a program that knows how all these tables should look. Engineers tell it what to change, and it hands new tables out. That's the office. Its name is the **control plane**. All the machines that do the daily work form the **data plane**. (*Plane* means level here, like the floors of a house.)

```mermaid
flowchart LR
  E["Engineer<br/>(Ingrid)"] -->|"a few times an hour"| C["Control plane<br/>(the office)"]
  C -->|"new table<br/>(Pavel)"| D["Machines at the entrance,<br/>each with its table<br/>(the signs)"]
  P["Your phone<br/>(a driver)"] -->|"millions of times<br/>a second"| D
  D --> W["Machines that know<br/>baskets and payments"]
```
*Figure 7: Your request takes the lower way. It never passes the office.*

| Word | In Millbrook | In plain words |
|---|---|---|
| **Control plane** | the office with the map | the part that decides how things should be |
| **Data plane** | the 400 signs | the part that does the work for each customer |
| **Table** | what's painted on a sign | the rules that a machine keeps with it |
| **Request** | a driver at a crossing | one thing that a customer wants right now |
| **Distribution** | Pavel's round with the ladder | bringing new rules to every machine |
| **Check** | Pavel reads the order | refusing rules that can't be right |
| **Stages** | one crossing first | changing a few machines, looking, then the rest |
| **Last good table** | the old sign that stays up | what a machine goes on with if nothing better comes |

**Where the picture stops being true.** A driver in front of a blank sign can think: they look left and right and drive on. A machine with an empty table can't, it fails for everybody. And Pavel and his helpers need a night for 400 crossings. A program needs a second, so a mistake is everywhere before anybody has seen it.

**Where you've met it.** Cloudflare is a company that stands in front of millions of websites and passes their visitors on. On November 2, 2023, one of the data centers that it uses, a building full of computers, lost its power. For hours its customers had trouble changing their settings. The visitors of the websites still got through [[1]](#r1). You may have used one of them that day without noticing anything. The opposite happened in June 2025, when empty fields in a table of Google's made many of its services fail around the world [[2]](#r2). [Level 3](#rc-20) tells both.

**In one breath**: one part of a system decides, another does the work, and the second keeps the rules with it. So the deciding part can fail, and the work goes on with the last rules. It stays that way only as long as nobody asks the office about each customer, and as long as new rules are checked and tried in one place first.

How does the table get to 400 machines, and how long is an old one still good?

# Level 2: How it works
Millbrook grows. Instead of a million looks a day, there are 1.2 million a second.

It's now a web shop, and Ingrid is one of its engineers. A **server** is a computer that answers others over the network, and a **request** is one such question, for example `GET /cart`: "give me the basket". At the entrance stand 400 **proxies**. A proxy is a program that takes requests and passes each on to a server behind it that can answer. These servers behind it are the **backends**, and a group that does the same job is a **pool**, such as `cart-v1`. A line of the table is a **route**: "`/cart` goes to pool `cart-v1`". **Configuration** is the general word for such rules, and each state of the table has a number, its **version**.

There are two ways through the system. They meet in one place only, the table in the memory of a proxy.

![Above, Ingrid sends 30 changes an hour into the control plane: check, truth with version 813, hand out. Below, shoppers send 1.2 million requests a second to the data plane with proxy 1 on table 813 and proxies 2 to 400 on 812, and from there they go to the backends cart-v1 and cart-v2. A dashed arrow brings tables from above to below](./figures/two-planes.svg)
*Figure 8: Only the dashed arrow connects the two halves. A request never travels along it.*

**The way of a request**, a million times a second:

1. The request `GET /cart` reaches one of the proxies.
2. The proxy looks for `/cart` in its own table and finds `cart-v1`.
3. It sends the request to a living backend of this pool and brings the answer back.

## Reference fleet
| Parameter | Value | Origin |
|---|---|---|
| Proxies | 400 | set |
| Requests | 1.2 million/s in all, 3,000/s for each proxy | set, calc |
| Changes to routes | 30 an hour | set |
| Table | 50,000 routes of 400 bytes = 20 MB | set, calc |
| Machines of the control plane | 3, each keeps the whole truth | set |
| Backends | 2,000, each is replaced after 24 hours on average, 60 % busy. So 2,000 ÷ 24 = 83 new addresses an hour | set, calc |
| Stages of a change | 1 proxy for 1 minute, 4 for 5 minutes, 40 for 10 minutes, then all 400 | set |
| Trains | the changes that wait leave together, every 20 minutes, about 10 at a time | set, calc |
| Control plane is there | 99.9 % of the time | set |
| Proxies are there | 99.99 % of the time | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="tp-05"></a>
## `TP-05` Two Planes & Their Parts
<!-- Two Planes | Who does what | Which way a request takes, and which way a change -->
A request follows the table. Who writes the table? That's the upper way in the picture.

**The way of a change**, 30 times an hour:

1. Ingrid sends: "`/cart` goes to `cart-v2`".
2. The control plane **checks** it. Does the pool exist? Is a field empty?
3. It **stores** the new table as version 813 on its three machines.
4. It **hands out** version 813, first to one proxy, later to all.
5. Each proxy checks it once more, swaps its table and reports: "I run 813."

| Part | Its job | If it's missing |
|---|---|---|
| Check | refuses what can't be right | nonsense reaches the proxies |
| Truth | one table with one version, on three machines | no changes |
| Hand out | brings versions to the proxies and collects their answers | the proxies keep the old table |
| Proxy | looks into its table, passes requests on, notices dead backends | the other 399 take over its requests |

The terms come from network technology, from [routers](#lm-19) [[3]](#r3). Amazon's engineers describe them this way: the control plane makes changes and brings them to where they take effect, the data plane is the daily business [[4]](#r4).

<a id="tp-06"></a>
## `TP-06` Change Rate vs Request Rate
<!-- Two Planes |  | Why one decision for 144 million requests wants another kind of machine -->
Ingrid's office takes one decision for seven million looks. In the web shop the distance is larger still:

1,200,000 requests/s × 3,600 s ÷ 30 changes = **144 million requests for each change**.

Two jobs that are so far apart want opposite things.

| | Control plane | Data plane |
|---|---|---|
| Must above all | be right: one truth, no two answers | be there: an old answer beats none |
| If it can't reach the others | it stops accepting changes | it goes on with what it has |
| Work for each case | a lot: check, store, compare | almost nothing: one look into memory |
| Machines | 3, careful ones | 400, all alike, each replaceable |
| Grows with | the number of things that are managed | the number of requests |
| May be down | 8.76 hours a year at 99.9 % | 53 minutes a year at 99.99 % |

The first two rows are a famous choice. **Consistency** means that everybody gets the same, newest answer. **Availability** means that everybody gets an answer. If machines can't reach each other, one of the two has to give way: that's the [CAP theorem](../../../distributed-systems/fundamental-limits/cap-theorem/README.md). The split lets you choose once for each half. The office takes consistency and may say "not now". The signs take availability and always answer.

What does the split buy? A control plane that's down for 8.76 hours a year holds up 8.76 × 30 = **263 changes**. If each request needed it, the same hours would cost 8.76 × 3,600 × 1.2 million = **37.8 billion requests**.

A control plane also fails more often than its proxies, because it has more moving parts. That's the experience of Amazon's engineers, and one of their reasons for the split [[4]](#r4).

**When it isn't worth it.** A program with one server and one configuration file has both planes in it, and it can stay that way. The split costs a second system that has to be built, watched and upgraded, and changes no longer work at once. It pays when many machines need the same rules and must go on without the place that writes them.

<a id="tp-07"></a>
## `TP-07` Sorting Your Own Actions
<!-- Two Planes |  | How to say of any action which half it belongs to -->
Ask two questions about an action. Does it happen for each request of a customer? And must it work while nobody can change anything? Twice yes means data plane.

Four things in the table need a word. A [virtual machine](../../../cloud/compute/virtual-machines/README.md) is a rented part of a computer that behaves like a whole one. A **bucket** is a named place for files in a cloud. **DNS** is the address book of the internet: it turns a name such as `shop.example` into the number under which a server is reached. A **packet** is a small piece of data on its way through a network.

| Action | Plane | Why |
|---|---|---|
| start a virtual machine | control | finds a place, stores a new truth |
| a packet to a running machine | data | the way is known already |
| create a storage bucket | control | a name is given out once in the world |
| read or write an object in it | data | each customer, all the time |
| change a DNS entry | control | the truth changes |
| answer a DNS question | data | read from a copy |
| notice that a backend is dead, and leave it out | **data** | can't wait for a decision from outside |
| start ten more backends because it's full | **control** | makes new things. Plan for the day it doesn't work |
| "may this user do that?" | **data**, with rules from control | it's asked for each request |

The last three are the ones that people sort wrongly. A **health check** is a small test request every few seconds: "are you still there?" Whoever puts it into the control plane gets proxies that send shoppers to dead machines during a flood. Whoever counts on starting more machines during an outage counts on the office. On October 20, 2025, new machines couldn't be started normally in Amazon's region in Virginia for hours, while those that ran before stayed healthy the whole time. The [page about virtual machines](../../../cloud/compute/virtual-machines/README.md#rc-29) tells that day. That's why a careful plan keeps the spare machines running all the time: [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md).

<a id="tp-08"></a>
## `TP-08` Handing Out a Table
<!-- Two Planes |  | Who calls whom, and what a proxy does with a new version -->
Pavel's round has five stops: **check**, give it a **version**, **offer** it, **fetch** it, **swap** it. The interesting choice is who calls whom.

| Way | How | Good | Bad |
|---|---|---|---|
| **Proxies ask** again and again (poll) | "Anything newer than 812?", every few seconds | simple, repairs itself | a change waits for the next question |
| **Proxies keep a line open** (stream) | they call once, the control plane sends when there's news | news within milliseconds | many open lines, and all of them come back at once after a failure |
| **Control plane calls** each proxy (push) | it goes through its list | the small side sets the pace | it must know every proxy |
| **A file in the middle** | the control plane writes, the proxies fetch from storage | the storage carries the load | one more part that has to be there |

The proxies are a hundred times as many as the control machines. That's a risk whenever the many call the few, and Amazon writes that such a fleet needs careful tuning from about that ratio on [[5]](#r5). [Reconnect Overload](#lm-17) shows what happens without it.

**Which one?** With a handful of proxies and a change now and then, let them ask every few seconds: that's an evening's work, and it's what we build at the end. With hundreds of proxies and addresses that change every minute, take the open line, and plan for the day on which all lines break at once. Choose the file if many thousands fetch the same table and a few seconds of delay are fine. It's the wrong choice if the storage itself needs your proxies to be reached.

What such a line carries, letter by letter, is shown in [xDS on the Wire](#sm-13).

<a id="tp-09"></a>
## `TP-09` Stages & Trains
<!-- Two Planes |  | How a bad table is stopped after one proxy, without holding up 30 changes an hour -->
Pavel begins with one crossing. The fleet does the same: one proxy, then 1 %, then 10 %, then all.

| Minute | Proxies on the new version | Requests that meet it |
|---:|---:|---:|
| 0 | 1 | 3,000/s |
| 1 | 4 (1 %) | 12,000/s |
| 6 | 40 (10 %) | 120,000/s |
| 16 | 400 | 1,200,000/s |

Between two stages somebody has to look, and that's a program: it compares the errors of the proxies with the new table with those of the others, and stops if they differ.

One change needs 16 minutes. If each went alone, 60 ÷ 16 = 3.75 changes an hour would fit, and there are 30. So changes travel together: every 20 minutes a **train** leaves with the 10 that wait. A change then waits 10 minutes on average and at most 20, and after 16 more it's everywhere.

- **What it costs**: if one change on the train is bad, nine good ones go back with it.
- **What must not wait for a train**: the backends. A dead one is noticed by the health check in the proxy. New ones, 83 an hour, take a fast way of their own: the control plane sends their addresses within seconds, without stages. That's bearable because the proxy uses a new address only when it answers the health check. The fast way needs a brake of another kind: a change that removes half of a pool at once is held back.
- **The emergency way**: undoing a change goes back to a version that has already run on all 400. It needs no stages. A *new* idea at three in the morning does, even if somebody is in a hurry.

![Three fields of 400 squares each. All at once: every square is red, 720 million requests fail in 10 minutes. One proxy first: one square is red, 180,000 requests fail in one minute. Checked by the proxy: no square is red, the old table stays](./figures/blast.svg)
*Figure 9: One mistake, three sizes, if it breaks every request of a proxy. By hand: 1.2 million/s × 600 s = 720 million, and 3,000/s × 60 s = 180,000. Computed by `sums.py`.*

The ten minutes and the one minute are set: a person has to understand what happened, the comparing program doesn't. More about it: [Staged Configuration Rollouts](../../../devops-platform/release-strategies/staged-configuration-rollouts/README.md).

<a id="tp-10"></a>
## `TP-10` What Goes On without the Office
<!-- Two Planes |  | What five systems still do without a control plane, and what fails first -->
"It works without the control plane" is never true for ever. Something in the data plane has an end date, and somebody should know which. Often it's a **certificate**, a kind of identity card for a server that's valid for a certain time.

| System | Goes on | Doesn't | The first thing that runs out |
|---|---|---|---|
| **Kubernetes** runs programs on many machines | programs that run, and the ways between them [[7]](#r7) | start, stop, replace after a machine dies | **passes for other services**: programs show them to prove who they are, each has its own end, and the control plane renews them [[8]](#r8). **After a year at most**: its own certificates, if it was set up with the tool `kubeadm` and nobody renewed them [[9]](#r9) |
| **The proxies** of this page | every route in the table | new routes, new backends | **after half a day**: too many backends in the table are gone, see [Age of a Table](#lm-18) |
| **DNS**, a second server with a copy | answers from the copy | new names, changed addresses | **after 2 to 4 weeks**: the copy expires. That's the range an old recommendation gives [[10]](#r10) |
| **Amazon S3** stores objects | reading and writing objects | creating buckets anywhere may fail if one region has trouble [[11]](#r11) | not stated in Amazon's document. Look at the end date of your own access passes |
| **A [CDN](../../../networking/proxies-cdns/content-delivery-networks/README.md)** (content delivery network) keeps copies of files near the readers | files that it has, and fetching others | changing settings, removing a file early | **when you need it**: a wrong file that can't be taken back |

Write such a line for your own system. If nobody knows what belongs in the last column, turn the control plane off in a test for as long as you claim to survive.

We know now what each half does. What happens inside a proxy in the moment of the swap, and what do 400 of them do when they all come back at once?

# Level 3: Under the hood
The same shop, now with milliseconds, bytes and the days on which it goes wrong.

## Reference control plane
| Parameter | Value | Origin |
|---|---|---|
| What each of the 3 machines can send | 250 MB/s, so 750 MB/s together | set |
| How long a proxy waits for a whole table | 5 s, then it hangs up and throws away what it has | set |
| Checking a change against all 50,000 routes | 40 ms | set |
| Storing it on two of three machines | 1.5 ms: 0.6 ms to the neighbor and back, 0.9 ms to write | set |
| A call inside the data center | 0.25 ms | set |

A change counts as stored when two of the three machines have it on disk. How three machines agree without ever having two truths is the subject of [Raft](../../../distributed-systems/consensus/raft/README.md).

<a id="sm-11"></a>
## `SM-11` One Change in Slow Motion
<!-- The Way of a Table | From the command to the last proxy | What happens in the 19 minutes between Ingrid's command and proxy 400 -->
Ingrid sends the basket to the new pool, `cart-v2`. This is Pavel's round, with the times of the reference fleet.

![Slow motion in eight steps. The change 813 goes from Ingrid to the control plane, is checked and stored. Three minutes later proxy 1 gets table 813 and confirms it. Then proxies 2 to 4 follow, then up to 40, then all 400. A counter of the requests runs along, to 1,368 million](./figures/rollout.svg)
*Figure 10: 1.4 billion requests go through while one change arrives. None of them waits for it. The times are set in the two reference tables.*

| Time | What happens | In Millbrook | Requests so far |
|---:|---|---|---:|
| 0 | Ingrid sends `/cart → cart-v2` | she writes the order | 0 |
| 40 ms | the check has tried it on a copy of the whole table: no empty field, the pool exists | she reads it once more | 48,000 |
| 41.5 ms | two of three machines have version 813 on disk | it's in the map | 49,800 |
| 3 min | the next train leaves, proxy 1 fetches 813, checks it, swaps | the first crossing | 216 million |
| 3 min, 1 ms | proxy 1 reports: "I run 813" | Pavel calls: "It's up" | 216 million |
| 4 min | a program has compared its errors with the others': no difference, so proxies 2 to 4 follow | three more signs | 288 million |
| 9 min | 40 proxies run 813 | every tenth sign | 648 million |
| 19 min | all 400 run 813 | the whole town | 1,368 million |

In between, the fleet has two truths: a shopper who loads the basket twice may meet version 812 and then 813. That isn't a mistake, it's the price of the stages. So both versions have to work side by side. `cart-v1` may be switched off only when the last proxy has confirmed 813, and not when Ingrid's command came back with "OK".

<a id="sm-12"></a>
## `SM-12` Swap without a Pause
<!-- The Way of a Table |  | How 50,000 routes change between two requests, without a lock -->
A sign that's being repainted says nothing for a minute. A proxy with 3,000 requests a second can't take that minute. So it never repaints. It builds the new table next to the old one and then changes one single thing: where the name `table` points.

![Request A began at version 812 and still reads the old table, in which /cart goes to cart-v1. The name table now points to the new one, in which /cart goes to cart-v2. Request B, which began later, reads this one. The other 49,999 routes are the same](./figures/swap.svg)
*Figure 11: The old table lives until the last request that began with it has finished.*

1. The new table is built in memory. That may take a second, and nobody waits for it.
2. One write of 8 bytes, an address, makes it the current one. The processor does that as a whole: there's no moment with half an address.
3. A request takes the address **once**, when it begins, and keeps it. A request that looked twice could find the route in 812 and the pool in 813.
4. When nobody holds the old table any more, its memory is freed. For a short time there are 40 MB instead of 20.

Envoy does it this way for each of its worker threads (a **thread** is one line of work in a program, and a proxy has several). The main thread talks to the control plane and builds the new state, then every worker gets the message to switch. So a worker never waits for a lock while it serves a request [[13]](#r13). Linux calls the same idea [RCU](../../../operating-systems-virtualization/kernel-internals/read-copy-update/README.md), read-copy-update.

How cheap is a look at the sign, and how expensive a question to the office? Measured with a table of 50,000 routes:

```text
$ python3 ask.py
look into the own table           162 ns
ask the program next door      26,567 ns = 164 times as long
```

This ran on an Apple M1 Max, in Python. The computer was busy with other work, and the look took between 71 and 162 ns from run to run. So only the order of magnitude counts: around a hundred nanoseconds against tens of thousands. The question here goes only to another program on the same computer, and the answer comes from the same kind of table. So nearly all the time is the way there and back, although there's no network in between. Over the network of a data center it would be 0.25 ms = 250,000 ns.

<a id="sm-13"></a>
## `SM-13` xDS on the Wire
<!-- The Way of a Table |  | What Envoy and its control plane write to each other, and how a proxy says no -->
Pavel reports back what he did at each crossing. **Envoy** is a widely used proxy, and its protocol for this is called **xDS**. The *x* stands for a kind of table: `C` for pools (Envoy says *cluster*), `E` for their addresses (*endpoint*), `L` for the ports it listens on, `R` for routes.

First Envoy must know where its office is. It reads that from a file when it starts. (YAML is a way to write settings as text, and gRPC is a way for programs to call each other over a line that stays open.) The file is short, because everything else comes over that line:

```yaml
node: { id: proxy-1, cluster: entrance }
dynamic_resources:
  ads_config:                        # one line for all kinds of tables, in order
    api_type: GRPC
    transport_api_version: V3
    grpc_services:
      - envoy_grpc: { cluster_name: control }
  cds_config: { ads: {}, resource_api_version: V3 }   # pools
  lds_config: { ads: {}, resource_api_version: V3 }   # where to listen
static_resources:
  clusters:
    - name: control                  # the office. This address can't come from the office
      type: STRICT_DNS
      typed_extension_protocol_options:
        envoy.extensions.upstreams.http.v3.HttpProtocolOptions:
          "@type": type.googleapis.com/envoy.extensions.upstreams.http.v3.HttpProtocolOptions
          explicit_http_config:
            http2_protocol_options:
              connection_keepalive: { interval: 30s, timeout: 5s }   # notice a dead line
      load_assignment:
        cluster_name: control
        endpoints:
          - lb_endpoints:
              - endpoint: { address: { socket_address: { address: control.internal, port_value: 18000 } } }
```

If the line breaks, Envoy keeps the table that it has and tries again in the background. Its documentation recommends the `connection_keepalive`, so that it notices a dead line at all [[6]](#r6). An easy accident hides in the last line: the name `control.internal` is looked up in DNS, so DNS must work when the proxies start. (There's no Envoy on our computer, so this file and the letters below were written by hand and not run.)

**The letters.** This is version 813 on its way, written as text. On the wire it's a compact binary form.

```yaml
# control plane -> proxy 1: a DiscoveryResponse
version_info: "813"                     # which state of the table this is
nonce: "a7"                             # the number of this one letter
type_url: type.googleapis.com/envoy.config.route.v3.RouteConfiguration
resources:
  - "@type": type.googleapis.com/envoy.config.route.v3.RouteConfiguration
    name: shop
    virtual_hosts:
      - name: shop
        domains: ["*"]
        routes:
          - match: { prefix: "/cart" }
            route: { cluster: "cart-v2" }   # the change
          - match: { prefix: "/pay" }
            route: { cluster: "pay-v1" }
```

```yaml
# proxy 1 -> control plane: a DiscoveryRequest that says yes (ACK)
version_info: "813"                     # what I run now
response_nonce: "a7"                    # which letter I'm answering
type_url: type.googleapis.com/envoy.config.route.v3.RouteConfiguration
resource_names: ["shop"]
```

```yaml
# proxy 1 -> control plane: the same, if the field cluster had been empty (NACK)
version_info: "812"                     # still what I run
response_nonce: "a7"
type_url: type.googleapis.com/envoy.config.route.v3.RouteConfiguration
resource_names: ["shop"]
error_detail: { code: 13, message: "... cluster: value length must be at least 1 characters ..." }
```

The names of the fields are Envoy's [[12]](#r12), the values are those of this page. Two things are shortened. The first letter on a line also carries the `node` from the file above. And the real message names the whole way to the field, where the dots stand. The words after it come from the generator of these checks [[26]](#r26), and Envoy doesn't promise to keep them [[25]](#r25). Code 13 means "internal error", the only code that this part of Envoy uses for a refusal [[14]](#r14).

```mermaid
sequenceDiagram
  autonumber
  participant C as Control plane
  participant P as Proxy 1
  C->>P: version 812, nonce a6
  P->>C: runs 812, answers a6 (ACK)
  C->>P: version 813, nonce a7,<br/>empty field
  Note over P: check fails,<br/>812 stays in use
  P->>C: runs 812, answers a7,<br/>error_detail (NACK)
  Note over C: stop the train,<br/>tell Ingrid
  C->>P: version 814, nonce a8
  P->>C: runs 814, answers a8 (ACK)
```
*Figure 12: A refusal is an answer too. The proxy goes on with 812, and the control plane knows about it.*

- **Why two numbers?** The version says what the table is, the nonce says which letter is meant. With both, the control plane can tell "refuses 813" from "hasn't read 813 yet".
- **Not every mistake is refused.** The rule in Envoy's code says that the field `cluster` needs at least one character [[15]](#r15). A pool that doesn't exist is another matter: if routes come over this line, Envoy loads them by default and answers such requests with an error. A switch, `validate_clusters`, makes it refuse them [[23]](#r23). Without it, only the check in the control plane finds a misspelled pool.
- **The order matters.** First the new pool, then the route to it, then the old pool may go. In the wrong order requests go nowhere until the pool arrives. Envoy's documentation calls it "make before break" [[12]](#r12).
- **A refusal may be partial.** Envoy may have taken some entries of a letter and refused others [[12]](#r12). "Runs 812" is then only roughly true.

**Watch the versions.** The control plane knows which version each proxy confirmed last. Two numbers belong on a screen: how many proxies run an old version, and since when each one hasn't answered. A proxy that quietly stopped listening serves shoppers perfectly well, with the table of last month.

<a id="sm-14"></a>
## `SM-14` Snapshots vs Deltas
<!-- The Way of a Table |  | Send the whole table or only what changed, and what each costs -->
Pavel could bring a new sign, or he could call: "Turn the third arrow to the left." The call is shorter. But if he misses one call, all later ones are wrong.

A **snapshot** is the whole table, 20 MB. A **delta** is only the change, 400 bytes.

| Way | Sent in an hour | Share of what the 3 machines can send |
|---|---:|---:|
| Delta for each change | 30 × 400 × 400 bytes = 4.8 MB | 0.00% |
| Snapshot for each train | 3 × 400 × 20 MB = 24 GB | 0.89% |
| Snapshot for each change | 30 × 400 × 20 MB = 240 GB | 8.89% |
| Snapshot every minute, changed or not | 60 × 400 × 20 MB = 480 GB | 17.78% |
| Snapshot for each new backend | 83.3 × 400 × 20 MB = 667 GB | 24.69% |
| Snapshot every 10 seconds | 360 × 400 × 20 MB = 2,880 GB | 106.67%: **doesn't fit** |

By hand: 24 GB ÷ 3,600 s = 6.7 MB/s, and that's 0.89 % of 750 MB/s.

- **A delta needs a memory on both sides.** Who has what? After each broken line that has to be sorted out again. So a delta says "from 812 to 813", and a proxy that runs 811 asks for the whole table.
- **A snapshot repairs itself.** Whatever went wrong before, the next one makes it right.
- **"Changed or not" sounds wasteful and is a method.** The load is the same on the quietest day and on the worst. Amazon's network load balancers do it like that: their machines fetch one file every few seconds and load it even if nothing is new, and the file has its full size from the first day [[16]](#r16). Our table is too large for that rhythm: every 10 seconds would need 107 % of the line, once a minute 18 %.

The line about the backends shows why their addresses never travel with the whole table. xDS keeps them in a kind of their own, `E`, so that 83 small changes an hour don't move 50,000 routes.

**Our fleet** sends deltas, for routes with a train and for addresses at once, and a snapshot when a proxy starts or has lost its place. The snapshot is what makes the next topic dangerous.

<a id="lm-15"></a>
## `LM-15` Hidden Runtime Dependencies
<!-- Limits | Four ways to lose the independence | The question that's asked "just once" for each request, and how to find it -->
Nobody builds the sign with the radio on purpose. It comes in through a side door, with a sentence such as "we only check quickly whether the customer has paid".

A request that needs both halves is there only as often as both are: 0.9999 × 0.999 = 0.9989. The proxies alone are missing for 4.3 minutes a month, together with the question it's **47.5 minutes**. And the office gets 1.2 million ÷ 3 = 400,000 questions a second for each machine, instead of 30 changes an hour.

**Slow is worse than dead.** A dead program refuses at once. A frozen one lets each request wait until its time is up. With a limit of 0.5 s, a proxy with 3,000 requests a second soon holds 3,000 × 0.5 = 1,500 requests that do nothing but wait. [Break It](#by-25) shows both.

Where such questions hide:

| Place | The question | Without it |
|---|---|---|
| Permission | "is this key still valid?" to a central service | the proxy checks a signature itself, with keys that it already has |
| Limits | "how much of the quota is used?" | count on the spot, report later, let requests pass if the counter is silent |
| Feature switches | "is the new basket on?" for each request | a table in memory, renewed in the background |
| Names | a DNS look-up for the address of the control plane | keep the last answer |
| Logs | a request ends only when its log line is stored | a queue in memory that may lose lines |
| **The start** | "give me my first table" | a copy on disk |

The last row is forgotten most often. Envoy keeps its table in memory. A new process begins without one, asks, and waits up to 15 seconds for each kind of table before it goes on without it [[17]](#r17). So a proxy that restarts in the middle of an outage is an empty sign. The copy on disk is step 3 of [Build your own](#by-23).

**How to find them**: take the control plane away in a test. Cut the network between the halves for a day, freeze it for an hour, and then restart one proxy. A drawing of the system doesn't show the question, because whoever added it thought it too small to draw.

**When asking is right.** If an old answer does more harm than none, ask. A payment of a million euros may wait for the office. Then say so aloud: this request is part of the control plane, and it stops when that stops.

<a id="lm-16"></a>
## `LM-16` Age of a Table
<!-- Limits |  | How long the last good table is good, and what ends it -->
The signs in Millbrook fit a little less each day. How fast that goes depends on how much moves in the town. In the shop it's the backends: each is replaced after 24 hours on average, and the new one has an address that the old table doesn't know.

Take 2,000 backends that are replaced at random moments. After *t* hours the share *e*<sup>−t/24</sup> of the old addresses still lives. The proxies notice dead backends themselves and leave them out. So nothing fails at first, but fewer and fewer carry the load.

![Two lines over the age of the table in hours. The share of dead addresses rises from 0 to 63 % after 24 hours. The load on the living backends rises from 60 % to 100 % after 12.3 hours and goes on to 163 %](./figures/age.svg)
*Figure 13: After an hour nothing hurts. After half a day the last living backends are full, although hundreds of new ones stand idle next to them. Computed by `age.py`.*

```text
$ python3 age.py
   age  addresses dead  load on the others
   0 h       0 =   0%                60%
   1 h      82 =   4%                63%
   3 h     235 =  12%                68%
   6 h     442 =  22%                77%
  12 h     787 =  39%                99%
  24 h    1264 =  63%               163%

the others are full after 24 h x ln(1 / 0.6) = 12.3 h, when 40% are dead
half of the table is dead after 24 h x ln(2) = 16.6 h
thrown with dice, 6 h: 419 of 2000 dead
```

One row by hand, 6 hours: *e*<sup>−6/24</sup> = 0.7788. So 22.1 % are dead, and the others carry 60 % ÷ 0.7788 = 77 %. The last line throws dice for each backend instead, and gets close to the 442.

- **After 16.6 hours half of the table is dead.** There Envoy changes its mind. If fewer than 50 % of a pool look healthy, it assumes by default that the health check is wrong, and sends requests to all of them again [[18]](#r18). Half of them are gone.
- **A deployment is worse than time.** If a new version of the shop replaces all backends in ten minutes, the table is worthless in ten minutes. So the first order during an outage of the control plane is: **no deployments, no moving**. Freeze what the table describes.
- **An address can get a new owner.** Then the proxy finds a living server behind it, and it's somebody else's. That's why proxies and backends show each other a certificate.
- **Some entries should end by themselves.** A test that breaks one request in ten must stop when the office is silent. Envoy's protocol has a time limit for each entry for this case, and it's off unless somebody sets it [[12]](#r12).

So "keep the last good table" is right for routes and wrong for a temporary permission. Decide it for each kind of entry. Exercise 2 does.

<a id="lm-17"></a>
## `LM-17` Reconnect Overload
<!-- Limits |  | Why a control plane that comes back is knocked down again -->
The flood is over and the office opens. All 400 signs call in the same second.

Say the proxies have lost their tables, and each needs the whole 20 MB. That's 400 × 20 MB = 8,000 MB. Three machines send 750 MB/s, so it takes 8,000 ÷ 750 = **10.7 s**. That sounds harmless.

But all 400 are served at the same time, each with a small share. After 5 seconds every proxy has 750 × 5 ÷ 400 = 9.4 MB, not even half. Its patience is over. It hangs up, throws the half away and calls again. So do the other 399.

![Four lines over 60 seconds. Whoever calls again at once is never served. With a random wait after each failure the first proxy is served after 27 seconds and the last after 50. With a random wait before the first call all are served after 30 seconds. With 30 at a time all are served after 10.7 seconds](./figures/herd.svg)
*Figure 14: The blue line stays at zero for ever, with all three machines working at full speed. Computed by `herd.py`.*

```text
$ python3 herd.py
by hand: 400 x 20 MB = 8000 MB, at 750 MB/s 10.7 s. After 5 s each has 9.4 of 20 MB

                                     served   after  hang-ups     sent
all at once, again at once                0   never     48000   450 GB
random wait only after a failure        400    50 s      1775    30 GB
random wait before the first call       400    30 s         0     8 GB
30 at a time, the rest in line          400    11 s         0     8 GB

'never' was watched for 600 s
```

- **The first row is a trap that holds itself.** The control plane sends 750 MB in each second and finishes nothing. More patience would have been enough: with 11 seconds instead of 5, everybody is served.
- **Waiting only after a failure helps late.** Here the wait is random, at most 1 s after the first failure and twice as much after each further one, up to 30 s. The crowd needs several rounds before it has spread. Envoy's default values, 0.5 s to begin with and at most 30 s [[19]](#r19), are of this kind.
- **A random wait before the first call** avoids the crowd. It costs a fixed 30 seconds. Exercise 3 finds out how short it may be.
- **The best row is a line at the counter.** Thirty are served at a time and the rest wait without a time limit. 30 × 20 MB ÷ 750 MB/s = 0.8 s for each group. It's the control plane that decides here, and it knows best how much it can do. That's the reason why Amazon likes to let the smaller side set the pace [[5]](#r5).

The random rows use one throw of the dice. Another gives another curve, a few seconds to the side.

**Better still is not to need the table.** A proxy that kept its copy says "I run 812" and gets the 400 bytes to 813. Four hundred of these are 160 kB. The same rush in front of a cache is the subject of [Cache Stampede](../../cache-operations/cache-stampede/README.md).

<a id="lm-18"></a>
## `LM-18` Circular Recovery Dependencies
<!-- Limits |  | How the way back can need the thing that's broken -->
The key to the flooded office hangs in the office. In a data center it looks like this:

- The control plane runs on machines that the control plane starts.
- The tool that undoes a change is reached through the proxies that the change broke.
- The engineers log in through a service behind the same network.
- The status page is hosted by the system whose status it shows.

As long as everything runs, none of it can be seen. A circle shows only when the system has to start **from nothing**, and that almost never happens.

```mermaid
flowchart LR
  A["Proxies"] -->|"need a table from"| B["Control plane"]
  B -->|"lets engineers in with"| C["Login"]
  C -->|"is found through"| D["Names (DNS)"]
  D -->|"stands behind"| A
```
*Figure 15: Four sensible decisions, one circle. Each arrow means: can't start without.*

What helps:

1. **Write down the order** in which everything starts from nothing, and let a program look for circles (exercise 4).
2. **Cut each circle in one place** with something that needs nobody: a copy on disk, a fixed address in a file, a list of accounts for emergencies.
3. **Keep a second way in** that shares no part with the first. Try it once every few months. An emergency way that nobody has used is a guess.
4. **Do it for real**: start a small copy of the whole system from zero, on a normal Tuesday.

The general pattern has a page of its own: [Circular Dependencies](../../../engineering-craft/anti-patterns/circular-dependencies/README.md).

<a id="lm-19"></a>
## `LM-19` Both Planes in One Box
<!-- Limits |  | Where the two words come from, and why a network card can't ask -->
The words are older than the cloud. They come from routers, the machines that pass packets from one network to the next. In a large one you can touch both planes.

![A black device as high as a small refrigerator. In its upper half lie several flat cards with rows of sockets above each other, in its lower half two power supplies](./figures/cisco-6509.jpg)
*Figure 16: A Cisco 6509 switch. From above: four line cards with sockets, then two supervisors, the office and its spare. Photo: MrChrome, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:Cisco_6509.JPG). Scaled down.*

A processor on the supervisor talks to other routers, works out the best ways and writes them into a table. Special chips do the forwarding with a copy of it. In this model they sit on the supervisor too, and a line card can get its own on an add-on board [[24]](#r24). So the border runs between chips, and not neatly between the boards. The forwarding chips have no time for questions: a line of 100 Gbit/s carries up to 148.8 million of the smallest packets a second, so there are **6.7 nanoseconds** for each. (A smallest packet takes 84 bytes on the line: 100 billion ÷ 672 bits.) Our Python dictionary would be far too slow for that.

And if the supervisor restarts? The ways in the chips are still right. For this there's an addition to BGP, the protocol with which routers tell each other their ways. It's called **graceful restart**: a router announces beforehand that it can go on forwarding while its control plane restarts, and the neighbors keep its routes for an agreed time instead of deleting them at once. If it isn't back by then, they're removed [[20]](#r20). It's the rule from [Age of a Table](#lm-16), agreed between two machines: the last good table, with an end date.

<a id="rc-20"></a>
## `RC-20` Cloudflare, November 2, 2023
<!-- Real Cases | One flood, one empty order, one key in the office | How the office was dark for hours while the signs stood -->
**What people saw.** From 11:43 UTC customers of Cloudflare had trouble with its website and its programming interface, with which they change their settings. Statistics were missing as well. The company's network and its protection went on as expected. Customers couldn't make changes at times, but the traffic through the network wasn't affected [[1]](#r1).

**What happened inside.** The control plane ran mainly in three data centers in Oregon. The largest, run by another company, lost its power. One of its feeds had been off since 08:50. At about 11:40 a transformer had a fault, and the protection against it switched off the generators as well. Between 11:44 and 12:01 the batteries ran empty, before the generators were back. (Why the operator ran things this way is partly Cloudflare's guess, and the report says so.) That was planned for. A group of machines across all three buildings was meant to go on with two.

![Four rows from November 2, 08:00 to November 4, 06:00 UTC. The traffic of customers isn't affected. Power in the building is missing or partial from 11:44 to 22:48. Most changes are disturbed until 17:57 and stable again after that, a part of them from Europe. The last services need until November 4, 04:25](./figures/cloudflare.svg)
*Figure 17: The upper row is the data plane, the others are the office. Times from Cloudflare's report.*

**The cause.** Some services in the group that was meant to survive needed two others, for logs and statistics, which stood only in the building without power. The company had tested taking each of the other two buildings away, and also the group's own part of this one. It had never switched off the whole building. Some newer products had never been moved into the group at all.

**The way back** had the crowd from [Reconnect Overload](#lm-17). Most of the control plane went on in the other two buildings, and a small part had to move to spare sites in Europe. When the first services started there at 13:43, all the calls that had failed until then arrived at once and overwhelmed them. Limits on the number of calls brought it under control. At 17:57 most of it was stable, and on November 4 at 04:25 everything was back.

**What was changed.** Cloudflare announced that its control plane should run on its own worldwide network, even with all its main data centers off. It also announced tests in which a whole data center is removed.

In Millbrook: the office had two other rooms on dry land, but the only telephone book lay in the flooded one. The signs didn't care.

<a id="rc-21"></a>
## `RC-21` Google Cloud, June 12, 2025
<!-- Real Cases |  | An order with an empty line, in all crossings within seconds -->
**What people saw.** From about 10:45 in California, requests to the interfaces of [Google Cloud](../../../cloud/providers/google-cloud/README.md) and Google Workspace ended with error 503, "not available". Streams and rented machines that already ran weren't affected, according to Google's first report [[2]](#r2). It's the two planes once more, seen from the customer's side.

**What happened inside.** A program called Service Control is asked about each request to these interfaces: is it allowed, is there quota left? Google counts it among its control planes, and yet each request needs it. So it's a [question on the way](#lm-15), though a careful one: it's answered in the same region, from a copy of the rules. When the program crashed, the requests failed with it. On May 29 it had learned a new kind of check. The new code went out region by region, but it never ran during that rollout, because no rule used it yet.

On June 12 a rule with empty fields was inserted. Google's first report calls it an automated update. Rules are copied to all regions within seconds. In each region the program read the empty field, had no answer for "nothing", and crashed. It started again, read the same table, and crashed again.

![Five rows over the minutes after 10:45. The empty fields are in every region within seconds. The cause is found within 10 minutes, a switch is ready after 25 and rolled out after 40. Most regions recover from then on. Iowa has errors for up to 160 minutes, because too many restarts at once overload the database with the table](./figures/google.svg)
*Figure 18: The mistake needed seconds, the switch 40 minutes. In Iowa the crowd came on top. Times from Google's report.*

**The cause.** Google names three things: the code didn't handle the empty field, the new check had no switch that turns it on region by region, and the rules went to the whole world at once. The *program* had stages. The *table* had none.

**The way back.** A switch to turn this check off had been built in. In the large region in Iowa so many copies of the program restarted at once that they overloaded the database with the table. They had no random wait. It took up to 2 hours and 40 minutes there. (Google's first report counts from 10:49 to 13:49, three hours. The full report, a day later, starts at about 10:45 and gives the times used here.)

**What was changed.** Google announced that Service Control will let requests pass if one of its checks fails (*fail open*), that data for the whole world will be spread in steps with time to notice mistakes, and that its systems will be examined for random waits. The status page itself was down too, so the first message appeared about an hour after the crashes began.

In Millbrook: signs with a radio, and an office in every district. The helpers had been trained at one crossing after the other, but the order with the empty line went to all of them in one night.

<a id="rc-22"></a>
## `RC-22` Facebook, October 4, 2021
<!-- Real Cases |  | The key to the office that hung in the office -->
**What people saw.** Facebook's services couldn't be reached. Many of the tools with which its engineers work were affected by the same cause [[21]](#r21).

**What happened inside.** A **backbone** is a company's own network between its data centers. During routine work on it, somebody gave a command that was meant to find out how much capacity was free. It took down all connections of the backbone [[22]](#r22).

Then a rule of the data plane made it worse. Facebook's name servers stand in small locations around the world. If one can't reach the data centers, it takes itself off the internet, because it believes that it's ill. For one location that's right. On this day all of them came to the same conclusion. The name servers still ran, and nobody could reach them.

```mermaid
flowchart TB
  A["A command disconnects<br/>the backbone"] --> B["Name servers can't reach<br/>the data centers"]
  B --> C["Each one takes itself<br/>off the internet"]
  C --> D["Nobody finds<br/>Facebook's servers"]
  C --> E["Internal tools<br/>don't work either"]
  A --> F["The usual ways and the emergency<br/>way into the network are down"]
  E --> G["Engineers drive to<br/>the data centers"]
  F --> G
```
*Figure 19: One command, and the way to undo it was among the things that it broke. After Facebook's report.*

**The cause.** A program checks such commands and should have stopped this one. It had a bug. This was the control plane of a network: it did in one stroke, everywhere, what nobody had asked for.

**The way back.** The normal access and the separate emergency network were both down. Engineers had to drive to the data centers, where getting in and changing the devices is made difficult on purpose. Then everything came up with care, step by step: some data centers were using tens of megawatts less than usual, and a sudden return could have harmed the power supply and the caches. The company had practiced failures of whole regions, never one of the whole backbone.

**What was changed.** The report promises better tests, drills and resilience, without details. How long each step took isn't in it either.

Two rules of this page would have helped: [stages](#tp-09) for a command that reaches the whole network, and a [second way in](#lm-18) that shares no part with the first. There's a third one, which is our reading and not Facebook's: a sign that takes itself down when it's worried needs to know whether *all* signs are worried. Envoy's 50 % rule is such a brake.

In Millbrook: the key hung in the office, and the signs had been told to turn around when they can't hear Ingrid.

# Build your own
Five small steps in Python, version 3.9 or later, without anything to install. Put all files into one folder, under the names `step1.py`, `net.py`, `step2.py` and so on, because each step uses the ones before it. At the end you have an office that you can kill, freeze and feed with nonsense.

```mermaid
flowchart LR
  Y["You (the main program)"] -->|"PUT /cart"| C["control program"]
  C -->|"GET /table,<br/>20 times a second"| P["proxy"]
  Y -->|"GET /cart"| P
  P --> F[("table.json<br/>(from step 3)")]
  Y -.->|"kill"| C
```
*Figure 20: Three real programs that talk over the network of your computer. The arrow from control program to proxy is the way of the table: the proxy asks, the table comes back.*

<a id="by-23"></a>
## `BY-23` Office, Sign & Copy
<!-- Build Your Own | Start here | From a table in memory to a proxy that starts without its control plane -->
**Step 1: a sign.** The smallest data plane is a dictionary and a function.

```python
"""A proxy that answers from a table in its memory. Run: python3 step1.py"""

table = {"version": 1, "routes": {"/cart": "cart-v1", "/pay": "pay-v1"}}


def answer(path):
    pool = table["routes"].get(path)          # one look into memory, nobody is asked
    if pool is None:
        return 404, "no such route"
    return 200, f"sent to {pool.lower()}"


if __name__ == "__main__":
    for path in ["/cart", "/pay", "/cart", "/hats"]:
        print(path, *answer(path))
```

```text
$ python3 step1.py
/cart 200 sent to cart-v1
/pay 200 sent to pay-v1
/cart 200 sent to cart-v1
/hats 404 no such route
```

`table["routes"].get(path)` looks up a path and gives back the pool, or nothing. A path without a route gets 404, "not found". This proxy only says where it *would* send a request. That's enough for this page.

**Step 2: an office.** Now there are two real programs, and they have to talk. The plumbing for that lies in a file of its own, `net.py`, and knows nothing about tables:

```python
"""The plumbing for steps 2 to 5: programs that call each other. Nothing in here knows about tables."""
import atexit, http.client, json, os, signal, subprocess, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def call(port, method, path, body=None, wait=2.0):
    """One HTTP request to a program on this computer. Status 0 means: no answer."""
    try:
        c = http.client.HTTPConnection("127.0.0.1", port, timeout=wait)
        c.request(method, path, json.dumps(body) if method == "PUT" else None)
        r = c.getresponse()
        return r.status, r.read().decode()
    except (OSError, http.client.HTTPException):         # refused, too slow, or broken off in the middle
        return 0, "no answer"


def serve(answer):
    """Answer requests on a free port, and print the port so that the parent can read it."""
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            size = int(self.headers.get("Content-Length") or 0)
            try:
                status, text = answer(self.command, self.path, self.rfile.read(size))
            except Exception as e:                       # a bug in the program, not in the request
                status, text = 500, type(e).__name__
            self.send_response(status)
            self.send_header("Content-Length", str(len(text.encode())))
            self.end_headers()
            self.wfile.write(text.encode())
        do_PUT = do_GET
        def log_message(self, *args): pass
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    print(server.server_port, flush=True)
    threading.Thread(target=end_with_parent, daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:                            # Ctrl+C reaches the children too
        os._exit(0)


def end_with_parent():
    """The parent holds the other end of this line. When it's gone, however it ended, the line closes."""
    os.read(0, 1)
    os._exit(0)


def start(*args):
    """Start this file again as another program and read its port."""
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))    # so that atexit runs then as well
    p = subprocess.Popen([sys.executable, sys.argv[0], *map(str, args)],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    atexit.register(p.kill)                              # also after an error or Ctrl+C
    p.port = int(p.stdout.readline())
    return p


def until(port, version):
    """Wait for a state, not for a time."""
    end = time.time() + 20
    while call(port, "GET", "/version")[1] != str(version):
        assert time.time() < end, "the proxy never got there"
        time.sleep(0.01)


def show(what, result):
    print(f"{what:<34}{result[0] or '---'}  {result[1]}")
```

- `call` sends one request and gives back the status and the text. Status 0 means that nobody answered.
- `serve` answers requests. `127.0.0.1` is the address of your own computer, and a **port** is the number of one program on it. Port 0 means "any free one", so the program prints which one it got.
- `start` runs the same file a second time as another program, its child, and reads this number. No child may stay behind: `start` ends them when the main program ends, also after an error or Ctrl+C. And if the main program disappears without a word, its line to the child closes, and the child ends by itself.
- `until` waits until a proxy has a certain version, and `show` prints a line.

Now the two halves. `Control` keeps the truth and gives each change a version. `Proxy` fetches the table in the background, 20 times a second, and answers from memory. The two never meet inside a request.

```python
"""Two programs: the control plane decides, the proxy fetches its table and answers. Run: python3 step2.py"""
import json, sys, threading, time
from net import call, serve, show, start, until


class Control:
    """The office. It keeps the truth and hands out copies of it."""
    def __init__(self):
        self.table = {"version": 1, "routes": {"/cart": "cart-v1", "/pay": "pay-v1"}}

    def change(self, path, pool):
        routes = dict(self.table["routes"], **{path: pool})
        self.table = {"version": self.table["version"] + 1, "routes": routes}
        return 200, f"version {self.table['version']}"

    def answer(self, method, path, body):
        if method == "PUT":
            return self.change(path, json.loads(body))
        return 200, json.dumps(self.table)


class Proxy:
    """The crossing. It fetches the table in the background and answers from memory."""
    def __init__(self, control_port, table=None):
        self.control, self.table = control_port, table
        threading.Thread(target=self.fetch_forever, daemon=True).start()

    def fetch_forever(self):
        while True:
            status, text = call(self.control, "GET", "/table")
            if status == 200:
                self.take(json.loads(text))
            time.sleep(0.05)

    def take(self, new):
        self.table = new                                 # one assignment: a request sees old or new

    def answer(self, method, path, body):
        table = self.table                               # hold one version for this whole request
        if path == "/version":
            return 200, str(table["version"] if table else 0)
        if table is None:
            return 503, "I have no table"
        pool = table["routes"].get(path, "")             # "" if there's no such route. And if the pool is None?
        return (200, f"sent to {pool.lower()}") if pool != "" else (404, "no such route")


if __name__ == "__main__":
    if sys.argv[1:2] == ["control"]:
        serve(Control().answer)
    if sys.argv[1:2] == ["proxy"]:
        serve(Proxy(int(sys.argv[2])).answer)
    control = start("control")
    proxy = start("proxy", control.port)
    until(proxy.port, 1)
    show("GET /cart", call(proxy.port, "GET", "/cart"))
    show("change /cart to cart-v2", call(control.port, "PUT", "/cart", "cart-v2"))
    until(proxy.port, 2)
    show("GET /cart", call(proxy.port, "GET", "/cart"))
    control.kill(); control.wait()
    print("-- the control program is dead")
    show("change /cart to cart-v3", call(control.port, "PUT", "/cart", "cart-v3"))
    good = sum(call(proxy.port, "GET", "/cart")[0] == 200 for _ in range(500))
    show("GET /cart, 500 times", (200, f"{good} of 500 answered"))
    assert good == 500
    proxy.kill()
```

```text
$ python3 step2.py
GET /cart                         200  sent to cart-v1
change /cart to cart-v2           200  version 2
GET /cart                         200  sent to cart-v2
-- the control program is dead
change /cart to cart-v3           ---  no answer
GET /cart, 500 times              200  500 of 500 answered
```

What's new:

- **`take` is one line.** That's the swap from [Swap without a Pause](#sm-12). `answer` picks up `self.table` once and keeps it.
- **The office is really dead.** `kill` ends the program at once, and `---` means that nobody answered. The change is refused, and 500 of 500 requests are served.
- **`until` waits for a state**, not for half a second. A program that hopes that everything is ready after a fixed time fails on a slow day.

**Step 3: a copy on disk.** The proxy of step 2 has a weakness that the last line doesn't show: it must not restart. So it writes each new table to a file and starts from this file.

```python
"""The proxy keeps a copy of its table on disk. Run: python3 step3.py, and without the copy: python3 step3.py nocopy"""
import json, os, sys, tempfile, time
from net import call, serve, show, start, until
from step2 import Control, Proxy


class CarefulProxy(Proxy):
    def __init__(self, control_port, file):
        self.file, copy = file, None
        if os.path.exists(file):
            with open(file) as f:
                copy = json.load(f)                      # yesterday's table is better than none
        super().__init__(control_port, copy)

    def take(self, new):
        if self.table and new["version"] == self.table["version"]:
            return
        self.table = new                                 # serving comes first
        if self.file == "nocopy":
            return
        try:
            with open(self.file + ".new", "w") as f:
                json.dump(new, f)
                f.flush()
                os.fsync(f.fileno())                     # on the disk before it gets its name
            os.replace(self.file + ".new", self.file)    # whole or not at all
        except OSError as e:
            print("no copy written:", e, file=sys.stderr)    # a full disk mustn't stop changes


if __name__ == "__main__":
    if sys.argv[1:2] == ["control"]:
        serve(Control().answer)
    if sys.argv[1:2] == ["proxy"]:
        serve(CarefulProxy(int(sys.argv[2]), sys.argv[3]).answer)
    with tempfile.TemporaryDirectory() as folder:
        file = "nocopy" if "nocopy" in sys.argv else os.path.join(folder, "table.json")
        control = start("control")
        proxy = start("proxy", control.port, file)
        until(proxy.port, 1)
        show("change /cart to cart-v2", call(control.port, "PUT", "/cart", "cart-v2"))
        until(proxy.port, 2)
        while file != "nocopy" and '"version": 2' not in open(file).read():
            time.sleep(0.01)                             # the copy is written after the swap
        control.kill(); control.wait()
        print("-- the control program is dead, and now the proxy restarts")
        proxy.kill(); proxy.wait()
        proxy = start("proxy", control.port, file)
        show("version of the proxy", call(proxy.port, "GET", "/version"))
        show("GET /cart", call(proxy.port, "GET", "/cart"))
        proxy.kill(); proxy.wait()
```

```text
$ python3 step3.py
change /cart to cart-v2           200  version 2
-- the control program is dead, and now the proxy restarts
version of the proxy              200  2
GET /cart                         200  sent to cart-v2
```

And the same without the copy:

```text
$ python3 step3.py nocopy
change /cart to cart-v2           200  version 2
-- the control program is dead, and now the proxy restarts
version of the proxy              200  0
GET /cart                         503  I have no table
```

The proxy runs, it's healthy, and it's useless. Version 0 means that it has never seen a table.

The file gets its real name only when it's complete. A computer that loses power in the middle of writing leaves the old copy behind, and not half a new one.

<a id="by-24"></a>
## `BY-24` Empty Field in a Table
<!-- Build Your Own |  | Send the order with the empty line to four proxies, with and without the two rules -->
**Step 4.** Four proxies get a change in which the pool is missing. The main program can do it in three ways.

```python
"""Four proxies, one change with an empty field.
Run: python3 step4.py (nobody checks), step4.py stages (one proxy first), step4.py check (each proxy checks)"""
import json, os, sys, tempfile, time
from net import call, serve, show, start
from step2 import Control
from step3 import CarefulProxy

FLEET = 4


class StagedControl(Control):
    """Proxy 0 gets a new version first. The others get it when somebody says GO."""
    def __init__(self, mode):
        super().__init__()
        self.mode, self.released = mode, self.table

    def answer(self, method, path, body):
        if path == "/go":
            self.released = self.table
            return 200, f"version {self.table['version']} for everybody"
        if method == "GET" and self.mode == "stages" and path != "/table/0":
            return 200, json.dumps(self.released)
        return super().answer(method, path, body)


class CheckingProxy(CarefulProxy):
    def __init__(self, control_port, file, number, mode):
        self.path, self.mode, self.refused = f"/table/{number}", mode, 0
        super().__init__(control_port, file)

    def fetch_forever(self):
        while True:
            status, text = call(self.control, "GET", self.path)
            if status == 200:
                new = json.loads(text)
                bad = [p for p, pool in new["routes"].items() if not isinstance(pool, str) or not pool]
                if self.mode == "check" and bad:
                    self.refused = new["version"]        # keep the last good one, and say so
                else:
                    self.take(new)
            time.sleep(0.05)

    def answer(self, method, path, body):
        if path == "/seen":
            return 200, f"{max(self.table['version'], self.refused) if self.table else 0}"
        if path == "/state":
            return 200, f"runs {self.table['version']}" + (f", refused {self.refused}" if self.refused else "")
        return super().answer(method, path, body)


def seen(proxy, version):
    end = time.time() + 20
    while call(proxy.port, "GET", "/seen")[1] != str(version):
        assert time.time() < end, "the proxy never saw it"
        time.sleep(0.01)


if __name__ == "__main__":
    if sys.argv[1:2] == ["control"]:
        serve(StagedControl(sys.argv[2]).answer)
    if sys.argv[1:2] == ["proxy"]:
        serve(CheckingProxy(int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]).answer)
    mode = (sys.argv[1:] or ["none"])[0]
    with tempfile.TemporaryDirectory() as folder:
        control = start("control", mode)
        fleet = [start("proxy", control.port, os.path.join(folder, f"{n}.json"), n, mode) for n in range(FLEET)]
        for p in fleet:
            seen(p, 1)
        show("change /cart to an empty field", call(control.port, "PUT", "/cart", None))
        for p in fleet[:1] if mode == "stages" else fleet:
            seen(p, 2)                                   # with stages, only proxy 0 gets it now
        for n, p in enumerate(fleet):
            show(f"proxy {n}, {call(p.port, 'GET', '/state')[1]}", call(p.port, "GET", "/cart"))
        if mode == "stages":
            ok = call(fleet[0].port, "GET", "/cart")[0] == 200
            print("GO for the others:", "yes" if ok else "no, the change stops here")
        for p in [control, *fleet]:
            p.kill(); p.wait()
```

First as Google's table traveled, everywhere at once and unchecked:

```text
$ python3 step4.py
change /cart to an empty field    200  version 2
proxy 0, runs 2                   500  AttributeError
proxy 1, runs 2                   500  AttributeError
proxy 2, runs 2                   500  AttributeError
proxy 3, runs 2                   500  AttributeError
```

`AttributeError` is Python's way of saying that somebody used nothing as if it were something. The hole is in step 2: `answer` tests for an empty text `""`, but an empty field arrives as `None`, passes this test, and `None.lower()` fails. Step 1 tested `is None` and would have said 404. Google's program had a gap of the same kind: nobody had written down what to do with nothing. Our proxies are alive all the same, only this route is lost. Now with one proxy first:

```text
$ python3 step4.py stages
change /cart to an empty field    200  version 2
proxy 0, runs 2                   500  AttributeError
proxy 1, runs 1                   200  sent to cart-v1
proxy 2, runs 1                   200  sent to cart-v1
proxy 3, runs 1                   200  sent to cart-v1
GO for the others: no, the change stops here
```

One of four is broken, and the program that looks doesn't say GO. Now without stages, but each proxy checks what it gets:

```text
$ python3 step4.py check
change /cart to an empty field    200  version 2
proxy 0, runs 1, refused 2        200  sent to cart-v1
proxy 1, runs 1, refused 2        200  sent to cart-v1
proxy 2, runs 1, refused 2        200  sent to cart-v1
proxy 3, runs 1, refused 2        200  sent to cart-v1
```

Nothing is broken, although the bad table reached all four. Each still runs version 1 and says that it has refused version 2.

Why does one need both rules? The check finds only what somebody has thought of. A route to a wrong pool passes it. A stage then keeps the harm to one proxy, but only if somebody measures what gets worse. Our GO looks at the status alone, so it would wave a wrong pool through. A real one compares errors, times and orders with those of the other proxies.

<a id="by-25"></a>
## `BY-25` Break It: Just One Question
<!-- Build Your Own |  | Put the radio on the sign, then freeze the office and kill it -->
**Step 5.** Now the clever sign. `AskingProxy` has the same table as before. It only asks the office first, for each request, whether it may.

```python
"""Break it: a proxy that asks the control program about each request, "just once". Run: python3 step5.py"""
import signal, sys, time
from net import call, serve, start, until
from step2 import Control, Proxy

WAIT = 0.5                                               # seconds the proxy waits for the control program


class AskingProxy(Proxy):
    def answer(self, method, path, body):
        if path != "/version" and call(self.control, "GET", "/may-i", wait=WAIT)[0] != 200:
            return 503, "nobody told me whether I may"
        return super().answer(method, path, body)


def try_ten(port):
    good, begin = 0, time.time()
    for _ in range(10):
        good += call(port, "GET", "/cart", wait=5)[0] == 200
    each = (time.time() - begin) / 10
    return f"{good:>2} of 10 answered, " + (f"about {each:.1f} s each" if each > 0.1 else "under 0.1 s each")


if __name__ == "__main__":
    if sys.argv[1:2] == ["control"]:
        serve(Control().answer)
    if sys.argv[1:2] == ["table"]:
        serve(Proxy(int(sys.argv[2])).answer)
    if sys.argv[1:2] == ["asks"]:
        serve(AskingProxy(int(sys.argv[2])).answer)
    control = start("control")
    proxies = {"answers from its table": start("table", control.port), "asks each time": start("asks", control.port)}
    for p in proxies.values():
        until(p.port, 1)
    for state in ["healthy", "frozen", "dead"]:
        if state == "frozen":
            control.send_signal(signal.SIGSTOP)          # it takes the call and never answers
        if state == "dead":
            control.kill(); control.wait()
        for name, p in proxies.items():
            print(f"control program {state:<8} proxy {name:<23} {try_ten(p.port)}")
    for p in proxies.values():
        p.kill()
```

```text
$ python3 step5.py
control program healthy  proxy answers from its table  10 of 10 answered, under 0.1 s each
control program healthy  proxy asks each time          10 of 10 answered, under 0.1 s each
control program frozen   proxy answers from its table  10 of 10 answered, under 0.1 s each
control program frozen   proxy asks each time           0 of 10 answered, about 0.5 s each
control program dead     proxy answers from its table  10 of 10 answered, under 0.1 s each
control program dead     proxy asks each time           0 of 10 answered, under 0.1 s each
```

- **While all is healthy, nobody sees a difference.** Every test on a normal day passes.
- **Frozen is the worst case.** The program is stopped but not gone, so its port still takes the call and nobody answers. Each request waits the full 0.5 s and then fails.
- **Dead is quick**, and just as useless.
- **The upper line of each pair doesn't change.** That's the whole subject of this page in six lines.

**Try it yourself**: let `AskingProxy` answer from the table when the question fails, instead of sending 503. It then works in all three states. But in the frozen one each request still takes half a second.

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | Four tasks: sort, let entries expire, spread a crowd, find a circle -->
**1. Sort.** You run a service that sends text messages for other companies. Which plane do these belong to, and what should happen when the control plane is down? (a) a customer sends a message, (b) a customer registers a new sender name, (c) the service checks the customer's key, (d) the service chooses between three phone networks, (e) a new phone network is added, (f) the customer's monthly limit is counted.

<details><summary>Answer</summary>

- (a) **Data.** It has to work.
- (b) **Control.** It waits, with a clear message.
- (c) **Data.** Each message needs it. So each server holds the keys, or checks a signature without asking. The price: a key that's withdrawn during the outage works until the table is renewed. Give the entries an end, for example after a day.
- (d) **Data.** Which network is failing right now is seen by the servers themselves. The *rules* for the choice come from the control plane.
- (e) **Control.** It waits.
- (f) **Data for counting, control for the limit.** Each server counts and reports later. During the outage a customer may exceed the limit a little. Decide beforehand how much: that's cheaper than refusing messages to everybody.

</details>

**2. An end for some entries.** Write a table in which a route lives for ever, an experiment ends after a minute without news and a partner's access after an hour.

<details><summary>Answer</summary>

```python
"""Exercise 2: each entry says how long it may be used without the control plane. Run: python3 ex_age.py"""

table = {"/cart": ("cart-v2", None),                     # None: the last good entry is better than none
         "/test-errors": ("break-one-in-ten", 60),       # an experiment ends after a minute without news
         "/partner": ("partner-api", 3600)}              # an entry pass must be confirmed each hour


def answer(path, age):
    pool, good_for = table.get(path, (None, None))
    if pool is None:
        return "404"
    if good_for is not None and age > good_for:
        return "expired"
    return pool


for age, name in [(10, "10 s"), (600, "10 min"), (7200, "2 h")]:
    print(f"{name:>7} without news:", ", ".join(f"{p} {answer(p, age)}" for p in table))
assert answer("/cart", 10**6) == "cart-v2" and answer("/partner", 3601) == "expired"
```

```text
$ python3 ex_age.py
   10 s without news: /cart cart-v2, /test-errors break-one-in-ten, /partner partner-api
 10 min without news: /cart cart-v2, /test-errors expired, /partner partner-api
    2 h without news: /cart cart-v2, /test-errors expired, /partner expired
```

The age is counted from the last contact with the control plane, not from the last change. A table that hasn't changed for a month but was confirmed a second ago is fresh.

</details>

**3. How short may the wait be?** In [Reconnect Overload](#lm-17) the 400 proxies spread their first call over 30 seconds. Try shorter times. Where is the border, and why there? The file lies next to `herd.py`.

<details><summary>Answer</summary>

```python
"""How long must the random wait before the first call be? Run: python3 wait.py"""
import herd

print("wait up to   load   served after   hang-ups")
for longest in [2, 5, 7, 8, 10, 15, 30]:
    r = herd.run(lambda rng: rng.uniform(0, longest), lambda rng, n: rng.uniform(0, min(30, 0.5 * 2 ** n)))
    load = herd.N * herd.SIZE / longest / herd.SPEED
    print(f"{longest:>8} s{load:>8.0%}{r['end']:>12.0f} s{r['fails']:>11}")
```

```text
$ python3 wait.py
wait up to   load   served after   hang-ups
       2 s    533%          50 s       1638
       5 s    213%          36 s       1260
       7 s    152%          19 s        307
       8 s    133%          11 s          0
      10 s    107%          11 s          0
      15 s     71%          15 s          0
      30 s     36%          30 s          0
```

Below 8,000 MB ÷ 750 MB/s = 10.7 s more is asked for than can be sent. A little too much doesn't hurt yet: the open calls pile up slowly, and at 8 s the crowd is over before any single transfer takes longer than 5 seconds. At 7 s some do, they start again, and that makes the crowd larger. So the border lies between 7 and 8 s, for this patience and this throw of the dice. In practice take two to three times the 10.7 s: tables grow, and one of the three machines may be missing.

</details>

**4. Find the circle.** Write down who needs whom in order to start, and let a program find the order or the circle.

<details><summary>Answer</summary>

```python
"""Exercise 4: who needs whom in order to start? Run: python3 ex_circle.py"""

needs = {"proxies": ["control program"], "control program": ["store", "login"], "store": ["network"],
         "login": ["names (DNS)"], "names (DNS)": ["network"], "network": [], "remote access": ["login", "network"]}


def order(needs):
    """The order in which everything can start, or the circle that prevents it."""
    done, way = [], []
    def visit(x):
        if x in done:
            return None
        if x in way:
            return way[way.index(x):] + [x]
        way.append(x)
        for y in needs[x]:
            if circle := visit(y):
                return circle
        way.pop(); done.append(x)
    for x in needs:
        if circle := visit(x):
            return "circle: " + " needs ".join(circle)
    return "order: " + ", ".join(done)


print(order(needs))
needs["names (DNS)"] = ["proxies"]                       # somebody puts the name servers behind the proxies
print(order(needs))
assert order(needs).startswith("circle")
```

```text
$ python3 ex_circle.py
order: network, store, names (DNS), login, control program, proxies, remote access
circle: proxies needs control program needs login needs names (DNS) needs proxies
```

In the first list everything can start, from the network upward. One new arrow closes the circle: somebody puts the name servers behind the proxies, which is a sensible thing to do on an ordinary day. Run such a check whenever the list changes, not after the outage.

</details>

The other programs of this page print its tables: `python3 sums.py` the rates, volumes and stages, `herd.py` the crowd, `age.py` the old table, `ask.py` the measurement.

# Reference
For looking things up.

<a id="rf-27"></a>
## `RF-27` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right, and what's true instead -->
| What people say | What's true |
|---|---|
| "The control plane is the important part, so it needs the highest availability." | It needs the highest *correctness*. The highest availability belongs to the half that customers touch |
| "We've separated the planes, there are two services." | They're separated when one runs without the other. Two services that ask each other for each request are one |
| "The data plane survives without the control plane." | For a time. [Which entry runs out first](#tp-10), and when? |
| "Stale configuration is dangerous, so better fail." | For routes an old answer is nearly always right. For a permission it may not be. Decide for each kind of entry |
| "If something breaks, we start more machines." | Starting machines is a control plane action. Have them running before |
| "It's only configuration, not code." | At Google the code had stages and the table didn't. The table stopped the services |
| "We have backoff, so a reconnect is no problem." | Waiting *after* a failure lets the first crowd happen. Wait before the first call, or let the control plane serve a few at a time |
| "The health check belongs into the control plane, it's management." | Then a dead backend gets requests as long as the control plane is down |

<a id="rf-28"></a>
## `RF-28` Formulas & Glossary
<!-- Reference |  | The six sums and the words of this page -->
| Question | Formula | Here |
|---|---|---|
| Requests for each change | requests/s × 3,600 ÷ changes per hour | 144 million |
| Availability with a question | A<sub>data</sub> × A<sub>control</sub> | 0.9999 × 0.999 = 0.9989 |
| Time to hand out tables to all | machines × size ÷ speed | 400 × 20 MB ÷ 750 MB/s = 10.7 s |
| Will a crowd finish that calls all at once and again at once? | only if that time is below the patience of each caller | 10.7 s > 5 s: never |
| Share of dead entries after *t* | 1 − e<sup>−t ÷ mean life</sup> | 22 % after 6 h |
| When are the living ones full? | mean life × ln(1 ÷ busy share) | 24 h × ln(1 ÷ 0.6) = 12.3 h |
| Harm of a bad table | requests/s of a stage × time until it's undone | 3,000 × 60 s = 180,000 |

| Term | Meaning |
|---|---|
| **ACK, NACK** | "I took it" and "I refuse it", the two answers to a new table |
| **Backend, pool** | a server behind the proxy, and a group of them that does the same job |
| **Control plane** | decides, checks, stores and hands out. Ingrid's office |
| **DNS** | the address book of the internet, from names to addresses |
| **Data plane** | does the work for each request with a table of its own. The signs |
| **Fail open** | let requests pass if a check doesn't answer. The opposite is *fail closed* |
| **Last known good** | the newest table that passed the check and has worked |
| **Nonce** | a number that's used once, here for one letter |
| **Route** | one line of the table: this path goes to that pool |
| **Snapshot, delta** | the whole table, and only the difference |
| **Static stability** | everything that ran before a failure goes on without any action |
| **xDS** | the protocol in which Envoy gets its tables |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Cloudflare, "Post mortem on the Cloudflare Control Plane and Analytics Outage", November 4, 2023 [link](https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage/) | `read` |
| <a id="r2"></a>2 | Google Cloud Service Health, incident of June 12, 2025, first report and full report [link](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) | `read` |
| <a id="r3"></a>3 | AWS whitepaper "AWS Fault Isolation Boundaries", Control planes and data planes [link](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/control-planes-and-data-planes.html) | `read` |
| <a id="r4"></a>4 | Weiss, Furr, "Static stability using Availability Zones", *Amazon Builders' Library*, 2019 [link](https://aws.amazon.com/builders-library/static-stability-using-availability-zones/) | `read` |
| <a id="r5"></a>5 | Magerramov, "Avoiding overload in distributed systems by putting the smaller service in control", *Amazon Builders' Library* [link](https://aws.amazon.com/builders-library/avoiding-overload-in-distributed-systems-by-putting-the-smaller-service-in-control/) | `read` |
| <a id="r6"></a>6 | Envoy 1.40.2, "Management Server" [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.40.2/docs/root/configuration/overview/mgmt_server.rst) | `read` |
| <a id="r7"></a>7 | Kubernetes, "Troubleshooting Clusters" [link](https://kubernetes.io/docs/tasks/debug/debug-cluster/) | `read` |
| <a id="r8"></a>8 | Kubernetes, "Managing Service Accounts" [link](https://kubernetes.io/docs/reference/access-authn-authz/service-accounts-admin/) | `read` |
| <a id="r9"></a>9 | Kubernetes, "Certificate Management with kubeadm" [link](https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/) | `read` |
| <a id="r10"></a>10 | RFC 1912, "Common DNS Operational and Configuration Errors", 1996, section 2.2 [link](https://www.rfc-editor.org/rfc/rfc1912.txt) | `read` |
| <a id="r11"></a>11 | AWS whitepaper "AWS Fault Isolation Boundaries", Global services [link](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/global-services.html) | `read` |
| <a id="r12"></a>12 | Envoy, "xDS REST and gRPC protocol" [link](https://raw.githubusercontent.com/envoyproxy/envoy/41dddb2e5244da74e4ba03b3131a56c7bc8b69ff/docs/root/api-docs/xds_protocol.rst) | `read` |
| <a id="r13"></a>13 | Envoy 1.40.2, "Threading model" [link](https://www.envoyproxy.io/docs/envoy/v1.40.2/intro/arch_overview/intro/threading_model) | `read` |
| <a id="r14"></a>14 | Envoy 1.40.2, `grpc_mux_impl.cc` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.40.2/source/extensions/config_subscription/grpc/grpc_mux_impl.cc) | `read` |
| <a id="r15"></a>15 | Envoy 1.40.2, `route_components.proto` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.40.2/api/envoy/config/route/v3/route_components.proto) | `read` |
| <a id="r16"></a>16 | MacCárthaigh, "Reliability, constant work, and a good cup of coffee", *Amazon Builders' Library*, 2021 [link](https://aws.amazon.com/builders-library/reliability-and-constant-work/) | `read` |
| <a id="r17"></a>17 | Envoy 1.40.2, `config_source.proto`, `initial_fetch_timeout` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.40.2/api/envoy/config/core/v3/config_source.proto) | `read` |
| <a id="r18"></a>18 | Envoy 1.40.2, "Panic threshold" [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.40.2/docs/root/intro/arch_overview/upstream/load_balancing/panic_threshold.rst) | `read` |
| <a id="r19"></a>19 | Envoy 1.40.2, `grpc_service.proto`, `retry_policy` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.40.2/api/envoy/config/core/v3/grpc_service.proto) | `read` |
| <a id="r20"></a>20 | RFC 4724, "Graceful Restart Mechanism for BGP", 2007 [link](https://www.rfc-editor.org/rfc/rfc4724.txt) | `read` |
| <a id="r21"></a>21 | Janardhan, "Update about the October 4th outage", Engineering at Meta, 2021 [link](https://engineering.fb.com/2021/10/04/networking-traffic/outage/) | `read` |
| <a id="r22"></a>22 | Janardhan, "More details about the October 4 outage", Engineering at Meta, 2021 [link](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/) | `read` |
| <a id="r23"></a>23 | Envoy 1.40.2, `route.proto`, `validate_clusters` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.40.2/api/envoy/config/route/v3/route.proto) | `read` |
| <a id="r24"></a>24 | Cisco, "Catalyst 6500 Series Switches: PFC, DFC and CFC FAQ" [link](https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/107258-C6K-PFC-DFC-CFC.html) | `read` |
| <a id="r25"></a>25 | Envoy 1.40.2, `discovery.proto`, `error_detail` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.40.2/api/envoy/service/discovery/v3/discovery.proto) | `read` |
| <a id="r26"></a>26 | protoc-gen-validate, `string.go`, the template of the message [link](https://raw.githubusercontent.com/bufbuild/protoc-gen-validate/3b9f21bb5c827b2984018bbe2a2cb32c14b0f6d9/templates/cc/string.go) | `read` |
