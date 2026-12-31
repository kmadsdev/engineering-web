<!-- HP-05.20 | plan | S -->
# Use Case Diagrams
`HP-05.20` [Low-Level Design](../../README.md) › Object-Oriented Design › UML Diagrams

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A use case is one goal of one actor, with every way it can fail. The page goes from a single step to the scope of a product, and explains why most teams kept the text and dropped the picture.

**Leads to**: [Design an ATM](../../medium-problems/design-an-atm/README.md), [Sequence Diagrams](../sequence-diagrams/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Use Case Elements -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Use Case Elements</h3></td>
    <td><code>UC-01</code></td><td>User Goals</td><td>Why "enter PIN" is a button and not an oval</td></tr>
    <tr><td><code>UC-02</code></td><td>Time as an Actor</td><td>Who starts the nightly settlement</td></tr>
    <tr><td><code>UC-03</code></td><td>include & extend Relations</td><td>Two arrows that cost more arguments than they settle</td></tr>
    <!-- Use Case Text -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Use Case Text</h3></td>
    <td><code>US-04</code></td><td>Extension Scenarios</td><td>How "card retained" and "no cash dispensed" find requirements</td></tr>
    <tr><td><code>US-05</code></td><td>Acceptance Test Derivation</td><td>One acceptance test per way to fail</td></tr>
    <tr><td><code>US-06</code></td><td>Abuse Cases</td><td>The same form for a thief with a skimmer</td></tr>
    <!-- Requirements Formats -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Requirements Formats</h3></td>
    <td><code>RE-07</code></td><td>User Stories, Use Cases & Jobs to Be Done</td><td>What each one records and what it forgets</td></tr>
    <tr><td><code>RE-08</code></td><td>Decline of Use Case Diagrams</td><td>Why Cockburn kept the text and what projects did with the picture</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Step**: One sentence with an actor and an action
- [L1] **Extension**: What happens when step 4 fails
- [L2] **Goal**: One reason to walk up to the machine
- [L3] **Boundary**: What the system does and what it leaves to others
- [L4] **Product**: The list of goals that a release promises

## Reference system
A cash machine with 3 actors and 5 goals

## Running example
Withdraw cash, with 7 steps and the 6 ways it can go wrong
