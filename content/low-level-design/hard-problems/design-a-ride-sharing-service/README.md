<!-- HP-05.135 | plan | M -->
# Design a Ride-Sharing Service (Uber)
`HP-05.135` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Inside one codebase, a ride is an offer, a claim and a long state machine with money at the end. The page goes from one conditional write on a driver to a city on New Year's Eve.

**Needs**: [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md), [Compare-and-Swap (CAS)](../../synchronization-primitives/compare-and-swap/README.md). **Leads to**: [Design a Food Delivery Service (Swiggy)](../design-a-food-delivery-service/README.md), [Strategy](../../behavioral-patterns/strategy/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Matching -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Matching</h3></td>
    <td><code>MA-01</code></td><td>Driver Claim</td><td>Two trips, one driver and the conditional update that decides</td></tr>
    <tr><td><code>MA-02</code></td><td>Offer Timeout</td><td>What happens to an acceptance after 12.1 s</td></tr>
    <tr><td><code>MA-03</code></td><td>Candidate Search</td><td>A grid of cells in memory for 3,000 drivers</td></tr>
    <tr><td><code>MA-04</code></td><td>Batch Matching</td><td>Why waiting 2 s gives a better pairing than the nearest car</td></tr>
    <tr><td><code>MA-05</code></td><td>Stale Positions</td><td>A driver who was here 40 s ago</td></tr>
    <!-- Trip Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Trip Model</h3></td>
    <td><code>TM-06</code></td><td>Trip State Machine</td><td>Requested to paid, with every cancellation on the way</td></tr>
    <tr><td><code>TM-07</code></td><td>Driver and Vehicle</td><td>Who is assigned when one person has two cars</td></tr>
    <tr><td><code>TM-08</code></td><td>Pickup Verification</td><td>Making sure the right person is in the right car</td></tr>
    <tr><td><code>TM-09</code></td><td>Destination Change</td><td>A trip that is edited while it runs</td></tr>
    <!-- Pricing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Pricing</h3></td>
    <td><code>PR-10</code></td><td>Upfront Price</td><td>A promise made from an estimate</td></tr>
    <tr><td><code>PR-11</code></td><td>Fare Components</td><td>Base, distance, time and minimum, worked through in cents</td></tr>
    <tr><td><code>PR-12</code></td><td>Surge Multiplier</td><td>A number that must stay with the request</td></tr>
    <tr><td><code>PR-13</code></td><td>Cancellation Fee</td><td>Who pays after 3 minutes and why the clock matters</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-14</code></td><td>Ride Matching Implementation</td><td>Matching, trip and fare in Java and Python</td></tr>
    <tr><td><code>IM-15</code></td><td>Simulated City</td><td>900 requests in 6 minutes against two matching rules, with waiting times</td></tr>
    <tr><td><code>IM-16</code></td><td>Double-Assignment Test</td><td>8 threads that all want driver 77</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-17</code></td><td>Shared Rides</td><td>Two passengers, one route and a detour limit</td></tr>
    <tr><td><code>EX-18</code></td><td>Scheduled Rides</td><td>A promise for tomorrow at six</td></tr>
    <!-- Growth -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Growth</h3></td>
    <td><code>GR-19</code></td><td>Position Write Load</td><td>750 writes per second, and which of them need a disk</td></tr>
    <tr><td><code>GR-20</code></td><td>City Partitioning</td><td>Why trips rarely cross the border, and where AD-07 takes over</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-21</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-22</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Position**: Latitude, longitude, time and accuracy
- [L1] **Driver**: Offline, free, offered, on the way, busy
- [L2] **Offer**: A promise that ends after 12 s
- [L3] **Trip**: Nine states and two people who can cancel
- [L4] **Fare**: Meters, seconds and a price fixed in advance
- [L5] **City**: More requests than drivers

## Reference city
3,000 drivers, 150 requests per minute at peak, a position every 4 s, one database

## Running example
Ana requests a ride, driver 77 is offered two trips in the same second, and the destination changes on the way
