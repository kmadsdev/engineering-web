<!-- AD-07.02 | deep | M -->
# Non-Functional Requirements
`AD-07.02` [System Design](../../README.md) › Design Process › Requirements · about 63 minutes

What a system does is one half of a plan. How fast, how reliably, how safely and for how much money it does it is the other half: the **non-functional requirements**. Two shops with the same buttons can cost $14,000 or $47,000 a month, and the difference is written in these few numbers. After this page you can turn "fast and reliable" into six numbers, use them to throw out designs, and write a program that says each month which of them were kept.

**Needs**: [Functional Requirements](../functional-requirements/README.md). **Leads to**: [Service Level Objectives (SLOs)](../../../reliability-performance/reliability-targets/service-level-objectives/README.md), [Availability Math](../../../reliability-performance/reliability-targets/availability-math/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md), [Quality Attribute Scenarios (ATAM)](../../architecture-records/quality-attribute-scenarios/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Fast & Reliable</a></td><td>Why a wish that everybody votes for says nothing</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Questions</a></td><td>What Rosalind asks until the wish has a price</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Logbook</a></td><td>Why the average was good and Edda still waited</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Village to Program</a></td><td>Which part of a web shop is the siren, the hill and the logbook</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Targets -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Targets</h3>
    <h8>The numbers</h8></td>
    <td nowrap><code>TG-05</code></td><td><a href="#tg-05">Anatomy of a Target</a></td><td>Why "99.95 %" says nothing without a window</td></tr>
    <tr><td nowrap><code>TG-06</code></td><td><a href="#tg-06">Six Targets & Their Owners</a></td><td>What measures each number, what it forbids, and who signs it</td></tr>
    <tr><td nowrap><code>TG-07</code></td><td><a href="#tg-07">Perceived Latency</a></td><td>Where 100 ms, 1 s and 10 s come from, and why Maré says 300</td></tr>
    <tr><td nowrap><code>TG-08</code></td><td><a href="#tg-08">Lost or Late</a></td><td>Why losing an order and delaying an order are two promises</td></tr>
    <tr><td nowrap><code>TG-09</code></td><td><a href="#tg-09">Tolerable Staleness</a></td><td>Why a stock number may be 5 s old and a price may not change after the click</td></tr>
    <tr><td nowrap><code>TG-10</code></td><td><a href="#tg-10">Throughput Horizon</a></td><td>2,800 orders a minute, in which year</td></tr>
    <!-- Designs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Designs</h3>
    <h8>The numbers choose</h8></td>
    <td nowrap><code>DS-11</code></td><td><a href="#ds-11">Five Designs, One Survivor</a></td><td>How the targets remove four of five designs</td></tr>
    <tr><td nowrap><code>DS-12</code></td><td><a href="#ds-12">One More Nine</a></td><td>What happens to the table when 99.95 becomes 99.99 %</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Measured -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Measured</h3>
    <h8>Speed</h8></td>
    <td nowrap><code>MS-13</code></td><td><a href="#ms-13">300 ms, Station by Station</a></td><td>Who spends the milliseconds, and what's left when one station is slow</td></tr>
    <tr><td nowrap><code>MS-14</code></td><td><a href="#ms-14">What an Average & a p99 Hide</a></td><td>Why 4,000 people a day wait 3 s while both numbers look fine</td></tr>
    <tr><td nowrap><code>MS-15</code></td><td><a href="#ms-15">An Average Month Isn't Every Month</a></td><td>Why design C misses its target in 19 of 100 months</td></tr>
    <tr><td nowrap><code>MS-16</code></td><td><a href="#ms-16">Targets Travel</a></td><td>Why a target for checkout is a target for stock and payments too</td></tr>
    <tr><td nowrap><code>MS-17</code></td><td><a href="#ms-17">Two Numbers That Can't Both Be True</a></td><td>When the speed of light removes a design before anybody has built it</td></tr>
    <tr><td nowrap><code>MS-18</code></td><td><a href="#ms-18">From a Log Line to a Signed Target</a></td><td>How the balancer's line becomes a number on the wall</td></tr>
    <tr><td nowrap><code>MS-19</code></td><td><a href="#ms-19">Where the Clock Starts</a></td><td>Why a program that's down has a perfect logbook</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Fire Brigades, 90 % in Writing</a></td><td>How a real standard for volunteers states speed, share and condition</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">HealthCare.gov, October 2013</a></td><td>What a wrong load target and a missing logbook did in one day</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Chubby, Too Good for Its Promise</a></td><td>Why Google switches off a service that works</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A checker</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Checker in Four Steps</a></td><td>How a log, six targets and five designs fit into 120 lines</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It</a></td><td>Three ways to a wrong report that looks right</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Five questions, from a sum to a missing measurement</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Nine sentences that sound right, and what's wrong with them</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas & Glossary</a></td><td>The sums of this page, and its words in one line each</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A village and its fire brigade. No computer needed.

<a id="id-01"></a>
## `ID-01` Fast & Reliable
<!-- The Idea | A scene | Why a wish that everybody votes for says nothing -->
A village of 2,000 people has a fire brigade of volunteers. Kurt is the fire chief. When the siren sounds, a baker, a teacher and a few farmers drop what they're doing, run to a building like this one, and drive off.

![A low white building at the edge of a wood, with one red garage door under a steep gable. Behind the glass of the door stands a red fire engine](./figures/village-fire-station.jpg)
*Figure 1: One door, one engine, and nobody inside. Everybody who drives it has to come from somewhere else first. The village in the story is invented, this is the station of Pantlitz in Germany. Photo: Matti Blume, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en), [source](https://commons.wikimedia.org/wiki/File:Fire_station,_Ahrenshagen-Daskow_%28LRM_20200517_164828-hdr%29.jpg). Scaled down.*

Rosalind, the mayor, lets the village vote: what should the fire brigade be like? The answer is on the list in a minute. It should be **fast and reliable**. A hundred people are in the hall, and a hundred hands go up.

![Four pictures. The village votes for fast and reliable. An offer for $1,500,000 a year arrives, until now it was $75,000. Edda waits 19 minutes for the engine. Edda and Kurt argue, and there is no logbook](./figures/vote.svg)
*Figure 2: Nobody did anything wrong here. The two words on the list just fit every fire brigade in the world, the cheapest and the dearest.*

Three things go wrong with the two words, one after the other:

- **The bill.** A company makes an offer for a "fast and reliable" fire brigade: 30 people in shifts, $1,500,000 a year. That's 20 times what the village pays now. Is it too much? The list doesn't say.
- **The fire.** A kitchen burns in Edda's house, up on the hill. She counts 19 minutes until the engine is there. Was that fast? The list doesn't say.
- **The argument.** Kurt is sure that they're always fast. Edda is sure that they aren't. Nobody ever wrote down when an engine arrived, so both can go on believing it for years.

<a id="id-02"></a>
## `ID-02` Four Questions
<!-- The Idea |  | What Rosalind asks until the wish has a price -->
Rosalind goes to Kurt's kitchen with a sheet of paper. She asks four questions:

1. **In how many minutes?** "Ten," says Kurt. "Five, if people sleep at the station."
2. **In how many of 100 calls?** "Never in all of them. Sometimes there's snow. Say, in 90."
3. **At which hour, and counted over how long?** "Day and night. Count a whole year, a week has only two calls."
4. **Everywhere?** Kurt looks out of the window, up the hill. "Not up there."

Now there are two offers that can be compared.

![Two offers. On the left ten minutes in 90 of 100 calls for $75,000 a year, with one engine and people who come from home and from the bakery. On the right five minutes in 99 of 100 calls for $1,500,000 a year, with two engines and six people who are awake at any hour](./figures/offers.svg)
*Figure 3: The same wish, twice. The two numbers decide who sleeps where, and how many engines stand in the garage.*

Look at what the second offer needs, and why. Five minutes means that nobody can come from home, so six people have to be at the station at any hour. Day, night, weekends, holidays and illness take five crews of six. And 99 of 100 means that there must be an engine also on the day when the other one is in the workshop. **Nobody chose 30 people and two engines. The numbers did.**

For each person in the village it's $37.50 a year or $750 a year. That's a question that a village can vote on. It takes the ten minutes.

<a id="id-03"></a>
## `ID-03` Logbook
<!-- The Idea |  | Why the average was good and Edda still waited -->
Kurt hangs a logbook next to the door. From now on he writes down two times for each call: the siren, and the arrival. After a year there are 100 calls in it.

![A hundred dots above a line of minutes. Ninety-two lie between five and nine minutes. Four lie at eleven and twelve, called four nights. Four red ones lie between 18 and 20, called the house on the hill](./figures/logbook.svg)
*Figure 4: The promise was 90 calls within ten minutes, and it was kept: 92. All four calls from the hill took about twice as long as promised, and the promise doesn't notice. Counted by `step1.py`.*

The logbook ends the argument, and it shows that both were right:

- The average is 7 minutes. That's a good number, and Kurt is proud of it. But nobody lives in the average.
- 92 of 100 calls were in time. The promise is **kept**.
- Of the four calls from the hill, none was in time. The engine took 18 to 20 minutes, *every time*. "90 of 100" allows ten late calls, and it doesn't ask whose they are.

So Rosalind adds a second line for the hill. A better engine wouldn't help, because the road is long. The hill gets a box with a hose at a water pipe, and Edda and her neighbors learn to use it.

![Rosalind signs two promises. The village gets ten minutes in 90 of 100 calls. The hill gets first water in ten minutes in 90 of 100 calls, and an engine in 20. Kurt has a logbook with siren 20:10, first water 20:18 and engine 20:29. Edda stands on the hill with a hose box](./figures/promise.svg)
*Figure 5: Two groups, two promises, one book, and a name below them. The engine still takes 19 minutes. The water doesn't.*

<a id="id-04"></a>
## `ID-04` From Village to Program
<!-- The Idea |  | Which part of a web shop is the siren, the hill and the logbook -->
A web shop has the same vote. "The checkout has to be fast and reliable," says somebody in a meeting, and everybody nods. Then one team builds it for $14,000 a month and another one for $47,000, and both say that they did what they were told.

![Five pairs, the village above and the shop below. Siren and the click on Buy. Engine at the house and the page with order 7001. House on the hill and customers of a slow bank. Logbook and the list of all orders with their times. Second engine and a spare computer](./figures/mapping.svg)
*Figure 6: Each thing of the village has its twin in the shop.*

A click on "Buy" is the siren. The page that says "thank you, your order is number 7001" is the engine in front of the house. Between them the shop's computers do their work, and that takes time. Sometimes one of them is broken, and if there's no spare, nobody comes at all.

There's a hill as well. A few customers pay with cards of a small bank that answers slowly, and they wait each time they buy. And there's a logbook: a list with a line for each order, and in it how long it took. A shop that doesn't keep one argues like Kurt and Edda.

| Word | In the village | In plain words |
|---|---|---|
| **Non-functional requirement** | how fast, how often, how expensive | how well the thing has to do its job. That there *is* a fire brigade is the functional one |
| **Target** | ten minutes in 90 of 100 calls | a wish with a number, so that you can say "kept" or "missed" |
| **Latency** | the time from siren to arrival | how long one customer waits |
| **Percentile** | 90 of the 100 calls took 8 minutes or less | the time that so many of 100 don't go over |
| **Window** | a year | over how long you count |
| **Condition** | "not on the hill" | for whom, where and when the promise holds |
| **Availability** | somebody comes at all | the share of time, or of requests, in which the thing works |
| **Redundancy** | the second engine | a spare that's already there when the first one breaks |
| **Measurement** | the logbook | the only thing that can end the argument |

**Where the picture stops being true.** A village has 100 calls a year, and a shop has as many orders in a few seconds. So the shop can ask for much more than 90 of 100. Fires come one by one, but computers fail for everybody in the same minute, and then 100 of 100 customers wait. And an engine that comes after 19 minutes still helps. A customer who waits for 19 seconds has often gone.

**Where you've met it.** The parcel that comes "within two days", and the small print with "except islands": a target and its condition. The train company that prints how many trains were on time, and what it counts as on time. The pizza that costs nothing if it takes more than 30 minutes: a target with a price for missing it.

**In one breath**: "fast and reliable" is a wish, and any system fits it. It becomes a requirement when it says how much, for how many of 100, over how long, for whom, and who writes it down. Those numbers then decide what has to be built and what it costs, so choose them before the machines, and look at who is left out.

Which numbers does a web shop need, and how do they throw out a design?

# Level 2: How it works
Take the web shop from above. It's called **Maré** and has a million orders a day. Rosalind signs for it, and Kurt runs its machines. These words are needed:

- A **server** is a computer that answers questions of other computers. A **request** is one such question: "please place this order".
- A **balancer** is the program at the door. It gives each request to one of many equal servers, and it writes one line per request into a file, the **log**. That's the logbook.
- A **millisecond (ms)** is a thousandth of a second. 300 ms is about as long as a blink of the eye.
- **p99** is short for "99th percentile": the time within which 99 of 100 requests are done. p50 is the one in the middle.
- **Load** is how much work arrives in a given time, such as orders per minute. **Throughput** is how much of it gets done in the same time. If more arrives than gets done, a line forms.
- A **database** keeps the orders. A **commit** is the moment after which an order is saved there. A **copy** is a second database that gets every change of the first.
- A **core** is the part of a processor that works, and it does one thing at a time. A server here has four.
- A **release** puts a new version of a program on the servers. A **cache** keeps a copy of an answer close by, so that nobody has to ask for it again.
- A **zone** is one or several buildings with their own power. A **region** is a group of zones in one area, and the next region is hundreds of kilometers away.

![A customer, a balancer that keeps the log, the checkout with 40 machines, and behind it stock, payments and the orders database with two copies in other zones](./figures/parts.svg)
*Figure 7: The way of an order through Maré. The clock runs at the balancer, and so does the logbook.*

An order goes like this:

1. The customer presses "Buy". The balancer gives the request to one of the 40 servers of **checkout**.
2. Checkout works out the address, the voucher and the price.
3. It asks **stock** whether there's a kettle left.
4. It asks **payments**, and payments asks the customer's bank.
5. It writes the order into the database, and waits until the commit is done.
6. The customer sees the order number, and the balancer writes a line: when, what came out, and how long it took.

Mails, receipts and the warehouse come later, without the customer waiting ([Synchronous vs Asynchronous Communication](../../core-trade-offs/synchronous-vs-asynchronous-communication/README.md)).

## Reference checkout
Maré is invented. The page uses these values everywhere:

| Parameter | Value | Origin |
|---|---|---|
| Orders | 1 M a day, 30 M in 30 days, 694 a minute on average | set, calc |
| At the evening peak | 2,800 a minute = 46 a second | set |
| All requests to checkout then, also the ones that only look | 4,600 a second, 20 ms of one processor core each = 92 busy cores | set, calc |
| Times of the stations, the one in the middle and the p99 | balancer 1 and 3 ms, checkout 20 and 35, stock 20 and 50, payment 160 and 225, commit 5 and 15 | set |
| The small bank | 4 of 1,000 orders are paid with its cards, and each takes 2,840 ms longer | set |
| Way of a commit | to another zone 0.6 ms, to the next region 12 ms, across an ocean 90 ms | set |
| A server with 4 cores and 16 GB | $0.192 an hour, 730 hours a month = $140.16 | list price in Virginia, December 2026, [Regions & Availability Zones](../../../cloud/cloud-models/regions-availability-zones/README.md) |
| A database server | two of those and 2 TB of disk at $0.08 per GB = $440.32 | calc |
| Changes to be copied | 8 MB/s on average, $0.02 per GB between zones or regions | set, list price |
| Backup of 2 TB, kept in another region | $0.023 per GB = $46. The way there isn't counted | list price |
| Growth | 30 % more orders each year | set |
| An hour of an engineer | $100 | set |
| An average order | $60, of which 10 % stay with the shop | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="tg-05"></a>
## `TG-05` Anatomy of a Target
<!-- Targets | The numbers | Why "99.95 %" says nothing without a window -->
"Ten minutes" wasn't enough for Kurt, and "300 ms" isn't enough for Maré. A target has six parts. If one is missing, two people can read it differently, and both are right.

> **99 of 100** | confirmed orders | of a **calendar month** | are answered **within 300 ms** | measured **at the balancer** | signed by **Rosalind**

| Part | Rosalind's question | What happens without it |
|---|---|---|
| Quantity and limit | in how many minutes? | "fast" fits everything |
| Share | in how many of 100? | one slow order a year breaks "300 ms", or none ever does |
| What is counted | which calls? | is a refused card a slow order, a failed one or neither? |
| Window | over how long? | see the table below |
| Place of the clock | from the siren, or from the fire? | the program says 200 ms, the customer waits 900 |
| Name | who signs? | when it's missed, nobody has to do anything |

The window is the part that's forgotten most often. Here is "99.95 % available" with different windows:

| Read as | Allowed to be down | What that means |
|---|---|---|
| per day | 43 s | a restart of a database can break it |
| per month of 28 days | 20.16 min | February is stricter than March |
| per month of 30 days | 21.6 min | 43,200 min × 0.0005 |
| per year | 263 min, also in one piece | a whole evening without a shop, and the target is kept |
| 99.95 % of the *orders* of 30 days | 15,000 orders | 21.6 min at the average pace, **5.4 min at the evening peak** |

The last row is the one that Maré signs, because it counts customers and not minutes. A failure at eight in the evening hits 2,800 orders a minute, four times the average, so the same allowance is gone four times as fast: 15,000 / 2,800 = 5.4 minutes. Nobody can wake up, understand a failure and repair it in 5.4 minutes. That sentence alone decides that the spare has to take over without a human.

How many minutes several parts allow together, and what independent copies change, is worked out in [Availability Math](../../../reliability-performance/reliability-targets/availability-math/README.md).

<a id="tg-06"></a>
## `TG-06` Six Targets & Their Owners
<!-- Targets |  | What measures each number, what it forbids, and who signs it -->
Most systems can be described with six numbers. For Maré's checkout they look like this:

| Target | The number | What measures it |
|---|---|---|
| **Speed** | 99 of 100 confirmed orders of a month within 300 ms | the balancer's log |
| **Availability** | 99.95 % of the orders of a calendar month get an answer that isn't an error of ours | the balancer's log |
| **Durability** (what's saved stays) | 0 confirmed orders lost when one zone burns down | order numbers in the log, compared with those in the database |
| **Freshness** | the stock number is at most 5 s old | once a second the time is written into the stock database. What its copy shows is compared with the clock |
| **Load** | 2,800 orders a minute on an ordinary evening of this year, 7,000 on Black Friday, each for an hour | a rehearsal with invented orders. The log shows what came, not what would have fit |
| **Cost** | at most 0.10 cents per order | the bill, divided by the orders |

A number that nobody can get angry about is decoration. So the table has a second half:

| Target | What it forbids | Who signs | When it's missed |
|---|---|---|---|
| **Speed** | waiting for a mail server, a commit across an ocean | head of the shop | the next release repairs speed before it adds anything |
| **Availability** | one zone, repairs by hand | head of the shop | no risky releases until the month is over |
| **Durability** | saying "thank you" before a second zone has the order | finance | each lost order is a payment without goods: call every customer |
| **Freshness** | a cache that keeps a stock number for an hour | warehouse | kettles are sold that don't exist |
| **Load** | designs that can't get a second machine | head of the shop | a queue in front of the shop, and a new rehearsal |
| **Cost** | a second and a third region | finance | Rosalind raises the limit or gives up another number |

**A row with an empty cell isn't a target.** Without a measurement it's an opinion. Without a design that it forbids it's a compliment. Without a name it's nobody's, and without a consequence it's a wish again.

```mermaid
flowchart TB
  W["Wish:<br/>fast and reliable"] --> T["Target: number,<br/>window, condition"]
  T --> M{"Can we<br/>measure it?"}
  M -- no --> L["Hang up<br/>a logbook"]
  L --> M
  M -- yes --> D["Throw out<br/>designs"]
  D --> S{"Any design<br/>left?"}
  S -- no --> T
  S -- yes --> N["Sign, build,<br/>report monthly"]
```
*Figure 8: The way back from "no design is left" to the target is normal. A target is a proposal until somebody has seen its price.*

<a id="tg-07"></a>
## `TG-07` Perceived Latency
<!-- Targets |  | Where 100 ms, 1 s and 10 s come from, and why Maré says 300 -->
Rosalind doesn't pick 300 ms because it's round. A person feels steps, not milliseconds. Jakob Nielsen wrote them down in 1993, and he refers to work by Robert Miller from 1968 [[1]](#r1):

| Up to | What the person feels | What the page has to do |
|---|---|---|
| 0.1 s | it reacts at once, "I did that" | nothing but show the result |
| 1 s | a delay, but the thought stays with the task | nothing special, usually |
| 10 s | the limit for staying with it at all | show how far it is |

An order needs 160 ms for the bank alone, so 0.1 s can't be reached. The target has to lie between 0.1 and 1 s, and the way from the customer's phone to the shop and back comes on top of what the balancer measures. 300 ms at the balancer leaves 700 for a bad phone network.

Two rules follow. The button itself has to react within 0.1 s, and the phone can do that alone: it turns gray and says "ordering". And a target below what people can feel buys nothing: nobody sees the difference between 90 and 60 ms.

A *program* that calls yours feels something else. It may call you 50 times for one page, and then each of your milliseconds counts 50 times ([Latency Numbers](../../capacity-estimation/latency-numbers/README.md)).

<a id="tg-08"></a>
## `TG-08` Lost or Late
<!-- Targets |  | Why losing an order and delaying an order are two promises -->
If the engine comes late, that's bad. If the house on the list has been forgotten, that's something else. **Availability** asks: can I order *now*? **Durability** asks: is the order that you confirmed *still there tomorrow*?

They break in different ways, and they cost differently:

| | A minute down at the peak | An order lost after "thank you" |
|---|---|---|
| Who notices | everybody, at once | one customer, a week later |
| What it costs | 2,800 orders come later, or not at all | $60 were paid and nothing comes. Trust, a phone call, sometimes a lawyer |
| Can it be repaired? | yes, by being up again | only if there's a second copy somewhere |
| The cure | a spare that takes over | a commit that waits for the spare |

Two numbers describe it. The **recovery time objective** (RTO) says how long the shop may be away after a disaster. The **recovery point objective** (RPO) says how much of the newest data may be missing afterwards. Maré's "0 confirmed orders lost" is an RPO of zero.

**Zero needs a condition.** No design loses nothing whatever happens. So the target says *when one zone burns down*. For the loss of a whole region, Maré signs a second line: the orders of the last minute at most, and the shop may be away as long as the region is. To keep that, the database's list of changes is sent to another region all the time ([Point-in-Time Recovery](../../../data-storage/backup-recovery/point-in-time-recovery/README.md)). The way costs $420 a month and keeping a week of it $111. Every design that lives in one region needs it alike, so it doesn't decide between them, and the comparison of the five designs below leaves it out. That's the hill, with its own promise.

<a id="tg-09"></a>
## `TG-09` Tolerable Staleness
<!-- Targets |  | Why a stock number may be 5 s old and a price may not change after the click -->
Not every number on the page has to be true this second. A target for **staleness** says how old it may be, and it's the cheapest gift that you can make to a design.

"3 kettles left" may be 5 seconds old. If the last one is sold in between, checkout notices, because it asks the original when the order is placed. The price is different. It may also be 5 seconds old *on the page*, but the customer has to pay the price that they saw when they pressed "Buy". So for the price the target isn't an age. It's a rule: what was shown is what's charged, or the customer is asked again.

What the 5 seconds buy: a copy of the stock number can be kept close to the page and refreshed every 5 seconds. A kettle that 1,000 people look at each second is then read once in 5 seconds from the database, and not 5,000 times. With "always true", each of the 5,000 would have to ask the original ([Cache-Aside](../../caching-strategies/cache-aside/README.md)).

The trap is a phrase like "eventually consistent". It means "the copies will be right at some time", and that's no number. Copies are 20 ms behind on a quiet day, and they can be seconds behind while a big job runs. Whoever signs "at most 5 s" also has to say what the page does at 6 s: ask the original, or show no number at all.

<a id="tg-10"></a>
## `TG-10` Throughput Horizon
<!-- Targets |  | 2,800 orders a minute, in which year -->
"It has to carry 2,800 orders a minute." That's a target for throughput: so many orders must get done when so many arrive. Today, or when the project ends? Maré grows by 30 % a year. Then the peak of an ordinary evening is 2,800 now, 3,640 in one year, 4,732 in two and 6,152 in three. Black Friday is already 7,000.

So a load target needs a **date** and a **day**: "2,800 a minute on an ordinary evening of this year, and 7,000 on Black Friday. In December we ask again." Each word saves money. Without the date somebody builds for ten years. Without the day somebody builds for the average of 694 a minute, and at eight in the evening four times as many come.

The number of machines follows from the load. In each second 4,600 requests arrive, and each needs 0.02 seconds of one core. That's 4,600 × 0.02 = 92 seconds of work in every second, so 92 cores have no pause. Nobody runs machines like that. Requests don't come evenly, and without pauses a line that has formed once never gets shorter ([Latency vs Throughput](../../core-trade-offs/latency-vs-throughput/README.md)). If each core may work 60 seconds of 100, there have to be more of them: 92 / 0.6 = 153 cores. That's 39 servers with 4 cores, and Maré has 40. If one of three zones is gone, 26 are left, and they run at 88 %. That's tight for an hour, and it's allowed.

The 40 servers are enough for this year's ordinary evenings and for nothing else. Next year needs 50. Black Friday has 11,600 requests a second, which is 232 busy cores and 97 servers. The 57 extra ones are rented for a day, for $263. That only works if the design can take more servers at any time, and that's what this target asks of it.

<a id="ds-11"></a>
## `DS-11` Five Designs, One Survivor
<!-- Designs | The numbers choose | How the targets remove four of five designs -->
Now the numbers do what they did in Kurt's kitchen. Five teams have five proposals. All five have the same buttons, and all five could be called "fast and reliable".

- **A**: everything in one zone, and a backup of the database each night.
- **B**: two zones. A second database follows the first one, but nobody waits for it.
- **C**: three zones. A commit counts when a second zone has it too.
- **D**: three regions, 12 ms apart. A commit counts when a second *region* has it.
- **E**: like D, but the regions lie on three continents, 90 ms apart.

![A table of five designs and four targets. A misses the minutes and loses 1,000,000 orders. B loses 185 orders. C meets everything. D costs 0.156 cents. E needs 377 ms and costs 0.156 cents](./figures/designs.svg)
*Figure 9: Four targets, five designs, one row without red. Computed by `step4.py`, which stands in Build your own.*

Go through it column by column:

1. **0 lost** throws out A and B. If A's zone burns just before the nightly backup, a day of orders is gone, and A is also down for too long. In B the copy can be 4 seconds behind on a busy evening, and with 46.3 orders a second, 4 × 46.3 = 185 confirmed orders exist nowhere else. On a quiet day it's one. But the target doesn't say "few".
2. **300 ms** throws out E. Each order waits for an answer from another continent.
3. **0.10 cents** throws out D. It meets everything else, and it costs $46,661 where the limit allows $30,000.
4. C is left. It meets all four in an average month, and nobody had to argue about taste. What a single month can look like comes in Level 3.

One row by hand, C: 40 servers × $140.16 = $5,606, three databases $1,321, two copies of the changes $841, backup $46, and 60 hours of engineers $6,000. Together $13,814. Divided by 30 M orders that's 0.046 cents.

B is worth a second look. It has one database less than C, and it's still *dearer*. With two zones each one has to carry everything alone, so B needs 2 × 26 = 52 servers. With three zones the loss of one leaves two, and 40 are enough.

And two targets removed nobody: freshness and load. They aren't useless. Load has decided the 40 servers and the 57 extra ones for one day, and freshness how the product page may work. But in this choice they don't matter, and it's good to know which numbers aren't worth a meeting.

<a id="ds-12"></a>
## `DS-12` One More Nine
<!-- Designs |  | What happens to the table when 99.95 becomes 99.99 % -->
"Can't we say 99.99 %? It sounds better." It's one digit in a document. In a month of 30 days it means 4.3 minutes instead of 21.6.

![A graph of cost against minutes down. A lies at 44 minutes and $8,000. B and C lie at 14 minutes and about $14,000. D and E lie at 4 minutes and $47,000, above the line of $30,000 that the cost target allows](./figures/cost.svg)
*Figure 10: The dark strip is 99.99 %. Below the red line, it's empty. Computed by `step4.py`.*

C is down for 14.4 minutes in an average month, so it's out now. D would fit with 4.0 minutes, but it costs too much. **No design is left**, and that's a result, not a failure: two of the numbers can't be true together. Now Rosalind has to choose, and the engineers can't do it for her:

- She keeps 0.10 cents and stays at 99.95 %. C is built, with one change to its releases that Level 3 explains.
- She allows 0.20 cents. Then D wins, for $32,847 more a month.

Is it worth it? D saves 10.4 minutes a month. At 694 orders a minute that's 7,205 orders, worth $432,292, and 10 % of that stay with the shop: $43,229. That sounds like more than $32,847. But a customer whose order fails may try again five minutes later, and then nothing is lost. The sum breaks even at $32,847 / $43,229 = 0.76, with C as it was proposed. **The nine only pays if more than 76 of 100 of them never come back.** That's a number that a shop can look up in its own data, and it decides more than any opinion about nines.

Where do the $32,847 go? $26,000 of it, 79 %, are people: 320 hours a month instead of 60, because somebody has to rehearse the loss of a region, keep three of everything equal, and find the mistakes that only exist with three regions. It's the 30 people in shifts again.

How do these minutes and milliseconds come about, and what do an average and a percentile hide?

# Level 3: Under the hood
Six numbers have thrown out four designs. Here is where the minutes and milliseconds come from, what they hide, and how three real organizations fared with theirs.

The minutes of the five designs come from this list. All values are **set**: a real team takes them from its own incident reports of the last two years.

| What goes wrong | Times a year | A | B, C | D, E |
|---|---:|---:|---:|---:|
| A bad release, until it's taken back | 6 | 10 min | 10 min | 3.3 min |
| Stock or payments is down | 4 | 15 min | 15 min | 5 min |
| The database server dies | 1 | 240 min | 1.5 min | 1.5 min |
| The database gets a new version | 4 | 20 min | 1.5 min | 1.5 min |
| A zone is gone | 0.2 | 240 min | 2 min | 2 min |
| A whole region is in trouble | 0.25 | 180 min | 180 min | 2 min |

D and E release one region after the other, so a mistake hits a third of the orders. 10 minutes for a third count like 3.3 for all. The 1.5 minutes for a switch to the standby are the middle of what Amazon names for its database service, "typically 60–120 seconds" [[2]](#r2).

<a id="ms-13"></a>
## `MS-13` 300 ms, Station by Station
<!-- Measured | Speed | Who spends the milliseconds, and what's left when one station is slow -->
Two people press "Buy" in the same minute. Kurt has a card of a big bank. Edda has one of a small bank, and it's far away in the only way that counts here: it answers slowly.

![Slow motion in eleven steps. Kurt's order passes the balancer, checkout, stock, payments with his bank and the database, and is done after 206 ms with 94 ms left. Edda's order takes the same way, but her bank needs 3,000 ms, so she has her number after 3,046 ms](./figures/order.svg)
*Figure 11: Same buttons, same servers, same minute. One order has 94 ms left over, the other one is 2,746 ms late. Times of the stations from the reference table.*

| Station | Kurt: takes | Clock | Edda: takes | Clock | Left of 300 | Allowed in 99 of 100 calls |
|---|---:|---:|---:|---:|---|---:|
| Balancer picks a server | 1 ms | 1 ms | 1 ms | 1 ms | 299 | 3 ms |
| Checkout: address, voucher, price | 20 ms | 21 ms | 20 ms | 21 ms | 279 | 35 ms |
| Stock: is there a kettle? | 20 ms | 41 ms | 20 ms | 41 ms | 259 | 50 ms |
| Payments asks the bank | 160 ms | 201 ms | 3,000 ms | 3,041 ms | Kurt 99, Edda is 2,741 over | 225 ms |
| Commit in two zones | 5 ms | 206 ms | 5 ms | 3,046 ms | Kurt 94, Edda is 2,746 over | 15 ms |

The last column is the **latency budget**: each team gets its part, and can check it alone. Kurt's order has 94 ms left, but he's the one in the middle. The promise is about the 99th of 100 orders, and there's less room there: C has a p99 of 288 ms, small bank included. So 12 ms are free. The commit in a neighboring region uses up nearly all of them, and D lands at 299. That's under 300, and any engineer would call it what it is: no room at all. A commit across an ocean costs 90, and E lands at 377.

The parts of the budget have a trap. Add them up: 3 + 35 + 50 + 225 + 15 = 328 ms. That's over the target. But one order is almost never slow at *all* stations. Drawn 200,000 times, with each station independent of the others, the p99 of the sum is 279 ms. **Percentiles don't add up**, and they can miss in either direction. Say that each of the five stations is 3 seconds slow in 0.8 % of its calls. No station notices it in its own p99, because that's less than 1 of 100, and the five p99 add up to 368 ms. But five times 0.8 % are 4 % of the orders, so the p99 of the whole order is 3,068 ms (`tail.py`, last line). Use the parts to share out the work, and measure the promise on the whole order.

<a id="ms-14"></a>
## `MS-14` What an Average & a p99 Hide
<!-- Measured |  | Why 4,000 people a day wait 3 s while both numbers look fine -->
4 of 1,000 orders are paid with cards of the small bank. That's 4,000 people a day who wait 3 seconds. What do the two numbers on the wall say about them?

![Two lines above the share of slow orders. The average rises slowly from 211 to 296 ms and stays under 300 even at 3 percent. The p99 stays near 300 ms until 1 percent and then jumps to 3,018 ms](./figures/tail.svg)
*Figure 12: The average never complains. The p99 passes 300 ms just above 0.8 % slow orders, and between 1.0 and 1.1 % it jumps to 3 seconds. Computed by `tail.py`.*

```text
$ python3 tail.py
sum of the medians 206 ms, sum of the p99 328 ms
p50 209 ms, p99 279 ms of the sum
slow %  average   p50    p99  p99.9
  0.0      211   209    279    307
  0.2      216   209    282   3050
  0.4      222   209    286   3066
  0.8      233   209    300   3081
  0.9      236   209    307   3083
  1.0      239   209    370   3085
  1.1      242   209   3018   3087
  1.5      253   209   3038   3091
  2.0      267   210   3049   3095
  3.0      296   210   3060   3103
if each station is 3 s slow in 0.8 % of its calls: sum of the p99 368 ms, p99 of the sum 3068 ms
```

- **The average** is 222 ms today and 296 ms when 3 of 100 orders wait 3 seconds. That's 30,000 unhappy people a day, and the target of 300 would be met. By hand: 211 + 0.03 × 2,840 = 296.
- **The p99** says 286 ms today. Up to 0.8 % slow orders it stays at 300 or below. At 0.9 % it's 307, at 1.0 % 370, and at 1.1 % 3,018. It doesn't get worse slowly. It switches.
- **The p99.9** sees the bank from 0.2 % on. So look at two percentiles, one for the promise and one for the surprise.

None of the three says that it's *always the same people*. That's the hill. A percentile over all customers is a permission to forget a group, as long as the group is small. The cure is Rosalind's second line: the same measurement per bank, per country, per phone network, and for each large customer. Exercise 2 does it, and there the small bank has 0 % within 300 ms.

What Maré does for them isn't a faster bank. It can't build one. It's a second promise: after 1 second the page says "your bank is still checking", and after 10 seconds the order is kept and the answer comes by mail.

<a id="ms-15"></a>
## `MS-15` An Average Month Isn't Every Month
<!-- Measured | Uptime | Why design C misses its target in 19 of 100 months -->
C is down for 14.4 minutes in an average month. By hand, for a year: 6 × 10 + 4 × 15 + 1 × 1.5 + 4 × 1.5 + 0.2 × 2 + 0.25 × 180 = 172.9 minutes, and 172.9 / 12 = 14.4. That's less than 21.6, so the target is met. Is it?

The average of minutes hides bad months in the same way as the average of milliseconds hides slow orders. The program `months.py` lets the failures of the table happen at random, for 100,000 months per design:

```text
$ python3 months.py
design  $/month  mean  p50   p90    p99   within 21.6  within 4.32
A         8,093  44.4 11.2  87.8  606.8       64.1 %      37.3 %
B        14,635  14.4  3.9  34.6  149.8       81.0 %      51.3 %
C        13,814  14.4  3.9  34.6  149.8       81.0 %      51.3 %
D        46,661   4.0  2.0  11.2   24.3       98.4 %      67.2 %
E        46,661   4.0  2.0  11.2   24.3       98.4 %      67.2 %
C, but a release goes to a tenth first: mean 9.9, within 21.6 in 89.3 % of the months
...
```

![A curve of the minutes down in 100 months, sorted. The first 27 months have none, the one in the middle has 3.9, and from month 81 on the curve is above 21.6](./figures/months.svg)
*Figure 13: Design C as it was proposed, with releases to all servers at once. In most months almost nothing happens, and one month in five breaks the target. The curve ends at month 95 here, with 50 minutes. The 99th has 150. Computed by `months.py`.*

The means are the sums by hand, the other columns come from the simulation. The column "within 21.6" is what Rosalind's signature is worth. **C keeps 99.95 % in 81 of 100 months.** D keeps the 99.99 % for which it was built in 67 of 100. One failure of five minutes is enough to break a month of 4.3.

So there are two different sentences, and they need different designs:

- "On average over the years we're down for at most 21.6 minutes a month." C does that.
- "In every single month we're down for at most 21.6 minutes." None of the five does that. D comes closest, with 98 of 100.

Before you sign, ask which one is meant. Then there are three ways: a longer window (a quarter, a year), a softer target outside than inside, or removing the largest item. In C those are bad releases and neighbors with 60 minutes a year each, and the region with 45. A release that first goes to a tenth of the servers cuts the first one to 6. It helps only if somebody notices the mistake while the other nine tenths still run the old version. It's a cheap improvement and needs no second region. It isn't another nine (exercise 3) ([Canary Releases](../../../devops-platform/release-strategies/canary-releases/README.md)).

**What Rosalind decides**: the target stays a calendar month, and C sends releases to a tenth of the servers first. The last line of the output says what that's worth: 89 of 100 months. So she writes next to her name: *we expect to miss about one month in ten, and in such a month there are no risky releases until it's over.* A signature that knows how often it will be broken is worth more than one that looks better.

The decision also settles the question of the nine from Level 2. C is now down for 9.9 minutes in an average month and no longer 14.4, so D saves only 5.9 minutes, or 7.4 if it releases to a tenth first as well. That's 4,080 or 5,122 orders, and $24,479 or $30,729 of profit. Both are less than the $32,847 that D costs more. **The nine doesn't pay any longer, not even if no customer ever comes back** (`sums.py`). A cheap cure has taken away the gain of the dear one, so try the cheap one first.

The model is simple on purpose. It counts all minutes alike, though a failure at eight in the evening hits four times as many orders, and it lets failures come independently of each other.

<a id="ms-16"></a>
## `MS-16` Targets Travel
<!-- Measured |  | Why a target for checkout is a target for stock and payments too -->
Rosalind signs for checkout. But when payments is down, nobody can buy, and nobody cares whose fault it was. Each service that has to answer brings its own failures along.

Say that stock and payments each answer 99.9 % of the calls, a number that many teams would be happy with. Then 1 − 0.999² = 0.1999 % of the orders fail, 59,970 of 30 M. Allowed are 15,000. **The target is missed four times over before checkout has made a single mistake.**

What helps, sorted by how much it saves:

| Cure | What's left of the 59,970 | Where it doesn't help |
|---|---:|---|
| Go on without the neighbor: sell from the last known stock number for ten minutes | about 30,000: the stock half is gone, the payments half stays | the last kettle is sold twice. For these ten minutes the target "5 s old at most" is missed on purpose, so the warehouse, which signed it, has to agree before |
| Try a second time after a short pause | 29,985, if half of the failures are single ones | when the neighbor is down, the second try fails too and doubles its load. And a payment without an answer may have been *taken*: try again only with the same key, so that the bank side recognizes it ([Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md)), or the customer pays twice |
| Give the neighbor a target of its own | what it signs | somebody has to pay for it over there |

In the list at the start of this level, stock and payments may stop checkout 4 times a year for 15 minutes. That's 60 minutes, 5 a month for both, or 2.5 for each. So each of them has to sign for 99.994 %, and that's *more* than checkout promises itself. A target runs downhill: whoever stands behind you needs a stricter one than you.

It runs into contracts too. Amazon promises 99.95 % a month for a database in several zones, and if it misses that, 10 % of the charge come back as a credit [[3]](#r3). Of Maré's $1,321 for databases that would be $132. The same 21.6 minutes are 15,000 orders worth $900,000. **A contract says who apologizes. It isn't a design.** And a shop that promises 99.95 % on a database that's promised with 99.95 % has kept nothing for its own mistakes.

<a id="ms-17"></a>
## `MS-17` Two Numbers That Can't Both Be True
<!-- Measured |  | When the speed of light removes a design before anybody has built it -->
"Orders are never lost, not even when a continent goes dark. And the commit takes less than 50 ms." Each half is a fine target. Together they're impossible, and one line of arithmetic shows it.

To survive the loss of a continent, an order must have arrived on another one before the shop says "thank you". The message goes there, and the answer comes back. Light in glass fiber needs about 5 µs per kilometer. Virginia and Frankfurt are 6,549 km apart: 2 × 6,549 × 5 µs = 65 ms, on a cable that would lie in a straight line. Real ways need about 90. So 50 ms can't be bought. They reach a second place at most 5,000 km away.

PostgreSQL's manual says it without a sum: with a commit that waits for the standby, "the minimum wait time is the round-trip time between primary and standby" [[4]](#r4).

Other pairs that fight, and what gives way:

| The two targets | Why they fight | What usually gives way |
|---|---|---|
| No order lost, and a fast commit | the commit has to wait for the way there and back | the distance: a second zone and not a second continent |
| Everything always true, and 99.99 % available | when the line between two copies is cut, one of them has to stay silent | staleness: old numbers are shown, with a limit in seconds |
| p99 of 300 ms, and few cents | machines that are nearly full make people wait | cents: 40 servers at 60 %, not 24 at 100 % |
| Many releases, and few failures | each release is a chance to break something | neither, if releases go out in small steps |

If you find such a pair in a document, don't solve it silently. Write both numbers next to each other, with the sum, and ask who gives way. That's the most valuable hour of the whole project, because it costs nothing yet.

<a id="ms-18"></a>
## `MS-18` From a Log Line to a Signed Target
<!-- Measured | Payloads | How the balancer's line becomes a number on the wall -->
This is the logbook as bytes. One order, one line in the balancer's log:

```text
2026-11-01T05:10Z POST /orders 201 3.054 hill 250
```

| Piece | Means | Which target uses it |
|---|---|---|
| `2026-11-01T05:10Z` | when, in world time (`Z`) | the window. World time and the time of the shop's country cut the month at different hours |
| `POST /orders` | what was asked for: place an order | what is counted |
| `201` | the answer, "created". `503` would be "nobody could do it" | availability |
| `3.054` | seconds until the answer was sent | speed |
| `hill` | the group of the bank | the condition |
| `250` | the number of the order | durability: is 250 in the database? |

A monitoring system such as Prometheus doesn't keep every line. It counts orders into buckets: how many were done within 0.1 s, within 0.3 s, within 1 s. The share within 300 ms is then a division [[5]](#r5):

```text
# must be at least 0.99
sum(increase(order_seconds_bucket{code="201", le="0.3"}[30d]))
/
sum(increase(order_seconds_count{code="201"}[30d]))
```

`[30d]` looks back 30 days from the moment you ask, whatever the calendar says. For the signed month, ask at its last second and put in its length: 28, 30 or 31 days.

The most common accident with this query makes no error message. Prometheus deletes measurements after **15 days** unless somebody sets `--storage.tsdb.retention.time` or a limit in bytes [[14]](#r14). Then `[30d]` finds only the last 15 days and answers with a number that looks like a month. So keep at least 32 days before you sign for one. And `increase` estimates what lies beyond the first and the last measurement, so its counts aren't always whole numbers. For the bill of a customer, count the lines of the log.

`le` stands for "less or equal". Two details decide whether the number is right. There must be a bucket that ends **exactly at 0.3**, otherwise the system has to guess between two borders. (This is the classic kind of histogram. The newer native kind chooses its own borders, and there the question is `histogram_fraction(0, 0.3, ...)`, whose answer is usually a good estimate.) And counts can be added over 40 servers, while 40 values of p99 can't: their average is the p99 of nothing. That's why the target says "99 of 100 within 300 ms" and not "a p99 of 300". It's the same line, but this one can be counted.

And here's availability, as a file that a program can read. The format is OpenSLO, version 1. The fields were compared with its specification [[6]](#r6), but no program has loaded this file:

```yaml
apiVersion: openslo/v1
kind: SLO
metadata:
  name: checkout-orders-answered
spec:
  description: Orders of a calendar month that get an answer. Counted at the balancer. Signed by the head of the shop.
  service: checkout
  indicator:
    metadata:
      name: orders-answered
    spec:
      ratioMetric:
        counter: true
        good:
          metricSource:
            type: Prometheus
            spec:
              query: sum(orders_total{code!~"5.."})
        total:
          metricSource:
            type: Prometheus
            spec:
              query: sum(orders_total)
  timeWindow:
    - duration: 1M
      isRolling: false
      calendar:
        startTime: 2026-11-01 00:00:00
        timeZone: America/New_York
  budgetingMethod: Occurrences
  objectives:
    - displayName: promised
      target: 0.9995
```

All six parts of a target are in it. `ratioMetric` says what's counted: a refused card has code 402, so it isn't a 5xx, and it counts as a good answer. `Occurrences` means that orders are counted and not minutes. `target` is the share. `timeWindow` is the window, and `timeZone` says when the month begins. Place and name have no field of their own, so they stand in the description.

Now look at `1M`. In this format, a capital `M` is a month, and a small `m` is a **minute** [[6]](#r6). `1m` is a valid window too, and it means something absurd: 99.95 % in each single minute. It's an easy slip. An example file of the project itself says `duration: 1m` with the comment "Contracts often are for 1 month time window" [[7]](#r7). A machine doesn't ask what you meant. So the first test of such a file is a question to the running system: how many orders have you counted so far this month?

<a id="ms-19"></a>
## `MS-19` Where the Clock Starts
<!-- Measured |  | Why a program that's down has a perfect logbook -->
![A red cast-iron box on a stone wall. On it stands FOR FIRE, below it a white flap with the words OPEN, THEN PULL DOWN HOOK, and a plate with the number 432](./figures/gamewell-call-box.jpg)
*Figure 14: A box for calling the fire brigade, from the time before mobile phones. The plate gives it a number, 432, so a call can be tied to a place. Photo: Decreasing volume, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:GAMEWELL_Fire_Alarm_Call_Box.jpg). Scaled down.*

When does the time of a fire brigade begin? When the kitchen catches fire, when somebody pulls the hook, when the siren sounds, or when the engine leaves? Each answer is reasonable, and each gives another number for the same night. Kurt chose the siren, because he can hear it. What happened before is missing from his book. The American standard for volunteers starts later still: when the crews have been told [[8]](#r8).

A shop has the same choice:

| Clock at | What it sees | What it can't see |
|---|---|---|
| The program itself | its own work | the line in front of it, and every request that arrived while it was down |
| The balancer | the line and the failures of the program | its own failure, and the way to the customer |
| The customer's phone | everything that hurts | customers who never got the page at all, so nothing was running that could count |
| A robot that orders each minute from outside | that nobody can get in | everything that only hits some customers |

The first row is the dangerous one. A program that's down writes nothing. It has no failed line in its log, so its month looks perfect. Break It shows it with numbers: the same outage is 99.870 % in the balancer's log and 100.000 % in the program's own.

Maré signs the number of the balancer and lets the robot watch over the balancer. A team that has neither has a target without a logbook, and can defend it as long as it likes. Nobody will ever prove it wrong.

<a id="rc-20"></a>
## `RC-20` Fire Brigades, 90 % in Writing
<!-- Real Cases | What happened | How a real standard for volunteers states speed, share and condition -->
**What people saw.** In the United States a standard for volunteer fire departments, NFPA 1720, answers Rosalind's four questions in one table. The table comes from the report of the revision of September 2018 [[8]](#r8), not from the printed standard:

| Zone | People per square mile | At least so many come | Within | In |
|---|---|---:|---:|---:|
| Urban | more than 1,000 | 15 | 9 min | 90 % |
| Suburban | 500 to 1,000 | 10 | 10 min | 80 % |
| Rural | fewer than 500 | 6 | 14 min | 80 % |
| Remote | 8 miles or more to drive | 4 | depends on the distance | 90 % |

**What's inside.** Every part of a good target is there. The quantity is two numbers at once, people *and* minutes, because one person after 9 minutes doesn't count as a fire brigade. The share is written next to it. The condition is written above the table: a fire in a two-story house for one family, 2,000 square feet, without a basement and with nothing close by that could catch fire too. A fifth row, for special risks, leaves people and minutes to the local authority and is left out here. And a note says that one community can have more than one zone. That's the hill, with a line of its own.

**The decision behind it.** The rural row doesn't say "as fast as possible". It allows 14 minutes and 2 late calls of 10. How each number was found isn't in the report. But a department can hold its own logbook against the row, and that's what the table is for: it says "for reporting purposes".

**What changed.** The standard has been merged with three others into NFPA 1750 [[9]](#r9).

*In the language of the village*: Edda's hill has its own row, and nobody is ashamed of it.

<a id="rc-21"></a>
## `RC-21` HealthCare.gov, October 2013
<!-- Real Cases |  | What a wrong load target and a missing logbook did in one day -->
**What people saw.** On October 1, 2013, the United States opened a website on which people could buy health insurance. Failures began within two hours. On the first day, six people managed to send an application and choose a plan [[10]](#r10).

![Bars. Expected were 50,000 to 60,000 people at the same time, 250,000 came on October 1. At the end of November the site carried more than 35,000 without a crash, on December 24 came 49,156, and in the next season it could carry 250,000](./figures/healthcare.svg)
*Figure 15: Up to five times as many people came as expected. The first bar is the lower end of "50,000 to 60,000", which the government's chief technology officer named to USA Today [[15]](#r15). The others are from the Inspector General's report [[10]](#r10). All count people who are on the site at the same time, not visitors per day.*

**What happened inside.** The Inspector General of the health department wrote a study about it [[10]](#r10). It reads like a list of missing targets:

- **Load.** Four and a half days before the start, the agency tested the speed in a limited way and found that the site could carry *far fewer* people than planned. It asked for double the computing capacity within 72 hours, and got more than that. By September 29, testers said that the limit had been raised substantially, and an official reported that capacity was no longer a critical problem.
- **The first station.** Everybody had to create an account first, in a system called EIDM. The study calls it the most immediate performance problem. Its contractor said later that they hadn't known that *all* visitors would pass through it, and had planned for too few. An official compared it to a small one-lane onramp to a major highway. A load target has to reach every station on the way, like the targets in `MS-16`.
- **Measurement.** Before the start, each contractor watched its own system and couldn't see the others. A member of the repair team said later: "There was no place to look to find out whether the site was up today or not except CNN."

**The cause.** On October 5, the government's chief technology officer, Todd Park, told USA Today that 50,000 to 60,000 people at the same time had been expected, and as many as 250,000 had come. "Take away the volume and it works" [[15]](#r15). The Inspector General's study takes over the 250,000 and his "five times", but it doesn't print the expected number, and it says that the visitors weren't the only reason: the entry system was too small, and the software behind it had problems that nobody could see until people got in. The government's own report of December 1 names hundreds of software bugs, too little hardware, and monitoring that couldn't find problems while they happened [[11]](#r11).

**What was changed.** The team bought tools for measuring, met twice a day, and wrote down numbers: an average response below 1 second, errors well below 1 %, up for more than 90 % of the time, 50,000 people at the same time [[12]](#r12). The share of time in which the site worked went from 42 % at the start of November to more than 90 % at its end [[10]](#r10). About the 50,000 the reports differ: the government wrote on December 1 that the capacity had been raised to it [[11]](#r11), and the study says "more than 35,000" without a crash.

Look at the 90 %. That's up to 72 hours a month without a site, and no shop would sign it. Here it was an honest number for this month, and one that could be checked.

*In the language of the village*: they bought a second engine three days before the fire, and found out from the television that it was burning.

**The rule**: a load target counts only after a rehearsal, and the logbook hangs there before the first call.

<a id="rc-22"></a>
## `RC-22` Chubby, Too Good for Its Promise
<!-- Real Cases |  | Why Google switches off a service that works -->
**What people saw.** Chubby is a service inside Google. Other programs ask it who among them may do something, a bit like asking who has the key. It failed so rarely that people forgot it could. When its worldwide instance did fail, other services failed with it, and many of those failures could be seen by users [[13]](#r13).

**What happened inside.** The teams had added Chubby to their programs as if it would never go down. Its promise said something else, but nobody lives by the promise. They live by what they see every day.

**The value.** The target was lower than what was delivered, and the gap was filled with trust that nobody had signed.

**What was changed.** If no real failure has used up the allowance in a quarter, the team takes the service down **on purpose**, and in a controlled way. Whoever depends on it without a plan finds out then, soon after they built it in, and not in the worst night of the year.

*In the language of the village*: if the engine is always there after five minutes, people stop buying fire extinguishers. So Kurt sometimes says on a Tuesday, announced to nobody but the mayor: today we practice without the engine.

**The rule**: a target has two sides. Say how good it will be, and make sure that nobody builds on more.

# Build your own
A checker in four steps. It reads a logbook, holds it against the targets, and says one of three things: met, missed, or nobody measures this. You need Python 3.9 or later (`python3 --version` tells you) and nothing else. Put all files into one folder, because the later steps use the earlier ones.

<a id="by-23"></a>
## `BY-23` Checker in Four Steps
<!-- Build Your Own | A checker | How a log, six targets and five designs fit into 120 lines -->
Start with the village. The logbook is a list of minutes:

```python
# Step 1: the village's logbook. 100 calls of one year, and four ways to read them. Run: python3 step1.py
village = [5] * 26 + [6] * 30 + [7] * 22 + [8] * 12 + [9] * 2      # minutes from siren to arrival
night = [11, 11, 12, 12]                                           # too few volunteers at home
hill = [18, 19, 19, 20]                                            # the four calls to the house on the hill
calls = village + night + hill

def share(minutes, limit):
    return 100 * sum(m <= limit for m in minutes) / len(minutes)

if __name__ == "__main__":
    print(f"{len(calls)} calls, average {sum(calls) / len(calls):.1f} minutes")
    print(f"within 10 minutes: {share(calls, 10):.0f} of 100, target 90")
    print(f"within  5 minutes: {share(calls, 5):.0f} of 100, target 99")
    print(f"on the hill: {share(hill, 10):.0f} of 100, average {sum(hill) / len(hill):.0f} minutes")
```

```text
$ python3 step1.py
100 calls, average 7.0 minutes
within 10 minutes: 92 of 100, target 90
within  5 minutes: 26 of 100, target 99
on the hill: 0 of 100, average 19 minutes
```

The last line is the hill. Three numbers looked fine or at least known, and the fourth is zero.

**Step 2** makes a logbook for Maré. A real one has 30 M lines a month. Here one line stands for 750 orders, so there are 40,000. There's an outage in it, on November 14 at 20:31, for 14 minutes. In each line stand the time, the request, the answer (`201` means "order created", `503` means "nobody could do it"), the seconds, the group of the bank and the number of the order.

Each order gets its time from the five stations. `rnd.gauss` draws a random number that's mostly near 0, and in 1 of 100 cases above 2.326. The formula turns 0 into the middle value of the station, and 2.326 into its p99. `percentile` sorts all values and takes the one below which, or at which, 99 of 100 lie.

```python
# Step 2: Mare's logbook. One month of orders, one line each, and one target read from it. Run: python3 step2.py
import math, random

STATIONS = {"balancer": (1, 3), "checkout": (20, 35), "stock": (20, 50), "payment": (160, 225), "commit": (5, 15)}
def order_ms(rnd, extra=0.0, hill=False):                          # one order: median and p99 of each station, in ms
    return extra + 2840 * hill + sum(m * math.exp(rnd.gauss(0, 1) * math.log(p / m) / 2.326) for m, p in STATIONS.values())

EACH = 750                                                         # one line stands for 750 of the 30 M orders
def month(days=30, outage=(14, 20 * 60 + 31, 14)):                 # on day 14 at 20:31, for 14 minutes
    rnd, due, lines = random.Random(7), 0.0, []
    for minute in range(days * 1440):
        day, now = minute // 1440 + 1, minute % 1440
        due += 1e6 / 1440 * (4 if now // 60 == 20 else 20 / 23) / EACH      # from 20:00 to 21:00 four times the average
        while due >= 1:
            due, n = due - 1, len(lines) + 1
            down = day == outage[0] and outage[1] <= now < outage[1] + outage[2]
            hill = n % 250 == 0                                    # 0.4 % pay with a card of a small, slow bank
            ms, bank = order_ms(rnd, hill=hill), "hill" if hill else "town"
            status = 503 if down else 201
            lines.append(f"2026-11-{day:02d}T{now // 60:02d}:{now % 60:02d}Z POST /orders {status} {ms / 1000:.3f} {bank} {n}")
    return lines

def read(lines):                                                   # -> (status, ms, bank, order number)
    return [(int(f[3]), float(f[4]) * 1000, f[5], int(f[6])) for f in map(str.split, lines)]

def percentile(values, p):                                         # the smallest value that p of 100 don't exceed
    return sorted(values)[math.ceil(len(values) * p / 100) - 1]

if __name__ == "__main__":
    lines = month()
    print(f"{len(lines):,} lines, for example\n{lines[0]}\n{lines[249]}")
    ms = [r[1] for r in read(lines) if r[0] == 201]
    print(f"99 of 100 orders within {percentile(ms, 99):.0f} ms, target 300")
```

```text
$ python3 step2.py
40,000 lines, for example
2026-11-01T00:01Z POST /orders 201 0.198 town 1
2026-11-01T05:10Z POST /orders 201 3.054 hill 250
99 of 100 orders within 286 ms, target 300
```

The second example is Edda: 3.054 seconds, and the p99 below it is within the target all the same.

**Step 3** is the checker. The targets are data, so another service needs another list and no other program. `measure` returns only what the logs and the bill can tell. What's missing there isn't guessed.

```python
# Step 3: the checker. Six targets as data, and one of three answers for each. Run: python3 step3.py
from step2 import EACH, month, percentile, read

TARGETS = [                                     # name, limit, unit, better, who signs
    ("speed, p99 of confirmed orders", 300, "ms", "less", "head of the shop"),
    ("orders with a good answer", 99.95, "%", "more", "head of the shop"),
    ("confirmed orders not in the database", 0, "orders", "less", "finance"),
    ("cost per order", 0.10, "cents", "less", "finance"),
    ("age of the stock number", 5, "s", "less", "warehouse"),
    ("orders per minute it can carry", 2800, "/min", "more", "head of the shop")]

def measure(lines, saved, bill):
    rows = read(lines)
    good = [r for r in rows if r[0] == 201]
    return {"speed, p99 of confirmed orders": percentile([r[1] for r in good], 99),
            "orders with a good answer": 100 * len(good) / len(rows),
            "confirmed orders not in the database": len({r[3] for r in good} - saved),
            "cost per order": 100 * bill / (len(rows) * EACH)}

def report(measured, targets=TARGETS):
    for name, limit, unit, better, signs in targets:
        value = measured.get(name)
        if value is None:
            verdict = "NOBODY MEASURES THIS"
        elif value <= limit if better == "less" else value >= limit:
            verdict = f"met        {value:8.3f}"
        else:
            verdict = f"MISSED     {value:8.3f}"
        print(f"{name:37s} {better} than {limit:7g} {unit:7s} {verdict:20s} {signs}")

if __name__ == "__main__":
    lines = month()
    saved = {r[3] for r in read(lines) if r[0] == 201}             # the order numbers that the database has
    report(measure(lines, saved, bill=13814))
```

```text
$ python3 step3.py
speed, p99 of confirmed orders        less than     300 ms      met         286.000  head of the shop
orders with a good answer             more than   99.95 %       MISSED       99.870  head of the shop
confirmed orders not in the database  less than       0 orders  met           0.000  finance
cost per order                        less than     0.1 cents   met           0.046  finance
age of the stock number               less than       5 s       NOBODY MEASURES THIS warehouse
orders per minute it can carry        more than    2800 /min    NOBODY MEASURES THIS head of the shop
```

Read the report like Rosalind. Speed is met. Availability is **missed**: 14 minutes are less than 21.6, but they came in the evening. 52 lines × 750 = 39,000 orders failed, and allowed were 15,000. And two targets have no logbook at all. The log shows how many orders came, not how many would have fit. That's the most useful output of the whole program, because it's true on the first day, before anything has gone wrong.

**Step 4** holds five designs against the targets. The numbers behind each name are its machines, databases, copies, hours of people, extra milliseconds, orders lost when a zone burns, zones and regions.

```python
# Step 4: five designs against the targets. Run: python3 step4.py [availability in %] [cents per order]
import random, sys
from step2 import order_ms, percentile

#          name                            machines databases copies hours extra_ms lost      zones regions
DESIGNS = [("A one zone, backup each night",     40,  1, 0,  20,  0.0, 1_000_000, 1, 1),
           ("B two zones, copy follows",         52,  2, 1,  60,  0.0,       185, 2, 1),
           ("C three zones, commit waits",       40,  3, 2,  60,  0.6,         0, 3, 1),
           ("D three regions, 12 ms apart",      70,  9, 2, 320, 12.0,         0, 9, 3),
           ("E three regions, across oceans",    70,  9, 2, 320, 90.0,         0, 9, 3)]
ORDERS = 30_000_000                                                # a month

def cost(d):                                                       # dollars a month
    _, machines, databases, copies, hours, *_ = d
    log_gb = 8e6 * 730 * 3600 / 1e9                                # 8 MB/s of changes to each copy
    return machines * 0.192 * 730 + databases * (0.384 * 730 + 2000 * 0.08) + 2000 * 0.023 + copies * log_gb * 0.02 + hours * 100

def outages(d):                                                    # kind, times a year, minutes that all orders fail
    zones, regions = d[-2:]
    return [("bad release", 6, 10 / regions), ("neighbor down", 4, 15 / regions),
            ("database dies", 1, 240 if zones == 1 else 1.5), ("database patched", 4, 20 if zones == 1 else 1.5),
            ("zone gone", 0.2, 240 if zones == 1 else 2), ("region in trouble", 0.25, 180 if regions == 1 else 2)]

def minutes(d):                                                    # expected minutes down in an average month
    return sum(times * long for _, times, long in outages(d)) / 12

def speed(d, n=50_000):
    rnd = random.Random(11)
    return percentile([order_ms(rnd, d[5], rnd.random() < 0.004) for _ in range(n)], 99)

if __name__ == "__main__":
    up, cents = (float(a) for a in (sys.argv[1:] + ["99.95", "0.10"][len(sys.argv) - 1:]))
    print(f"targets: 300 ms, {up} % = {43200 * (100 - up) / 100:.1f} min, 0 lost, {cents} cents\n{'':32s}p99 ms  min down      lost   cents")
    left = []
    for d in DESIGNS:
        got = speed(d), minutes(d), d[6], 100 * cost(d) / ORDERS
        bad = [g > t for g, t in zip(got, (300, 43200 * (100 - up) / 100, 0, cents))]
        print(f"{d[0]:32s}" + "".join(f"{g:{w}}{'x' if b else ' '}" for g, w, b in zip(got, ("6.0f", "9.1f", "10,d", "7.3f"), bad)))
        left += [] if any(bad) else [(cost(d), d[0])]
    print("left:", f"{min(left)[1]}, ${min(left)[0]:,.0f} a month" if left else "nobody")
```

```text
$ python3 step4.py
targets: 300 ms, 99.95 % = 21.6 min, 0 lost, 0.1 cents
                                p99 ms  min down      lost   cents
A one zone, backup each night      287      44.4x 1,000,000x  0.027
B two zones, copy follows          287      14.4        185x  0.049
C three zones, commit waits        288      14.4          0   0.046
D three regions, 12 ms apart       299       4.0          0   0.156x
E three regions, across oceans     377x      4.0          0   0.156x
left: C three zones, commit waits, $13,814 a month
```

An `x` stands behind each number that misses. Now ask for one more nine, and then for one more nine with twice the money:

```text
$ python3 step4.py 99.99
...
left: nobody
```

```text
$ python3 step4.py 99.99 0.20
...
left: D three regions, 12 ms apart, $46,661 a month
```

Change the numbers in `DESIGNS` to those of your own proposals. If all of them survive, your targets don't say anything yet.

<a id="by-24"></a>
## `BY-24` Break It
<!-- Build Your Own |  | Three ways to a wrong report that looks right -->
Each of these is one small change, and none of them looks like a lie.

```python
# Break it: three ways to a wrong report. Run: python3 break.py average   or   february   or   own-log
import sys
from step2 import EACH, month, read
from step3 import TARGETS, measure, report

def show(lines, targets, use_average=False):
    rows = read(lines)
    got = measure(lines, {r[3] for r in rows}, 13814)
    if use_average:
        good = [r[1] for r in rows if r[0] == 201]
        got[TARGETS[0][0]] = sum(good) / len(good)
    report(got, targets)

if sys.argv[1] == "average":                    # two more banks become slow: 1.2 % instead of 0.4 % wait 3 s
    slow = []
    for line in month(outage=(0, 0, 0)):
        f = line.split()
        if int(f[6]) % 250 in (1, 2):
            f[4], f[5] = f"{float(f[4]) + 2.84:.3f}", "hill"
        slow.append(" ".join(f))
    show(slow, TARGETS[:1])
    print("the same month, with the average in the place of the p99:")
    show(slow, TARGETS[:1], use_average=True)
if sys.argv[1] == "february":                   # the same outage of 24 minutes at 11:00, in two months
    for days in (30, 28):
        lines = month(days, outage=(14, 11 * 60, 24))
        print(f"{days} days, {len(lines) * EACH / 1e6:.0f} M orders, {EACH * sum(r[0] != 201 for r in read(lines)):,} failed")
        show(lines, TARGETS[1:2])
if sys.argv[1] == "own-log":                    # the program was down, so it wrote nothing. The balancer in front of it did
    print("log of the balancer:")
    show(month(), TARGETS[1:2])
    print("log of the program itself:")
    show([line for line in month() if " 503 " not in line], TARGETS[1:2])
```

**The average.** Two more banks become slow, so 12 of 1,000 orders wait 3 seconds:

```text
$ python3 break.py average
speed, p99 of confirmed orders        less than     300 ms      MISSED     3025.000  head of the shop
the same month, with the average in the place of the p99:
speed, p99 of confirmed orders        less than     300 ms      met         245.028  head of the shop
```

The same month is ten times over the limit or comfortably within it. The only difference is one line of code.

**February.** The same failure happens in a month of 30 days and in one of 28:

```text
$ python3 break.py february
30 days, 30 M orders, 15,000 failed
orders with a good answer             more than   99.95 %       met          99.950  head of the shop
28 days, 28 M orders, 15,000 failed
orders with a good answer             more than   99.95 %       MISSED       99.946  head of the shop
```

15,000 failed orders are exactly what 30 days allow, and too many for 28. The shop did nothing different. If that annoys you, take a window of 28 days all year round. It always contains four weekends.

**The program's own log.** During the outage the program was down. The balancer in front of it wrote `503` for each customer. The program wrote nothing:

```text
$ python3 break.py own-log
log of the balancer:
orders with a good answer             more than   99.95 %       MISSED       99.870  head of the shop
log of the program itself:
orders with a good answer             more than   99.95 %       met         100.000  head of the shop
```

100.000 %. The worse the outage, the cleaner this log. Count where the customer arrives, not where the work is done.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Five questions, from a sum to a missing measurement -->
**1.** Black Friday has 7,000 orders a minute, and the month still allows 15,000 failures. After how many minutes of a full outage is the month lost? And what if only one zone of three fails, until the balancer has noticed it?

<details><summary>Answer</summary>

15,000 / 7,000 = 2.1 minutes. If one zone of three fails, a third of the orders fail, 2,333 a minute, and 15,000 / 2,333 = 6.4 minutes. So the balancer has to notice a dead zone within a minute or two, and the servers that are left have to carry everything: 64 of 97, at 91 %. With the 40 of an ordinary evening they couldn't. (A Black Friday month has more orders in all, so it allows a few more failures. The minutes hardly change.)

</details>

**2.** The p99 of all orders is 286 ms. Print it for each group of banks, with the share that's within 300 ms.

<details><summary>Answer</summary>

```python
# Answers to the exercises. Run: python3 answers.py 2   (or 3, or 4)
import sys
from step2 import month, percentile, read
from step4 import DESIGNS, outages

def two():                                      # the p99 of each group of customers, not only of all
    rows = [r for r in read(month()) if r[0] == 201]
    for name in ("town", "hill"):
        ms = [r[1] for r in rows if r[2] == name]
        print(f"{name}: {len(ms):6,} orders, p99 {percentile(ms, 99):5,.0f} ms, {100 * sum(m <= 300 for m in ms) / len(ms):.1f} % within 300 ms")
```

The last line of the file calls the function that you ask for:

```python
globals()[{"2": "two", "3": "three", "4": "four"}[sys.argv[1]]]()
```

```text
$ python3 answers.py 2
town: 39,788 orders, p99   279 ms, 99.8 % within 300 ms
hill:    160 orders, p99 3,114 ms, 0.0 % within 300 ms
```

The town is fine, and on the hill not one order is in time. The 160 lines stand for 120,000 orders a month. With a target per group, the report would have been red since the first day.

</details>

**3.** Design C sends each new version to all servers at once. Let it go to a tenth of them first, so that a bad release hits a tenth of the orders until it's taken back. Is that enough for 99.99 %?

<details><summary>Answer</summary>

Put this function above the last line of the file:

```python
def three():                                    # design C, but a release first goes to one machine in ten
    c = DESIGNS[2]
    for name, part in (("to all at once", 1), ("to a tenth first", 0.1)):
        year = sum(t * long * (part if kind == "bad release" else 1) for kind, t, long in outages(c))
        print(f"{name:17s} {year:6.1f} min a year = {year / 12:4.1f} a month = {100 - 100 * year / 12 / 43200:.3f} %")
```

```text
$ python3 answers.py 3
to all at once     172.9 min a year = 14.4 a month = 99.967 %
to a tenth first   118.9 min a year =  9.9 a month = 99.977 %
```

6 × 10 minutes become 6 × 1, and C goes from 14.4 to 9.9 minutes a month. That's a third less, for a little work. For 99.99 % it's not enough: allowed are 4.3, and the neighbors and the region alone take 105 minutes a year, 8.8 a month. No target gets better than its largest item.

</details>

**4.** "The stock number is at most 5 s old", and nobody measures it. Build the logbook: once a second somebody writes the time into the original, and somebody reads it in the copy. What do the worst value, the share and the average say about a day on which a big job held up the copy for two minutes?

<details><summary>Answer</summary>

This one goes into the same file too:

```python
def four():                                     # each second somebody writes the time into the original and reads it in the copy
    def behind(t):                              # seconds that the copy is behind: 20 ms, but 9 s while a big job runs
        return 9 if 3000 <= t < 3120 else 0.02
    ages = [behind(t) for t in range(86400)]
    print(f"worst {max(ages)} s, older than 5 s during {sum(a > 5 for a in ages)} of {len(ages):,} seconds, average {sum(ages) / len(ages):.3f} s")
```

```text
$ python3 answers.py 4
worst 9 s, older than 5 s during 120 of 86,400 seconds, average 0.032 s
```

The average, 0.032 s, is more than 150 times better than the target and knows nothing about the two minutes. The share says it: 120 of 86,400 seconds are 0.14 %, so the target was kept for 99.86 % of the day. Now somebody has to decide if that's enough, and that somebody is the warehouse.

</details>

**5.** Your team writes: "The system must be highly available, scalable and secure." Turn one of the three words into a target with all six parts, and name a design that it forbids.

<details><summary>Answer</summary>

For "scalable": *4,732 orders a minute | placed on an ordinary evening | until December 2028 | with 99 of 100 done within 300 ms | shown in a rehearsal every quarter, clock at the balancer | signed by the head of the shop.* It forbids a design in which only one server can place orders, unless a rehearsal has shown that one server carries 4,732 a minute. If your sentence forbids nothing, it's still a wish.

</details>

The other programs of this page print the tables above: `python3 tail.py`, `python3 months.py`, and `python3 sums.py` for every sum that was worked out by hand.

# Reference
The errors, sums, words and sources of this page, for looking up.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right, and what's wrong with them -->
| People say | What's true |
|---|---|
| "It has to be fast and reliable." | Every system fits that, the one for $14,000 and the one for $47,000. Say how much, for how many of 100, and over how long. |
| "Our average is 222 ms, all is well." | The average stays under 300 ms even if 30,000 people a day wait 3 seconds. |
| "The p99 is fine, so everybody is fine." | The p99 allows 1 of 100 to be slow, and it may be the same people each time. |
| "99.95 % is 21.6 minutes." | In a month of 30 days, if all minutes count alike. In orders at the evening peak it's 5.4. |
| "On average we're below the limit, so we keep it." | C is, and as it was proposed it misses its month 19 times in 100. With releases to a tenth first it's still 11. |
| "Our provider promises 99.95 %, so we can too." | Then nothing is left for your own mistakes, and the credit is $132. |
| "Zero data loss, no exceptions." | Everything can burn. Zero needs a condition: when *one zone* is gone. |
| "Another nine is a matter of good engineers." | In this example it's $32,847 a month, 79 % of it for people. Somebody has to want it at that price. |
| "Better than promised can't hurt." | Others build on what they see. Chubby is switched off for that reason. |

<a id="rf-27"></a>
## `RF-27` Formulas & Glossary
<!-- Reference |  | The sums of this page, and its words in one line each -->
| Sum | Worked out |
|---|---|
| Minutes allowed = minutes of the window × (1 − target) | 43,200 × 0.0005 = 21.6 |
| Requests allowed to fail = requests × (1 − target) | 30 M × 0.0005 = 15,000 |
| Time until they're used up = allowed / rate | 15,000 / 2,800 = 5.4 min |
| Services that all have to answer = product of their targets | 0.999 × 0.999 = 0.998 |
| Expected minutes = sum of (times a year × minutes) / 12 | 172.9 / 12 = 14.4 |
| Cost per order = bill / orders | $13,814 / 30 M = 0.046 cents |
| Fastest answer over a distance = 2 × km × 5 µs | 2 × 6,549 × 5 µs = 65 ms |
| Share that must stay away so that a nine pays = extra cost / profit saved | $32,847 / $43,229 = 76 %. After the change to the releases $32,847 / $30,729, more than all |

| Word | Meaning |
|---|---|
| **SLI** | [service level indicator](../../../reliability-performance/reliability-targets/service-level-indicators/README.md): the thing that's measured, such as the share of orders within 300 ms |
| **SLO** | service level objective: the target for it, inside the company |
| **SLA** | [service level agreement](../../../reliability-performance/reliability-targets/service-level-agreements/README.md): a contract with a customer, with a price for missing it |
| **Error budget** | what a target allows to go wrong, here 15,000 orders a month ([Error Budgets](../../../reliability-performance/reliability-targets/error-budgets/README.md)) |
| **RTO** | how long the system may be away after a disaster |
| **RPO** | how much of the newest data may be missing afterwards |
| **Quality attribute** | another word for the subject of a non-functional requirement: speed, safety, cost |
| **Hard dependency** | a service without whose answer nothing goes on |
| **Occurrences, timeslices** | counting requests, or counting minutes that were good |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Nielsen, "Response Times: The 3 Important Limits", from "Usability Engineering", 1993, with later notes [link](https://www.nngroup.com/articles/response-times-3-important-limits/) | `read` |
| <a id="r2"></a>2 | Amazon RDS User Guide, "Failing over a Multi-AZ DB instance" [link](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.Failover.html) | `read` |
| <a id="r3"></a>3 | Amazon RDS Service Level Agreement, read in December 2026 [link](https://aws.amazon.com/rds/sla/) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17 documentation, 26.2.8 "Synchronous Replication" [link](https://www.postgresql.org/docs/17/warm-standby.html) | `read` |
| <a id="r5"></a>5 | Prometheus documentation, "Histograms and summaries" [link](https://prometheus.io/docs/practices/histograms/) | `read` |
| <a id="r6"></a>6 | OpenSLO specification v1, "duration-shorthand", as of commit e025975 [link](https://raw.githubusercontent.com/OpenSLO/OpenSLO/e0259752f252276485cfa2708dac2db00c2f3464/website/docs/specification.md) | `read` |
| <a id="r7"></a>7 | OpenSLO, `examples/budgeting-method/timeslices-slo.yaml`, same commit [link](https://raw.githubusercontent.com/OpenSLO/OpenSLO/e0259752f252276485cfa2708dac2db00c2f3464/examples/budgeting-method/timeslices-slo.yaml) | `read` |
| <a id="r8"></a>8 | NFPA, Second Revision Report for NFPA 1720, 2018, Table 4.3.2 [link](https://docinfofiles.nfpa.org/files/AboutTheCodes/1720/1720_FAD_AAA_A2019_SRReport.pdf) | `read` |
| <a id="r9"></a>9 | Description of NFPA 1750, 2026 edition, with the standards that it replaces [link](https://www.fire-police-ems.com/NFPA1750-2026.shtml) | `read` |
| <a id="r10"></a>10 | Office of Inspector General, HHS, "HealthCare.gov: Case Study of CMS Management of the Federal Marketplace", OEI-06-14-00350, February 2016 [link](https://web.archive.org/web/2016id_/http://oig.hhs.gov/oei/reports/oei-06-14-00350.pdf) | `read` |
| <a id="r11"></a>11 | CMS, "HealthCare.gov Progress and Performance Report", press release, December 1, 2013 [link](https://cms.gov/newsroom/press-releases/healthcaregov-progress-and-performance-report) | `read` |
| <a id="r12"></a>12 | The full report of the same day, with its table of metrics [link](https://blogaz.fmsinc.com/wp-content/uploads/2013/12/healthcare.gov-progress-report.pdf) | `read` |
| <a id="r13"></a>13 | Jones, Wilkes, Murphy, Smith, "Service Level Objectives", chapter 4 of "Site Reliability Engineering", with a box by Marc Alvidrez, 2016 [link](https://sre.google/sre-book/service-level-objectives/) | `read` |
| <a id="r14"></a>14 | Prometheus documentation, "Storage", read in December 2026 [link](https://prometheus.io/docs/prometheus/latest/storage/) | `read` |
| <a id="r15"></a>15 | USA Today, "Obama adviser: Demand overwhelmed HealthCare.gov", October 5, 2013 [link](http://www.usatoday.com/story/news/nation/2013/10/05/health-care-website-repairs/2927597/) | `read` |
