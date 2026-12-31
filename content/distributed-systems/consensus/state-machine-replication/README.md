<!-- AD-08.36 | plan | M -->
# State Machine Replication
`AD-08.36` [Distributed Systems](../../README.md) › Coordination › Consensus

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Start three copies of a program in the same state and feed them the same commands in the same order. They stay equal, until one of them asks for the time. The page starts at one command being applied, hunts for hidden nondeterminism, and ends at databases that are only a log and a function.

**Needs**: [Raft](../raft/README.md). **Leads to**: [Event Sourcing](../../../system-design/event-patterns/event-sourcing/README.md), [Deterministic Simulation Testing](../../proving-a-design/deterministic-simulation-testing/README.md), [Replication Logs](../../replication-mechanics/replication-logs/README.md), [Design a Stock Exchange](../../../system-design/hard-system-problems/design-a-stock-exchange/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Command Execution -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Command Execution</h3></td>
    <td><code>CE-01</code></td><td>Apply Loop</td><td>From the committed index to the changed map</td></tr>
    <tr><td><code>CE-02</code></td><td>Nondeterminism</td><td>Time, random numbers, map order, floats and threads that break equality</td></tr>
    <tr><td><code>CE-03</code></td><td>Leader-Assigned Values</td><td>How the leader turns now() into a value in the command</td></tr>
    <tr><td><code>CE-04</code></td><td>Command vs Effect Logging</td><td>Shipping "add 10 %" or the result, and what each costs</td></tr>
    <!-- Client Interaction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Client Interaction</h3></td>
    <td><code>CI-05</code></td><td>Duplicate Commands</td><td>Why a retry after a leader crash is applied again without a session table</td></tr>
    <tr><td><code>CI-06</code></td><td>Session Table</td><td>What each entry stores and when it may be deleted</td></tr>
    <tr><td><code>CI-07</code></td><td>Side Effects of Applied Commands</td><td>Emails and payments that must not be sent five times</td></tr>
    <!-- State Management -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>State Management</h3></td>
    <td><code>SM-08</code></td><td>Concurrent Snapshots</td><td>Fork, copy-on-write or a persistent tree, with memory numbers</td></tr>
    <tr><td><code>SM-09</code></td><td>Apply Stalls</td><td>How one 2 s command stalls every later one, on all replicas</td></tr>
    <tr><td><code>SM-10</code></td><td>Parallel Apply</td><td>Running commands without conflicts side by side</td></tr>
    <tr><td><code>SM-11</code></td><td>Rolling Upgrades</td><td>Two program versions that must compute the same state</td></tr>
    <tr><td><code>SM-12</code></td><td>Divergence Detection</td><td>Hashes of the state every N commands</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-13</code></td><td>etcd, TigerBeetle & Exchanges</td><td>Three systems that are a log plus a function</td></tr>
    <tr><td><code>PR-14</code></td><td>Poison Commands</td><td>One input that crashes every replica in the same place</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>Three replicas, one of which reads the clock</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Command**: Bytes with an index
- [L1] **Apply**: One function without surprises
- [L2] **State**: A map that is equal on all replicas
- [L3] **Snapshot**: The state in place of a million commands
- [L4] **Replica group**: One virtual server that doesn't die
- [L5] **System**: Databases, lock services and exchanges built on a log

## Reference machine
a map of 1 million accounts on 5 replicas, 20,000 commands/s, snapshot of 200 MB

## Running example
Transfer T1 is applied on five replicas, and one of them ends with a different balance
