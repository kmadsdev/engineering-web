<!-- AD-07.56 | plan | M -->
# Orchestration vs Choreography
`AD-07.56` [System Design](../../README.md) › Service Boundaries › Event Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A process with seven steps is either written down in one place or spread over seven. The page starts with one question from a customer, "where is my order", and ends with companies that dance inside a team and conduct between teams, or the other way round.

**Needs**: [Event-Driven Architecture](../../distributed-styles/event-driven-architecture/README.md). **Leads to**: [Sagas](../../../distributed-systems/transaction-protocols/sagas/README.md), [Durable Execution (Temporal, Step Functions)](../../../apis-backend/correctness-patterns/durable-execution/README.md), [Correlation IDs](../../../reliability-performance/monitoring-practice/correlation-ids/README.md), [Mediator](../../../low-level-design/behavioral-patterns/mediator/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Control Flow -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Control Flow</h3></td>
    <td><code>CF-01</code></td><td>Choreographed Order Process</td><td>Each service reacts, none knows the whole</td></tr>
    <tr><td><code>CF-02</code></td><td>Orchestrated Order Process</td><td>One place that calls, waits and remembers</td></tr>
    <tr><td><code>CF-03</code></td><td>Message Count & Coupling</td><td>Messages counted and knowledge located</td></tr>
    <!-- Visibility -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Visibility</h3></td>
    <td><code>VI-04</code></td><td>Process State Lookup</td><td>A row in a table, or a search through five logs</td></tr>
    <tr><td><code>VI-05</code></td><td>Missing-Step Detection</td><td>Who notices an absence</td></tr>
    <tr><td><code>VI-06</code></td><td>Stuck Order Tooling</td><td>Tools for the 0.2 % that need a person</td></tr>
    <!-- Change -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Change</h3></td>
    <td><code>CH-07</code></td><td>Process Step Insertion</td><td>Adding a fraud check, counted in lines, teams and deploys per design</td></tr>
    <tr><td><code>CH-08</code></td><td>In-Flight Process Versions</td><td>90,000 orders that started under the old rules</td></tr>
    <tr><td><code>CH-09</code></td><td>Branches & Parallel Steps</td><td>Branches, loops and parallel steps</td></tr>
    <!-- Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-10</code></td><td>God Orchestrator</td><td>When services become empty tables again</td></tr>
    <tr><td><code>LI-11</code></td><td>Orchestrator Outage</td><td>What stops and what doesn't</td></tr>
    <tr><td><code>LI-12</code></td><td>Hybrid by Bounded Context</td><td>Danced between contexts, conducted inside one</td></tr>
    <tr><td><code>LI-13</code></td><td>Refund Event Loop</td><td>How two reactions refunded the same order 41 times</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Step**: Pack the parcel
- [L1] **Decision**: What comes next, and who knows it
- [L2] **Order**: A position in a process
- [L3] **Timer**: "If nothing happens in 48 hours"
- [L4] **Process**: A drawing, or an emergent habit
- [L5] **Company**: Teams that wait for a central team, or for nobody

## Reference shop
Maré's order process, 7 steps, 5 services, 1 M orders per day, 0.2 % need a person

## Running example
Order 8 412 907, stuck between payment and packing since Tuesday, found once in a dance and once with a conductor
