<!-- HP-04.54 | plan | M -->
# Substring Search (KMP, Rabin-Karp)
`HP-04.54` [Data Structures & Algorithms](../../README.md) › Algorithms › Text Algorithms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The simple loop is fine until the text repeats itself, and then a search can take minutes. The page goes from one byte compare to tools that scan code at gigabytes per second, where the theory guarantees the worst case and the hardware makes the usual case fast.

**Needs**: [Strings](../../linear-structures/strings/README.md). **Leads to**: [Regular Expressions & Automata](../regular-expressions-automata/README.md), [Suffix Arrays & Suffix Trees](../suffix-arrays-suffix-trees/README.md), [Code Search at Scale](../../../engineering-craft/code-hosting/code-search-at-scale/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Naive Search -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Naive Search</h3></td>
    <td><code>NS-01</code></td><td>Average Case</td><td>1.04 compares per position in random text</td></tr>
    <tr><td><code>NS-02</code></td><td>Quadratic Worst Case</td><td>aaaa…b, and the n × m that a stranger can order</td></tr>
    <!-- Prefix-Based Matching -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Prefix-Based Matching</h3></td>
    <td><code>PB-03</code></td><td>Failure Function</td><td>The border table, what a partial match already tells about the text</td></tr>
    <tr><td><code>PB-04</code></td><td>KMP Walkthrough</td><td>ABABC, 5 table values, and no letter read twice</td></tr>
    <tr><td><code>PB-05</code></td><td>String-Matching Automaton</td><td>One table lookup per byte, no loops</td></tr>
    <!-- Skip-Based Matching -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Skip-Based Matching</h3></td>
    <td><code>SB-06</code></td><td>Boyer-Moore-Horspool</td><td>Starting from the end skips up to 16 bytes at a time</td></tr>
    <tr><td><code>SB-07</code></td><td>Two-Way Algorithm</td><td>Linear time and constant memory, the reason glibc uses it</td></tr>
    <tr><td><code>SB-08</code></td><td>Rare-Byte Search</td><td>How memchr with SIMD beats every textbook algorithm</td></tr>
    <!-- Rolling Hashes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Rolling Hashes</h3></td>
    <td><code>RH-09</code></td><td>Rabin-Karp</td><td>Remove a letter, add a letter, two multiplications</td></tr>
    <tr><td><code>RH-10</code></td><td>Anti-Hash Strings</td><td>The Thue-Morse string that breaks arithmetic modulo 2⁶⁴</td></tr>
    <tr><td><code>RH-11</code></td><td>Content-Defined Chunking</td><td>How backup tools find the same block after an insert</td></tr>
    <!-- Multi-Pattern Search -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Multi-Pattern Search</h3></td>
    <td><code>MP-12</code></td><td>Aho-Corasick Algorithm</td><td>10,000 words in one pass, with failure links</td></tr>
    <tr><td><code>MP-13</code></td><td>Teddy Algorithm</td><td>8 short words at once with a byte shuffle</td></tr>
    <tr><td><code>MP-14</code></td><td>Trigram Indexes</td><td>Not reading most files at all</td></tr>
    <!-- Search Tools & Unicode -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Search Tools & Unicode</h3></td>
    <td><code>ST-15</code></td><td>ripgrep</td><td>Which of these algorithms runs for which pattern</td></tr>
    <tr><td><code>ST-16</code></td><td>Unicode Matching</td><td>Searching UTF-8, ignoring case, and the match in the middle of a letter</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Search Throughput</td><td>Bytes per cycle of 7 methods on 4 texts</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Byte**: One compare that almost always fails
- [L1] **Vector**: 32 bytes checked for a rare letter
- [L2] **Shift**: How far the pattern may jump without missing anything
- [L3] **Automaton**: A state that knows how much already matches
- [L4] **Rolling hash**: A window summarized in 8 bytes
- [L5] **Tool**: grep, code search, virus and packet scanners

## Reference search
A 1 GiB log and the 16-byte pattern "connection reset" on REF-M

## Running example
The pattern ABABC in ABABABCAB, with every shift drawn
