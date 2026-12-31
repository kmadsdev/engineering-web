<!-- AD-08.55 | plan | M -->
# Geo-Replication
`AD-08.55` [Distributed Systems](../../README.md) › Replication › Replication Mechanics

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Light needs 32 ms through 6,500 km of glass from Virginia to Frankfurt, and nobody can buy a faster one. Every design is a decision about who waits for it. The page starts with the fiber, moves 10 MB/s of log across it, and lays out write paths for three continents.

**Needs**: [Bandwidth, Latency, Jitter & Packet Loss](../../../networking/network-models/bandwidth-latency-jitter-packet-loss/README.md), [Synchronous vs Asynchronous Replication](../synchronous-vs-asynchronous-replication/README.md). **Leads to**: [Multi-Region Strategies (Active-Passive, Active-Active)](../../../reliability-performance/disaster-recovery/multi-region-strategies/README.md), [Geographic Sharding](../../sharding-strategies/geographic-sharding/README.md), [Causal Consistency](../../consistency-models/causal-consistency/README.md), [Data Residency](../../../security/privacy/data-residency/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Network Physics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Network Physics</h3></td>
    <td><code>NP-01</code></td><td>Fiber Propagation Delay</td><td>Light limit against measured round trips for three pairs</td></tr>
    <tr><td><code>NP-02</code></td><td>Long-Distance TCP Window</td><td>The window that 10 MB/s needs, computed</td></tr>
    <tr><td><code>NP-03</code></td><td>Egress Cost</td><td>Gigabytes and money per day for each extra region</td></tr>
    <!-- Write Paths -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Write Paths</h3></td>
    <td><code>WP-04</code></td><td>Remote Leader Writes</td><td>The address change message by message, 115 ms at least</td></tr>
    <tr><td><code>WP-05</code></td><td>Local Commit</td><td>1 ms, and the seconds that a lost region takes with it</td></tr>
    <tr><td><code>WP-06</code></td><td>Cross-Region Quorum</td><td>Which two of three regions decide each commit</td></tr>
    <tr><td><code>WP-07</code></td><td>Leader Relocation</td><td>Moving the leader of a row to the people who write it</td></tr>
    <tr><td><code>WP-08</code></td><td>Regional Read Replicas</td><td>What a copy in Frankfurt may answer, and how old it is</td></tr>
    <!-- Replica Placement -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Replica Placement</h3></td>
    <td><code>RP-09</code></td><td>Placement Layouts</td><td>Write latency and what survives, for four layouts</td></tr>
    <tr><td><code>RP-10</code></td><td>Witness Region</td><td>Why a third region without data makes two regions safe</td></tr>
    <!-- Link Failure -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Link Failure</h3></td>
    <td><code>LF-11</code></td><td>Replication Backlog</td><td>Backlog, catch-up time and order after 36 GB</td></tr>
    <tr><td><code>LF-12</code></td><td>Link Saturation by Catch-Up</td><td>Regions that were cut off, and links filled by replication itself</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-13</code></td><td>Spanner, DynamoDB & Aurora Global Modes</td><td>Delay, commit rule and loss of each global mode</td></tr>
    <tr><td><code>PR-14</code></td><td>Meta Single-Master Regions</td><td>How a social network lived with one leader region</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Distance Table</td><td>Kilometers, light limit and measured time between regions</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Photon**: 200 km of glass per millisecond
- [L1] **Cable**: A path that is never straight and sometimes cut
- [L2] **Connection**: A window that must hold 1 s of bytes in flight
- [L3] **Commit**: Zero, one or two crossings
- [L4] **Region**: A full copy, a voter or a witness
- [L5] **Company**: Users, laws and a transfer bill

## Reference planet
Virginia, Frankfurt and São Paulo, 90, 115 and 200 ms apart, 10 MB/s of log, 5 replicas

## Running example
A customer in São Paulo changes her address while the leader of her row is in Virginia
