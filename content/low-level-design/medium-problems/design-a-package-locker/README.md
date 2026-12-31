<!-- HP-05.131 | plan | S -->
# Design a Package Locker
`HP-05.131` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A locker is a small warehouse without staff, so every mistake waits for a customer. The page goes from one latch to 20,000 stations that must work without a network.

**Needs**: [Design a Parking Lot](../../easy-problems/design-a-parking-lot/README.md). **Leads to**: [Object Pool](../../creational-patterns/object-pool/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Box Allocation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Box Allocation</h3></td>
    <td><code>BA-01</code></td><td>Size Upgrade Policy</td><td>When to give away the last one, computed</td></tr>
    <tr><td><code>BA-02</code></td><td>Advance Reservation</td><td>Promising a box a day before the parcel arrives</td></tr>
    <tr><td><code>BA-03</code></td><td>Door Failure</td><td>Software says open, the customer says no</td></tr>
    <!-- Access Codes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Access Codes</h3></td>
    <td><code>AC-04</code></td><td>Code Guessing Probability</td><td>Six digits with 5 attempts and 60 boxes</td></tr>
    <tr><td><code>AC-05</code></td><td>Single-Use Codes</td><td>A code that works exactly once</td></tr>
    <tr><td><code>AC-06</code></td><td>Offline Code Verification</td><td>How a station checks a code by itself</td></tr>
    <!-- Delivery Lifecycle -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Delivery Lifecycle</h3></td>
    <td><code>DL-07</code></td><td>Pickup Expiry</td><td>Reminders, return and the box that is free again</td></tr>
    <tr><td><code>DL-08</code></td><td>Empty Compartment Detection</td><td>What the sensor knows and what it can't</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-09</code></td><td>Package Locker in Java & Python</td><td>Choosing boxes, codes and expiry with a clock you control</td></tr>
    <tr><td><code>IM-10</code></td><td>Peak Season Simulation</td><td>Refused parcels under two rules for large boxes</td></tr>
    <!-- Capacity Planning -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Capacity Planning</h3></td>
    <td><code>CP-11</code></td><td>Box Size Mix</td><td>Choosing 30, 20 and 10 from a year of parcels</td></tr>
    <tr><td><code>CP-12</code></td><td>Station Overflow</td><td>Sending parcels to the station next door</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Latch**: One pulse opens, one sensor tells
- [L1] **Box**: A size, a door and a content
- [L2] **Delivery**: A parcel, a code and a last day
- [L3] **Station**: 60 boxes and one screen
- [L4] **Network**: 20,000 stations and couriers with full vans

## Reference station
60 boxes, 30 small, 20 medium, 10 large, 6-digit codes, 3 days to collect

## Running example
A small parcel arrives when only large boxes are free, one hour before a large one
