<!-- HP-04.58 | plan | L -->
# Compression (Huffman, LZ77)
`HP-04.58` [Data Structures & Algorithms](../../README.md) › Algorithms › Text Algorithms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Compression removes what the receiver could have guessed. The page goes from a symbol that costs 1.1 bits to formats that carry most of the web's text, decoding at gigabytes per second and failing in memorable ways.

**Needs**: [Greedy Algorithms](../../algorithm-paradigms/greedy-algorithms/README.md), [Heaps & Priority Queues](../../trees/heaps-priority-queues/README.md), [Strings](../../linear-structures/strings/README.md). **Leads to**: [Response Compression (gzip, Brotli, zstd)](../../../apis-backend/http-messages/response-compression/README.md), [Columnar Compression](../../../data-engineering/warehouse-internals/columnar-compression/README.md), [Suffix Arrays & Suffix Trees](../suffix-arrays-suffix-trees/README.md), [Packfiles & Delta Compression](../../../engineering-craft/git-internals/packfiles-delta-compression/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Information Theory -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Information Theory</h3></td>
    <td><code>IT-01</code></td><td>Entropy</td><td>Bits per symbol for "abracadabra", computed, and what it assumes</td></tr>
    <tr><td><code>IT-02</code></td><td>Counting Argument</td><td>No compressor shrinks everything, proved in two sentences</td></tr>
    <!-- Entropy Coding -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Entropy Coding</h3></td>
    <td><code>EC-03</code></td><td>Huffman Coding</td><td>Joining the two rarest, and why that's optimal</td></tr>
    <tr><td><code>EC-04</code></td><td>Canonical Huffman Codes</td><td>Sending only the lengths, and rebuilding the rest</td></tr>
    <tr><td><code>EC-05</code></td><td>Table-Driven Decoding</td><td>11 bits in, symbols out, no walk through a tree</td></tr>
    <tr><td><code>EC-06</code></td><td>Arithmetic & Range Coding</td><td>Fractions of a bit, for a symbol that is 99 % likely</td></tr>
    <tr><td><code>EC-07</code></td><td>Asymmetric Numeral Systems (ANS)</td><td>One integer as a stack of symbols, at the speed of Huffman</td></tr>
    <!-- Dictionary Coding -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Dictionary Coding</h3></td>
    <td><code>DC-08</code></td><td>LZ77</td><td>Distance and length, and copies that overlap themselves</td></tr>
    <tr><td><code>DC-09</code></td><td>Match Finding</td><td>Hash of 4 bytes, chains, and how levels 1 to 19 spend their time</td></tr>
    <tr><td><code>DC-10</code></td><td>Lazy and Optimal Parsing</td><td>Why the longest match isn't always the cheapest</td></tr>
    <tr><td><code>DC-11</code></td><td>Wild Copies</td><td>Why fast decoders write up to 16 bytes past the end on purpose</td></tr>
    <!-- Compression Formats -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Compression Formats</h3></td>
    <td><code>CF-12</code></td><td>DEFLATE</td><td>A 32 KiB window, matches of 3 to 258 bytes, two code trees</td></tr>
    <tr><td><code>CF-13</code></td><td>LZ4</td><td>A token byte, no entropy coding, and gigabytes per second</td></tr>
    <tr><td><code>CF-14</code></td><td>Zstandard</td><td>Separate streams, FSE tables and windows of megabytes</td></tr>
    <tr><td><code>CF-15</code></td><td>Shared Dictionaries</td><td>A 400-byte JSON that shrinks only with a shared past</td></tr>
    <tr><td><code>CF-16</code></td><td>Preprocessing Filters</td><td>Deltas, byte shuffling and the Burrows-Wheeler detour</td></tr>
    <!-- Format Selection -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Format Selection</h3></td>
    <td><code>FS-17</code></td><td>Ratio vs Speed</td><td>When compressing is faster than sending, solved for 3 links</td></tr>
    <tr><td><code>FS-18</code></td><td>Random Access</td><td>Independent blocks, seek tables and their price in ratio</td></tr>
    <!-- Compression Failures -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Compression Failures</h3></td>
    <td><code>CO-19</code></td><td>Zip Bombs</td><td>42 KB that unpack to 4.5 PB, and the limits to set</td></tr>
    <tr><td><code>CO-20</code></td><td>libwebp Vulnerability (CVE-2023-4863)</td><td>A Huffman table one entry too big, on billions of devices</td></tr>
    <tr><td><code>CO-21</code></td><td>CRIME Attack</td><td>Secrets beside chosen text, and how length alone leaked cookies</td></tr>
    <tr><td><code>CO-22</code></td><td>Incompressible Data</td><td>Encrypted data, videos and wasted cores</td></tr>
    <!-- Storage Tiering -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Storage Tiering</h3></td>
    <td><code>ST-23</code></td><td>Hot & Cold Data Compression</td><td>Different levels by age, and what 10 % means on a petabyte</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-24</code></td><td>Compression Format Comparison</td><td>Window, entropy coder, ratio and speed of 8 compressors</td></tr>
    <tr><td><code>RF-25</code></td><td>Glossary</td><td>Entropy, literal, match, window and prefix code</td></tr>
    <tr><td><code>RF-26</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Probability**: A symbol seen half of the time deserves 1 bit
- [L1] **Code**: Short words for common symbols, none a prefix of another
- [L2] **Match**: "Copy 4 bytes from 7 bytes ago"
- [L3] **Window**: How far back the decoder remembers
- [L4] **Block**: Tables, literals and matches with their own headers
- [L5] **Format**: gzip, PNG, Zstandard and their checksums
- [L6] **Fleet**: Petabytes and network links that got smaller overnight

## Reference data
"abracadabra", a 1 MiB JSON log and a 1 GiB database page set, with DEFLATE, LZ4 and Zstandard on REF-M

## Running example
The word "abracadabra" is coded in 23 bits by Huffman, then with one match by LZ77
