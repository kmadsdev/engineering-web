<!-- AD-07.13 | deep | M -->
# Synchronous vs Asynchronous Communication
`AD-07.13` [System Design](../../README.md) › Design Process › Core Trade-offs · about 57 minutes

You buy glasses. Do you have to stay in the shop until the lenses are ground, the letter to your insurance is posted and the accountant has their copy? A program that calls another program has the same choice: wait for the answer (synchronous), or hand the work over and go on (asynchronous). The choice decides how long people wait, and what still works when a mail server has a bad day. After this page you can say which calls must wait and which must not, compute when a slow helper fills a whole shop, hand out a "we'll do it" that survives a crash, and build all of it in five small steps.

**Needs**: [Latency Numbers](../../capacity-estimation/latency-numbers/README.md). **Leads to**: [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md), [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md), [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md), [Long-Running Operations](../../../apis-backend/contract-design/long-running-operations/README.md), [Event-Driven Architecture](../../distributed-styles/event-driven-architecture/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Glasses for Hanna</a></td><td>Which two answers Hanna needs before she can leave the shop</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Empty Shop, Full Chairs</a></td><td>How a line at the post office keeps people from buying glasses</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Order Book & Slip</a></td><td>What has to happen before the slip, and what the shop owes afterwards</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Shop to Program</a></td><td>Which part of a web shop is the assistant, the book and the slip</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Who Waits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Who Waits</h3>
    <h8>The decision</h8></td>
    <td nowrap><code>WW-05</code></td><td><a href="#ww-05">Wait or Hand Over</a></td><td>Three questions that sort the seven calls</td></tr>
    <tr><td nowrap><code>WW-06</code></td><td><a href="#ww-06">Order Before & After</a></td><td>500 ms, 390 or 205, and why "all at once" isn't enough</td></tr>
    <tr><td nowrap><code>WW-07</code></td><td><a href="#ww-07">Call Chains</a></td><td>How seven services with 99.9 % each make 209,371 failed orders</td></tr>
    <!-- The Handover -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Handover</h3>
    <h8>Book and slip</h8></td>
    <td nowrap><code>HO-08</code></td><td><a href="#ho-08">Handover in One Transaction</a></td><td>The lines of code that make a 202 honest</td></tr>
    <tr><td nowrap><code>HO-09</code></td><td><a href="#ho-09">Hearing the Result</a></td><td>Ask again, be called, or keep the line open</td></tr>
    <tr><td nowrap><code>HO-10</code></td><td><a href="#ho-10">States on the Screen</a></td><td>What the page says while nobody knows the end</td></tr>
    <tr><td nowrap><code>HO-11</code></td><td><a href="#ho-11">An <code>await</code> Still Waits</a></td><td>Why asynchronous code doesn't make a system asynchronous</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 20 minutes</td></tr>
    <!-- The Slow Helper -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Slow Helper</h3>
    <h8>Second by second</h8></td>
    <td nowrap><code>SM-12</code></td><td><a href="#sm-12">Slow Mail in Slow Motion</a></td><td>Hanna, Timo and Elif in the old and in the new shop, with measured times</td></tr>
    <tr><td nowrap><code>SM-13</code></td><td><a href="#sm-13">Full Pool</a></td><td>From which delay on the mail server fills the shop</td></tr>
    <tr><td nowrap><code>SM-14</code></td><td><a href="#sm-14">Honest Moment</a></td><td>A program that says 202 is killed, and what's left of its promises</td></tr>
    <!-- Asynchronous on Paper -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Asynchronous on Paper</h3>
    <h8>Where it hides</h8></td>
    <td nowrap><code>FB-15</code></td><td><a href="#fb-15">Full Buffer</a></td><td>The call that's asynchronous until its buffer is full</td></tr>
    <tr><td nowrap><code>FB-16</code></td><td><a href="#fb-16">Late Errors, Doubles & Order</a></td><td>Three guarantees that a call had for free</td></tr>
    <tr><td nowrap><code>FB-17</code></td><td><a href="#fb-17">Request & Reply over a Queue</a></td><td>How a question over a queue gets slower and harder to debug</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>The slip itself</h8></td>
    <td nowrap><code>PL-18</code></td><td><a href="#pl-18">202 & Webhook, Byte by Byte</a></td><td>What the slip and the call look like as text</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three bad days</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">AWS, 25 November 2020</a></td><td>How statistics "on the side" kept people from logging in</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">GitHub, 21 October 2018</a></td><td>What a pile of five million promises does when it's released</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Cloudflare, 14 November 2024</a></td><td>A buffer that was meant to prevent the loss of logs, and lost 55 % of them</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Start here</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Shop in Five Steps</a></td><td>From an assistant at the post office to a slip, a worker and three tries</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>Lose promised orders, save one, and stop a shop with its statistics</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Three tasks: a sum, a signed call, and a short wait before the slip</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The five sums and the words of this page</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An optician's shop on a village square. No computer needed.

<a id="id-01"></a>
## `ID-01` Glasses for Hanna
<!-- The Idea | A scene | Which two answers Hanna needs before she can leave the shop -->
Hanna needs new glasses. She has chosen a frame, and Milo is at the counter with her.

![A white house on a village square with two shop windows and the sign of an optician](./figures/opticians-shop.jpg)
*Figure 1: Behind a counter like this, one sale sets off work in five other places. The shop in the story is invented. Photo: Jaggery, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Opticians_in_The_Square,_Magor,_Monmouthshire_-_geograph.org.uk_-_6705911.jpg). Scaled down.*

One pair of glasses means seven small jobs for the shop:

![Hanna and Milo at the counter. On a card above them stand two questions with answers for Hanna: is the frame here, does the card work. On a second card stand five errands: insurance form, letter, order to the lab, stamp in the customer card, copy for the accountant](./figures/shop.svg)
*Figure 2: Two of the seven jobs give Hanna an answer that she needs now. The other five have to be done too, but not while she stands there.*

1. Is this frame in the drawer? If not, she has to choose another one.
2. Does her card work? If not, there's no sale.
3. A form for her insurance has to be filled in.
4. That form has to go to the post office, as a letter.
5. The lab needs the order, so that it can grind the lenses.
6. Hanna's customer card gets a stamp.
7. The accountant gets a copy.

The first two are different from the rest. Their answer can change what Hanna does next. Whatever happens with the stamp, she'll buy the glasses.

<a id="id-02"></a>
## `ID-02` Empty Shop, Full Chairs
<!-- The Idea |  | How a line at the post office keeps people from buying glasses -->
The shop has an old rule: *an order is finished when everything is finished*. So whoever sells also runs the errands, for each order at once, and the customer sits down and waits until they're back. Then they get their slip and go.

Selling takes 10 minutes and the errands take 30, so an order keeps one assistant busy for 40. There are two assistants, Milo and Selma. Together they manage an order every 20 minutes, and on a normal day a customer comes every 25. It's slow, but it works.

This Saturday a customer comes every 20 minutes, and only one window is open at the post office, so the errands take 50 minutes.

