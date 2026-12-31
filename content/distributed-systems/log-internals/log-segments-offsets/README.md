<!-- AD-08.96 | plan | M -->
# Log Segments & Offsets
`AD-08.96` [Distributed Systems](../../README.md) › Messaging › Log Internals

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A partition is a folder. In it lie files of 1 GiB that are only ever appended to, and beside each a tiny index with one entry for every 4 KiB. The page decodes the first bytes of such a file, finds one offset by hand, and lets the broker lose power in the middle of a batch.

**Needs**: [Log-Based Streaming](../../messaging-models/log-based-streaming/README.md), [Binary Search](../../../data-structures-algorithms/algorithm-paradigms/binary-search/README.md). **Leads to**: [In-Sync Replicas & the High Watermark](../in-sync-replicas-the-high-watermark/README.md), [Key-Based Log Compaction](../key-based-log-compaction/README.md), [Zero-Copy Transfer (sendfile)](../../../operating-systems-virtualization/input-output/zero-copy-transfer/README.md), [Memtables & SSTables](../../../data-storage/engine-internals/memtables-sstables/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Record Format -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Record Format</h3></td>
    <td><code>RE-01</code></td><td>Record Batch Header</td><td>Every field of a record batch, decoded from a real file</td></tr>
    <tr><td><code>RE-02</code></td><td>Record Encoding (Varints, Deltas)</td><td>How deltas and varints shrink offset and time</td></tr>
    <tr><td><code>RE-03</code></td><td>Batch CRC</td><td>What it covers, who checks it and what a flipped bit causes</td></tr>
    <!-- Offset Lookup -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Offset Lookup</h3></td>
    <td><code>OL-04</code></td><td>Base Offset Search</td><td>Binary search over base offsets</td></tr>
    <tr><td><code>OL-05</code></td><td>Sparse Offset Index</td><td>A sparse index of 2 MiB for 1 GiB, computed</td></tr>
    <tr><td><code>OL-06</code></td><td>Segment Scan & Transfer</td><td>The last scan, and the bytes sent without a copy</td></tr>
    <tr><td><code>OL-07</code></td><td>Time Index</td><td>The time index and its rules for late timestamps</td></tr>
    <!-- Segment Lifecycle -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Segment Lifecycle</h3></td>
    <td><code>SL-08</code></td><td>Segment Rolling</td><td>Size, time and a full index as three reasons for a new file</td></tr>
    <tr><td><code>SL-09</code></td><td>Segment Deletion</td><td>Why data stays longer than the retention says</td></tr>
    <tr><td><code>SL-10</code></td><td>Crash Recovery</td><td>What the restart scans, cuts and rebuilds</td></tr>
    <tr><td><code>SL-11</code></td><td>File Handles & Memory Maps</td><td>File handles, memory maps and restart time</td></tr>
    <tr><td><code>SL-12</code></td><td>Tiered Segments</td><td>What stays local and how a fetch finds the rest</td></tr>
    <!-- Offset Semantics -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Offset Semantics</h3></td>
    <td><code>OS-13</code></td><td>Offset Gaps</td><td>Why offset difference isn't a count of records</td></tr>
    <tr><td><code>OS-14</code></td><td>Start, Committed, High-Watermark & End Offsets</td><td>Four positions that tools print, and what they mean</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>A reader for segment files in 80 lines</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Record**: Varint lengths and deltas, a few bytes of overhead
- [L1] **Batch**: A 61-byte header with one checksum for all records
- [L2] **Index entry**: 8 bytes that point into the file
- [L3] **Segment**: 1 GiB named after its first offset
- [L4] **Partition**: A folder with a row of segments
- [L5] **Broker**: Thousands of open files after a restart

## Reference partition
clickstream partition 12, 1.8 MB/s at peak, segments of 1 GiB, index entry every 4,096 bytes, 7 days

## Running example
The fetch for offset 5,000,000, from the file name to the bytes on the wire
