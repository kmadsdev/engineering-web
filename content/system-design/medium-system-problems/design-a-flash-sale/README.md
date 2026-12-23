<!-- AD-07.104 | plan | M -->
# Design a Flash Sale
`AD-07.104` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is one contended number, a counter that everybody wants to lower at once. The page starts with one row lock and the disk write behind it and ends with a waiting room where being fair is worth more than being fast.

**Needs**: [Average & Peak Traffic](../../capacity-estimation/average-peak-traffic/README.md), [Row, Gap & Table Locks](../../../data-storage/isolation-locking/row-gap-table-locks/README.md). **Leads to**: [Inventory Reservations](../../../internet-platforms/online-stores/inventory-reservations/README.md), [Queue-Based Load Leveling](../../scaling-techniques/queue-based-load-leveling/README.md), [Hot Keys](../../cache-operations/hot-keys/README.md), [Design a Ticket Booking System (Movies, Concerts)](../../../low-level-design/hard-problems/design-a-ticket-booking-system/README.md), [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Demand-to-Stock Ratio</td><td>400 people per phone, so 99.75 % will leave with nothing</td></tr>
    <tr><td><code>LE-02</code></td><td>First-Second Spike</td><td>600,000 requests against 46 orders per second on a normal evening</td></tr>
    <!-- Contended Counter -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Contended Counter</h3></td>
    <td><code>CC-03</code></td><td>Row Lock Throughput</td><td>One commit after the other, and the ceiling that follows</td></tr>
    <tr><td><code>CC-04</code></td><td>Conditional Decrement</td><td><code>stock = stock - 1 WHERE stock &gt; 0</code>, and who gets zero rows</td></tr>
    <tr><td><code>CC-05</code></td><td>In-Memory Counter</td><td>One atomic step in Redis, and what a failover forgets</td></tr>
    <tr><td><code>CC-06</code></td><td>Split Stock Buckets</td><td>50 counters of 100, and the last phone in the wrong one</td></tr>
    <tr><td><code>CC-07</code></td><td>Pre-Minted Tokens</td><td>5,000 tickets in a list instead of a number</td></tr>
    <!-- Admission -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Admission</h3></td>
    <td><code>AM-08</code></td><td>Waiting Room</td><td>Letting in as many as checkout can serve</td></tr>
    <tr><td><code>AM-09</code></td><td>Queue Fairness</td><td>First come, or drawn by lot at 12:00:00</td></tr>
    <tr><td><code>AM-10</code></td><td>Bots & Multiple Accounts</td><td>A proof that costs a person little and a script much</td></tr>
    <tr><td><code>AM-11</code></td><td>Client-Side Spreading</td><td>Buttons, countdowns and random delays in the page</td></tr>
    <!-- Order Flow -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Order Flow</h3></td>
    <td><code>OF-12</code></td><td>Reservation with Expiry</td><td>Ten minutes to pay, and phones that come back</td></tr>
    <tr><td><code>OF-13</code></td><td>Buyer Request Path</td><td>From tap to receipt for buyer 5,000 and buyer 5,001</td></tr>
    <tr><td><code>OF-14</code></td><td>Tables, Tokens & API</td><td>Sale, token, reservation and order with real rows</td></tr>
    <tr><td><code>OF-15</code></td><td>Isolation from the Main Shop</td><td>Own machines, own pool, own domain</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-16</code></td><td>Overselling after Failover</td><td>How a counter that lost 80 ms sold 63 phones too many</td></tr>
    <tr><td><code>FS-17</code></td><td>Ticketmaster Eras Tour Presale, 2022</td><td>3.5 billion requests, bots, and a sale stopped halfway</td></tr>
    <tr><td><code>FS-18</code></td><td>Cost per Sale Event</td><td>Machines for one hour, computed</td></tr>
    <tr><td><code>FS-19</code></td><td>Multi-Region Stock Allocation</td><td>500,000 phones in 20 countries at the same moment</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-20</code></td><td>Code Lab</td><td>One counter in four designs, with sales per second and oversold units</td></tr>
    <tr><td><code>RF-21</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: `stock = 1` and a lock
- [L1] **Commit**: A disk write that the next buyer waits for
- [L2] **Counter**: In memory, 100,000 times per second
- [L3] **Reservation**: A phone that is yours for ten minutes
- [L4] **Queue**: 2 M people and an order among them
- [L5] **Minute**: Sold out, and the rest of the shop still open

## Reference sale
Maré, 5,000 phones at 12:00:00, 2 M people waiting, 600,000 requests in the first second, PostgreSQL 17

## Running example
Phone number 5,000, wanted by 41 people in the same millisecond