![Four pictures. At 10:00 Hanna's frame is there and her card works. At 10:10 Milo leaves with the letter, and Hanna sits down. At 10:20 Timo comes, and at half past ten Selma leaves too. At 10:40 Elif stands in a shop without assistants, and Milo still stands in line at the post office](./figures/errands.svg)
*Figure 3: Nobody is ill, nothing is broken, and the frames are in the drawer. The shop is closed all the same, because of a line in another house.*

Look at who is waiting for what:

- **Hanna** has paid at ten past ten. She sits there until eleven, for a letter that she doesn't care about today.
- **Elif** only wants to ask for a price. She waits for Milo, and Milo waits for a clerk whom Elif has never seen.
- **The shop** now needs 60 minutes for an order. Two assistants manage one every 30 minutes, and a customer comes every 20. So the line in the shop grows, and it grows until the post office is fast again.

There's a second trap in the rule. The accountant's office is closed on Mondays. Then no order can be finished on a Monday, and nobody can buy glasses because of a copy.

<a id="id-03"></a>
## `ID-03` Order Book & Slip
<!-- The Idea |  | What has to happen before the slip, and what the shop owes afterwards -->
Selma has an idea. She lays a thick book on the counter, the **order book**, and hires Bruno, who only runs errands.

![Milo writes order 7001 into the order book and gives Hanna a slip with the number 7001. Hanna leaves the shop. On the other side of the book Bruno takes the letter for 7001 to the post office, where people stand in line](./figures/order-book.svg)
*Figure 4: The line at the post office is still there. Now Bruno stands in it, and the counter is free.*

Hanna's order goes like this now: frame, card, a line in the book, a slip with the number 7001. That's 11 minutes instead of 60. Bruno looks into the book, takes the next errand, and crosses it out *when it's done*, not when he leaves. If he's ill, the errands stay in the book, and somebody else can do them on Monday.

The slip is a promise: "we'll do the rest". It's only honest if the shop can't forget. So the order of the two movements matters: **first the book, then the slip**.

![Two rows. Above, Milo gives Hanna the slip and wants to write it down later, then he goes home ill, and nobody knows about order 7001. Below, he writes first and then hands out the slip, goes home ill, and Bruno reads order 7001 in the book](./figures/honest.svg)
*Figure 5: Hanna sees the same slip both times. The difference shows on the day on which something goes wrong.*

The promise has a price. On Thursday the lens breaks in the lab. Under the old rule, Hanna would have heard of a problem before she went home. Now she's at home, believes that all is well, and somebody has to *call* her. So the shop owes her three things:

- **A true word on the slip.** It says "ordered", not "ready". Those are two different states, and a week lies between them.
- **A way to hear the end.** She can come by with her number and ask. Or she leaves her phone number, and the shop calls when the glasses are ready.
- **Somebody for the bad news.** If an errand can't be done, it doesn't just disappear from the book. A person gets it on their desk.

And one thing must stay as it was: the card. If Milo wrote "charge the card later" into the book, the lab would grind lenses for people who can't pay.

<a id="id-04"></a>
## `ID-04` From Shop to Program
<!-- The Idea |  | Which part of a web shop is the assistant, the book and the slip -->
A web shop does the same seven jobs. Hanna orders a kettle, and she clicks on "Buy". The shop's program asks a second program if there's a kettle left, and a third one to charge the card. Then there's a receipt to draw and to send by mail, a parcel to be packed, points for the customer card, and a line for the statistics.

When a program asks another one and stands still until the answer comes, that's a **synchronous** call. It's like a phone call: both have to be there at the same moment. When it leaves a note and goes on, that's **asynchronous**. It's like a letter: the other one may be asleep.

| Word | In the shop | In plain words |
|---|---|---|
| **Synchronous** | Milo walks to the post office and stands in line | ask, and stand still until the answer is there |
| **Asynchronous** | Milo writes the errand into the book | hand the work over, go on, hear about it later |
| **Thread** | Milo, Selma | one pair of hands of a program, busy with one customer at a time |
| **Worker** | Bruno | a program that does the work from the book |
| **Handover** | the line in the order book | the moment after which the work can't be forgotten any more |
| **Receipt of the promise** | the slip with 7001 | "we have your order", with a place to ask |
| **State** | "ordered", "ready" | how far the work is |
| **Late error** | the lens that breaks on Thursday | something fails when the customer has left already |

**Where the picture stops being true.** Milo sees the line at the post office, and he can turn round. A thread sees nothing. It stands there until the answer comes or until a clock tells it to give up, and that clock has to be set by somebody. Bruno carries ten letters in one walk, but a mail server needs its time for each one. And paying takes a minute of Hanna's ten, while in the web shop asking the bank is the longest of all the things that she really has to wait for.

**Where you've met it.** A phone call is synchronous, a text message isn't. In a coffee shop you pay, somebody writes your name on a cup, and you step aside: the line at the till moves on while your milk is steamed. A video says "processing" after you've uploaded it. And if you've ever watched a wheel turn for ten seconds after "Buy", you may have sat on Hanna's chair, waiting for a letter.

**In one breath**: a program should wait only for the answers that it needs in order to go on. All other work is written down in a safe place first, then the customer gets a slip with a number, and somebody else does the work. In return the shop owes the customer a true state, a way to ask, and a call if something goes wrong later.

How does a program write into the book, what does the slip look like, and how much does all of that save?

# Level 2: How it works
The web shop where Hanna ordered her kettle is called Maré. It's a good deal busier than the optician: on the strongest evening of a week 46 people click on "Buy" every second, and thousands of others only look around.

These words come up all the time from here on:

- A **server** is a computer, or a program on it, that answers others over a network. A **request** is one question to it, a **call** is a request from one program to another.
- **ms** is a millisecond, a thousandth of a second. The **median** is the middle value: half of the calls are faster.
- A **thread** works on one request at a time. Maré's program for orders is called `checkout`. It has 2,560 places for threads, its **slots**. If all are taken, the next request has to wait or is refused.
- A **pool** is a fixed number of open lines to another program. Whoever wants to send a mail takes a line, uses it and gives it back. If none is free, they wait.
- **Memory** is where a running program keeps its things. When the program ends or crashes, they're gone. What's on a **disk** stays.
- A **database** keeps data in tables on a disk. A **transaction** is a group of changes that count all together or not at all. The **commit** is its end: the changes are on the disk, and after a crash the database reads them there again.
- A **queue** is a program, or just a table, that keeps jobs until somebody has done them.
- A **worker** is a program of its own that takes jobs out of a table or a queue.
- **HTTP** is the language between a browser and a server. Each answer begins with a number: 200 is "here you are", 201 is "I've made it", **202** is "accepted, not finished yet".

![The parts. Hanna's browser asks checkout. Checkout waits for stock and payment. It writes the order and its errands into the orders database, and sends a note to analytics without waiting. Workers read the errands from there and call receipt, mail, warehouse and loyalty](./figures/parts.svg)
*Figure 6: Orange arrows are waited for, by Hanna too. If a service on the right stands still, its errands stay in the database. Only the note for analytics may be lost.*

The way of order 7001:

1. **Click.** The browser sends the order, and a thread of `checkout` takes it.
2. **Ask.** The thread asks for the stock and then for the payment, and waits both times.
3. **Write.** It stores the order and its three errands in one transaction: the receipt, the warehouse, the loyalty points.
4. **Slip.** After the commit it answers "7001, confirmed, receipt pending". The thread is free for the next customer.
5. **Work.** Workers take the errands, call the services, and cross out what's done. The errand "receipt" is two calls, draw the PDF and then mail it.
6. **Hear.** Hanna's page asks for order 7001 again and shows "receipt sent".

## Reference checkout
Maré is invented. The page uses these values everywhere:

| Parameter | Value | Origin |
|---|---|---|
| Orders | 46/s on the strongest evening of a week, 116/s on Black Friday, 30 M in 30 days | set, 1 M a day |
| All requests to `checkout` | 4,600/s on that evening, mean 62 ms each, 11,600/s on Black Friday | set |
| Slots of `checkout` | 40 copies of the program with 64 each = 2,560 | set, calc |
| Taken by ordinary requests | 4,600/s × 0.062 s = 285, so 2,275 are free. In a shop into which 10 people come per minute and stay 3, there are always about 30 | calc |
| Own work of an order | 20 ms | set |
| Calls of an order, medians | stock 20 ms, payment 160, receipt as PDF 150, mail 40, warehouse 60, loyalty points 30, analytics 20 | set |
| Commit with the errands | 5 ms | set |
| Limit for the answer to "Buy" | 300 ms | set |
| Mail pool | 20 lines, for all copies together | set |
| Bad day of the mail server | 800 ms per mail instead of 40 | set |
| Each called service answers | 99.9 % of the calls | set |
| Workers for receipts | 32, each receipt 200 ms = 160/s | set, from [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md) |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A payment of 160 ms is slow for this shop: it contains the question to the bank.

<a id="ww-05"></a>
## `WW-05` Wait or Hand Over
<!-- Who Waits | The decision | Three questions that sort the seven calls -->
Hanna needs two answers before she leaves. For each call of a program, three questions find those:

1. **Can the answer change what we tell the caller?** "Card declined" changes everything. "Statistics stored" changes nothing.
2. **Can we take it back later, and at what price?** Selling the last kettle twice means a mail with an apology. For some shops that's acceptable, for a seat in a plane it isn't.
3. **Can it be done again safely?** Work that's handed over is retried, so some of it is done twice. A second mail is a nuisance, a second charge is a disaster, unless each job has a number by which the other side recognizes the second one. That's called [idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

| Call | Changes the answer? | If it fails later | Decision |
|---|---|---|---|
| Stock, 20 ms | yes, "sold out" | an apology and a refund | wait |
| Payment, 160 ms | yes, "declined" | goods without money | wait |
| Receipt as PDF, 150 ms | no | draw it again | hand over |
| Mail, 40 ms | no | send it again, show it on the page | hand over |
| Warehouse, 60 ms | no, the stock is reserved already | send it again, a person looks after an hour | hand over |
| Loyalty points, 30 ms | no | add them later | hand over |
| Analytics, 20 ms | no | a gap in a graph | send without waiting, may be lost |

The last line is a third kind. Some work is worth neither waiting nor a safe place: it may be thrown away. Say so in the code, because "may be lost" is a decision too, and [Full Buffer](#fb-15) shows what happens if nobody makes it.

**The rule of thumb**: a question needs an answer, so wait. An order ("send this", "pack that") needs a safe place, so hand it over. If you can't decide, ask what the screen would say if the call failed. If the screen would say nothing, nobody has to wait.

<a id="ww-06"></a>
## `WW-06` Order Before & After
<!-- Who Waits |  | 500 ms, 390 or 205, and why "all at once" isn't enough -->
Under the old rule Hanna waits for the sum of everything. There are two ways out: do the errands side by side, or don't wait for them.

![Three rows of bars on one time axis up to 520 ms, with a line at the limit of 300 ms. One after the other the slip comes at 500 ms. Side by side it comes at 390 ms, because the mail has to wait for the PDF. Handed over it comes at 205 ms, and the workers finish their part after that](./figures/before-after.svg)
*Figure 7: Only the third way gets under the limit of 300 ms. The errands take as long as before, but nobody watches. Computed by `pool.py`.*

| Way | Sum | Hanna waits | What she still depends on |
|---|---|---:|---|
| One after the other | 20 + 20 + 160 + 150 + 40 + 60 + 30 + 20 | 500 ms | all seven services |
| Side by side | 20 + 20 + 160 + the longest errand, PDF and mail = 190 | 390 ms | all seven services |
| Handed over | 20 + 20 + 160 + 5 for the commit | 205 ms | stock, payment and the shop's own database |

All three are **calc**. Side by side is a good tool for questions that all need an answer, such as the parts of a product page. Here it only hides the problem: if the mail server hangs, Hanna hangs.

One warning about the sum: these are medians, and the median of a sum isn't the sum of the medians. With seven calls, there's nearly always one that has a slow moment, so the real middle lies a bit above 500 ms. Measure the whole request, not its parts.

<a id="ww-07"></a>
## `WW-07` Call Chains
<!-- Who Waits |  | How seven services with 99.9 % each make 209,371 failed orders -->
The accountant is closed on Mondays, so nobody can buy glasses. Each call that has to answer is one more reason to fail, and the reasons add up.

![A falling line from 99.9 % with one call to 99.0 % with ten. Two calls are marked with 99.80 %, seven calls with 99.30 %](./figures/chain.svg)
*Figure 8: Every call that has to answer costs about 0.1 points. Seven of them fail 3.5 times as often as two. Computed by `pool.py`.*

If the services fail independently of each other, so that a bad moment of one says nothing about the others, their chances multiply. For seven calls: 0.999⁷ = 0.99302. So 0.698 % of the orders fail, and of 30 M orders a month that's 209,371. With two calls it's 1 − 0.999² = 0.1999 %, so 59,970 (**calc**).

The other five services haven't become better. Each still fails 30,000 times a month, 150,000 in all. But now a worker is the one who sees it, and it tries again a little later. For a customer, a failure that's gone after a minute is no failure.

This is called **temporal coupling**: with a synchronous call, both sides must be healthy in the same second. With a handover it's enough that each of them is healthy *at some time*. What's left is the coupling to the database, and the shop needs that one anyway.

A drawing makes it visible for a whole company. Draw each service as a box, each call that waits as a red arrow, each handover as a gray one. Whatever you can reach from "Buy" on red arrows has to work so that somebody can buy. A team that nobody reaches on red arrows can release, break and repair things at noon.

<a id="ho-08"></a>
## `HO-08` Handover in One Transaction
<!-- The Handover | Book and slip | The lines of code that make a 202 honest -->
First the book, then the slip. In a program, the book is a table in the database that also holds the order:

```sql
BEGIN;                               -- a transaction begins
INSERT INTO orders  (id, customer, state, receipt) VALUES (7001, 'Hanna', 'confirmed', 'pending');
INSERT INTO errands (order_id, what) VALUES (7001, 'receipt'), (7001, 'warehouse'), (7001, 'loyalty');
COMMIT;                              -- the transaction ends: now both are safe
-- only after this line: HTTP 202 to the browser
```

Because order and errands are in one transaction, there's never an order without its errands, and never an errand for an order that doesn't exist. A table that's used like this is called an **outbox**. Whether workers read it directly, or a small program carries its rows to a separate queue, is a question of size: [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md) and [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md) take over there.

The mail has no row of its own, because it needs the PDF: whoever does the errand "receipt" draws and then sends. The note for the statistics has no row either. It may be lost, so it leaves without waiting, after the commit.

Two numbers show whether anybody does the work: **the age of the oldest errand**, and how many errands have failed for good. Put an alarm on both. The customer has gone, so nobody else will tell you.

Three shortcuts look the same in a test and aren't:

| Shortcut | What the customer sees | What's lost if the program dies |
|---|---|---|
| Start a thread in the background and answer | the same slip | whatever that thread hadn't finished |
| Put the job into a list in memory, a worker thread empties it | the same slip | the whole list |
| Commit the order, then send the job to a queue | the same slip | the job, if the program dies between the two |

They're fine for work that may be lost. For everything else, the slip has to wait for the commit. [Honest Moment](#sm-14) kills a program to show the difference.

<a id="ho-09"></a>
## `HO-09` Hearing the Result
<!-- The Handover |  | Ask again, be called, or keep the line open -->
Hanna can come by and ask, or the shop can call her. Programs have the same two ways, and two mixtures of them.

```mermaid
sequenceDiagram
    participant H as Hanna's page
    participant S as Shop
    participant P as Partner's server
    H->>S: POST /orders
    S-->>H: 202, look at /orders/7001
    Note over H,S: Polling: she asks
    H->>S: GET /orders/7001
    S-->>H: pending, again in 1 s
    H->>S: GET /orders/7001
    S-->>H: sent
    Note over S,P: Webhook: the shop calls
    S->>P: POST /hooks, 7001 sent
    P-->>S: 200, I have it
```
*Figure 9: With polling, the side that wants to know does the work. With a webhook, the side that knows does it, and it needs an address that it can reach.*

| Way | In the shop | Good for | What it costs |
|---|---|---|---|
| **Polling** | she comes by and asks | browsers, scripts. Works everywhere, survives restarts | many questions with the answer "not yet" |
| **Webhook** | the shop calls her number | servers of partners | the other side may be down: retries, a signature, doubles |
| **Open connection** ([server-sent events](../../../apis-backend/push-streaming-styles/server-sent-events/README.md), WebSocket) | she stays on the phone | a page that's open right now | one open line per viewer, and a way to continue after a break |
| **Event** on a queue or log | a note on the board, for whoever cares | programs of the same company | a format that many depend on |

Two of them are often combined: call, and let the other side ask as well if no call has come.

**Polling has a trap.** On a normal evening, a receipt is sent within a second, and Hanna's page asks once or twice. Now the mail server is slow for ten minutes, and in the end 12,600 receipts are missing ([Full Pool](#sm-13) has the sum). If each of those pages asks once a second, that's 12,600 requests/s, on top of the 4,600/s of all other visitors. The slip has brought back the load that it was meant to take away. So the server says when to come back: with `Retry-After: 30` it's 12,600 / 30 = 420 requests/s (**calc**). It can raise the number itself when many are waiting.

<a id="ho-10"></a>
## `HO-10` States on the Screen
<!-- The Handover |  | What the page says while nobody knows the end -->
"Ordered" isn't "ready". As soon as work is handed over, there are moments in which the shop itself doesn't know the end. It needs a word for each.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Checking: click on Buy
    Checking --> Confirmed: payment says yes
    Checking --> Declined: payment says no
    Checking --> Unknown: no answer in time
    Unknown --> Confirmed: asked again, yes
    Unknown --> Declined: asked again, no
    Confirmed --> Shipped: warehouse reports
    Confirmed --> Refunded: can't be delivered
```
*Figure 10: The state that's missing in most first versions is Unknown. No answer isn't a no.*

| State | Bad text | Better text |
|---|---|---|
| Confirmed, receipt pending | "Done!" | "Order 7001 is confirmed. The receipt comes by mail, usually within a few minutes." |
| Unknown | "Error, please try again" | "We're checking your payment for order 7001. Please don't pay again. We'll write to you by 20:30." |
| Receipt failed for good | nothing | "We couldn't deliver the mail. Here's your receipt." |
| Refunded | "Order cancelled" | "The kettle is sold out after all. 19.90 euros are on their way back to your card." |

Each good text has a **number** to refer to, says **what the customer should do**, and names **a time** if something is open. "Unknown" is the dangerous one, because its bad text makes people pay twice.

Payments teach this to everybody in the end. With a bank debit, the answer can take days, and the payment provider Stripe has a state of its own for that time, `processing`. [[13]](#r13) A shop that knows only "paid" and "not paid" has no place to put it.

<a id="ho-11"></a>
## `HO-11` An `await` Still Waits
<!-- The Handover |  | Why asynchronous code doesn't make a system asynchronous -->
Many languages have a word like `await`, and code with it is called asynchronous. That's another meaning of the word. `await send_mail()` says: "this will take a moment, so let the thread do something else until the answer is there, and then go on with my next line". As if Milo served Timo while a machine prints Hanna's form. It frees the *thread*. Hanna isn't freed. Her answer comes after the last line, as before.

The same calls as sleeps, in four versions, with a second visitor on the same thread:

```text
$ python3 awaits.py
one_by_one    customer waits  503 ms, another visitor at most    5 ms late
side_by_side  customer waits  393 ms, another visitor at most    1 ms late
handed_over   customer waits  207 ms, another visitor at most    6 ms late
blocking      customer waits  503 ms, another visitor at most  297 ms late
```

- `one_by_one` uses `await` in front of each call, and Hanna waits about 500 ms. The other visitor doesn't notice her.
- `side_by_side` and `handed_over` come close to the 390 and 205 ms of the sum. The few milliseconds above it are timers that ring late.
- `blocking` calls a library that knows nothing of `await`. For 300 ms *everybody* on the thread stands still. The manual of Python's `asyncio` warns of exactly this. [[12]](#r12)

| | Thread waits | Thread is freed |
|---|---|---|
| **Customer waits** | an ordinary call | `await`, callbacks, virtual threads |
| **Customer has the slip** | a worker with ordinary calls | a worker with `await` |

The columns are a question of code and memory. The rows are a question of the system: how long people wait, and what has to work at the same time. Java's virtual threads show it well. They make a waiting thread so cheap that a server can have a great many, and their designers write that they give "scale (higher throughput), not speed (lower latency)". [[9]](#r9) The mail pool still has 20 lines.

What exactly happens in the minute in which the mail server becomes slow, and how can a buffer that was built to protect a service stop it?

# Level 3: Under the hood
The Saturday of the post office again, in milliseconds, then the bytes of a slip, and three days on which the difference between waiting and handing over was the whole story.

For the measurements and products of this level:

| Parameter | Value | Origin |
|---|---|---|
| Computer of all measurements | Apple M1 Max, macOS, Python 3.9 with its SQLite | |
| Toy shop in `build/` | 2 threads, one worker, services are sleeps: stock 20 ms, payment 160, mail 40 or 800 | set |
| Versions | Kafka client 4.4.0, Celery 5.7.0, Angus Mail (the mail library of Jakarta EE), Python 3.15 manuals | |
| Events that `checkout` writes for statistics | 8 per request, 1 KB each | set |

<a id="sm-12"></a>
## `SM-12` Slow Mail in Slow Motion
<!-- The Slow Helper | Second by second | Hanna, Timo and Elif in the old and in the new shop, with measured times -->
At twenty to eleven Elif stood in a shop without assistants. The same morning in a program: two threads called Milo and Selma, a mail server that needs 800 ms, and a customer every 340 ms. A minute in the shop is about 17 ms here.

![Slow motion in ten steps. Old rule: Hanna's thread Milo waits for the mail server, then Timo's thread Selma does, and Elif finds no free thread until almost a second has passed. With the order book: each customer has the slip after about 190 ms, and Bruno alone waits for the mail server](./figures/slow-mail.svg)
*Figure 11: The mail server is equally slow in both halves. What changes is who stands in front of it. Times from one run each of `build/step1.py slow` and `build/step3.py slow`.*

| ms | Old rule | In the shop |
|---:|---|---|
| 0 | Hanna clicks, thread Milo takes order 7001 | 10:00 |
| about 180 | stock and payment have said yes, Milo asks the mail server and stands still | 10:10, Milo leaves |
| 345 | Timo clicks, thread Selma takes 7002 | 10:20 |
| about 520 | Selma waits for the mail server too | 10:30, Selma leaves |
| 690 | Elif clicks, and there's no thread left | 10:40, the empty shop |
| 992 | Hanna has her answer, and Milo begins with Elif | 11:00 |
| 1,984 | Elif has her answer, 1.3 s after her click | 12:00 |

| ms | With the order book |
|---:|---|
| 192 | Hanna has her slip, 7001 and its errand are committed |
| 197 | Bruno takes the errand and waits for the mail server |
| 538 | Timo has his slip |
| 883 | Elif has her slip, about 0.2 s after her click |
| 999 | the receipt for 7001 is sent, no earlier than under the old rule |
| 2,608 | the receipt for 7003 is sent, *later* than under the old rule |

The last line is the honest part. Handing over makes no work faster. With one Bruno in place of two assistants at the post office, the last receipt is even later. It only moves the waiting to a place where nobody watches.

<a id="sm-13"></a>
## `SM-13` Full Pool
<!-- The Slow Helper |  | From which delay on the mail server fills the shop -->
Two threads make a toy. Maré has 2,560 slots, and at first sight a slow mail server can't hurt it. At 40 ms per mail, 46 orders/s keep 46 × 0.04 = 1.84 threads waiting. At 800 ms it's 46 × 0.8 = 36.8 (**calc**, by [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md): how many are inside is how many arrive per second, times how long each one stays). 37 of 2,560 is nothing.

But every mail goes through a pool of 20 lines. A line that's busy for 800 ms sends 1.25 mails a second, so 20 lines send 25/s. And 46/s arrive.

![A falling curve: how many mails per second 20 lines can send, against the time that one mail takes. It crosses the 46 orders per second at 435 ms. At 800 ms it's 25 per second](./figures/pool.svg)
*Figure 12: Left of 435 ms nobody notices a slow mail server. Right of it the line grows with every second. Computed by `pool.py`.*

The border is where the lines are just enough: 20 / 46 = 0.435 s. Below it, a mail that takes ten times as long as usual costs nothing but patience. Above it, there's no balance any more, only the question of how long the free slots last.

![Taken slots over time after the mail server becomes slow at second 0. With the old rule the line climbs from 285 to all 2,560 slots at 108 s. With the handover it stays at 285](./figures/fill.svg)
*Figure 13: After 108 seconds no slot is free. From then on almost every second visitor is turned away, because of a letter. Computed by `pool.py`.*

By hand, for 800 ms: 46 − 25 = 21 orders/s pile up. 2,275 slots are free, and 20 of those orders have a line. So (2,275 − 20) / 21 = 107 s. The program, which lets each order arrive and leave, finds 108. From then on a slot is free only when somebody leaves. Orders get in as fast as mails get out, 25 of 46, and whoever only wants to look has the same chance at the door. So 1 − 25/46 = 46 % of *all* requests are refused. If the mail server hangs and each mail ends after 30 s, 45.3 pile up per second, the shop is full after 50 s, and then 99 % are refused (**calc**). People who click again make it worse.

What helps, sorted by how much it saves in ten minutes with 800 ms per mail:

| Cure | Slots taken by mail | Mails that fail | What's left |
|---|---|---|---|
| None | all, after 108 s | none, but then 46 % of all requests are refused | the whole shop suffers |
| Give up after 1 s without a line | at most 46 × 1.8 = 83 | 21 of 46 per second, 12,600 in all | nobody sends them later |
| 40 lines instead of 20 | 37 | none | full again from 870 ms on, if the mail server accepts 40 lines at all |
| Handover | none | none | 12,600 receipts wait at the end and are sent 111 s later. The unluckiest is 274 s late |

The last row is worth a check. After ten minutes 21 × 600 = 12,600 receipts wait. Now the mail server is fast again. The 32 workers send 160/s, 46/s still arrive, so the pile shrinks by 114/s and is gone after 12,600 / 114 = 111 s (**calc**). 27,600 orders were accepted in that time, and no customer noticed anything but a late mail.

**Two different time limits.** The second row limits the wait for a *line*. In Python that's one argument on the lock in front of the pool, `lines.acquire(timeout=1)`. A limit on the *mail server's answer* is another setting. With 2 s it wouldn't have helped on this evening, because every mail was done after 0.8. But without it a server that never answers keeps a line for ever, and many libraries set none:

| Library | How long it waits if you say nothing |
|---|---|
| Python `smtplib`, and sockets in general | the default time limit of sockets, which is `None`: for ever [[7]](#r7) |
| Angus Mail for Java, `mail.smtp.timeout` and `connectiontimeout` | "infinite" [[8]](#r8) |
| Kafka producer, `send()` | 60 s, `max.block.ms`. That's the call that's known as asynchronous [[6]](#r6) |

So write `smtplib.SMTP(host, timeout=2)`, in a worker as well: Bruno shouldn't stand there for ever either. This limit counts for each wait on the network, not for the whole mail. How to choose the number: [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md).

<a id="sm-14"></a>
## `SM-14` Honest Moment
<!-- The Slow Helper |  | A program that says 202 is killed, and what's left of its promises -->
Milo goes home ill, and the question is what's in the book. This program says "202" for one order after the other until it's killed in the middle, without a chance to clean up. In the mode `memory` it collects orders in a list and stores them in groups of 100, because that's faster. In the mode `commit` it says 202 only after the commit of each order.

```text
$ python3 break1.py
memory  promised   283  kept   200  promised and lost  83  kept without promise  0
memory  promised   797  kept   700  promised and lost  97  kept without promise  0
memory  promised  1261  kept  1200  promised and lost  61  kept without promise  0
commit  promised   250  kept   250  promised and lost   0  kept without promise  0
commit  promised   777  kept   777  promised and lost   0  kept without promise  0
commit  promised  1234  kept  1234  promised and lost   0  kept without promise  0
```

With the list, up to 99 customers hold a slip for an order that doesn't exist any more. Nothing in the logs shows it, because the last line there is a success. With the commit, nobody lost anything.

The last column could be 1 now and then: the program dies after the commit and before the 202. Then the order exists, and Hanna doesn't know. She clicks again, and only a key that both clicks carry prevents a second order: [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

**What a "yes" can mean.** A killed program is the mildest accident. Each step down the table survives more, and takes longer:

| The slip is handed out when the work is ... | Survives | Doesn't survive |
|---|---|---|
| in the memory of the program | nothing | a restart, also a planned one |
| committed, but the disk hasn't confirmed | a killed program | a power cut |
| committed and flushed to the disk | a power cut | a broken disk |
| confirmed by a second machine too | a broken disk | the loss of both |

Which line you're on is a setting. SQLite in its ordinary mode survives a power cut for certain only with `synchronous=EXTRA`, or with `FULL` in its WAL mode: with plain `FULL` the last transaction may be missing afterwards. [[11]](#r11) (On a Mac the disk has to be asked separately, with `PRAGMA fullfsync=ON`.) Kafka's `acks=1` is a yes from one machine: if it fails before the others have copied the record, "the record will be lost". `acks=all` waits for all copies that are up to date. [[6]](#r6) If only one is, that's a yes from one machine again, unless `min.insync.replicas=2` demands a second. The default is 1. [[16]](#r16) The test above only shows line two.

**The gap before the payment.** The commit comes after the payment, so there's a moment in which the bank has the money and the book has nothing. If the program dies there, Hanna has paid for no order. A careful shop writes "7001, payment started" *before* it calls the bank, with the key that it sends along, and asks the bank about all orders that stay in that state. That's a second commit, 205 + 5 = 210 ms (**calc**), still far below 300.

**The errand that's faster than the book.** Send the job to a separate queue *inside* the transaction, and a quick worker looks for order 7001 before the commit. It finds nothing. The manual of Celery, a widely used job system for Python, describes this case and has a call for it since version 5.4, `delay_on_commit`. [[10]](#r10) It cures the early start. If the program dies between commit and sending, the job is still gone, and only a row in the same transaction helps against that.

<a id="fb-15"></a>
## `FB-15` Full Buffer
<!-- Asynchronous on Paper | Where it hides | The call that's asynchronous until its buffer is full -->
Suppose the order book has room for three lines, and Bruno is ill. The fourth order can't be written down. What does Milo do? Either he waits, and then he stands still like before. Or he doesn't write it down, and then he shouldn't hand out a slip. There's no third way, and a program needs the same decision.

```text
$ python3 break2.py
put():
  visitor 1 is in
  visitor 2 is in
  visitor 3 is in
  after half a second 2 of 5 still wait, 0 notes dropped
put_nowait() and a counter:
  visitor 1 is in
  visitor 2 is in
  visitor 3 is in
  visitor 4 is in
  visitor 5 is in
  after half a second 0 of 5 still wait, 2 notes dropped
```

`put()` on a full queue waits. For three visitors the statistics were "on the side", and from the fourth on nobody could log in. `put_nowait()` with a counter lets everybody in, and says how many notes are missing.

**The same in a real client.** Kafka's `send()` puts the record into a buffer of 32 MB and returns. If the servers can't be reached, the buffer fills up, and then `send()` blocks for up to 60 s. [[6]](#r6) At Maré, each of the 40 copies of `checkout` gets 4,600 / 40 = 115 requests/s and writes 115 × 8 = 920 KB/s of events:

- 32,768 KB / 920 KB/s = 36 s until the buffer is full.
- Then every request waits in `send()`. 64 slots / 115 per second = 0.56 s until the copy is full (**calc**).

So 37 seconds after the *statistics* have failed, hardly anybody can buy a kettle: a slot is free again only after 60 s, and 64 slots per minute are about 1 of 115 requests. The buffer gets room again only when the oldest records are given up, after 2 minutes by default (`delivery.timeout.ms`). [[6]](#r6)

**Four questions for every buffer.** Write down the answers for each one that stands in front of a handover:

1. **How long** does it last if the other side is gone? Size divided by rate, as above.
2. **What happens then**: wait, refuse or throw away? For statistics: throw away. For Kafka that means `max.block.ms=0` and an error that's counted, not thrown at the customer.
3. **Who sees it?** A counter for what was thrown away, and an alarm on it.
4. **Has anybody tried?** Block the port in a test, and see if you can still log in after ten minutes.

<a id="fb-16"></a>
## `FB-16` Late Errors, Doubles & Order
<!-- Asynchronous on Paper |  | Three guarantees that a call had for free -->
While Milo ran the errands himself, three things were true without anybody thinking of them: he knew if something failed, he did each thing once, and he did them one after the other. The book takes away all three.

| Lost | How it shows | What you build instead |
|---|---|---|
| **The error has a listener** | the mail for 7002 fails for good at 1,290 ms, and Timo left long ago | a few tries with growing pauses, then a state "failed" that somebody sees: on the page, on a support desk, in a [dead-letter queue](../../../distributed-systems/delivery-guarantees/dead-letter-queues/README.md) with a name on it |
| **Exactly one call** | the worker sends the mail and dies before it crosses the errand out. The next one sends it again | a number on each job that the receiver recognizes: [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md) |
| **Order** | Hanna orders and cancels. Two workers take "pack 7001" and "cancel 7001", and "cancel" arrives first. The parcel leaves | a version on each message, 1 and 2, and the warehouse remembers the highest. Or both go to the same worker |

A public example of all three is the documentation of Stripe's [webhooks](../../../apis-backend/push-streaming-styles/webhooks/README.md). It tries for up to three days. It says that an endpoint may get the same event more than once, and it doesn't guarantee the order. [[5]](#r5) That's no weakness of the product. Whoever takes your messages without knowing them can't promise more, and says so.

Retrying needs one more distinction. "The mail server doesn't answer" may be gone in a minute. "No such address" will be wrong in three days too, so further tries only cost time. A good worker treats the first with patience and hands the second to a person at once. The toy in [Shop in Five Steps](#by-22) doesn't distinguish them, and you'll see order 7002 fail three times in the same way.

<a id="fb-17"></a>
## `FB-17` Request & Reply over a Queue
<!-- Asynchronous on Paper |  | How a question over a queue gets slower and harder to debug -->
A team at an invented shop learns that queues are robust, and sends *every* call through one. Also the question "is there a kettle left?". Imagine Milo writing "is the frame in the drawer?" into the order book, and then standing next to the book until Bruno writes "yes".

| Step | Direct call | Over a queue |
|---|---:|---:|
| store the question | | 5 ms |
| until the worker looks, every 5 ms | | 2.5 ms |
| look into the stock | 20 ms | 20 ms |
| store the answer | | 5 ms |
| until the caller looks | | 2.5 ms |
| Together (**calc** from set values) | 20 ms | 35 ms |

The thread still waits, so nothing is gained for Hanna, and 15 ms are lost. Three other things get worse:

- **Nobody notices that the caller is gone.** After a limit of 1 s the page gives up. The question stays in the queue, and a worker answers it for nobody. When the workers are behind, they do *only* work that nobody waits for any more. A question needs an end time on it, and workers must throw away what's too old.
- **The answers need names.** Two questions are open, two answers come, in any order. Each question carries a number, and the answer repeats it, a **correlation identifier**. In the coffee shop it's the name on the cup. [[14]](#r14)
- **The error has no line number.** A direct call that fails stands in the log of the caller. Here somebody has to find both halves by the number.

It's still right in two cases: if the answer takes minutes, or if the workers can't be called directly, for example behind a customer's firewall. Otherwise: a question is a call.

<a id="pl-18"></a>
## `PL-18` 202 & Webhook, Byte by Byte
<!-- On the Wire | The slip itself | What the slip and the call look like as text -->
The slip is a few lines of text. This is a real exchange with the program that you build below. Lines with `>` go to the shop, lines with `<` come back:

```text
$ python3 step4.py slow
   202 ms  Hanna  asks
    > POST /orders HTTP/1.0
    > Host: shop.example
    > Content-Length: 17
    >
    > {"name": "Hanna"}
    < HTTP/1.0 202 Accepted
    < Server: BaseHTTP/0.6 Python/3.9.6
    < Date: Wed, 23 Dec 2026 00:49:20 GMT
    < Location: /orders/7001
    < Retry-After: 1
    < Content-Type: application/json
    < Content-Length: 59
    <
    < {"order": 7001, "state": "confirmed", "receipt": "pending"}
   203 ms  Bruno  order 7001: off to the post office
   256 ms  Hanna  asks
    > GET /orders/7001 HTTP/1.0
    > Host: shop.example
    < HTTP/1.0 200 OK
    < Server: BaseHTTP/0.6 Python/3.9.6
    < Date: Wed, 23 Dec 2026 00:49:20 GMT
    < Retry-After: 1
    < Content-Type: application/json
    < Content-Length: 59
    <
    < {"order": 7001, "state": "confirmed", "receipt": "pending"}
 1,010 ms  Bruno  order 7001: receipt sent, crossed out
 1,258 ms  Hanna  asks
    > GET /orders/7001 HTTP/1.0
    > Host: shop.example
    < HTTP/1.0 200 OK
    < Server: BaseHTTP/0.6 Python/3.9.6
    < Date: Wed, 23 Dec 2026 00:49:21 GMT
    < Content-Type: application/json
    < Content-Length: 56
    <
    < {"order": 7001, "state": "confirmed", "receipt": "sent"}
```

| Line | What it means |
|---|---|
| `202 Accepted` | "accepted, not finished". The standard calls it "intentionally noncommittal": there's no way in HTTP to send another status for this request later, so the answer should say where to look [[1]](#r1) |
| `Location: /orders/7001` | the place to ask, the number on the slip. HTTP fixes the meaning of this line for 201 and for redirections. With 202 it's a widespread custom, so document it |
| `Retry-After: 1` | "don't ask again for 1 second". Seconds or a date [[1]](#r1) |
| `"state": "confirmed"` | decided, and it won't change because of an errand |
| `"receipt": "pending"` | the open part, with a state of its own |
| second `GET`: `"sent"`, no `Retry-After` | finished, nobody has to ask any more |

**201 or 202?** The order exists and is paid, so 201 Created would be just as true, with the open receipt in the body. 202 fits best when the thing that was *asked for* isn't there yet: an export, a video, a bank debit. Clients that can live with both may say so: `Prefer: respond-async` asks for the slip, and `Prefer: wait=10` says how many seconds the client is ready to wait. [[2]](#r2)

**The call to a partner** is a request in the other direction. The shop is the client now, so the partner has to be sure who is calling. This one is made by `build/answer2.py`, in the pattern that Stripe uses: [[5]](#r5)

```text
$ python3 answer2.py
POST /hooks HTTP/1.1
Host: hanna.example
Content-Type: application/json
Content-Length: 58
Shop-Signature: t=1798000000,v1=645b78c54cf4e6ea9fb9a40b36f9542945258d1050bd50d0529ef3c88237ba8e

{"id":"evt_1","type":"receipt.sent","data":{"order":7001}}
...
```

- `t=1798000000` is the time of sending in seconds since 1970, a moment on 23 December 2026.
- `v1=` is a fingerprint of 32 bytes, written as 64 characters. It's computed (HMAC-SHA256) from a secret that both sides know and from the text `1798000000.` followed by the 58 bytes of the body.
- Change one digit of the order, and the fingerprint is a different one. Send the whole thing again tomorrow, and the time is too old. Stripe's libraries accept 5 minutes. [[5]](#r5)
- `evt_1` is the number of the message. The same one twice is the same news twice.

The receiver has Milo's problem now. It checks the signature, **writes the event into its own book, and says 200**. The work comes afterwards. If it works first and takes too long, the sender gives up and calls again. Stripe's manual asks for exactly this order. [[5]](#r5)

<a id="rc-19"></a>
## `RC-19` AWS, 25 November 2020
<!-- Real Cases | Three bad days | How statistics "on the side" kept people from logging in -->
**What people saw.** In the American region us-east-1, users of many apps couldn't log in. The apps used Cognito, the login service of Amazon Web Services. The trouble began outside Cognito, in a service that it used only for its statistics.

**What happened inside.** Kinesis is a service that takes in streams of small records, and it was down. Cognito sends it notes about how its interfaces are used, for analysis. Amazon's report calls that "best effort": the notes are buffered on Cognito's own servers, so that a short failure of Kinesis doesn't matter. [[3]](#r3) This failure wasn't short.

![Five boxes in a row. Kinesis is down. Notes about usage pile up in Cognito's buffer. Cognito's web servers block on the full buffer. Logins fail. Because of that, the tool for the public status page fails too](./figures/cognito.svg)
*Figure 14: On paper the arrow from Cognito to Kinesis was asynchronous. When the buffer was full, the same arrow stopped the logins.*

| 25 November, Pacific time | |
|---|---|
| 02:44 to 03:47 | Kinesis gets a small number of additional servers. Each front server keeps threads for every other one, so all of them now need more, and exceed a limit of the operating system |
| 05:15 | first alarms, Kinesis fails |
| 07:01 | Cognito's errors rise sharply. More servers, and so more buffer, had helped for a while |
| 10:15 | a change that makes Cognito depend less on Kinesis is rolled out |
| 14:18 | Cognito works normally |
| 22:23 | Kinesis works normally |

**The cause** was, in the words of the report, "a latent bug in this buffering code" that made the web servers block on the full buffers. It could only show when Kinesis was away for a long time. **What was changed**: the web servers can now live with errors of Kinesis without exhausting their buffers. [[3]](#r3)

Two more things are worth remembering. Cognito was healthy 8 hours and 5 minutes *before* Kinesis: the cure wasn't to repair the helper, but to stop waiting for it. And the tool with which Amazon tells its customers about failures used Cognito too, so the first messages came late.

*In the optician's shop: the notebook for the accountant is full, so Milo stands in front of it with his pen, and the customers go home without glasses.*

<a id="rc-20"></a>
## `RC-20` GitHub, 21 October 2018
<!-- Real Cases |  | What a pile of five million promises does when it's released -->
**What people saw.** For a day, GitHub showed old data. And whoever had asked GitHub to call them when code arrives (a webhook, for example to start a test) wasn't called.

**What happened inside.** After a broken network connection of 43 seconds, two data centers had each accepted changes that the other didn't have. To protect the data, GitHub stopped its background work on purpose: webhooks and the building of websites waited in queues. [[4]](#r4) Handing over had made that possible. Code could still be pushed while the calls were held back.

| Time, UTC | |
|---|---|
| 21 October, 22:52 | the connection breaks |
| 23:19 | webhooks and website builds are paused by decision |
| 22 October, 16:45 | the work is released: over 5 million webhook events and 80,000 builds wait |
| shortly after | about 200,000 events are thrown away, because they've outlived a time limit inside the system. Processing is paused, and the limit is raised |
| 23:03 | everything is worked off |

Multiply it out: the pause lasted 17 hours and 26 minutes = 62,760 s, so on average about 80 events/s had piled up. Working them off took 6 hours and 18 minutes = 22,680 s, about 220/s, plus whatever was new in that time (**calc** from the report's figures). GitHub says why it wasn't done faster: the receivers would have been flooded.

**The cause** of the loss was one value: a time limit for events that was longer than any normal delay, and shorter than this one. 200,000 of 5 million is 4 %. **What was changed** that day: the limit was raised. Nobody had to repair data for it, but 200,000 times nobody was called.

*In the optician's shop: Bruno comes back after a week, begins with the oldest errands, and the book says "throw away what's older than three days".*

<a id="rc-21"></a>
## `RC-21` Cloudflare, 14 November 2024
<!-- Real Cases |  | A buffer that was meant to prevent the loss of logs, and lost 55 % of them -->
**What people saw.** Cloudflare stands in front of many websites and sends its customers a log, a line for each request. For about 3.5 hours, about 55 % of those logs weren't delivered, and they're lost for good. [[15]](#r15)

**What happened inside.** The logs are work that's handed over from program to program. One of them, Logfwdr, forwards the logs of those customers who have asked for them, and a buffer called Buftee keeps a separate pile per customer.

| Step | What happened |
|---|---|
| 1 | A bug delivers an empty list of customers to Logfwdr. The team notices, and takes it back in less than five minutes |
| 2 | For the case "no list", Logfwdr has an old safety rule: better send the logs of *all* customers than lose some |
| 3 | So Buftee has to open about 40 times as many piles as usual, 40 million instead of 1 million |
| 4 | Buftee is so overloaded that nobody can work with it. It has to be restarted completely, which takes hours |

**The cause** of the long failure was a value that nobody had set. Buftee had a protection against too many piles, and it wasn't configured. The report compares it to a seatbelt that isn't fastened. **What was announced**: alarms on such missing settings, and regular tests with overload. [[15]](#r15)

Remember the size of the two mistakes. Five minutes with a wrong list became 3.5 hours in which more than half of the logs were lost. A handover protects against a slow helper. Against a flood of work it needs a limit of its own, and the limit has to be switched on and tried.

*In the optician's shop: for five minutes Milo writes down an errand for everybody who has ever walked past, and Bruno needs the whole afternoon to find the real ones.*

# Build your own
A shop with two assistants, first with the old rule and then with an order book. It needs Python 3.9 or later and nothing else. On a Mac or Linux it's often there already, otherwise it's on python.org.

<a id="by-22"></a>
## `BY-22` Shop in Five Steps
<!-- Build Your Own | Start here | From an assistant at the post office to a slip, a worker and three tries -->
Put all files into one folder, open a terminal there, and start with `python3 step1.py`. Each step imports the one before it, so keep the old files. The services are played by `sleep`, which does nothing for a while, and the order book is SQLite, a small database that comes with Python.

**Step 1: the old rule.** Two threads, and whoever sells also sends the mail.

```python
# Step 1: two assistants. Whoever sells also walks to the post office. Run: python3 step1.py   or   step1.py slow
import sys, threading, time
from concurrent.futures import ThreadPoolExecutor

MAIL = 0.8 if "slow" in sys.argv else 0.04             # seconds that the mail server needs for one mail
STAFF, start = ["Selma", "Milo"], time.perf_counter()

def log(text):
    print(f"{(time.perf_counter() - start) * 1000:6,.0f} ms  {threading.current_thread().name:5}  {text}", flush=True)

def hello(): threading.current_thread().name = STAFF.pop()
def stock_and_card(): time.sleep(0.02); time.sleep(0.16)          # these two answers the customer needs
def send_mail(order): time.sleep(MAIL)                            # this one nobody is waiting for

def sell(order, name):
    log(f"{name}, order {order}: hello")
    stock_and_card()
    send_mail(order)
    log(f"{name}, order {order}: thank you, goodbye")

def open_shop(sell):
    threading.current_thread().name = "door"
    with ThreadPoolExecutor(2, initializer=hello) as shop:         # two threads, however many customers come
        for order, name in (7001, "Hanna"), (7002, "Timo"), (7003, "Elif"):
            log(f"{name} comes in")
            shop.submit(sell, order, name)
            time.sleep(0.34)                                       # the next one comes 340 ms later

if __name__ == "__main__": open_shop(sell)
```

```text
$ python3 step1.py
     0 ms  door   Hanna comes in
     0 ms  Milo   Hanna, order 7001: hello
   232 ms  Milo   Hanna, order 7001: thank you, goodbye
   344 ms  door   Timo comes in
   344 ms  Milo   Timo, order 7002: hello
   579 ms  Milo   Timo, order 7002: thank you, goodbye
   689 ms  door   Elif comes in
   689 ms  Milo   Elif, order 7003: hello
   924 ms  Milo   Elif, order 7003: thank you, goodbye
```

```text
$ python3 step1.py slow
     0 ms  door   Hanna comes in
     0 ms  Milo   Hanna, order 7001: hello
   345 ms  door   Timo comes in
   345 ms  Selma  Timo, order 7002: hello
   690 ms  door   Elif comes in
   992 ms  Milo   Hanna, order 7001: thank you, goodbye
   992 ms  Milo   Elif, order 7003: hello
 1,334 ms  Selma  Timo, order 7002: thank you, goodbye
 1,984 ms  Milo   Elif, order 7003: thank you, goodbye
```

With a mail of 40 ms nobody waits for anybody. With 800 ms, Elif comes in at about 680 ms, and her "hello" is only there when Milo is back.

**Step 2: the book, then the slip.** `sell` doesn't call the mail server any more. It writes two rows in one transaction.

```python
# Step 2: the order book. The order and its errand are written down together, and then the customer gets the slip.
import os, sqlite3, tempfile
from step1 import *

temporary = tempfile.TemporaryDirectory()                          # gone when the program ends
folder = os.environ.get("BOOK", temporary.name)                    # or a folder of yours, which stays

def book(): return sqlite3.connect(os.path.join(folder, "book.db"), isolation_level=None, timeout=5)

book().executescript("""
    CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, name TEXT, state TEXT, receipt TEXT);
    CREATE TABLE IF NOT EXISTS errands(order_id INTEGER, tries INTEGER DEFAULT 0, not_before REAL DEFAULT 0);""")

def write_down(order, name):
    db = book()
    db.execute("BEGIN IMMEDIATE")
    db.execute("INSERT INTO orders VALUES (?, ?, 'confirmed', 'pending')", (order, name))
    db.execute("INSERT INTO errands(order_id) VALUES (?)", (order,))
    db.execute("COMMIT")                                           # both or neither. From here on the slip is honest

def sell(order, name):
    log(f"{name}, order {order}: hello")
    stock_and_card()
    write_down(order, name)
    log(f"{name}, order {order}: here's your slip")

if __name__ == "__main__":
    open_shop(sell)
    print("orders ", book().execute("SELECT * FROM orders").fetchall())
    print("errands", book().execute("SELECT order_id FROM errands").fetchall())
```

```text
$ python3 step2.py slow
     4 ms  door   Hanna comes in
     4 ms  Milo   Hanna, order 7001: hello
   186 ms  Milo   Hanna, order 7001: here's your slip
   345 ms  door   Timo comes in
   345 ms  Milo   Timo, order 7002: hello
   533 ms  Milo   Timo, order 7002: here's your slip
   688 ms  door   Elif comes in
   688 ms  Milo   Elif, order 7003: hello
   878 ms  Milo   Elif, order 7003: here's your slip
orders  [(7001, 'Hanna', 'confirmed', 'pending'), (7002, 'Timo', 'confirmed', 'pending'), (7003, 'Elif', 'confirmed', 'pending')]
errands [(7001,), (7002,), (7003,)]
```

Everybody has a slip after about 0.2 s, although the mail server is slow. The three errands lie in the book, and nobody does them yet.

**Step 3: Bruno.** A worker that crosses out *after* the work. Here he's a thread of the same small program. In a real shop he's a program of his own, so that he lives on when the shop restarts.

```python
# Step 3: Bruno. A worker takes the oldest errand from the book, does it, and only then crosses it out.
from step2 import *

def run_errands(send=send_mail):
    db = book()
    while True:
        row = db.execute("SELECT rowid, order_id FROM errands ORDER BY rowid LIMIT 1").fetchone()
        if row is None: time.sleep(0.005); continue                # nothing to do: look again in 5 ms
        errand, order = row
        log(f"order {order}: off to the post office")
        send(order)
        db.execute("BEGIN IMMEDIATE")
        db.execute("UPDATE orders SET receipt = 'sent' WHERE id = ?", (order,))
        db.execute("DELETE FROM errands WHERE rowid = ?", (errand,))
        db.execute("COMMIT")
        log(f"order {order}: receipt sent, crossed out")

def wait_until_done():
    time.sleep(0.05)
    while book().execute("SELECT count(*) FROM errands").fetchone()[0]: time.sleep(0.01)
    time.sleep(0.02)

if __name__ == "__main__":
    threading.Thread(target=run_errands, name="Bruno", daemon=True).start()
    open_shop(sell)
    wait_until_done()
```

```text
$ python3 step3.py slow
     6 ms  door   Hanna comes in
     6 ms  Milo   Hanna, order 7001: hello
   192 ms  Milo   Hanna, order 7001: here's your slip
   197 ms  Bruno  order 7001: off to the post office
   351 ms  door   Timo comes in
   351 ms  Milo   Timo, order 7002: hello
   538 ms  Milo   Timo, order 7002: here's your slip
   695 ms  door   Elif comes in
   695 ms  Milo   Elif, order 7003: hello
   883 ms  Milo   Elif, order 7003: here's your slip
   999 ms  Bruno  order 7001: receipt sent, crossed out
   999 ms  Bruno  order 7002: off to the post office
 1,802 ms  Bruno  order 7002: receipt sent, crossed out
 1,802 ms  Bruno  order 7003: off to the post office
 2,608 ms  Bruno  order 7003: receipt sent, crossed out
```

If the program dies while Bruno is on his way, the errand is still in the table, and [Break It](#by-23) tries that. There's only one Bruno here. With several, two could take the same row. So a row needs a mark "taken by B until 10:35", and when that time is over it's free again. [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md#sq-16) builds it, with the SQL for PostgreSQL.

**Step 4: a slip that a browser understands.** The same functions behind HTTP. You've seen the output in [202 & Webhook](#pl-18), run it with `python3 step4.py slow`.

```python
# Step 4: the same shop behind HTTP. The slip is an answer 202 with a place to ask.
import json, socket
from http.server import BaseHTTPRequestHandler, HTTPServer
from step3 import *

class Shop(BaseHTTPRequestHandler):
    def reply(self, code, body, **headers):
        data = json.dumps(body).encode()
        self.send_response(code)
        for key, value in headers.items(): self.send_header(key.replace("_", "-"), value)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):                                             # POST /orders
        try: name = str(json.loads(self.rfile.read(max(0, int(self.headers["Content-Length"]))))["name"])
        except (KeyError, TypeError, ValueError): return self.reply(400, {"error": "send a name, as JSON"})
        order = 7001 + book().execute("SELECT count(*) FROM orders").fetchone()[0]     # one caller at a time here
        stock_and_card()
        write_down(order, name)
        self.reply(202, {"order": order, "state": "confirmed", "receipt": "pending"},
                   Location=f"/orders/{order}", Retry_After="1")

    def do_GET(self):                                              # GET /orders/7001
        row = book().execute("SELECT id, state, receipt FROM orders WHERE id = ?", (self.path.split("/")[-1],)).fetchone()
        if row is None: self.reply(404, {"error": "no such order"})
        elif row[2] == "pending": self.reply(200, dict(zip(("order", "state", "receipt"), row)), Retry_After="1")
        else: self.reply(200, dict(zip(("order", "state", "receipt"), row)))

    def log_message(self, *args): pass

def ask(port, request):                                            # sends the bytes and prints both sides
    with socket.create_connection(("127.0.0.1", port)) as line:
        line.sendall(request.replace("\n", "\r\n").encode())
        answer = b"".join(iter(lambda: line.recv(4096), b"")).decode().replace("\r", "")
    log("asks\n" + "\n".join("    > " + l for l in request.rstrip().split("\n")) + "\n"
        + "\n".join("    < " + l for l in answer.split("\n")))

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 0), Shop)                    # port 0: any free one
    threading.Thread(target=server.serve_forever, daemon=True).start()
    threading.Thread(target=run_errands, name="Bruno", daemon=True).start()
    threading.current_thread().name = "Hanna"
    port, body = server.server_port, '{"name": "Hanna"}'
    ask(port, f"POST /orders HTTP/1.0\nHost: shop.example\nContent-Length: {len(body)}\n\n{body}")
    time.sleep(0.05)                                               # she's curious and asks at once
    ask(port, "GET /orders/7001 HTTP/1.0\nHost: shop.example\n\n")
    time.sleep(1)                                                  # Retry-After said 1 second
    ask(port, "GET /orders/7001 HTTP/1.0\nHost: shop.example\n\n")
```

**Step 5: errands that fail.** The pause doubles after each try, and after the third one the state tells the truth.

```python
# Step 5: errands that fail. Three tries with growing pauses, then somebody has to be told.
from step3 import *

def post_office(order):                                            # 7001 works at the third try, 7002 never
    time.sleep(0.04)
    tries = book().execute("SELECT tries FROM errands WHERE order_id = ?", (order,)).fetchone()[0]
    if order == 7001 and tries < 2: raise TimeoutError("mail server doesn't answer")
    if order == 7002: raise ValueError("no such address")

def run_errands(send):
    db = book()
    while True:
        row = db.execute("SELECT order_id, tries FROM errands WHERE not_before <= ? ORDER BY rowid LIMIT 1", (time.time(),)).fetchone()
        if row is None: time.sleep(0.005); continue
        order, tries = row[0], row[1] + 1
        try: send(order); receipt = "sent"
        except Exception as error:
            receipt = "failed" if tries == 3 else "pending"
            log(f"order {order}, try {tries}: {error}")
        db.execute("BEGIN IMMEDIATE")
        db.execute("UPDATE orders SET receipt = ? WHERE id = ?", (receipt, order))
        if receipt == "pending":
            db.execute("UPDATE errands SET tries = ?, not_before = ? WHERE order_id = ?", (tries, time.time() + 0.1 * 2 ** tries, order))
        else: db.execute("DELETE FROM errands WHERE order_id = ?", (order,))
        db.execute("COMMIT")
        if receipt != "pending": log(f"order {order}, try {tries}: receipt {receipt}")

if __name__ == "__main__":
    threading.Thread(target=run_errands, args=(post_office,), name="Bruno", daemon=True).start()
    open_shop(sell)
    wait_until_done()
    for order, name, state, receipt in book().execute("SELECT * FROM orders"):
        note = "  <- the page of this order shows the receipt, and support gets a note" if receipt == "failed" else ""
        print(f"{order} {name:5} {state}, receipt {receipt}{note}")
```

```text
$ python3 step5.py
     3 ms  door   Hanna comes in
     3 ms  Milo   Hanna, order 7001: hello
   191 ms  Milo   Hanna, order 7001: here's your slip
   237 ms  Bruno  order 7001, try 1: mail server doesn't answer
   347 ms  door   Timo comes in
   347 ms  Milo   Timo, order 7002: hello
   489 ms  Bruno  order 7001, try 2: mail server doesn't answer
   534 ms  Milo   Timo, order 7002: here's your slip
   582 ms  Bruno  order 7002, try 1: no such address
   691 ms  door   Elif comes in
   691 ms  Milo   Elif, order 7003: hello
   832 ms  Bruno  order 7002, try 2: no such address
   880 ms  Milo   Elif, order 7003: here's your slip
   929 ms  Bruno  order 7003, try 1: receipt sent
   975 ms  Bruno  order 7001, try 3: receipt sent
 1,284 ms  Bruno  order 7002, try 3: no such address
 1,290 ms  Bruno  order 7002, try 3: receipt failed
7001 Hanna confirmed, receipt sent
7002 Timo  confirmed, receipt failed  <- the page of this order shows the receipt, and support gets a note
7003 Elif  confirmed, receipt sent
```

Hanna's receipt needed three tries, and all she would have noticed is a mail that came a little later. Timo's address doesn't exist, so his order says "failed" where he and the support desk can see it. Elif's errand didn't have to wait for either of them, because a pause isn't a place at the front of the line.

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | Lose promised orders, save one, and stop a shop with its statistics -->
**Hand out the slip first.** This is the program of [Honest Moment](#sm-14), and its output is there. Change the 100 to 1,000 and more promises are lost. Then say what a customer with a lost order would see in *your* shop.

```python
"""When is a 202 honest? Run: python3 accept.py   A server says "202" for each order and is killed in the middle
(SIGKILL: the system ends it at once, it can't save anything any more).
memory: 202 after appending to a list, saved to disk in groups of 100.   commit: 202 after the COMMIT of its own row."""
import os, signal, sqlite3, subprocess, sys, tempfile

def server(mode, path):
    db = sqlite3.connect(path, isolation_level=None)
    db.execute("CREATE TABLE inbox(order_id INTEGER PRIMARY KEY)")
    waiting = []
    for order in range(1, 10_001):
        if mode == "commit":
            db.execute("INSERT INTO inbox VALUES (?)", (order,))      # autocommit: durable against a dead process
        else:
            waiting.append((order,))
            if len(waiting) == 100:
                db.execute("BEGIN"); db.executemany("INSERT INTO inbox VALUES (?)", waiting); db.execute("COMMIT")
                waiting.clear()
        sys.stdout.write(f"202 {order}\n"); sys.stdout.flush()                                 # the promise to the customer

def crash(mode, after):
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "inbox.db")
        p = subprocess.Popen([sys.executable, __file__, mode, path], stdout=subprocess.PIPE, text=True)
        promised = set()
        for line in p.stdout:
            if not line.endswith("\n"): break                           # killed in the middle of a word: nobody could read it
            promised.add(int(line.split()[1]))
            if len(promised) == after: p.send_signal(signal.SIGKILL)  # what is still in the pipe was promised too
        p.wait()
        kept = {r[0] for r in sqlite3.connect(path).execute("SELECT order_id FROM inbox")}
    print(f"{mode:7} promised {len(promised):5}  kept {len(kept):5}  promised and lost {len(promised - kept):3}"
          f"  kept without promise {len(kept - promised):2}")

