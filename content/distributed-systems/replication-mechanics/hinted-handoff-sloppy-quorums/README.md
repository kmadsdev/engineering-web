<!-- AD-08.53 | plan | S -->
# Hinted Handoff & Sloppy Quorums
`AD-08.53` [Distributed Systems](../../README.md) › Replication › Replication Mechanics

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Node B is down for ten minutes, and its writes go into a file on D with a note that says "for B". Whether D counts as a vote is a small word with a large effect. The page follows one note from D to B, and shows the reader who meets no copy of a confirmed write.

**Needs**: [Quorums (R + W > N)](../quorums/README.md), [Leaderless Replication (Dynamo-Style)](../../replication-topologies/leaderless-replication/README.md). **Leads to**: [Read Repair & Anti-Entropy](../read-repair-anti-entropy/README.md), [Tunable Consistency](../tunable-consistency/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Hints -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Hints</h3></td>
    <td><code>HI-01</code></td><td>Hint Structure</td><td>Fields, file and size of 10 minutes of missed writes</td></tr>
    <tr><td><code>HI-02</code></td><td>Hint Replay</td><td>Replay speed, throttling and the hour in which B is slow</td></tr>
    <tr><td><code>HI-03</code></td><td>Hint Window</td><td>Why the window ends and what must run afterwards</td></tr>
    <!-- Sloppy Quorums -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Sloppy Quorums</h3></td>
    <td><code>SQ-04</code></td><td>Stand-In Nodes</td><td>How Dynamo keeps accepting carts when owners are away</td></tr>
    <tr><td><code>SQ-05</code></td><td>Missed Reads</td><td>R + W &gt; N, and still no copy in common</td></tr>
    <tr><td><code>SQ-06</code></td><td>ANY in Cassandra & Riak</td><td>What Cassandra counts and what Riak counts</td></tr>
    <tr><td><code>SQ-07</code></td><td>Hint Loss</td><td>A confirmed write on one disk that is gone</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Hint**: A write with the address of someone else
- [L1] **Stand-in**: A node outside the key's replica set
- [L2] **Quorum**: Counted with or without the stand-in
- [L3] **Replay**: A flood for a node that just came back
- [L4] **Cluster**: More yeses, fewer guarantees

## Reference ring
6 nodes, N = 3, W = 2, node B down for 10 minutes at 3,000 writes/s of 2 KB, hints kept for 3 hours

## Running example
Milk for cart 42 is stored on D as a hint while B and C can't be reached
