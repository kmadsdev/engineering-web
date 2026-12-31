<!-- HP-05.121 | plan | S -->
# Design a Car Rental System
`HP-05.121` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Customers book a kind of car, and the key is chosen at the counter. The page goes from one interval on one car to stations whose cars drive away to other cities.

**Needs**: [Merge Intervals](../../../data-structures-algorithms/coding-patterns/merge-intervals/README.md). **Leads to**: [Design a Hotel Management System](../design-a-hotel-management-system/README.md), [Design a Parking Lot](../../easy-problems/design-a-parking-lot/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Availability -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Availability</h3></td>
    <td><code>AV-01</code></td><td>Class-Level Availability</td><td>Is one more compact possible from Monday to Thursday</td></tr>
    <tr><td><code>AV-02</code></td><td>Late Returns</td><td>A promise in danger, and the free upgrade as a tool</td></tr>
    <tr><td><code>AV-03</code></td><td>One-Way Rentals</td><td>A car that changes stations with the rental</td></tr>
    <!-- Contract & Pricing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Contract & Pricing</h3></td>
    <td><code>CP-04</code></td><td>Reservation vs Contract</td><td>Two objects with different lives</td></tr>
    <tr><td><code>CP-05</code></td><td>24-Hour Rate Periods</td><td>Price of 3 days and 2 hours, worked through</td></tr>
    <tr><td><code>CP-06</code></td><td>Vehicle Inspections</td><td>Two inspections and what lies between them</td></tr>
    <tr><td><code>CP-07</code></td><td>Maintenance Blocks</td><td>Cars that are there and can't be rented</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-08</code></td><td>Car Rental in Java & Python</td><td>Availability, assignment and price</td></tr>
    <tr><td><code>IM-09</code></td><td>Last-Car Test</td><td>The race and the test</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-10</code></td><td>Fleet Rebalancing</td><td>Balancing 4 stations, then 400</td></tr>
    <tr><td><code>EX-11</code></td><td>Car Sharing</td><td>What changes when the counter disappears</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Interval**: From a pick-up to a return
- [L1] **Class**: 60 compacts that count as one kind
- [L2] **Booking**: A promise about a class
- [L3] **Contract**: One car, one driver, one mileage
- [L4] **Company**: Cars that end up at the wrong station

## Reference company
4 stations, 220 cars in 5 classes, rentals of 1 to 28 days

## Running example
The last compact is booked from Monday 10:00 to Thursday 10:00, and the car before it comes back late