if len(sys.argv) == 3: server(sys.argv[1], sys.argv[2])
else:
    for mode in ("memory", "commit"):
        for after in (250, 777, 1234): crash(mode, after)
```

**Kill the shop while Bruno is on his way.** `BOOK` tells the shop to keep its book in a folder that outlives it. Then a new Bruno opens the same book.

```python
# Break it, 3: the whole shop is killed while Bruno is on his way. Then a new Bruno opens the same book.
import os, subprocess, sys, tempfile, threading

keep = tempfile.TemporaryDirectory()
os.environ["BOOK"] = keep.name
shop, seen = subprocess.Popen([sys.executable, "step3.py", "slow"], stdout=subprocess.PIPE, text=True), ""
while not ("slip" in seen and "off to" in seen):                   # Hanna has her slip, and Bruno has left
    line = shop.stdout.readline()
    seen += line
    print("old shop", line, end="")
shop.kill(); shop.wait()
print("killed")

from step3 import *                                                # opens the book in the same folder
print("in the book:", book().execute("SELECT * FROM orders").fetchall())
threading.Thread(target=run_errands, name="Bruno", daemon=True).start()
wait_until_done()
print("in the book:", book().execute("SELECT * FROM orders").fetchall())
```

```text
$ python3 break3.py
old shop      5 ms  door   Hanna comes in
old shop      5 ms  Milo   Hanna, order 7001: hello
old shop    195 ms  Milo   Hanna, order 7001: here's your slip
old shop    199 ms  Bruno  order 7001: off to the post office
killed
in the book: [(7001, 'Hanna', 'confirmed', 'pending')]
     3 ms  Bruno  order 7001: off to the post office
    47 ms  Bruno  order 7001: receipt sent, crossed out
