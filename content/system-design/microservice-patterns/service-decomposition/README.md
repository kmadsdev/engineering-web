<!-- AD-07.47 | plan | M -->
# Service Decomposition
`AD-07.47` [System Design](../../README.md) › Service Boundaries › Microservice Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A cut is good if most changes stay on one side of it. The page starts with one table that two candidate services both want to write and ends with a scored list of cuts, of which a sensible team makes one per quarter.

**Needs**: [Bounded Contexts](../../domain-driven-design/bounded-contexts/README.md), [Microservices](../../distributed-styles/microservices/README.md). **Leads to**: [Database per Service](../database-per-service/README.md), [Distributed Monolith](../distributed-monolith/README.md), [Strangler Fig](../../system-evolution/strangler-fig/README.md), [Functional Partitioning](../../scaling-techniques/functional-partitioning/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Evidence -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Evidence</h3></td>
    <td><code>EV-01</code></td><td>Change Coupling</td><td>What 1,900 commits say about every candidate line</td></tr>
    <tr><td><code>EV-02</code></td><td>Call & Join Coupling</td><td>Counting the traffic a cut would put on the network</td></tr>
    <tr><td><code>EV-03</code></td><td>Indivisible Invariants</td><td>Stock and order, and the limit that spans both</td></tr>
    <!-- Decomposition Strategies -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Decomposition Strategies</h3></td>
    <td><code>DS-04</code></td><td>Business Capability</td><td>What the company does, not how the code is built</td></tr>
    <tr><td><code>DS-05</code></td><td>Volatility</td><td>The part released daily and the part released yearly</td></tr>
    <tr><td><code>DS-06</code></td><td>Load, Risk & Compliance</td><td>Images, payments and personal data as reasons of their own</td></tr>
    <tr><td><code>DS-07</code></td><td>Decomposition Antipatterns</td><td>By noun, by layer, by table</td></tr>
    <!-- Evaluation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Evaluation</h3></td>
    <td><code>EA-08</code></td><td>Scenario Replay</td><td>Replaying real features over a candidate</td></tr>
    <tr><td><code>EA-09</code></td><td>Shared Table Split</td><td>Who owns <code>orders</code>, and how one table becomes three truths</td></tr>
    <tr><td><code>EA-10</code></td><td>Candidate Scoring</td><td>Value, difficulty, and the first one to take out</td></tr>
    <!-- Granularity & Sequence -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Granularity & Sequence</h3></td>
    <td><code>GS-11</code></td><td>Nanoservices</td><td>The service that can't answer anything alone</td></tr>
    <tr><td><code>GS-12</code></td><td>Incremental Extraction</td><td>Why the first cut teaches how to do the others</td></tr>
    <tr><td><code>GS-13</code></td><td>Service Consolidation</td><td>Putting two services together without shame</td></tr>
    <tr><td><code>GS-14</code></td><td>Entity Services</td><td>How CustomerService, OrderService and ProductService made every feature touch all three</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>Measure change coupling from a git log</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Table**: Two writers, one of whom must stop
- [L1] **Rule**: An invariant that a cut would tear apart
- [L2] **Seam**: A place where few calls and few changes cross
- [L3] **Candidate**: Code, data and team that can leave together
- [L4] **Order of work**: Which cut comes first
- [L5] **Company**: Services that fit teams of today, and those of next year

## Reference shop
Maré's 220,000 lines, 1,900 commits in 12 months, 86 tables, 6 candidate services

## Running example
The table `orders`, wanted by Checkout, Shipping and Returns, and the cut that gives each its part
