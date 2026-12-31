<!-- AD-08.47 | plan | M -->
# Chain Replication
`AD-08.47` [Distributed Systems](../../README.md) › Replication › Replication Topologies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The write enters at the head, passes from disk to disk, and is confirmed by the last copy. The last copy answers reads, so nobody ever sees a write that could vanish. The page follows one block down the chain, cuts each link, and compares it with a majority in bytes, latency and dead nodes.

**Needs**: [Single-Leader Replication](../single-leader-replication/README.md), [Linearizability](../../consistency-models/linearizability/README.md). **Leads to**: [Distributed File Systems (HDFS, Ceph)](../../../data-storage/files-blocks-objects/distributed-file-systems/README.md), [Erasure Coding](../../../data-storage/object-storage-features/erasure-coding/README.md), [State Machine Replication](../../consensus/state-machine-replication/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Write Propagation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Write Propagation</h3></td>
    <td><code>WP-01</code></td><td>Chain Write Path</td><td>The write hop by hop, and the way back, with times</td></tr>
    <tr><td><code>WP-02</code></td><td>Commit Point at the Tail</td><td>Why the newest answer is always a safe one</td></tr>
    <tr><td><code>WP-03</code></td><td>Network Load per Replica</td><td>Network load of head and leader for 1 MB blocks, computed</td></tr>
    <!-- Failure Handling -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failure Handling</h3></td>
    <td><code>FH-04</code></td><td>Head Failure</td><td>Which writes disappear, and why no client was told yes</td></tr>
    <tr><td><code>FH-05</code></td><td>Tail Failure</td><td>Why more writes become true at that instant</td></tr>
    <tr><td><code>FH-06</code></td><td>Middle Failure</td><td>What H resends to T, and the list that makes it possible</td></tr>
    <tr><td><code>FH-07</code></td><td>Chain Configuration Master</td><td>Why the chain needs a consensus group beside it</td></tr>
    <tr><td><code>FH-08</code></td><td>Chain Extension</td><td>Copying history while writes go on</td></tr>
    <!-- Read Scaling -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Read Scaling</h3></td>
    <td><code>RS-09</code></td><td>CRAQ</td><td>How CRAQ keeps clean and dirty versions and asks the tail for a number</td></tr>
    <!-- Quorum Comparison -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Quorum Comparison</h3></td>
    <td><code>QC-10</code></td><td>Replicas per Tolerated Failure</td><td>f + 1 against 2f + 1, in disks and in money</td></tr>
    <tr><td><code>QC-11</code></td><td>Slow Replica Sensitivity</td><td>Why a chain waits for its worst member and a majority doesn't</td></tr>
    <tr><td><code>QC-12</code></td><td>Latency by Chain Length</td><td>3, 5 and 7 copies in a chain and in a quorum</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-13</code></td><td>Azure Storage, HDFS, FAWN & 3FS</td><td>Azure Storage, HDFS pipelines, FAWN and DeepSeek's 3FS</td></tr>
    <tr><td><code>PR-14</code></td><td>Meta Delta (Bootstrap Object Store)</td><td>Why the storage under everything else chose chains with apportioned reads</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Block**: Bytes that each server sends once
- [L1] **Link**: One neighbor before, one after
- [L2] **Tail**: The place where a write becomes true
- [L3] **Chain**: n copies that survive n - 1 crashes
- [L4] **Master**: A small consensus group that repairs chains
- [L5] **Store**: Thousands of chains across a storage cluster

## Reference chain
head H, middle M and tail T, 0.6 ms per hop, fsync 0.9 ms, blocks of 1 MB, 10 Gbit/s ports

## Running example
A 1 MB block of a video enters at H while M is about to die