in the book: [(7001, 'Hanna', 'confirmed', 'sent')]
```

Hanna's receipt is sent by a program that never saw Hanna. If the first Bruno had already handed over the letter and died before crossing it out, she'd get two.

**Let a buffer fill up.** This is the program of [Full Buffer](#fb-15).

```python
# Break it, 2: work "on the side" that isn't. Each login leaves a note for a statistics service that is down.
import queue, sys, threading, time

notes, dropped = queue.Queue(maxsize=3), 0                         # room for three notes, and nobody takes them away

def login(name, careful):
    global dropped
    if not careful: notes.put(name)                                # full? put() waits. The word "queue" doesn't help
    else:
        try: notes.put_nowait(name)
        except queue.Full: dropped += 1                            # a lost note is counted, the login goes on
    print(f"  {name} is in", flush=True)

for careful in False, True:
    notes, dropped = queue.Queue(maxsize=3), 0
    print("put_nowait() and a counter:" if careful else "put():")
    people = [threading.Thread(target=login, args=(f"visitor {n}", careful), daemon=True) for n in range(1, 6)]
    for p in people: p.start(); time.sleep(0.01)
    time.sleep(0.5)
    print(f"  after half a second {sum(p.is_alive() for p in people)} of 5 still wait, {dropped} notes dropped")
