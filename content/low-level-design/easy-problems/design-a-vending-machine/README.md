<!-- HP-05.109 | plan | S -->
# Design a Vending Machine
`HP-05.109` [Low-Level Design](../../README.md) › LLD Practice Problems › Easy Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The states are easy, the change isn't. The page goes from one coin in a tube to a fleet of 10,000 machines that are mostly offline.

**Needs**: [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md), [State](../../behavioral-patterns/state/README.md). **Leads to**: [Design an ATM](../../medium-problems/design-an-atm/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Change Making -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Change Making</h3></td>
    <td><code>CM-01</code></td><td>Bounded Coin Change</td><td>65 cents from limited tubes, where greedy fails</td></tr>
    <tr><td><code>CM-02</code></td><td>Exact-Change Mode</td><td>When "exact change only" lights up</td></tr>
    <tr><td><code>CM-03</code></td><td>Vend & Refund Order</td><td>Which failure costs whom</td></tr>
    <!-- Machine States -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Machine States</h3></td>
    <td><code>MS-04</code></td><td>Sale State Machine</td><td>Every event in every state, also the cancel button</td></tr>
    <tr><td><code>MS-05</code></td><td>Drop Sensor</td><td>The drop sensor and what the state must remember</td></tr>
    <tr><td><code>MS-06</code></td><td>Power-Loss Recovery</td><td>Four numbers that have to survive</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-07</code></td><td>Vending Machine in Java & Python</td><td>A table of transitions and a search for change</td></tr>
    <tr><td><code>IM-08</code></td><td>State-Event Test Matrix</td><td>24 tests from one table</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-09</code></td><td>Card Payments</td><td>Authorize, vend, capture, and the item that didn't fall</td></tr>
    <tr><td><code>EX-10</code></td><td>Fleet Telemetry</td><td>What each of 10,000 machines reports, and what it decides alone</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Coin**: A value and a count in a tube
- [L1] **Slot**: A price, a stock and a motor
- [L2] **Sale**: Money in, item out, change back
- [L3] **Machine**: Four states and a door
- [L4] **Fleet**: 10,000 machines and one refill route

## Reference machine
40 slots with 8 items each, and tubes with 5, 10, 20, 50 cent, 1 and 2 euro coins

## Running example
A 1.35 euro chocolate is paid with 2 euros, and the 5 cent tube is empty
