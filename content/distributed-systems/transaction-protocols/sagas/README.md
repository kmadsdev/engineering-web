<!-- AD-08.71 | deep | M -->
# Sagas
`AD-08.71` [Distributed Systems](../../README.md) › Distributed Transactions › Transaction Protocols · about 67 minutes

The hotel is booked, the card is charged, and the flight is full. No single "undo" reaches three companies, so somebody has to walk back, step by step, and pay for it here and there. A saga is a plan that knows its own way back. It sits behind trips, orders, money transfers and the setting up of servers, wherever one piece of work crosses several databases. After this page you can write one that survives a power cut at any point, and you can say when not to.

**Needs**: [Partial Failure](../../failure-models/partial-failure/README.md), [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md). **Leads to**: [Orchestration vs Choreography](../../../system-design/event-patterns/orchestration-vs-choreography/README.md), [Transactional Outbox](../transactional-outbox/README.md), [Try-Confirm-Cancel (TCC)](../try-confirm-cancel/README.md), [Payment State Machines](../../../internet-platforms/money-movement/payment-state-machines/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Washtub in the Kitchen</a></td><td>Why the step that nobody can take back must not come first</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Way Back</a></td><td>What "undo" means when others have already done their part</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">List on the Refrigerator</a></td><td>How somebody else can go on where you were interrupted</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Bathroom to Trip</a></td><td>The same kind of plan, inside a computer</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Saga Execution -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Saga Execution</h3>
    <h8>One yes at a time</h8></td>
    <td nowrap><code>SE-05</code></td><td><a href="#se-05">Local Transactions</a></td><td>Why no lock can be held across four companies</td></tr>
    <!-- Compensation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Compensation</h3>
    <h8>The way back</h8></td>
    <td nowrap><code>CO-06</code></td><td><a href="#co-06">Compensating Actions</a></td><td>What each step leaves behind, from fees to emails</td></tr>
    <tr><td nowrap><code>CO-07</code></td><td><a href="#co-07">Step Order & Pivot</a></td><td>Which step goes first, and what a wrong order costs</td></tr>
    <!-- Saga Execution -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Saga Execution</h3></td>
    <td nowrap><code>SE-08</code></td><td><a href="#se-08">Orchestration Code</a></td><td>How a saga looks when a finished engine keeps the log</td></tr>
    <tr><td nowrap><code>SE-09</code></td><td><a href="#se-09">Saga, 2PC or One Database</a></td><td>When a saga is the wrong tool</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 29 minutes</td></tr>
    <!-- Saga Log -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Saga Log</h3>
    <h8>Notes that survive a crash</h8></td>
    <td nowrap><code>LG-10</code></td><td><a href="#lg-10">Trip 311 in Slow Motion</a></td><td>The whole trip forward and back, with the log after every step</td></tr>
    <tr><td nowrap><code>LG-11</code></td><td><a href="#lg-11">Saga Log</a></td><td>What a note holds, and the same notes in a real engine</td></tr>
    <tr><td nowrap><code>LG-12</code></td><td><a href="#lg-12">Crash Recovery</a></td><td>Restart, and the call that may have happened already</td></tr>
    <tr><td nowrap><code>LG-13</code></td><td><a href="#lg-13">1,000 Power Cuts</a></td><td>What the note before the call is really good for</td></tr>
    <!-- Compensation Trouble -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Compensation Trouble</h3>
    <h8>When the way back goes wrong</h8></td>
    <td nowrap><code>CT-14</code></td><td><a href="#ct-14">Early Cancellation</a></td><td>A cancellation that overtakes its own booking</td></tr>
    <tr><td nowrap><code>CT-15</code></td><td><a href="#ct-15">Stuck Compensation</a></td><td>Tries, pauses, and the list that a person must read</td></tr>
    <!-- Isolation -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Isolation</h3>
    <h8>What other trips see in the middle</h8></td>
    <td nowrap><code>IA-16</code></td><td><a href="#ia-16">Lost Updates, Dirty & Fuzzy Reads</a></td><td>Three ways in which trips disturb each other, with a cure for each</td></tr>
    <!-- Operation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Operation</h3>
    <h8>Running a thousand an hour</h8></td>
    <td nowrap><code>OP-17</code></td><td><a href="#op-17">In-Flight Sagas</a></td><td>How many are open, which are stuck, and what an outage does</td></tr>
    <tr><td nowrap><code>OP-18</code></td><td><a href="#op-18">Saga Versioning</a></td><td>New code, and trips that started yesterday</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>From one database to many companies</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Princeton, 1987</a></td><td>What sagas were invented for, and what was already known then</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Netflix's Deployments, 2025</a></td><td>A saga framework of one's own, and what replaced it</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Uber's Fulfillment Platform, 2021</a></td><td>Why a company moved from sagas back to transactions</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 13 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From a plan to an engine</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Way There & Way Back</a></td><td>Step 1 and 2: four companies, then their compensations</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Log & Power Cut</a></td><td>Step 3: notes on disk, and a restart that goes on from them</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Marker & List for a Person</a></td><td>Step 4 and 5: cancellations that come too early, and refunds that fail</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Break It</a></td><td>Email first, and a note that comes too late</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>Four tasks from easy to hard, with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">What People Get Wrong</a></td><td>Ten sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Formulas & Glossary</a></td><td>The sums of this page, and its words</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A new bathroom, four companies and a cracked tub. No computer needed.

<a id="id-01"></a>
## `ID-01` Washtub in the Kitchen
<!-- The Idea | A scene | Why the step that nobody can take back must not come first -->
Imani and Klaus want a new bathroom. Four things have to happen, and four companies do them:

- a **plumber** comes on Friday at 8:00 and connects everything,
- a **shower cabin** is rented and stands in the yard meanwhile. That company comes to their street on Tuesdays and Saturdays,
- the **new tub** is delivered on Wednesday,
- on Thursday the **old tub** is torn out and goes into the container.

The four don't know each other. Each says yes for itself, and from that moment its yes counts. Nobody can say to all of them: "Hold everything until I'm sure."

![A bathroom in the middle of its renovation: bare walls with patches of filler, a white bathtub, pipe ends without taps, a crumpled dust sheet and a ladder](./figures/bathroom.jpg)
*Figure 1: The tub is in, and the pipe ends above it have no taps. Nobody bathes here tonight. Look at how many trades have been here, and how many still have to come. Photo: Andrew Napier, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Bathroom_renovations_IMG_1389_%283666423869%29.jpg). Scaled down.*

Klaus's sister Britta did the same last year, in another order. Her tear-out team had time on Monday, so the old tub went first.

![Britta has the old tub torn out on Monday. On Wednesday the new one comes with a crack, and the next one takes five weeks. The old tub is scrap, and four people wash in a washtub in the kitchen](./figures/washtub.svg)
*Figure 2: The crack wasn't her fault. The five weeks with a washtub came from the order of the steps.*

A plumber can be canceled. A tub in the container can't be put back. Britta had done the one thing that has no way back while something could still go wrong.

<a id="id-02"></a>
## `ID-02` The Way Back
<!-- The Idea |  | What "undo" means when others have already done their part -->
Imani asks each company one question more than Britta did: **"And if I have to call it off?"**

| Step | If it has to go back |
|---|---|
| Plumber, booked for Friday | costs 80, because he keeps the morning free |
| Shower cabin, 15 a day | is picked up on Saturday at the earliest: four days, 60 |
| New tub | a tub with a crack goes back free of charge |
| Tear-out | **no answer** |

The step without an answer goes to the end. Only the plumber's work on Friday comes after it, and he has promised that. Then Wednesday comes, and with it a tub with a crack. The next one takes five weeks, as it did for Britta.

![Imani has booked the plumber and the cabin. On Wednesday the new tub has a crack. Klaus sends the cabin back for 60 and cancels the plumber for 80. The old tub is still in use](./figures/wayback.svg)
*Figure 3: The same crack, and another ending. They go back through the list, the latest step first.*

They've paid 60 + 80 = 140 and have nothing to show for it. Going back doesn't mean "as if nothing had happened". The cabin did stand in the yard, the plumber did turn somebody else away for Friday. **Each step back is a new deed that makes up for an old one**, and some of it stays.

Why don't they simply wait for the tub, and call the others afterward? They could, and it would have saved the 140. But the plumber's next free Friday may be weeks away. Going one careful step at a time costs time, and going ahead costs money when it fails. That's a choice, and Imani made it with the prices in front of her.

<a id="id-03"></a>
## `ID-03` List on the Refrigerator
<!-- The Idea |  | How somebody else can go on where you were interrupted -->
Imani keeps a list on the refrigerator, with a habit that looks fussy. She writes **before** each call what she's about to do, and after it what came of it.

On Monday at 10:05 she writes "plumber: calling". She dials, and at 10:06 the hospital where she works rings on the other line. She has to run, and nobody can reach her for hours. At 11:00 Klaus stands before the list.

![At 10:05 Imani writes: plumber, calling. Then she's called away. Klaus finds the line without an answer. He asks the plumber for the booking under Imani's name and finds it: Friday 8:00. He completes the line](./figures/fridge.svg)
*Figure 4: The line doesn't tell him what happened. It tells him where to ask.*

Did she reach the plumber? If Klaus thinks "surely she did", there may be no plumber on Friday. If he thinks "surely not" and orders one, there may be two. So he calls and says: "It's about the booking for Imani, the bathroom. Do you have it? If not, please take it down now." Whatever the answer, afterward there's exactly one.

Two things made this possible. The line was there **before** the call, so Klaus knew that something might be open. And the booking had **a name that's always the same**, so asking twice didn't make two of it.

What if she only wrote things down after a call? As long as they still want the bathroom, Klaus would see "no plumber yet" and call him, and under the same name nothing bad would come of it. But suppose that they have to call everything off that very hour. Klaus cancels what's on the list. The plumber isn't on it, and on Friday at 8:00 he rings the bell.

<a id="id-04"></a>
## `ID-04` From Bathroom to Trip
<!-- The Idea |  | The same kind of plan, inside a computer -->
You book a trip on a travel site and press one button. Behind it stand four companies again: a hotel, the bank of your card, an airline, and a service that sends the email "Your trip is booked". Each has its own computers and its own records. The room is taken, 480 are charged, and the airline says: full.

