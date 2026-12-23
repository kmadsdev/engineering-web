<!-- AD-07.29 | plan | M -->
# Event-Driven Architecture
`AD-07.29` [System Design](../../README.md) › Architecture Styles › Distributed Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A command has one receiver and an answer, a fact has any number of readers and none. The page starts with one message, OrderPlaced in 240 bytes, and ends with a company where adding a sixth reader needs no meeting, and finding out who reads what needs three.

**Needs**: [Synchronous vs Asynchronous Communication](../../core-trade-offs/synchronous-vs-asynchronous-communication/README.md), [Publish/Subscribe](../../../distributed-systems/messaging-models/publish-subscribe/README.md). **Leads to**: [Event Notification vs State Transfer](../../event-patterns/event-notification-vs-state-transfer/README.md), [Orchestration vs Choreography](../../event-patterns/orchestration-vs-choreography/README.md), [Domain Events](../../domain-driven-design/domain-events/README.md), [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md), [Event Contracts (AsyncAPI, CloudEvents)](../../../apis-backend/contract-design/event-contracts/README.md), [Pipes & Filters](../../single-deployment-styles/pipes-filters/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Events -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Events</h3></td>
    <td><code>EV-01</code></td><td>Event Structure</td><td>Fields, keys and the past tense</td></tr>
    <tr><td><code>EV-02</code></td><td>Command, Event & Query</td><td>Who knows whom in each</td></tr>
    <tr><td><code>EV-03</code></td><td>Dependency Inversion between Services</td><td>Why the source doesn't know its sixth reader</td></tr>
    <!-- Gains -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Gains</h3></td>
    <td><code>GA-04</code></td><td>Consumer Extensibility</td><td>Adding fraud checks without touching checkout</td></tr>
    <tr><td><code>GA-05</code></td><td>Temporal Decoupling</td><td>A buffer in time between two teams</td></tr>
    <!-- Costs -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Costs</h3></td>
    <td><code>CO-06</code></td><td>Implicit Workflow</td><td>A process that exists only at run time</td></tr>
    <tr><td><code>CO-07</code></td><td>Eventual Consistency in the UI</td><td>Living with a delay between the write and the read</td></tr>
    <tr><td><code>CO-08</code></td><td>Duplicates, Delays & Reordering</td><td>What every reader must survive, and which page explains each guarantee</td></tr>
    <tr><td><code>CO-09</code></td><td>Lost Events</td><td>The gap that needs an outbox</td></tr>
    <!-- Governance -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Governance</h3></td>
    <td><code>GO-10</code></td><td>Event Ownership & Contracts</td><td>Contracts, versions and the field that five teams parse</td></tr>
    <tr><td><code>GO-11</code></td><td>Consumer Map</td><td>Finding readers by looking, not by asking</td></tr>
    <tr><td><code>GO-12</code></td><td>Event Loops</td><td>When A reacts to B and B reacts to A</td></tr>
    <tr><td><code>GO-13</code></td><td>Passive-Aggressive Commands</td><td>The event that has exactly one intended reader</td></tr>
    <tr><td><code>GO-14</code></td><td>Silent Consumer Failure</td><td>How a stopped consumer was noticed by customers after nine days</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Fact**: OrderPlaced, 240 bytes, can't be refused
- [L1] **Reader**: Its own speed, its own copy, its own mistakes
- [L2] **Broker**: The place that holds what isn't read yet
- [L3] **Flow**: Seven reactions that nobody wrote down as a whole
- [L4] **Map**: Who publishes, who reads, who may change it
- [L5] **Company**: Teams that add features without asking the source

## Reference shop
Maré, 46 OrderPlaced/s at peak, 5 readers in 4 teams, one broker

## Running example
The event OrderPlaced for order 8 412 907, through five readers, one of which is 40 minutes late
