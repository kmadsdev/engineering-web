<!-- AD-08.16 | plan | M -->
# Vector Clocks
`AD-08.16` [Distributed Systems](../../README.md) › Theory › Time & Order

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two versions of a cart arrive. Did one see the other, or were they made apart? One counter per replica answers exactly that. The page compares vectors by hand, follows how Dynamo used and pruned them, and explains why client-made vectors explode and dotted versions fix it.

**Needs**: [Lamport Clocks](../lamport-clocks/README.md). **Leads to**: [Siblings & Application Merges](../../conflict-handling/siblings-application-merges/README.md), [Conflict-Free Replicated Data Types (CRDTs)](../../conflict-handling/conflict-free-replicated-data-types/README.md), [Leaderless Replication (Dynamo-Style)](../../replication-topologies/leaderless-replication/README.md), [Causal Consistency](../../consistency-models/causal-consistency/README.md).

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
    <td><code>DE-01</code></td><td>Per-Replica Counters</td><td>What an entry says and what the whole vector says</td></tr>
    <tr><td><code>DE-02</code></td><td>Concurrency Check</td><td>The comparison rule on six pairs of cart versions</td></tr>
    <tr><td><code>DE-03</code></td><td>Lower Bound on Size</td><td>The lower bound that rules out a smaller clock</td></tr>
    <tr><td><code>DE-04</code></td><td>Version Vectors vs Vector Clocks</td><td>Counting updates to an object or events in a process</td></tr>
    <!-- Object Versioning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Object Versioning</h3></td>
    <td><code>OV-05</code></td><td>Vector Clock Exchange</td><td>Every message and vector from the phone's click to the merge</td></tr>
    <tr><td><code>OV-06</code></td><td>Causal Context</td><td>Why a client must return what it read before it writes</td></tr>
    <tr><td><code>OV-07</code></td><td>Sibling Explosion</td><td>How two racing clients create versions without end</td></tr>
    <tr><td><code>OV-08</code></td><td>Dotted Version Vectors</td><td>How one extra dot names the exact write and stops the growth</td></tr>
    <!-- Metadata Size -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Metadata Size</h3></td>
    <td><code>MS-09</code></td><td>Client vs Server Actors</td><td>16 bytes times 10,000 writers, and why server IDs won</td></tr>
    <tr><td><code>MS-10</code></td><td>Vector Pruning</td><td>What Dynamo dropped at 10 entries, and the false conflict it can cause</td></tr>
    <tr><td><code>MS-11</code></td><td>Actor Retirement</td><td>How entries of dead nodes are retired</td></tr>
    <tr><td><code>MS-12</code></td><td>Interval Tree Clocks</td><td>What helps when members come and go all day</td></tr>
    <!-- Real Systems -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Systems</h3></td>
    <td><code>RS-13</code></td><td>Dynamo, Riak & Voldemort</td><td>Who used what, and why DynamoDB and Cassandra don't</td></tr>
    <tr><td><code>RS-14</code></td><td>Happens-Before Race Detection</td><td>The same vectors inside ThreadSanitizer</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>Compare, merge and prune in 60 lines</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Entry**: One replica name and one count
- [L1] **Vector**: What this version has seen
- [L2] **Comparison**: Before, after, equal or concurrent
- [L3] **Object**: A cart with one or more live versions
- [L4] **Store**: Pruning, node changes and growing metadata
- [L5] **Fleet**: Thousands of clients that must not become entries

## Reference store
3 replicas A, B and C, cart 42, 16 bytes per vector entry, pruning at 10 entries

## Running example
Cart 42 is edited on a phone through A and on a laptop through B while the two can't talk
