<!-- AD-07.31 | plan | L -->
# Cell-Based Architecture
`AD-07.31` [System Design](../../README.md) › Architecture Styles › Distributed Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Instead of one large system, run 50 small complete ones and let no failure cross. The page starts with one customer's ID that chooses a cell and ends with a company that can finally test at full size, because full size is one cell.

**Needs**: [Control Plane vs Data Plane](../../core-trade-offs/control-plane-vs-data-plane/README.md), [Tenant Isolation (Silo, Pool, Bridge)](../../multi-tenancy/tenant-isolation/README.md). **Leads to**: [Shuffle Sharding](../../../reliability-performance/resilience-patterns/shuffle-sharding/README.md), [Tenant Routing](../../multi-tenancy/tenant-routing/README.md), [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md), [Correlated Failures](../../../reliability-performance/failure-modes/correlated-failures/README.md), [Bulkheads](../../../reliability-performance/resilience-patterns/bulkheads/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Motivation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Motivation</h3></td>
    <td><code>MO-01</code></td><td>Shared-Fate Outages</td><td>One bad request, one shared database</td></tr>
    <tr><td><code>MO-02</code></td><td>Blast Radius</td><td>Blast radius computed for 10, 50 and 200 cells</td></tr>
    <tr><td><code>MO-03</code></td><td>Maximum Tested Size</td><td>Why a known maximum beats endless growth</td></tr>
    <!-- Cell Design -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cell Design</h3></td>
    <td><code>CD-04</code></td><td>Cell Contents</td><td>Balancer, services, queues, databases</td></tr>
    <tr><td><code>CD-05</code></td><td>Shared Global Services</td><td>Identity, billing, the router, and the danger in each</td></tr>
    <tr><td><code>CD-06</code></td><td>Cell Capacity Limit</td><td>Tenants, writes/s and gigabytes at which a cell is full</td></tr>
    <tr><td><code>CD-07</code></td><td>Zonal vs Regional Cells</td><td>Cell per zone against cell across three zones</td></tr>
    <!-- Cell Router -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cell Router</h3></td>
    <td><code>CR-08</code></td><td>Routing Table, Hash or Name</td><td>Three ways to find a cell, and how each fails</td></tr>
    <tr><td><code>CR-09</code></td><td>Router Simplicity</td><td>Routing from memory with the control plane down</td></tr>
    <tr><td><code>CR-10</code></td><td>Partition Key Extraction</td><td>Finding the key before anything else is parsed</td></tr>
    <tr><td><code>CR-11</code></td><td>Router as Shared Fate</td><td>How the wall gets its own single point</td></tr>
    <!-- Operation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Operation</h3></td>
    <td><code>OP-12</code></td><td>Tenant Placement</td><td>The 9 % tenant that doesn't fit an average cell</td></tr>
    <tr><td><code>OP-13</code></td><td>Tenant Migration</td><td>Copy, catch up, stop for a second, switch</td></tr>
    <tr><td><code>OP-14</code></td><td>Wave Deployments</td><td>One cell, three, ten, and how long to wait in between</td></tr>
    <tr><td><code>OP-15</code></td><td>Per-Cell Observability</td><td>Finding the sick cell when the average looks healthy</td></tr>
    <tr><td><code>OP-16</code></td><td>Cross-Cell Queries</td><td>Reports that need all 50, without a call between them</td></tr>
    <!-- Costs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Costs</h3></td>
    <td><code>CO-17</code></td><td>Headroom per Cell</td><td>Computing the overhead of small copies</td></tr>
    <tr><td><code>CO-18</code></td><td>Fixed Cost & Minimum Cell Size</td><td>The smallest cell that still makes sense</td></tr>
    <tr><td><code>CO-19</code></td><td>Cells vs Shards, Regions & Bulkheads</td><td>Four walls that sound the same</td></tr>
    <!-- Case Studies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Case Studies</h3></td>
    <td><code>CS-20</code></td><td>AWS, Slack & DoorDash</td><td>What they published about cells and zones</td></tr>
    <tr><td><code>CS-21</code></td><td>Split Tenant after Migration</td><td>How an unfinished move split one customer's data</td></tr>
    <tr><td><code>CS-22</code></td><td>Hidden Global Dependency</td><td>How 50 cells died of one shared lookup</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Formulas</td><td>Blast radius, overhead and fill level with worked numbers</td></tr>
    <tr><td><code>RF-24</code></td><td>Code Lab</td><td>Place 8,000 uneven tenants into 50 cells</td></tr>
    <tr><td><code>RF-25</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-26</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Key**: A tenant ID of 8 bytes
- [L1] **Route**: Key to cell, from memory, in microseconds
- [L2] **Cell**: Everything the service needs, with a hard size limit
- [L3] **Wall**: No call, no table and no queue between cells
- [L4] **Zone**: Cells that die with it, or don't
- [L5] **Rollout**: Cell by cell, with time to look
- [L6] **Region**: 50 cells and a control plane that may be down
- [L7] **Company**: The biggest outage that is still possible

## Reference service
Folha with 50 cells, 160 tenants each, 1 router, 3 zones, 9 % of the rows in one tenant

## Running example
Tenant 4711, from the routing table to its cell, through a poisoned request and a move to another cell
