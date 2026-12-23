<!-- AD-07.58 | plan | M -->
# Tenant Isolation (Silo, Pool, Bridge)
`AD-07.58` [System Design](../../README.md) › Service Boundaries › Multi-Tenancy

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One forgotten WHERE clause shows a company the invoices of its competitor. The page starts with that one line of SQL and ends with a price list where the wall is part of the product.

**Leads to**: [Tenant Routing](../tenant-routing/README.md), [Noisy Neighbors](../noisy-neighbors/README.md), [Row- & Column-Level Security](../../../data-engineering/data-governance/row-column-level-security/README.md), [Design a Multi-Tenant Store Platform (Shopify)](../../infrastructure-platform-problems/design-a-multi-tenant-store-platform/README.md), [Cell-Based Architecture](../../distributed-styles/cell-based-architecture/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Data Leaks -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Data Leaks</h3></td>
    <td><code>DL-01</code></td><td>Missing Tenant Filter</td><td>The query, the bug and the letter to the customer</td></tr>
    <tr><td><code>DL-02</code></td><td>Tenant Identity Source</td><td>From the token, never from the request body</td></tr>
    <tr><td><code>DL-03</code></td><td>Leaks through Caches, Queues & Logs</td><td>Caches, queues, logs, exports, search, temporary files</td></tr>
    <!-- Isolation Models -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Isolation Models</h3></td>
    <td><code>IM-04</code></td><td>Silo Model</td><td>A house per tenant, and the cost of 8,000 boilers</td></tr>
    <tr><td><code>IM-05</code></td><td>Pool Model</td><td>One house, and names on the food</td></tr>
    <tr><td><code>IM-06</code></td><td>Bridge Model</td><td>Shared kitchen, private bedrooms</td></tr>
    <tr><td><code>IM-07</code></td><td>Cost per Tenant</td><td>8,000 tenants computed three ways</td></tr>
    <!-- Database Enforcement -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Database Enforcement</h3></td>
    <td><code>DE-08</code></td><td>Row-Level Security (PostgreSQL)</td><td>How the rule is added to a plan and what it costs</td></tr>
    <tr><td><code>DE-09</code></td><td>Pooled Connection State</td><td>Session settings and a pooler</td></tr>
    <tr><td><code>DE-10</code></td><td>Schema-per-Tenant Limits</td><td>What the catalog, migrations and backups say about it</td></tr>
    <!-- Stronger Isolation -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Stronger Isolation</h3></td>
    <td><code>SI-11</code></td><td>Per-Tenant Encryption Keys</td><td>What encryption adds and what it doesn't</td></tr>
    <tr><td><code>SI-12</code></td><td>Isolation Tests</td><td>Tests that try to break in on every build</td></tr>
    <tr><td><code>SI-13</code></td><td>Single-Tenant Restore</td><td>Getting back last Tuesday for a single customer</td></tr>
    <tr><td><code>SI-14</code></td><td>Pool-to-Silo Migration</td><td>The day a large customer pays for a wall</td></tr>
    <tr><td><code>SI-15</code></td><td>Unscoped Cache Key</td><td>How one missing prefix mixed two companies' dashboards</td></tr>
    <tr><td><code>SI-16</code></td><td>ChaosDB in Azure Cosmos DB, 2021</td><td>A notebook feature that led to the keys of other customers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Code Lab</td><td>Row-level policies, with an attack that fails and one that works</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **WHERE**: `tenant_id = 4711`, present or forgotten
- [L1] **Row**: Its owner written in every table
- [L2] **Policy**: A rule that the database adds itself
- [L3] **Schema or database**: A wall with a catalog behind it
- [L4] **Account**: Own keys, own network, own bill
- [L5] **Contract**: The bank that won't share a disk

## Reference SaaS
Folha, 8,000 tenants, 1.4 B invoice rows, the largest tenant has 9 %, PostgreSQL 17

## Running example
Tenant 4711 asks for invoice 90 210, which belongs to tenant 12, in each of three designs
