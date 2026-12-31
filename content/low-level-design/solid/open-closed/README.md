<!-- HP-05.26 | plan | S -->
# Open/Closed
`HP-05.26` [Low-Level Design](../../README.md) › Design Principles › SOLID

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A module is closed when others can rely on it and open when they can still add to it. The page goes from a switch that every feature edits to kernels and editors that run code written after them.

**Needs**: [Interfaces](../../building-blocks/interfaces/README.md), [Polymorphism](../../four-pillars/polymorphism/README.md). **Leads to**: [Strategy](../../behavioral-patterns/strategy/README.md), [Factory Method](../../creational-patterns/factory-method/README.md), [Design a Rules Engine](../../hard-problems/design-a-rules-engine/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Extension Points -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Extension Points</h3></td>
    <td><code>EP-01</code></td><td>Repeated Switch Statements</td><td>How to find all seven places a new payment method touches</td></tr>
    <tr><td><code>EP-02</code></td><td>Meyer vs Martin</td><td>The rule once meant inheriting, now it means interfaces</td></tr>
    <tr><td><code>EP-03</code></td><td>Handler Registry</td><td>How the fourth method arrives without a changed line</td></tr>
    <!-- Axis of Change -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Axis of Change</h3></td>
    <td><code>AC-04</code></td><td>Protected Variation</td><td>Why open for payment methods is closed for currencies</td></tr>
    <tr><td><code>AC-05</code></td><td>Speculative Generality</td><td>Wait for the second change before adding the seam</td></tr>
    <tr><td><code>AC-06</code></td><td>Exhaustive Switches</td><td>When editing 7 exhaustive switches is safer than a plugin</td></tr>
    <!-- Plugin Systems -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Plugin Systems</h3></td>
    <td><code>PS-07</code></td><td>Plugin Isolation</td><td>Crashes, start-up time and permissions in the host</td></tr>
    <tr><td><code>PS-08</code></td><td>Extension Point Lock-In</td><td>The price of extension points in browsers and WordPress</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Case label**: One more branch in 7 places
- [L1] **Table entry**: A row that adds behavior
- [L2] **Extension point**: An interface with a registration
- [L3] **Plugin**: Code that is loaded into a program you can't change
- [L4] **Ecosystem**: 10,000 extensions and one host

## Reference module
Checkout with 3 payment methods, about to get the fourth and the fifth

## Running example
Adding instant bank transfer, first by editing 7 switches, then by adding one file
