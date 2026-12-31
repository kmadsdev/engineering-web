<!-- HP-05.46 | plan | S -->
# Composite
`HP-05.46` [Low-Level Design](../../README.md) › Design Patterns › Structural Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A composite lets a caller ignore whether it holds one thing or many. The page goes from child pointers and stack frames to a layout engine that must finish in 16 ms.

**Needs**: [Composition](../../class-relationships/composition/README.md), [Polymorphism](../../four-pillars/polymorphism/README.md). **Leads to**: [Visitor](../../behavioral-patterns/visitor/README.md), [Iterator](../../behavioral-patterns/iterator/README.md), [Design an In-Memory File System](../../medium-problems/design-an-in-memory-file-system/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tree Representation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tree Representation</h3></td>
    <td><code>TR-01</code></td><td>Pointer Trees vs Flat Arrays</td><td>How 1,500 nodes are laid out, and what a walk costs</td></tr>
    <tr><td><code>TR-02</code></td><td>Recursion Depth</td><td>How a deep document overflows the stack</td></tr>
    <tr><td><code>TR-03</code></td><td>Safety vs Uniformity</td><td>Whether add() belongs on a leaf, the pattern's oldest argument</td></tr>
    <!-- Tree Operations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tree Operations</h3></td>
    <td><code>TO-04</code></td><td>Dirty Flags</td><td>Caching a sum and stopping the walk at the first clean node</td></tr>
    <tr><td><code>TO-05</code></td><td>Constraint Layout</td><td>How Flutter lays out a tree in one pass</td></tr>
    <tr><td><code>TO-06</code></td><td>Shared Nodes</td><td>When the tree is really a graph</td></tr>
    <!-- Large Trees -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Large Trees</h3></td>
    <td><code>LT-07</code></td><td>Forced Reflow</td><td>How reading one width in a loop freezes a page</td></tr>
    <tr><td><code>LT-08</code></td><td>Large Directories</td><td>A folder with 10 million files that nobody can walk any more</td></tr>
    <tr><td><code>LT-09</code></td><td>Permission Inheritance</td><td>Why inherited rights are precomputed</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Child links**: A list, or first child and next sibling
- [L1] **Call stack**: One frame per level of depth
- [L2] **Node**: Leaf and group behind one interface
- [L3] **Tree**: Sizes flow up, constraints flow down
- [L4] **Frame**: 16.7 ms for the whole walk

## Reference tree
A screen with 1,500 nodes, 12 levels deep, with text and image leaves

## Running example
One text changes from "9" to "10", and its new width travels up the tree
