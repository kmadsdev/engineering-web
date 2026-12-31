<!-- HP-04.26 | plan | M -->
# Merkle Trees
`HP-04.26` [Data Structures & Algorithms](../../README.md) › Data Structures › Trees

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A Merkle tree hashes hashes until one is left, and that one speaks for everything below. The page goes from a single SHA-256 call to the public logs that watch every web certificate and to databases that compare replicas without sending them.

**Needs**: [Hash Functions](../../hash-based-structures/hash-functions/README.md), [Binary Trees & Traversals](../binary-trees-traversals/README.md). **Leads to**: [Git Objects (Blobs, Trees, Commits)](../../../engineering-craft/git-internals/git-objects/README.md), [Directed Acyclic Graphs (DAGs)](../../graphs/directed-acyclic-graphs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tree Construction & Proofs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tree Construction & Proofs</h3></td>
    <td><code>TC-01</code></td><td>Root Hash Construction</td><td>262,144 leaves, 18 levels, 16 MiB of nodes</td></tr>
    <tr><td><code>TC-02</code></td><td>Inclusion Proofs</td><td>18 siblings, and how the receiver rebuilds the root</td></tr>
    <tr><td><code>TC-03</code></td><td>Incremental Updates</td><td>18 hashes to update instead of 1 GiB to read</td></tr>
    <!-- Merkle Tree Vulnerabilities -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Merkle Tree Vulnerabilities</h3></td>
    <td><code>MT-04</code></td><td>Second-Preimage Attack</td><td>A leaf that looks like a node, and the prefix byte of RFC 6962</td></tr>
    <tr><td><code>MT-05</code></td><td>Duplicate Leaf Flaw</td><td>The odd leaf, copied, let two Bitcoin blocks share a root in 2012</td></tr>
    <tr><td><code>MT-06</code></td><td>Rollback Protection</td><td>A root proves integrity, not age, so it needs a signature and a clock</td></tr>
    <!-- Set Reconciliation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Set Reconciliation</h3></td>
    <td><code>SR-07</code></td><td>Replica Comparison</td><td>One wrong row in a million, found in 20 exchanges</td></tr>
    <tr><td><code>SR-08</code></td><td>Content-Defined Chunking</td><td>Content-defined boundaries keep one insert from changing every leaf</td></tr>
    <tr><td><code>SR-09</code></td><td>Tree Rebuild Cost</td><td>Reading everything to save sending it</td></tr>
    <!-- Merkle Trees in Production -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Merkle Trees in Production</h3></td>
    <td><code>ME-10</code></td><td>Verified Boot</td><td>The kernel checks each 4 KiB block at the moment it's read</td></tr>
    <tr><td><code>ME-11</code></td><td>Git, ZFS & Container Images</td><td>The same tree under commits, file systems, image layers and certificate logs</td></tr>
    <tr><td><code>ME-12</code></td><td>Non-Membership Proofs</td><td>Sorted and sparse trees that prove a key isn't there</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Proof Size</td><td>Levels, bytes and hash calls for 5 data sizes and 3 fan-outs</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Hash**: 32 bytes that nobody can fake
- [L1] **Node**: Two children, 64 bytes in, 32 bytes out
- [L2] **Proof**: One sibling per level, 576 bytes for 1 GiB
- [L3] **Root**: One value to sign, store or compare
- [L4] **Replica pair**: Walking down only where hashes differ
- [L5] **Ecosystem**: Certificates, version control and verified boot

## Reference tree
1 GiB split into 262,144 blocks of 4 KiB, SHA-256, 32 bytes per node

## Running example
A file of 8 blocks, a proof for block 5, and one flipped bit in block 6
