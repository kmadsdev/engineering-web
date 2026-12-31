<!-- AD-08.105 | plan | S -->
# Data Locality
`AD-08.105` [Distributed Systems](../../README.md) › Cluster Management › Cluster Scheduling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

In 2004 reading a block from a neighbor's disk could fill the network, so programs traveled to the data. Networks grew a hundredfold and disks didn't. The page times one block from memory, disk, rack and object store, waits 3 s for a better place, and says where nearness still decides.

**Needs**: [Task Placement & Bin Packing](../task-placement-bin-packing/README.md). **Leads to**: [MapReduce](../../../data-engineering/batch-processing/mapreduce/README.md), [Separation of Compute & Storage](../../../system-design/scaling-techniques/separation-of-compute-storage/README.md), [Distributed File Systems (HDFS, Ceph)](../../../data-storage/files-blocks-objects/distributed-file-systems/README.md), [NUMA](../../../hardware-silicon/memory-hierarchy/numa/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Transfer Cost -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Transfer Cost</h3></td>
    <td><code>TC-01</code></td><td>Block Read Times</td><td>Milliseconds from memory, SSD, disk, rack and object store, computed</td></tr>
    <tr><td><code>TC-02</code></td><td>Network vs Disk Bandwidth</td><td>The year in which the disk became the slower part</td></tr>
    <tr><td><code>TC-03</code></td><td>Replica Locality Probability</td><td>How often a random free machine already has the block</td></tr>
    <tr><td><code>TC-04</code></td><td>Delay Scheduling</td><td>Delay scheduling, and why a short wait wins nearly everything</td></tr>
    <!-- Current Relevance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Current Relevance</h3></td>
    <td><code>CR-05</code></td><td>In-Memory & Shuffle Locality</td><td>Cached partitions, shuffles and state that is expensive to move</td></tr>
    <tr><td><code>CR-06</code></td><td>Cross-Zone Traffic</td><td>The same block across a zone, in time and on the bill</td></tr>
    <tr><td><code>CR-07</code></td><td>Pushdown & Near-Data Processing</td><td>Edge, GPUs and databases that push the filter down</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Block**: 128 MB in one place or in three
- [L1] **Machine**: Own memory, own disk, or a neighbor's
- [L2] **Rack**: A shared cable upward
- [L3] **Scheduler**: Waits a little for a better place
- [L4] **Architecture**: Storage and compute that no longer share a box

## Reference block
128 MB, disk at 200 MB/s, SSD at 3 GB/s, network at 1, 25 and 100 Gbit/s, map task of 10 s

## Running example
One map task whose data lies on machine M7, which is busy for 3 more seconds
