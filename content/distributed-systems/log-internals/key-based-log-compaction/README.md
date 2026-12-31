<!-- AD-08.98 | plan | M -->
# Key-Based Log Compaction
`AD-08.98` [Distributed Systems](../../README.md) › Messaging › Log Internals

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A customer's address changed 30 times, and only the last one matters. A background thread copies the log without the 29 others and keeps every offset as it was. The page runs that thread over ten records, sizes its memory for 20 million customers, and follows a delete that must stay visible long enough.

**Needs**: [Log Segments & Offsets](../log-segments-offsets/README.md). **Leads to**: [Compaction](../../../data-storage/engine-internals/compaction/README.md), [Tombstones](../../../data-storage/document-wide-column-engines/tombstones/README.md), [Stream Engines (Flink, Kafka Streams)](../../../data-engineering/stream-processing/stream-engines/README.md), [Retention & Replay](../../delivery-guarantees/retention-replay/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Compaction Pass -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Compaction Pass</h3></td>
    <td><code>CP-01</code></td><td>Record Elimination</td><td>One pass by hand, with the offsets that stay</td></tr>
    <tr><td><code>CP-02</code></td><td>Log Head & Tail</td><td>Which part is untouched and why duplicates are still normal</td></tr>
    <tr><td><code>CP-03</code></td><td>Cleaner Offset Map</td><td>How many keys fit in 128 MB, and what happens beyond</td></tr>
    <tr><td><code>CP-04</code></td><td>Cleaning Triggers</td><td>Dirty ratio, lag limits and the segment that is never cleaned</td></tr>
    <tr><td><code>CP-05</code></td><td>Compaction I/O</td><td>Bytes read and written to keep 10 GB clean, computed</td></tr>
    <!-- Deletes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Deletes</h3></td>
    <td><code>DE-06</code></td><td>Tombstones</td><td>How a tombstone removes customer 42</td></tr>
    <tr><td><code>DE-07</code></td><td>delete.retention.ms</td><td>The reader that was away and keeps a ghost</td></tr>
    <tr><td><code>DE-08</code></td><td>Data Erasure Requests</td><td>What a privacy law needs that compaction doesn't promise</td></tr>
    <!-- Guarantees -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Guarantees</h3></td>
    <td><code>GU-09</code></td><td>Latest-Value Guarantee</td><td>Every key's last value, but not one moment in time</td></tr>
    <tr><td><code>GU-10</code></td><td>__consumer_offsets & Changelog Topics</td><td>Two topics in every cluster that live from this</td></tr>
    <tr><td><code>GU-11</code></td><td>Ordering Under Compaction</td><td>What stays true and what disappears</td></tr>
    <tr><td><code>GU-12</code></td><td>Log vs LSM Compaction</td><td>Same word, other goal, in two lines and a link</td></tr>
    <!-- Failure Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Failure Cases</h3></td>
    <td><code>FC-13</code></td><td>Dead Log Cleaner</td><td>An offsets topic of hundreds of gigabytes, and the metric for it</td></tr>
    <tr><td><code>FC-14</code></td><td>Null Keys</td><td>Why the broker refuses them</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>A cleaner for a list of records</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Record**: A key with a value, or with nothing
- [L1] **Map**: 24 bytes per key in the cleaner's memory
- [L2] **Segment**: Copied without the records that lost
- [L3] **Partition**: A clean part, a dirty part and an active end
- [L4] **Topic**: The newest state of every key
- [L5] **System**: Tables and caches rebuilt from the log

## Reference topic
customer profiles of REF-SHOP, 20 M keys, 500 B each, 12 partitions, 128 MB of cleaner memory, deletes kept 24 h

## Running example
Customer 42 changes her address three times and then deletes her account
