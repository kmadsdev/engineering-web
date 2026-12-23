<!-- AD-07.53 | plan | M -->
# CQRS
`AD-07.53` [System Design](../../README.md) › Service Boundaries › Event Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A table that is perfect for placing an order is bad at showing 20 of them with names, pictures and status. The page starts with one row that two jobs fight over and ends with four read models, a delay of 300 ms, and a way to rebuild each from zero.

**Needs**: [Access Patterns & Read/Write Ratio](../../requirements/access-patterns-read-write-ratio/README.md). **Leads to**: [Event Sourcing](../event-sourcing/README.md), [Views & Materialized Views](../../../data-storage/sql/views-materialized-views/README.md), [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Read-Your-Writes](../../../distributed-systems/consistency-models/read-your-writes/README.md), [Consumer Lag](../../../distributed-systems/delivery-guarantees/consumer-lag/README.md), [Command-Query Separation](../../../low-level-design/coupling-cohesion/command-query-separation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Read/Write Conflict -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Read/Write Conflict</h3></td>
    <td><code>RW-01</code></td><td>Multi-Join List Query</td><td>When a write model and a read model really fight</td></tr>
    <tr><td><code>RW-02</code></td><td>Normalized Writes vs Denormalized Reads</td><td>The two shapes side by side</td></tr>
    <tr><td><code>RW-03</code></td><td>Cheaper Alternatives</td><td>Index, view, replica, cache, before a second model</td></tr>
    <!-- Degrees of Separation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Degrees of Separation</h3></td>
    <td><code>DS-04</code></td><td>Separate Code Models</td><td>Splitting code without splitting data</td></tr>
    <tr><td><code>DS-05</code></td><td>Read Table in the Same Transaction</td><td>A view updated in the same transaction</td></tr>
    <tr><td><code>DS-06</code></td><td>Separate Read Store</td><td>A search index or a document per customer</td></tr>
    <!-- Projections -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Projections</h3></td>
    <td><code>PR-07</code></td><td>Projection & Checkpoint</td><td>The projection, its position, and running it twice</td></tr>
    <tr><td><code>PR-08</code></td><td>Read-Your-Writes Workarounds</td><td>Four ways to hide 300 ms</td></tr>
    <tr><td><code>PR-09</code></td><td>Out-of-Order Updates</td><td>What the view does with "shipped" before "paid"</td></tr>
    <tr><td><code>PR-10</code></td><td>Read Model Rebuild</td><td>Rebuilding 1.3 B rows beside the living one</td></tr>
    <tr><td><code>PR-11</code></td><td>Read Model Verification</td><td>Comparing the view with its source every night</td></tr>
    <!-- Costs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Costs</h3></td>
    <td><code>CO-12</code></td><td>Read Model Maintenance</td><td>Code, lag alarm and storage per view</td></tr>
    <tr><td><code>CO-13</code></td><td>CQRS vs Event Sourcing</td><td>Two ideas that are often sold together</td></tr>
    <tr><td><code>CO-14</code></td><td>Decisions on Stale Reads</td><td>How stock was sold twice from data 2 s old</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: Written by a rule, read by a screen
- [L1] **Query**: Nine joins to draw twenty lines
- [L2] **Projection**: A function from changes to a view
- [L3] **Lag**: 300 ms on Monday, 40 minutes on Black Friday
- [L4] **Rebuild**: The view thrown away and made again
- [L5] **System**: Four views, one truth

## Reference shop
Maré's orders, 46 writes/s, 2,600 list views/s, 9 joins in the old query, lag target 1 s

## Running example
The list "my orders", from a query with 9 joins to one row per customer that is 300 ms late
