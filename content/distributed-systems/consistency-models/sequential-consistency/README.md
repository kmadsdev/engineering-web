<!-- AD-08.20 | plan | S -->
# Sequential Consistency
`AD-08.20` [Distributed Systems](../../README.md) › Replica Consistency › Consistency Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two CPU cores write, then each reads the other's variable, and both see zero. No single order explains it, yet real hardware does it. The page takes Lamport's 1979 definition from two cores to replicated stores, where a follower may be behind but never out of order.

**Needs**: [Linearizability](../linearizability/README.md). **Leads to**: [Memory Models & Happens-Before](../../../low-level-design/concurrency-basics/memory-models-happens-before/README.md), [Causal Consistency](../causal-consistency/README.md), [Zab & Viewstamped Replication](../../consensus/zab-viewstamped-replication/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Definition -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Definition</h3></td>
    <td><code>DE-01</code></td><td>Store Buffering Litmus Test</td><td>The result that no interleaving can explain</td></tr>
    <tr><td><code>DE-02</code></td><td>Interleavings</td><td>Which outcomes are legal, listed one by one</td></tr>
    <tr><td><code>DE-03</code></td><td>Stale but Legal Reads</td><td>The history it allows and linearizability forbids</td></tr>
    <tr><td><code>DE-04</code></td><td>Illegal History (Reader Disagreement)</td><td>The history it forbids, where two readers disagree</td></tr>
    <!-- Implementations -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Implementations</h3></td>
    <td><code>IM-05</code></td><td>Hardware Origin (Store Buffers, Fences)</td><td>Why x86 needs a fence, in three lines and a link</td></tr>
    <tr><td><code>IM-06</code></td><td>ZooKeeper Reads & sync</td><td>Ordered per client, old by an unknown amount, and what sync adds</td></tr>
    <tr><td><code>IM-07</code></td><td>Missing Compositionality</td><td>Two correct objects whose combination has no order</td></tr>
    <tr><td><code>IM-08</code></td><td>Read-Write Latency Trade-Off</td><td>Why one of the two can skip the round trip</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Store buffer**: A write that waits inside one core
- [L1] **Program order**: What one process did, in its order
- [L2] **Interleaving**: One list that contains every process's list
- [L3] **Replica**: A follower that is late but in order
- [L4] **Service**: ZooKeeper reads and what users see

## Reference program
2 processes, variables x and y at 0, each writes one and reads the other, 6 possible interleavings

## Running example
Bruno reads an old balance after Ana's transfer finished, and the history is still legal