```

Try `maxsize=0`, which means "no limit". Now nobody waits and nothing is dropped, until the memory of the server is full, and then everything in it is lost at once.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Three tasks: a sum, a signed call, and a short wait before the slip -->
**1. Black Friday (easy).** 116 orders/s and 11,600 requests/s arrive, a request takes 62 ms, there are 2,560 slots. Somebody has enlarged the mail pool to 50 lines. The mail server needs 500 ms. Does the shop fill up? From which delay on is the pool full, and how many lines would it need?

<details><summary>Answer</summary>

Yes. The pool sends 50 / 0.5 = 100/s, 116/s arrive, and 16/s pile up. Ordinary requests hold 11,600 × 0.062 = 719 slots, so 1,841 are free, and they last less than two minutes. After that 1 − 100/116 = 14 % of all requests are refused. A larger pool only moves the border, here by hardly anything, because there are more orders as well.

```python
# Exercise 1: Black Friday. 116 orders/s, 11,600 requests/s of 62 ms, a mail pool of 50, and a mail takes 500 ms.
rate, slots, pool, mail = 116, 40 * 64, 50, 0.5
free = slots - 11_600 * 0.062
sends = pool / mail
print(f"the pool sends {sends:.0f}/s, {rate - sends:.0f} orders/s pile up")
print(f"{free:.0f} free slots are gone after {(free - pool) / (rate - sends):.0f} s")
print(f"then {(1 - sends / rate) * 100:.0f} % of all requests are refused")
print(f"full from {pool / rate * 1000:.0f} ms per mail on, and 500 ms would need {rate * mail:.0f} connections")
```

```text
$ python3 answer1.py
the pool sends 100/s, 16 orders/s pile up
1841 free slots are gone after 112 s
then 14 % of all requests are refused
full from 431 ms per mail on, and 500 ms would need 58 connections
```

</details>

**2. The shop calls (medium).** Write the receiver of a webhook. It has to refuse a changed body and a message that's older than five minutes, and to recognize one that it knows already.

<details><summary>Answer</summary>

The time is part of the signed text. Otherwise somebody could take an old message and write a new time next to it. `compare_digest` takes equally long for every wrong signature, so its duration gives nothing away.

```python
# Exercise 2: "we'll call you". The shop signs a message, and the receiver checks it before it believes anything.
import hashlib, hmac, json

