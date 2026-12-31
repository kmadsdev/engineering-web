<!-- AD-08.110 | plan | M -->
# Deterministic Simulation Testing
`AD-08.110` [Distributed Systems](../../README.md) › Correctness › Proving a Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A bug that appears once a month in production appears again whenever you type the same number. That needs a program in which time, network, disk and threads all come from one seed. The page builds a small world of that kind, compares its speed with real time, and follows FoundationDB and TigerBeetle.

**Needs**: [State Machine Replication](../../consensus/state-machine-replication/README.md), [Property-Based Testing](../../../engineering-craft/test-techniques/property-based-testing/README.md). **Leads to**: [TLA+ & Model Checking](../tla-plus-model-checking/README.md), [Jepsen Tests](../jepsen-tests/README.md), [Fuzz Testing](../../../engineering-craft/test-techniques/fuzz-testing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Determinism -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Determinism</h3></td>
    <td><code>DE-01</code></td><td>Seeded Replay</td><td>The same failure, twice, with identical logs</td></tr>
    <tr><td><code>DE-02</code></td><td>Sources of Nondeterminism</td><td>Threads, maps, clocks and addresses that spoil a replay</td></tr>
    <tr><td><code>DE-03</code></td><td>Simulated Time</td><td>An event queue, and an hour that passes in 6 s</td></tr>
    <tr><td><code>DE-04</code></td><td>Event Loop</td><td>Nodes, messages and a queue in one thread</td></tr>
    <!-- Fault Injection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Fault Injection</h3></td>
    <td><code>FI-05</code></td><td>Simulated Network</td><td>Delay, loss, repeats and cuts drawn from the seed</td></tr>
    <tr><td><code>FI-06</code></td><td>Simulated Disk</td><td>Lost flushes, torn writes and flipped bits, within what a majority survives</td></tr>
    <tr><td><code>FI-07</code></td><td>BUGGIFY</td><td>How code marks rare moments so that they happen often</td></tr>
    <!-- Oracles -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Oracles</h3></td>
    <td><code>OR-08</code></td><td>Invariants & Reference Models</td><td>Assertions, a reference model and progress after the storm</td></tr>
    <tr><td><code>OR-09</code></td><td>Failure Shrinking</td><td>Shrinking a failure until a person can read it</td></tr>
    <tr><td><code>OR-10</code></td><td>Blind Spots</td><td>Real kernels, real drivers and wrong assumptions about both</td></tr>
    <!-- Adoption -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Adoption</h3></td>
    <td><code>AO-11</code></td><td>Retrofitting & Deterministic Hypervisors</td><td>Why old programs resist, and the hypervisor that forces them</td></tr>
    <tr><td><code>AO-12</code></td><td>FoundationDB & TigerBeetle</td><td>How each simulates, how much, and what still slipped through</td></tr>
    <tr><td><code>AO-13</code></td><td>Simulation vs Jepsen vs TLA+</td><td>Which bug each finds, at which cost</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Code Lab</td><td>A tiny cluster with a planted bug and the seed that finds it</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Seed**: One number that decides everything
- [L1] **Event**: The next thing in a queue ordered by false time
- [L2] **Interface**: Clock, network, disk and random behind one door
- [L3] **World**: A cluster and its bad luck in one process
- [L4] **Night**: Millions of seeds on hundreds of cores
- [L5] **Company**: A test that decides how fast a team may move

## Reference simulator
5 nodes in one thread, 64-bit seed, 1 % message loss, crashes and disk faults, 1 hour of cluster time in 6 s

## Running example
Seed 8,271,193 makes two nodes accept different entries at index 81, every time