![The travel site at the bottom, four companies above. The hotel and the card said yes, the flight says no, the email isn't sent. The travel site refunds the card, then cancels the hotel](./figures/computers.svg)
*Figure 5: The full flight is the tub with the crack. The travel site does what Klaus did: the latest step first, then the one before.*

The four companies have their counterparts. The **hotel** is the plumber: booked, and canceled for a fee. The **card** is the shower cabin: it can be sent back, and that costs something too. The **flight** is two things in one, the new tub that may have a crack and, once the ticket is bought, the old tub in the container. The **email** is the plumber's work on Friday: it comes last, and nothing stands in its way any more.

You see "Sorry, no trip", and on your card statement 480 out and 480 back. The site has paid the hotel's fee.

And if there had been a seat? Then the site would have bought the ticket, and this airline doesn't take tickets back. That's the torn-out tub, so the ticket comes after everything that can still say no. The email comes last of all. Nobody can fetch it back from your inbox either, and by then there's nothing left that could make it wrong.

| Word | In the scene | In plain words |
|---|---|---|
| **Step** | the plumber's yes | a piece of work that one company does and that counts at once |
| **Saga** | the plan with four steps, and the way back for each | a chain of steps that ends in one of two ways: all done, or all made up for |
| **Compensation** | canceling the plumber, for 80 | a new action that makes up for an earlier one |
| **Point of no return** (**pivot**) | tearing out the old tub (for the trip: buying the ticket) | the step after which the plan only goes forward |
| **Log** | the list on the refrigerator | the notes from which somebody else can go on |
| **Key** | "Imani, the bathroom" | a name for one piece of work, the same at every try |

**Where the picture stops being true.** Klaus can think. If the plumber is sick, he finds another one. A program does only what its plan says, so every "and if ..." has to be written down beforehand. And when Imani is called away, her phone call ends. When a computer stops in the middle, the request that it has already sent goes on without it: the hotel books the room, and nobody's there to hear the yes. Level 3 shows what that leads to.

**Where you've met it.** A bank statement with a charge and, days later, the same amount as a refund. The hotel that writes "free cancellation until Thursday, one night after that". The shop that says "Thanks for your order" at once and "Sorry, sold out" in the evening.

**In one breath**: when several companies have to act together and nobody can hold them all, each does its part for good, and for every part there's an agreed way to make up for it. You note each step before you take it, so that anyone can finish the job or walk it back. The step that can't be made up for comes after everything that can still say no.

Who keeps this list when a thousand people an hour book a trip?

# Level 2: How it works
A thousand bathrooms an hour, so to speak. The travel site sells 1,000 trips in a busy hour, and each one goes through the same four companies. A program holds the list now. Trip 311 is the one whose flight is full.

These words come up from here on:

- A **service** is a program that runs all the time and does one job for others. Hotel, card, flight and email are four services, and the **trip service** plays Imani and Klaus: it holds the plan and makes the calls.
- A **call** is one request and its answer. **ms** is a thousandth of a second.
- A **database** keeps records safely on disk. A **transaction** is a group of changes in one database that happen together or not at all, and **commit** is the moment from which they count and others can see them.
- To **compensate** a step is to run its way back.
- A **row** is one record in a database, for example "Hotel Alba, April 17: 5 rooms free". A **lock** keeps others away from a row while somebody is working on it.
- An operation is **idempotent** if doing it twice leaves the same as doing it once. Here a **key** makes it so: the hotel writes down the keys that it has seen, and a second request with `trip-311/hotel` gets the first answer again.
- A **crash** is a program that stops in the middle, for whatever reason.

![The trip service with its saga log. Below it four services: hotel, card, flight and email, each with a book of its own](./figures/parts.svg)
*Figure 6: Five databases, and no transaction covers two of them. The numbers are the steps below. The log belongs to the trip service alone.*

This is the way of a trip when all is well:

1. The trip service writes into its log: trip 311 begins, hotel: call.
2. It calls the hotel with the key `trip-311/hotel`. The hotel commits the room in its own database and says yes.
3. The trip service notes the yes, and then "card: call".
4. The card is charged, and its yes is noted too.
5. The flight's ticket is bought, with the same two notes around the call. From here on there's no way back.
6. The email goes out. If it fails, it's tried again until it works.
7. The trip service notes: finished.

If one of the first three says no, the trip service goes back through its log and compensates every step that said yes, the latest first.

## Reference trip
| Parameter | Value | Origin |
|---|---|---|
| Trips | 1,000 in a busy hour | set |
| Steps | hotel, card, flight, email, one after the other | set |
| One call | 300 ms: 20 there, 260 of work, 20 back | set |
| One cancellation or refund | 100 ms: 20 there, 60 of work, 20 back | set |
| The hotel has no room | 1 trip in 200 | set |
| The card is declined | 1 in 100 | set |
| The flight is full | 1 in 50 | set |
| Price of the trip, charged to the card | 480.00 | set |
| Giving the hotel back | 20.00, the hotel keeps it | set |
| Giving the charge back | 7.45, the card company's fee isn't returned | set |
| Giving the ticket back | not possible, 200.00 are lost | set |
| A small transaction holds its row for | 10 ms | set |
| A trip that goes well | 4 x 300 = 1,200 ms | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

The flight plays two parts at once. It says no more often than the others, like the tub that may have a crack. And its yes can't be taken back, like the tear-out. Behind it comes only the email, which has no reason to say no.

<a id="se-05"></a>
## `SE-05` Local Transactions
<!-- Saga Execution | One yes at a time | Why no lock can be held across four companies -->
Inside one database, "all or nothing" is a solved problem: the database holds [locks](../../../data-storage/isolation-locking/two-phase-locking/README.md), keeps a log, and takes everything back if something fails. A hotel, a bank and an airline don't share a database, and none of them lets a travel site lock its records. What would the hotel do with a room that a stranger's program locked before it crashed?

So a saga cuts the big transaction into small ones. Each step is one **local transaction** in one database. It commits at once and lets go of its locks at once.

| What a transaction in one database promises | What a saga keeps of it |
|---|---|
| **Atomic**: all or nothing | in the end, by compensation. In between, a part is done |
| **Consistent**: the rules hold | each step keeps the rules of its own database. Rules across databases hold only at the end |
| **Isolated**: nobody sees the middle | **no**. The room is gone for everybody, 620 ms before trip 311 learns that it won't need it |
| **Durable**: what's committed stays | yes, in each database |

The 620 ms are 900 - 280: the hotel commits at 280 ms, and the flight's no is back at 900 ms. The third row is the price of the whole idea, and [Lost Updates, Dirty & Fuzzy Reads](#ia-16) shows who pays it. **calc**

The trip service has a small problem of the same kind: its log and the message that it sends are in different places too. Many services send their messages through a **queue**, a program that keeps each message until somebody has dealt with it. Then the note may be saved and the message lost, or the other way round. [Transactional Outbox](../transactional-outbox/README.md) shows how to keep the two together. This page uses plain calls, and there the note before the call does that job.

Sources: [[1]](#r1)[[2]](#r2)

<a id="co-06"></a>
## `CO-06` Compensating Actions
<!-- Compensation | The way back | What each step leaves behind, from fees to emails -->
The plumber's 80 are the rule and not the exception: most compensations leave something behind. Hector Garcia-Molina and Kenneth Salem, who described sagas in 1987, put it that way from the start: a compensation undoes a step in its **meaning**, and doesn't necessarily bring the database back to what it was.

| Step | Compensation | What stays |
|---|---|---|
| Book the hotel | cancel under the same key | 20.00, and guests who heard "sold out" meanwhile |
| Charge the card | refund | 7.45, and two lines on the statement |
| Buy the ticket | none | 200.00 |
| Send the email | none. A second email can say sorry | two emails |

Real payment companies work like the second row. Stripe doesn't return its processing fee with a refund, and the customer sees the money about 5 to 10 business days later. For a card there's a better step than charging: a **hold** only reserves the amount, letting go of it leaves no charge, and the charge itself comes at the end. That last charge is a step of its own behind the pivot, repeated until it works. It has to come before the hold ends by itself, for online card payments typically after 7 days.

A good compensation has four properties:

- **It's written together with its step.** Whoever adds a step answers Imani's question in the same change.
- **It's idempotent**, because it'll be repeated after a crash.
- **It never says no for a business reason.** "Not refundable" is an answer for the plan, not for the way back. A compensation may fail for a while, and then it's tried again.
- **It names our key**, if the company accepts that, and not the number that the company gave. That number was in the answer, and the answer may be what got lost. If the company insists on its own number, repeat the first call with the same key to hear the number again, or search for the booking by our reference, and cancel then.

Must the way back run in reverse? Only where a later step leans on an earlier one: a parking space that was booked on the hotel's number has to go before the hotel. Refund and cancellation of trip 311 have nothing to do with each other, so they could run at the same time. Reverse order is the safe choice if you aren't sure.

Sources: [[1]](#r1)[[3]](#r3)[[4]](#r4)

<a id="co-07"></a>
## `CO-07` Step Order & Pivot
<!-- Compensation |  | Which step goes first, and what a wrong order costs -->
Britta's mistake was an order, and an order can be computed. Every plan has three zones:

1. **Steps that can go back**: hotel, card. They may say no.
2. **The pivot**: the flight. It may say no, and its yes is final.
3. **Steps that can be repeated until they work**: the email. They must not have a reason to say no.

Take the plan of trip 311: hotel, card, flight. The hotel says no in 1 of 200 trips, so it says yes with a chance of 0.995. The card says yes with 0.99. A trip loses money in two cases:

- **The hotel says yes and the card no** (0.01). The hotel keeps 20.00: 0.995 x 0.01 x 20.00 = 0.199.
- **Both say yes and the flight no** (0.02). Hotel and card keep 20.00 + 7.45 = 27.45: 0.995 x 0.99 x 0.02 x 27.45 = 0.541.

 Together that's 0.74 for each trip, 740 for 1,000 trips. **calc**

![Bars of what 1,000 trips lose for each of nine orders. Hold, hotel, flight: 394. Card, hotel, flight: 578. Hotel, hold, flight: 593. Hotel, card, flight: 740. The five orders in which something comes after the flight lose 970 to 3,125](./figures/order.svg)
*Figure 7: Whoever buys the ticket while something can still say no pays for it. The worst order loses four times as much as trip 311's. Computed by order.py from the reference trip.*

- **The flight goes last of the three**, because its way back is the dearest, although it says no most often.
- **Card before hotel** saves 162 for every 1,000 trips: the card is declined more often, and giving it back is cheaper.
- **Hold instead of charge** brings trip 311's 740 down to 593. With the hold in front of the hotel it's 394, and only the hotel's 20.00 are at stake.

"The step that fails most often goes first" is common advice. It's right as long as its yes can be taken back for little. For steps that don't depend on each other there's an exact rule. With p as the chance of a no, sort them by **cost of the way back x (1 - p) / p**, the smallest first. Card: 7.45 x 0.99 / 0.01 = 738. Hotel: 20.00 x 0.995 / 0.005 = 3,980. Flight: 200.00 x 0.98 / 0.02 = 9,800. That's card, hotel, flight, the best order without a hold. **calc** With other fees another order can win, so put in your own numbers: `python3 order.py 60` computes the table for a hotel that keeps 60.00.

<a id="se-08"></a>
## `SE-08` Orchestration Code
<!-- Saga Execution |  | How a saga looks when a finished engine keeps the log -->
Somebody has to hold the list. In an **orchestrated** saga one service does, here the trip service. In a **choreographed** one nobody does: the hotel announces "room taken", the card service hears it and charges, and so on. That can suit two or three steps. With more, it gets hard to say where trip 311 is right now. [Orchestration vs Choreography](../../../system-design/event-patterns/orchestration-vs-choreography/README.md) compares them. This page orchestrates.

You can write the log yourself, as Build your own does, or take a **workflow engine**: a program that keeps such logs for all your plans, repeats failed calls, and goes on after a crash. Temporal, AWS Step Functions and Camunda are three of them.

This is the heart of a trip booking from Temporal's own examples, shortened to its first step. It's written in Java. If you can't read that, look only at the three lines that begin with `String`, `saga` and `String`: make a key, note the way back, make the call.

```java
Saga.Options sagaOptions = new Saga.Options.Builder().setParallelCompensation(true).build();
Saga saga = new Saga(sagaOptions);
try {
  // addCompensation is added before the actual call to handle situations when the call failed
  // due to a timeout and its success is not clear.
  // The compensation code must handle situations when the actual function wasn't executed
  // gracefully.
  String carReservationRequestId = Workflow.randomUUID().toString();
  saga.addCompensation(activities::cancelCar, carReservationRequestId, name);
  String carReservationID = activities.reserveCar(carReservationRequestId, name);
  // ... the same three lines for the hotel and for the flight
} catch (ActivityFailure e) {
  // Ensure that compensations are executed even if the workflow is canceled.
  Workflow.newDetachedCancellationScope(() -> saga.compensate()).run();
  throw e;
}
```

The order of these three lines is the point. The way back is noted **before** the call. That's Imani at the refrigerator. The part after `catch` runs all the ways back that were noted.

**There's a trap in it.** `catch` runs only when the engine gives a call up, and with Temporal's defaults it never does: every error is tried again, without a limit. A "flight full" would be asked for ever, and the saga would never turn around. So the code that calls the airline has to mark a real no as final:

```java
throw ApplicationFailure.newNonRetryableFailure("flight full", "FlightFull");
```

An `activity` is a call to the outside, and the engine keeps the log of all of them.

**Other engines start from the other end.** In Step Functions the first error ends the whole run, unless the step has a `Retry` (three more tries by default) or a `Catch`, which is where the way back begins. Camunda 8 counts down from three tries by default, and then the plan stands still as an "incident" until somebody resolves it. So ask of every engine: after which error does my plan turn around?

Two settings are worth knowing. By default the compensations of this class run one after the other, in reverse, and `setParallelCompensation(true)` starts them together. One after the other, **a compensation that fails for good stops the rest**, unless you also set `setContinueWithError(true)`.

Sources: [[5]](#r5)[[6]](#r6)[[12]](#r12)[[20]](#r20)[[22]](#r22)[[23]](#r23)[[24]](#r24)

<a id="se-09"></a>
## `SE-09` Saga, 2PC or One Database
<!-- Saga Execution |  | When a saga is the wrong tool -->
Before you plan a way back, ask whether you need to leave the house at all. If trip, seat and payment lie in **one database**, one transaction does the work of this page in a few milliseconds, and there's no middle that anybody could see.

**Two-phase commit** (2PC) is the classic way to stretch one transaction over several databases. One program, the **coordinator**, first asks all of them: "Can you do it for certain?" Each one that says yes keeps its rows locked. When all have said yes, the coordinator tells them to commit. That's "hold everything until I'm sure", and it works only among databases that have agreed on it.

| | One database | [Two-phase commit](../two-phase-commit/README.md) | Saga |
|---|---|---|---|
| Who takes part | tables of one database | databases that have this two-step procedure built in, and trust one coordinator | anybody with "do it" and "make up for it" |
| Others see the middle | no | no | **yes** |
| Going back | the database does it | the databases do it | code that you write, for each step |
| The hotel's row "5 rooms free" is locked for | 10 ms | 750 ms | 10 ms |
| So this row takes at most | 100 trips a second | 1.33 a second | 100 a second |
| The coordinator crashes in the middle | the database cleans up | locks may stay until it's back | nothing is locked, and the trip stays half done until it's back |

For the 750 ms: the hotel locks the row for the last 10 ms of its work, from 270 ms on, and has to keep the lock. At 900 ms the flight answers. Then the coordinator asks all of them its question, which takes 100 ms like a cancellation, and its "commit" needs 20 ms to the hotel: 900 + 100 + 20 - 270 = 750 ms. One lock at a time makes 1,000 / 750 = 1.33 a second. **calc**

- **One database** if the data is yours and fits. Splitting it into services first and sewing it together with sagas afterward is the dear way round. [Uber's Fulfillment Platform](#rc-21) went back.
- **Two-phase commit** for a few databases of your own, close together, with short transactions.
- **A saga** if a foreign company takes part, if a step takes minutes, or if a person has to say yes in the middle.
- **[Try-Confirm-Cancel](../try-confirm-cancel/README.md)** if every partner can reserve first and confirm later. It's a close relative of the saga, in which each step starts as a hold.

A saga is also wrong where the middle must never be seen. Garcia-Molina and Salem give the example: a program takes money out of one account and puts it into another one two steps later. An audit in between finds some of it missing, unless the amount on its way is itself written into the database.

All of this assumes that the list survives. What if the trip service itself loses its power, between a call and its answer?

Sources: [[1]](#r1)

# Level 3: Under the hood
The power fails at the trip service now, again and again. These values join the reference trip:

| Parameter | Value | Origin |
|---|---|---|
| Writing one note into the log, on disk | 1 ms | set |
| Restart of the trip service after a power cut | 100 ms | set |
| A company that has received a request | finishes it, also when the caller is gone | set |
| A compensation that fails | is tried again after 1, 2, 4 ... seconds, at most every 100 | set, the default of Temporal |
| A trip on the list for a person waits | 8 hours | set |
| A refund never works | 1 in 500 | set |
| Computer of the printed runs | Apple M1 Max, macOS, Python 3 | |

<a id="lg-10"></a>
## `LG-10` Trip 311 in Slow Motion
<!-- Saga Log | Notes that survive a crash | The whole trip forward and back, with the log after every step -->
This is Imani's week in 1,100 ms: a day there is a call of 300 ms here. Monday is the hotel, Tuesday the card, Wednesday the flight that says no. Watch the log at the top. A word such as "call" or "undo" is written there before the request leaves.

![Slow motion of trip 311 in ten steps. The log at the top goes from begin through hotel yes, card yes and flight no to undone. Below, the hotel's room is taken and freed again, and the card is charged and refunded](./figures/slowmo.svg)
*Figure 8: For 800 ms the room is gone, and nobody but trip 311 knows why. The saga is over after 1,100 ms, but the customer sees the 480.00 again only days later. Times from the reference trip, without the notes of 1 ms each.*

| Time | What happens | The log says | Others can see |
|---:|---|---|---|
| 0 ms | note "hotel: call", then the request leaves | hotel call | nothing |
| 280 ms | the hotel commits | hotel call | the room is gone |
| 300 ms | the yes is back and noted, the request to the card leaves | hotel yes, card call | the room is gone |
| 580 ms | the card is charged | card call | 480.00 are gone too |
| 600 ms | yes noted, the request to the airline leaves | card yes, flight call | the same |
| 900 ms | the answer is no, the trip turns around | flight no, back, card undo | the same |
| 980 ms | the refund is accepted | card undo | a second entry: 480.00 on their way back |
| 1,000 ms | noted, the cancellation leaves | card undone, hotel undo | the room is still gone |
| 1,080 ms | the hotel commits the cancellation | hotel undo | the room is free |
| 1,100 ms | noted, the trip is over | hotel undone, undone | nothing is left but two fees |

The room was gone from 280 to 1,080 ms = 800 ms. **calc** The failed trip took 1,100 ms, almost as long as a good one with its 1,200.

Sources: [[4]](#r4)

<a id="lg-11"></a>
## `LG-11` Saga Log
<!-- Saga Log |  | What a note holds, and the same notes in a real engine -->
The list on the refrigerator has three columns: what, when, and what came of it. A saga log has a few more, and each of them answers a question that comes up after a crash.

| Field | For trip 311 | Which question it answers |
|---|---|---|
| trip | 311 | which saga? |
| n | 4 | in which order? Trip and n together are the primary key, so two engines can't both write note 4 |
| step | card | which call? |
| note | call, yes, no, undo, undone | how far did it get? |
| key | trip-311/card | under which name do I ask? It's built from trip and step, so it needs a column only if a try ever gets [a new key](#lg-12) |
| plan version | 1 | with which program did this trip start? |
| what the way back needs | 480.00 | how much do I give back? |

And these are the requests themselves, as Python's HTTP client writes them onto the line. The first one books, the second one cancels:

```text
$ python3 wire.py
POST /bookings HTTP/1.1
Host: hotel.example
Accept-Encoding: identity
Content-Length: 73
Idempotency-Key: "trip-311/hotel"
Content-Type: application/json

{"trip": 311, "city": "Lisbon", "night": "2026-04-17", "price": "260.00"}
-- 235 bytes

DELETE /bookings/by-key/trip-311%2Fhotel HTTP/1.1
Host: hotel.example
Accept-Encoding: identity
-- 101 bytes
```

Look at the last address. It names **our** key and not a booking number of the hotel, because the trip service may never have received one. `%2F` is the slash inside the key. The booking also carries what the hotel's people need, and nothing about the card or the flight.

**In a real engine** the notes look like this. Temporal keeps an **event history** for each run. These are two of the eleven events of a run with a single call, from the file that its own examples use for tests, with some fields left out:

```json
{ "eventId": "5",
  "eventTime": "2020-07-30T00:30:03.082421843Z",
  "eventType": "ActivityTaskScheduled",
  "activityTaskScheduledEventAttributes": {
    "activityId": "5",
    "activityType": { "name": "Activity" },
    "taskQueue": { "name": "hello-world" },
    "input": { "payloads": [ { "metadata": { "encoding": "anNvbi9wbGFpbg==" }, "data": "IlRlbXBvcmFsIg==" } ] },
    "startToCloseTimeout": "60s" } },
{ "eventId": "7",
  "eventType": "ActivityTaskCompleted",
  "activityTaskCompletedEventAttributes": {
    "result": { "payloads": [ { "metadata": { "encoding": "anNvbi9wbGFpbg==" }, "data": "IkhlbGxvIFRlbXBvcmFsISI=" } ] },
    "scheduledEventId": "5",
    "startedEventId": "6" } }
```

| Here | In Temporal's history |
|---|---|
| card: call | `ActivityTaskScheduled`, written before anybody makes the call |
| card: yes | `ActivityTaskCompleted`, which points back with `scheduledEventId` |
| card: no | `ActivityTaskFailed`, and only if the engine won't try again |
| the request's content | `data`, in base64. `IlRlbXBvcmFsIg==` is `"Temporal"`, and the result is `"Hello Temporal!"` |
| | `ActivityTaskStarted` is written only when the call has ended. While it's running, the history shows no start |

A run with one call has 11 events: 2 for beginning and end, 3 for the call, and 3 for each time the plan itself is asked for its next step, which is once more than there are calls. For n calls one after the other that's 2 + 3n + 3(n + 1) = 5 + 6n. Trip 311 makes five calls (hotel, card, flight, refund, cancellation), so 35 events. Temporal ends a run at 51,200 events, which is room for (51,200 - 5) / 6 = 8,532 calls. A Step Functions run of the kind "standard" ends at 25,000 events and after a year at the latest. **calc**

Sources: [[7]](#r7)[[8]](#r8)[[9]](#r9)[[10]](#r10)

<a id="lg-12"></a>
## `LG-12` Crash Recovery
<!-- Saga Log |  | Restart, and the call that may have happened already -->
Klaus stands before a line without an answer. After a restart the trip service stands there too, and has to act rightly without knowing what happened. Take the hotel's step. There are five places at which the power can fail:

| The power fails | Log | At the hotel | Going on: the same call, same key | Turning around: cancel by key |
|---|---|---|---|---|
| before the note | nothing | nothing | books the room | nothing to do |
| after the note, before the request | call | nothing | books the room | hotel notes "canceled" |
| while the hotel is working | call | room, in a moment | one room, one yes | **a race**, see [Early Cancellation](#ct-14) |
| while the yes is under way | call | room | the first yes once more | room is free |
| after the note "yes" | yes | room | next step | room is free |

In rows 2 to 4 the log says the same, and the hotel's state differs. The trip service can't tell them apart and doesn't have to: with the key, one and the same call is right in all three.

**Without a crash it's the same.** If the hotel's answer doesn't come within the time limit, or it says "I'm still working on that key", that isn't a no. The trip service waits and asks again with the same key.

**Keys grow old.** The first answer comes again only as long as the company still knows the key. Stripe may remove keys once they're at least 24 hours old, and after that the same request counts as new. So a trip that has been open for longer isn't simply sent again: first look up at the company what became of it.

**A key may also keep an error.** Stripe's API v1 saves the first answer to a key, errors of the kind "500, something broke here" included, and repeats it every time. Then asking again with the same key never helps. Look up what became of the request. If surely nothing did, try under a new key such as `trip-311/card/2`, and write that key into the log first.

**A no has to be kept as well.** Suppose that the first request is slow on its way. The second one overtakes it and hears "full", so the trip turns around. Then a seat becomes free, the first request arrives, and the ticket is bought after all. The marker doesn't help, because nobody cancels a step that said no. So the company keeps the first answer to a key, also a no, and gives it to every later request. If a company doesn't promise that, a no after a call without an answer isn't final: cancel that step by its key too, and look up a ticket before you give up on it.

When does it go on, and when does it turn around? **Going on** is the normal case, and [Garcia-Molina and Salem](#rc-19) call it forward recovery. **Turning around** is needed when a step has said no, or when the customer has left, or the trip has become pointless during a long outage.

And one step can't be turned around. If the log says "flight: call" without an answer, the ticket may be bought, and it can't be given back. So **an open pivot is asked again, never undone**. Its answer decides: yes means forward to the end, no means back.

There must be **one engine per trip**. A trip service that only paused for a minute may wake up while its successor is already at work, and one goes on while the other one turns around. The primary key (trip, n) stops the slower one at its next note, before its next call. [Exercise 2](#by-26) plays it. A call that the paused engine still sends out is harmless through its key if the successor goes on. If the successor has turned around, only the marker of [Early Cancellation](#ct-14) refuses it.

Sources: [[1]](#r1)[[21]](#r21)

<a id="lg-13"></a>
## `LG-13` 1,000 Power Cuts
<!-- Saga Log |  | What the note before the call is really good for -->
Is Imani's fussy habit worth it? A simulation cuts the power at 1,000 random moments of a trip in which every company says yes. It counts the trips that end wrong: something is booked twice, or something is left over that belongs to no trip. In brackets stands the exact share, over all moments.

```text
$ python3 kills.py
wrong trips after 1,000 power cuts      goes on        turns around
nothing written                        735 ( 75.0%)    735 ( 75.0%)
note after the call, new number       1000 (100.0%)   1000 (100.0%)
note after the call, same number         0 (  0.0%)    735 ( 75.0%)
note before the call, same number        0 (  0.0%)    163 ( 16.4%)
the same, and a marker                   0 (  0.0%)      0 (  0.0%)
```

![Bars for five ways to keep the log. Without a log 75 % end wrong. With a note after the call and a new number 100 %. With a note after the call and the same number 0 % if the restart goes on, 75 % if it turns around. With a note before the call 0 % and 16 %. With a marker as well 0 % and 0 %](./figures/kills.svg)
*Figure 9: The key alone is enough for a restart that only ever goes on. The note before the call pays off on the way back. Exact shares, computed by kills.py.*

- **Nothing written**: the trip is forgotten. It ends well only if the power fails during the last of four calls, because the request for the email is out by then. The rest is 3 of 4 = 75 %.
- **Note after the call, new number**: every time, one step happens twice. The power nearly always fails during a call, and a call that was sent gets done. If the restarted program sends it again under a new number, that's a second room.
- **Note after the call, same number**: going on is perfect. Turning around fails in 75 %: whatever was under way isn't on the list, so nobody cancels it. That's the plumber who rings on Friday.
- **Note before the call, same number**: much better, and still 16 % wrong when turning around. The next topic has the reason.
- **With a marker**: none.

So the usual reason, "write before the call or you'll do it twice", isn't quite right. The **key** protects against twice. The **note before the call** protects against leftovers on the way back. You need both, because every saga may have to turn around.

The model has its limits. Each trip loses its power once, all companies say yes, and the calls fill nearly all of the time. In a program that thinks for long between its calls, the first and third row look better.

<a id="ct-14"></a>
## `CT-14` Early Cancellation
<!-- Compensation Trouble | When the way back goes wrong | A cancellation that overtakes its own booking -->
Klaus finds a note, "plumber: calling", and calls everything off. "Nothing here under Imani", says the plumber, "so nothing to cancel." Both are happy. At noon his apprentice comes in with a slip from the answering machine: Imani, bathroom, Friday 8:00. He writes it into the book. Now a booking stands there for a bathroom that nobody wants, and nobody will ever cancel it.

![Two lanes, trip service and hotel. The booking leaves at 0 ms and is worked on until 280 ms. The cancellation leaves at 151 ms, and at 231 ms the hotel finds nothing to cancel. At 280 ms the booking is committed, and nobody hears its yes](./figures/overtake.svg)
*Figure 10: Each answer of the hotel is true at its moment, and together they leave a room that nobody pays for or uses. The distances between the lines aren't to scale.*

A booking takes the hotel 260 ms of work, a cancellation 60. So a cancellation that's sent soon after wins the race. When is soon? The restart takes 100 ms, the note 1, the way there and the work 80. The cancellation is checked 181 ms after the power cut, the booking is committed 280 ms after it was sent. If the power fails in the first 280 - 181 = 99 ms of a call, the cancellation comes too early. That can happen in two of the four calls, hotel and card: 2 x 99 / 1,208 = 16.4 %, the number from the table above. **calc**

**The cure is a marker.** When a cancellation arrives for a key that the hotel doesn't know, it writes the key down as canceled and then says "undone". When the booking comes, its key is already there, and it's refused. In SQL both sides try to insert the same primary key, and only one can be first. This runs in PostgreSQL and in SQLite:

```sql
-- the cancellation: leaves a marker, or turns a booking around
INSERT INTO work VALUES ('trip-311/hotel', 'canceled')
  ON CONFLICT (key) DO UPDATE SET state = 'undone' WHERE work.state = 'done'
  RETURNING state;
-- the booking: does nothing if the key is there, then looks. Anything but 'done' means no
INSERT INTO work VALUES ('trip-311/hotel', 'done') ON CONFLICT (key) DO NOTHING;
SELECT state FROM work WHERE key = 'trip-311/hotel';
```

The room itself is taken or given back **in the same transaction** as this row: taken only if the booking has inserted the row, given back only if the cancellation returns "undone". If no room is free, the booking turns its new row into "refused", and that no is kept. If it returns "canceled", it has only left a marker, and there's no room to give back. If it returns no row, it's a repeat. Whoever counts changed rows instead can't tell the first two apart, and frees a room that was never taken. If both arrive at once, the second waits for the first one's commit. PostgreSQL's stricter level "repeatable read" may then answer with a serialization error instead, and the transaction has to be run again.

![The same two lanes with a marker. At 231 ms the hotel writes canceled for the unknown key and says undone. At 280 ms the booking finds the marker, and the answer is no](./figures/marker.svg)
*Figure 11: The same race and the same winner. This time the loser finds a note from the winner, and no room is taken.*

Alibaba's Seata, a widely used library for such transactions, has exactly this as a table called `tcc_fence_log`, with the states tried 1, committed 2, rolled back 3 and **suspended 4** for the marker. It's switched off by default (`useTCCFence`), at least in version 1.5.1, which introduced it.

- **How long does a marker stay?** Longer than a booking can be under way. For a direct call that's minutes, for one that waits in a queue it's as long as the queue keeps its messages.
- **What if the company has no markers?** Then cancel, wait until the old request can't be alive any more, and cancel once more. Compare the books at night as well.

Sources: [[11]](#r11)

<a id="ct-15"></a>
## `CT-15` Stuck Compensation
<!-- Compensation Trouble |  | Tries, pauses, and the list that a person must read -->
And if the shower company's phone is dead when Klaus wants to send the cabin back? He tries again later, and in the meantime he cancels the plumber.

A forward step that fails has a way out: turn around. A compensation has none, so it's **tried again until it works**, with growing pauses (and with a new key if the old one has [kept an error](#lg-12)). With Temporal's defaults (1 second, doubled each time, at most 100) that makes 42 tries in the first hour: the first one, 7 more within 1 + 2 + ... + 64 = 127 seconds, then one every 100 seconds. There's no limit by default. **calc**

Some never work. A refund to a closed bank account comes back, at Stripe up to 30 days later, with the state `failed`. For cards that's rare. So a compensation can fail long **after** it has said yes, and the saga that ended as "undone" is open again.

That's why each saga system needs a list that a person reads, with everything needed to act:

| Field | Example |
|---|---|
| trip, step, key | 311, card, trip-311/card |
| what's owed, and to whom | 480.00 to the customer |
| tries, first and last answer | 5, "try later", "try later" |
| what the company says about the key today | "no refund found" |
| open since | Friday, 14:02 |
| what the person may do | try again, or note "paid back in another way" |

How long will the list get? In a busy hour 1,000 x 0.995 x 0.99 x 0.02 = 19.7 trips turn around at the flight. If one refund in 500 never works, that's 0.0394 an hour, or about one a day if every hour is busy. One a day is work for a person. Without the list, 0.0394 x 24 x 365 = 345 customers a year would still be owed 480.00 each. **calc**

**The rest goes on.** A refund that's stuck must not keep the hotel room. `step5.py` tries five times, writes "stuck", and cancels the hotel all the same.

Sources: [[4]](#r4)[[12]](#r12)

<a id="ia-16"></a>
## `IA-16` Lost Updates, Dirty & Fuzzy Reads
<!-- Isolation | What other trips see in the middle | Three ways in which trips disturb each other, with a cure for each -->
On Tuesday the neighbor asks the plumber for Friday. "Taken", he says, and she books somebody else. On Wednesday Klaus cancels, and on Friday the plumber sits at home. Nobody made a mistake. The neighbor saw the middle of somebody else's plan.

Sagas don't have the "isolated" of a transaction, so the classic disturbances between transactions come back, at full length:

```text
$ python3 anomalies.py
lost update  plain  5 rooms free, 1 of 5 is taken
lost update  cured  4 rooms free, 1 of 5 is taken
dirty read   plain  312 hears: sold out. Rooms left empty: 1
dirty read   cured  312 hears: wait, then booked. Rooms left empty: 0
fuzzy read   plain  customer pays 480, hotel charges 510
fuzzy read   cured  not booked, price is 510 now: ask the customer
```

**Lost update.** Trip 311 remembers "5 rooms free" and books. Trip 312 books too. Then 311 turns around and writes its 5 back, and 312's room is free for a second guest. Garcia-Molina and Salem warn of this very case with seats on a flight. *Cure*: a compensation adds or subtracts, it never restores: `free = free + 1`. But adding twice is one room too many, so it runs in the same transaction that turns the key's row from "done" to "undone", and only then.

**Dirty read.** 312 asks for the last room while 311 holds it, hears "sold out" and leaves. 311 turns around, and the room stays empty. *Cure*: a **semantic lock**. The room gets a third state next to free and taken: held. Whoever sees it knows that it isn't settled, and 312 hears "ask again in a moment". A shop does the same when it reserves stock for a cart instead of selling it.

**Fuzzy read.** Trip 313 shows its customer 480 at the start. Before it books, the price goes up to 510. *Cure*: **reread**. The booking carries the version that the customer saw, and the hotel refuses if it isn't the current one.

| Cure | What it costs | When it doesn't help |
|---|---|---|
| add and subtract | a check that it happens only once | for values that aren't sums, such as a name or an address |
| semantic lock (held) | others wait, here up to 800 ms | if the saga hangs. So each hold has an end, and that end comes later than the slowest normal trip |
| reread with a version | some trips stop and ask the customer | for steps at companies that take no version |
| first take, then give: whatever others can use is given only after the pivot, such as the old room when a trip is rebooked | the old room is blocked for longer | for what was taken: 312 still hears "sold out" |

These cures have names, in the order of the table: commutative update, semantic lock, reread value, pessimistic view. Microsoft's guide to sagas lists all four, and an early paper about such cures is the one by Frank and Zahle of 1998. A hold's end needs one more thought: if it runs out while the saga is still going forward, the next step has to notice, or two guests get the room.

Sources: [[1]](#r1)[[2]](#r2)[[13]](#r13)[[25]](#r25)

<a id="op-17"></a>
## `OP-17` In-Flight Sagas
<!-- Operation | Running a thousand an hour | How many are open, which are stuck, and what an outage does -->
How many trips are halfway at any moment? [Little's law](../../../reliability-performance/performance-laws/littles-law/README.md) says: trips per second times the average time that each one takes.

```text
$ python3 open_trips.py
average trip              1.19 s, open at any moment 0.33
stuck refunds             0.04 an hour, each waits 8 h: 0.32 more open trips
flight service down 600 s peak 167 open, 80,160.00 charged without a ticket
after the outage          127 still wait after 20 s, 57 after 60 s, none after 100 s
longest wait              627 s
turn around after 30 s    peak 8 open, 159 turned around for 4,364.55
one stuck call            42 tries in the first hour
```

In the busy hour a third of a trip is open on average, so most of the time none is. The stuck refunds of the last topic arrive 0.04 times an hour, and each waits 8 hours for a person: 0.04 x 8 = 0.32 more. **One stuck trip a day weighs almost as much as all the thousand an hour that go well.** So the number of open trips says little about the normal flow. Better alarms are these:

- **The age of the oldest open trip.** Normal is 1.2 s, so 60 s is worth a look.
- **The length of the list for people**, and the age of its oldest entry.
- **The share of trips that turn around.** Here it's 1 - 0.995 x 0.99 x 0.98 = 3.5 %. If it doubles, a partner has changed something. **calc**

Now the flight service goes down for ten minutes, and trips wait for it.

![A curve that rises in a straight line from 0 to 167 waiting trips within 600 seconds. When the flight service is back, it falls to 0 within 100 seconds](./figures/outage.svg)
*Figure 12: After ten minutes 167 customers have paid 480.00 each and don't know whether they'll fly. When the service is back, the pauses between two tries keep the last ones waiting for up to 100 seconds more. Simulated by open_trips.py, every 5 seconds, with 1,000 trips an hour spread evenly.*

1,000 trips an hour for 600 s are 167 trips, and 167 x 480.00 = 80,160.00. **calc** What can be done?

| Answer to the outage | Open after 10 minutes | Price |
|---|---:|---|
| wait until it's back | 167 | 167 customers without an answer, the unluckiest for 627 s |
| turn around after 30 s | 8 | 27.45 for each trip that turns around, 159 of them: 4,364.55 |
| stop selling after the first failures | a few, those already under way | trips that aren't sold |

The third one is a [circuit breaker](../../../reliability-performance/resilience-patterns/circuit-breaker/README.md) in front of step 1. It beats turning around: both lose the sales, but it pays no fees. It loses against waiting if your customers would rather wait than be refused. The second has a catch: only a trip that surely hasn't bought its ticket may turn around. "No connection" is such a case. A request that went out and got no answer isn't, and that trip has to wait and ask again.

<a id="op-18"></a>
## `OP-18` Saga Versioning
<!-- Operation |  | New code, and trips that started yesterday -->
Imani's list was written for a plan with a shower cabin. If Klaus works from a new plan without one, he'll never think of sending the cabin back. It isn't on his plan any more.

The same happens when a new version of the trip service starts while trips are open. The engine of this page walks back through its **plan**, and a step that's gone from the plan is never undone. [Exercise 4](#by-26) loses 480.00 that way.

- **Note the version with the trip**, and let each trip end with the plan it began with. The old plan stays in the program until the last old trip is over. How long that takes is told by the age of the oldest open trip.
- **Never rename a step, and never reuse a name.** The key is made of it.
- **In an engine that replays**, a change can stop a run altogether. Temporal runs the program again from the start and compares each call with its history. If the history says `ActivityA` and the new code calls `ActivityC`, the run fails with a nondeterminism error. In its Go library a branch keeps both:

```go
v := workflow.GetVersion(ctx, "Step1", workflow.DefaultVersion, 1)
if v == workflow.DefaultVersion {
    err = workflow.ExecuteActivity(ctx, ActivityA, data).Get(ctx, &result1)
} else {
    err = workflow.ExecuteActivity(ctx, ActivityC, data).Get(ctx, &result1)
}
```

[Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md) is the general form of this, and [Durable Execution](../../../apis-backend/correctness-patterns/durable-execution/README.md) has the replay in detail.

Sources: [[14]](#r14)[[15]](#r15)

<a id="rc-19"></a>
## `RC-19` Princeton, 1987
<!-- Real Cases | From one database to many companies | What sagas were invented for, and what was already known then -->
**What people saw.** Some transactions run for hours: the monthly statements of a bank, the claims of an insurance company. Meanwhile they hold their locks, and thousands of short ones wait behind them. The paper also quotes an analysis in which deadlocks grow with the fourth power of a transaction's size.

![A black metal box with two rows of white keys, red lamps above them, four numbered buttons, a key lock and a label of the maker Teleregister](./figures/reservisor.jpg)
*Figure 13: Airlines had the problem before they had databases. The Magnetronic Reservisor of 1952 was the first electronic reservations system of the industry, says the museum that shows it. Look at the red lamps above the keys and at the lock on the left. Photo: Z22, C.R. Smith Museum, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Magnetronic_Reservisor.jpg). Scaled down.*

**What was proposed.** Hector Garcia-Molina and Kenneth Salem of Princeton University cut the long transaction into steps T1, T2, T3, each with a compensation C1, C2. The system promises one of two courses: all steps, or the first few and then their compensations in reverse. Their example is an airline: a program that reserves seats on several flights needn't keep the first flight locked until it has the last one.

![Two rows. Above, 1987, one database: T1, T2, T3 fails, C2, C1. Below, today, a database per company: hotel, card, flight fails, refund, cancel](./figures/y1987.svg)
*Figure 14: Then it was about locks held for hours in one database. Today it's about companies that share no database at all.*

**What was already there.** Much of what this page builds stands in those eleven pages:

- **The note comes first.** Every saga command is recorded in the log before any action is taken.
- **Not everything can be undone.** Their example is a transaction that fires a missile. For a letter they advise a second letter that explains the problem.
- **A compensation can have a bug.** Then the system is stuck: it can neither go back nor finish. They recommend that a person repairs it, and say that this is "definitely not an elegant solution, but it is a practical one". The saga holds no locks meanwhile.

**What has changed.** They thought of one database that runs the steps and keeps the log. In between lies a network today, and with it came the lost answer, the key, and the cancellation that overtakes its booking.

In the language of the bathroom: others had already asked "and if it has to go back?" about single steps, and the paper names Jim Gray in 1981. These two made it a rule for the whole list, and let the system carry it out.

Sources: [[1]](#r1)[[16]](#r16)

<a id="rc-20"></a>
## `RC-20` Netflix's Deployments, 2025
<!-- Real Cases |  | A saga framework of one's own, and what replaced it -->
**What people saw.** At Netflix, the program Spinnaker puts new versions of other programs into service. About 4 % of these deployments failed because of a passing fault in a call to the cloud. Some deployments take days, and one fault in the middle meant starting again from the beginning.

**What happened inside.** Spinnaker has several parts. One of them, Orca, runs the plan of a deployment and asks another one, Clouddriver, to carry out its operations at the cloud provider. If a step in the middle failed, the earlier ones had to be rolled back, so the team built a saga framework into Clouddriver. In its own words that was a big step forward, also because a half-finished operation could be played again.

![Before: Orca asks one Clouddriver server, which does the steps and keeps their state. After: Orca asks Temporal, which keeps the history, and worker 2 goes on if worker 1 dies](./figures/netflix.svg)
*Figure 15: Before, the list died with the server that held it. After, it has a place of its own.*

**What made a passing fault hurt.** Clouddriver had its own, ever more complex code for trying again. And the state of a running operation was kept **by the one server that was carrying it out**. If that server crashed, the state was gone, and the caller waited until its time limit was over. The saga framework softened this for some operations, but it wasn't used for all cloud providers.

**What was changed.** The operations became Temporal **workflows**, plans written as code. Their history lies on the engine's servers, so any other **worker**, a program that runs such plans, can go on. The move made the team rewrite the steps to be idempotent, and that alone, says the report, repaired several older faults. Calls are repeated for up to two hours by default. The share of deployments that fail through such passing faults fell **from 4 % to 0.0001 %**, or from 1 in 25 to 1 in a million. The report doesn't say how much of that came from the longer repeating and how much from the history.

In the language of the bathroom: the list was in Imani's pocket, and when she was called away it went with her. Now it hangs on the refrigerator, and whoever passes by keeps calling for two hours.

Sources: [[17]](#r17)

<a id="rc-21"></a>
## `RC-21` Uber's Fulfillment Platform, 2021
<!-- Real Cases |  | Why a company moved from sagas back to transactions -->
**What people saw.** When a driver accepts an offer with several trips, the driver and all of these trips have to change together. At Uber they were kept by different services, on Cassandra and Redis. The developers found faults in production hard to trace and hard to explain.

**What happened inside.** The change ran as a saga. A coordinator sent "propose" to every trip and driver concerned. If all agreed, it sent "commit", otherwise "cancel". Between these steps, the report says, the system was inconsistent within itself.

```mermaid
sequenceDiagram
  participant C as Coordinator
  participant D as Driver record
  participant T as Trip records
  C->>D: propose
  C->>T: propose
  Note over D,T: from here on others<br/>see a mixture
  T-->>C: no
  C->>D: cancel
  C->>T: cancel
```
*Figure 16: Between the first message and the last, driver and trips tell different stories.*

**The cause.** Developers had to think up a compensation for every case, above all for failures of the system itself. In some cases a failed saga left records that didn't fit together, and that often needed a person to repair them. How many, the two reports don't say.

**What was changed.** Uber rebuilt the platform on Spanner, a database of [Google Cloud](../../../cloud/providers/google-cloud/README.md) that spreads its rows over many servers and still offers transactions over any of them. Driver and trips change in one transaction now, and the database takes it back if something fails. The price is named too: the steps of a transaction run one after the other, and each one is a call from Uber's own data centers to Google's cloud. So Uber built a part that bundles them.

**The rule.** All of these records belonged to one company. A saga is for the case in which you **can't** have one transaction, and Uber could.

In the language of the bathroom: if plumber, tub and cabin are all yours, don't phone around. Put them on one sheet of paper.

Sources: [[18]](#r18)[[19]](#r19)

# Build your own
Four companies, a plan and a power cut. You need Python 3.9 or later and nothing else. All files go into one folder: `step1.py` to `step5.py`, and the others under the names that stand behind `python3` in their outputs.

<a id="by-22"></a>
## `BY-22` Way There & Way Back
<!-- Build Your Own | From a plan to an engine | Step 1 and 2: four companies, then their compensations -->
**Step 1**, `step1.py`, is Britta's way of thinking: a plan that only knows forward.

```python
# Step 1: four companies and one plan. Nobody has thought about the way back.
class Company:
    def __init__(self, name, says_no=False):
        self.name, self.says_no, self.book = name, says_no, {}

    def do(self, trip):
        if self.says_no:
            return "no"
        self.book[trip] = "done"
        return "yes"

def forward(trip, plan):
    for company in plan:
        answer = company.do(trip)
        print(f"  {company.name:7} {answer}")
        if answer == "no":
            return company

def show(plan):
    print("  left:", ", ".join(f"{c.name} {t} {s}" for c in plan for t, s in c.book.items()))

if __name__ == "__main__":
    plan = [Company("hotel"), Company("card"), Company("flight", says_no=True), Company("email")]
    print("trip 311")
    forward(311, plan)
    show(plan)
```

```text
$ python3 step1.py
trip 311
  hotel   yes
  card    yes
  flight  no
  left: hotel 311 done, card 311 done
```

A room and a charge are left, for a trip that doesn't exist.

**Step 2**, `step2.py`, gives every company an `undo`, and walks back from the step that said no:

```python
# Step 2: every company gets a way back, and the plan is walked backward from where it stopped.
import step1

class Company(step1.Company):
    def undo(self, trip):
        self.book[trip] = "undone"          # a new entry over the old one. The row doesn't vanish
        return "undone"

def saga(trip, plan):
    stopped = step1.forward(trip, plan)
    if stopped:
        for company in reversed(plan[:plan.index(stopped)]):
            print(f"  {company.name:7} {company.undo(trip)}")
    return "undone" if stopped else "finished"

if __name__ == "__main__":
    for trip, full in (310, False), (311, True):
        plan = [Company("hotel"), Company("card"), Company("flight", full), Company("email")]
        print("trip", trip)
        print("  trip", saga(trip, plan))
        step1.show(plan)
```

```text
$ python3 step2.py
trip 310
  hotel   yes
  card    yes
  flight  yes
  email   yes
  trip finished
  left: hotel 310 done, card 310 done, flight 310 done, email 310 done
trip 311
  hotel   yes
  card    yes
  flight  no
  card    undone
  hotel   undone
  trip undone
  left: hotel 311 undone, card 311 undone
```

The rows say "undone". They haven't vanished, just as the two lines on the card statement stay.

<a id="by-23"></a>
## `BY-23` Log & Power Cut
<!-- Build Your Own |  | Step 3: notes on disk, and a restart that goes on from them -->
**Step 3**, `step3.py`, is the refrigerator. Every company gets a database file of its own, and the trip service gets one for its log. `point()` stands at each place where something has just been written to disk. With `die=6` the program stops there, as hard as if the power had failed: `os._exit` cleans nothing up.

```python
# Step 3: a log on disk. Without words it shows trip 311 with a power cut. Or: step3.py FOLDER TRIP [no] [back] [die=N]
#   no: the flight is full.  back: a restarted trip turns around if it still can.  die=N: power cut at point N
import os
import re
import sqlite3
import subprocess
import sys
import tempfile

PLAN = ["hotel", "card", "flight", "email"]
PIVOT = "flight"                            # its yes can't be taken back

class Point:                                # counts the places at which the power may fail
    left = 0
    def __call__(self):
        self.left -= 1
        if self.left == 0:
            os._exit(9)
point = Point()

def database(folder, name, table):
    db = sqlite3.connect(os.path.join(folder, name + ".db"), isolation_level=None)
    db.execute("CREATE TABLE IF NOT EXISTS " + table)
    return db

class Company:                              # each one has a database of its own
    def __init__(self, folder, name, says_no=False):
        self.name, self.says_no = name, says_no
        self.db = database(folder, name, "work (key TEXT PRIMARY KEY, state TEXT)")

    def do(self, key):
        if self.says_no:
            return "no"
        self.db.execute("INSERT INTO work VALUES (?, 'done') ON CONFLICT DO NOTHING", (key,))
        point()
        return "yes"

    def undo(self, key):
        self.db.execute("UPDATE work SET state = 'undone' WHERE key = ?", (key,))
        point()
        return "undone"

class Saga:
    open_notes = ("call", "yes", "undo")    # "call" without an answer is undone too: it may have happened

    def __init__(self, folder, trip, companies):
        self.trip, self.companies = trip, {c.name: c for c in companies}
        self.db = database(folder, "saga", "log (trip INT, n INT, step TEXT, note TEXT, PRIMARY KEY (trip, n))")
        self.log = self.db.execute("SELECT step, note FROM log WHERE trip = ? ORDER BY n", (trip,)).fetchall()

    def write(self, step, note):            # a second engine for this trip would use the same n, and fail here
        self.db.execute("INSERT INTO log VALUES (?, ?, ?, ?)", (self.trip, len(self.log) + 1, step, note))
        self.log.append((step, note))
        point()

    def last(self, step):
        return next((note for s, note in reversed(self.log) if s == step), None)

    def call(self, step, before, action):
        self.write(step, before)            # first the note, then the call
        answer = action(f"trip-{self.trip}/{step}")
        self.write(step, answer)
        return answer

    def run(self, turn=False):
        if self.last("trip") in ("finished", "undone"):
            return self.last("trip")
        if not self.log:
            self.write("trip", "begin")
        elif turn and self.last(PIVOT) is None and self.last("trip") == "begin":
            self.write("trip", "back")
        if self.last("trip") == "begin":
            for step in PLAN:
                if self.last(step) == "yes":
                    continue
                if self.last(step) == "no" or self.call(step, "call", self.companies[step].do) == "no":
                    self.write("trip", "back")
                    break
            else:
                self.write("trip", "finished")
                return "finished"
        for step in reversed(PLAN):
            if self.last(step) in self.open_notes:
                self.give_back(step)
        return self.close()

    def give_back(self, step):
        self.call(step, "undo", self.companies[step].undo)

    def close(self):
        self.write("trip", "undone")
        return "undone"

def main(Company=Company, Saga=Saga):
    words = sys.argv[1:]
    if len(words) < 2 or not re.fullmatch("[0-9]{1,9}", words[1]) or not all(re.fullmatch("no|back|die=[0-9]{1,3}", w) for w in words[2:]):
        sys.exit("usage: FOLDER TRIP [no] [back] [die=N]")
    os.makedirs(words[0], exist_ok=True)
    companies = [Company(words[0], name, name == "flight" and "no" in words) for name in PLAN]
    point.left = next((int(w[4:]) for w in words if w.startswith("die=")), 0)
    print("  trip", words[1], Saga(words[0], int(words[1]), companies).run("back" in words))

def demo(script, *lives):                   # starts the script once per life, and prints its log after each
    with tempfile.TemporaryDirectory() as folder:
        for number, words in enumerate(lives, 1):
            print(f"start {number}:", *words)
            print(subprocess.run([sys.executable, script, folder, "311", *words], stdout=subprocess.PIPE, text=True).stdout, end="")
            db = sqlite3.connect(os.path.join(folder, "saga.db"))
            print("  log:", ", ".join(f"{n} {step} {note}" for n, step, note in db.execute("SELECT n, step, note FROM log ORDER BY n")))
            db.close()
        for name in PLAN:
            db = sqlite3.connect(os.path.join(folder, name + ".db"))
            print(f"  book of {name:7}", *[" ".join(row) for row in db.execute("SELECT key, state FROM work")] or ["empty"])
            db.close()

if __name__ == "__main__":
    main() if len(sys.argv) > 1 else demo(__file__, ["no", "die=6"], ["no"])
```

```text
$ python3 step3.py
start 1: no die=6
  log: 1 trip begin, 2 hotel call, 3 hotel yes, 4 card call
start 2: no
  trip 311 undone
  log: 1 trip begin, 2 hotel call, 3 hotel yes, 4 card call, 5 card call, 6 card yes, 7 flight call, 8 flight no, 9 trip back, 10 card undo, 11 card undone, 12 hotel undo, 13 hotel undone, 14 trip undone
  book of hotel   trip-311/hotel undone
  book of card    trip-311/card undone
  book of flight  empty
  book of email   empty
```

Follow it in the log. The first start ends with "4 card call". From the log alone nobody can tell whether the card was charged. The second start writes "5 card call" and asks again with the same key, so there's one charge and not two. Then the flight says no, and lines 9 to 13 walk back.

To play by yourself, give it a folder and a trip, for example `python3 step3.py mytrips 312 die=9` and then the same without the last word. The rows stay in the folder.

<a id="by-24"></a>
## `BY-24` Marker & List for a Person
<!-- Build Your Own |  | Step 4 and 5: cancellations that come too early, and refunds that fail -->
**Step 4**, `step4.py`, closes the hole of [Early Cancellation](#ct-14). Only the company changes. It keeps the first answer to each key, also a no:

```python
# Step 4: a cancellation that comes first leaves a marker, and the booking that comes later is refused. A no is kept too.
import sys
import tempfile
import step3

class Company(step3.Company):
    def do(self, key):
        first = "refused" if self.says_no else "done"       # only the first answer to a key counts
        self.db.execute("INSERT INTO work VALUES (?, ?) ON CONFLICT (key) DO NOTHING", (key, first))
        step3.point()
        return "yes" if self.state(key) == "done" else "no"

    def undo(self, key):
        self.db.execute("INSERT INTO work VALUES (?, 'canceled') ON CONFLICT (key) DO UPDATE SET state = 'undone' "
                        "WHERE work.state = 'done'", (key,))
        step3.point()
        return "undone"

    def state(self, key):
        row = self.db.execute("SELECT state FROM work WHERE key = ?", (key,)).fetchone()
        return row[0] if row else "nothing"

if __name__ == "__main__" and len(sys.argv) > 1:
    step3.main(Company)
elif __name__ == "__main__":
    for step, kind in ("step3", step3.Company), ("step4", Company):
        with tempfile.TemporaryDirectory() as folder:
            hotel, key = kind(folder, "hotel"), "trip-311/hotel"
            print(step + ".py")
            print("  the cancellation arrives:", hotel.undo(key))
            print("  the booking arrives:     ", hotel.do(key))
            print("  in the hotel's book:     ", Company.state(hotel, key))
```

```text
$ python3 step4.py
step3.py
  the cancellation arrives: undone
  the booking arrives:      yes
  in the hotel's book:      done
step4.py
  the cancellation arrives: undone
  the booking arrives:      no
  in the hotel's book:      canceled
```

At the hotel of step 3 the room is booked although it was canceled. At the one of step 4 the marker is there first.

**Step 5**, `step5.py`, lets refunds fail. The pauses are only noted, so that you needn't wait for them:

```python
# Step 5: a cancellation that fails is tried again, and after five tries it lands on a list for a person.
import sys
import tempfile
import step3
import step4

class Card(step4.Company):
    bad = 0                                 # how many refunds in a row will fail
    def undo(self, key):
        if self.bad > 0:
            self.bad -= 1
            return "try later"
        return super().undo(key)

class Saga(step3.Saga):
    open_notes = step3.Saga.open_notes + ("try later", "stuck")
    tries, waits = 5, None                  # waits: the seconds that a real engine would sleep

    def give_back(self, step):
        self.waits = []
        for n in range(self.tries):
            if self.call(step, "undo", self.companies[step].undo) == "undone":
                return
            self.waits.append(min(2 ** n, 100))
        self.write(step, "stuck")           # and the next company gets its turn all the same

    def close(self):
        if any(self.last(step) == "stuck" for step in step3.PLAN):
            self.write("trip", "a person has to look")
            return "a person has to look"
        return super().close()

if __name__ == "__main__":
    for bad in 2, 9:
        with tempfile.TemporaryDirectory() as folder:
            companies = [(Card if name == "card" else step4.Company)(folder, name, name == "flight") for name in step3.PLAN]
            companies[1].bad = bad
            print(f"the next {bad} refunds fail")
            for who in ("engine", "person, next morning"):
                saga = Saga(folder, 311, companies)
                if saga.last("trip") != "undone":
                    print(f"  {who}: trip 311 {saga.run()}, hotel {saga.last('hotel')}, card {saga.last('card')}")
```

```text
$ python3 step5.py
the next 2 refunds fail
  engine: trip 311 undone, hotel undone, card undone
the next 9 refunds fail
  engine: trip 311 a person has to look, hotel undone, card stuck
  person, next morning: trip 311 undone, hotel undone, card undone
```

With two failures the engine manages by itself. With nine it gives up after five, but the hotel is free all the same. When a person starts the trip again next morning, the refund fails four more times and then works.

**Does it hold everywhere?** `everywhere.py` cuts the power at every single point, starts again, and compares the books of all four companies:

```python
# Kills step4.py at every point, starts it again, and looks into the books of all four companies.
import os
import sqlite3
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))

def start(folder, *words):
    return subprocess.run([sys.executable, os.path.join(HERE, "step4.py"), folder, "311", *words],
                          capture_output=True, text=True, timeout=30)

def book(folder, name):
    db = sqlite3.connect(os.path.join(folder, name + ".db"))
    rows = db.execute("SELECT state FROM work").fetchall()
    db.close()
    return rows[0][0] if rows else None

def one(job):
    words, n = job
    with tempfile.TemporaryDirectory() as folder:
        first = start(folder, *words, f"die={n}")
        if first.returncode == 0:
            return None                     # the program has fewer than n points
        assert first.returncode == 9, first.stderr
        second = start(folder, *words)
        assert second.returncode == 0, second.stderr
        end = second.stdout.split()[-1]
        books = [book(folder, name) for name in ("hotel", "card", "flight", "email")]
        if end == "undone":                 # what was never booked may be missing
            assert "done" not in books, (words, n, books)
        else:
            assert books == ["done"] * 4, (words, n, books)
        return end

if __name__ == "__main__":
    with ThreadPoolExecutor(4) as pool:
        for words, title in ([], "flight free, go on"), (["no"], "flight full, go on"), (["back"], "flight free, turn around"):
            ends = [e for e in pool.map(one, [(words, n) for n in range(1, 25)]) if e]
            print(f"{title:26} killed at {len(ends)} points: {ends.count('finished'):2} finished, {ends.count('undone'):2} undone, none in between")
```

```text
$ python3 everywhere.py
flight free, go on         killed at 14 points: 14 finished,  0 undone, none in between
flight full, go on         killed at 18 points:  0 finished, 18 undone, none in between
flight free, turn around   killed at 14 points:  7 finished,  7 undone, none in between
```

In the last row, half of the power cuts come before the flight is called, and those trips turn around. The other half has an open or bought ticket, and goes on to the end.

<a id="by-25"></a>
## `BY-25` Break It
<!-- Build Your Own |  | Email first, and a note that comes too late -->
**Send the email first.** It's the fastest step, so why not?

```python
# Break it: the email goes out first, because it's the quickest step.
import step1
import step2

class Email(step2.Company):
    def undo(self, trip):                   # nobody can fetch a mail back. All that's left is a second one
        self.book[trip] = "'It's booked!', then 'Sorry, it isn't'"
        return "sorry"

order = "email", "hotel", "card", "flight"
plan = [(Email if name == "email" else step2.Company)(name, name == "flight") for name in order]
step2.saga(311, plan)
step1.show(plan)
```

```text
$ python3 break1.py
  email   yes
  hotel   yes
  card    yes
  flight  no
  card    undone
  hotel   undone
  email   sorry
  left: email 311 'It's booked!', then 'Sorry, it isn't', hotel 311 undone, card 311 undone
```

"It's booked" and then "Sorry, it isn't": the customer has read both. With the email last, as in step 2, there's no mail at all. That's the washtub in the kitchen.

**Write the note only after the call.** One method changes, and the power fails right after the card was charged:

```python
# Break it: the note is written after the call only. The power fails right after the card was charged.
import sys
import step3
import step4

class Saga(step3.Saga):
    def call(self, step, before, action):
        answer = action(f"trip-{self.trip}/{step}")
        self.write(step, answer)            # "before" is never written
        return answer

if __name__ == "__main__":
    if sys.argv[1:] in ([], ["on"]):        # "on": the restart goes on. Otherwise it turns around
        step3.demo(__file__, ["die=4"], [] if sys.argv[1:] else ["back"])
    else:
        step3.main(step4.Company, Saga)
```

```text
$ python3 break2.py
start 1: die=4
  log: 1 trip begin, 2 hotel yes
start 2: back
  trip 311 undone
  log: 1 trip begin, 2 hotel yes, 3 trip back, 4 hotel undone, 5 trip undone
  book of hotel   trip-311/hotel undone
  book of card    trip-311/card done
  book of flight  empty
  book of email   empty
```

The log says "undone", the card says "done". 480.00 are gone, and no line anywhere tells somebody to look. If the restart goes on instead of turning around, the same late note does no harm. The second start charges with the same key and finishes:

```text
$ python3 break2.py on
start 1: die=4
  log: 1 trip begin, 2 hotel yes
start 2:
  trip 311 finished
  log: 1 trip begin, 2 hotel yes, 3 card yes, 4 flight yes, 5 email yes, 6 trip finished
  book of hotel   trip-311/hotel done
  book of card    trip-311/card done
  book of flight  trip-311/flight done
  book of email   trip-311/email done
```

That's the difference between the two columns of [1,000 Power Cuts](#lg-13).

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers -->
**1. A dear hotel.** The hotel keeps 60.00 instead of 20.00. Which order of the steps loses the least now? Guess first, then compute.

<details><summary>Answer</summary>

```text
$ python3 order.py 60
order of the steps            lost per 1,000 trips
hold -> flight -> hotel          970.20
card -> flight -> hotel        1,153.85
hold -> hotel -> flight        1,182.06
card -> hotel -> flight        1,365.71
hotel -> hold -> flight        1,779.06
hotel -> card -> flight        1,925.83
flight -> card -> hotel        2,966.34
flight -> hotel -> card        3,515.26
hotel -> flight -> card        3,729.26
```

Hold, flight, hotel, with the hotel **after** the ticket. With the flight last, 2 trips in 100 lose the hotel's 60.00. With the hotel last, only 1 in 200 says no after the ticket is bought, and that costs 200.00: 0.99 x 0.98 x 0.005 x 200 = 0.97 a trip.

But look what the sum leaves out. This order breaks the rule of the three zones: if the hotel says no, the ticket is bought and can't go back. The trip ends neither done nor made up for, with a customer who has a flight and no room. The best order that keeps the rule is hold, hotel, flight, with 1,182.06.

</details>

**2. Two engines.** The trip service paused for a while, and a second one has taken over. Both have read the same log. One goes on, the other one turns around. What happens?

<details><summary>Answer</summary>

```python
# Exercise 2: two engines pick up trip 311 at the same moment. One goes on, the other one turns around.
import sqlite3
import tempfile
import step3
import step4

with tempfile.TemporaryDirectory() as folder:
    companies = [step4.Company(folder, name) for name in step3.PLAN]
    first = step3.Saga(folder, 311, companies)
    first.write("trip", "begin")
    for step in "hotel", "card":
        first.call(step, "call", first.companies[step].do)
    engines = [step3.Saga(folder, 311, companies) for _ in range(2)]     # both have read the same log
    for name, engine, turn in ("A", engines[0], False), ("B", engines[1], True):
        try:
            print(f"engine {name}: trip 311 {engine.run(turn)}")
        except sqlite3.IntegrityError as error:
            print(f"engine {name}: stops, {error}")
```

```text
$ python3 ex2.py
engine A: trip 311 finished
engine B: stops, UNIQUE constraint failed: log.trip, log.n
```

Hotel and card were booked before both engines read the log, so each of them knows five notes. Engine B wants to write note 6, and there is a note 6 already. It fails **before** its first call, because the note comes before the call. Without the primary key, B would cancel the hotel and refund the card of a customer who has a ticket and an email saying "booked".

</details>

**3. A computer that keeps dying.** The power fails again at the second point after every start. Does the trip ever finish? And at the third?

<details><summary>Answer</summary>

```python
# Exercise 3: a computer that dies again soon after every start.
import os
import sqlite3
import subprocess
import sys
import tempfile
import step3

for points in 2, 3, 4:
    with tempfile.TemporaryDirectory() as folder:
        for start in range(1, 31):
            run = subprocess.run([sys.executable, step3.__file__.replace("step3", "step4"), folder, "311", f"die={points}"],
                                 stdout=subprocess.PIPE, text=True)
            if run.returncode == 0:
                break
        db = sqlite3.connect(os.path.join(folder, "saga.db"))
        notes = db.execute("SELECT count(*) FROM log").fetchone()[0]
        db.close()
        print(f"dies at point {points}: {start} starts, {notes} notes, {run.stdout.strip() or 'still not finished'}")
```

```text
$ python3 ex3.py
dies at point 2: 30 starts, 31 notes, still not finished
dies at point 3: 6 starts, 11 notes, trip 311 finished
dies at point 4: 5 starts, 12 notes, trip 311 finished
```

At the second point never. Each start writes "hotel: call", books with the same key, and dies before it can note the yes. The very first start gets only as far as its first two notes. No money is lost, but nothing moves either, and the log grows with every start. With three points, each start after the first one gets a new "yes" onto the disk. A real engine counts the starts of a trip, and puts it onto the list for a person when there are too many.

</details>

**4. A new plan.** The new version of the program replaces the step "card" by "wallet". Trip 311 has already charged the card when the new version starts, and then the flight turns out to be full. What's left at the end?

<details><summary>Answer</summary>

```python
# Exercise 4: while trip 311 is under way, a new version of the program replaces the step "card" by "wallet".
import tempfile
import step3
import step4

PLANS = {"begin": ["hotel", "card", "flight", "email"], "begin v2": ["hotel", "wallet", "flight", "email"]}

class Versioned(step3.Saga):
    def run(self, turn=False):              # the first note of a trip says which plan it started with
        step3.PLAN = PLANS[self.log[0][1]]
        return super().run(turn)

for name, engine in ("new plan for all", step3.Saga), ("each its own plan", Versioned):
    with tempfile.TemporaryDirectory() as folder:
        companies = [step4.Company(folder, c, c == "flight") for c in ("hotel", "card", "wallet", "flight", "email")]
        old = step3.Saga(folder, 311, companies)
        old.write("trip", "begin")
        for step in "hotel", "card":        # here the old program is stopped
            old.call(step, "call", old.companies[step].do)
        step3.PLAN = PLANS["begin v2"]      # and the new one starts
        print(f"{name}: trip 311 {engine(folder, 311, companies).run()}")
        print("  " + ", ".join(f"{c.name} {c.state('trip-311/' + c.name)}" for c in companies))
```

```text
$ python3 ex4.py
new plan for all: trip 311 undone
  hotel undone, card done, wallet undone, flight refused, email nothing
each its own plan: trip 311 undone
  hotel undone, card undone, wallet nothing, flight refused, email nothing
```

With the new plan for all, trip 311 pays twice, with the card and with the wallet. Only the wallet gets its money back, because the way back follows the plan, and there's no card in it. With a plan for each version, the trip ends as it began.

</details>

The other programs print the tables of Level 2 and 3: `order.py`, `kills.py`, `anomalies.py`, `open_trips.py` and `wire.py`.

# Reference
The wrong sentences, the formulas, the words and the sources, for looking things up.

<a id="rf-27"></a>
## `RF-27` What People Get Wrong
<!-- Reference | Look it up | Ten sentences that sound right -->
| What people say | What's true |
|---|---|
| "A saga is a distributed transaction" | it has no isolation. Others see every step at once |
| "Compensation is a rollback" | a rollback makes a change disappear before anybody sees it. A compensation is a second change that everybody can see, and it may cost money |
| "We write the log so that nothing happens twice" | the key does that. The note before the call makes sure that nothing is forgotten on the way back |
| "If the call failed, there's nothing to undo" | a call without an answer may have been done. It has to be compensated too |
| "Cancel, and if there's nothing to cancel, all is well" | the booking may still be on its way. Only a marker makes the "nothing" final |
| "The step that fails most often goes first" | only if its yes is cheap to take back |
| "If the last step fails, we roll everything back" | not after the pivot. Then there's only repeating |
| "Compensations always work, we've tested them" | refunds fail weeks later. Plan the list for a person |
| "With a workflow engine we needn't think of this" | it keeps the log and repeats the calls. Keys, markers, order and compensations are still yours |
| "Microservices need sagas" | steps that have to happen together may belong into one database |

<a id="rf-28"></a>
## `RF-28` Formulas & Glossary
<!-- Reference |  | The sums of this page, and its words -->
| Quantity | Formula | Trip 311's site |
|---|---|---|
| Loss per trip | sum over the steps: chance to get there x chance of a no x what must be taken back until then | 0.74 |
| Share that turns around | 1 - product of (1 - chance of a no) | 3.5 % |
| Open sagas | arrivals per second x average duration | 0.33 |
| Others see the middle for | from the first commit to its compensation | 800 ms |
| A cancellation comes too early if | time from sending to the power cut + restart + note + its way and work < time from sending to commit of the booking | x + 100 + 1 + 80 < 280, so x < 99 ms |
| Tries in time T | 8 + (T - 127 s) / 100 s, rounded down, for T above 127 s | 42 in an hour |

| Word | Meaning |
|---|---|
| **Backward recovery** | after a failure: compensate what was done |
| **Choreography** | a saga without a coordinator, each service reacts to events |
| **Compensation** | an action that makes up for an earlier step in its meaning |
| **Forward recovery** | after a failure: go on from the log until the end |
| **Idempotency key** | a name for one piece of work, the same at each try |
| **Orchestration** | a saga with one service that holds the plan and the log |
| **Pivot** | the step whose yes means that the saga will finish |
| **Saga log** | the notes from which a restarted program goes on |
| **Semantic lock** | a state such as "held" that tells others that it isn't settled yet |
| **Suspension** | a booking that arrives after its cancellation and stays for ever |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Garcia-Molina, Salem, "Sagas", SIGMOD 1987 [link](https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf) | `read` |
| <a id="r2"></a>2 | Richardson, "Pattern: Saga", microservices.io [link](https://microservices.io/patterns/data/saga.html) | `read` |
| <a id="r3"></a>3 | Stripe documentation, "Place a hold on a payment method", December 2026 [link](https://docs.stripe.com/payments/place-a-hold-on-a-payment-method?locale=en) | `read` |
| <a id="r4"></a>4 | Stripe documentation, "Refund and cancel payments", December 2026 [link](https://docs.stripe.com/refunds?locale=en) | `read` |
| <a id="r5"></a>5 | Temporal, samples-java, `TripBookingWorkflowImpl.java` [link](https://raw.githubusercontent.com/temporalio/samples-java/016353cc6031f57a1c227013b0961f2d8ec45fbe/core/src/main/java/io/temporal/samples/bookingsaga/TripBookingWorkflowImpl.java) | `read` |
| <a id="r6"></a>6 | Temporal, sdk-java v1.38.0, `Saga.java` [link](https://raw.githubusercontent.com/temporalio/sdk-java/v1.38.0/temporal-sdk/src/main/java/io/temporal/workflow/Saga.java) | `read` |
| <a id="r7"></a>7 | Temporal, samples-go, `helloworld.json`, a recorded event history [link](https://raw.githubusercontent.com/temporalio/samples-go/7085b0f68e32e9ea765f63bce8f9c3afd786e2fd/helloworld/helloworld.json) | `read` |
| <a id="r8"></a>8 | Temporal documentation, "Events reference", December 2026 [link](https://docs.temporal.io/references/events) | `read` |
| <a id="r9"></a>9 | Temporal documentation, "Workflow Execution limits", December 2026 [link](https://docs.temporal.io/workflow-execution/limits) | `read` |
| <a id="r10"></a>10 | AWS documentation, "Step Functions service quotas", December 2026 [link](https://docs.aws.amazon.com/step-functions/latest/dg/service-quotas.html) | `read` |
| <a id="r11"></a>11 | Zhu Jinjun, "Alibaba Seata Resolves Idempotence, Dangling, and Empty Rollback Issues in TCC Mode", 2022 [link](https://seata.apache.org/blog/seata-tcc-fence/) | `read` |
| <a id="r12"></a>12 | Temporal documentation, "What is a Temporal Retry Policy?", December 2026 [link](https://docs.temporal.io/encyclopedia/retry-policies) | `read` |
| <a id="r13"></a>13 | Frank, Zahle, "Semantic ACID properties in multidatabases using remote procedure calls and update propagations", Software: Practice and Experience 28 (1), 1998 | `lit` |
| <a id="r14"></a>14 | Temporal documentation, "Versioning, Go SDK", December 2026 [link](https://docs.temporal.io/develop/go/workflows/versioning) | `read` |
| <a id="r15"></a>15 | Temporal documentation, "Temporal Workflow Definition", December 2026 [link](https://docs.temporal.io/workflow-definition) | `read` |
| <a id="r16"></a>16 | Wikimedia Commons, "Magnetronic Reservisor", with the museum's description [link](https://commons.wikimedia.org/wiki/File:Magnetronic_Reservisor.jpg) | `read` |
| <a id="r17"></a>17 | Netflix Technology Blog, "How Temporal Powers Reliable Cloud Operations at Netflix", December 2025, read in a copy [link](https://noise.getoto.net/2025/12/16/how-temporal-powers-reliable-cloud-operations-at-netflix/) | `read` |
| <a id="r18"></a>18 | Uber, "Uber's Fulfillment Platform: Ground-up Re-architecture to Accelerate Uber's Go/Get Strategy", July 27, 2021 [link](https://www.uber.com/blog/fulfillment-platform-rearchitecture/) | `read` |
| <a id="r19"></a>19 | Uber, "Building Uber's Fulfillment Platform for Planet-Scale using Google Cloud Spanner", September 29, 2021 [link](https://www.uber.com/blog/building-ubers-fulfillment-platform/) | `read` |
| <a id="r20"></a>20 | Temporal documentation, "Error handling, Java SDK", December 2026 [link](https://docs.temporal.io/develop/java/best-practices/error-handling) | `read` |
| <a id="r21"></a>21 | Stripe API reference, "Idempotent requests", December 2026 [link](https://docs.stripe.com/api/idempotent_requests) | `read` |
| <a id="r22"></a>22 | AWS documentation, "Handling errors in Step Functions workflows", December 2026 [link](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html) | `read` |
| <a id="r23"></a>23 | Camunda 8 documentation, "Service tasks", December 2026 [link](https://docs.camunda.io/docs/components/modeler/bpmn/service-tasks/) | `read` |
| <a id="r24"></a>24 | Camunda 8 documentation, "Job workers", December 2026 [link](https://docs.camunda.io/docs/components/concepts/job-workers/) | `read` |
| <a id="r25"></a>25 | Microsoft, Azure Architecture Center, "Saga distributed transactions pattern", December 2026 [link](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga) | `read` |
