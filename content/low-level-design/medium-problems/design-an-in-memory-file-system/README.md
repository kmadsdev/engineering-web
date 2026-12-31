<!-- HP-05.129 | plan | M -->
# Design an In-Memory File System
`HP-05.129` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A file system is a tree with names on the edges and rules for changing it. The page goes from one table lookup per path element to the real ones that keep everything in memory, such as tmpfs.

**Needs**: [Composite](../../structural-patterns/composite/README.md), [Inodes & Directories](../../../operating-systems-virtualization/file-systems/inodes-directories/README.md). **Leads to**: [Coarse-Grained vs Fine-Grained Locking](../../synchronization-primitives/coarse-grained-vs-fine-grained-locking/README.md), [Tries](../../../data-structures-algorithms/trees/tries/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Rename Semantics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Rename Semantics</h3></td>
    <td><code>RS-01</code></td><td>Subtree Rename Check</td><td>How /a goes to /a/b/c, and why it must be refused</td></tr>
    <tr><td><code>RS-02</code></td><td>Concurrent Directory Moves</td><td>How a tree gets a circle, and the lock that prevents it</td></tr>
    <tr><td><code>RS-03</code></td><td>Directory Lock Order</td><td>Locking both parents without deadlock</td></tr>
    <tr><td><code>RS-04</code></td><td>Atomic Replace</td><td>What readers may see during a rename</td></tr>
    <!-- Inode Model -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Inode Model</h3></td>
    <td><code>IM-05</code></td><td>Names vs Inodes</td><td>Why links and moves are cheap</td></tr>
    <tr><td><code>IM-06</code></td><td>Path Resolution</td><td>Resolving a path element by element</td></tr>
    <tr><td><code>IM-07</code></td><td>Unlinked Open Files</td><td>Counts of names and of readers</td></tr>
    <tr><td><code>IM-08</code></td><td>Sparse Files</td><td>Files that are longer than their blocks</td></tr>
    <tr><td><code>IM-09</code></td><td>Composite Pattern Fit</td><td>What files and folders share, and what they don't</td></tr>
    <!-- Directory & File Operations -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Directory & File Operations</h3></td>
    <td><code>DF-10</code></td><td>Directory Listing</td><td>A table, a sorted map and changes during the walk</td></tr>
    <tr><td><code>DF-11</code></td><td>Concurrent Appends</td><td>Whose bytes come first</td></tr>
    <tr><td><code>DF-12</code></td><td>Directory Size</td><td>Walk the tree or keep a sum</td></tr>
    <tr><td><code>DF-13</code></td><td>Symbolic Link Loops</td><td>A limit of 40, and why</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IP-14</code></td><td>File System in Java & Python</td><td>mkdir, write, read, ls, mv and rm</td></tr>
    <tr><td><code>IP-15</code></td><td>Differential Testing</td><td>Random commands run here and on the disk of a Mac</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-16</code></td><td>Snapshots</td><td>Sharing the tree between yesterday and today</td></tr>
    <tr><td><code>EX-17</code></td><td>Permissions & Quotas</td><td>Checks along the path</td></tr>
    <tr><td><code>EX-18</code></td><td>Flat Path Index</td><td>What a single table of paths does better</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-19</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-20</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Name**: An entry in a folder's table
- [L1] **Inode**: A thing without a name
- [L2] **Block**: 4 KB, allocated when written
- [L3] **Path**: One lookup per slash
- [L4] **Tree**: A shape that no move may break
- [L5] **Process**: Open files that outlive their names

## Reference tree
100,000 files in 8,000 folders, files up to 16 MB in blocks of 4 KB, 8 threads

## Running example
mv /a/b /c/d while another thread opens /a/b/notes.txt
