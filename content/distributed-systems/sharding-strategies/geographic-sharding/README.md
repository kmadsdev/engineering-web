<!-- AD-08.62 | plan | S -->
# Geographic Sharding
`AD-08.62` [Distributed Systems](../../README.md) › Sharding › Sharding Strategies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A Brazilian customer's row lives in São Paulo, so her writes take 2 ms instead of 115. Then she buys from a seller in Frankfurt. The page puts a region into the key, follows one local and one crossing order, and handles the customer who moves.

**Needs**: [Geo-Replication](../../replication-mechanics/geo-replication/README.md), [Choosing a Shard Key](../../shard-operations/choosing-a-shard-key/README.md). **Leads to**: [Data Residency](../../../security/privacy/data-residency/README.md), [Privacy Laws (GDPR, LGPD)](../../../security/privacy/privacy-laws/README.md), [Multi-Region Strategies (Active-Passive, Active-Active)](../../../reliability-performance/disaster-recovery/multi-region-strategies/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Region Key -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Region Key</h3></td>
    <td><code>RK-01</code></td><td>Region Prefix</td><td>How the region code decides disks, copies and leaders</td></tr>
    <tr><td><code>RK-02</code></td><td>Local vs Cross-Region Latency</td><td>Average and p99 of 100 orders, computed</td></tr>
    <tr><td><code>RK-03</code></td><td>Home Region Lookup</td><td>Login by email before the region is known</td></tr>
    <!-- Cross-Region Data -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Cross-Region Data</h3></td>
    <td><code>CR-04</code></td><td>Cross-Region Orders</td><td>Which rows are written where, and what is allowed to lag</td></tr>
    <tr><td><code>CR-05</code></td><td>Reference Tables</td><td>Prices and currencies copied to all regions</td></tr>
    <tr><td><code>CR-06</code></td><td>Global Uniqueness</td><td>One email address checked on three continents</td></tr>
    <tr><td><code>CR-07</code></td><td>Home Region Change</td><td>Moving a person with all their rows</td></tr>
    <tr><td><code>CR-08</code></td><td>Residency Scope</td><td>Backups, logs and support tools that cross the border</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Column**: A region code in the key
- [L1] **Row**: Stored and replicated inside one region
- [L2] **Order**: Local in 2 ms or crossing in 200
- [L3] **Region**: Independent on most days
- [L4] **Law**: Data that must not leave a country

## Reference shop
Virginia, Frankfurt and São Paulo, 115 and 200 ms from São Paulo, 97 % of orders inside one region

## Running example
Ana in São Paulo buys from a seller in Frankfurt
