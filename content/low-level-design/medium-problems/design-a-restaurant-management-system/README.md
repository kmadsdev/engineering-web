<!-- HP-05.127 | plan | S -->
# Design a Restaurant Management System
`HP-05.127` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A restaurant is a workshop with a deadline per table. The page goes from one order line to a Saturday night on which the kitchen decides what the door may accept.

**Needs**: [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md). **Leads to**: [Design a Food Delivery Service (Swiggy)](../../hard-problems/design-a-food-delivery-service/README.md), [Design a Meeting Scheduler](../design-a-meeting-scheduler/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Kitchen Scheduling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Kitchen Scheduling</h3></td>
    <td><code>KS-01</code></td><td>Backward Scheduling</td><td>Why the salad starts 10 minutes after the steak</td></tr>
    <tr><td><code>KS-02</code></td><td>Station Capacity</td><td>When stations can't start on time</td></tr>
    <tr><td><code>KS-03</code></td><td>Table Combination</td><td>Joining tables without blocking the evening</td></tr>
    <!-- Order Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Order Model</h3></td>
    <td><code>OM-04</code></td><td>Order Line States</td><td>Lines that move on their own within a table</td></tr>
    <tr><td><code>OM-05</code></td><td>Item Modifiers</td><td>Changes, their price and where they are printed</td></tr>
    <tr><td><code>OM-06</code></td><td>Limited Portions</td><td>Counting down across four waiters</td></tr>
    <tr><td><code>OM-07</code></td><td>Bill Splitting</td><td>Shared starters, cents and the tip</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-08</code></td><td>Restaurant in Java & Python</td><td>Firing times, tables and bills</td></tr>
    <tr><td><code>IM-09</code></td><td>Service Simulation</td><td>Waiting time per table with and without holding back</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-10</code></td><td>Offline Operation</td><td>What waiters' tablets do alone</td></tr>
    <tr><td><code>EX-11</code></td><td>Delivery Orders</td><td>A kitchen with two kinds of customers</td></tr>
    <tr><td><code>EX-12</code></td><td>Chain-Wide Menus</td><td>What a chain may change and what a house may</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Order line**: One dish with wishes
- [L1] **Station**: Grill, cold, soup, dessert
- [L2] **Ticket**: One course for one table
- [L3] **Table**: Guests, courses and a bill
- [L4] **Evening**: Turns, reservations and walk-ins

## Reference restaurant
18 tables, 64 seats, 4 kitchen stations, 45 dishes, stays of 90 minutes

## Running example
Table 7 orders a steak of 14 minutes, a salad of 4 and a soup of 6
