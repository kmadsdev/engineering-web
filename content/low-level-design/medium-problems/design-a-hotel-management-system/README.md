<!-- HP-05.123 | plan | M -->
# Design a Hotel Management System
`HP-05.123` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A hotel sells nights, not rooms, and hopes that some guests stay away. The page goes from one counter per night to chains that sell through 20 websites at once.

**Needs**: [Merge Intervals](../../../data-structures-algorithms/coding-patterns/merge-intervals/README.md), [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md). **Leads to**: [Design an Airline Management System](../design-an-airline-management-system/README.md), [Design a Car Rental System](../design-a-car-rental-system/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Room Inventory -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Room Inventory</h3></td>
    <td><code>RI-01</code></td><td>Multi-Night Booking</td><td>Taking the counters of the 30th, the 31st and the 1st, or none</td></tr>
    <tr><td><code>RI-02</code></td><td>Overbooking</td><td>Selling 126 of 120 rooms, computed from the 5 % who don't come</td></tr>
    <tr><td><code>RI-03</code></td><td>Room Assignment</td><td>Why bookings hold a type, and when to assign</td></tr>
    <tr><td><code>RI-04</code></td><td>Gap Nights</td><td>How assignment decides what can still be sold</td></tr>
    <!-- Guest Stay -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Guest Stay</h3></td>
    <td><code>GS-05</code></td><td>Occupancy & Housekeeping States</td><td>Two state machines for one room</td></tr>
    <tr><td><code>GS-06</code></td><td>Half-Open Date Intervals</td><td>Half-open intervals against the classic bug</td></tr>
    <tr><td><code>GS-07</code></td><td>Stay Extension</td><td>Extending into somebody else's booking</td></tr>
    <tr><td><code>GS-08</code></td><td>Folios & Deposits</td><td>Money that arrives in parts</td></tr>
    <tr><td><code>GS-09</code></td><td>Business Date & Night Audit</td><td>Business date against calendar date</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-10</code></td><td>Hotel Booking in Java & SQL</td><td>Counters per night, booking and check-in</td></tr>
    <tr><td><code>IM-11</code></td><td>Last-Room Test</td><td>The race on the 31st and its test</td></tr>
    <!-- Distribution -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Distribution</h3></td>
    <td><code>DI-12</code></td><td>Rate Plans</td><td>Rates by date, length and channel</td></tr>
    <tr><td><code>DI-13</code></td><td>Channel Management</td><td>One room on 20 websites: holding, confirming and correcting</td></tr>
    <tr><td><code>DI-14</code></td><td>Offline Property Operation</td><td>What stays in the house when the line is cut</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Overbooking Formula</td><td>Expected walk-aways with worked numbers</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Night**: One date, one room type, one number
- [L1] **Stay**: Nights from arrival to the day before departure
- [L2] **Room**: A door that is clean, dirty or out of order
- [L3] **Bill**: Lines that arrive during the stay
- [L4] **Hotel**: A night audit that closes the day
- [L5] **Chain**: One stock, 20 sales channels

## Reference hotel
120 rooms in 4 types, 75 % full, an average stay of 2.3 nights, 5 % that don't show up

## Running example
A guest books a double from 30 December to 2 January, and the last one goes on the 31st
