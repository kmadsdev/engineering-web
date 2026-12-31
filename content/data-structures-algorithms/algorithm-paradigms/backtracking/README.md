<!-- HP-04.45 | plan | M -->
# Backtracking
`HP-04.45` [Data Structures & Algorithms](../../README.md) › Algorithms › Algorithm Paradigms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Try a choice, go on until it fails, undo it, try the next. The page goes from undoing one write to puzzle solvers, package installers and chip verification, where the art is to fail as high up in the tree as possible.

**Needs**: [Recursion](../recursion/README.md), [Depth-First Search (DFS)](../../graph-algorithms/depth-first-search/README.md). **Leads to**: [Search Pruning](../../optimization/search-pruning/README.md), [P, NP & NP-Completeness](../../limits-of-computation/p-np-np-completeness/README.md), [Subsets & Permutations](../../coding-patterns/subsets-permutations/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- State & Undo -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>State & Undo</h3></td>
    <td><code>SU-01</code></td><td>Choose, Explore, Unchoose</td><td>One shared board instead of a copy per call</td></tr>
    <tr><td><code>SU-02</code></td><td>State Leaks</td><td>State that leaks from one branch into the next</td></tr>
    <tr><td><code>SU-03</code></td><td>Copy vs Undo</td><td>81 bytes copied against a list of changes</td></tr>
    <!-- Tree Pruning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Tree Pruning</h3></td>
    <td><code>TP-04</code></td><td>Constraint Checking</td><td>4.4 billion boards or 2,057 nodes for eight queens, with checks while placing</td></tr>
    <tr><td><code>TP-05</code></td><td>Minimum Remaining Values</td><td>Choosing the cell with the fewest options shrinks the tree</td></tr>
    <tr><td><code>TP-06</code></td><td>Constraint Propagation</td><td>Propagation, and when its cost exceeds its saving</td></tr>
    <tr><td><code>TP-07</code></td><td>Symmetry Breaking</td><td>Breaking symmetry divides the work by up to 8</td></tr>
    <!-- Classic Puzzles -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Classic Puzzles</h3></td>
    <td><code>CP-08</code></td><td>N-Queens with Bitmasks</td><td>Three masks, and one instruction to find the next free square</td></tr>
    <tr><td><code>CP-09</code></td><td>Sudoku Solver</td><td>17 clues, candidates as 9-bit masks, solved in microseconds</td></tr>
    <tr><td><code>CP-10</code></td><td>Exact Cover & Dancing Links</td><td>Knuth's links, and undoing a deletion in 2 writes</td></tr>
    <!-- Advanced Search Strategies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Advanced Search Strategies</h3></td>
    <td><code>AS-11</code></td><td>Random Restarts</td><td>Why starting over beats going on</td></tr>
    <tr><td><code>AS-12</code></td><td>Backjumping</td><td>Learning which choice caused the failure</td></tr>
    <tr><td><code>AS-13</code></td><td>Tree Size Estimation</td><td>Knuth's random probes estimate a tree before you search it</td></tr>
    <!-- Constraint Solving in Practice -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Constraint Solving in Practice</h3></td>
    <td><code>CS-14</code></td><td>Package Version Resolution</td><td>pip's new resolver of 2020, and installs that never ended</td></tr>
    <tr><td><code>CS-15</code></td><td>Constraint Solvers</td><td>Layouts, rosters and timetables, where these engines work for a living</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Search Tree Sizes</td><td>Nodes visited with 5 pruning rules on 4 problems</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Move**: One choice written into shared state
- [L1] **Undo**: The same write in reverse
- [L2] **Node**: A partial answer that may already be impossible
- [L3] **Tree**: Trillions of leaves, few of them visited
- [L4] **Propagation**: One choice forces ten others
- [L5] **Solver**: Engines that remember why they failed

## Reference problems
8 and 16 queens, a hard Sudoku with 17 clues, on one core of REF-M

## Running example
Four queens on a 4 × 4 board, with every dead end shown
