<!-- AD-08.04 | plan | M -->
# FLP Impossibility
`AD-08.04` [Distributed Systems](../../README.md) › Theory › Fundamental Limits

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Three processes must agree on one bit, one of them may crash, and messages may take any time. Fischer, Lynch and Paterson proved in 1985 that some schedule keeps them undecided forever. The page builds that schedule message by message, then shows how timeouts, randomness and leaders escape it in etcd and in blockchains.

**Needs**: [Crash-Stop & Crash-Recovery](../../failure-models/crash-stop-crash-recovery/README.md), [Safety & Liveness](../../proving-a-design/safety-liveness/README.md). **Leads to**: [Paxos & Multi-Paxos](../../consensus/paxos-multi-paxos/README.md), [Failure Detectors & Heartbeats](../../coordination-services/failure-detectors-heartbeats/README.md), [Raft](../../consensus/raft/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- System Model -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>System Model</h3></td>
    <td><code>SM-01</code></td><td>Asynchronous Model</td><td>Why no wait time separates a crashed process from a delayed message</td></tr>
    <tr><td><code>SM-02</code></td><td>Consensus Properties</td><td>Agreement, validity and termination on one bit</td></tr>
    <tr><td><code>SM-03</code></td><td>Adversarial Scheduler</td><td>What it may delay, and what it may not do</td></tr>
    <!-- Proof -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Proof</h3></td>
    <td><code>PR-04</code></td><td>Bivalent Configurations</td><td>Why some mix of inputs leaves both outcomes possible</td></tr>
    <tr><td><code>PR-05</code></td><td>Critical Step</td><td>How one message would decide, and why its receiver may have crashed</td></tr>
    <tr><td><code>PR-06</code></td><td>Non-Terminating Schedule</td><td>Building a run that stays undecided, step by step</td></tr>
    <tr><td><code>PR-07</code></td><td>Livelock in Paxos</td><td>Two proposers that overtake each other forever, with ballots</td></tr>
    <!-- Circumventions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Circumventions</h3></td>
    <td><code>CI-08</code></td><td>Partial Synchrony</td><td>What "eventually timely" adds and why 1/2 n is the price</td></tr>
    <tr><td><code>CI-09</code></td><td>Randomized Consensus (Ben-Or)</td><td>How Ben-Or ends with probability 1, and the expected number of rounds</td></tr>
    <tr><td><code>CI-10</code></td><td>Unreliable Failure Detectors</td><td>The weakest hint about crashes that makes consensus solvable</td></tr>
    <tr><td><code>CI-11</code></td><td>Livelock Escape in Raft</td><td>The chance of k split votes in a row, computed</td></tr>
    <!-- Consequences -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Consequences</h3></td>
    <td><code>CO-12</code></td><td>Safety Before Liveness</td><td>Why every serious protocol may stall but not disagree</td></tr>
    <tr><td><code>CO-13</code></td><td>Common Misreadings</td><td>Why FLP doesn't say that consensus is impossible in practice</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit**: One decision, 0 or 1
- [L1] **Message**: Delivered eventually, with no upper limit
- [L2] **Configuration**: All process states plus all messages in flight
- [L3] **Schedule**: The adversary's order of deliveries
- [L4] **Algorithm**: Safe always, finished only with luck or time
- [L5] **Cluster**: An election timeout that ends the bad luck

## Reference run
3 processes, 1 possible crash, inputs 0, 0 and 1, a scheduler that delays any single message

## Running example
Three servers vote on whether transaction 7001 commits, and one delayed message keeps the vote open
