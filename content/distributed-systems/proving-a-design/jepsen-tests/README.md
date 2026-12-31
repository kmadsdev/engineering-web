<!-- AD-08.109 | plan | M -->
# Jepsen Tests
`AD-08.109` [Distributed Systems](../../README.md) › Correctness › Proving a Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Five clients write and read, someone cuts the network, and every call goes into a list with its start and end. Afterwards a program asks whether any correct database could have given these answers. The page builds such a test for one register, explains the checkers, and reads three reports that changed products.

**Needs**: [Linearizability](../../consistency-models/linearizability/README.md), [Network Partitions](../../failure-models/network-partitions/README.md). **Leads to**: [Deterministic Simulation Testing](../deterministic-simulation-testing/README.md), [Isolation Levels](../../../data-storage/isolation-locking/isolation-levels/README.md), [Chaos Engineering](../../../reliability-performance/resilience-testing/chaos-engineering/README.md), [Property-Based Testing](../../../engineering-craft/test-techniques/property-based-testing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Test Setup -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Test Setup</h3></td>
    <td><code>TS-01</code></td><td>Cluster & Client Threads</td><td>The setup, from machines to threads</td></tr>
    <tr><td><code>TS-02</code></td><td>Indeterminate Operations</td><td>Why unknown results stay open until the end</td></tr>
    <tr><td><code>TS-03</code></td><td>Non-Linearizable History</td><td>The history of the failure, drawn and explained</td></tr>
    <tr><td><code>TS-04</code></td><td>Nemesis (Fault Injection)</td><td>Partitions, kills, pauses, clocks and disks, and what each reveals</td></tr>
    <!-- Checkers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Checkers</h3></td>
    <td><code>CH-05</code></td><td>Workloads</td><td>Which workload catches which broken promise</td></tr>
    <tr><td><code>CH-06</code></td><td>Elle (Transaction Cycles)</td><td>How Elle infers order from lists and names the anomaly</td></tr>
    <tr><td><code>CH-07</code></td><td>Checking Cost</td><td>Time to check by history length and by number of keys</td></tr>
    <!-- Published Reports -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Published Reports</h3></td>
    <td><code>PR-08</code></td><td>Report Structure</td><td>Version, settings, claim and the smallest counterexample</td></tr>
    <tr><td><code>PR-09</code></td><td>Redis, MongoDB & etcd Findings</td><td>Three findings and what changed afterwards</td></tr>
    <tr><td><code>PR-10</code></td><td>Unsafe Defaults</td><td>How often the safe setting existed and wasn't on</td></tr>
    <!-- Adoption -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Adoption</h3></td>
    <td><code>AO-11</code></td><td>Porcupine & Other Checkers</td><td>Recording histories in your language and checking them with Porcupine</td></tr>
    <tr><td><code>AO-12</code></td><td>Limits of Black-Box Testing</td><td>A test that passes, and all it leaves open</td></tr>
    <tr><td><code>AO-13</code></td><td>Continuous Jepsen Runs</td><td>Costs, flaky runs and how vendors keep it going</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Anomaly Catalog</td><td>G0 to G-single, stale read and lost write, each with a history</td></tr>
    <tr><td><code>RF-15</code></td><td>Code Lab</td><td>A leaky register and a checker that catches it</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Operation**: An invocation, and an answer or nothing
- [L1] **History**: A list of thousands of overlapping calls
- [L2] **Fault**: A cut, a kill, a pause or a wrong clock
- [L3] **Checker**: A search for an order that explains it all
- [L4] **Report**: A claim, a counterexample and a version
- [L5] **Industry**: Vendors who pay to be broken in public

## Reference test
5 database nodes, 1 control node, 10 client threads, 60 s, a partition every 10 s, one register

## Running example
A read returns 3 after another client already saw 4, during the second partition
