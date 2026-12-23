<!-- AD-07.72 | plan | M -->
# Separation of Compute & Storage
`AD-07.72` [System Design](../../README.md) › Scaling & Caching › Scaling Techniques

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

For 40 years the rule was to bring the work to the data, then networks caught up. The page starts with one 8 KB page read over a network in a few hundred microseconds and ends with databases that keep one copy of the data and start readers in seconds.

**Needs**: [Latency Numbers](../../capacity-estimation/latency-numbers/README.md), [Stateless vs Stateful Services](../../core-trade-offs/stateless-vs-stateful-services/README.md). **Leads to**: [Shared-Storage Databases (Aurora)](../../../data-storage/cloud-native-databases/shared-storage-databases/README.md), [Design a Cloud Data Warehouse (Snowflake)](../../infrastructure-platform-problems/design-a-cloud-data-warehouse/README.md), [Data Locality](../../../distributed-systems/cluster-scheduling/data-locality/README.md), [Serverless Databases](../../../data-storage/cloud-native-databases/serverless-databases/README.md), [Virtual Warehouses](../../../data-engineering/warehouse-internals/virtual-warehouses/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Data Distance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Data Distance</h3></td>
    <td><code>DD-01</code></td><td>Local SSD, Storage Service & Object Store</td><td>Local SSD, storage service, object store</td></tr>
    <tr><td><code>DD-02</code></td><td>Coupled Design Origins</td><td>Disks at 100 MB/s and networks at 1 Gbit/s, in 2005</td></tr>
    <tr><td><code>DD-03</code></td><td>Compute-to-Storage Ratio</td><td>20 TB that force you to pay for 8 machines</td></tr>
    <!-- Mechanism -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Mechanism</h3></td>
    <td><code>ME-04</code></td><td>Log Shipping to Storage</td><td>A write in a database that has no disk</td></tr>
    <tr><td><code>ME-05</code></td><td>Local Disk Cache</td><td>Fast when warm, correct when empty</td></tr>
    <tr><td><code>ME-06</code></td><td>Shared-Storage Replicas</td><td>What a new replica costs when nothing is copied</td></tr>
    <tr><td><code>ME-07</code></td><td>Writer Fencing</td><td>Fencing off a machine that thinks it's still the owner</td></tr>
    <!-- Consequences -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Consequences</h3></td>
    <td><code>CO-08</code></td><td>Fast Recovery</td><td>Recovery without moving data</td></tr>
    <tr><td><code>CO-09</code></td><td>Independent Billing</td><td>Three workloads computed both ways</td></tr>
    <tr><td><code>CO-10</code></td><td>Cold Read Penalty</td><td>The first query of Monday morning</td></tr>
    <tr><td><code>CO-11</code></td><td>Object Store Request Costs</td><td>Small reads against an object store</td></tr>
    <!-- Real Systems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Systems</h3></td>
    <td><code>RS-12</code></td><td>Aurora, Snowflake, BigQuery & Diskless Kafka</td><td>Where each one draws the line</td></tr>
    <tr><td><code>RS-13</code></td><td>Shared Storage Failure Domain</td><td>One slow storage layer, and everyone who sits on it</td></tr>
    <tr><td><code>RS-14</code></td><td>Amazon EBS Outage, April 2011</td><td>Disks that all looked for a new mirror at the same time</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Formulas</td><td>Cost and latency of both designs with worked numbers</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Page**: 8 KB, near or far
- [L1] **Log record**: The only thing that has to travel on a write
- [L2] **Cache**: The local disk that is allowed to die
- [L3] **Machine**: Without memory of its own
- [L4] **Shared store**: Six copies that nobody attaches
- [L5] **Bill**: Processors that sleep while data stays

## Reference cluster
20 TB of orders, 12 TB of it cold, 8 machines with local disks against 3 plus shared storage

## Running example
One 8 KB page of the orders table, read from a local SSD, from a storage service and from an object store