SECRET = b"whsec_opticians_only"                                   # both sides know it, nobody else

def sign(sent_at, body): return hmac.new(SECRET, f"{sent_at}.".encode() + body, hashlib.sha256).hexdigest()

def receive(header, body, now, seen):
    parts = dict(p.split("=") for p in header.split(","))
    if not hmac.compare_digest(sign(parts["t"], body), parts["v1"]): return "400 wrong signature"
    if abs(now - int(parts["t"])) > 300: return "400 older than 5 minutes"
    event = json.loads(body)["id"]
    if event in seen: return "200 known already"
    seen.add(event)                                                # a real receiver writes it into its book here
    return "200 written down"

body = b'{"id":"evt_1","type":"receipt.sent","data":{"order":7001}}'
header, seen = f"t=1798000000,v1={sign(1798000000, body)}", set()
print(f"POST /hooks HTTP/1.1\nHost: hanna.example\nContent-Type: application/json\nContent-Length: {len(body)}\n"
      f"Shop-Signature: {header}\n\n{body.decode()}\n")
print("first delivery     ", receive(header, body, 1798000002, seen))
print("the same again     ", receive(header, body, 1798000060, seen))
print("7001 made into 7002", receive(header, body.replace(b"7001", b"7002"), 1798000002, seen))
print("replayed next day  ", receive(header, body, 1798086400, seen))
```

```text
$ python3 answer2.py
POST /hooks HTTP/1.1
Host: hanna.example
Content-Type: application/json
Content-Length: 58
Shop-Signature: t=1798000000,v1=645b78c54cf4e6ea9fb9a40b36f9542945258d1050bd50d0529ef3c88237ba8e

