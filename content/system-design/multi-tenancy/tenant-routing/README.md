<!-- AD-07.60 | plan | S -->
# Tenant Routing
`AD-07.60` [System Design](../../README.md) › Service Boundaries › Multi-Tenancy

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The answer to "where does tenant 4711 live" is needed on every request and changes twice a year. The page starts with a lookup in a map in memory and ends with a tenant that moves to another continent while people keep working.

**Needs**: [Tenant Isolation (Silo, Pool, Bridge)](../tenant-isolation/README.md). **Leads to**: [Directory-Based Sharding](../../../distributed-systems/sharding-strategies/directory-based-sharding/README.md), [Shard Routing](../../../distributed-systems/shard-operations/shard-routing/README.md), [Live Data Migration (Dual Writes)](../../system-evolution/live-data-migration/README.md), [Cell-Based Architecture](../../distributed-styles/cell-based-architecture/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tenant Lookup -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tenant Lookup</h3></td>
    <td><code>TL-01</code></td><td>Tenant Identification</td><td>Three places for the tenant's name and what each breaks</td></tr>
    <tr><td><code>TL-02</code></td><td>Tenant Directory</td><td>8,000 rows that every request depends on</td></tr>
    <tr><td><code>TL-03</code></td><td>Directory Caching</td><td>Refresh, versions, and serving when the directory is down</td></tr>
    <!-- Tenant Moves -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tenant Moves</h3></td>
    <td><code>TM-04</code></td><td>In-Flight Writes during a Move</td><td>A write that arrives at the old address</td></tr>
    <tr><td><code>TM-05</code></td><td>Ownership Check at the Database</td><td>Why the database must know what it no longer owns</td></tr>
    <!-- Custom Routing -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Custom Routing</h3></td>
    <td><code>CR-06</code></td><td>Custom Domains & Certificates</td><td>1,900 tenants with their own host name</td></tr>
    <tr><td><code>CR-07</code></td><td>Data Residency Routing</td><td>Routing before anything is logged</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Lookup**: 100 ns in a map with 8,000 entries
- [L1] **Name**: Host name, token or header that says who asks
- [L2] **Directory**: Tenant to place, with a version
- [L3] **Move**: The second in which two places could be right
- [L4] **World**: Tenants whose data may not leave a continent

## Reference SaaS
Folha, 8,000 tenants on 24 databases in 2 regions, 6,000 requests/s, 3 moves per week

## Running example
Tenant 4711 moves from database 7 to 19 at 03:00, and one request arrives in the wrong second
