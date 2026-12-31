<!-- HP-05.63 | plan | S -->
# Repository
`HP-05.63` [Low-Level Design](../../README.md) › Design Patterns › Application Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A repository looks like a collection and hides a database. The page goes from one row turned into one object to a codebase where 200 finder methods hide every slow query.

**Needs**: [Dependency Inversion](../../solid/dependency-inversion/README.md). **Leads to**: [Unit of Work](../unit-of-work/README.md), [Specification](../specification/README.md), [Aggregates](../../../system-design/domain-driven-design/aggregates/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Collection Interface -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Collection Interface</h3></td>
    <td><code>CI-01</code></td><td>Collection Semantics</td><td>Why it has no save and no update</td></tr>
    <tr><td><code>CI-02</code></td><td>Repository per Aggregate</td><td>Why OrderLineRepository is a mistake</td></tr>
    <tr><td><code>CI-03</code></td><td>Identity Map</td><td>What identity means inside one unit of work</td></tr>
    <!-- Repository Leaks -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Repository Leaks</h3></td>
    <td><code>RL-04</code></td><td>In-Memory Filtering</td><td>How findAll().filter() moves 4 million rows to find 12</td></tr>
    <tr><td><code>RL-05</code></td><td>Finder Method Explosion</td><td>When methods named after screens crowd the interface</td></tr>
    <tr><td><code>RL-06</code></td><td>In-Memory Fakes</td><td>Uniqueness, order and isolation a fake forgets</td></tr>
    <tr><td><code>RL-07</code></td><td>Leaked Query Objects</td><td>How the caller writes SQL without knowing</td></tr>
    <!-- Repository Fit -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Repository Fit</h3></td>
    <td><code>RE-08</code></td><td>Repository over an ORM</td><td>When the layer adds words and when it adds only files</td></tr>
    <tr><td><code>RE-09</code></td><td>Reporting Queries</td><td>Why reading a dashboard needs no objects</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Repository Contract Tests</td><td>One contract test for the SQL and the in-memory version</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: Columns that become fields
- [L1] **Aggregate**: One order with its lines, loaded together
- [L2] **Collection**: get, add and a few questions in business words
- [L3] **Test double**: A map that pretends to be a database
- [L4] **Codebase**: The one place where queries can be found

## Reference repository
OrderRepository with get, add and openOrdersOf(customer), on PostgreSQL and in memory

## Running example
Cancel order 1007, which has 3 lines, through both implementations