{"id":"evt_1","type":"receipt.sent","data":{"order":7001}}

first delivery      200 written down
the same again      200 known already
7001 made into 7002 400 wrong signature
replayed next day   400 older than 5 minutes
```

</details>

**3. Wait a little (hard).** In the toy shop nobody draws a PDF, so a receipt is sent within about 50 ms, and a slip is a detour. After 205 ms there are 95 left until the limit of 300. Change `sell` so that it waits up to 90 ms for Bruno. If he's back by then, answer 200 and "sent", otherwise 202 and "pending". What does this cost when the mail server is slow, and would it work at Maré?

<details><summary>Answer</summary>

The errand is written down *before* the waiting begins, so giving up loses nothing. That's the difference to a call with a time limit.

```python
# Exercise 3: wait a little, then hand out the slip. Run: python3 answer3.py   and   python3 answer3.py slow
from step3 import *

def sell(order, name, patience=0.09):
    stock_and_card()
    write_down(order, name)
    until, db, receipt = time.perf_counter() + patience, book(), "pending"
    while receipt == "pending" and time.perf_counter() < until:
        time.sleep(0.01)
        receipt = db.execute("SELECT receipt FROM orders WHERE id = ?", (order,)).fetchone()[0]
    log(f"{name}: {'200' if receipt == 'sent' else '202'}, receipt {receipt}")

