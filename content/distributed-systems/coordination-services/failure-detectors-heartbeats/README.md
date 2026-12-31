<!-- AD-08.40 | plan | M -->
# Failure Detectors & Heartbeats
`AD-08.40` [Distributed Systems](../../README.md) › Coordination › Coordination Services

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A heartbeat is 100 ms late. The node may be dead, slow or behind a full switch, and no detector can know which. The page measures arrival times, turns them into a suspicion level, and shows how one tight threshold can take down a healthy cluster.

**Needs**: [Partial Failure](../../failure-models/partial-failure/README.md), [FLP Impossibility](../../fundamental-limits/flp-impossibility/README.md). **Leads to**: [Gossip Protocols](../gossip-protocols/README.md), [Leader Election](../leader-election/README.md), [Load Balancer Health Checks](../../../networking/load-balancing/load-balancer-health-checks/README.md), [Gray Failures](../../../reliability-performance/failure-modes/gray-failures/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Detection Theory -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Detection Theory</h3></td>
    <td><code>DT-01</code></td><td>Slow vs Dead Nodes</td><td>Why the detector guesses, and the two ways to be wrong</td></tr>
    <tr><td><code>DT-02</code></td><td>Completeness & Accuracy</td><td>What theory asks of a detector, and the weakest one that's enough</td></tr>
    <tr><td><code>DT-03</code></td><td>Push & Pull Heartbeats</td><td>Who sends to whom, and packets per second for 100 and 10,000 nodes</td></tr>
    <!-- Detection Algorithms -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Detection Algorithms</h3></td>
    <td><code>DE-04</code></td><td>Fixed Timeouts</td><td>Detection time against false alarms at 0.1 % loss, computed</td></tr>
    <tr><td><code>DE-05</code></td><td>Phi Accrual Detector</td><td>How arrival history becomes a suspicion of 8, step by step</td></tr>
    <tr><td><code>DE-06</code></td><td>Indirect Probes (SWIM)</td><td>How SWIM's indirect probe removes a bad link from the verdict</td></tr>
    <tr><td><code>DE-07</code></td><td>Local Health Awareness (Lifeguard)</td><td>How a slow node learns to doubt itself first</td></tr>
    <!-- Failure Handling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failure Handling</h3></td>
    <td><code>FH-08</code></td><td>Suspicion State</td><td>A state in which the accused may object</td></tr>
    <tr><td><code>FH-09</code></td><td>Cost of False Positives</td><td>Bytes copied when a 2 TB node is declared dead by mistake</td></tr>
    <tr><td><code>FH-10</code></td><td>Mass False Positives</td><td>Why a brake on mass removal saves a cluster from its monitor</td></tr>
    <tr><td><code>FH-11</code></td><td>Shallow Heartbeats</td><td>Heartbeats from a thread that does nothing else</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-12</code></td><td>Detectors in Cassandra, Akka, HDFS & Kubernetes</td><td>Their intervals and thresholds in one table</td></tr>
    <tr><td><code>PR-13</code></td><td>Mass Eviction of Healthy Nodes</td><td>How a detector removed a healthy fleet, and the limit on removals that stops it</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Code Lab</td><td>Phi computed from a list of arrival times</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Heartbeat**: One small packet that proves the past
- [L1] **Interval**: A distribution of arrival times
- [L2] **Suspicion**: A number instead of alive or dead
- [L3] **Verdict**: An action that can't be undone cheaply
- [L4] **Cluster**: Observers that disagree
- [L5] **Fleet**: Thousands of verdicts at once

## Reference monitor
100 nodes, heartbeat every 1 s, arrival jitter 20 ms, 0.1 % of packets lost, dead after 5 missed

## Running example
Node cart-17 stalls for 4 s and half of the cluster declares it dead
