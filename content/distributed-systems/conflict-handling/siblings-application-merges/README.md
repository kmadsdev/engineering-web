<!-- AD-08.31 | plan | S -->
# Siblings & Application Merges
`AD-08.31` [Distributed Systems](../../README.md) › Replica Consistency › Conflict Handling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The store kept both carts because neither had seen the other. Now code written on a Tuesday must decide what a customer wanted. The page writes that merge for a cart, shows why deleted items return, and says who should be asked when code can't know.

**Needs**: [Vector Clocks](../../time-order/vector-clocks/README.md). **Leads to**: [Conflict-Free Replicated Data Types (CRDTs)](../conflict-free-replicated-data-types/README.md), [Leaderless Replication (Dynamo-Style)](../../replication-topologies/leaderless-replication/README.md), [Last-Write-Wins](../last-write-wins/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Concurrent Versions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Concurrent Versions</h3></td>
    <td><code>CV-01</code></td><td>Sibling Creation</td><td>The two writes, and the version proof that keeps both</td></tr>
    <tr><td><code>CV-02</code></td><td>Multi-Value Response</td><td>A real multi-value response with its context token</td></tr>
    <tr><td><code>CV-03</code></td><td>Sibling Frequency (Dynamo)</td><td>Dynamo's measured share of reads with more than one version</td></tr>
    <!-- Merge Functions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Merge Functions</h3></td>
    <td><code>MF-04</code></td><td>Set Union Merge</td><td>The merge that never loses an item and revives deleted ones</td></tr>
    <tr><td><code>MF-05</code></td><td>Removal Markers</td><td>Storing "removed eggs" as a fact</td></tr>
    <tr><td><code>MF-06</code></td><td>Deterministic Merge</td><td>What two servers do if the merge depends on order or on now</td></tr>
    <tr><td><code>MF-07</code></td><td>Manual Conflict Resolution</td><td>Git, contacts and calendars that show both sides</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Merge Rules by Data</td><td>Carts, profiles, counters, text and settings</td></tr>
    <tr><td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Version**: A value with proof of what it had seen
- [L1] **Siblings**: Two values and no order between them
- [L2] **Merge function**: Code that must give the same result everywhere
- [L3] **Request**: A read that returns a question
- [L4] **Customer**: The only one who knows what was meant

## Reference object
cart 42 with 2 siblings, {milk, bread} and {milk, eggs}, 2 KB each

## Running example
Two carts merge by union and the eggs that Ana deleted come back