threading.current_thread().name = "Milo"
threading.Thread(target=run_errands, name="Bruno", daemon=True).start()
sell(7001, "Hanna")
wait_until_done()
```

```text
$ python3 answer3.py
   196 ms  Bruno  order 7001: off to the post office
   238 ms  Bruno  order 7001: receipt sent, crossed out
   246 ms  Milo   Hanna: 200, receipt sent
```

```text
$ python3 answer3.py slow
   203 ms  Bruno  order 7001: off to the post office
   298 ms  Milo   Hanna: 202, receipt pending
 1,005 ms  Bruno  order 7001: receipt sent, crossed out
```

The price: on a slow day each order holds its thread 90 ms longer, for nothing. At 46 orders/s that's 46 × 0.09 = 4.1 slots, and never more, because the patience has an end. At Maré it wouldn't work: PDF and mail take 190 ms, so nearly every order would wait 90 ms and then get the slip after all.

</details>

`python3 pool.py` prints the sums of Levels 2 and 3, and `python3 awaits.py` the four versions with `await`.

# Reference
Sentences to unlearn, the sums of the page, its words, and where the facts come from.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right, and what's true instead -->
| People say | True is |
|---|---|
| "Asynchronous is faster" | The work takes as long as before, or a little longer. The *answer* comes earlier, because it says less |
| "We use `await`, so we're asynchronous" | The thread is free, the customer isn't. Hanna waits 500 ms with and without it |
| "2,560 threads, so a slow mail server can't hurt us" | The smallest pool on the way decides. 20 lines are full from 435 ms on |
| "202 means it worked" | It means that somebody has promised to try. Whether the promise survives a crash depends on what's stored before it's sent |
| "The queue makes us reliable" | It hides a failure from the customer, and also from you. Without a counter and a person for failed work, nobody hears of it |
| "It's only statistics, it can't break anything" | On 25 November 2020 it stopped the logins of a cloud |
| "Then let's hand over everything" | A question whose answer you need stays a question. Over a queue it takes 35 ms instead of 20, and the thread waits all the same |
| "No answer from the bank means not paid" | It means unknown. Ask again with the same key, and tell the customer not to pay twice |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The five sums and the words of this page -->
| Sum | Formula | Here |
|---|---|---|
| Threads that wait | arrivals per second × time of the call | 46 × 0.8 = 36.8 |
| Border of a pool | lines / arrivals per second | 20 / 46 = 435 ms |
| Time until the shop is full | (free slots − lines) / (arrivals − lines / time of the call) | 2,255 / 21 = 107 s |
| Chance that all answer | chance of one, to the power of the number of calls | 0.999⁷ = 99.302 % |
| Time until a buffer is full | size / bytes per second | 32,768 / 920 = 36 s |

| Word | Meaning | In the shop |
|---|---|---|
| **Asynchronous** | the caller goes on, the result comes later or never | the errand in the book |
| **Correlation identifier** | a number that connects an answer to its question | the name on the cup |
| **Durable** | stored so that a crash can't take it away | written in the book, not in the head |
| **Outbox** | a table for jobs, filled in the same transaction as the data | the order book |
| **Polling** | asking again and again | coming by every day |
| **Pool** | a fixed number of lines that are lent out | the windows at the post office |
| **Slot** | room for one request at a time | an assistant |
| **Synchronous** | the caller stands still until the answer is there | Milo at the post office |
| **Temporal coupling** | both sides have to work at the same moment | the accountant is closed on Mondays |
| **Webhook** | a request that a server sends to tell you something | the shop calls Hanna |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9110, HTTP Semantics, June 2022, sections 10.2.2, 10.2.3 and 15.3.3 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r2"></a>2 | RFC 7240, Prefer Header for HTTP, June 2014, sections 4.1 and 4.3 [link](https://www.rfc-editor.org/rfc/rfc7240.txt) | `read` |
| <a id="r3"></a>3 | Amazon Web Services, "Summary of the Amazon Kinesis Event in the Northern Virginia (US-EAST-1) Region", November 2020 [link](https://aws.amazon.com/message/11201/) | `read` |
| <a id="r4"></a>4 | GitHub, "October 21 post-incident analysis", 30 October 2018 [link](https://github.blog/2018-10-30-oct21-post-incident-analysis/) | `read` |
| <a id="r5"></a>5 | Stripe, "Receive Stripe events in your webhook endpoint", read in December 2026 [link](https://docs.stripe.com/webhooks?locale=en-US) | `read` |
| <a id="r6"></a>6 | Apache Kafka 4.4.0, `ProducerConfig.java` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/clients/producer/ProducerConfig.java) | `read` |
| <a id="r7"></a>7 | Python 3.15 manual, `socket`, `getdefaulttimeout`, which `smtplib` uses [link](https://docs.python.org/3/library/socket.html) | `read` |
| <a id="r8"></a>8 | Angus Mail, properties of the SMTP provider [link](https://eclipse-ee4j.github.io/angus-mail/docs/api/org.eclipse.angus.mail/org/eclipse/angus/mail/smtp/package-summary.html) | `read` |
| <a id="r9"></a>9 | JEP 444, Virtual Threads, 2023 [link](https://openjdk.org/jeps/444) | `read` |
| <a id="r10"></a>10 | Celery 5.7.0, user guide, Tasks [link](https://raw.githubusercontent.com/celery/celery/v5.7.0/docs/userguide/tasks.rst) | `read` |
| <a id="r11"></a>11 | SQLite, PRAGMA statements, `synchronous` [link](https://www.sqlite.org/pragma.html) | `read` |
| <a id="r12"></a>12 | Python 3.15.3 manual, "Developing with asyncio" [link](https://raw.githubusercontent.com/python/cpython/v3.15.3/Doc/library/asyncio-dev.rst) | `read` |
| <a id="r13"></a>13 | Stripe, "How PaymentIntents and SetupIntents work", read in December 2026 [link](https://docs.stripe.com/payments/paymentintents/lifecycle) | `read` |
| <a id="r14"></a>14 | Gregor Hohpe, "Starbucks Does Not Use Two-Phase Commit", November 2004 [link](https://www.enterpriseintegrationpatterns.com/ramblings/18_starbucks.html) | `read` |
| <a id="r15"></a>15 | Cloudflare, "Cloudflare incident on November 14, 2024, resulting in lost logs" [link](https://blog.cloudflare.com/cloudflare-incident-on-november-14-2024-resulting-in-lost-logs/) | `read` |
| <a id="r16"></a>16 | Apache Kafka 4.4.0, `min.insync.replicas` in `TopicConfig.java`, its default in [`ServerLogConfigs.java`](https://raw.githubusercontent.com/apache/kafka/4.4.0/server-common/src/main/java/org/apache/kafka/server/config/ServerLogConfigs.java) [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/common/config/TopicConfig.java) | `read` |
