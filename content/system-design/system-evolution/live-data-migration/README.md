<!-- AD-07.66 | deep | L -->
# Live Data Migration (Dual Writes)
`AD-07.66` [System Design](../../README.md) › Service Boundaries › System Evolution · about 71 minutes

A vet moves 12,000 patient cards into a new cabinet, and the practice stays open. Copying is the easy part. The hard part is the card that somebody writes on while its copy is on the way. Companies have the same problem when they move orders, payments or messages to another database without closing: Stripe did it with hundreds of millions of records [[1]](#r1), Notion with everything its users had written [[2]](#r2), and a British bank paid tens of millions for a move that went wrong [[4]](#r4). After this page you can plan such a move, name the ways in which rows get lost, find the lost ones, and switch in less than a second with a way back.

**Needs**: [Expand & Contract](../expand-contract/README.md), [Race Conditions & Critical Sections](../../../low-level-design/concurrency-basics/race-conditions-critical-sections/README.md). **Leads to**: [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md), [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Rebalancing & Resharding](../../../distributed-systems/shard-operations/rebalancing-resharding/README.md), [Backfills](../../../data-engineering/pipelines/backfills/README.md), [Parallel Run (Shadow Traffic)](../parallel-run/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Twelve Thousand Cards</a></td><td>Why moving full drawers is harder than buying new ones</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Bruno's Card</a></td><td>How an old copy covers a new line although everybody followed the plan</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">When the Lights Go Out</a></td><td>Two cards, one interruption between them, and how to find the damage</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Cabinets to Databases</a></td><td>Which part of a computer system is the drawer, the slip and the locked corridor</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 13 minutes</td></tr>
    <!-- The Move -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>The Move</h3>
    <h8>Who writes and who reads</h8></td>
    <td nowrap><code>MO-05</code></td><td><a href="#mo-05">Seven Phases</a></td><td>Which store counts in each phase, and how one goes back</td></tr>
    <!-- Two Stores in Step -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Two Stores in Step</h3>
    <h8>Four ways to do it</h8></td>
    <td nowrap><code>CH-06</code></td><td><a href="#ch-06">Four Ways to Reach Both Stores</a></td><td>Dual write, change table, log or built-in replication, and when to take which</td></tr>
    <!-- The Copy -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Copy</h3>
    <h8>1,000 rows at a time</h8></td>
    <td nowrap><code>CO-07</code></td><td><a href="#co-07">Copy in Batches</a></td><td>The statement that copies old rows and never covers a newer one</td></tr>
    <tr><td nowrap><code>CO-08</code></td><td><a href="#co-08">Speed & Brake</a></td><td>How many hours 1.3 billion rows take, and what slows the job down</td></tr>
    <!-- Verification -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Verification</h3>
    <h8>Four ways to look</h8></td>
    <td nowrap><code>VE-09</code></td><td><a href="#ve-09">Compare & Repair</a></td><td>What each comparison finds and what it can't see</td></tr>
    <!-- The Switch -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Switch</h3>
    <h8>Less than a second</h8></td>
    <td nowrap><code>SW-10</code></td><td><a href="#sw-10">Switch & Way Back</a></td><td>Stop, let the rest arrive, compare, go on elsewhere</td></tr>
    <tr><td nowrap><code>SW-11</code></td><td><a href="#sw-11">When to Close the Shop Instead</a></td><td>The size and the hours at which a pause is the better plan</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 35 minutes</td></tr>
    <!-- Races & Lost Writes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Races & Lost Writes</h3>
    <h8>Three ways to lose a row</h8></td>
    <td nowrap><code>RA-12</code></td><td><a href="#ra-12">Bruno's Race in Slow Motion</a></td><td>The 200 ms in which an old copy covers a new row</td></tr>
    <tr><td nowrap><code>RA-13</code></td><td><a href="#ra-13">Version, Clock or Position</a></td><td>Three referees that say which change is newer, and how a clock gets it wrong</td></tr>
    <tr><td nowrap><code>RA-14</code></td><td><a href="#ra-14">The Crash Between Two Writes</a></td><td>One failure in 100,000, computed for a week, and what a retry leaves over</td></tr>
    <!-- The Log -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Log</h3>
    <h8>The carbon slip</h8></td>
    <td nowrap><code>LG-15</code></td><td><a href="#lg-15">A Change Record, Byte by Byte</a></td><td>What PostgreSQL hands to a follower for one order</td></tr>
    <tr><td nowrap><code>LG-16</code></td><td><a href="#lg-16">Joining Copy & Log</a></td><td>From which position the follower has to start, so that no change falls into the gap</td></tr>
    <tr><td nowrap><code>LG-17</code></td><td><a href="#lg-17">Repeats & a Full Disk</a></td><td>What the follower does twice, and why a stopped one can bring down the old store</td></tr>
    <!-- The Copy, Closer -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Copy, Closer</h3>
    <h8>Two traps in the copy job</h8></td>
    <td nowrap><code>BF-18</code></td><td><a href="#bf-18">The Next Page, and Why OFFSET Never Ends</a></td><td>What it costs to skip a billion rows, measured</td></tr>
    <tr><td nowrap><code>BF-19</code></td><td><a href="#bf-19">Rows That the New Store Refuses</a></td><td>Values from years ago that break a batch, and the sum that must add up</td></tr>
    <!-- Checking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Checking</h3>
    <h8>Drawer by drawer</h8></td>
    <td nowrap><code>CK-20</code></td><td><a href="#ck-20">Sums per Range</a></td><td>How two numbers replace a thousand rows, and which traps make equal rows look different</td></tr>
    <tr><td nowrap><code>CK-21</code></td><td><a href="#ck-21">How Many Rows by Lot</a></td><td>The sample that finds one wrong row in 100,000, and why it doesn't find ours</td></tr>
    <tr><td nowrap><code>CK-22</code></td><td><a href="#ck-22">Comparing What's Changing</a></td><td>Telling late from lost, and asking the new store without the customer noticing</td></tr>
    <!-- Cutover, Closer -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Cutover, Closer</h3>
    <h8>Stop, drain, go</h8></td>
    <td nowrap><code>CU-23</code></td><td><a href="#cu-23">The Switch in 800 ms</a></td><td>Where each of the 800 ms goes, and what waits meanwhile</td></tr>
    <tr><td nowrap><code>CU-24</code></td><td><a href="#cu-24">Forgotten Writers</a></td><td>How to find the program that nobody has listed before it writes into the old store</td></tr>
    <tr><td nowrap><code>CU-25</code></td><td><a href="#cu-25">Things That Aren't Rows</a></td><td>Number givers, triggers, rights and table shapes that a copy leaves behind</td></tr>
    <tr><td nowrap><code>CU-26</code></td><td><a href="#cu-26">The Way Back & the Echo</a></td><td>How the old store stays complete, and why a change doesn't run in circles</td></tr>
    <tr><td nowrap><code>CU-27</code></td><td><a href="#cu-27">One Percent First</a></td><td>Switching customers in groups, and what gets harder while both stores count</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two moves and a warning</h8></td>
    <td nowrap><code>RC-28</code></td><td><a href="#rc-28">Stripe's Subscriptions, 2017</a></td><td>Four phases with hundreds of millions of records and no pause</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">Notion's 480 Pieces, 2021</a></td><td>A change table, three days of copying, and five minutes that were left over</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">TSB, April 2018</a></td><td>All accounts arrived to the penny, and customers still couldn't get at their money</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>In five steps</h8></td>
    <td nowrap><code>BY-31</code></td><td><a href="#by-31">Two Stores & Bruno's Race</a></td><td>A copy that's right in a quiet shop and wrong in a busy one</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Kill It, Then Add the Log</a></td><td>A program that dies at four places, with a dual write and with a log</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Find the Wrong Rows</a></td><td>51 pairs of sums that find six orders among a thousand</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Move While the Shop Is Open</a></td><td>Copy, follow, switch, 200 changes, and back again without a lost order</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Exercises</a></td><td>Four exercises from a sum to a table with 20 billion rows</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-36</code></td><td><a href="#rf-36">What People Get Wrong</a></td><td>Nine sentences that sound right in a planning meeting</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Formulas & Glossary</a></td><td>Six formulas with Maré's numbers, and the words of this page</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A vet's practice with too many drawers. No computer needed.

<a id="id-01"></a>
## `ID-01` Twelve Thousand Cards
<!-- The Idea | A scene | Why moving full drawers is harder than buying new ones -->
Dr. Varga is a vet. Every animal that she has ever treated has a card, and every visit adds a line to it. The 12,000 cards stand in old wooden drawers that jam, so she has bought a new cabinet.

![Rows of wooden drawers with paper labels. A hand reaches into an open one, which is packed with cards](./figures/cards.jpg)
*Figure 1: One drawer of many. Each label says which names are inside, and each card is the only one of its kind. Photo: Watty62, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Hand_in_filing_cabinet.jpg). Scaled down.*

The cards need new sheets for the new cabinet, so they have to be copied, not only carried. Milan, who helps out in the afternoons, copies 200 an hour. From four to eight he gets through 800, so all 12,000 take him 15 evenings. The practice can't close for three weeks. Forty animals come every day, and each of them changes a card.

![The practice. On the left the old wooden drawers with 12,000 cards, Milan and a copier, in the middle Zita at the front desk and Dr. Varga with the dog Bruno, on the right the new cabinet, still empty](./figures/room.svg)
*Figure 2: While Milan copies, Zita keeps writing on the cards. That's the whole problem in one room.*

Zita runs the front desk, and she has a plan:

1. **From today, write twice.** Every new line goes on the old card and on the new one. If the new cabinet has no card for that animal yet, she writes out a full one.
2. **Copy the old cards**, drawer by drawer, while the practice is open.
3. **Compare** the two cabinets until they agree.
4. **Read from the new cabinet**, from one Monday morning on.
5. **Keep the old drawers in the corridor for a month**, locked, and keep them up to date. If the new cabinet turns out to be a mistake, everybody can go back the same day.

It's a good plan. Two cards still go wrong in it.

<a id="id-02"></a>
## `ID-02` Bruno's Card
<!-- The Idea |  | How an old copy covers a new line although everybody followed the plan -->
Milan takes 50 cards at a time. He copies each one and puts it straight back into its drawer. The copies pile up next to him, and after a quarter of an hour he carries the stack over and files it. So a copy can be up to a quarter of an hour old when it reaches the new cabinet.

![Four pictures. At 19:02 Milan copies Bruno's card with three lines. At 19:10 Zita writes line 4, rabies shot, on both cards. At 19:15 Milan puts his copy with three lines in place of the new card. At the next visit Dr. Varga finds no rabies shot](./figures/race-comic.svg)
*Figure 3: Everybody did what the plan said, and the new card lost a line. Milan's copy was already old when he filed it.*

1. At 19:02 Milan copies the card of the dog Bruno. It has three lines.
2. At 19:10 Bruno gets his rabies shot. Zita writes line 4 on the old card. The new cabinet has no card for him yet, so she writes out a full one with all four lines.
3. At 19:15 Milan files his stack. There's a card for Bruno already. He takes it for an earlier copy and puts his own in its place.
4. At the next visit the new card knows nothing of a rabies shot.

How often does that happen? Zita writes about five lines an hour while he copies, and a copy waits a quarter of an hour at most. So about one card is hit in the whole move. That's the nasty part: one wrong card in 12,000 is a card that nobody notices until the dog is back.

**The cure is to count.** Every line on a card has a number. Before Milan replaces a card he compares: the one with more lines is the newer one, and it stays.

![Three pictures. Zita writes line 4 on both cards. Milan has a copy with 3 lines, finds a card with 4 and throws his copy away. For the cat Luna there is no card yet, and his copy goes in](./figures/lines-comic.svg)
*Figure 4: Milan doesn't have to know what happened while he was copying. Two numbers tell him which card is newer.*

<a id="id-03"></a>
## `ID-03` When the Lights Go Out
<!-- The Idea |  | Two cards, one interruption between them, and how to find the damage -->
The other card belongs to the cat Minka. Zita writes "new pills" on the old card and reaches for the new one. In that moment the lights go out.

![Three pictures. Zita has written line 3 on Minka's old card. The lights go out before she gets to the new one. When they are back she calls the next patient, and the new card still has two lines](./figures/lights-comic.svg)
*Figure 5: Nothing looks broken afterwards. The old card is right, the new one is one line short, and Zita is with the next patient.*

Counting lines doesn't prevent this one. There was no second line to count. The trouble is that two cards can't be written in one stroke, and something can always come between them.

So Zita changes the order of work. She puts **carbon paper** under the old card. One stroke now writes the line and a slip of paper below it. The slips are numbered and fall into a tray. Milan carries them to the new cabinet, one after the other, and keeps a list with the number of the last slip that he has done.

![Three pictures. Zita writes, and the line goes through the carbon paper onto slip 118. The lights go out, and the slip lies in the tray. Milan's list says 117, so he takes slip 118 and completes the new card](./figures/carbon-comic.svg)
*Figure 6: One stroke makes the line and the slip together. Whatever happens afterwards, the slip waits.*

If Milan is interrupted, he looks at his list and goes on with the next number. If he isn't sure whether he had finished slip 118, he does it again: the card already has line 3, so nothing changes. The new cabinet is now always a few minutes behind, and never for good.

**Did it work?** Zita wants to know before she trusts the new cabinet. She has two ways to look:

- **A hundred cards by lot** every evening. That finds a *habit* quickly, such as Milan forgetting all the back pages. It hardly finds a *single* wrong card: the chance to draw Bruno's is 1 in 120.
- **A total for each drawer.** She counts the lines in old drawer 14 and in new drawer 14. Two numbers for a hundred cards. Only if they differ does she look at the cards one by one.

On a quiet Monday, with every total equal, they begin to read from the new cabinet. The old drawers get the carbon slips now, for a month.

<a id="id-04"></a>
## `ID-04` From Cabinets to Databases
<!-- The Idea |  | Which part of a computer system is the drawer, the slip and the locked corridor -->
A shop on the internet keeps its orders in a **database**: a program that stores records and finds them again. One day the database is too small, too old or too expensive, and the orders have to go to another one. People order at every hour, so there's no evening on which the shop is closed.

So two programs do what Milan did. The **copy job** brings the old records, stack by stack. The **follower** carries the slips: it reads every change that the old store has noted and repeats it in the new one.

![A shop program writes every change into the old store, which holds the orders and a log. A follower reads the log, a copy job reads the orders, and both write into the new store](./figures/parts.svg)
*Figure 7: Two streams run into the new store. The copy job brings the old records, and the follower repeats each change that happens in the meantime.*

| Word | In the practice | In plain words |
|---|---|---|
| **Old store, new store** | the wooden drawers and the new cabinet | two databases that hold the same records for a while |
| **Version** | the number of lines on the card | a counter on each record that goes up with every change |
| **Dual write** | Zita writes on both cards | the program changes both stores, one after the other |
| **Backfill** | Milan's evenings | copying the records that existed before |
| **Log** | the numbered carbon slips | a list of all changes in their order, written together with the change |
| **Follower** | Milan with the slips and his list | a program that reads the log and repeats each change in the new store |
| **Verification** | cards by lot, totals per drawer | comparing the two stores |
| **Cutover** | the Monday morning | the moment from which the new store is the one that counts |
| **Way back** | the drawers in the corridor, still written | the old store stays complete, so that one can return |

**Where the picture stops being true.** Milan's copies are a quarter of an hour old, a computer's a fifth of a second. In exchange there are a billion cards and not 12,000, so that the rare case happens all the same. Two cards of the same animal are never written by two people at once, but in a shop two computers can change the same order in the same moment. And a drawer total of lines doesn't notice a wrong word. A computer looks closer: to it every letter is a number, so it can make a total out of the whole text, and one changed letter gives another total.

**Where you've met it.** When a bank writes that its app is unavailable from Saturday night to Sunday noon, it may be doing what Zita wanted to avoid: closing for the move. Notion closed for five minutes in 2021 to finish one. [[2]](#r2) Most moves of this kind you never noticed, and that's the aim.

**In one breath**: to move records while people keep changing them, first make sure that every change reaches both places, then copy the old records without covering newer ones, then compare. Only then does the new place count, and the old one is kept up to date for a while, so that you can go back. What goes wrong is nearly always a copy that was older than it looked, or a second write that never happened.

How does a program do all this with a billion rows, and how long does it take?

# Level 2: How it works
The practice becomes a web shop. It's called Maré, and it adds a million orders a day to one database that has grown to 1.3 billion.

These words come up all the time from here on:

- A **server** is a computer that answers other computers. Here one server is the old store, and eight together are the new one. Each customer's orders live on exactly one of the eight.
- A **commit** is the moment from which a change is final. Every reader sees it, and a power cut can't undo it. A **transaction** is a group of changes that get one commit together: all of them or none. It works inside one database, not across two.
- **PostgreSQL** is a widely used database, and **SQL** is the language in which one talks to it. `SELECT` reads rows, `INSERT` adds, `UPDATE` changes, `DELETE` removes.
- The **log** of a database is the file in which it notes every change before anything else. It's there anyway, because the database repairs itself with it after a crash.
- A **row** is one record in a database, here one order. A **bookmark** is a number that a program saves so that it knows where to go on after a stop.
- The **follower** is a program on a server of its own. It reads the old store's log line by line and repeats each change in the new store. Each line has a **position**, a number that only grows, and the follower's bookmark is the last position that it has done.
- **Lag** is how far the follower is behind, in seconds. To **drain** is to let it catch up completely while nobody writes.
- The store that's **the truth** is the one that is believed if the two say different things.
- `ms` is a millisecond, a thousandth of a second.

Here is the way of one change through the parts, once more with Bruno's rabies shot, which is now the parcel of order 1,298,412,907:

![The shop writes into the old store, where row and log record are one commit. The follower reads the log, picks one of the servers of the new store and writes there](./figures/way.svg)
*Figure 8: The shop only talks to the old store. It doesn't wait for the follower and doesn't know that there is one.*

1. The shop sets the order to *delivered*. That's its version 4.
2. The old store commits the row and the log record together.
3. The follower reads the record.
4. It looks at the customer's number and picks one of the eight servers.
5. It writes the row there, but only if version 4 is newer than what it finds.
6. It saves its bookmark: this position is done.

## Reference shop
Maré is invented. **set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

| Parameter | Value | Origin |
|---|---|---|
| Old store | one PostgreSQL 17 with 1.3 billion orders, 4 TB. An order is one row of 3 KB with its items, addresses and history inside | set, calc |
| New store | eight PostgreSQL servers, 0.5 TB each, divided by customer | set, calc |
| New orders | 1 million a day, 46/s in the busiest evening hour | set |
| Changes | each order is written 4 times: *placed*, *paid* a minute later, *shipped* after a day, *delivered* after 3 days. 4 M a day = 46/s on average, 185/s in the evening | set, calc |
| Copy job | 1,000 rows per batch, read in 40 ms and written in 160 ms = 5,000 rows/s. Between its reading and its writing a row is in the job's hand for 120 ms on average | set, calc |
| Follower | each change arrives 0.5 s after its commit, because the follower collects changes and sends them in groups. It can apply 2,000 changes/s when it has to catch up | set |
| Second writes that get lost | 1 in 100,000. In 9 of 10 cases the program notices an error, in 1 of 10 it's gone itself | set |
| Customers | 20 million | set |

The order to watch is number 1,298,412,907. Version 3 says *shipped*. At 19:14:07 the parcel is handed over, and version 4 says *delivered*.

<a id="mo-05"></a>
## `MO-05` Seven Phases
<!-- The Move | Who writes and who reads | Which store counts in each phase, and how one goes back -->
Zita's plan had five steps, a careful company makes seven of them. In each phase it's settled which store is the truth, and in each one except the last it's possible to go back.

![Nine weeks as bars: prepare, follow and copy, compare and repair, shadow reads, switch, way back open, take away. A dashed line after week 7 marks the change of the truth](./figures/weeks.svg)
*Figure 9: The copying takes 3 days of 9 weeks. The rest of the time is spent on being sure. In week 7 the truth changes sides, one group of customers after the other. All lengths are **set**.*

| Phase | Who gets the changes | Who answers readers | Way back | What must be true before the next |
|---|---|---|---|---|
| 1 Prepare | old | old | nothing to undo | every row has a version, and every program that writes is on a list |
| 2 Follow and copy | old, the follower carries them to new | old | throw the new store away | the last row is copied, the follower is less than 1 s behind |
| 3 Compare and repair | old → new | old | the same | a week in which each difference has an explanation |
| 4 Shadow reads | old → new | old. The new one is asked the same as a test, and its answer is only compared | stop asking | the new store gives the same answers, fast enough at the evening peak |
| 5 Switch | per group of customers: old → new, then new → old | the store that counts for that group | switch the group back, less than a second | all groups are on the new store |
| 6 Way back open | new → old | new | switch back, nothing is lost | two weeks without a reason to return |
| 7 Take away | new | new | **none** | |

- **Phases are cheap, returning is expensive.** Each arrow in the second column is a follower that somebody has to run and watch. In exchange a mistake found in week 8 costs a second and not a weekend.
- **Two stores for eight weeks** are the visible price: 4 TB twice, and eight more servers from week 2 on. The hidden one is attention. A move that stops halfway leaves a team with two truths, so phase 7 gets a date and an owner on the first day.
- The version column of phase 1 is itself a change of a table in use. How that's done without an outage is the subject of [Expand & Contract](../expand-contract/README.md).

<a id="ch-06"></a>
## `CH-06` Four Ways to Reach Both Stores
<!-- Two Stores in Step | Four ways to do it | Dual write, change table, log or built-in replication, and when to take which -->
Zita had two ways: write on both cards herself, or let the carbon paper do it. Programs have four. They differ in one question: can the change exist in the old store while nobody remembers to bring it to the new one?

| Way | How it works | Can a change get lost in between? | Take it when |
|---|---|---|---|
| **Dual write** | the shop's program writes to both stores | yes, whenever something fails between the two | the stores are of different kinds, or the shape of the data changes in the program. Always with a comparison |
| **Change table** | the same transaction writes the row and a line into a second table, by the program or by a *trigger*, a rule inside the database. A follower reads that table | no, both are one commit | you can't read the log, or want to reshape rows on the way. Costs a second write for each change |
| **Log** | a follower reads the database's own log | no, the log is how the commit is made | the database lets you read it. No change in the shop's program |
| **Built-in replication** | the new database subscribes to the old one | no | both are the same product, and the tables have the same shape |

A change table that the program writes itself is known as a [transactional outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md). Reading the log is known as [change data capture](../../../data-engineering/pipelines/change-data-capture/README.md).

**`Decision`** Maré follows the log with a small program of its own. With built-in replication each of the eight new servers would subscribe to the same table and get every customer's orders, unless a rule picks out its own. That works, but Maré also wants to check and reshape rows on the way. A dual write in the shop would touch dozens of places in the code, and the [losses](#ra-14) would have to be found afterwards. Only if both tables lie in the *same* database can one transaction hold both writes, as in [Service Decomposition](../../microservice-patterns/service-decomposition/README.md#mh-19).

**One thing gets harder with a log.** The new store is half a second behind. Somebody who orders and looks at "my orders" at once wouldn't find the order there. So Maré can't move the readers first and the writers later. Both switch in the same moment. With a dual write the new store is up to date when the shop answers, so the readers can move first. That's what Stripe did. [[1]](#r1)

<a id="co-07"></a>
## `CO-07` Copy in Batches
<!-- The Copy | 1,000 rows at a time | The statement that copies old rows and never covers a newer one -->
Milan takes 50 cards at a time, the job 1,000 rows. One huge `SELECT` over 1.3 billion rows would have to start again from zero after each interruption. Small batches can stop and go on.

```sql
-- 1. read the next 1,000 rows after the bookmark, from the old store
SELECT * FROM orders WHERE id > 1298412000 ORDER BY id LIMIT 1000;

-- 2. write them into the new store, but only over an older version
INSERT INTO orders (id, customer, status, version) VALUES (1298412907, 88213, 'shipped', 3), ...
ON CONFLICT (id) DO UPDATE
   SET customer = excluded.customer, status = excluded.status, version = excluded.version
 WHERE orders.version < excluded.version;

-- 3. note the new bookmark: 1298413000
```

- **`ON CONFLICT`** means: if a row with this number is there already, don't fail, but update it. `excluded` is the row that was offered.
- **The last `WHERE` is Milan counting lines.** A row that's as new or newer stays as it is. The follower uses the same statement, so it doesn't matter which of the two comes first.
- **The bookmark comes last.** If the job dies between 2 and 3, it copies the same batch once more, and the `WHERE` turns that into nothing. A step that can run twice without harm is called *idempotent*.
- **Eight servers, eight commits.** The job sorts a batch by server and writes about 125 rows to each. The bookmark moves when all eight have answered.

<a id="co-08"></a>
## `CO-08` Speed & Brake
<!-- The Copy |  | How many hours 1.3 billion rows take, and what slows the job down -->
The copy job isn't in a hurry, the customers are. So the job gets a speed that the old store hardly notices, and a brake.

1,300,000,000 rows / 5,000 rows/s = 260,000 s = 72 hours. The same for other speeds:

```text
$ python3 model.py copy
 1,000 rows/s =   3.1 MB/s    15.0 days =  361 hours
 5,000 rows/s =  15.4 MB/s     3.0 days =   72 hours
20,000 rows/s =  61.5 MB/s     0.8 days =   18 hours
...
```

The job's brake looks at two values after every batch:

| It looks at | It waits when | Because |
|---|---|---|
| how long the shop's own questions to the old store take | more than 1 in 100 takes longer than 50 ms (**set**) | the job and the customers share the same disks |
| the lag of the follower, and of the spare server that each database keeps up to date for emergencies | it's more than 5 s (**set**) | the new servers can't keep up with writing |

At night it may go faster, at the evening peak it stops. Three days become five that way, and nobody cares: a week is reserved. The job can also read from a *replica*, a second server that receives all changes of the old store a moment later. Its rows are a little older, and the version check takes care of that.

<a id="ve-09"></a>
## `VE-09` Compare & Repair
<!-- Verification | Four ways to look | What each comparison finds and what it can't see -->
A job that reports "done" has only said that it met no error. Whether the stores agree is a question to the stores. There are four ways to ask it, from cheap to complete.

| Compare | Finds | Doesn't see | Cost for Maré |
|---|---|---|---|
| **Number of rows** | missing rows | old or wrong ones: Bruno's row is there | minutes |
| **Rows by lot** | habits: a field that's always cut off, a time zone that's an hour off | single wrong rows | 300 rows find an error that hits 1 row in 100 |
| **Sums per range**: 1,000 rows on each side are turned into one number, made from every letter in them | every difference, and in which 1,000 rows it is | why | reads all 4 TB on both sides |
| **All rows that changed today** | what the last day of double writing lost | what was wrong before | 4 M rows, 13 minutes a night |

**`Decision`** Sums per range once over everything when the copy is finished, then every night the rows that changed. A row that's missing or old is repaired with the same statement as in [Copy in Batches](#co-07): read it from the old store again, offer it to the new one. A row with the *same* version and a different text would be refused by it, because 4 < 4 is false. [Comparing What's Changing](#ck-22) shows what to do then.

How does a sum find a changed letter? A small calculation turns the whole text of a row into one large number, and any other text gives another number. The 1,000 numbers of a range are added up on both sides. If the totals are equal, the rows are, apart from an accident that's far rarer than a broken disk. If not, somebody looks at the rows of this range, just as Zita does with drawer 14. [Sums per Range](#ck-20) shows it in detail.

**A repair isn't an explanation.** If a row differs, somebody finds out why before the counter goes back to zero. A difference with an unknown cause will be back after the switch, when nobody compares any more.

<a id="sw-10"></a>
## `SW-10` Switch & Way Back
<!-- The Switch | Less than a second | Stop, let the rest arrive, compare, go on elsewhere -->
In the practice it was a Monday before opening. Maré has no such hour, so it makes one that lasts 0.8 seconds. Changes of orders wait that long, and nothing is refused:

1. **Stop**: the old store accepts no more changes of orders. Whoever wants to write waits.
2. **Drain**: the last changes are still on their way, for half a second like every change. The follower brings them over.
3. **Check**: the follower has reached the last position of the log.
4. **Turn around**: a second follower starts, which carries changes in the other direction, from new to old.
5. **Go**: the program is told where the orders are now, and the waiting changes run there.

If step 3 isn't reached after two seconds, the old store is opened again. Nothing is lost, and one tries again another day.

With the second follower running, the old store is as complete as the new one was before. Switching back is the same five steps in the other direction.

<a id="sw-11"></a>
## `SW-11` When to Close the Shop Instead
<!-- The Switch |  | The size and the hours at which a pause is the better plan -->
All this is work for weeks. A move with a pause is one evening: stop, copy, compare, start. It has no races, since nobody writes. It's the right choice more often than engineers like to admit.

| Situation | Take |
|---|---|
| 20 GB, and an hour at night in which nobody works | the pause. At 100 MB/s that's 200 s of copying (**calc**) |
| An internal tool | the pause, announced a day before |
| 4 TB, used day and night | the live move. At 100 MB/s a pause would last 11 hours (**calc**), plus the comparing |
| 4 TB, and the new system behaves differently from the old one | the live move in slices, so that the first mistakes hit 1 % of the customers |

The question isn't only how long the copy takes. It's how long you'd be closed if something went wrong at the end, and whether you could still go back then. [One bank](#rc-30) couldn't.

Which milliseconds decide whether Bruno's fourth line survives, and what does a carbon slip look like, byte by byte?

# Level 3: Under the hood
A fifth of a second in slow motion, a change record byte by byte, and what the whole move has to survive.

## Reference values for engineers
| Parameter | Value | Origin |
|---|---|---|
| Log per change | 4 KB, 30 GB of the old store's disk are free for it | set |
| Copy job stops for a while | when more than 1 in 100 of the shop's queries takes over 50 ms, or a follower or replica is over 5 s behind | set |
| Second look at a difference | after 5 s, ten times the follower's delay | set |
| Switch | 50 ms until running transactions end, 0.5 s for the last changes, 50 ms to check, 100 ms to tell the shop's servers, 100 ms for the first write. Given up after 2 s | set |
| Order numbers | the old store is at 1.3 billion, the new servers begin at 2 billion | set |

<a id="ra-12"></a>
## `RA-12` Bruno's Race in Slow Motion
<!-- Races & Lost Writes | Three ways to lose a row | The 200 ms in which an old copy covers a new row -->
Milan's quarter of an hour is now 200 milliseconds. The copy job reads a batch and writes it, and an order of that batch changes in between. Here the shop writes both stores itself, as Zita did at first.

![Slow motion in eight steps. The job reads version 3. The shop writes version 4 into both stores. The job's copy arrives and covers it with version 3. Then the same with a check: version 3 is refused and version 4 stays](./figures/race.svg)
*Figure 10: Up to .062 everything is right. The blind copy brings back what it read 185 ms earlier, and only the comparison of two numbers stops it.*

| Time | Copy job (Milan) | Shop (Zita) | Old store | New store |
|---:|---|---|---|---|
| 19:14:07.000 | reads 1,000 rows, among them order 1,298,412,907 | | shipped, 3 | no row |
| .040 | has them in memory, starts to write | | shipped, 3 | no row |
| .060 | | commits *delivered* | **delivered, 4** | no row |
| .062 | | writes the whole row | delivered, 4 | **delivered, 4** |
| .185 | blind: the turn of this row has come, it replaces what's there | | delivered, 4 | **shipped, 3** |
| .200 | commits | | delivered, 4 | shipped, 3 |
| .185 | with a check: 3 < 4, refused | | delivered, 4 | delivered, 4 |
| .200 | commits the rest | | delivered, 4 | delivered, 4 |

**How many orders does it hit?** Each row is in the job's hand once. Rows are written between .040 and .200, so on average a copy is 120 ms old. New orders don't matter here, only changes of orders that exist: 3 M a day = 34.7/s. The chance that a certain row changes in its 120 ms is small, and added up over all rows it's simply

34.7 changes/s × 0.12 s = 4.2 orders in the whole move. (**calc**)

The size of the table isn't in that formula, and neither is the speed of the job. What counts is **how long a copy is in somebody's hand**. For the practice: 5 lines an hour × 1/4 hour = 1.25 cards at most.

![A graph with two log axes. Batches of 1,000 rows lose 4 orders, a copy that's an hour old 84,028, a file written out and loaded within 3 days 3 million](./figures/hand.svg)
*Figure 11: Whoever writes the whole table into a file and loads it three days later has an old copy of every order that was on its way. Both axes grow by a factor of 10 per line. Computed by [model.py](model.py) `races`.*

- **A third of the four stay wrong for good.** After *paid* and *shipped* comes another change, and with a dual write it brings the whole row. After *delivered* comes nothing.
- **A log makes the race rarer.** The follower is half a second behind, so it usually comes after the copy and puts things right. If the job is stopped for two seconds between reading and writing, the order is the wrong one again. The check costs nothing, so it stays.
- **The check needs a full row in the dual write.** If the shop sends only `UPDATE ... SET status = 'delivered'` to a row that isn't there yet, the new store changes 0 rows and reports no error. Then the old copy arrives and finds an empty place.

<a id="ra-13"></a>
## `RA-13` Version, Clock or Position
<!-- Races & Lost Writes |  | Three referees that say which change is newer, and how a clock gets it wrong -->
Milan counted lines. A program needs a number too that says which of two rows is the newer one. Most tables already have a column `updated_at`, so it's tempting to take that.

It fails, and not only because two servers' clocks differ. In PostgreSQL `now()` is the time at which the *transaction began*. Transaction A begins, B begins, changes the order and commits, then A changes it as well. The last word is A's, with the earlier time. Tried in a real PostgreSQL 17:

```text
$ python3 pg.py clock
version 2  paid     updated_at is the latest
version 3  shipped  updated_at is EARLIER than the other
```

With "the later time wins" the new store would keep *paid* and refuse *shipped*, for ever.

| Referee | Right when | Gets it wrong when |
|---|---|---|
| **Version**, `version = version + 1` in every change | always, because a row can only be changed by one transaction at a time | a program forgets to add 1. A trigger in the old store does it for everybody |
| **Clock**, `updated_at` | nearly always | transactions overlap, two changes fall into the same tick, or a clock is set back |
| **Position in the log** | always between two changes from the log | a row that was copied has no position of its own, only the one at which it was read |

**Two servers, two orders.** Dual writes have a second race, without any copy job. Server A commits version 3 in the old store, server B commits version 4. On the way to the new store B overtakes A. Written blindly, version 3 lies on top in the end. Kleppmann describes this as the first of two basic problems of dual writes. [[6]](#r6) The same `WHERE orders.version < excluded.version` stops it, and it has to be in *every* statement that writes to the new store, not only in the job's.

**And a row that's deleted?** It has no version left to compare. The copy in the job's hand finds an empty place and goes in, and the deleted order is back. So during a move nothing is deleted: the row stays, with its content erased and a new version. Such a row is called a *tombstone*. [Exercise 2](#by-35) shows both.

<a id="ra-14"></a>
## `RA-14` The Crash Between Two Writes
<!-- Races & Lost Writes |  | One failure in 100,000, computed for a week, and what a retry leaves over -->
The lights go out between two cards. In a program that's a new release that restarts the server, a full memory or a broken connection. The first store has committed, the second never hears of it.

**What does one failure in 100,000 (set) make in a week?** 4,000,000 changes × 7 days / 100,000 = 280 lost second writes. But not 280 wrong orders. Each kind of change loses 10 a day, and the next change of the order repairs it:

| Lost change | Repaired by | So at any moment |
|---|---|---:|
| *placed* | *paid*, after a minute | 0 |
| *paid* | *shipped*, after a day | 10 |
| *shipped* | *delivered*, after 2 more days | 20 |
| *delivered* | nothing | 10 more every day: 70 after a week |

That's 100 wrong orders after seven days, and 70 of them stay wrong. (**calc**)

```text
$ python3 model.py losses
day   no retry: formula, 1,000 runs   with retry: formula, 1,000 runs   log
  1                30          30                     3           3      23
  7               100         100                    10          10      23
 14               170         170                    17          17      23
 63               660         660                    66          66      23
60 hours without the follower: 10 M changes, caught up after 1.4 hours
```

![Three lines over nine weeks. Two writes without retry reach 660 orders, with retry 66, and the log stays at 23](./figures/differ.svg)
*Figure 12: With two writes the damage never stops growing, and a retry only makes it slower. The log is always a little behind and never for good. Computed by [model.py](model.py) `losses`.*

- **A retry catches what the program notices.** That's 9 of 10 here (**set**). In the tenth case the program that should try again is the one that died. 4 a day are left.
- **The log isn't at zero.** It has 46.3 changes/s × 0.5 s = 23 orders that differ at any moment. They're other ones each second, and that's the whole difference between *late* and *lost*.
- **Turning the order around doesn't help.** If the new store is written first, the loss is on the other side: the new store knows a change that the old one never accepted.

**Why not one transaction over both?** There is a way, [two-phase commit](../../../distributed-systems/transaction-protocols/two-phase-commit/README.md): both stores promise first, then both commit. Both must support it, and from then on no order can be changed while the new store is down. For a store that's still being tried out that's the wrong dependency.

<a id="lg-15"></a>
## `LG-15` A Change Record, Byte by Byte
<!-- The Log | The carbon slip | What PostgreSQL hands to a follower for one order -->
Here is Zita's carbon slip in a real database. PostgreSQL can translate its log into changes of rows, which is called *logical decoding*. The follower opens a *replication slot*, a bookmark that the database keeps for it, and gets every committed change behind it. Order 1,298,412,907 is delivered, and then deleted, so that both kinds can be seen:

```text
$ python3 pg.py log
0/2000028  table public.orders: UPDATE: id[bigint]:1298412907 status[text]:'delivered' version[integer]:4
0/2000138  table public.orders: DELETE: id[bigint]:1298412907
55000040004e0003740000000a31323938343132393037740000000964656c697665726564740000000134
44000040004b0003740000000a313239383431323930376e6e
```

The first two lines are the version for people. In front stands the position: `0/2000028` is a count of bytes since the log began, in hexadecimal (digits 0 to f). The last two lines are the same changes as a follower receives them. The update has 43 bytes:

| Bytes | Hex | Meaning |
|---:|---|---|
| 0 | `55` | the letter `U`: an update |
| 1 to 4 | `00004000` | the table, by its number 16,384. An earlier message says that this is `orders` |
| 5 | `4e` | the letter `N`: the new row follows |
| 6 to 7 | `0003` | three columns |
| 8 to 22 | `74 0000000a 3132...3037` | text, 10 bytes: `1298412907` |
| 23 to 36 | `74 00000009 6465...6564` | text, 9 bytes: `delivered` |
| 37 to 42 | `74 00000001 34` | text, 1 byte: `4`, the version |

- **The new row is complete**, so the follower can write it wherever it finds a place. One exception: a very long value that didn't change is replaced by the letter `u`, "unchanged", and the follower has to leave that column alone. [[7]](#r7)
- **There is no old row in it.** What the order was before isn't said. If a follower needs that, the table has to be set to `REPLICA IDENTITY FULL`, and the log grows.
- **The delete says only who.** `44` is `D`, `4b` is `K` for key, then the number, and twice `6e`, "nothing". No version. That's why a deleted row can come back during the copy, and why the tombstone of [Version, Clock or Position](#ra-13) is an update.

<a id="lg-16"></a>
## `LG-16` Joining Copy & Log
<!-- The Log |  | From which position the follower has to start, so that no change falls into the gap -->
Milan starts copying on Monday, and the carbon paper comes on Tuesday. What was written in between on cards that he had already copied is lost. So the order is fixed: **first the log is kept, then the copying starts.** An overlap does no harm, a gap does.

```mermaid
sequenceDiagram
    autonumber
    participant F as Follower
    participant O as Old store
    participant J as Copy job
    participant N as New store
    F->>O: open a slot
    O-->>F: position P, all later<br/>changes are kept
    J->>O: read batch 1
    J->>N: write batch 1 (if newer)
    F->>O: changes after P
    F->>N: apply (if newer)
    Note over F,N: both go on side by side<br/>for three days
    J->>N: last batch
    F->>N: only the follower is left
```
*Figure 13: Every change after P comes through the log, everything before P is in the rows that the job reads. What comes both ways is sorted out by the version.*

There are three ways to join them, and they differ in what they ask of the rows:

| Way | How the order is kept | Price |
|---|---|---|
| **One picture of the whole table** | PostgreSQL hands out a snapshot that shows the table exactly as it was at P. [[8]](#r8) First it's copied, then the log is applied from P on | no version needed. But the copy starts from zero if the connection breaks, and for three days the database can't clear away old versions of rows |
| **Batches and versions** | each batch is read as of now, and the newer version wins | every row needs a version. Maré does this, and so did Notion [[2]](#r2) |
| **Batches between two marks** | the follower itself reads the batches, and it writes a mark into the log before and after each | needs neither versions nor locks, only a key for each row. Netflix published it in 2020 as *DBLog*, and tens of its services used it [[9]](#r9) |

The third is clever, because the order comes from the log itself. The follower stops reading the log for a moment, writes mark 1, reads the batch into memory, writes mark 2 and goes on with the log. Every order that it meets in the log between the two marks is struck out of the batch: the batch may hold an old copy of it, and the log has the newer one. When it reaches mark 2, it writes what's left of the batch, *before* any later change. That last step is what makes it safe. If another program wrote the batch some time later, the old race would be back. [[9]](#r9)

<a id="lg-17"></a>
## `LG-17` Repeats & a Full Disk
<!-- The Log |  | What the follower does twice, and why a stopped one can bring down the old store -->
Milan falls ill for a week. The slips keep falling into the tray, and one day the tray is full. A slot behaves the same way, and it's the way in which a move can hurt the *old* store.

**A slot keeps everything that its follower hasn't confirmed.** By default without a limit: `max_slot_wal_keep_size` is -1. [[10]](#r10) At 4 KB of log per change (**set**):

```text
$ python3 model.py log
46.3 changes/s x 4 KB = 185 KB/s = 16 GB a day, 40 GB in a weekend of 60 hours
...
```

If the disk of the old store has 30 GB left, the follower that stopped on Friday evening stops the shop on Sunday. So two things belong to phase 1: an alarm on the size of the slot, and a limit. With a limit the database gives the slot up instead: it stays in the list, marked `lost`, and can't be used any more. [[19]](#r19) The shop goes on, and the copy has to start again. That's the better accident, if somebody watches the column `wal_status`.

**Catching up** takes less than one fears, if the follower is faster than the shop: 60 hours × 46.3/s = 10 million changes, at 2,000 - 46.3 = 1,953.7 more per second than arrive, makes 5,118 s = 1.4 hours. (**calc**) If it isn't faster, it never catches up. Notion's program couldn't keep up quickly enough at the end, and that cost the company its five minutes. [[2]](#r2)

**The follower sees some changes twice.** The slot's position is saved only now and then. After a crash the database may go back a little and send the last changes again, and its manual leaves it to the follower to deal with that. [[11]](#r11) With the version check a repeat is refused. A follower that *adds* instead of *sets* ("stock = stock - 1") would count twice: it must save its position in the same transaction as the change.

<a id="bf-18"></a>
## `BF-18` The Next Page, and Why OFFSET Never Ends
<!-- The Copy, Closer | Two traps in the copy job | What it costs to skip a billion rows, measured -->
How does Milan find his place again? He could count from the first card: "I've done 400,000, so skip 400,000." Or he looks at the last card that he copied and takes the next. `OFFSET` counts, `WHERE id > last` looks.

```text
$ python3 pg.py pages
rows before the page   OFFSET      id > last
           0              0.1 ms       0.08 ms
     500,000             33.5 ms       0.08 ms
   1,000,000             66.2 ms       0.08 ms
   2,000,000            149.1 ms       0.08 ms
   2,999,000            244.7 ms       0.07 ms
```

![Two lines. OFFSET grows with the rows before the page to about 250 ms, id greater than last stays at the bottom](./figures/offset.svg)
*Figure 14: The database has to walk past every row that it skips. With `id > last` the index leads straight to the place. Measured by [pg.py](pg.py) `pages` in PostgreSQL 17 on an Apple M1 Max, 3 million small rows, all in memory, the fastest of five.*

One page is harmless. All pages together aren't: the skipped rows add up to (number of rows)² / (2 × batch). For 1.3 billion rows and batches of 1,000 that's 845,000 billion rows walked past, 650,000 times the table itself. (**calc**) PostgreSQL's manual says it in one sentence: the rows skipped by `OFFSET` still have to be computed inside the server. [[12]](#r12)

There's a second reason. `OFFSET` counts rows that exist *now*. If one of the first is deleted while the job runs, all the others move up by one place, and the row at the border is never copied. `id > last` doesn't notice such things.

<a id="bf-19"></a>
## `BF-19` Rows That the New Store Refuses
<!-- The Copy, Closer |  | Values from years ago that break a batch, and the sum that must add up -->
In every old cabinet there are cards on which nobody can read the name. An old store has orders without a customer, a status in capital letters, a date in the year 0. The new tables are stricter, and one such row makes the whole `INSERT` of 1,000 fail.

- **Put it aside, don't stop, don't repair in passing.** If a batch fails, the job writes it row by row. What's refused goes into a table of its own, with the error message and the original row.
- **People decide per kind, not per row.** 40,000 rows with `SHIPPED` instead of `shipped` are one decision and one line of code. After it the job reads these rows again.
- **The sum must add up for each batch**: read = written + refused because a newer one was there + put aside. 1,000 = 996 + 3 + 1. A job that only counts what it wrote can't tell the 3 from the 1.
- **A silent default is the worst repair.** An empty customer that becomes customer 0 passes every later check, and nobody can find it again.

<a id="ck-20"></a>
## `CK-20` Sums per Range
<!-- Checking | Drawer by drawer | How two numbers replace a thousand rows, and which traps make equal rows look different -->
Zita counts the lines of drawer 14 in both cabinets. The computer has a finer way to count, and it notices a wrong word as well. A [hash function](../../../data-structures-algorithms/hash-based-structures/hash-functions/README.md) makes a number out of any text, and one changed letter gives a completely different number. So each row becomes a number, and the numbers of 1,000 rows are added up.

**Why adding?** Because the new store is eight servers, and the 1,000 rows of a range lie on all of them. Each server adds up its own part, and the eight totals together must be the total of the old store. One hash over the whole text of 1,000 rows couldn't be put together from eight pieces. Each server sends 16 bytes per range, 8 for the total and 8 for the number of rows:

```text
$ python3 model.py copy
...
1.3 M batches of 1,000 rows, sums of 16 bytes: 21 MB from each server instead of 4 TB of rows
```

If two sums differ, the range is cut into smaller ones, until single rows are left.

![A tree. The range 1 to 1000 differs, below it 101 to 200, below it 121 to 130, and at the bottom order 121. Ranges beside it are the same](./figures/tree.svg)
*Figure 15: Each level throws away what's equal. Three of the ten ranges are drawn per level. The numbers are those of [step 4](#by-33).*

If one keeps the sums of all levels, that's a [Merkle tree](../../../data-structures-algorithms/trees/merkle-trees/README.md). For a move it's enough to compute them on demand.

**Equal rows with different sums** are the everyday trouble of this method. Before the first run, both sides have to agree on one spelling:

- **Times**: `2026-12-23 19:14:07+00` and `2026-12-23 20:14:07+01` are the same moment and different text. PostgreSQL prints such a time in the zone that the connection has set. [[20]](#r20) So both connections get the same one.
- **Numbers**: `59.9` and `59.90` are equal as numbers and different as text. Fix the number of decimals before a number becomes text.
- **Order**: whoever hashes 1,000 rows as one text needs the same order on both sides, and two servers can sort names by different rules. Adding doesn't care about the order.
- **Nothing and empty**: `NULL` and `''` are different things to a database. PostgreSQL's `concat` leaves a `NULL` out without a word, so the two make the same text, and the sum hides a real difference. [[21]](#r21)

**What it costs.** At 20,000 rows/s all rows are read once in 18 hours, on both sides. The range is also the unit of the next repeat: an interrupted comparison goes on at the range where it stopped.

<a id="ck-21"></a>
## `CK-21` How Many Rows by Lot
<!-- Checking |  | The sample that finds one wrong row in 100,000, and why it doesn't find ours -->
A hundred cards by lot found nothing. How good is that news? If the share *p* of all rows is wrong, *n* random rows miss every wrong one with the chance (1 - p)^n. For 95 % certainty that has to fall to 5 %, which makes about 3 / p:

```text
$ python3 model.py sample
wrong: 1 in 100             compare          299 rows for 95 %   (3 / share =          300)
wrong: 1 in 1,000           compare        2,995 rows for 95 %   (3 / share =        3,000)
wrong: 1 in 100,000         compare      299,572 rows for 95 %   (3 / share =      300,000)
wrong: 100 in 1.3 billion   compare   38,944,519 rows for 95 %   (3 / share =   39,000,000)
all orders written in a day: 4,000,000 / 5,000 per s = 13 minutes
```

![Three curves on a log axis. Each reaches 95 percent at three times the inverse of its error share: at 300, at 300,000 and at 39 million rows](./figures/sample.svg)
*Figure 16: The same curve three times. An error that's 1,000 times rarer needs 1,000 times as many rows. Drawn from the formula (1 - p)^n, the numbers are those of [model.py](model.py) `sample`.*

By hand: 3 / 0.00001 = 300,000 rows for an error in 1 of 100,000. That's one minute of work, so it's worth doing.

But the [100 wrong orders](#ra-14) of the week are spread over 1.3 billion rows. A sample would need 39 million of them. **The better question is where the errors can be.** They're among the orders that changed, and there are at most 4 million changes a day. All of them can be compared in 13 minutes a night. So lots are for habits, sums for the certainty, and the list of changed rows for every day.

An empty sample also has a meaning in the other direction: no error in 100 cards means, with 95 % certainty, that fewer than 3 in 100 are wrong. For 12,000 cards that still allows 360.

<a id="ck-22"></a>
## `CK-22` Comparing What's Changing
<!-- Checking |  | Telling late from lost, and asking the new store without the customer noticing -->
Zita counts drawer 14 while a slip for it is still in the tray. The totals differ, and nothing is wrong. With 46 changes a second a comparison of Maré's stores always finds something.

**Late or lost** can be told apart by looking twice. The comparer notes the row and both versions, waits 5 seconds, ten times the usual lag, and reads both again:

| First look: old, new | After 5 s: old, new | Means |
|---|---|---|
| 4, 3 | 4, 4 | late. Fine |
| 4, 3 | 5, 4 | the row is changing. Look a third time |
| 4, 3 | 4, 3 | **lost**. Report, and offer the old store's row once more |
| 4, 4 with different text | the same | **an error in the translation** of the row. The worst kind, because no version shows it |
| 3, 4 | 3, 4 | **somebody writes into the new store** who isn't the follower |

**The last two rows need another repair.** `WHERE orders.version < excluded.version` refuses both, since neither 4 < 4 nor 4 < 3 is true. For the wrong translation one first corrects the program and then offers the row with `<=` instead of `<`. That's safe: the same version is the same change, and a newer one still wins. The follower keeps its `<`, or the [echo](#cu-26) would never end. In the last row a person has to decide, because nobody knows which side is right.

**Shadow reads** go one step further. They don't compare rows but answers. When a customer opens "my orders", the old store answers, and for some requests the program asks the new store the same question:

```python
def my_orders(customer):
    answer = old.orders_of(customer)
    if random() < 0.10:                          # 10 % of the readers are enough
        background(compare, customer, answer)    # after the customer has the answer
    return answer                                # always the old one

def compare(customer, answer):
    try:
        if new.orders_of(customer) != answer:
            sleep(5)                             # late or lost?
            if new.orders_of(customer) != old.orders_of(customer):
                report(customer)
    except Exception as e:                       # an error of the new store is a finding, not an outage
        report(customer, e)
```

- **What it finds and rows don't**: a missing index, a different order of the list, a query that takes 2 seconds on the new store. "My orders" is opened 200 times a second at Maré's peak, so 10 % are 20 test questions a second, with real customers' odd cases.
- **The program for this exists.** GitHub's library Scientist runs both ways, returns the old answer, and records the differences, the times and the errors of the new one. [[13]](#r13) Stripe used it for its move. [[1]](#r1)
- **It isn't free.** Notion's shadow reads made the requests slower, and the company took that as the price of certainty. [[2]](#r2) In the code above the customer doesn't wait, but the old store is asked up to twice as well.
- **Someone else should write the comparer.** At Notion copying and checking were programmed by different people, so that one misunderstanding doesn't sit on both sides. [[2]](#r2)

More on the method: [Parallel Run (Shadow Traffic)](../parallel-run/README.md).

<a id="cu-23"></a>
## `CU-23` The Switch in 800 ms
<!-- Cutover, Closer | Stop, drain, go | Where each of the 800 ms goes, and what waits meanwhile -->
On Monday morning nobody may write on a card between the last slip and the first look into the new cabinet. At Maré that gap lasts 0.8 s, and most of it is the way of the last change.

![Time runs down. At 0 ms the shop stops writing. Until 550 ms the last changes arrive, at 600 ms all eight servers have confirmed that they have everything, at 700 ms the program is told, and at 800 ms the first change arrives there](./figures/switch.svg)
*Figure 17: The bar on the left is what customers feel. Most of it is the half second that the last change needs, like every change before it. All times are **set**.*

| ms | Step | What could go wrong here |
|---:|---|---|
| 0 | the old store refuses new changes of orders | a program that isn't on the list [keeps writing](#cu-24) |
| 50 | the last running transactions have finished. The end of the log is position P | one of them hangs. After 2 s one gives up and opens again |
| 550 | the last change before P has arrived | the follower is further behind than expected: the same |
| 600 | the check: all eight servers have confirmed P. The [number givers](#cu-25) were set weeks ago | one server is missing: the same |
| 700 | all servers of the shop learn the new address | one of them misses it. The old store refuses its writes, so it can't do harm |
| 800 | the first change is written in the new store | from here on going back needs the second follower |

```text
$ python3 model.py log
...
switch of 0.8 s: 148 changes wait at the evening peak, 9 at four in the morning
```

That's for all customers at once. At the evening peak 148 changes wait, each for 0.8 s at most, at four in the morning 9. For the [first group](#cu-27), 1 % of the customers, it's one or two. The shop holds these requests and tries again for up to three seconds (**set**), a second longer than the switch may take, so that they also survive one that's given up.

- **It isn't the amount.** In the evening 185 changes/s × 0.5 s = 93 changes are on their way, and the follower could apply them in 93 / 2,000 = 46 ms. They're late because it collects before it sends. A follower that sends at once during the switch makes the pause shorter by nearly half a second.
- **"Refuse" has to happen in the store.** If only the program is told to stop, a server that didn't get the message writes on, into a store that nobody reads any more. A right that's taken away in the database holds for everybody. Only the followers have users of their own and keep theirs.
- **Compare positions, not times.** "The follower is 0 seconds behind" is also what a dead follower reports. "It has confirmed position P" is a fact.
- **Rehearse it.** Everything up to 600 can be tried on a normal day and taken back.

<a id="cu-24"></a>
## `CU-24` Forgotten Writers
<!-- Cutover, Closer |  | How to find the program that nobody has listed before it writes into the old store -->
Once a month a helper comes to the practice and sorts out the cards of animals that have moved away. Nobody told them about the new cabinet. Every old store has such helpers: a report that writes back a mark, a script on a former colleague's computer, a partner with a password from 2019.

- **Look who comes.** The database knows each connection's user and program. Write them down for at least five weeks, so that the monthly job is among them. [Expand & Contract](../expand-contract/README.md) follows such a caller to the end.
- **One user per program.** If ten programs share one password, the list has one line.
- **Take the right away early, for a minute.** In phase 4 the right to write is taken from every user who isn't on the list. Whoever complains is on the list from then on.
- **When the last group of customers has moved, it's taken from all.** Until then [a trigger](#cu-27) guards the groups that have left. `REVOKE INSERT, UPDATE, DELETE ON orders FROM shop, reports, ...;` stops them in the database. The follower that will carry changes back isn't in that list. `REVOKE` doesn't stop a *superuser*, who passes every check of rights. [[14]](#r14) So no program may run as one.

A forgotten writer is found by the comparer too, one phase later: a row in the old store has a version that never went through the switch.

<a id="cu-25"></a>
## `CU-25` Things That Aren't Rows
<!-- Cutover, Closer |  | Number givers, triggers, rights and table shapes that a copy leaves behind -->
The cards are all there. But the stamp with the next patient number is still in the old desk, and the bell that rings when a rabid dog is entered hangs on the old drawer. A database has such things too, and a copy of rows brings none of them.

| Thing | What happens if it's forgotten | What to do |
|---|---|---|
| **Sequence**, the counter that gives out the next order number | a new server starts at 1, and the first order fails because number 1 is taken. Or two servers give out the same number, and in the old store, where all orders meet again, only one of the two finds a place | ranges that never meet, see below |
| **Trigger**, a rule that runs at each change | it fires for copied rows as well, and 1.3 billion old orders send their mail again | switch it off for the copy, on at the switch |
| **Rights and users** | everything works for the superuser who tests, and nothing for the shop | bring them over in phase 1, test as the shop |
| **Changes of the table's shape** | a new column in the old store, and the follower stops | no changes during the move, or in the new store first |
| **Numbers about the data** (statistics) | the database plans its first queries badly | run `ANALYZE` before the switch. The manual strongly recommends it after loading much data [[22]](#r22) |

**Numbers for nine givers.** While customers move in groups, the old store and eight new servers give out order numbers at the same time. So each gets its own: the old store goes on from 1.3 billion, and new server *k* (0 to 7) starts at 2,000,000,000 + *k* and counts in steps of 8. No two ever meet. The column has to be a `bigint`: a four-byte `integer` ends at 2,147,483,647, and the new numbers would reach that after 147 days. The old store adds a million a day, so it needs 700 days to reach 2 billion. (**calc**) And if one goes back, the old counter simply continues in its own range.

PostgreSQL's built-in replication has the same gaps, and its manual lists them: in version 17 it doesn't carry sequences, table shapes or large objects. [[15]](#r15) Version 19 can bring the sequences over on command, and it still doesn't follow each change of them. [[16]](#r16) Its apply process doesn't fire ordinary triggers. [[17]](#r17) A follower of your own is an ordinary client, and for it they do fire, unless its connection sets `session_replication_role = replica`. Only a superuser may do that, or a user who was given the right to this one setting. It also switches off the checks of foreign keys, the rules that a row in another table must exist. [[23]](#r23)

<a id="cu-26"></a>
## `CU-26` The Way Back & the Echo
<!-- Cutover, Closer |  | How the old store stays complete, and why a change doesn't run in circles -->
The drawers in the corridor are still written into. Without that the way back would end after the first new line: going back would mean losing every order since the switch.

**The echo.** Two followers run, one in each direction. The change with version 5 goes from new to old. There it's a change, so it stands in the old store's log. The first follower reads it and carries it to the new store, and so on without end. With versions the circle ends after one round: the new store has version 5 already, and 5 < 5 is false. That only works if a follower writes the version as it came. The trigger that counts it up for everybody else has to leave the followers' users alone, or each round makes a new version and the circle never ends. PostgreSQL's own replication marks where a change came from. A subscription with `origin = none` takes only changes that were made there directly, but the default is `any`. [[18]](#r18)

**When does the way back end?** Not on a date, but with the first order that the old store can't hold: a new status, a longer name, a number that's too large. So nothing new is built on the new store in weeks 8 and 9. And the way back has to be used once, for a small group of customers, before anybody relies on it. Two weeks are 14 × 4 M = 56 million changes that the old store has to take as well. (**calc**)

**Taking it away.** The last step is the one that's left undone. A second follower that nobody needs any more costs two stores, holds back the log when it stops, and lets the next colleague wonder which store is right. The date for week 9 was set in week 1. First the rights to read are taken away, for a few days, then the store is switched off, and a last copy is kept as long as the law wants it.

<a id="cu-27"></a>
## `CU-27` One Percent First
<!-- Cutover, Closer |  | Switching customers in groups, and what gets harder while both stores count -->
Zita could move the animals from A to C first and wait a week. If something is wrong with the new cabinet, it's wrong for a few animals.

Maré divides the 20 million customers into 100 groups by their number. One group is 200,000 customers with about 10,000 orders and 40,000 changes a day. (**calc**) The switch of the last topic runs per group: 1 group, then 10, then all.

- **Each customer has one store that counts**, never two. The program looks it up, and the old store refuses changes for groups that have left, through a trigger that knows the list. It lets one user through: the follower that carries the changes back.
- **Both followers run during that week.** Each store is complete within half a second, for all groups. So a list over all customers, such as "what does the warehouse pack today", can be read from either.
- **A group must be closed in itself.** Orders of one customer never change another's. In a bank they do: a transfer from a moved customer to one who hasn't moved is a transaction over two stores. Then slices need another cut, or there is none.
- **What the slice proves**: the new store works with real customers. **What it doesn't**: that it holds the load of all. One percent of the load is no test of a hundred. For that there's the shadow read, at 100 % of the readers for an evening.

<a id="rc-28"></a>
## `RC-28` Stripe's Subscriptions, 2017
<!-- Real Cases | Two moves and a warning | Four phases with hundreds of millions of records and no pause -->
**What people saw.** Nothing, and that was the aim. Shops charge their customers through Stripe at every hour, and a pause wasn't possible. How long the move took isn't said in the report. [[1]](#r1)

**What happened inside.** A subscription ("charge this customer every month") was stored as a part of the customer's record. When customers could have many of them, that became slow, so subscriptions got a table of their own. There were hundreds of millions. At one second for each, 100 million alone would take more than three years, one after the other: 100,000,000 s / 31,536,000 s = 3.2. [[1]](#r1)

| Phase | What the system did |
|---|---|
| 1 | new subscriptions are written to both tables. An old one is copied when it changes, and at the end a fleet of programs copies the rest |
| 2 | readers: Scientist asks both tables and raises an alarm at a difference. Then the new table answers |
| 3 | writers: the order is turned around. The new table is written first, the old one becomes the archive. Code that still uses the old field gets an error |
| 4 | nothing writes to the old place any more, and the old field is emptied and removed |

**The decision that carried it**: finding the rows that were still missing would have needed many expensive queries in the live database. Stripe made the list from a copy of the database in Hadoop, a system for computing over large files, and ran the same job again at the end, to see that nothing was missing. No change to the code was larger than a few hundred lines. [[1]](#r1)

**For your move**: phase 3 is the way back of this page, done by the program itself. It's also the part that Stripe calls the hardest, since the code that changed subscriptions was spread over many services.

**In the practice**: they wrote on both cards, asked both cabinets until the answers agreed, then changed which card is written first, and in the end glued the old drawers shut.

<a id="rc-29"></a>
## `RC-29` Notion's 480 Pieces, 2021
<!-- Real Cases |  | A change table, three days of copying, and five minutes that were left over -->
**What people saw.** Five minutes of announced maintenance. [[2]](#r2)

**What happened inside.** Everything in Notion is a *block*, and all blocks were in one PostgreSQL. They were divided into 480 logical parts on 32 databases. The report weighs three ways to keep both sides in step:

| Way | What Notion said about it |
|---|---|
| write to both directly | any problem with one of the two writes makes them differ: too unreliable for its most important data |
| PostgreSQL's logical replication | couldn't keep up with the writes to the block table during the first copy |
| an audit log, that is a change table, and a program that catches up | **chosen** |

The copy took about three days, on a machine with 96 CPUs. It compared versions and left out rows that had been changed more recently, so that copying and catching up could run in any order. For the check, a program picked random places in the range of row numbers and compared the rows next to them, since reading everything was too expensive. Shadow reads came on top. [[2]](#r2)

**The cause of the five minutes** was the speed of the catch-up program. When the writes were stopped, it still had to bring over the rest. Notion wrote that one more week of work on it, to get below 30 seconds, might have made a switch without a pause possible. [[2]](#r2)

**What was ready and not needed**: a change table in the other direction, tested, to go back to the single database. [[2]](#r2)

**For your move**: the pause at the end is as long as the follower is behind. Measure the lag in phase 2, not on the evening of the switch.

**In the practice**: the slips in the tray were many on the last evening, and everybody waited while Milan carried them over.

<a id="rc-30"></a>
## `RC-30` TSB, April 2018
<!-- Real Cases |  | All accounts arrived to the penny, and customers still couldn't get at their money -->
**What people saw.** TSB, a British bank with about 5.2 million customers, moved to a new computer system on the weekend of 20 to 22 April 2018. From Sunday on, some customers couldn't log in or got messages such as "your session has expired". They turned to the telephone, the waiting times grew, and then queues formed in the branches. The bank didn't return to normal operation until 10 December 2018. [[4]](#r4)

![A corner building with a bank branch on the ground floor, on a wet winter day. The windows are lit](./figures/tsb.jpg)
*Figure 18: A branch of TSB in Newport, Wales, in December 2016, sixteen months before the move. When app and telephone failed, queues formed in busy branches. Photo: Jaggery, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:TSB_branch_in_Newport_city_centre_-_geograph.org.uk_-_5277873.jpg).*

**What happened inside.** The data wasn't the problem. TSB says that every customer account was transferred to the penny. [[5]](#r5) The new system ran in two data centers at once, and each request could go to either. A customer who had logged in at one had to stay there. That didn't work:

```mermaid
flowchart LR
    C["Customer's app"] --> G["Distributor<br/>for both"]
    subgraph A["Data center A"]
        A1["App server"]
        A2["Login software<br/>knows the customer"]
    end
    subgraph B["Data center B"]
        B2["Login software<br/>knows nobody"]
    end
    G --> A1
    A1 -. "meant: stay inside" .-> A2
    A1 -->|"real: outside again"| G
    G -->|"sometimes"| B2
    B2 --> E["Your session<br/>has expired"]
```
*Figure 19: Each data center has a distributor of its own for such questions. They went to the one for both instead, which sometimes chose the other side. Simplified after the regulator's report [[4]](#r4).*

A second mistake made it worse: the login software had been set up as one group across both data centers. [[4]](#r4)

| When | What happened |
|---|---|
| 28 February 2018 | a meeting on testing decides that the load test shall run on both data centers together, as the bank will use them later |
| later | the bank accepts a counter-proposal of the company that builds the system: test only one. Otherwise services that are already live, such as cash machines, would be interrupted for three to four hours |
| 20 to 22 April 2018 | the main move. Some services had moved before, most of it moves now |
| 22 April | the system opens, and the trouble begins |
| 23 April | about 10 % of the logins to internet banking succeed. Whoever gets through on the telephone waits about 90 minutes [[4]](#r4) |
| 10 December 2018 | back to normal operation |
| by 7 April 2019 | 225,492 complaints, £32,705,762 paid to customers |
| 20 December 2022 | two regulators fine the bank £29.75 million [[4]](#r4) and £18.9 million [[3]](#r3) |

**The cause**, in the regulator's words, was mainly "issues with IT configuration, capacity and coding". It found that the test of both data centers together would probably have shown the fault in the configuration. The risk of leaving it out was never reported. [[4]](#r4) TSB's board named the two data centers as well: they should have been identical, and in certain areas they weren't. [[5]](#r5)

**And there was no way back.** The regulator notes that the bank couldn't have returned to the old system, which belonged to its former owner, Lloyds. [[4]](#r4) So every fault had to be repaired while the customers waited. The regulator's notice mentions fixes in the first days, for instance for a fault that showed some customers too much. It doesn't tell how the configuration of the two data centers was corrected.

**For your move**, three rules follow:

- **Equal rows are not a working system.** [Shadow reads](#ck-22) test the answers of the new store, not logins and sessions. The whole new system has to be tried under load, from the login to the payment, in exactly the setup in which it will run: here with both data centers together.
- **[One percent first](#cu-27)**: the bank had reasons against slices, among them two platforms with two operators. Then the test has to be all the more like the real thing.
- **[The way back](#cu-26)** is part of the move. If there is none, that's a sentence for the board and not a footnote for engineers.

**In the practice**: every card was in the new cabinet, complete to the last line. But it had two doors, the key for one was handed out at the other, and the old drawers had been given away.

Can you lose Bruno's fourth line on your own laptop, and find it again?

# Build your own
Two small stores, a shop that never stops, and a move that survives it. Python 3.9 or later is enough, its standard library brings the database SQLite. Put all files into one folder: each step uses the ones before it.

<a id="by-31"></a>
## `BY-31` Two Stores & Bruno's Race
<!-- Build Your Own | In five steps | A copy that's right in a quiet shop and wrong in a busy one -->
**Step 1** is Zita's first plan: write on both cards, then copy the old ones. Save it as `step1.py`.

```python
# Step 1: every change goes into both stores, and a copy brings the old rows over
import sqlite3

PUT = """INSERT INTO orders VALUES (?, ?, ?) ON CONFLICT (id) DO UPDATE
         SET status = excluded.status, version = excluded.version"""

def store(rows=0):
    db = sqlite3.connect(":memory:", isolation_level=None)   # each statement is its own commit
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, status TEXT, version INTEGER)")
    db.executemany("INSERT INTO orders VALUES (?, 'shipped', 3)", [(i,) for i in range(1, rows + 1)])
    return db

def row(db, id):
    return db.execute("SELECT * FROM orders WHERE id = ?", (id,)).fetchone()

def change(old, new, id, status):                            # the shop: both cards
    old.execute("UPDATE orders SET status = ?, version = version + 1 WHERE id = ?", (status, id))
    new.execute(PUT, row(old, id))

def differ(old, new):
    a, b = (set(db.execute("SELECT * FROM orders")) for db in (old, new))
    return sorted({r[0] for r in a ^ b})                     # ids whose rows aren't the same

if __name__ == "__main__":
    old, new = store(1000), store()
    change(old, new, 413, "delivered")
    print("before the copy:", len(differ(old, new)), "orders differ")
    new.executemany(PUT, old.execute("SELECT * FROM orders").fetchall())
    print("after the copy: ", len(differ(old, new)), "orders differ")
```

```text
$ python3 step1.py
before the copy: 999 orders differ
after the copy:  0 orders differ
```

One order was changed on both sides, the other 999 came with the copy. Nothing is wrong, because nobody wrote while the copy ran.

**Step 2** lets the shop go on. While a batch of 100 rows is in the job's hand, five orders change, wherever they happen to be. In the fifth batch Bruno's order 413 is one of them. The new idea is `GUARD`, the comparison of versions.

```python
# Step 2: the shop keeps working while a batch is in the copier's hand
import random, sys
from step1 import PUT, store, row, change, differ

GUARD = PUT + " WHERE orders.version < excluded.version"     # only a newer row may replace a row

def batch(db, last, size=100):
    return db.execute("SELECT * FROM orders WHERE id > ? ORDER BY id LIMIT ?", (last, size)).fetchall()

def move(put, seed=1):
    old, new, rng, last = store(1000), store(), random.Random(seed), 0
    while rows := batch(old, last):                          # 1. Milan reads 100 rows ...
        for _ in range(5):                                   # 2. ... 5 orders change meanwhile ...
            change(old, new, rng.randint(1, 1000), "delivered")
        if last == 400:
            change(old, new, 413, "delivered")               #    ... and one of them is Bruno's
        new.executemany(put, rows)                           # 3. ... and he files what he read
        last = rows[-1][0]                                   # the bookmark: go on after this id
    return old, new

if __name__ == "__main__":
    old, new = move({"blind": PUT, "version": GUARD}[sys.argv[1]])
    wrong = differ(old, new)
    print(len(wrong), "orders differ:", wrong)
    print("order 413   old", row(old, 413)[1:], "  new", row(new, 413)[1:])
```

**Break it** first, with the copy that puts its rows on top:

```text
$ python3 step2.py blind
6 orders differ: [121, 413, 444, 606, 903, 993]
order 413   old ('delivered', 4)   new ('shipped', 3)
```

Six orders are *shipped* in the new store for ever. The formula of [the race](#ra-12) says the same: 5 changes per batch × 10 batches × 100/1,000 of the rows in hand = 5, plus Bruno. Now with the check:

```text
$ python3 step2.py version
0 orders differ: []
order 413   old ('delivered', 4)   new ('delivered', 4)
```

<a id="by-32"></a>
## `BY-32` Kill It, Then Add the Log
<!-- Build Your Own |  | A program that dies at four places, with a dual write and with a log -->
**Step 3** turns out the lights. You start it with `python3 step3.py`. A program that has died can't report what it left behind, so there are two: the one you start is the observer. It starts the file a second time, and that second program does the work and dies at a chosen place. `os._exit` ends it at once, as if somebody had pulled the plug. Then the observer compares the two stores. `write` is Zita's carbon paper: row and slip in one transaction. `follow` is Milan with his list.

```python
# Step 3: the program dies between two writes. First with dual writes, then with a log
import os, sqlite3, subprocess, sys, tempfile
from step1 import PUT, row, differ
from step2 import GUARD

def dies(point):                                             # killed here, without a goodbye
    if len(sys.argv) > 3 and sys.argv[3] == point:
        os._exit(9)

def open_store(path):
    db = sqlite3.connect(path, isolation_level=None)
    db.executescript("""CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, status TEXT, version INTEGER);
        CREATE TABLE IF NOT EXISTS log (pos INTEGER PRIMARY KEY, id INTEGER, status TEXT, version INTEGER);
        CREATE TABLE IF NOT EXISTS mark (pos INTEGER);""")
    return db

def write(db, id, status):                                   # row and log record: one commit
    db.execute("BEGIN IMMEDIATE")
    db.execute("UPDATE orders SET status = ?, version = version + 1 WHERE id = ?", (status, id))
    dies("before the commit")
    db.execute("INSERT INTO log (id, status, version) SELECT * FROM orders WHERE id = ?", (id,))
    db.execute("COMMIT")

def follow(source, target, limit=-1):                        # carry the slips over, in order
    done = target.execute("SELECT coalesce(max(pos), 0) FROM mark").fetchone()[0]
    for pos, *r in source.execute("SELECT * FROM log WHERE pos > ? ORDER BY pos LIMIT ?", (done, limit)).fetchall():
        target.execute(GUARD, r)
        dies("before the bookmark")
        target.execute("INSERT INTO mark VALUES (?)", (pos,))

def work(way, folder):
    old, new = (open_store(f"{folder}/{name}.db") for name in ("old", "new"))
    if way == "dual":
        old.execute("UPDATE orders SET status = 'delivered', version = 4 WHERE id = 413")
        dies("after the commit")
        new.execute(PUT, row(old, 413))
    else:
        write(old, 413, "delivered")
        dies("after the commit")
        follow(old, new)

if __name__ == "__main__" and len(sys.argv) > 2:
    work(sys.argv[2], sys.argv[1])
elif __name__ == "__main__":
    for way, point in [("dual", "after the commit"), ("log", "before the commit"),
                       ("log", "after the commit"), ("log", "before the bookmark")]:
        with tempfile.TemporaryDirectory() as folder:
            old, new = (open_store(f"{folder}/{name}.db") for name in ("old", "new"))
            for db in (old, new):
                db.executemany("INSERT INTO orders VALUES (?, 'shipped', 3)", [(i,) for i in range(1, 1001)])
            code = subprocess.run([sys.executable, __file__, folder, way, point]).returncode
            dead = len(differ(old, new))
            if way == "log":
                follow(old, new)                             # the follower starts again at its bookmark
            print(f"{way:4} killed {point:19} (exit {code})  differ: {dead}, after a restart: {len(differ(old, new))}"
                  f"   old {row(old, 413)[1]}, new {row(new, 413)[1]}")
            old.close(), new.close()
```

```text
$ python3 step3.py
dual killed after the commit    (exit 9)  differ: 1, after a restart: 1   old delivered, new shipped
log  killed before the commit   (exit 9)  differ: 0, after a restart: 0   old shipped, new shipped
log  killed after the commit    (exit 9)  differ: 1, after a restart: 0   old delivered, new delivered
log  killed before the bookmark (exit 9)  differ: 0, after a restart: 0   old delivered, new delivered
```

- **The dual write** has lost the change, and no restart brings it back. The program that knew about it is gone.
- **The log, killed before the commit**: the change never happened, in neither store. The customer got no answer and tries again.
- **Killed after the commit**: late, and not lost. The follower goes on after its bookmark.
- **Killed before the bookmark**: the follower applies the same record twice, and `GUARD` refuses the second time.

<a id="by-33"></a>
## `BY-33` Find the Wrong Rows
<!-- Build Your Own |  | 51 pairs of sums that find six orders among a thousand -->
**Step 4** takes the damaged stores of step 2 and pretends not to know what's wrong.

```python
# Step 4: compare range by range, look closer only where two sums differ, and repair
import hashlib
from step1 import PUT, row, differ
from step2 import GUARD, move

def number(r):                                               # one number for one row, made from every letter in it
    return int.from_bytes(hashlib.sha256(repr(r).encode()).digest()[:8], "big")

def total(db, lo, hi):                                       # one drawer: how many rows, and all their numbers added up
    rows = db.execute("SELECT * FROM orders WHERE id BETWEEN ? AND ?", (lo, hi)).fetchall()
    return len(rows), f"{sum(map(number, rows)) % 2**64:016x}"

def compare(old, new, lo, hi, seen, parts=10):
    a, b = total(old, lo, hi), total(new, lo, hi)
    seen.append((lo, hi, a, b))
    if a == b:
        return []
    if hi - lo < parts:                                      # small enough: row by row
        return [id for id in range(lo, hi + 1) if row(old, id) != row(new, id)]
    step = (hi - lo + 1) // parts
    return [id for x in range(lo, hi, step) for id in compare(old, new, x, x + step - 1, seen, parts)]

if __name__ == "__main__":
    old, new = move(PUT)                                     # the blind copy of step 2
    seen = []
    wrong = compare(old, new, 1, 1000, seen)
    for lo, hi, a, b in seen[:7]:
        print(f"{lo:4} to {hi:4}   old {a[0]:4} rows {a[1]}   new {b[0]:4} rows {b[1]}   {'same' if a == b else 'DIFFERENT'}")
    print("...")
    print(len(seen), "pairs of sums for 1,000 orders found", wrong)
    assert wrong == differ(old, new)
    new.executemany(GUARD, [row(old, id) for id in wrong])
    print("after the repair:", len(compare(old, new, 1, 1000, [])), "differ")
```

```text
$ python3 step4.py
   1 to 1000   old 1000 rows b736c9398f9174db   new 1000 rows 1026f937988fdece   DIFFERENT
   1 to  100   old  100 rows 582fa865b6e49e1b   new  100 rows 582fa865b6e49e1b   same
 101 to  200   old  100 rows 58d61a430942f2ba   new  100 rows e771e30c0511c976   DIFFERENT
 101 to  110   old   10 rows 9eab97f93ec3489f   new   10 rows 9eab97f93ec3489f   same
 111 to  120   old   10 rows 172b54280d5f780e   new   10 rows 172b54280d5f780e   same
 121 to  130   old   10 rows 241cb518c003a9f3   new   10 rows b2b87de1bbd280af   DIFFERENT
 131 to  140   old   10 rows a04e1605c149a1fd   new   10 rows a04e1605c149a1fd   same
...
51 pairs of sums for 1,000 orders found [121, 413, 444, 606, 903, 993]
after the repair: 0 differ
```

The six wrong orders lie in four of the ten hundreds. So it takes 1 sum for everything, 10 for the hundreds and 4 × 10 for the tens inside the four: 51 on each side. Only in the six tens that still differ are single rows compared, 60 of 1,000.

In the output you see the program walk down: everything differs, 1 to 100 doesn't, 101 to 200 does, and there it's the rows 121 to 130. Then the repair offers the rows of the old store with `GUARD`, and the second comparison finds nothing.

<a id="by-34"></a>
## `BY-34` Move While the Shop Is Open
<!-- Build Your Own |  | Copy, follow, switch, 200 changes, and back again without a lost order -->
**Step 5** puts it together. `Shop` has one customer per tick, and every fifth of them places a new order. `switch` is the five steps of [Switch & Way Back](#sw-10).

```python
# Step 5: the whole move while the shop is open: follow, copy, compare, switch, and back again
import random, tempfile
from step1 import differ
from step2 import GUARD, batch
from step3 import open_store, write, follow

def place(db):                                               # a new order gets the next free number
    id = db.execute("SELECT max(id) + 1 FROM orders").fetchone()[0]
    db.execute("BEGIN")
    db.execute("INSERT INTO orders VALUES (?, 'placed', 1)", (id,))
    db.execute("INSERT INTO log (id, status, version) VALUES (?, 'placed', 1)", (id,))
    db.execute("COMMIT")

class Shop:
    def __init__(self, db):
        self.db, self.open, self.waiting, self.done, self.rng = db, True, 0, 0, random.Random(7)
    def tick(self):                                          # one customer: every fifth places an order
        self.waiting += 1
        while self.open and self.waiting:
            n = self.db.execute("SELECT max(id) FROM orders").fetchone()[0]
            place(self.db) if self.rng.random() < 0.2 else write(self.db, self.rng.randint(1, n), "changed")
            self.waiting, self.done = self.waiting - 1, self.done + 1

def switch(shop, source, target):
    shop.open = False                                        # 1. nobody may write
    for _ in range(3):
        shop.tick()                                          #    three customers come and wait
    follow(source, target)                                   # 2. carry over what's left
    assert differ(source, target) == []                      # 3. compare
    held, shop.db, shop.open = shop.waiting, target, True    # 4. the other store, and go
    shop.tick()
    return held

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        old, new = (open_store(f"{folder}/{name}.db") for name in ("old", "new"))
        old.executemany("INSERT INTO orders VALUES (?, 'shipped', 3)", [(i,) for i in range(1, 1001)])
        shop, last = Shop(old), 0
        while rows := batch(old, last):                      # copy and follow at the same time
            for _ in range(5):
                shop.tick()
            new.executemany(GUARD, rows)
            follow(old, new, limit=4)                        # the follower is a little slower than the shop
            last = rows[-1][0]
        print(f"copied up to order {last}, {shop.done} changes meanwhile, {len(differ(old, new))} orders still differ")
        print("switch to the new store:", switch(shop, old, new), "customers waited")
        for _ in range(200):
            shop.tick()
        print(f"200 changes later {len(differ(old, new))} orders are missing or old in the old store")
        follow(new, old)
        print("the way back is carried over:", len(differ(old, new)), "orders differ")
        print("switch back to the old store:", switch(shop, new, old), "customers waited")
        for _ in range(50):
            shop.tick()
        rows = old.execute("SELECT count(*), max(id) FROM orders").fetchone()
        print(f"{shop.done} changes in all, {rows[0]} orders, highest number {rows[1]}")
```

```text
$ python3 step5.py
copied up to order 1012, 55 changes meanwhile, 9 orders still differ
switch to the new store: 3 customers waited
200 changes later 187 orders are missing or old in the old store
the way back is carried over: 0 orders differ
switch back to the old store: 3 customers waited
313 changes in all, 1067 orders, highest number 1067
```

- **Line 1**: the follower was slower than the shop on purpose, so the stores still differ after the copy. That's normal: late, not lost.
- **Line 2**: the switch lets the follower finish, and the `assert` would stop the program if one row differed.
- **Line 3** is a move without a way back. After 200 changes the old store has old or missing orders, and going back now would lose them. The second follower repairs that in line 4.
- **The last line**: 1,000 orders at the start and 67 new ones. The numbers have no gap, on either side of either switch. Here one store gives out numbers at a time, so "highest plus one" is enough. With [groups of customers](#cu-25) it isn't.

What's missing compared to Maré: two programs that really run at the same time, and a network. The order of the steps stays the same.

<a id="by-35"></a>
## `BY-35` Exercises
<!-- Build Your Own |  | Four exercises from a sum to a table with 20 billion rows -->
**1. Only in the evening.** The copy job runs only in the busiest hours, when four times as many orders change. How many old copies does a blind job make? And with batches of 500 rows that take half as long?

<details><summary>Answer</summary>

34.7 × 4 = 139 changes/s, × 0.12 s = 17 orders. With half the batch a copy is in hand for half the time: 139 × 0.06 = 8. The number of batches doubles, and that doesn't matter, since each row is still in hand only once.

</details>

**2. The order that came back.** While order 413 is in the job's hand, it's deleted in both stores. What does the new store hold afterwards, although the job uses `GUARD`? Repair it without changing the job.

<details><summary>Answer</summary>

`GUARD` compares with the row that's there, and there is none. So the old copy goes in:

```text
$ python3 answers.py delete
old: None   new: (413, 'shipped', 3)
```

The cure is a tombstone. Instead of deleting, the shop empties the row and counts the version up:

```text
$ python3 answers.py erase
old: (413, 'erased', 4)   new: (413, 'erased', 4)
```

The whole program for this exercise and the next:

```python
# Answers to exercises 2 and 3. Run: python3 answers.py delete | erase | nothing | guard
import sys
from step1 import store, row
from step2 import GUARD, batch

NOTHING = "INSERT INTO orders VALUES (?, ?, ?) ON CONFLICT (id) DO NOTHING"

def gone(erase):                                             # order 413 goes while its copy is in Milan's hand
    old, new = store(1000), store()
    rows = batch(old, 400)
    if erase:                                                # the row stays, empty and with a new version
        old.execute("UPDATE orders SET status = 'erased', version = version + 1 WHERE id = 413")
        new.execute(GUARD, row(old, 413))
    else:
        for db in (old, new):
            db.execute("DELETE FROM orders WHERE id = 413")
    new.executemany(GUARD, rows)
    print("old:", row(old, 413), "  new:", row(new, 413))

def follower(rule):                                          # the copy came first, now the log brings a change
    new = store()
    for r in [(413, "shipped", 3), (413, "delivered", 4)]:
        new.execute(rule, r)
    print("new:", row(new, 413))

{"delete": lambda: gone(False), "erase": lambda: gone(True),
 "nothing": lambda: follower(NOTHING), "guard": lambda: follower(GUARD)}[sys.argv[1]]()
```

The empty rows are deleted for good when the move is over, on both sides.

</details>

**3. Never touch what's there.** A colleague proposes a simpler rule: `ON CONFLICT (id) DO NOTHING`. For the copy job it works. Why not for the follower?

<details><summary>Answer</summary>

The job may only fill empty places, so "nothing" is right for it. The follower has to replace old rows with newer ones. If the copy came first, the change from the log is thrown away:

```text
$ python3 answers.py nothing
new: (413, 'shipped', 3)
```

With the version check it arrives:

```text
$ python3 answers.py guard
new: (413, 'delivered', 4)
```

And for the job the simple rule is only right as long as nobody writes an older row before it. `GUARD` is right for both.

</details>

**4. Twenty billion rows.** Another table has 20 billion small rows. One job copies 20,000 a second. How long does it take, how long with eight jobs side by side, and do eight jobs make eight times as many old copies?

<details><summary>Answer</summary>

20,000,000,000 / 20,000 = 1,000,000 s = 11.6 days. Eight jobs, each with its own range of numbers, need 1.4 days, if the disks can give eight times as much. The number of old copies stays the same: each row is in one job's hand, once, for as long as before. More jobs shorten the move and not the time in hand.

</details>

The tables and graphs of Level 3 come from `python3 model.py races losses sample copy log`. With PostgreSQL 17 on your computer, `python3 pg.py log`, `clock` and `pages` show the real log, the wrong clock and the slow `OFFSET`.

# Reference
For looking things up later.

<a id="rf-36"></a>
## `RF-36` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right in a planning meeting -->
| Often said | Why it's wrong |
|---|---|
| "We write to both, so they're the same" | only as long as nothing fails between the two. 1 in 100,000 makes 280 lost writes a week at Maré ([RA-14](#ra-14)) |
| "We retry, so nothing gets lost" | the program that should retry may be the one that died |
| "We copy first and then switch on the double writing" | what changes in between on copied rows is in neither ([LG-16](#lg-16)) |
| "The table is huge, so the race is likely" | its size doesn't count. Changes per second × time in hand does ([RA-12](#ra-12)) |
| "The later `updated_at` wins" | a transaction that began earlier can commit later ([RA-13](#ra-13)) |
| "The number of rows is equal" | Bruno's row is there. It's old |
| "We compared 10,000 rows by lot and all were right" | that rules out errors above 3 in 10,000, not a hundred in a billion ([CK-21](#ck-21)) |
| "The data is right, so we can switch" | TSB's accounts were right to the penny ([RC-30](#rc-30)) |
| "We can always go back" | only while the old store gets every change ([CU-26](#cu-26)) |

<a id="rf-37"></a>
## `RF-37` Formulas & Glossary
<!-- Reference |  | Six formulas with Maré's numbers, and the words of this page -->
| What | Formula | Maré |
|---|---|---|
| Time of the copy | rows / (rows/s) | 1.3 B / 5,000 = 72 h |
| Old copies of a blind job | changes of existing rows/s × mean time in hand | 34.7 × 0.12 = 4.2 |
| Lost second writes | changes × failure rate | 28 M / 100,000 = 280 a week |
| Rows that are late, with a log | changes/s × lag | 46.3 × 0.5 = 23 |
| Time to catch up | backlog / (speed of the follower - changes/s) | 10 M / 1,953.7 = 1.4 h |
| Sample for 95 % | 3 / share of wrong rows | 3 / 0.00001 = 300,000 |

| Word | In one sentence |
|---|---|
| **Backfill** | copying the rows that existed before the double writing began |
| **Change data capture** | reading a database's changes from its log |
| **Cutover** | the moment at which the new store becomes the one that counts |
| **Drain** | letting the follower apply what's left, while nobody writes |
| **Idempotent** | can run twice with the same result as once |
| **Lag** | how far a follower is behind |
| **Replication slot** | a bookmark in the log that the database keeps for a follower |
| **Shadow read** | asking the new store too, without using its answer |
| **Slice** | a group of customers that is switched together |
| **Tombstone** | a row that says "this was deleted", with a version |

<a id="rf-38"></a>
## `RF-38` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Jacqueline Xu, "Online migrations at scale", Stripe, 2 February 2017 [link](https://stripe.com/blog/online-migrations) | `read` |
| <a id="r2"></a>2 | Garrett Fidalgo, "Herding elephants: Lessons learned from sharding Postgres at Notion", 6 October 2021 [link](https://www.notion.so/blog/sharding-postgres-at-notion) | `read` |
| <a id="r3"></a>3 | Prudential Regulation Authority, Final Notice to TSB Bank plc, 20 December 2022 [link](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/regulatory-action/final-notice-from-pra-to-tsb-bank.pdf) | `read` |
| <a id="r4"></a>4 | Financial Conduct Authority, Final Notice to TSB Bank plc, 20 December 2022 [link](https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf) | `read` |
| <a id="r5"></a>5 | TSB, "TSB Board publishes independent review of 2018 IT Migration", November 2019 [link](https://www.tsb.co.uk/news-releases/slaughter-and-may/) | `read` |
| <a id="r6"></a>6 | Martin Kleppmann, "Using logs to build a solid data infrastructure (or: why dual writes are a bad idea)", 27 May 2015 [link](https://martin.kleppmann.com/2015/05/27/logs-for-data-infrastructure.html) | `read` |
| <a id="r7"></a>7 | PostgreSQL 17, Logical Replication Message Formats [link](https://www.postgresql.org/docs/17/protocol-logicalrep-message-formats.html) | `read` |
| <a id="r8"></a>8 | PostgreSQL 17, Streaming Replication Protocol, CREATE_REPLICATION_SLOT [link](https://www.postgresql.org/docs/17/protocol-replication.html) | `read` |
| <a id="r9"></a>9 | Andreakis, Papapanagiotou, "DBLog: A Watermark Based Change-Data-Capture Framework", 2020 [link](https://arxiv.org/abs/2010.12597) | `read` |
| <a id="r10"></a>10 | PostgreSQL 17, Replication settings, max_slot_wal_keep_size [link](https://www.postgresql.org/docs/17/runtime-config-replication.html) | `read` |
| <a id="r11"></a>11 | PostgreSQL 17, Logical Decoding Concepts [link](https://www.postgresql.org/docs/17/logicaldecoding-explanation.html) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17, LIMIT and OFFSET [link](https://www.postgresql.org/docs/17/queries-limit.html) | `read` |
| <a id="r13"></a>13 | GitHub, Scientist, README [link](https://raw.githubusercontent.com/github/scientist/2cd5c16210a4f4c938f48395b2860ebe0ccf56e7/README.md) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17, Role Attributes [link](https://www.postgresql.org/docs/17/role-attributes.html) | `read` |
| <a id="r15"></a>15 | PostgreSQL 17, Logical Replication, Restrictions [link](https://www.postgresql.org/docs/17/logical-replication-restrictions.html) | `read` |
| <a id="r16"></a>16 | PostgreSQL 19, Logical Replication, Restrictions [link](https://www.postgresql.org/docs/19/logical-replication-restrictions.html) | `read` |
| <a id="r17"></a>17 | PostgreSQL 17, Logical Replication, Architecture [link](https://www.postgresql.org/docs/17/logical-replication-architecture.html) | `read` |
| <a id="r18"></a>18 | PostgreSQL 17, CREATE SUBSCRIPTION [link](https://www.postgresql.org/docs/17/sql-createsubscription.html) | `read` |
| <a id="r19"></a>19 | PostgreSQL 17, pg_replication_slots [link](https://www.postgresql.org/docs/17/view-pg-replication-slots.html) | `read` |
| <a id="r20"></a>20 | PostgreSQL 17, Date/Time Types [link](https://www.postgresql.org/docs/17/datatype-datetime.html) | `read` |
| <a id="r21"></a>21 | PostgreSQL 17, String Functions, concat [link](https://www.postgresql.org/docs/17/functions-string.html) | `read` |
| <a id="r22"></a>22 | PostgreSQL 17, Populating a Database, Run ANALYZE Afterwards [link](https://www.postgresql.org/docs/17/populate.html) | `read` |
| <a id="r23"></a>23 | PostgreSQL 17, Client Connection Defaults, session_replication_role [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
