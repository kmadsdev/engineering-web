<!-- HP-05.107 | deep | L -->
# Design a Parking Lot
`HP-05.107` [Low-Level Design](../../README.md) › LLD Practice Problems › Easy Problems · about 66 minutes

A parking garage hands out spots and takes money for them. Behind that stand two promises: no spot belongs to two cars, and every payment counts exactly once. The page goes from a wooden board with 500 brass tags to four gates that want the same spot in the same second, a program that is killed between disk and paper, and a night with 25 hours. After it you can build the garage, defend every line of it, and answer the interview question of the same name.

**Needs**: [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md), [Enums](../../building-blocks/enums/README.md), [Composition](../../class-relationships/composition/README.md). **Leads to**: [Design a Package Locker](../../medium-problems/design-a-package-locker/README.md), [Design a Ticket Booking System (Movies, Concerts)](../../hard-problems/design-a-ticket-booking-system/README.md), [Coarse-Grained vs Fine-Grained Locking](../../synchronization-primitives/coarse-grained-vs-fine-grained-locking/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Board with 500 Tags</a></td><td>Why no spot was ever given away twice in twenty years</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Papers, One Spot</a></td><td>How four polite machines send two cars to the same place</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Sixteen Minutes</a></td><td>Why "paid" isn't the same as "may go"</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The Hour That Comes Twice</a></td><td>A car that leaves half an hour before it came</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From the Board to the Computer</a></td><td>The same garage in a computer, its nine words, and where you met them</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 19 minutes</td></tr>
    <!-- Requirements -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Requirements</h3>
    <h8>What the garage must do</h8></td>
    <td nowrap><code>RQ-06</code></td><td><a href="#rq-06">Scope Questions</a></td><td>Which five answers change the program, and which don't</td></tr>
    <tr><td nowrap><code>RQ-07</code></td><td><a href="#rq-07">Arrival Rate</a></td><td>How many cars a second, and whether one computer can serve them</td></tr>
    <tr><td nowrap><code>RQ-08</code></td><td><a href="#rq-08">The Two Promises</a></td><td>The sentences that every line of the program is there for</td></tr>
    <!-- Types -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Types</h3>
    <h8>Few types, exact calls</h8></td>
    <td nowrap><code>DM-09</code></td><td><a href="#dm-09">Five Types & No Subclass</a></td><td>What the program knows, and why a truck isn't a class</td></tr>
    <tr><td nowrap><code>DM-10</code></td><td><a href="#dm-10">Spots with a Permit</a></td><td>Is "accessible" a size, and how many does a garage of 500 need</td></tr>
    <tr><td nowrap><code>DM-11</code></td><td><a href="#dm-11">Calls That Come Twice</a></td><td>What park, pay and leave answer, and what they answer the second time</td></tr>
    <tr><td nowrap><code>DM-12</code></td><td><a href="#dm-12">The Life of a Ticket</a></td><td>Five states, and why "paid" isn't one of them</td></tr>
    <!-- Spots -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Spots</h3>
    <h8>From the board to the sign</h8></td>
    <td nowrap><code>SP-13</code></td><td><a href="#sp-13">Nearest Spot & Size Fallback</a></td><td>How to find the best free spot, and when a car may take a larger one</td></tr>
    <tr><td nowrap><code>SP-14</code></td><td><a href="#sp-14">The Sign at the Entrance</a></td><td>Which number it shows, and why it's off by one every few weeks</td></tr>
    <!-- Price -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Price</h3>
    <h8>Whole cents, real minutes</h8></td>
    <td nowrap><code>PR-15</code></td><td><a href="#pr-15">Hourly Fee & Daily Maximum</a></td><td>The fee at 2 h, at 2 h 01 min and after a day</td></tr>
    <tr><td nowrap><code>PR-16</code></td><td><a href="#pr-16">Paid Until</a></td><td>One comparison in place of a timer</td></tr>
    <tr><td nowrap><code>PR-17</code></td><td><a href="#pr-17">A Night with 25 Hours</a></td><td>Femi's stay, and the trap that Python and Java have in common</td></tr>
    <tr><td nowrap><code>PR-18</code></td><td><a href="#pr-18">Lost Tickets & License Plates</a></td><td>What to charge when nobody knows the time of arrival</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Claiming a Spot -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Claiming a Spot</h3>
    <h8>One spot, many hands</h8></td>
    <td nowrap><code>CL-19</code></td><td><a href="#cl-19">19:02 in Slow Motion</a></td><td>Two gates in one second, first with the gap and then with the lock</td></tr>
    <tr><td nowrap><code>CL-20</code></td><td><a href="#cl-20">Five Ways to Claim</a></td><td>Who guarantees that nobody gets in between, and a test of 100,000 events</td></tr>
    <tr><td nowrap><code>CL-21</code></td><td><a href="#cl-21">500 Spots in Eight Words</a></td><td>What the board looks like in memory, before and after a claim</td></tr>
    <tr><td nowrap><code>CL-22</code></td><td><a href="#cl-22">Claims per Second</a></td><td>One lock, a lock per level or bits, measured with 1 to 8 gates</td></tr>
    <tr><td nowrap><code>CL-23</code></td><td><a href="#cl-23">How Often the Gap Bites</a></td><td>Why no test finds it, and why the drivers do</td></tr>
    <!-- Disk & Paper -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Disk & Paper</h3>
    <h8>The power fails</h8></td>
    <td nowrap><code>DK-24</code></td><td><a href="#dk-24">Before the Paper Prints</a></td><td>Nine places to die, and the order that survives all of them</td></tr>
    <tr><td nowrap><code>DK-25</code></td><td><a href="#dk-25">An Exit without a Network</a></td><td>What the barrier does when nobody answers, and a ticket that proves itself</td></tr>
    <!-- In Java -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>In Java</h3>
    <h8>One class, one lock</h8></td>
    <td nowrap><code>JV-26</code></td><td><a href="#jv-26">The Garage in Java</a></td><td>The 27 lines that matter, out of 100</td></tr>
    <!-- More than One Garage -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>More than One Garage</h3>
    <h8>Later, and elsewhere</h8></td>
    <td nowrap><code>CT-27</code></td><td><a href="#ct-27">Reservations</a></td><td>A spot that's free now but promised at six</td></tr>
    <tr><td nowrap><code>CT-28</code></td><td><a href="#ct-28">A Hundred Garages</a></td><td>What stays in each garage, and what may be old elsewhere</td></tr>
    <!-- The Interview -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>The Interview</h3>
    <h8>The whole page on a whiteboard</h8></td>
    <td nowrap><code>IV-29</code></td><td><a href="#iv-29">Forty-Five Minutes</a></td><td>What to ask, draw, write and say, and when to stop</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-30</code></td><td><a href="#rc-30">New York, January 1, 2020</a></td><td>14,000 parking meters that didn't know the new year</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Flowbird, 2021 and 2022: Paid Again and Again</a></td><td>One stay, many debits, and a promise that nobody checked</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Japan, 2025: The Barriers Stayed Down</a></td><td>Thirty-eight hours, and what the operator changed about opening</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Type it yourself</h8></td>
    <td nowrap><code>BY-33</code></td><td><a href="#by-33">A Garage in Four Steps</a></td><td>Board, lock, money and disk, each with its test</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Exercises</a></td><td>Four changes to your garage, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 1 minute</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-35</code></td><td><a href="#rf-35">Common Mistakes & Formulas</a></td><td>What people get wrong, and every sum in one place</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A garage in New York, a board with 500 tags, and one long night. No computer needed.

<a id="id-01"></a>
## `ID-01` A Board with 500 Tags
<!-- The Idea | A scene | Why no spot was ever given away twice in twenty years -->
Rainer has sat in the booth of a garage in New York for twenty years. Behind him hangs a wooden board with 500 hooks, and on each hook a brass tag with the number of a spot. The tags for motorcycles hang on the left, the ones for cars in the middle, the ones for vans on the right, and in each field the best spots come first.

![A man in a booth in front of a board with brass tags in three fields. He hands the tag L1-58 through the window to a driver](./figures/board.svg)

*Figure 1: Taking the tag off the hook does two things at once. The driver gets the spot, and nobody else can get it any more. Not all 500 tags are drawn.*

A car comes. Rainer takes the first tag from the field for cars and hands it down through the window. When the car leaves, he hangs the tag back. If the field for cars is empty, he takes one from the vans.

Each tag says where its spot is: L1-58 is spot 58 on level 1.

In twenty years no spot was ever given away twice, and Rainer never thought about why. The reason hangs behind him: **there's only one tag for each spot, and it's either on the board or in a car.** He doesn't look first and decide later. His hand does both.

![The entrance of a real parking garage: a ticket machine and a barrier on a concrete island, behind it parked cars](./figures/gate.jpg)

*Figure 2: What took over the job of the booth: a machine with a button, and a barrier. Photo: ParkingBOXXSolutions, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Parking_boom_barrier_gate_arm_closed_commercial_entrance.jpg). Scaled down.*

<a id="id-02"></a>
## `ID-02` Two Papers, One Spot
<!-- The Idea |  | How four polite machines send two cars to the same place -->
In the last week of October Rainer retires, and the owner puts a ticket machine at each of the four entrances. The board is copied into a list. A machine looks at the list, prints the first free spot on a paper, and then crosses the spot off. That takes a second.

On Saturday, October 31, there's a big concert next door. At 19:02 the list has only one free spot left for cars: L2-117, number 117 on level 2. For vans there are still plenty. Thabo presses the button at one entrance, and in the same second Bilal presses it at another.

![Four pictures. Thabo's machine reads that L2-117 is free. While it prints, Bilal's machine reads the same. Both hold a paper that says L2-117. On level 2 each of them says that the spot is his](./figures/twice.svg)

*Figure 3: Each machine did what it was told. Between the look and the crossing off there was a second, and the other machine looked in that second.*

They meet nose to nose in front of the spot. Both get out, both hold up their paper, and both are right.

The cure is what Rainer's hand did at the board. There's still one list for all four machines, but now a machine has to take the spot off it **before** it prints, in one move that nobody can get into. Here is the list, drawn as his board:

![Three pictures. Thabo's machine takes the tag L2-117 off the board. Bilal's machine finds that hook empty. It takes the next tag, L1-133, from the vans. Each paper names a different spot](./figures/once.svg)

*Figure 4: Whoever comes second finds an empty hook, and gets the next best spot.*

One more thing the machine has to learn. If the paper jams, Thabo presses again. He's still the same car at the same machine, so he has to get the same paper again and not a second spot.

<a id="id-03"></a>
## `ID-03` Sixteen Minutes
<!-- The Idea |  | Why "paid" isn't the same as "may go" -->
At 21:02 Thabo pays at the machine by the elevator. Two hours are 8 dollars: 5 for the first and 3 for the second. In front of the elevator he meets an old friend. At 21:18 he stands at the barrier, and it stays down.

