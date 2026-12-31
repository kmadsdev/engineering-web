<!-- AD-08.15 | plan | S -->
# Lamport Clocks
`AD-08.15` [Distributed Systems](../../README.md) › Theory › Time & Order

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Event order doesn't need time. It needs a counter, one increment per event and one max per received message. The page builds the order from three processes and a few messages, then shows where the same integer hides as a term, an epoch or a ballot.

**Needs**: [Memory Models & Happens-Before](../../../low-level-design/concurrency-basics/memory-models-happens-before/README.md). **Leads to**: [Vector Clocks](../vector-clocks/README.md), [Hybrid Logical Clocks](../hybrid-logical-clocks/README.md), [Causal Consistency](../../consistency-models/causal-consistency/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Algorithm -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Algorithm</h3></td>
    <td><code>AL-01</code></td><td>Happened-Before Relation</td><td>Three rules that define order without time</td></tr>
    <tr><td><code>AL-02</code></td><td>Update Rules</td><td>The whole algorithm, run over 12 events</td></tr>
    <tr><td><code>AL-03</code></td><td>Clock Condition</td><td>Why a smaller number doesn't prove an earlier cause</td></tr>
    <tr><td><code>AL-04</code></td><td>Total Order Tie-Breaking</td><td>How a process ID makes a total order, and why it's arbitrary</td></tr>
    <!-- Applications -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Applications</h3></td>
    <td><code>AP-05</code></td><td>Lamport Mutual Exclusion</td><td>Mutual exclusion with 3(n - 1) messages, and its fatal weakness</td></tr>
    <tr><td><code>AP-06</code></td><td>Terms, Epochs & Ballots</td><td>The same integer inside Raft, Kafka and Paxos</td></tr>
    <tr><td><code>AP-07</code></td><td>Hidden Channels</td><td>How a phone call between users breaks the order</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Code Lab</td><td>The 12 events computed by 30 lines of Python</td></tr>
    <tr><td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Event**: One step inside one process
- [L1] **Counter**: An integer that only grows
- [L2] **Message**: Carries the counter to the next process
- [L3] **Order**: Happened-before, extended to a total order
- [L4] **Protocol**: Terms, epochs and ballots

## Reference run
3 processes, 12 events, 5 messages, one 64-bit counter each

## Running example
Ana removes milk from cart 42 after seeing Bruno's edit, although her clock is 2 s behind
