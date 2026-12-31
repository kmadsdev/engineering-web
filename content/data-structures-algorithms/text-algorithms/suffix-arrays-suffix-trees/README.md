<!-- HP-04.56 | plan | M -->
# Suffix Arrays & Suffix Trees
`HP-04.56` [Data Structures & Algorithms](../../README.md) › Algorithms › Text Algorithms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Sort all endings of a text, and every substring becomes a prefix of something in sorted order. The page goes from the six endings of "banana" to the human genome, where the index is smaller than a list of positions and answers in microseconds.

**Needs**: [Strings](../../linear-structures/strings/README.md), [Counting, Radix & Bucket Sort](../../sorting-selection/counting-radix-bucket-sort/README.md), [Binary Search](../../algorithm-paradigms/binary-search/README.md). **Leads to**: [Compression (Huffman, LZ77)](../compression/README.md), [Inverted Indexes](../../../data-storage/index-types/inverted-indexes/README.md), [Code Search at Scale](../../../engineering-craft/code-hosting/code-search-at-scale/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Suffix Order -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Suffix Order</h3></td>
    <td><code>SO-01</code></td><td>Suffix Array</td><td>The six endings of banana, and why a substring is a range among them</td></tr>
    <tr><td><code>SO-02</code></td><td>Suffix Tree Memory</td><td>What a suffix tree costs, and why arrays took over</td></tr>
    <tr><td><code>SO-03</code></td><td>LCP Array</td><td>Kasai's linear scan, and searches in m + log n</td></tr>
    <!-- Suffix Array Construction -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Suffix Array Construction</h3></td>
    <td><code>SA-04</code></td><td>Naive Suffix Sorting</td><td>Why ordinary sorting takes n² on repeated text</td></tr>
    <tr><td><code>SA-05</code></td><td>Prefix Doubling</td><td>Ranks of 1, 2, 4 and 8 letters</td></tr>
    <tr><td><code>SA-06</code></td><td>Induced Sorting (SA-IS)</td><td>Sorts a few suffixes and derives the rest in linear time</td></tr>
    <tr><td><code>SA-07</code></td><td>Genome-Scale Construction</td><td>12.4 GB for a genome, memory and time of real builders, when to use disk</td></tr>
    <!-- Compressed Text Indexes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Compressed Text Indexes</h3></td>
    <td><code>CT-08</code></td><td>Burrows-Wheeler Transform</td><td>Last letters of sorted rotations, and how to undo it</td></tr>
    <tr><td><code>CT-09</code></td><td>FM-Index</td><td>Counting from the last letter backwards with two rank queries</td></tr>
    <tr><td><code>CT-10</code></td><td>Suffix Array Sampling</td><td>Every 32nd entry, and the walk to the next one</td></tr>
    <!-- Substring Queries -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Substring Queries</h3></td>
    <td><code>SQ-11</code></td><td>Longest Repeated Substring</td><td>One maximum over the shared prefixes</td></tr>
    <tr><td><code>SQ-12</code></td><td>Longest Common Substring</td><td>Joining documents, with separators that match nothing</td></tr>
    <tr><td><code>SQ-13</code></td><td>Suffix Automata</td><td>The smallest machine that knows every substring</td></tr>
    <!-- Genomes, Deltas & Web Search -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Genomes, Deltas & Web Search</h3></td>
    <td><code>GD-14</code></td><td>Read Alignment</td><td>How BWA and Bowtie place 100 letters with a few errors</td></tr>
    <tr><td><code>GD-15</code></td><td>bzip2 & Binary Patches</td><td>Sorting for better compression, and small update files for browsers</td></tr>
    <tr><td><code>GD-16</code></td><td>Suffix Arrays vs Inverted Indexes</td><td>Why web search doesn't use them, words are enough and updates are the price</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Text Index Comparison</td><td>Bytes per letter, build time and query for 6 structures</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Suffix**: An ending, stored as one number
- [L1] **Order**: All endings sorted, 4 bytes each
- [L2] **Common prefix**: How much two neighbors share
- [L3] **Interval**: All places of a pattern, side by side
- [L4] **Transform**: A permutation that gathers equal letters
- [L5] **Sequencer**: Billions of reads placed on one genome

## Reference text
"banana", and a genome of 3.1 billion letters on a machine with 64 GB

## Running example
Finding "ana" in "banana" with an array of 6 numbers
