<!-- HP-05.58 | plan | S -->
# Mediator
`HP-05.58` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Objects that all talk to each other become impossible to change, so one object takes over the talking. The page goes from the count of links to the control tower that everything now waits for.

**Needs**: [Observer](../observer/README.md). **Leads to**: [Facade](../../structural-patterns/facade/README.md), [Actor Model](../../execution-models/actor-model/README.md), [Sagas](../../../distributed-systems/transaction-protocols/sagas/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Object Mesh -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Object Mesh</h3></td>
    <td><code>OM-01</code></td><td>Link Count</td><td>45 possible pairs among 10 controls against 10 spokes to a hub</td></tr>
    <tr><td><code>OM-02</code></td><td>Update Order</td><td>Why "one way" clears the date before the price updates</td></tr>
    <!-- Central Coordinator -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Central Coordinator</h3></td>
    <td><code>CC-03</code></td><td>Event Reporting</td><td>What an event says and what it mustn't decide</td></tr>
    <tr><td><code>CC-04</code></td><td>Interaction Rules</td><td>How a reader finds why the button is gray</td></tr>
    <tr><td><code>CC-05</code></td><td>Mediator Bloat</td><td>How a hub grows to 3,000 lines</td></tr>
    <!-- Related Coordination Styles -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Related Coordination Styles</h3></td>
    <td><code>RC-06</code></td><td>Mediator vs Event Bus</td><td>Two hubs with opposite amounts of knowledge</td></tr>
    <tr><td><code>RC-07</code></td><td>Air Traffic Control</td><td>What the textbook image gets right about safety and load</td></tr>
    <tr><td><code>RC-08</code></td><td>MediatR</td><td>When the name covers a dispatcher and a detour</td></tr>
    <tr><td><code>RC-09</code></td><td>Orchestration vs Choreography</td><td>The same choice between services</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Link**: One control that knows another one
- [L1] **Mesh**: 45 possible pairs among 10 controls
- [L2] **Hub**: Ten links and one object with all the rules
- [L3] **Bus**: A hub that knows nothing but addresses
- [L4] **Organization**: A central team that everything waits for

## Reference dialog
A flight search form with 10 controls that enable, fill and clear each other

## Running example
The user picks "one way", and four other controls must react in the right order
