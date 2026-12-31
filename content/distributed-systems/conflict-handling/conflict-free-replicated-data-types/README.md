<!-- AD-08.29 | plan | L -->
# Conflict-Free Replicated Data Types (CRDTs)
`AD-08.29` [Distributed Systems](../../README.md) › Replica Consistency › Conflict Handling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two replicas each add 1 to a counter and exchange results. If they keep one slot per replica and take the maximum, the sum is right in every order. The page builds counters, sets, maps and text from that idea, proves why they converge, and ends with editors and databases that run them for millions.

**Needs**: [Vector Clocks](../../time-order/vector-clocks/README.md), [Eventual Consistency](../../base/eventual-consistency/README.md). **Leads to**: [Operational Transformation](../operational-transformation/README.md), [Multi-Leader Replication](../../replication-topologies/multi-leader-replication/README.md), [Design a Collaborative Editor (Google Docs)](../../../system-design/hard-system-problems/design-a-collaborative-editor/README.md), [Property-Based Testing](../../../engineering-craft/test-techniques/property-based-testing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Counters -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Counters</h3></td>
    <td><code>CO-01</code></td><td>Lost Increments</td><td>Why sending the total can't work</td></tr>
    <tr><td><code>CO-02</code></td><td>G-Counter</td><td>The grow-only counter with every message of a merge</td></tr>
    <tr><td><code>CO-03</code></td><td>PN-Counter</td><td>Why a second array is needed and what it still can't promise</td></tr>
    <!-- Convergence Theory -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Convergence Theory</h3></td>
    <td><code>CT-04</code></td><td>Merge Laws</td><td>Commutative, associative, idempotent, each with the bug it prevents</td></tr>
    <tr><td><code>CT-05</code></td><td>Join Semilattice</td><td>The semilattice drawn for a set of 3 items</td></tr>
    <tr><td><code>CT-06</code></td><td>Operation-Based CRDTs</td><td>What the network must guarantee when you send adds, not states</td></tr>
    <tr><td><code>CT-07</code></td><td>Delta-State CRDTs</td><td>How to send 40 bytes instead of a 2 MB state</td></tr>
    <!-- Sets & Maps -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Sets & Maps</h3></td>
    <td><code>SM-08</code></td><td>Concurrent Add & Remove</td><td>Two edits at once, and three defensible answers</td></tr>
    <tr><td><code>SM-09</code></td><td>OR-Set</td><td>How an observed-remove set knows which milk was removed</td></tr>
    <tr><td><code>SM-10</code></td><td>Tombstone-Free Sets (ORSWOT)</td><td>What a version vector of the set makes unnecessary</td></tr>
    <tr><td><code>SM-11</code></td><td>LWW & Multi-Value Registers</td><td>Last writer or all writers, as a type</td></tr>
    <tr><td><code>SM-12</code></td><td>Nested Maps & Lists</td><td>What happens when a deleted list item is edited inside</td></tr>
    <!-- Sequences -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Sequences</h3></td>
    <td><code>SE-13</code></td><td>Element Identifiers</td><td>How a position survives edits before it</td></tr>
    <tr><td><code>SE-14</code></td><td>Interleaving Anomaly</td><td>The merge that mixes two sentences letter by letter, and who solved it</td></tr>
    <tr><td><code>SE-15</code></td><td>Event Graph Replay (Eg-walker)</td><td>How event graphs avoid keeping the heavy structure in memory</td></tr>
    <tr><td><code>SE-16</code></td><td>Metadata Overhead</td><td>Naive, run-length encoded and columnar, computed for 100,000 characters</td></tr>
    <tr><td><code>SE-17</code></td><td>Rich Text & Tree Moves</td><td>Why formatting and trees need their own rules</td></tr>
    <!-- Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-18</code></td><td>Global Invariants</td><td>A balance above zero, unique names and at most 10 seats</td></tr>
    <tr><td><code>LI-19</code></td><td>Escrow & Bounded Counters</td><td>How to split 100 seats so that each region can sell alone</td></tr>
    <tr><td><code>LI-20</code></td><td>Tombstone Garbage Collection</td><td>When a tombstone may go, and why that needs agreement</td></tr>
    <tr><td><code>LI-21</code></td><td>Semantic Conflicts</td><td>Merges that nobody wanted</td></tr>
    <!-- Production -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-22</code></td><td>Redis, Riak & Cosmos DB</td><td>Which types they offer and how regions exchange them</td></tr>
    <tr><td><code>PR-23</code></td><td>Yjs, Automerge & Figma</td><td>Libraries and one product that took only part of the idea</td></tr>
    <tr><td><code>PR-24</code></td><td>CRDT vs Operational Transformation</td><td>Server, memory, offline time and proof, with numbers</td></tr>
    <tr><td><code>PR-25</code></td><td>Convergence Bugs in Published CRDTs</td><td>Published types that didn't converge, and how a proof found it</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-26</code></td><td>Code Lab</td><td>Counter, set and a random merge test</td></tr>
    <tr><td><code>RF-27</code></td><td>Type Catalog</td><td>State, merge, size and use of each type</td></tr>
    <tr><td><code>RF-28</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-29</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Slot**: One number that only one replica may raise
- [L1] **Merge**: A maximum or a union that can be repeated
- [L2] **Lattice**: States that only move up
- [L3] **Data type**: Counters, sets, maps and sequences
- [L4] **Document**: Thousands of elements with IDs and tombstones
- [L5] **Sync**: Deltas and versions exchanged between devices
- [L6] **Product**: Editing offline without losing work
- [L7] **Fleet**: Active copies on several continents

## Reference document
3 replicas, one shopping list of 20 items and one text of 100,000 characters, 16-byte element IDs

## Running example
Ana removes milk from the shared list on a plane while Bruno changes it to 2 liters
