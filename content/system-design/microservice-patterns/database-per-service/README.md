<!-- AD-07.48 | plan | M -->
# Database per Service
`AD-07.48` [System Design](../../README.md) › Service Boundaries › Microservice Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A shared table is an interface that nobody agreed on. The page starts with one column that another team reads without telling anyone and ends with 12 stores, and with a clear answer to where the monthly report comes from.

**Needs**: [Service Decomposition](../service-decomposition/README.md), [Primary, Foreign & Surrogate Keys](../../../data-storage/relational-modeling/primary-foreign-surrogate-keys/README.md). **Leads to**: [API Composition](../api-composition/README.md), [CQRS](../../event-patterns/cqrs/README.md), [Sagas](../../../distributed-systems/transaction-protocols/sagas/README.md), [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Polyglot Persistence](../../../data-storage/choosing-a-database/polyglot-persistence/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Shared Database Coupling -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Shared Database Coupling</h3></td>
    <td><code>SD-01</code></td><td>Hidden Column Readers</td><td>Finding every silent reader before you rename</td></tr>
    <tr><td><code>SD-02</code></td><td>Degrees of Separation</td><td>Four degrees of separation and their prices</td></tr>
    <!-- Replacements -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Replacements</h3></td>
    <td><code>RE-03</code></td><td>Missing Foreign Keys</td><td>Living with orders for a product that is gone</td></tr>
    <tr><td><code>RE-04</code></td><td>Cross-Service Joins</td><td>Call, copy or merged view, compared for one order page</td></tr>
    <tr><td><code>RE-05</code></td><td>Cross-Service Transactions</td><td>What must stay together, and what may finish later</td></tr>
    <tr><td><code>RE-06</code></td><td>Reporting Data</td><td>Getting data out without opening the back door again</td></tr>
    <!-- Database Split -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Database Split</h3></td>
    <td><code>DS-07</code></td><td>Table Extraction Order</td><td>Reads first, writes last</td></tr>
    <tr><td><code>DS-08</code></td><td>Foreign Key Removal</td><td>The step where the database stops protecting you</td></tr>
    <tr><td><code>DS-09</code></td><td>Write Ownership Transfer</td><td>Moving ownership of a table in a running shop</td></tr>
    <!-- Operation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operation</h3></td>
    <td><code>OP-10</code></td><td>Inconsistent Restore Points</td><td>Restoring one service into a world that moved on</td></tr>
    <tr><td><code>OP-11</code></td><td>Polyglot Engine Cost</td><td>When a second kind of database pays for its pager</td></tr>
    <tr><td><code>OP-12</code></td><td>Shared Reporting Replica</td><td>How the shared database came back as a read replica</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Code Lab</td><td>Find cross-module queries in pg_stat_statements output</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Column**: Read by a team you never met
- [L1] **Foreign key**: A guarantee that ends at the wall
- [L2] **Join**: Becomes a call or a copy
- [L3] **Grant**: The rule that the database can enforce
- [L4] **Server or many**: Private data doesn't need private machines
- [L5] **Company**: 7 databases, and the backup, upgrade and pager for each

## Reference shop
Maré, 1 PostgreSQL with 86 tables split into 7 databases over 14 months

## Running example
The foreign key from `order_lines` to `products`, and everything that has to replace it
