<!-- HP-05.106 | plan | S -->
# Thread Confinement
`HP-05.106` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Data that only one thread can reach needs no lock. The page goes from a local variable on a stack to databases that give every core its own part of the data.

**Needs**: [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md). **Leads to**: [Actor Model](../../execution-models/actor-model/README.md), [Immutable Objects](../../building-blocks/immutable-objects/README.md), [Lock Contention](../../concurrency-challenges/lock-contention/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Confinement Types -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Confinement Types</h3></td>
    <td><code>CT-01</code></td><td>Stack Confinement</td><td>Safe until a reference gets out</td></tr>
    <tr><td><code>CT-02</code></td><td>Thread-Local Storage</td><td>A segment register and an offset</td></tr>
    <tr><td><code>CT-03</code></td><td>UI Main Thread</td><td>Why every user interface has this rule</td></tr>
    <tr><td><code>CT-04</code></td><td>Ownership Hand-Off</td><td>Handing an object over and never touching it again</td></tr>
    <!-- Enforcement -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Enforcement</h3></td>
    <td><code>EF-05</code></td><td>Send & Sync in Rust</td><td>How Rust checks ownership between threads</td></tr>
    <tr><td><code>EF-06</code></td><td>Thread Assertions</td><td>What other languages do instead</td></tr>
    <!-- Shared-Nothing Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Shared-Nothing Architecture</h3></td>
    <td><code>SN-07</code></td><td>Cross-Core Messaging</td><td>A request on core 2 for a key owned by core 5, against a lock</td></tr>
    <tr><td><code>SN-08</code></td><td>Redis, Seastar & VoltDB</td><td>One thread per part, and why they stay simple</td></tr>
    <tr><td><code>SN-09</code></td><td>Hot Keys</td><td>A core that can't be helped</td></tr>
    <tr><td><code>SN-10</code></td><td>Multi-Partition Operations</td><td>The price of a transfer between shards</td></tr>
    <!-- Confinement Leaks -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Confinement Leaks</h3></td>
    <td><code>CL-11</code></td><td>ThreadLocal in Pools</td><td>Memory and users that stay behind</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Ownership Lab</td><td>Shared, striped and per-thread counters with 1 to 10 threads</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Local variable**: Lives in a frame nobody else sees
- [L1] **Thread-local**: One copy per thread, found through a register
- [L2] **Owner thread**: The only one that may touch the screen
- [L3] **Shard**: One core, one part of the data
- [L4] **Database**: 64 cores that never lock each other

## Reference design
A counter service with 8 cores, each owning 1/8 of 1 million keys

## Running example
A request for key 77 arrives on core 2, but core 5 owns it
