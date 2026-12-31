<!-- HP-04.55 | plan | M -->
# Edit Distance
`HP-04.55` [Data Structures & Algorithms](../../README.md) › Algorithms › Text Algorithms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Insert, delete, replace, and count the cheapest way from one string to the other. The page goes from one cell that looks at three neighbors to spell checkers, code reviews and genome projects, and to the tricks that make a quadratic problem bearable.

**Needs**: [Dynamic Programming](../../algorithm-paradigms/dynamic-programming/README.md). **Leads to**: [Space Reduction](../../optimization/space-reduction/README.md), [Suffix Arrays & Suffix Trees](../suffix-arrays-suffix-trees/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Wagner-Fischer Table -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Wagner-Fischer Table</h3></td>
    <td><code>WF-01</code></td><td>Edit Recurrence</td><td>Three neighbors, why the rule is right, and what the first row means</td></tr>
    <tr><td><code>WF-02</code></td><td>Traceback</td><td>One of several cheapest scripts, and who chooses</td></tr>
    <tr><td><code>WF-03</code></td><td>Two-Row Optimization</td><td>Memory from 200 MB to 40 KB with 2-byte cells, if the script isn't needed</td></tr>
    <tr><td><code>WF-04</code></td><td>Hirschberg's Algorithm</td><td>The whole script in linear memory for twice the time</td></tr>
    <!-- Faster Algorithms -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Faster Algorithms</h3></td>
    <td><code>FA-05</code></td><td>Banded Alignment</td><td>A limit of k edits leaves a band of 2k + 1 cells near the diagonal</td></tr>
    <tr><td><code>FA-06</code></td><td>Myers' Bit-Vector Algorithm</td><td>Sixty-four cells at once, 17 operations per letter</td></tr>
    <tr><td><code>FA-07</code></td><td>Myers' O(ND) Diff</td><td>Following the matches, and why similar files are cheap</td></tr>
    <tr><td><code>FA-08</code></td><td>Wavefront Alignment</td><td>Why 1 % different reads align in a fraction of the time</td></tr>
    <tr><td><code>FA-09</code></td><td>Quadratic Lower Bound</td><td>The hardness result of 2015, in two lines</td></tr>
    <!-- Distance Variants -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Distance Variants</h3></td>
    <td><code>DV-10</code></td><td>Damerau-Levenshtein Distance</td><td>Swapped letters, and costs taken from a keyboard</td></tr>
    <tr><td><code>DV-11</code></td><td>Affine Gap Penalties</td><td>In genes, opening a gap is expensive and extending it is cheap</td></tr>
    <tr><td><code>DV-12</code></td><td>Jaro-Winkler & N-Gram Similarity</td><td>When edits are the wrong ruler, and what to compare instead</td></tr>
    <!-- Fuzzy Dictionary Search -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Fuzzy Dictionary Search</h3></td>
    <td><code>FD-13</code></td><td>Levenshtein Automata</td><td>Every word within 2 edits, walked through a term index as in Lucene</td></tr>
    <tr><td><code>FD-14</code></td><td>Symmetric Delete Spelling Correction</td><td>Precomputing neighbors, 500,000 words and their memory</td></tr>
    <!-- Diffs & Record Linkage -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Diffs & Record Linkage</h3></td>
    <td><code>DR-15</code></td><td>Patience & Histogram Diff</td><td>Why the shortest script confuses reviewers</td></tr>
    <tr><td><code>DR-16</code></td><td>Record Linkage</td><td>Matching customer records, blocking first, and the threshold's two errors</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Edit Distance Algorithms</td><td>Time, memory and best case for 8 methods on the three pairs</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cell**: The minimum of three neighbors
- [L1] **Diagonal**: A match costs nothing
- [L2] **Word**: 64 cells in one register
- [L3] **Table**: 100 million cells for two reads of 10,000 letters
- [L4] **Script**: The edits themselves, not just their number
- [L5] **Service**: Spelling, code review and sequencing machines

## Reference pairs
"kitten" and "sitting", two files of 10,000 lines, two DNA reads of 10,000 letters

## Running example
From "kitten" to "sitting" in 3 edits, with all 56 cells
