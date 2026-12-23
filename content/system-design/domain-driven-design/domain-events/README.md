<!-- AD-07.44 | plan | S -->
# Domain Events
`AD-07.44` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

"Order was paid" is something a shopkeeper says, "row updated" isn't. The page starts with one object added to a list in memory and ends at the border where an internal fact becomes a public contract.

**Needs**: [Aggregates](../aggregates/README.md). **Leads to**: [Event-Driven Architecture](../../distributed-styles/event-driven-architecture/README.md), [Event Sourcing](../../event-patterns/event-sourcing/README.md), [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md), [Observer](../../../low-level-design/behavioral-patterns/observer/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Event Design -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Event Design</h3></td>
    <td><code>ED-01</code></td><td>Past-Tense Naming</td><td>Why OrderPaid says more than OrderUpdated</td></tr>
    <tr><td><code>ED-02</code></td><td>Event Payload</td><td>IDs, amounts, time, and the reason</td></tr>
    <tr><td><code>ED-03</code></td><td>Event Granularity</td><td>AddressCorrected and CustomerMoved are two different facts</td></tr>
    <!-- Dispatch -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Dispatch</h3></td>
    <td><code>DI-04</code></td><td>Recording Events in the Aggregate</td><td>The list in the aggregate</td></tr>
    <tr><td><code>DI-05</code></td><td>Dispatch before or after Commit</td><td>Same transaction, or a reaction that can fail alone</td></tr>
    <!-- Publication -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Publication</h3></td>
    <td><code>PU-06</code></td><td>Domain vs Integration Events</td><td>Translating a domain event into an integration event</td></tr>
    <tr><td><code>PU-07</code></td><td>Leaked Internal Event</td><td>How an internal event had a reader nobody knew</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Object**: A fact held in memory until the commit
- [L1] **Commit**: Before it or after it, the choice with consequences
- [L2] **Handler**: Another aggregate that reacts
- [L3] **Border**: Inside my model, outside for everyone
- [L4] **History**: What the business did, in its own words

## Reference shop
Maré's Order aggregate, 7 events, 3 handlers in the same process

## Running example
OrderPaid for order 8 412 907, from a line in a method to three handlers, one of which fails
