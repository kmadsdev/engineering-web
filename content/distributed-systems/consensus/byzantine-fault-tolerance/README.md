<!-- AD-08.35 | plan | M -->
# Byzantine Fault Tolerance (PBFT)
`AD-08.35` [Distributed Systems](../../README.md) › Coordination › Consensus

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

With one liar among four, a majority isn't enough: a leader could show different orders to different servers. PBFT adds a round in which they compare what they were told. The page follows one request through three phases, replaces a lying leader, and goes on to the protocols under today's proof-of-stake chains.

**Needs**: [Byzantine Faults](../../failure-models/byzantine-faults/README.md), [Raft](../raft/README.md). **Leads to**: [Message Authentication (HMAC)](../../../security/cryptographic-primitives/message-authentication/README.md), [Digital Signatures (Ed25519)](../../../security/cryptographic-primitives/digital-signatures/README.md), [State Machine Replication](../state-machine-replication/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Fault Bounds -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Fault Bounds</h3></td>
    <td><code>FB-01</code></td><td>Leader Equivocation</td><td>How R0 splits a group that only counts majorities</td></tr>
    <tr><td><code>FB-02</code></td><td>Byzantine Quorums</td><td>The overlap that always contains an honest server</td></tr>
    <!-- Normal Operation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Normal Operation</h3></td>
    <td><code>NO-03</code></td><td>Three-Phase Protocol</td><td>Message fields and what each server knows after each round</td></tr>
    <tr><td><code>NO-04</code></td><td>Message Complexity</td><td>The count for 4 servers, and for 100</td></tr>
    <tr><td><code>NO-05</code></td><td>Faulty Leader Run</td><td>The same request with a lying leader, message by message</td></tr>
    <tr><td><code>NO-06</code></td><td>Client Reply Quorum</td><td>Why the client counts too</td></tr>
    <!-- Maintenance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Maintenance</h3></td>
    <td><code>MA-07</code></td><td>PBFT View Change</td><td>How the group removes a leader with proof of its past</td></tr>
    <tr><td><code>MA-08</code></td><td>Checkpoints & Garbage Collection</td><td>How servers agree on what may be forgotten</td></tr>
    <tr><td><code>MA-09</code></td><td>Signatures vs MACs</td><td>CPU time per message, and what a MAC can't prove to a third party</td></tr>
    <!-- Modern Protocols -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Modern Protocols</h3></td>
    <td><code>MP-10</code></td><td>HotStuff</td><td>How HotStuff collects votes at the leader and what it adds in delay</td></tr>
    <tr><td><code>MP-11</code></td><td>Tendermint & Ethereum</td><td>How proof-of-stake chains use the same quorum of two thirds</td></tr>
    <tr><td><code>MP-12</code></td><td>Nakamoto Consensus</td><td>Probability instead of finality, computed for 6 blocks</td></tr>
    <tr><td><code>MP-13</code></td><td>Common-Mode Failures</td><td>Why 4 copies of one program aren't 4 independent servers</td></tr>
    <tr><td><code>MP-14</code></td><td>BFT Use Cases</td><td>Chains, consortiums and avionics, against a database in your own racks</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Cost Table</td><td>Messages, rounds and signatures by protocol</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Digest**: 32 bytes that stand for a request
- [L1] **Signature**: Proof of who said it
- [L2] **Phase**: One round in which everyone tells everyone
- [L3] **Quorum**: 2f + 1, so that two of them share an honest member
- [L4] **View**: One leader until it's caught or silent
- [L5] **Chain**: Hundreds of validators that sign blocks

## Reference group
4 replicas, 1 may lie, quorum 3, 0.6 ms round trip, checkpoint every 128 requests

## Running example
Leader R0 tells R1 that slot 81 holds T1 and tells R2 that it holds T2
