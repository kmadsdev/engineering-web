<!-- AD-08.10 | plan | M -->
# Network Partitions
`AD-08.10` [Distributed Systems](../../README.md) › Theory › Failure Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One dead port on one switch can leave A talking to B, B to C, and A not to C. Partitions are rarely the clean two halves of the diagrams. The page goes from a failed optic to a region that loses a continent, with measured rates and the bugs found when real systems were cut.

**Needs**: [Partial Failure](../partial-failure/README.md). **Leads to**: [CAP Theorem](../../fundamental-limits/cap-theorem/README.md), [Split Brain](../split-brain/README.md), [Jepsen Tests](../../proving-a-design/jepsen-tests/README.md), [Chaos Engineering](../../../reliability-performance/resilience-testing/chaos-engineering/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Partition Types -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Partition Types</h3></td>
    <td><code>PT-01</code></td><td>Full, Partial & Asymmetric Partitions</td><td>Three partitions drawn as who hears whom</td></tr>
    <tr><td><code>PT-02</code></td><td>One-Way Link Failure</td><td>How a one-way cut keeps a dead leader in office</td></tr>
    <tr><td><code>PT-03</code></td><td>Latency as a Partition</td><td>Why 2 s of delay equals a partition for a 300 ms timeout</td></tr>
    <tr><td><code>PT-04</code></td><td>ECMP Flow Loss</td><td>How hashing over 2 links makes some connections die and others not</td></tr>
    <!-- Frequency -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Frequency</h3></td>
    <td><code>FR-05</code></td><td>Measured Partition Rates</td><td>Studies of data center and wide-area failures, with their numbers</td></tr>
    <tr><td><code>FR-06</code></td><td>Partition Causes</td><td>Maintenance, bad firmware, cables, congestion and firewall rules</td></tr>
    <!-- System Behaviour -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>System Behaviour</h3></td>
    <td><code>SB-07</code></td><td>Detection & Election Timeline</td><td>Heartbeats lost, timeouts, elections, seen from both sides</td></tr>
    <tr><td><code>SB-08</code></td><td>Minority-Side Symptoms</td><td>Errors, metrics and elections as clients and operators see them on each side</td></tr>
    <tr><td><code>SB-09</code></td><td>Healing & Catch-Up</td><td>Term jumps, log truncation and a flood of catch-up traffic</td></tr>
    <!-- Testing & Incidents -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Testing & Incidents</h3></td>
    <td><code>TI-10</code></td><td>Network-Partition Failure Study (OSDI 2018)</td><td>What the OSDI 2018 study found about cause and severity</td></tr>
    <tr><td><code>TI-11</code></td><td>Fault Injection (iptables, tc)</td><td>Commands for each shape on 3 virtual machines</td></tr>
    <tr><td><code>TI-12</code></td><td>Partition Length vs Outage Length</td><td>How a cut of 43 s at GitHub in 2018 cost 24 hours</td></tr>
    <tr><td><code>TI-13</code></td><td>Partition Review Checklist</td><td>Which cuts to walk through on a whiteboard</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Port**: One optic that drops frames in one direction
- [L1] **Switch**: A rack that vanishes, or half of its flows
- [L2] **Zone**: A clean cut into two groups
- [L3] **Region**: A continent on the other side of a broken cable
- [L4] **Protocol**: Terms, quorums and timeouts that react to it
- [L5] **Operator**: Two dashboards that both look healthy

## Reference cluster
5 voters in 3 zones, 0.6 ms between zones, heartbeat 50 ms, election timeout 150 to 300 ms, one switch that drops half its flows

## Running example
Leader S1 can still send but no longer receive, and keeps S2 to S5 from electing anyone
