<!-- HP-05.137 | plan | L -->
# Design a Ticket Booking System (Movies, Concerts)
`HP-05.137` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A seat must be kept for a buyer who may never pay, and freed at the right second. The page goes from one conditional update on one seat to 500,000 people in front of 20,000 seats.

**Needs**: [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md), [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md). **Leads to**: [Design a Hotel Management System](../../medium-problems/design-a-hotel-management-system/README.md), [Design an Online Shopping System (Amazon)](../design-an-online-shopping-system/README.md), [Leases](../../../distributed-systems/coordination-services/leases/README.md), [Unit of Work](../../application-patterns/unit-of-work/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Seat State -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Seat State</h3></td>
    <td><code>SS-01</code></td><td>Conditional Update</td><td>How UPDATE with WHERE state = free lets one buyer win</td></tr>
    <tr><td><code>SS-02</code></td><td>Row Locks</td><td>SELECT FOR UPDATE, its waiting line and its deadlocks</td></tr>
    <tr><td><code>SS-03</code></td><td>Unique Constraint</td><td>Letting the database refuse the second sale</td></tr>
    <tr><td><code>SS-04</code></td><td>Multi-Seat Atomicity</td><td>F7 and F8 together or neither</td></tr>
    <tr><td><code>SS-05</code></td><td>Isolation Levels</td><td>Which level still sells a seat twice, shown in two sessions</td></tr>
    <!-- Holds -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Holds</h3></td>
    <td><code>HO-06</code></td><td>Hold Expiry</td><td>Comparing times on read instead of trusting a cleaner</td></tr>
    <tr><td><code>HO-07</code></td><td>Expiry Sweeper</td><td>What the background job is for, and what it isn't</td></tr>
    <tr><td><code>HO-08</code></td><td>Clock Source</td><td>Whose 19:08:00 counts</td></tr>
    <tr><td><code>HO-09</code></td><td>Hold Abuse</td><td>One person with 40 browsers and no intention to pay</td></tr>
    <!-- Payment -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Payment</h3></td>
    <td><code>PA-10</code></td><td>Late Payment</td><td>Paid at 19:08:01, with the seat already in other hands</td></tr>
    <tr><td><code>PA-11</code></td><td>Payment State Machine</td><td>Created, pending, paid, failed, refunded</td></tr>
    <tr><td><code>PA-12</code></td><td>Idempotent Confirmation</td><td>The partner's message that arrives three times</td></tr>
    <tr><td><code>PA-13</code></td><td>Authorize Then Capture</td><td>Reserving money before giving the seat</td></tr>
    <!-- Domain Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Domain Model</h3></td>
    <td><code>DM-14</code></td><td>Venue, Show, Seat, Ticket</td><td>Why a chair and a seat for sale are two things</td></tr>
    <tr><td><code>DM-15</code></td><td>Show Seats</td><td>180 rows per show, or one row with a map of bits</td></tr>
    <tr><td><code>DM-16</code></td><td>Price Tiers</td><td>Prices that belong to the show and not to the chair</td></tr>
    <tr><td><code>DM-17</code></td><td>Ticket Codes</td><td>A code at the door that can be used once, also offline</td></tr>
    <!-- Seat Selection -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Seat Selection</h3></td>
    <td><code>SE-18</code></td><td>Best Available</td><td>Finding 4 together near the middle</td></tr>
    <tr><td><code>SE-19</code></td><td>Orphan Seats</td><td>The rule against leaving one empty chair</td></tr>
    <tr><td><code>SE-20</code></td><td>Stale Seat Maps</td><td>A picture that was true 5 s ago</td></tr>
    <tr><td><code>SE-21</code></td><td>General Admission</td><td>A counter instead of chairs, and why it gets hotter</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-22</code></td><td>Ticket Booking Implementation</td><td>Holds, orders and expiry in Java and SQL</td></tr>
    <tr><td><code>IM-23</code></td><td>Double-Sale Test</td><td>200 threads, 2 seats and a database that must say no 199 times</td></tr>
    <tr><td><code>IM-24</code></td><td>Crash Tests</td><td>Stopping between payment and ticket</td></tr>
    <!-- Start of Sale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Start of Sale</h3></td>
    <td><code>ST-25</code></td><td>Demand Arithmetic</td><td>500,000 people, 20,000 seats and orders per second</td></tr>
    <tr><td><code>ST-26</code></td><td>Virtual Waiting Room</td><td>Admitting people at the rate the seats table can take</td></tr>
    <tr><td><code>ST-27</code></td><td>Hot Rows</td><td>Everyone wants row A, and how random offers spread them</td></tr>
    <tr><td><code>ST-28</code></td><td>Bots</td><td>Limits per person, and what they cost real fans</td></tr>
    <!-- Operations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operations</h3></td>
    <td><code>OP-29</code></td><td>Canceled Shows</td><td>20,000 refunds and an order of work</td></tr>
    <tr><td><code>OP-30</code></td><td>Resale and Transfer</td><td>A new code that kills the old one</td></tr>
    <tr><td><code>OP-31</code></td><td>Ticketmaster Sale 2022</td><td>What billions of requests did to one sale</td></tr>
    <!-- Scale -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Scale</h3></td>
    <td><code>SC-32</code></td><td>Partition by Show</td><td>Why the load splits well, except for the one show</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-33</code></td><td>Isolation Lab</td><td>Two sessions, one seat, four isolation levels, with output</td></tr>
    <tr><td><code>RF-34</code></td><td>Formulas</td><td>Admission rate and hold time with worked numbers</td></tr>
    <tr><td><code>RF-35</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-36</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Seat row**: Free, held or sold, with a time
- [L1] **Hold**: A promise with an end
- [L2] **Order**: Several seats that belong together
- [L3] **Payment**: Another system with its own opinion
- [L4] **Show**: 180 or 20,000 seats and one start of sale
- [L5] **Sale day**: More buyers than the system may let in

## Reference shows
A cinema hall with 180 seats and 6 shows per day, and a concert with 20,000 seats

## Running example
Seats F7 and F8 are held at 19:00:00 for 8 minutes, and the payment succeeds at 19:08:01
