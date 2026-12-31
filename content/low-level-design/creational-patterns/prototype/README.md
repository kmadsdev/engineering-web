<!-- HP-05.42 | plan | S -->
# Prototype
`HP-05.42` [Low-Level Design](../../README.md) › Design Patterns › Creational Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Copying a finished object can be cheaper than building one, if you know where to stop. The page goes from a memcpy that duplicates pointers to processes that start as copies of a warm parent.

**Needs**: [Copy-on-Write](../../../operating-systems-virtualization/memory-management/copy-on-write/README.md). **Leads to**: [Memento](../../behavioral-patterns/memento/README.md), [Flyweight](../../structural-patterns/flyweight/README.md), [Object Pool](../object-pool/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Copy Semantics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Copy Semantics</h3></td>
    <td><code>CS-01</code></td><td>Shared Mutable State</td><td>How goblin 1 picks up a sword and all 500 have it</td></tr>
    <tr><td><code>CS-02</code></td><td>Copy, Share & Reset Rules</td><td>A decision per field, with ids and locks as traps</td></tr>
    <tr><td><code>CS-03</code></td><td>Cyclic Object Graphs</td><td>How a deep copy remembers what it has already copied</td></tr>
    <!-- Language Support -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Language Support</h3></td>
    <td><code>LS-04</code></td><td>Object.clone in Java</td><td>An empty interface and a protected method</td></tr>
    <tr><td><code>LS-05</code></td><td>structuredClone, deepcopy & derive(Clone)</td><td>What three modern versions refuse to copy</td></tr>
    <tr><td><code>LS-06</code></td><td>JavaScript Prototypes</td><td>Delegation to a living parent, not a copy</td></tr>
    <!-- Cloning for Speed -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cloning for Speed</h3></td>
    <td><code>CF-07</code></td><td>Clone vs Construct Benchmark</td><td>500 spawns from a template and from a constructor</td></tr>
    <tr><td><code>CF-08</code></td><td>fork, Zygote & Snapshots</td><td>How Android and serverless hosts start from a warm copy</td></tr>
    <tr><td><code>CF-09</code></td><td>Duplicated Random Seeds</td><td>What goes wrong when 1,000 copies share one snapshot</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **memcpy**: Copies pointers, not what they point to
- [L1] **Object**: Which fields to copy, share or reset
- [L2] **Graph**: Cycles and shared nodes
- [L3] **Process**: A child that shares pages until it writes
- [L4] **Machine**: A snapshot restored in milliseconds

## Reference object
Goblin template with 30 fields, a shared 2 MB mesh and its own inventory list

## Running example
A game spawns 500 goblins from one template in a single frame
