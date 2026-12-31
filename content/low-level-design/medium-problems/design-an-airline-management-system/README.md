<!-- HP-05.125 | plan | M -->
# Design an Airline Management System
`HP-05.125` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A booking outlives the plan it was made for. The page goes from one seat on one flight on one day to a storm that cancels 80 flights.

**Needs**: [Association](../../class-relationships/association/README.md), [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md). **Leads to**: [Design a Hotel Management System](../design-a-hotel-management-system/README.md), [Design a Ticket Booking System (Movies, Concerts)](../../hard-problems/design-a-ticket-booking-system/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Disruption Handling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Disruption Handling</h3></td>
    <td><code>DH-01</code></td><td>Itinerary Booking</td><td>Selling an itinerary over two flights</td></tr>
    <tr><td><code>DH-02</code></td><td>Aircraft Swap</td><td>180 seats sold, 168 on the replacement</td></tr>
    <tr><td><code>DH-03</code></td><td>Delay Propagation</td><td>How a delay travels along the aircraft's day</td></tr>
    <tr><td><code>DH-04</code></td><td>Passenger Reaccommodation</td><td>Order, seats and connections for 1,400 people after a cancellation</td></tr>
    <!-- Flight Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Flight Model</h3></td>
    <td><code>FM-05</code></td><td>Flight Number, Schedule, Flight & Leg</td><td>Four things that all get called "flight"</td></tr>
    <tr><td><code>FM-06</code></td><td>Passenger Name Record (PNR)</td><td>What a booking reference holds, and how it splits</td></tr>
    <tr><td><code>FM-07</code></td><td>Fare Classes vs Seats</td><td>Buckets of prices over the same 180 chairs</td></tr>
    <tr><td><code>FM-08</code></td><td>Local Arrival Times</td><td>Times in two zones and one database</td></tr>
    <!-- Operating Rules -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operating Rules</h3></td>
    <td><code>OR-09</code></td><td>Minimum Connection Time</td><td>Minimum connection times as data</td></tr>
    <tr><td><code>OR-10</code></td><td>Crew Duty Limits</td><td>Assignments that expire during a delay</td></tr>
    <tr><td><code>OR-11</code></td><td>Denied Boarding</td><td>Who stays behind, and the order of asking</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-12</code></td><td>Airline Model in Java & Python</td><td>Itineraries, seat maps and a delay that spreads</td></tr>
    <tr><td><code>IM-13</code></td><td>Seat & Connection Tests</td><td>Two buyers for 14C, a smaller plane, a missed connection</td></tr>
    <!-- Network Scale -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Network Scale</h3></td>
    <td><code>NS-14</code></td><td>Operations Control Center</td><td>What an operations center computes again every minute</td></tr>
    <tr><td><code>NS-15</code></td><td>Southwest Airlines Meltdown 2022</td><td>How crew software fell behind reality over the holidays</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Seat**: 14C on one flight on one date
- [L1] **Leg**: One take-off and one landing
- [L2] **Itinerary**: Legs that only make sense together
- [L3] **Aircraft**: A chain of legs through the day
- [L4] **Crew**: Hours that the law limits
- [L5] **Network**: One late plane and five late flights

## Reference airline
60 flights per day, 25 aircraft, 180 seats each, bookings with 1 to 4 legs

## Running example
Lisbon to Oslo through Munich, and the first leg is 70 minutes late with a connection of 50
