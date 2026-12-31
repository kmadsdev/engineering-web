<!-- HP-05.141 | plan | M -->
# Design a Food Delivery Service (Swiggy)
`HP-05.141` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An order lives in three places at once, the app, the kitchen and the rider's phone. The page goes from one menu line to a rainy Friday with twice the orders and half the riders.

**Needs**: [Design a Ride-Sharing Service (Uber)](../design-a-ride-sharing-service/README.md), [Design a Restaurant Management System](../../medium-problems/design-a-restaurant-management-system/README.md). **Leads to**: [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md), [Sagas](../../../distributed-systems/transaction-protocols/sagas/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Order Life Cycle -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Order Life Cycle</h3></td>
    <td><code>OL-01</code></td><td>Three-Party State Machine</td><td>Customer, kitchen and rider, each with their own events</td></tr>
    <tr><td><code>OL-02</code></td><td>Restaurant Acceptance Timeout</td><td>What happens after 3 minutes of silence</td></tr>
    <tr><td><code>OL-03</code></td><td>Cancellation Matrix</td><td>Who pays, by minute and by state</td></tr>
    <tr><td><code>OL-04</code></td><td>Sold-Out Items</td><td>A line that disappears between payment and kitchen</td></tr>
    <!-- Rider Dispatch -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Rider Dispatch</h3></td>
    <td><code>RI-05</code></td><td>Dispatch Timing</td><td>Calling the rider 12 minutes after the kitchen starts</td></tr>
    <tr><td><code>RI-06</code></td><td>Order Batching</td><td>Two bags on one trip, and the detour the first customer pays</td></tr>
    <tr><td><code>RI-07</code></td><td>Rider Claim</td><td>One rider, two offers and one conditional update</td></tr>
    <tr><td><code>RI-08</code></td><td>Reassignment</td><td>A rider with a flat tyre and food in the bag</td></tr>
    <!-- Time Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Time Estimates</h3></td>
    <td><code>TE-09</code></td><td>Promise Composition</td><td>Kitchen, ride, waiting and door, added up for 35 minutes</td></tr>
    <tr><td><code>TE-10</code></td><td>Preparation Time Estimates</td><td>Learning that Spice Hut's 18 minutes are 24 on Fridays</td></tr>
    <!-- Money -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Money</h3></td>
    <td><code>MO-11</code></td><td>Three-Way Settlement</td><td>One payment split into restaurant, rider and platform, in cents</td></tr>
    <tr><td><code>MO-12</code></td><td>Partial Refunds</td><td>The missing drink</td></tr>
    <tr><td><code>MO-13</code></td><td>Menu Price Snapshot</td><td>Prices that change while the food is cooking</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-14</code></td><td>Food Delivery Implementation</td><td>Orders, dispatch and settlement in Java and Python</td></tr>
    <tr><td><code>IM-15</code></td><td>Simulated Friday Evening</td><td>400 orders under two dispatch rules, with minutes late</td></tr>
    <!-- Overload -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Overload</h3></td>
    <td><code>OV-16</code></td><td>Demand Shaping</td><td>Longer promises, smaller radius, closed restaurants</td></tr>
    <tr><td><code>OV-17</code></td><td>Restaurant Tablet Offline</td><td>Orders that nobody has seen</td></tr>
    <tr><td><code>OV-18</code></td><td>Scale-Out Boundary</td><td>What leaves the codebase at 100 districts</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-19</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-20</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Menu line**: A price and "sold out" at any moment
- [L1] **Order**: Agreed with a customer
- [L2] **Preparation**: A time that the kitchen guesses
- [L3] **Rider**: One bag, maybe two orders
- [L4] **District**: 400 orders and 160 riders
- [L5] **Rainy Friday**: Demand up, supply down

## Reference district
120 restaurants, 160 riders, 400 orders per hour at peak, 35 minutes promised

## Running example
A biryani of 18 minutes from Spice Hut, a rider 6 minutes away, and a customer who cancels in minute 9
