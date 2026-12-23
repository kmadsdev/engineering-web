<!-- AD-07.123 | plan | M -->
# Design a Cloud Data Warehouse (Snowflake)
`AD-07.123` [System Design](../../README.md) › System Design Practice Problems › Infrastructure & Platform Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is reading as little as possible, since the best way to scan 100 TB is to know which 0.1 % matters. The page starts with the smallest and largest value of one column in one file and ends with two departments that ask about the same data at once and never notice each other.

**Needs**: [Separation of Compute & Storage](../../scaling-techniques/separation-of-compute-storage/README.md), [Row vs Columnar Layout](../../../data-storage/engine-internals/row-vs-columnar-layout/README.md). **Leads to**: [Micro-Partitions & Zone Maps](../../../data-engineering/warehouse-internals/micro-partitions-zone-maps/README.md), [Virtual Warehouses](../../../data-engineering/warehouse-internals/virtual-warehouses/README.md), [Shuffles & Data Skew](../../../data-engineering/batch-processing/shuffles-data-skew/README.md), [Open Table Formats (Iceberg, Delta Lake, Hudi)](../../../data-engineering/lakes-lakehouses/open-table-formats/README.md), [Time Travel & Zero-Copy Clones](../../../data-storage/cloud-native-databases/time-travel-zero-copy-clones/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Scan Time by Cluster Size</td><td>100 TB with 1, 8 and 128 machines, before any trick</td></tr>
    <tr><td><code>LE-02</code></td><td>Daily Load Volume</td><td>91 GB of new sales per day, as files</td></tr>
    <!-- Storage Layout -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Storage Layout</h3></td>
    <td><code>SL-03</code></td><td>Immutable Columnar Files</td><td>Why a changed row makes a new file</td></tr>
    <tr><td><code>SL-04</code></td><td>Min-Max Pruning</td><td>From 6.25 M files to 70 without opening one</td></tr>
    <tr><td><code>SL-05</code></td><td>Clustering Depth</td><td>How the order of loading decides what a question costs</td></tr>
    <tr><td><code>SL-06</code></td><td>Metadata Store Schema</td><td>Tables, versions and files with real rows</td></tr>
    <!-- Query Execution -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Query Execution</h3></td>
    <td><code>QE-07</code></td><td>Warehouse Query Path</td><td>From SQL to ten rows, with times and bytes</td></tr>
    <tr><td><code>QE-08</code></td><td>Distributed Join & Skew</td><td>One customer with 30 % of the rows</td></tr>
    <tr><td><code>QE-09</code></td><td>Local Cache & File Assignment</td><td>The same files to the same machine tomorrow</td></tr>
    <tr><td><code>QE-10</code></td><td>Result Reuse</td><td>The same question, asked by 40 dashboards at 09:00</td></tr>
    <!-- Elastic Compute -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Elastic Compute</h3></td>
    <td><code>EC-11</code></td><td>Clusters per Team</td><td>Finance that doesn't slow marketing</td></tr>
    <tr><td><code>EC-12</code></td><td>Cluster Start & Resize</td><td>Seconds to a machine, and queries already running</td></tr>
    <tr><td><code>EC-13</code></td><td>Billing by Second</td><td>Why a cluster twice as large can cost the same</td></tr>
    <!-- Transactions & Sharing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Transactions & Sharing</h3></td>
    <td><code>TS-14</code></td><td>Snapshot Reads by File List</td><td>A loader and a reader at the same moment</td></tr>
    <tr><td><code>TS-15</code></td><td>Small Update Problem</td><td>One corrected price, one new file of 16 MB</td></tr>
    <tr><td><code>TS-16</code></td><td>Copy without Copying</td><td>A test database of 100 TB in a second</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-17</code></td><td>Warehouse Diagram</td><td>Services, clusters, objects</td></tr>
    <tr><td><code>AR-18</code></td><td>Tenant Isolation in Shared Services</td><td>One brain for thousands of companies</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-19</code></td><td>Runaway Query</td><td>A forgotten join condition and a bill for a weekend</td></tr>
    <tr><td><code>FS-20</code></td><td>Snowflake Customer Data Theft, 2024</td><td>Stolen passwords, accounts that had no second factor</td></tr>
    <tr><td><code>FS-21</code></td><td>Cost per Terabyte Scanned</td><td>Compute, storage and requests, computed</td></tr>
    <tr><td><code>FS-22</code></td><td>Ten-Petabyte Tables</td><td>When the list of files becomes big data itself</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Code Lab</td><td>Prune and scan 10,000 small Parquet files</td></tr>
    <tr><td><code>RF-24</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Column chunk**: Values of one kind, squeezed, with a smallest and a largest
- [L1] **File**: 16 MB that never changes
- [L2] **Table version**: A list of files
- [L3] **Cluster**: Rented for this question, gone in a minute
- [L4] **Query**: 6.25 M files, 70 of them read
- [L5] **Company**: 40 teams, one copy of the data

## Reference warehouse
One table of 100 TB, 6.25 M files of 16 MB, 3 years of sales, 40 teams, clusters of 1 to 128 machines

## Running example
"Sales in Porto last Tuesday", from 6.25 million files to 70 that are opened
