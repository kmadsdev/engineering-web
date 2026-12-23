<!-- AD-07.111 | plan | L -->
# Design an Object Store (S3)
`AD-07.111` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is durability as arithmetic, a race between broken disks and repairs that must never be lost. The page starts with one object of 1 MB cut into 12 fragments and ends with 75,000 disks where a machine is always broken and nobody hurries.

**Needs**: [Erasure Coding](../../../data-storage/object-storage-features/erasure-coding/README.md), [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md). **Leads to**: [Object Storage (S3)](../../../data-storage/files-blocks-objects/object-storage/README.md), [Object Storage to SSD](../../../data-storage/path-to-the-hardware/object-storage-to-ssd/README.md), [Small-File Storage at Scale (Haystack)](../../../internet-platforms/social-platforms/small-file-storage-at-scale/README.md), [Range Partitioning](../../../distributed-systems/sharding-strategies/range-partitioning/README.md), [Versioning & Object Lock](../../../data-storage/object-storage-features/versioning-object-lock/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Disk & Machine Count</td><td>1 EB times 1.5 on 20 TB disks is 75,000</td></tr>
    <tr><td><code>LE-02</code></td><td>Index Size</td><td>A trillion rows of 500 bytes is half a petabyte</td></tr>
    <tr><td><code>LE-03</code></td><td>Request Mix by Object Size</td><td>Small objects that cost the most movements of a disk arm</td></tr>
    <!-- Durability -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Durability</h3></td>
    <td><code>DU-04</code></td><td>Eleven Nines</td><td>10 lost objects per year among a trillion, computed</td></tr>
    <tr><td><code>DU-05</code></td><td>Erasure Layout across Zones</td><td>8 plus 4 in three zones, and what losing one leaves</td></tr>
    <tr><td><code>DU-06</code></td><td>Repair Time & Failure Rate</td><td>Why rebuilding faster beats a third parity</td></tr>
    <tr><td><code>DU-07</code></td><td>Silent Corruption & Scrubbing</td><td>Reading everything twice a year to find what rotted</td></tr>
    <tr><td><code>DU-08</code></td><td>Correlated Losses</td><td>One firmware, one rack, one wrong command</td></tr>
    <!-- Data Path -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Data Path</h3></td>
    <td><code>DP-09</code></td><td>PUT Request Path</td><td>From 1 MB in a socket to 12 disks and a yes</td></tr>
    <tr><td><code>DP-10</code></td><td>GET with Slow Fragments</td><td>Asking 10, using the first 8</td></tr>
    <tr><td><code>DP-11</code></td><td>Storage Node Log Format</td><td>Many small fragments in one large file</td></tr>
    <tr><td><code>DP-12</code></td><td>Garbage Collection & Compaction</td><td>Space of deleted objects, and a late reference</td></tr>
    <tr><td><code>DP-13</code></td><td>Multipart Assembly</td><td>10,000 parts that become one name</td></tr>
    <!-- Metadata -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Metadata</h3></td>
    <td><code>ME-14</code></td><td>Object Index Schema</td><td>Bucket, key, version, fragments, with a real row</td></tr>
    <tr><td><code>ME-15</code></td><td>Lexicographic Listing</td><td>1,000 keys in order from a trillion</td></tr>
    <tr><td><code>ME-16</code></td><td>Index Partition Splits</td><td>A prefix that gets hot because it's a date</td></tr>
    <tr><td><code>ME-17</code></td><td>Strong Read-After-Write</td><td>What S3 changed in December 2020, and how</td></tr>
    <tr><td><code>ME-18</code></td><td>Delete Markers & Versions</td><td>A delete that only adds</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-19</code></td><td>Object Store API</td><td>Six calls, their headers and their errors</td></tr>
    <tr><td><code>AR-20</code></td><td>Object Store Diagram</td><td>Front, index, placement, nodes, repair</td></tr>
    <tr><td><code>AR-21</code></td><td>Placement & Heat Balancing</td><td>Full old disks and empty new ones</td></tr>
    <tr><td><code>AR-22</code></td><td>Tenant Throttling</td><td>One customer with 400,000 requests per second</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-23</code></td><td>Amazon S3 Gossip Corruption, 2008</td><td>One wrong bit in a state message, and a stop of everything</td></tr>
    <tr><td><code>FS-24</code></td><td>Orphaned Fragments</td><td>Data without a name, and names without data</td></tr>
    <tr><td><code>FS-25</code></td><td>Cost per Terabyte-Month</td><td>Disks, power, copies and requests</td></tr>
    <tr><td><code>FS-26</code></td><td>Facebook, Azure & S3 Designs</td><td>Published codes, node software and proofs</td></tr>
    <tr><td><code>FS-27</code></td><td>Hundred-Exabyte Growth</td><td>More disks make a customer faster, and repairs a permanent traffic</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-28</code></td><td>Formulas</td><td>Durability, repair traffic and overhead with worked numbers</td></tr>
    <tr><td><code>RF-29</code></td><td>Code Lab</td><td>Simulate disk deaths and repairs for three layouts</td></tr>
    <tr><td><code>RF-30</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-31</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Fragment**: 128 KB on one disk, with a checksum
- [L1] **Object**: 12 fragments, any 8 are enough
- [L2] **Key**: A row in an index with a trillion rows
- [L3] **Disk**: 1 % die per year
- [L4] **Machine**: 60 disks behind one cable
- [L5] **Zone**: A third of the fragments, gone with the power
- [L6] **Repair**: A race that must be won every time
- [L7] **Bucket**: One customer, one hot prefix
- [L8] **Century**: Data that outlives every machine in the building

## Reference store
1 T objects of 1 MB, 1 EB of data, 8 data and 4 parity fragments, 75,000 disks of 20 TB in 3 zones

## Running example
The object `photos/2026/cat.jpg`, written on Tuesday, whose fragment 7 is on a disk that dies on Friday
