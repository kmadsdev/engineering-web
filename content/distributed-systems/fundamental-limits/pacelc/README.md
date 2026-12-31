<!-- AD-08.03 | plan | S -->
# PACELC
`AD-08.03` [Distributed Systems](../../README.md) › Theory › Fundamental Limits

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

CAP speaks about minutes of partition per year. PACELC asks about the other 525,000 minutes, when every consistent write still waits for the speed of light. The page puts a price in milliseconds on both halves and places real databases on the grid.

**Needs**: [CAP Theorem](../cap-theorem/README.md). **Leads to**: [Synchronous vs Asynchronous Replication](../../replication-mechanics/synchronous-vs-asynchronous-replication/README.md), [Geo-Replication](../../replication-mechanics/geo-replication/README.md), [Latency vs Throughput](../../../system-design/core-trade-offs/latency-vs-throughput/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Else Branch -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Else Branch</h3></td>
    <td><code>EB-01</code></td><td>Fault-Free Replication Latency</td><td>Why a healthy replica set still pays 65 ms per consistent write</td></tr>
    <tr><td><code>EB-02</code></td><td>PACELC Notation</td><td>How to read the six letters on one write</td></tr>
    <tr><td><code>EB-03</code></td><td>Partition Time vs Write Latency</td><td>A year of partitions and a year of write latency, added up</td></tr>
    <!-- Classification -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Classification</h3></td>
    <td><code>CL-04</code></td><td>PA/EL and PC/EC Systems</td><td>Where Dynamo, Spanner, MongoDB and PNUTS sit, and by which setting</td></tr>
    <tr><td><code>CL-05</code></td><td>Per-Request Consistency</td><td>How a per-request flag moves DynamoDB and Cosmos DB on the grid</td></tr>
    <tr><td><code>CL-06</code></td><td>Limits of the Classification</td><td>Tail latency, read-only paths and staleness bounds that don't fit</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Latency Table</td><td>Round trips by region pair, light limit against measured</td></tr>
    <tr><td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Fiber**: 5 µs per kilometer in each direction
- [L1] **Write**: Acknowledged here, or here and there
- [L2] **Replica set**: Three copies with three distances
- [L3] **Database**: A default such as PA/EL or PC/EC
- [L4] **Business**: Milliseconds on every order against minutes per year

## Reference database
3 replicas in Virginia, Frankfurt and São Paulo, at least 65 ms, 77 ms and 98 ms of round trip in fiber, 1,000 writes/s

## Running example
One cart write acknowledged in 1 ms by the nearest replica or in 65 ms by two of them