![Three pictures. 21:02, Thabo pays 8 dollars. He meets a friend. 21:18, the barrier stays down and he says: But I've paid! The display says: paid until 21:17, 3 dollars more](./figures/sixteen.svg)

*Figure 5: Paying doesn't open the barrier for ever. It buys the time until 21:17.*

"But I've paid!" He has, for two hours. They ended at 21:02, and on top he gets a quarter of an hour to drive out. Without that end, one could pay at once for the first hour and stay until Monday. So the machine doesn't remember "paid, yes or no". It remembers **how much** was paid, and at the barrier it asks: was that enough for the time until a quarter of an hour ago? At 21:18 it wasn't, because at 21:03 the third hour had begun. Thabo pays 3 dollars more and drives out.

<a id="id-04"></a>
## `ID-04` The Hour That Comes Twice
<!-- The Idea |  | A car that leaves half an hour before it came -->
The concert is over, and the band's drums have to go home. Femi drives in at 1:50 at night. Half an hour later she's at the exit. The clock on the wall says 1:20.

It isn't broken. In this night, on November 1, 2026, New York sets its clocks from two o'clock back to one, and the hour between one and two comes twice. Ten minutes after Femi came, it was two o'clock and the clocks went back to one. Twenty minutes later they say 1:20.

![Two clocks and a line. Femi comes at 1:50 and leaves at 1:20. The machine that reads the wall clock says minus 30 minutes. The stopwatch says 30 minutes](./figures/clocks.svg)

*Figure 6: The clock on the wall says what people call this moment. How long somebody stayed is a question for a stopwatch.*

The machine calculates 1:20 minus 1:50, gets minus thirty minutes, and has no price for that. With a stopwatch it would have been easy: 30 minutes, 5 dollars.

<a id="id-05"></a>
## `ID-05` From the Board to the Computer
<!-- The Idea |  | The same garage in a computer, its nine words, and where you met them -->
In a computer the board is a row of 500 yes-or-no marks, one for each spot. The machines at the gates are small programs, and they all want to change the same marks, sometimes in the same moment.

| In the garage | In the computer | In one sentence |
|---|---|---|
| Tag taken from the hook | **Claim** | Find a free spot and take it, in one step. |
| Two machines look in the same second | **Race** | Two programs decide on something that the other one is changing. |
| One hand at the board | **Lock** | Whoever has it works alone, and the others wait. |
| One tag for each spot | **Invariant** | A sentence that has to be true at every moment. |
| The paper | **Ticket** | A number under which the garage knows the spot, the arrival and the money. |
| The same paper again | **Idempotent** | Asking a second time changes nothing. |
| A quarter of an hour | **Grace period** | The time you still have when the hours that you paid for are over. |
| A clock that never jumps back | **Instant** | One moment, written so that it's the same everywhere. The time between two of them is what a stopwatch shows. |
| Hanging the tag back | **Release** | The spot is free for the next car. |

- **Where the picture stops being true.** Rainer notices when something looks odd, such as a second car that wants L2-117. A machine believes its list. Nor does a tag make anybody park there: a driver can take another free spot, and a second car can slip in behind the first. The list stays right, and the garage doesn't. And his board survives a power failure, while a computer forgets everything that it hasn't written down.
- **Where you've met it.** The last seat of a flight, a hotel room, a rental bike, a locker at the station, a meeting room at work. In each of them many people want one of a few things, and somebody has to hand them out.
- **In one breath.** A garage hands out spots and takes money, and it has to keep two promises: no spot for two cars, and every payment counted once. Trouble comes when a machine looks first and writes later, because somebody else gets in between. So looking and taking have to be one step, and money and time are counted, never guessed from "paid" or from the clock on the wall.

How do you turn that into a program with four entrances, three exits and a price list?

# Level 2: How it works
Now the garage runs without Rainer, and the owner calls it Central. A few words first:

- A **gate** is the small computer at a barrier. It has a button or a reader, a printer, and a sensor in the ground that feels a car.
- The **controller** is the one computer that knows the board, the tickets and the payments. The gates ask it over the garage's own network.
- A **thread** is one of several lines of work that a program does side by side. Here each gate that asks gets one.
- A **database** keeps rows of data on disk. A **commit** is the moment from which a change is safe there, even if the power fails.
- A **class** describes one kind of thing in a program, with what it holds and what it can do (its methods). A **subclass** is a special kind that does something differently.
- A **bit** is one yes-or-no mark. A processor handles 64 of them at once, as one number.
- **UTC** is the time without time zones and without summer time. **p1** is the number that a pay machine gives to one payment.

![The parts of the garage. Four entry gates, three exit gates and the pay machine talk to the controller. In it lie the board, the tickets and the payments behind one lock. Below it the disk, beside it the sign](./figures/parts.svg)

*Figure 7: Every question goes to the controller, and everything that can change lies behind one lock. The sign only reads.*

The way of one car:

1. The gate feels a car, and the driver presses the button. The gate asks: `park(gate, vehicle, now)`.
2. The controller takes the lock, finds the best free spot, takes it, and writes ticket, spot and arrival to disk. Then it lets go of the lock.
3. The gate prints the paper and opens the barrier. The sensor behind it reports that the car is in.
4. Before leaving, the driver pays at the machine: `due(ticket)` says how much, `pay(p1, ticket, cents)` counts it.
5. At the exit `leave(gate, ticket, now)` checks the money, writes the exit to disk and frees the spot. The barrier goes up.

## Reference garage
| Parameter | Value | Origin |
|---|---|---|
| Spots | 60 for motorcycles + 340 compact + 100 large = 500 | set, calc |
| Level 1 | L1-1 to L1-170: 20 motorcycle, 110 compact, 40 large | set |
| Level 2 | L2-1 to L2-170: 20, 120, 30 | set |
| Level 3 | L3-1 to L3-160: 20, 110, 30 | set |
| Spots that need a permit | 9 on level 1: 7 of the compact, 2 of the large (for vans) | rule in `DM-10`, set |
| Gates | 4 entries (0 to 3), 3 exits (4 to 6) | set |
| Time per car at a gate | 10 s | from 8 to 12 s, `RQ-07` |
| Price | 500 cents for the first started hour, 300 for each further one, at most 2,400 in 24 hours | set |
| Grace period | 15 minutes | set |
| A claim with its commit; printing a ticket | 5 ms; 1 s | set, [DK-24](#dk-24) measures the commit |
| Compact cars at 17:00 | 40 spots free, 25 promised from 18:00 on | set, for [CT-27](#ct-27) |
| License plates that a camera reads right | 99 % | set, for [PR-18](#pr-18) |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The example: at 19:02 L2-117 is the last free compact spot. Thabo at gate 0 and Bilal at gate 1 press in the same second. One gets L2-117, the other the large spot L1-133.

<a id="rq-06"></a>
## `RQ-06` Scope Questions
<!-- Requirements | What the garage must do | Which five answers change the program, and which don't -->
Before Rainer's board was built, somebody had to say what hangs on it. Five questions change the types or the lock. The others are rows of data.

| Question | If yes, the program gets | If no |
|---|---|---|
| Does the garage name the spot? | a board: one mark for each spot | a counter for each size, and no spot on the ticket |
| May a small vehicle use a larger spot? | an order of sizes and a second choice | three separate garages |
| Are some spots restricted? | a mark on the spot and one on the vehicle | nothing |
| Does the driver pay before the exit? | an amount and a grace period | one payment at the barrier |
| Can drivers reserve? | room for a time span, see [CT-27](#ct-27) | only "now" counts |

- **Changes nothing**: the number of levels, the makes of cars, colors, whether a truck is a class of its own.
- **A garage that only counts** lets the driver park anywhere. Its ticket promises a place and not a certain one. It's the same program with a number in place of the marks, and the same race: with one place left, two gates can both let a car in.
- **Charging spots** bring a second meter. 23.456 kilowatt-hours at 45 cents each are 1,055.52, so 1,056 cents (**calc**), rounded once, on the bill.

<a id="rq-07"></a>
## `RQ-07` Arrival Rate
<!-- Requirements |  | How many cars a second, and whether one computer can serve them -->
The gates decide how much happens at once, not the 500 spots. A maker of such machines gives 8 to 12 seconds per car at a ticket lane, and a study for a garage in Arlington, Virginia, counts 9 seconds for a visitor and 1 more to drive up.

| Seconds per car | Cars per second, 4 entries (**calc**) | Cars per hour | An empty garage is full after |
|---:|---:|---:|---:|
| 8 | 0.500 | 1,800 | 16.7 min |
| 10 | 0.400 | 1,440 | 20.8 min |
| 12 | 0.333 | 1,200 | 25.0 min |

- **This page takes the middle row**: 4 / 10 s = 0.4 cars a second in, and 3 / 10 s = 0.3 out, which is 1,080 an hour.
- **One lock is enough**, more than a hundred times over, even if it's held while a claim goes to disk. [CL-22](#cl-22) and [DK-24](#dk-24) measure it.
- **A normal day is slower.** If 160 cars come per hour and each stays 2.5 hours, then the cars of the last 2.5 hours are inside: 160 × 2.5 = 400 (**calc**, [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md), which also holds if 2.5 hours is only the average).

Sources: [[2]](#r2)[[3]](#r3)[[14]](#r14)

<a id="rq-08"></a>
## `RQ-08` The Two Promises
<!-- Requirements |  | The sentences that every line of the program is there for -->
All the classes of the usual answer exist to keep two sentences true, whatever order the calls come in. Write them down first. Each one tells you what has to change together, under one lock and in one commit.

| Promise | What it means exactly | What would break it | What keeps it |
|---|---|---|---|
| No spot belongs to two cars | each ticket inside has one spot, each spot at most one ticket, and free + taken = 500 | look and take as two steps, or a crash between paper and disk | one lock, and one commit before the paper |
| Every payment counts once | what a ticket has paid is the sum of its different payments | a pay machine that gets no answer and sends again | the payment's own number, stored in the same step as the money |

"At every moment" means: whenever nobody holds the lock. While the lock is held, a spot may be off the board and not yet on a ticket, because nobody can see it.

<a id="dm-09"></a>
## `DM-09` Five Types & No Subclass
<!-- Types | Few types, exact calls | What the program knows, and why a truck isn't a class -->
Rainer never asked whether something was a truck. He asked where it fits. Size is a value with an order, `MOTORCYCLE < COMPACT < LARGE`, and "fits" is one comparison: `spot.size >= vehicle.size`.

| Type | Holds | Why it exists |
|---|---|---|
| `Vehicle` | plate, size, permit | what the gate learns about the car |
| `Spot` | name, size, needs a permit | never changes, so it needs no lock |
| `Ticket` | number, vehicle, spot, arrival, price list, paid | all that the fee and the exit need |
| `Tariff` | a list of cents | a new price is a new list, not new code |
| `Garage` | the board, the tickets, the payments, the lock | the only object that changes |

- **The test for a subclass**: which method would `Truck` do differently? Here none, so it stays a value ([Enums](../../building-blocks/enums/README.md)).
- **What the hierarchy costs**: 3 classes of vehicles and 3 of spots are 9 pairs of "does it fit?", and a fourth size makes 16 (**calc**). With an ordered value it stays one line.
- **Where the order isn't enough**: a low van with a long wheelbase, or a height limit on level 3. That's a second number, compared as well, and still no class.
- **What the usual answer adds for nothing**: a singleton garage (a class that allows only one), a factory (a class that makes vehicles), a strategy interface (a socket for price rules) with one strategy, an object for each level. The level is a part of the spot's name.

<a id="dm-10"></a>
## `DM-10` Spots with a Permit
<!-- Types |  | Is "accessible" a size, and how many does a garage of 500 need -->
A garage of 500 has to have 9 accessible spots in the United States, and 2 of them have to be wide enough for vans. Such a spot has a size like every other. "Accessible" says who may use it, so it's a mark on the spot and a permit on the vehicle.

| Spots in the garage | Accessible, at least |
|---:|---:|
| 301 to 400 | 8 |
| 401 to 500 | 9 |
| 501 to 1,000 | 2 % of all, so 11 for 501 (**calc**, rounded up) |

- **Vans**: one of every six, or part of six. 9 / 6 is 1.5, so 2.
- **Why a fourth size is wrong**: with `ACCESSIBLE` in the order of sizes, either every van may use it, or no driver with a permit gets a normal spot.
- **They stay empty on purpose.** When the garage is full for everybody else, it still has these 9.
- **They're the nearest ones**, because the rule asks for the shortest accessible route to the entrance. A car's spot is at least 96 inches wide plus an aisle, a van's 132 inches.

Sources: [[1]](#r1)

<a id="dm-11"></a>
## `DM-11` Calls That Come Twice
<!-- Types |  | What park, pay and leave answer, and what they answer the second time -->
Messages get lost. A gate that hears nothing asks again, and so does a driver with a jammed paper. So every call needs a second answer, thought out before the first line is written.

| Call | Answer | The same call again |
|---|---|---|
| `park(gate, vehicle, now)` | a ticket, or "full" | the same ticket, as long as this car stands at the gate |
| `due(ticket, now)` | cents still to pay | changes nothing |
| `pay(payment, ticket, cents)` | true: counted. false: give the money back | true again, counted once |
| `leave(gate, ticket, now)` | true: open the barrier | true at the same gate until the car is through, false anywhere else |

**A fault that takes hours to find**: some evenings the money doesn't match the tickets. The pay machine had sent `800 cents for ticket 1017`, the answer got lost, and it sent the same again. A garage without payment numbers can't tell that from two payments:

```mermaid
sequenceDiagram
    participant M as Pay machine
    participant G as Controller
    M->>G: pay(p1, ticket, 800)
    Note over G: p1 is new: in one step<br/>store p1 and paid = 800
    G--xM: true (lost on the way)
    Note over M: no answer after 5 s
    M->>G: pay(p1, ticket, 800)
    Note over G: p1 is known:<br/>change nothing
    G->>M: true
```
*Figure 8: The pay machine chooses the number when it shows the amount, so the repeat carries the same one. No answer means "unknown", never "failed".*

- **The number belongs with its words.** `p1` for another ticket or another amount is a mistake and gets "false". The program stores all three.
- **A gate speaks in order**: it sends its next call only after the answer to the last one, or it repeats the last one.
- **`now` comes in from outside.** The garage has one clock, a test needs no waiting, and it can play tonight or the first of January in ten years.
- **The pay machine needs a memory too.** It writes `p1`, ticket and cents to its own disk before it charges the card. If it dies after the charge, it asks the card's side after the restart what became of `p1`, and then sends `pay(p1, ...)` until it hears an answer. On "false" it takes the charge back.
- **A new number is a new payment.** If Thabo pays at two machines, or at a machine and in an app, both payments are real, and the second one is too much. The number doesn't help here. The pay machine asks `due` before it charges the card, and a comparison each night looks for tickets that paid more than their fee, for a refund.
- **More**: what a sender knows after silence is [CO-05](../../../apis-backend/correctness-patterns/idempotency/README.md#co-05), how long to keep the numbers and what to answer is [IR-10](../../../apis-backend/correctness-patterns/idempotency/README.md#ir-10).

<a id="dm-12"></a>
## `DM-12` The Life of a Ticket
<!-- Types |  | Five states, and why "paid" isn't one of them -->
A ticket is held at the gate, then inside, then on its way out. "Paid" is missing on purpose: a paid ticket becomes unpaid by waiting, as Thabo found out, and nothing happens at 21:17 that could change a state.

```mermaid
stateDiagram-v2
    [*] --> HELD: button, spot claimed
    HELD --> INSIDE: the sensor saw the car pass
    HELD --> VOID: the car backed out
    INSIDE --> LEAVING: exit, enough paid
    LEAVING --> LEFT: the car is out
    note right of VOID: spot is free again
    note right of LEAVING: spot is free again
```
*Figure 9: Every arrow has one event. The spot is free as soon as the car stands at the exit, because it isn't on the spot any more.*

- **In doubt a ticket stays INSIDE.** If the sensor fails and the next car comes, the old ticket keeps its spot. That costs one spot until somebody walks the levels at night and compares. The opposite mistake puts two cars on one spot.
- **LEAVING knows its gate.** If the barrier jams, the same ticket opens the same gate once more, and no other.
- **What a drawing like this forbids**, and how to test it, is in [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md).

<a id="sp-13"></a>
## `SP-13` Nearest Spot & Size Fallback
<!-- Spots | From the board to the sign | How to find the best free spot, and when a car may take a larger one -->
Rainer's best tags hang first, so he never searches. Do the same: number the spots once by their distance to the elevator, and the best free spot is the lowest number that fits.

| Vehicle | Looks first at | Then | Then |
|---|---|---|---|
| Motorcycle | motorcycle | compact | large |
| Compact | compact | large | - |
| Large | large | - | - |
| Any, with a permit | reserved spots that fit, the smallest first | the row above | |

How does a program find that number? There are three ways, and for 500 spots all of them are fast enough:

| The board as | Find the nearest | Give back | Memory (**calc**) |
|---|---|---|---:|
| A list of spots, looked at one after the other | up to 500 looks | 1 step | 500 objects |
| A pile for each size, with the lowest number always on top (a [heap](../../../data-structures-algorithms/trees/heaps-priority-queues/README.md)) | 1 look, then about 9 swaps until the next lowest is on top | about 9 swaps | 500 × 4 = 2,000 bytes |
| A row of yes-or-no marks, one bit for each spot | at most 8 looks, because a processor sees 64 marks at once | 1 step | 500 bits in 64 bytes |

This page's programs use the first and the third. [CL-21](#cl-21) shows the row of marks in memory.

- **What the second choice costs**: Bilal's small car now stands on one of the 98 large spots. If vans pay more, stop it when few large ones are left.
- **Four entrances, four distances.** One order means one meaning of "near", here the elevator. Nearest to the gate needs one order for each gate.

<a id="sp-14"></a>
## `SP-14` The Sign at the Entrance
<!-- Spots |  | Which number it shows, and why it's off by one every few weeks -->
The sign says how many spots the next driver could use. It may be a little wrong, because it's old by the time the car reaches the gate. The gate may not be wrong, so it never asks the sign.

| Sign for | Counts | Empty garage | With a permit |
|---|---|---:|---:|
| Motorcycle | all sizes: 60 + 333 + 98 | 491 | 500 |
| Compact car | compact and large: 333 + 98 | 431 | 440 |
| Van | large only | 98 | 100 |

- **The rows overlap**, so nobody may add them. A sign with one total of 491 sends a van into a garage with 393 spots that it can't use.
- **Off by one every few weeks**: somebody keeps a counter beside the board, minus one at `park`, plus one at `leave`. A repeated `leave` adds twice, or a crash comes between the two writes, and nothing ever brings the counter back. Count the board instead. It's 8 numbers, and the count can't disagree with them.
- **Show FULL early.** With 3 free spots and 4 cars between sign and gates, one has to turn around.
- **Sensors count something else**: whatever stands on a spot, with or without a ticket. For money the ticket is right. For the next claim a spot is taken if either says so. A driver who finds a car on the promised spot gets another one, and the old spot is marked for whoever walks the levels. San Francisco stopped using the sensors in its streets after a pilot from 2011 to 2013: they were costly and didn't last long.

Sources: [[12]](#r12)

<a id="pr-15"></a>
## `PR-15` Hourly Fee & Daily Maximum
<!-- Price | Whole cents, real minutes | The fee at 2 h, at 2 h 01 min and after a day -->
The price list is a table with one number for each started hour, and its last number is the price of a whole day. Money is a whole number of cents, because a computer's fractions can't hold 0.10 dollars exactly, as we can't write 1/3 with decimals ([Money & Precision](../../../apis-backend/correctness-patterns/money-precision/README.md)).

| Started hours | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 and more |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Cents (**calc**) | 0 | 500 | 800 | 1,100 | 1,400 | 1,700 | 2,000 | 2,300 | 2,400 |

![A staircase. The fee climbs from 5 dollars by 3 with each hour, stays at 24 dollars from the eighth hour on, and begins to climb again after 24 hours. Two dots mark 8 dollars at two hours and 11 dollars a minute later](./figures/fee.svg)

*Figure 10: One minute can cost 3 dollars, and seventeen hours nothing. Computed with `fee()` from `build/step3.py`.*

One stay by hand: 2 h 01 min are 121 minutes. (121 + 59) / 60 = 3 started hours, so 1,100 cents.

| Stay | Minutes | Days and started hours | Cents (**calc**) |
|---|---:|---|---:|
| 2 h 00 min 59 s | 120 | 0 and 179 / 60, rounded down: 2 | 800 |
| 2 h 01 min | 121 | 0 and 3 | 1,100 |
| 7 h 01 min | 421 | 0 and 8 | 2,400 (2,600 without the maximum) |
| 24 h 01 min | 1,441 | 1 and 1 | 2,400 + 500 = 2,900 |

- **Seconds are dropped first, then hours are rounded up.** So nobody who recomputes the fee from the two printed times gets a smaller one.
- **A day is 24 hours from the arrival**, not a date. With dates a stay from 23:00 to 01:00 would touch two days.
- **A new price is for new tickets.** Each ticket keeps the list that hung at the entrance when the car came.

<a id="pr-16"></a>
## `PR-16` Paid Until
<!-- Price |  | One comparison in place of a timer -->
The barrier opens if what was due 15 minutes ago is paid: `fee(arrival, now - 15 min) <= paid`. No timer has to turn "paid" back into "unpaid". Thabo came at 19:02 and paid 800 cents at 21:02:

| At the barrier | 15 minutes earlier he had stayed | Due then (**calc**) | Paid | Barrier |
|---|---|---:|---:|---|
| 21:17 | 2 h 00 min | 800 | 800 | opens |
| 21:18 | 2 h 01 min | 1,100 | 800 | stays down, 300 more |

- **It works because a longer stay never costs less.** A cheaper evening price from 18:00 on can break that, so test it before you add one.
- **It lets every car out for nothing in the first 15 minutes**: drivers who changed their mind, and those who only drop somebody off. If the owner doesn't want that, the check needs one more condition.
- **It gives 15 minutes to everybody, not only to those who paid.** After 2 h 10 min the pay machine asks 1,100 cents, and 800 would open the barrier. And whoever pays 500 at minute 3 may stay until minute 75. The owner should know that before the price list is printed.

<a id="pr-17"></a>
## `PR-17` A Night with 25 Hours
<!-- Price |  | Femi's stay, and the trap that Python and Java have in common -->
Femi came at 1:50 and left at 1:20, thirty minutes later. The program must never subtract what two clocks show. It stores instants, for example as the seconds since the start of 1970 in UTC, which run on evenly in this night, and uses the time zone only to print.

![Two rows of hours for the night of October 31 to November 1. On the wall the hour from one to two stands twice. Below it real time runs evenly from 05:00 to 07:00 UTC. Femi's stay from 1:50 to 1:20 is a bar of 30 minutes](./figures/night.svg)

*Figure 11: The upper row repeats itself, the lower one doesn't. EDT and EST are New York's summer and winter time.*

| In and out (New York, 2026) | The same in UTC | By the wall clock | Really (**calc**) |
|---|---|---:|---:|
| Nov 1, 01:50 EDT to 01:20 EST | 05:50 to 06:20 | -0.5 h, no price | 0.5 h, 500 cents |
| Oct 31, 23:00 EDT to Nov 1, 06:00 EST | 03:00 to 11:00 | 7 h, 2,300 cents | 8 h, 2,400 cents |
| Mar 7, 23:00 EST to Mar 8, 06:00 EDT | 04:00 to 10:00 | 7 h, 2,300 cents | 6 h, 2,000 cents |

```text
$ python3 step3.py night
clock on the wall: -30.0 minutes
real time:         30.0 minutes, 500 cents
```

- **Python's trap**: both times know their time zone, and the difference is still wrong. If both carry the same zone, Python's `datetime` subtracts the two readings, 1:20 minus 1:50, and never asks which of the two hours is meant.
- **Java's trap**: `Duration.between` two `Instant`s is right. But a `ZonedDateTime` made from the text "01:20" takes the earlier of the two, so the hour is lost before you subtract.
- **On paper**: print the zone (`01:50 EDT`), or a driver with a ticket from 1:50 to 1:20 will call.
- **One clock for the garage.** If gates have their own, a stay is wrong by the difference between them ([Monotonic vs Wall Clocks](../../../distributed-systems/time-order/monotonic-vs-wall-clocks/README.md)).

Sources: [[4]](#r4)[[5]](#r5)[[6]](#r6)

<a id="pr-18"></a>
## `PR-18` Lost Tickets & License Plates
<!-- Price |  | What to charge when nobody knows the time of arrival -->
A lost paper is a lost arrival time. The garage can't see that it's gone, so it isn't a state of the ticket. A photo of the license plate at the entrance is the second way to the record.

| Case | Arrival from | Fee |
|---|---|---:|
| Plate found once | the ticket's record | the normal one |
| Found twice, or almost | a person who compares the photos | the normal one |
| Not found | nobody | 2,400 cents, the price of a day |
| The same after 3 days inside | nobody | 2,400 instead of 3 × 2,400 = 7,200 (**calc**) |

- **A plate doesn't find its ticket for sure.** A system from 2018 read 93.53 % right on a small public test set of 40 vehicles when it combined all video frames of a car, and 78.33 % on a harder one, filmed from a moving car. A camera that stands still at a gate can do better. But even with 99 % at each gate, 0.99² = 98 % are read right twice, and about 20 of 1,000 cars don't match (**calc**).
- **So the garage finds a ticket by its number, and the plate is only written on it.** An unread plate gets a name from the gate ("gate 2, car 881"), so that two unread cars never look like one car that pressed twice.
- **The spot has to come back too.** Close the old ticket when the driver pays the flat price, or its spot stays taken until somebody walks the levels.

Sources: [[11]](#r11)

The garage now has its parts, its calls and its prices. But step 2 of a car's way said "takes the lock, finds, takes, writes", as if nothing could happen in between. What does?

# Level 3: Under the hood
The same Saturday once more, now in milliseconds, bits and bytes.

## The machine of the measurements
| Part | Value |
|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns |
| Software | Java 26, SQLite 3.55.0 from Homebrew's Python 3.15. All Python programs also run with 3.9 |
| Load | each measurement ran alone in its queue, other programs used a part of the computer |

<a id="cl-19"></a>
## `CL-19` 19:02 in Slow Motion
<!-- Claiming a Spot | One spot, many hands | Two gates in one second, first with the gap and then with the lock -->
Thabo's gate looks, prints for a second and then crosses off. Bilal's gate looks 0.4 seconds after Thabo's. The program plays both versions (a claim with its commit takes 5 ms, printing 1,000 ms).

```text
$ python3 slow.py gap
    ms  gate of  what it does                                         L2-117 on the board
     0  Thabo    looks: L2-117 is free, starts printing               yes
   400  Bilal    looks: L2-117 is free, starts printing               yes
 1,000  Thabo    crosses L2-117 off, hands out the paper              no
 1,400  Bilal    crosses L2-117 off, hands out the paper              no
```

![Slow motion in ten steps. First both gates read L2-117 while the printers run, and both papers say L2-117. Then the evening starts again with a lock: Thabo's gate takes the spot off the board and writes it down before it prints, and Bilal's gate finds L1-133](./figures/slowmo.svg)

*Figure 12: Between look and take lies the printer. In the second half the same second passes, but the board has changed before the paper starts. The steps are the ones of the two outputs.*

```text
$ python3 slow.py lock
    ms  gate of  what it does                                         L2-117 on the board
     0  Thabo    takes the lock, looks, takes L2-117                  no
     5  Thabo    it's on disk: lets go of the lock, starts printing   no
   400  Bilal    takes the lock, looks, takes L1-133                  no
   405  Bilal    it's on disk: lets go of the lock, starts printing   no
 1,005  Thabo    hands out the paper for L2-117                       no
 1,405  Bilal    hands out the paper for L1-133                       no
```

- **Where the harm is done**: at 400 ms, when Bilal's gate believes a board that Thabo's gate has already decided to change. The second crossing off, at 1,400 ms, finds nothing to cross off, and nobody asks why.
- **The slow part went outside.** The lock is held for 5 ms and not for a second. Printing needs no lock, because the ticket exists before the printer starts.
- **Nobody waited here.** If Bilal presses 2 ms after Thabo (`python3 slow.py close`), his gate waits 3 ms for the lock and gets L1-133 as well.

<a id="cl-20"></a>
## `CL-20` Five Ways to Claim
<!-- Claiming a Spot |  | Who guarantees that nobody gets in between, and a test of 100,000 events -->
The cure is always the same: nobody may look between look and take. What differs is who guarantees it.

| Way | The step that decides | The loser | Fits |
|---|---|---|---|
| One lock for the garage | `with lock:` around look and take | waits, then sees the next spot | one program, this page |
| One lock for each level | the same, level by level | waits, or goes on to the next level | one program, if the gates may begin on different levels |
| Bits with compare-and-swap | "make this word `new`, if it's still `old`" | hears "no", looks again | one program, millions of claims a second |
| A unique index in the database | `INSERT` of a stay with this spot | gets an error, tries another spot | several programs with one database |
| One owner: a queue that a single thread empties | nobody else touches the board | waits for its turn | one program that keeps all its state in one thread |

[`promises.py`](promises.py) tests the first three and the gap. Eight machines park, pay and let out, and each is cut into small steps. Dice decide who makes the next step, 100,000 times. A witness of its own notes who holds which spot, because a garage can't be its own witness. After every step it adds up that free, taken and just leaving spots are 500, and after every payment that the ticket has paid 800 cents and no more. Each payment is sent twice.

```text
$ python3 promises.py
design             events  cars in  messages   a spot twice    a payment twice
look, then take   100,000   13,099    26,190   at event 19     at event 15
one lock          100,000    2,887     5,770   never           never
lock per level    100,000    3,696     7,387   never           never
bits              100,000   10,990    21,979   never           never
```

- **The gap breaks both promises within the first 20 steps.** A payment has the same gap as a spot: "do I know p1?" and "write down p1" are two steps, and the repeat gets in between.
- **"Never" is evidence, not proof.** It says that these 100,000 steps found nothing. That the test can find something is shown by its first row. It also finds it when only one call forgets the lock, `release` or `pay`.
- **The versions with locks let in fewer cars** because a machine that waits uses up steps too. It says nothing about speed.
- **What has to be inside**: the bit, the ticket and the note at the gate change together. A lock around the bit alone leaves a moment with a taken spot and no ticket.
- **Compare-and-swap decides only who gets the spot.** Between the bit and the ticket there's a moment in which a spot is taken and no ticket names it. The test lets both happen in one step. A real program needs a lock or a transaction for ticket, gate and payment anyway, and then the lock can guard the bits too.
- **The unique index** is one line of SQL, and `build/step4.py` has it as a second guard behind its lock: `CREATE UNIQUE INDEX one_car_per_spot ON stay(spot) WHERE state IN ('HELD', 'INSIDE')`.
- **More**: [the race](../../concurrency-basics/race-conditions-critical-sections/README.md) and why Python's own global lock doesn't close it, [the lock](../../synchronization-primitives/mutex/README.md), [compare-and-swap](../../synchronization-primitives/compare-and-swap/README.md).

Sources: [[7]](#r7)

<a id="cl-21"></a>
## `CL-21` 500 Spots in Eight Words
<!-- Claiming a Spot |  | What the board looks like in memory, before and after a claim -->
A processor works on 64 bits at once. One bit for each spot, 1 for free, makes 500 / 64 = 7.8, so 8 words or 64 bytes for the whole board ([Bitmask Sets](../../../data-structures-algorithms/math-bits/bit-manipulation/README.md#bs-07)). This is the board at 19:02, in hexadecimal: each digit stands for 4 spots, and the rightmost digit for the nearest ones.

```text
$ python3 payload.py words
word  spots      free at 19:02     & compact, no permit
  0     0 to  63 0000000007ffffff  0000000000000000
  1    64 to 127 0000000000000000  0000000000000000
  2   128 to 191 3ffffffffffffffc  0000000000000000
  3   192 to 255 0000000000000000  0000000000000000
  4   256 to 319 ffc0000040000000  0000000040000000
  5   320 to 383 000000ffffffffff  0000000000000000
  6   384 to 447 0000000000000000  0000000000000000
  7   448 to 499 000fffffffc00000  0000000000000000
Thabo: word 4, w = 0000000040000000, w & (w - 1) = 0000000000000000, bit 30: spot 286, L2-117
Bilal: word 2, w = 000003fffffffff0, w & (w - 1) = 000003ffffffffe0, bit 4: spot 132, L1-133
```

![The eight words of the board as a column. Word 4 is enlarged, without the spots for motorcycles and vans: 64 squares with a 0, and a single 1 at bit 30, which is L2-117](./figures/words.svg)

*Figure 13: Bit 30 of word 4 is number 4 × 64 + 30 = 286. Level 1 has 170 spots, so this is number 117 on level 2, counted from 1.*

- **Word 0 by hand**: 20 motorcycle spots and 7 with a permit are free, 27 bits. `07ffffff` is 3 + 6 × 4 = 27 ones.
- **Finding the nearest** is one question to the processor: how many zeros stand at the right end? For `40000000` it's 30.
- **Taking it** is `w & (w - 1)`. Subtracting 1 turns the lowest 1 into 0 and all zeros below it into ones, and `&` keeps only what was there before ([TC-10](../../../data-structures-algorithms/math-bits/bit-manipulation/README.md#tc-10)). Bilal's word goes from `...fff0` to `...ffe0`: bit 4 is gone, spot 128 + 4 = 132, L1-133.
- **Java's `BitSet`** does the same with `nextSetBit(0)` and `clear(spot)`. It isn't safe for several threads by itself.

Sources: [[13]](#r13)

<a id="cl-22"></a>
## `CL-22` Claims per Second
<!-- Claiming a Spot |  | One lock, a lock per level or bits, measured with 1 to 8 gates -->
How fast does it have to be? The gates ask for 0.4 claims a second. [`LockBench.java`](LockBench.java) lets 1 to 8 threads claim and release as fast as they can, on a board with 50 free spots.

```text
$ python3 java.py speed
million claims with release per second, median of 7 rounds   (aarch64, Java 26)
gates at once                    1        2        4        8     8 gates, all rounds
one lock                      44.5      6.5      5.2      2.9     1.3 to 14.0
lock per level, nearest       44.9     11.1      9.0      6.0     1.6 to 15.6
lock per level, spread        44.8     32.5     75.4     10.5     8.9 to 12.8
bits, nearest spot            53.7     20.9     10.3      3.5     3.4 to 3.5
bits, spread                  53.6    107.2    214.9    428.4     424.5 to 429.1
```

![Five lines on a logarithmic axis from one to eight gates. One lock, a lock per level and bits all fall from about 50 million to between three and six million as long as everybody wants the nearest spot. A lock per level with spread gates falls less. Spread bits climb to several hundred million](./figures/speed.svg)

*Figure 14: A finer lock alone changes nothing. Spreading the gates does, as far as there are places to spread to: 3 levels for 8 gates, or 8 words. The garage's need of 0.4 a second would lie far below the picture. Each step of the vertical axis is ten times the one below. Measured by `java.py speed`.*

- **One lock gets slower with more threads**, because they spend their time handing it over ([Mutex](../../synchronization-primitives/mutex/README.md#lc-20) takes that apart).
- **Finer locks and bits aren't a cure**, as long as everybody wants the nearest spot. Then all of them fight for the lock of level 1, or for the same word. The second row is the control for the third: the same three locks, but everybody begins on level 1, and it's now ahead of the one lock and now behind it.
- **What helps is spreading.** In the two rows with "spread" each gate begins at a level or a word of its own, the bits also in a cache line of their own. The price: nobody gets the nearest spot any more.
- **How far to trust it**: these rows measure how threads get in each other's way, and other programs disturb exactly that. In eleven runs, most of them on a busy computer, the middle value of "one lock" with 8 gates lay between 1.2 and 10.9 million. So the order of the first, second and fourth row isn't certain. What came out of every run: spread bits are far ahead of all others. A small loop shows a mechanism, it doesn't size a system.
- **The choice**: one lock. Even its worst run did more than a million claims a second with 8 gates, against 0.4 that are needed. That's the lock in memory. This page's garage writes to disk while it holds the lock, and then the disk sets the pace: 224 a second ([DK-24](#dk-24)), still far more than enough. Nobody needs the bits for speed here. They're nice because "nearest" and "how many" become one instruction for each word.

<a id="cl-23"></a>
## `CL-23` How Often the Gap Bites
<!-- Claiming a Spot |  | Why no test finds it, and why the drivers do -->
With the printer in the gap everybody notices on the first busy evening. In most programs the gap is much shorter, and that's worse: it hides. [`gap.py`](gap.py) lets a million cars through four busy gates and counts how often a second gate looks before the first has taken.

```text
$ python3 gap.py
gap        double spots per 1,000 cars   by hand    in 100 evenings with 500 cars
0.001 ms                          0.00    0.0003                             0.01
1 ms                              0.29    0.3000                            15.00
5 ms                              1.49    1.4993                            74.96
20 ms                             5.97    5.9880                           299.40
100 ms                           29.62   29.7010                         1,485.05
1 s                             271.11  271.0000                        13,550.00
```

![Dots on two logarithmic axes. With a gap of one millisecond 0.3 of 1,000 cars get a spot that's already given, with 5 milliseconds 1.5, with a second 271](./figures/gap.svg)

*Figure 15: Ten times the gap, ten times the double spots, until the gap gets close to the time for one car. Both axes have equal factors. Computed by `gap.py`.*

- **By hand**: a second look comes from one of the 3 other gates, each every 10 seconds. With a gap of 5 ms that's 3 × 0.005 / 10 = 0.0015, or 1.5 of 1,000 cars. In a long gap two of them may look, and that still counts once, so the exact share is 1 - (1 - gap / 10)³. For 1 s it's 1 - 0.9³ = 0.271 and not 0.3.
- **5 ms are two calls to a database.** In 100 busy evenings with 500 cars each, about 75 drivers find somebody on their spot. In a test with one car at a time nobody does.
- **1 µs is a gap in memory.** Then it's one car in more than 3 million, and nobody will ever believe the driver.
- **The model leaves out** cars that leave in between and a garage that's full, and it takes the busiest rate all evening. On quiet days it's rarer.

<a id="dk-24"></a>
## `DK-24` Before the Paper Prints
<!-- Disk & Paper | The power fails | Nine places to die, and the order that survives all of them -->
A machine forgets when the power fails, and paper doesn't. So the claim goes to disk first, then the paper prints, then the barrier opens. After a crash there may be a spot without a car, which costs a few dollars. There's never a car without a spot. This is the rule of [the note before the act](../../../distributed-systems/failure-models/partial-failure/README.md#ch-09).

![A line of time for one car: claim, commit, paper, barrier, payment, commit, answer, exit, commit, barrier. Nine red marks show where the program is killed. Below each group stands what a repeat finds](./figures/crash.svg)

*Figure 16: Killed before its commit, a step never happened. Killed after it, the restart finds it, and the repeated call gets the same answer.*

`build/step4.py` kills the garage's program at each of the nine places, twice in a row, and starts it again. Thabo repeats his last call, as people do. The message that his car has passed the barrier gets lost too, and a minute later Bilal presses at the same gate.

```text
$ python3 step4.py
killed twice at                        papers  cents  Thabo          Bilal, a minute later
claim, before the commit                   1    800  L1-28, is out  L1-29
claim on disk, before the paper            1    800  L1-28, is out  L1-29
paper printed, before the car is in        3    800  L1-28, is out  L1-29
payment, between its two rows              1    800  L1-28, is out  L1-29
payment, before the commit                 1    800  L1-28, is out  L1-29
payment on disk, before the answer         1    800  L1-28, is out  L1-29
exit, before the commit                    1    800  L1-28, is out  L1-29
exit on disk, before the barrier           1    800  L1-28, is out  L1-29
barrier up, before the car is out          1    800  L1-28, is out  L1-29
backs out, comes back an hour later: paper 1 L1-28 -> paper 2 L1-28
after 431 cars: full / with a permit: paper 433 L1-21
```

| The restart finds | What may have happened | What the gate does |
|---|---|---|
| no ticket for this gate | the claim wasn't committed | waits for the button |
| HELD, a car stands at the gate | paper printed or not, nobody knows | prints the same ticket again |
| HELD, no car, the sensor saw one pass | it's inside | sets INSIDE |
| HELD, no car, no sign of one | it drove in or away | sets INSIDE, and the round at night frees the spot |
| LEAVING, a car stands at this exit | the barrier opened or not | opens it once more |

- **Bilal gets a spot of his own.** The gate stores the plate with the ticket. The same plate means "print again", another one means that the first car is in. Without the plate Bilal would get Thabo's paper: the same spot and the wrong arrival.
- **Three papers, one ticket.** Printing isn't undone by a crash, so the third row of the output has 3 papers. They carry the same number, and that number leaves once.
- **What has to be on disk before the paper**: ticket, spot, gate, plate, arrival, price list. With 312 cars inside, the restart reads 312 rows and takes 312 tags off the board.
- **What's left**: if the barrier opened and the power failed before the car was noted as out, a copy of this ticket could open the same gate once more. That loses a fee, not a car.
- **The last two lines** are the borders: a driver who backs out gets a new ticket with a new arrival an hour later, and a full garage says so.
- **What it costs** ([`commit.py`](commit.py)):

```text
$ python3 commit.py
SQLite 3.55.0
one commit, flushed to the drive  fullfsync=1: median 4.47 ms
one commit, handed to the drive   fullfsync=0: median 0.12 ms
1.7 commits a second keep the disk busy 0.8 % of the time
one lock with the commit inside: 224 a second, 132 times the need
```

That is two commits for each car in (HELD, INSIDE) and three for each car out (payment, LEAVING, LEFT), with all gates busy: 0.4 × 2 + 0.3 × 3 = 1.7. So the commit can stay inside the lock. A commit in a small part of a millisecond is a warning: the data is with the drive, but not yet safe in it. Apple's own Python shows a third number, because its SQLite answers `fullfsync=1` with a weaker flush ([SQLite](../../../systems/sqlite/README.md#ic-07)).

Sources: [[8]](#r8)

<a id="dk-25"></a>
## `DK-25` An Exit without a Network
<!-- Disk & Paper |  | What the barrier does when nobody answers, and a ticket that proves itself -->
A closed exit is worse than a lost fee. With 3 exits and 10 seconds per car, five minutes without an answer hold back 3 × 300 / 10 = 90 cars (**calc**). So the owner decides beforehand what a gate does when it can't ask.

| What fails | What still works | The exit |
|---|---|---|
| The internet | the garage's own controller | works, card payments wait |
| The card network | the fee | takes the card without asking up to a limit, or lets the car go and sends a bill |
| The controller | the paper | can't know what was paid: opens, notes ticket and time, and the money is settled afterwards |
| Power at the gate | nothing | the barrier has to open by hand or by a spring |

**Open, and write it down** is this page's choice. The case in [RC-32](#rc-32) shows what it costs to have none. In the third row the exit still wants to know whether the paper is real, and which arrival belongs to it. So the ticket has to prove itself. This is Femi's, as it stands in the barcode:

```text
$ python3 payload.py ticket
central|1042|2|2026-11-01T05:50:00Z|f9c3164b4be17328ac96cb021f218c25   68 characters
genuine: True   an hour later written on it: False   cut: False   empty: False
```

![The ticket's 68 characters in five fields: garage, ticket number, gate, arrival in UTC, and the signature of 32 characters](./figures/ticket.svg)

*Figure 17: The first four fields can be read by anybody. The fifth can only be made with the garage's key.*

- **The signature** is an HMAC with SHA-256: a fingerprint of the first four fields mixed with a secret key. It's cut from 32 to 16 bytes, half its length, the shortest cut that its specification recommends. An hour later on the paper, and the fingerprint is another one.
- **What it can't prove**: that Femi has paid. A pay machine could print a receipt with a signature of its own. And that a copy of this ticket hasn't left by another exit a minute ago: without a network each gate knows only its own list. The garage takes that risk and finds it afterwards, see [exercise 4](#by-34).
- **The key lies in every gate.** Whoever steals a gate can print tickets, so the key has to be changeable, and a gate accepts the old one until the last old ticket has left.
- **Paying itself**: [Authorization, Capture & Settlement](../../../internet-platforms/card-payments/authorization-capture-settlement/README.md).

Sources: [[9]](#r9)

<a id="jv-26"></a>
## `JV-26` The Garage in Java
<!-- In Java | One class, one lock | The 27 lines that matter, out of 100 -->
The whole solution is one class with one lock. What may be false for a moment happens inside `synchronized`, and what lies outside never changes. This is what an interviewer wants to see; the rest of [`Garage.java`](Garage.java) is records and a constructor.

```java
    synchronized Optional<Ticket> park(int gate, Vehicle v, Instant now) {
        Ticket held = atGate[gate];
        if (held != null && held.vehicle().equals(v) && inside.containsKey(held.id()))
            return Optional.of(inside.get(held.id()));                             // button pressed twice: reprint
        for (int p : poolsFor(v)) {
            int spot = free[p].nextSetBit(0);                                      // find ...
            if (spot < 0) continue;
            free[p].clear(spot);                                                   // ... and take, under one lock
            Ticket t = new Ticket(++lastId, v, spot, now, tariff, 0);
            inside.put(t.id(), t);
            atGate[gate] = t;                                                      // an unclear older ticket stays inside
            return Optional.of(t);
        }
        return Optional.empty();
    }
```

```java
    synchronized boolean leave(int gate, long id, Instant now) {
        Ticket t = inside.get(id);
        if (t == null && atGate[gate] != null && atGate[gate].id() == id) return true;   // this gate asks again
        if (t == null || t.tariff().fee(t.entered(), now.minus(GRACE)) > t.paid()) return false;
        atGate[gate] = t;
        return release(id);
    }
    private boolean release(long id) {
        Ticket t = inside.remove(id);
        if (t != null) free[pool(spots.get(t.spot()).size(), spots.get(t.spot()).accessible())].set(t.spot());
        return t != null;
    }
```

- **`poolsFor(v)`** gives the sets of bits that this vehicle may use, the best first. There are six sets, 3 sizes × with permit or without (**calc**).
- **`atGate`** remembers the last ticket of each gate. That's how a repeated call gets the same answer, at the entrance and at the exit.
- **`t.tariff()`** is the price list from the arrival, so a new one can't touch the cars inside.
- **Not in this file**: the disk. After a restart this garage would be empty.
- **Its tests**, `python3 java.py test` or `java GarageTest.java`: fees at 11 borders, Femi's night, L2-117, repeated calls, and 1,000 cars on 8 threads, a thousand times, against a record of owners that belongs to the test. Since Java 22 one command compiles both files.

Sources: [[26]](#r26)

<a id="ct-27"></a>
## `CT-27` Reservations
<!-- More than One Garage | Later, and elsewhere | A spot that's free now but promised at six -->
Don't reserve a spot. Reserve room for a time span, and choose the spot at the gate. Nobody can promise that the car now on L2-117 is gone at 18:00, but "25 of 431" is a safe promise.

| At 17:00, compact cars | Number |
|---|---:|
| Free now | 40 |
| Promised from 18:00 | 25 |
| May still be given away at the gate | 40 - 25 = 15 (**calc**), if no car inside is counted on to leave |

- **The new question** is "how many are free during the whole span?" It needs the promises sorted by time, and one lock around the check and the promise, or the race is back.
- **A promise is used up** when its car comes in. Strike it off in the same step that takes the spot, or 15 empty spots are refused because of 25 drivers who are already inside.
- **If each reservation names its spot**, let the database refuse overlaps. PostgreSQL does it with `EXCLUDE USING GIST (spot WITH =, during WITH &&)`, after `CREATE EXTENSION btree_gist`: the same spot and overlapping times can't both exist. This line wasn't run for this page.
- **A driver who doesn't come** needs an end on the promise.

Sources: [[10]](#r10)

<a id="ct-28"></a>
## `CT-28` A Hundred Garages
<!-- More than One Garage |  | What stays in each garage, and what may be old elsewhere -->
A hundred garages are 50,000 spots and 100 × 0.4 = 40 arrivals a second at the busiest. One database could carry that. The board stays in each garage for another reason: its gates have to work when the line is cut.

| What | Lives in | When the network is gone |
|---|---|---|
| Spots, tickets, fees, barriers | the garage | works as always |
| Price list | made by the center, copied with a number | the last copy stays valid |
| Reservations | the garage gives the center a quota | the center sells what's left of it |
| Payments by app | the center | the exit doesn't know yet: open, settle later |
| Free spots on the city's map | a copy | shows its age, or nothing |

- **The quota saves the call.** Central lets the city sell 25 of its spots. Both sides sell at the same moment and can't give away more than there are. Databases know the idea as escrow.
- **After an hour without a line**: at most 1,440 arrivals and 1,080 exits of about 200 bytes are 504 KB (**calc**). Each event has a number, so sending it twice does no harm.
- **The price of this choice**: a garage that keeps working while it's cut off shows old numbers elsewhere ([CAP Theorem](../../../distributed-systems/fundamental-limits/cap-theorem/README.md), [Offline-First Sync](../../../client-engineering/app-architecture/offline-first-sync/README.md)).

Sources: [[15]](#r15)

<a id="iv-29"></a>
## `IV-29` Forty-Five Minutes
<!-- The Interview | The whole page on a whiteboard | What to ask, draw, write and say, and when to stop -->
In an interview this question isn't about parking. It shows whether somebody finds the two promises and keeps them when two gates ask at once. The minutes are a proposal, there's no official scheme.

| Minutes | Do | Say, for example |
|---|---|---|
| 0 to 5 | ask the five questions of [RQ-06](#rq-06) | "Does the ticket name a spot? Then I need an allocator and not a counter." |
| 5 to 8 | rate and promises | "Four gates, ten seconds a car: 0.4 a second. No spot twice, every payment once." |
| 8 to 13 | draw five types, write the four calls | "Size is a value with an order. I see no method that a truck would do differently." |
| 13 to 28 | write `park`, `leave` and `fee` | "I take the spot before the ticket exists. The fee gets minutes and gives cents." |
| 28 to 35 | several gates | "Here is the gap. One lock around both closes it. Even with the write to disk inside it does 200 a second, and I need two." |
| 35 to 40 | repeats and crashes | "The payment has a number. The claim is on disk before the paper prints." |
| 40 to 45 | tests, and one extension | "I test the borders of the fee, the last spot from two gates, and the night in November." |

| Popular answer | What it costs | Better |
|---|---|---|
| a class for each vehicle and each spot | ten minutes of typing without a decision | one ordered value |
| a singleton garage | the tests share one garage, and a second garage needs a rewrite | an object that's passed in |
| a pattern for every sentence | the question "why?" has no answer | a pattern when a second variant exists |
| `synchronized` on everything, without a word | nobody knows whether you saw the race | show the gap first, then close it |
| "I'd use Redis", or bits without locks | it solves 0.4 a second | say the number, then choose |

- **When to stop**: as soon as `park`, `leave` and `fee` are right and the gap is closed. Reservations, chargers and a hundred garages are one sentence each, unless you're asked.
- **What's only custom**: that classes come before calls, that patterns get points, how many minutes go to code. Every company does it differently, so ask at the start what they'd like to see.

<a id="rc-30"></a>
## `RC-30` New York, January 1, 2020
<!-- Real Cases | It happened | 14,000 parking meters that didn't know the new year -->
**What people saw.** On New Year's Day 2020 the parking meters of New York City refused credit cards and prepaid parking cards. Coins still worked, and so did the city's app. It wasn't only New York: the city named Washington, Austin and Las Vegas as well.

![A dark gray parking meter with a small screen, a card slot and a coin slot on a sidewalk, a parked car behind it](./figures/muni.jpg)

*Figure 18: One of New York's meters, from the maker Parkeon, two months before that day. Photo: Tdorante10, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Cornell_Tech_td_%282019-11-03%29_022.jpg). Cropped and scaled down.*

**What happened inside.** The city said that the software in this model "had established an end date of January 1, 2020, and had never been updated by the company". Flowbird, the owner of Parkeon, called it a configuration error: "an anti fraud security setting that disabled card payment beyond Jan. 1 2020". What exactly that setting checked isn't in these texts.

| Date | What happened |
|---|---|
| Jan 1 | cards are refused |
| Jan 3 | over 1,750 of about 14,000 meters are repaired. Crews work around the clock, additional electricians in shifts of 12 hours |
| Jan 7 | the city says that all 14,000 work again. On January 3 it had promised that for the evening of January 9 |

**Why it took a week.** The new configuration was there at once, but it had to be brought to the meters, by crews in the street. (14,000 - 1,750) / 4 days are about 3,100 meters a day (**calc**).

**The lesson.** An end date in a setting is a timer that nobody sees. Because `now` is a parameter in [DM-11](#dm-11), a test can play the first of January of each of the next ten years. And whoever puts 14,000 machines on the street needs a way to change them without a visit. In the garage: the machine looked at the calendar and refused good money.

Sources: [[16]](#r16)[[17]](#r17)[[18]](#r18)

<a id="rc-31"></a>
## `RC-31` Flowbird, 2021 and 2022: Paid Again and Again
<!-- Real Cases |  | One stay, many debits, and a promise that nobody checked -->
**What people saw.** Between July 1 and 5, 2021, card payments at parking machines in several American cities were charged several times. Ocean City in Maryland switched paid parking off for two days, on July 5 and 6, which may have cost it up to 20,000 dollars.

**What happened inside.** Flowbird's letter names the root cause: a software upgrade at the credit card gateway on July 1. It was part of preparing for a security audit that wants all software up to date, and it had been tested. After it, transactions were "submitted multiple times in error". Which step sent them again isn't in the letters.

**A second time, in England**, the council of Worcester told what it saw:

| | United States, 2021 | Worcester, 2022 |
|---|---|---|
| Before | upgrade of the gateway on July 1 | payments not taken since about August 29, delayed files sent from September 26 |
| Noticed | July 5 | reports from the day after |
| Size | "a small percentage" of customers | over 200,000 debits too many for 15,000 stays, or 13 for each (**calc**) |
| One driver | not in the letters | 122 debits in three days, 610 pounds |
| Cause named by | Flowbird: the upgrade | the council: a software upgrade by Flowbird, which didn't comment to the newspaper |
| Afterwards | repaired July 6 at 9:00, most refunds done by July 9 | money still missing in mid-October, the council planned to go to court |

**The lesson.** Sending late and sending again are normal, so the receiver has to recognize a repeat. That's the row "every payment counts once" in [RQ-08](#rq-08): a number for each payment, stored in the same step as the money, on **every** station of its way. And somebody has to compare the sums each night: one stay, one debit. In the garage it would be as if the machine took Thabo's 8 dollars again each time it hadn't heard "thank you". Whether that's what happened here, the letters don't say.

Sources: [[19]](#r19)[[20]](#r20)[[21]](#r21)[[22]](#r22)[[27]](#r27)

<a id="rc-32"></a>
## `RC-32` Japan, 2025: The Barriers Stayed Down
<!-- Real Cases |  | Thirty-eight hours, and what the operator changed about opening -->
**What people saw.** On Sunday, April 6, 2025, at about 0:30, the electronic toll lanes on a part of the expressways that the company NEXCO Central runs in Japan stopped working. In such a lane a box in the car tells the toll gate by radio who is passing, and the barrier opens. Now the barriers stayed down, staff stopped each car and explained how to pay later, and the lines grew. A news site counts 108 toll gates in 8 prefectures. On Monday at 14:00, after 37.5 hours (**calc**), a first repair let all cars use the lanes again.

**What happened inside.** The operators' report of June doesn't name the cause. What follows is the same news site's account of what the operator told a committee of experts on April 18: the day before, the system had been changed for a new late-night discount. Data that should have been deleted piled up and damaged the area with the data that says which cards are valid. Without it the lanes couldn't decide, so they didn't open. The recording of the passages by radio still worked.

```mermaid
flowchart TB
    A["April 5: the system is changed"] --> B["April 6, 0:30: the card data is damaged.<br/>The barriers stay down, each car is stopped"]
    B --> C["The barriers are opened"]
    C --> D["Radio left on:<br/>the passages are recorded"]
    C --> E["Radio switched off:<br/>nothing is recorded"]
    D --> F["April 7, 14:00: a first repair,<br/>all lanes work again"]
    E --> F
```
*Figure 19: The barriers were opened in the end, but only some gates kept a record. Drawn from the operators' report of June 2025, the two events of April 5 and 6 with a news site's account of the cause.*

**Where it got worse.** There was no manual for a failure in many places at once. When the barriers were opened, some gates kept the radio on and some had switched it off. The first ones could charge correctly afterwards, the others couldn't. First everybody was asked to pay later on a website, then some were charged through their cards, and on May 2 the operator announced that all who had paid at these exits would get the same amount back, and that those who had only registered on the website wouldn't be billed.

**What was changed.** In May the operator still wanted to leave the radio on in such a case and charge as usual. The manual of June, made by the three NEXCO companies together, says the opposite for this kind of failure: if about 10 cars had to be stopped at a toll gate within 30 minutes, open the barrier, switch the radio off and take no toll.

**The lesson.** It's the table in [DK-25](#dk-25): an exit that can't decide needs a decision that was made before, with a number that anybody on duty can check. Opening and noting is one, opening and giving up the money is another. What hurt was the mixture. In the garage: Rainer would have known within a minute what to do with a jammed barrier. A machine has to be told.

Sources: [[23]](#r23)[[24]](#r24)[[25]](#r25)

# Build your own
You build Central in four steps with Python 3.9 or newer and nothing else. On Windows the time zones of step 3 need one package more, `pip install tzdata`.

<a id="by-33"></a>
## `BY-33` A Garage in Four Steps
<!-- Build Your Own | Type it yourself | Board, lock, money and disk, each with its test -->
**Step 1: the board.** Save this as `step1.py`. It parks, lets out, and checks the first promise after each of 10,000 random moves.

```python
# Step 1: a board with 500 tags, park and leave, and a check of the first promise after every move.
import random

SIZES = ("motorcycle", "compact", "large")                # a vehicle fits into its own size and every later one
LEVELS = ((20, 110, 40), (20, 120, 30), (20, 110, 30))    # spots of each size on levels 1, 2 and 3


def all_spots():
    """(name, size, needs a permit), the nearest to the elevator first."""
    spots = []
    for level, counts in enumerate(LEVELS, 1):
        number = 0
        for size, count in enumerate(counts):
            for k in range(count):
                number += 1
                spots.append((f"L{level}-{number}", size, level == 1 and k < (0, 7, 2)[size]))
    return spots


class Garage:
    def __init__(self):
        self.spots = all_spots()
        self.free = set(range(len(self.spots)))           # the tags on the board
        self.inside = {}                                  # ticket -> spot
        self.last = 0                                     # number of the newest ticket

    def find(self, size, permit=False):
        """The best free spot: with a permit the reserved ones first, then the smallest that fits, then the nearest."""
        spots = self.spots
        fits = [(not spots[n][2], spots[n][1], n) for n in self.free if spots[n][1] >= size and (permit or not spots[n][2])]
        return min(fits)[2] if fits else None

    def park(self, size, permit=False):
        spot = self.find(size, permit)
        if spot is None:
            return None                                   # full for this vehicle
        self.free.remove(spot)
        self.last += 1
        self.inside[self.last] = spot
        return self.last

    def leave(self, ticket):
        self.free.add(self.inside.pop(ticket))

    def check(self):
        taken = list(self.inside.values())
        assert len(taken) == len(set(taken)), "a spot belongs to two tickets"
        assert not self.free & set(taken) and len(self.free) + len(taken) == 500, "a tag is lost"


if __name__ == "__main__":
    dice, garage, full = random.Random(1), Garage(), 0
    for move in range(10_000):
        if garage.inside and dice.random() < 0.47:
            garage.leave(dice.choice(list(garage.inside)))
        elif garage.park(dice.randrange(3), dice.random() < 0.05) is None:
            full += 1
        garage.check()
    print(f"10,000 moves, checked after each: {len(garage.inside)} inside, {len(garage.free)} free, {full} sent away")
```

```text
$ python3 step1.py
10,000 moves, checked after each: 394 inside, 106 free, 170 sent away
```

Nobody asks twice yet: what a repeated button gets comes with step 4. A set is the board: `remove` takes the tag, `add` hangs it back. `find` and `remove` are still two lines, and with one gate that's fine.

**Step 2: four gates.** `Gap` waits between the two lines until the other gate has looked too, so the bad second comes every time. `Locked` puts one lock around both.

```python
# Step 2: several gates at once. First with a gap between look and take, then with a lock around both.
import sys
import threading

from step1 import Garage


class Gap(Garage):
    def __init__(self, gates):
        super().__init__()
        self.printing = threading.Barrier(gates)          # every gate has looked, and its printer is running

    def park(self, size, permit=False):
        spot = self.find(size, permit)
        self.printing.wait(timeout=5)                     # in this time the other gates look at the same board
        self.free.discard(spot)
        self.last += 1
        return spot


class Locked(Garage):
    def __init__(self):
        super().__init__()
        self.lock = threading.Lock()

    def park(self, size, permit=False):
        with self.lock:                                   # look and take, and nobody else in between
            return super().park(size, permit)

    def leave(self, ticket):
        with self.lock:
            super().leave(ticket)


def last_compact(garage):
    """The board at 19:02: L2-117 is the last free compact spot, and all large ones are free."""
    keep = {n for n, (name, size, permit) in enumerate(garage.spots) if name == "L2-117" or size == 2}
    garage.free &= keep


def at_once(work, count):
    threads = [threading.Thread(target=work, args=(n,)) for n in range(count)]
    for t in threads: t.start()
    for t in threads: t.join()


if __name__ == "__main__":
    if sys.argv[1:] == ["gap"]:
        garage, papers = Gap(2), [None, None]
        last_compact(garage)
        def press(gate): papers[gate] = garage.spots[garage.park(1)][0]
        at_once(press, 2)
        print("without a lock: Thabo", papers[0], " Bilal", papers[1])
    else:
        garage, papers = Locked(), [None, None]
        last_compact(garage)
        def press(gate): papers[gate] = garage.spots[garage.inside[garage.park(1)]][0]
        at_once(press, 2)
        print("with a lock:    one gets", *sorted(papers, reverse=True)[:1], " the other", *sorted(papers)[:1])

        garage, owner, twice = Locked(), {}, []
        def gate(n):                                      # each gate sends 1,000 cars and keeps up to 50 inside
            mine = []
            for car in range(1000):
                ticket = garage.park(1)
                spot = garage.inside[ticket]
                if owner.setdefault(spot, ticket) != ticket: twice.append(spot)
                mine.append((ticket, spot))
                if len(mine) > 50:
                    old, spot = mine.pop(0)
                    del owner[spot]
                    garage.leave(old)
        at_once(gate, 8)
        garage.check()
        print(f"8 gates, 8,000 cars: {len(twice)} spots given twice, {len(garage.inside)} inside, {len(garage.free)} free")
```

First break it, then run it with the lock. The second run also sends 8,000 cars through eight gates:

```text
$ python3 step2.py gap
without a lock: Thabo L2-117  Bilal L2-117
```

```text
$ python3 step2.py
with a lock:    one gets L2-117  the other L1-133
8 gates, 8,000 cars: 0 spots given twice, 400 inside, 100 free
```

**Step 3: money.** The fee, the quarter of an hour, and a payment that comes twice. `test_fees` counts each stay from 0 to 49 hours minute by minute, on a normal evening and across both changes of the clock, and compares.

```python
# Step 3: money. The fee in whole cents, fifteen minutes to the barrier, and a payment that arrives twice.
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from step2 import Locked

TARIFF = (0, 500, 800, 1100, 1400, 1700, 2000, 2300, 2400)     # cents for 0, 1, 2 ... started hours, the last is a day
GRACE = 15 * 60                                                # seconds from the machine to the barrier
NEW_YORK = ZoneInfo("America/New_York")


def fee(start, end, tariff=TARIFF):
    """Cents for a stay. start and end are seconds since 1970, never what a wall clock shows."""
    minutes = max(0, int(end - start) // 60)                   # begun minutes are free
    days, rest = divmod(minutes, 1440)
    return days * tariff[-1] + tariff[min((rest + 59) // 60, len(tariff) - 1)]


class Paying(Locked):
    def __init__(self):
        super().__init__()
        self.tariff = TARIFF                                   # a new one is for new tickets
        self.entered, self.prices, self.paid = {}, {}, {}      # ticket -> second, ticket -> its tariff, ticket -> cents
        self.seen = {}                                         # payment -> what it said

    def park_at(self, now, size, permit=False):
        with self.lock:
            ticket = super(Locked, self).park(size, permit)
            if ticket:
                self.entered[ticket], self.prices[ticket], self.paid[ticket] = now, self.tariff, 0
            return ticket

    def due(self, ticket, now):
        return max(0, fee(self.entered[ticket], now, self.prices[ticket]) - self.paid[ticket])

    def pay(self, payment, ticket, cents):
        """True: counted, now or before. False: give the money back."""
        with self.lock:
            if payment in self.seen:
                return self.seen[payment] == (ticket, cents)   # the terminal repeats itself
            if ticket not in self.inside or cents <= 0:
                return False
            self.seen[payment] = (ticket, cents)
            self.paid[ticket] += cents
            return True

    def exit(self, ticket, now):
        """True: the barrier opens. What was due fifteen minutes ago must be paid."""
        with self.lock:
            if ticket not in self.inside or fee(self.entered[ticket], now - GRACE, self.prices[ticket]) > self.paid[ticket]:
                return False
            super(Locked, self).leave(ticket)
            return True


def test_fees():
    """Count every stay up to 49 hours minute by minute, from three evenings, and compare with fee()."""
    for evening in (datetime(2026, 6, 1, 19, 2), datetime(2026, 3, 7, 19, 2), datetime(2026, 10, 31, 19, 2)):
        start = evening.replace(tzinfo=NEW_YORK).astimezone(timezone.utc)
        closed = today = 0                                     # cents of the full days, and of the day that runs
        for minute in range(49 * 60 + 1):
            left = (start + timedelta(minutes=minute)).astimezone(NEW_YORK)       # what the clock on the wall shows
            assert fee(start.timestamp(), left.timestamp()) == closed + today, (evening, minute)
            if minute % 1440 == 0:                             # a new day begins with a new first hour
                closed, today = closed + today, 0
            if minute % 60 == 0:                               # a new hour begins: 5 dollars, then 3, never over 24
                today = min(2400, today + (300 if today else 500))
    print("3 evenings, 0 to 49 hours, minute by minute: 8,823 fees agree")


if __name__ == "__main__":
    if sys.argv[1:] == ["night"]:
        came, left = datetime(2026, 11, 1, 1, 50, tzinfo=NEW_YORK), datetime(2026, 11, 1, 1, 20, tzinfo=NEW_YORK, fold=1)
        print("clock on the wall:", (left - came).total_seconds() / 60, "minutes")
        print("real time:        ", (left.timestamp() - came.timestamp()) / 60, "minutes,", fee(came.timestamp(), left.timestamp()), "cents")
    else:
        test_fees()
        garage, hour, minute = Paying(), 3600, 60
        thabo = garage.park_at(0, 1)
        print("after 2 h 00 min:", garage.due(thabo, 2 * hour), "cents due, barrier opens:", garage.exit(thabo, 2 * hour))
        print("payment p1, sent twice:", garage.pay("p1", thabo, 800), garage.pay("p1", thabo, 800), " paid:", garage.paid[thabo])
        late = 2 * hour + 16 * minute
        print("after 2 h 16 min: barrier opens:", garage.exit(thabo, late), " due:", garage.due(thabo, late))
        print("payment p2:", garage.pay("p2", thabo, 300), " barrier opens:", garage.exit(thabo, late))
        garage.check()
```

```text
$ python3 step3.py
3 evenings, 0 to 49 hours, minute by minute: 8,823 fees agree
after 2 h 00 min: 800 cents due, barrier opens: False
payment p1, sent twice: True True  paid: 800
after 2 h 16 min: barrier opens: False  due: 300
payment p2: True  barrier opens: True
```

The counting in `test_fees` is a second program for the same price list, written another way. If both had the same mistake, it would have to be made twice.

**Step 4: the disk.** Now the board lies in SQLite, and `place(...)` marks where the program can be killed. These are the two calls that hand out something in the real world, a paper and an open barrier:

```python
def button(db, gate, plate, now, size=1, permit=0):
    db.execute("BEGIN IMMEDIATE")                          # from here on nobody else writes
    held = db.execute("SELECT ticket, spot FROM stay WHERE gate = ? AND state = 'HELD' AND plate = ?", (gate, plate)).fetchone()
    if held is None:                                       # else this car pressed again: print the same ticket
        drove_in(db, gate)                                 # another car's ticket still waits here? Then that car is in
        taken = {row[0] for row in db.execute("SELECT spot FROM stay WHERE state IN ('HELD', 'INSIDE')")}
        board = Garage()                                   # step 1's board, without the tags that are out
        board.free = {n for n, spot in enumerate(board.spots) if spot[0] not in taken}
        best = board.find(size, permit)
        if best is None:
            db.execute("COMMIT")
            return act("full")
        spot = board.spots[best][0]
        ticket = db.execute("INSERT INTO stay (spot, gate, plate, entered, tariff, state) VALUES (?, ?, ?, ?, ?, 'HELD')",
                            (spot, gate, plate, now, json.dumps(TARIFF))).lastrowid
        held = ticket, spot
    place("claim, before the commit")
    db.execute("COMMIT")
    place("claim on disk, before the paper")
    act("paper %d %s" % held)
    place("paper printed, before the car is in")
```

```python
def leave(db, gate, ticket, now):
    db.execute("BEGIN IMMEDIATE")
    row = db.execute("SELECT state, gate, entered, tariff, paid FROM stay WHERE ticket = ?", (ticket,)).fetchone()
    if row and row[0] in ("HELD", "INSIDE") and fee(row[2], now - GRACE, json.loads(row[3])) <= row[4]:
        db.execute("UPDATE stay SET state = 'LEAVING', gate = ? WHERE ticket = ?", (gate, ticket))
        row = "LEAVING", gate
    place("exit, before the commit")
    db.execute("COMMIT")
    place("exit on disk, before the barrier")
    act("barrier up" if row and row[:2] == ("LEAVING", gate) else "barrier stays down")
    place("barrier up, before the car is out")
```

That's the core and not the whole. Take [`step4.py`](build/step4.py) from the folder to run it: its 167 lines also hold the tables, `pay`, `backed_out`, and the test that kills and repeats. Its output stands in [DK-24](#dk-24). **Break it**: [`early.py`](build/early.py) prints before it writes, and the power fails in between.

```text
$ python3 early.py
Thabo at gate 0: paper for L1-28
Bilal at gate 1: paper for L1-28
```

Two papers for one spot again, this time without any second gate at the same moment. It's the race of 19:02 with a power failure in place of Bilal's thumb.

<a id="by-34"></a>
## `BY-34` Exercises
<!-- Build Your Own |  | Four changes to your garage, with answers that run -->
1. **The sign.** Print how many spots a motorcycle, a car and a van could use, with and without a permit. Count, don't keep a counter.
2. **Ten bays for buses** behind the garage. How much of `find` has to change? Fill the garage with cars and see whether a bus still gets a bay.
3. **Reservations.** 40 spots are free, and a list says how many are promised from when to when. How many may the gate still give away? Try promises that overlap and some that don't.
4. **No network.** Two exits check signed tickets, each with its own list. Attack them: the same paper twice, another hour, a copy at the other exit. What finds the copy?

<details><summary>Answer 1: the sign</summary>

```python
# Exercise 1: the sign at the entrance, counted from the board and never kept beside it.
from step1 import SIZES, Garage


def sign(garage, size, permit=False):
    return sum(garage.spots[n][1] >= size and (permit or not garage.spots[n][2]) for n in garage.free)


garage = Garage()
for size, name in enumerate(SIZES):
    print(f"{name:11}{sign(garage, size):4}   with a permit{sign(garage, size, True):4}")
garage.park(1)
print("one car later:", [sign(garage, size) for size in range(3)])
```

```text
$ python3 ex1.py
motorcycle  491   with a permit 500
compact     431   with a permit 440
large        98   with a permit 100
one car later: [490, 430, 98]
```

One compact car changes the first two numbers, because the rows overlap.
</details>

<details><summary>Answer 2: buses</summary>

```python
class WithBuses(Garage):
    def __init__(self, limit):
        super().__init__()
        self.limit = limit                                # the largest spot that a vehicle of each size may take
        self.spots += [(f"B-{n}", 3, False) for n in range(1, 11)]
        self.free = set(range(len(self.spots)))

    def find(self, size, permit=False):
        spots = self.spots
        fits = [(not spots[n][2], spots[n][1], n) for n in self.free
                if size <= spots[n][1] <= self.limit[size] and (permit or not spots[n][2])]
        return min(fits)[2] if fits else None
```

```text
$ python3 ex2.py
every larger spot   : 441 cars get in, then a bus is sent away
no car on a bus bay : 431 cars get in, then a bus gets a bay
```

This is the new part, [`ex2.py`](build/ex2.py) also fills the garage. For the bus a new row is enough. But "every larger spot" now means the bays too, and the cars take all ten. A rule that was right for three sizes needs an upper end with four.
</details>

<details><summary>Answer 3: reservations</summary>

```python
def still_to_sell(free, promises):
    """promises: (from, to, spots). Only promises whose car hasn't come yet. Every car inside counts as staying."""
    peak = max((sum(n for a, b, n in promises if a <= start < b) for start, _, _ in promises), default=0)
    return max(0, free - peak)
```

```text
$ python3 ex3.py
25 from 18 to 21:                   15
15 from 18 to 21, 10 from 20 to 23: 15
15 from 18 to 20, 10 from 20 to 23: 25
15 are free, and all 25 have come:   15
```

The four calls stand in [`ex3.py`](build/ex3.py). What counts is the highest number of promises at one time, not their sum. The peak can only begin where a promise begins, so it's enough to look there. In a real garage this check and the new promise stand under one lock.
</details>

<details><summary>Answer 4: no network</summary>

```python
class OfflineExit:
    def __init__(self):
        self.left = set()                                 # the tickets that left here

    def let_out(self, paper):
        body, _, given = paper.rpartition("|")
        if not hmac.compare_digest(given.encode(), tag(body).encode()): return "not our ticket"
        if body in self.left: return "used here before"
        self.left.add(body)
        return "barrier up"
```

```text
$ python3 ex4.py
east: barrier up / again: used here before / other hour: not our ticket
west, with a copy: barrier up
after the outage, in both lists: ['1042']
```

`tag` makes the signature, as in [DK-25](#dk-25), and [`ex4.py`](build/ex4.py) holds the attacks. The signature stops the forged hour, and the list stops the second use at the same exit. The copy at the other exit gets through, and only comparing both lists shows it. The loss is one fee. These exits don't ask about money at all, because without the controller they can't know what was paid.
</details>

# Reference
The mistakes, the sums and the sources of this page, to look up.

<a id="rf-35"></a>
## `RF-35` Common Mistakes & Formulas
<!-- Reference | To look up | What people get wrong, and every sum in one place -->
| People say | It's rather like this |
|---|---|
| "Python's global lock makes it safe." | It protects single steps. Look and take are two. |
| "It never happened in our tests." | With 5 ms it takes several gates and hundreds of cars, see [CL-23](#cl-23). |
| "Paid is a state." | It's an amount. Waiting makes it too small. |
| "No answer means that the payment failed." | It means that nobody knows. Send the same number again. |
| "Store local time, the garage has only one zone." | One night a year has an hour twice, one lacks an hour. |
| "Finer locks are better." | Not if everybody wants the nearest spot. And one lock with its write to disk inside is a hundred times faster than the gates need. |
| "The barrier must stay down when in doubt." | Three exits hold back 90 cars in five minutes. |
| "The counter and the board show the same." | Until the first crash between them. |

| Quantity | Formula | Example |
|---|---|---|
| Arrivals per second | gates / seconds per car | 4 / 10 = 0.4 |
| Shortest time to fill | spots × seconds per car / gates | 500 × 10 / 4 = 1,250 s = 20.8 min |
| Cars inside | arrivals per hour × mean stay | 160 × 2.5 = 400 |
| Double spots per car, short gap | (gates - 1) × gap / seconds per car | 3 × 0.005 / 10 = 0.0015 |
| Started hours | (minutes mod 1,440 + 59) / 60, rounded down | 121 min: 3 |
| Fee | full days × day price + price of the started hours | 1,441 min: 2,400 + 500 = 2,900 |
| Barrier opens | fee(arrival, now - 15 min) ≤ paid | 21:17: 800 ≤ 800 |

The page's programs: `slow.py`, `promises.py`, `gap.py`, `payload.py` and `commit.py` print the tables of Level 3, `java.py` starts `GarageTest.java` and `LockBench.java`. In `build/` lie the four steps, `early.py` and the answers `ex1.py` to `ex4.py`.

<a id="rf-36"></a>
## `RF-36` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | U.S. Department of Justice, "2010 ADA Standards for Accessible Design", 208.2 with table 208.2, 208.2.4, 208.3.1, 502.2 [link](https://www.ada.gov/law-and-regs/design-standards/2010-stds/) | `read` |
| <a id="r2"></a>2 | Parking BOXX (manufacturer), "How to Size Your Parking Entry Lanes": 8 to 12 s per ticket [link](https://parkingboxx.com/blog/technology/parking-entry-queue-planning-ddc/) | `read` |
| <a id="r3"></a>3 | Arlington County, Virginia, "Sample Queue Analysis" for a garage: 9 s per visitor, plus 1 s per car [link](https://arlingtonva.us/wp-content/uploads/sites/21/2016/04/Sample-Queue-Analysis.pdf) | `read` |
| <a id="r4"></a>4 | Python documentation, `datetime`, subtraction with the same `tzinfo` [link](https://docs.python.org/3/library/datetime.html) | `read` |
| <a id="r5"></a>5 | Java SE 26 API, `ZonedDateTime`, gaps and overlaps [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/time/ZonedDateTime.html) | `read` |
| <a id="r6"></a>6 | Time zone database, release 2026a, file `northamerica`, rule US since 2007: first Sunday in November, 2:00 [link](https://raw.githubusercontent.com/eggert/tz/2026a/northamerica) | `read` |
| <a id="r7"></a>7 | SQLite, "Partial Indexes", unique partial indexes [link](https://www.sqlite.org/partialindex.html) | `read` |
| <a id="r8"></a>8 | SQLite, "Pragma statements", `synchronous` and `fullfsync` [link](https://www.sqlite.org/pragma.html) | `read` |
| <a id="r9"></a>9 | Krawczyk, Bellare, Canetti, "HMAC: Keyed-Hashing for Message Authentication", RFC 2104, 1997 [link](https://www.rfc-editor.org/rfc/rfc2104.txt) | `read` |
| <a id="r10"></a>10 | PostgreSQL 17 documentation, 8.17 Range Types, exclusion constraints [link](https://www.postgresql.org/docs/17/rangetypes.html) | `read` |
| <a id="r11"></a>11 | Laroca et al., "A Robust Real-Time Automatic License Plate Recognition Based on the YOLO Detector", 2018 [link](https://arxiv.org/abs/1802.09567) | `read` |
| <a id="r12"></a>12 | U.S. Department of Transportation, ITS Deployment Evaluation 2016-B01101, on the SFpark sensors [link](https://www.itskrs.its.dot.gov/2016-b01101) | `read` |
| <a id="r13"></a>13 | Java SE 26 API, `BitSet`: not safe for several threads without synchronization [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/BitSet.html) | `read` |
| <a id="r14"></a>14 | Little, "A Proof for the Queuing Formula: L = λW", *Operations Research* 9(3), 1961 | `lit` |
| <a id="r15"></a>15 | O'Neil, "The Escrow Transactional Method", *ACM Transactions on Database Systems* 11(4), 1986 | `lit` |
| <a id="r16"></a>16 | New York City DOT, press release 20-002, January 3, 2020, with Flowbird's statement [link](https://www.nyc.gov/html/dot/html/pr2020/pr20-002.shtml) | `read` |
| <a id="r17"></a>17 | ABC7 New York, "New York City parking meters rejecting credit cards due to software glitch", January 4, 2020, with both statements in full sentences [link](https://abc7ny.com/post/nyc-parking-meters-rejecting-credit-cards/5810943/) | `read` |
| <a id="r18"></a>18 | CBS New York, "DOT: All NYC Parking Meters Fixed", January 7, 2020 [link](https://www.cbsnews.com/amp/newyork/news/nyc-parking-meters-fixed-software-glitch) | `read` |
| <a id="r19"></a>19 | Flowbird North America, letter to clients, July 7, 2021, on the site of the Treasurer of St. Louis [link](https://www.stltreasurer.org/wp-content/uploads/2021/07/Card-Transaction-Duplication-Issue-Explanation_Flowbird_7-7-2021.pdf) | `read` |
| <a id="r20"></a>20 | Flowbird North America, updated letter, July 9, 2021 [link](https://flowbird.group/smartcity/us/?p=9488) | `read` |
| <a id="r21"></a>21 | Associated Press at WTOP, on Ocean City, July 11, 2021 [link](https://wtop.com/maryland/2021/07/glitch-at-ocean-city-parking-kiosks-may-have-cost-city-40k-in-revenue) | `read` |
| <a id="r22"></a>22 | The Guardian at Yahoo Finance, "Worcester parking glitch drains money from drivers' bank accounts" [link](https://uk.finance.yahoo.com/news/worcester-parking-glitch-drains-money-112933627.html) | `read` |
| <a id="r23"></a>23 | NEXCO East, Central and West, report to Japan's Ministry of Land, Infrastructure, Transport and Tourism, June 26, 2025 (Japanese) [link](https://www.mlit.go.jp/road/ir/ir-council/gyomu-tenken-followup/pdf/s3-0.pdf) | `read` |
| <a id="r24"></a>24 | NEXCO Central, press release of May 2, 2025, on the tolls during the failure (Japanese) [link](https://www.c-nexco.co.jp/corporate/pressroom/news_release/6355.html) | `read` |
| <a id="r25"></a>25 | Rocket Boys, report on the committee's first meeting of April 18, 2025: cause, 108 gates in 8 prefectures (Japanese) [link](https://rocket-boys.co.jp/?p=16159) | `read` |
| <a id="r26"></a>26 | JEP 458: Launch Multi-File Source-Code Programs, Java 22 [link](https://openjdk.org/jeps/458) | `read` |
| <a id="r27"></a>27 | LocalGov, on 200,000 duplicate parking payments in Worcester [link](https://www.localgov.co.uk/Council-to-take-legal-action-over-200000-parking-payments/54988) | `read` |
