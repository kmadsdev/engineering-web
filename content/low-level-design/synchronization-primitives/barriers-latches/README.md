<!-- HP-05.92 | plan | S -->
# Barriers & Latches
`HP-05.92` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A latch opens once, a barrier closes again behind every round. The page goes from one counter to supercomputers where 100,000 processes wait for the slowest.

**Needs**: [Condition Variables](../condition-variables/README.md). **Leads to**: [Building H2O Molecule](../../concurrency-problems/building-h2o-molecule/README.md), [Fork-Join & Work Stealing](../../execution-models/fork-join-work-stealing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Barrier Types -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Barrier Types</h3></td>
    <td><code>BT-01</code></td><td>Latch, Barrier & Phaser</td><td>Who counts, who waits and what can be used twice</td></tr>
    <tr><td><code>BT-02</code></td><td>Sense-Reversing Barrier</td><td>Why round 18 must not catch round 17</td></tr>
    <tr><td><code>BT-03</code></td><td>Barrier Action</td><td>Swapping the two grids exactly once</td></tr>
    <!-- Synchronization Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Synchronization Cost</h3></td>
    <td><code>SC-04</code></td><td>Load Imbalance</td><td>What 2 ms in one thread cost, times 8 and times 1,000 rounds</td></tr>
    <tr><td><code>SC-05</code></td><td>Tree Barriers</td><td>Arrivals of 8 and of 8,192 threads</td></tr>
    <!-- Missing Arrivals -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Missing Arrivals</h3></td>
    <td><code>MA-06</code></td><td>BrokenBarrierException</td><td>How Java tells 7 threads that the eighth has failed</td></tr>
    <tr><td><code>MA-07</code></td><td>countDown in finally</td><td>The latch that never opens</td></tr>
    <tr><td><code>MA-08</code></td><td>Latches in Tests</td><td>Starting 100 threads at the same instant</td></tr>
    <!-- Large-Scale Barriers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Large-Scale Barriers</h3></td>
    <td><code>LS-09</code></td><td>Operating System Noise</td><td>How small pauses add up on 100,000 processes</td></tr>
    <tr><td><code>LS-10</code></td><td>Training Stragglers</td><td>The same wait among thousands of GPUs</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Counter**: The last one to arrive lets everyone go
- [L1] **Round**: A flag that changes meaning each time
- [L2] **Tree**: Arrivals counted in pairs
- [L3] **Program**: Phases that must not overlap
- [L4] **Supercomputer**: One slow node and 100,000 waiting ones

## Reference simulation
Heat on a plate of 4,000 × 4,000 points, 8 threads, 1,000 rounds

## Running example
Thread 5 is 2 ms late in round 17
