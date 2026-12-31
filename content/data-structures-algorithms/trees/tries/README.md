<!-- HP-04.23 | plan | M -->
# Tries
`HP-04.23` [Data Structures & Algorithms](../../README.md) › Data Structures › Trees

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A trie doesn't compare keys, it spends them, a few bits per step. The page goes from one bit of an address to the forwarding table of a router with a million routes, and to the dictionary of a search engine.

**Needs**: [Strings](../../linear-structures/strings/README.md), [Bit Manipulation](../../math-bits/bit-manipulation/README.md). **Leads to**: [Routing Tables](../../../networking/routing/routing-tables/README.md), [Design Search Autocomplete](../../../system-design/easy-system-problems/design-search-autocomplete/README.md), [Suffix Arrays & Suffix Trees](../../text-algorithms/suffix-arrays-suffix-trees/README.md), [Inverted Indexes](../../../data-storage/index-types/inverted-indexes/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Digital Search -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Digital Search</h3></td>
    <td><code>DS-01</code></td><td>Key-Length Depth</td><td>4 steps for an IPv4 address by bytes, whether 10 routes or a million</td></tr>
    <tr><td><code>DS-02</code></td><td>Array-Based Nodes</td><td>256 pointers cost 2 KiB for one child, so nobody uses the plain form</td></tr>
    <!-- Node Compression -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Node Compression</h3></td>
    <td><code>NC-03</code></td><td>Radix Trees</td><td>One edge for a whole suffix removes every node with a single child</td></tr>
    <tr><td><code>NC-04</code></td><td>Bitmap Nodes</td><td>A popcount finds child number 7 without storing the empty ones</td></tr>
    <tr><td><code>NC-05</code></td><td>Adaptive Radix Tree</td><td>Four sizes of node, with 4, 16, 48 and 256 children</td></tr>
    <tr><td><code>NC-06</code></td><td>Finite-State Transducers</td><td>Shared endings, and how Lucene keeps its term dictionary small</td></tr>
    <tr><td><code>NC-07</code></td><td>Double-Array Tries</td><td>Two integers per state, used by Japanese tokenizers</td></tr>
    <!-- Longest Prefix Match -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Longest Prefix Match</h3></td>
    <td><code>LP-08</code></td><td>Overlapping Routes</td><td>10.0.0.0/8 and 10.1.0.0/16 both match, and the longer one wins</td></tr>
    <tr><td><code>LP-09</code></td><td>Linux LC-Trie</td><td>Level compression, and lookups in a handful of steps</td></tr>
    <tr><td><code>LP-10</code></td><td>DIR-24-8</td><td>2²⁴ entries spend 32 MB to answer in one or two reads</td></tr>
    <tr><td><code>LP-11</code></td><td>TCAM Lookup</td><td>The answer in one clock, its power bill and its size limit</td></tr>
    <!-- Persistent & Hardware Tries -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Persistent & Hardware Tries</h3></td>
    <td><code>PH-12</code></td><td>Hash Array Mapped Tries</td><td>Immutable maps that copy 1 path of about 6 nodes</td></tr>
    <tr><td><code>PH-13</code></td><td>Page Tables</td><td>4 levels of 9 bits, walked by the processor</td></tr>
    <!-- Trie Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Trie Limits</h3></td>
    <td><code>TL-14</code></td><td>Long Common Prefixes</td><td>URLs that share 40 bytes and then differ</td></tr>
    <tr><td><code>TL-15</code></td><td>512K Route Limit</td><td>The forwarding tables that outgrew their chips in August 2014</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Memory per Key</td><td>Plain, radix, ART, FST and hash table on the two reference sets</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit or byte**: One piece of the key chooses one child
- [L1] **Node**: A bitmap, 4 to 256 children, or a compressed edge
- [L2] **Path**: Key length decides the depth, not the number of keys
- [L3] **Dictionary**: Shared prefixes, and in automata shared endings
- [L4] **Router**: Longest matching prefix, millions of times per second
- [L5] **Search box**: All completions under one node

## Reference sets
1,000,000 IPv4 routes and 500,000 words, on REF-M

## Running example
The address 10.1.2.3 is matched against 4 routes, and "car" against "cart" and "care"
