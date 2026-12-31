<!-- HP-04.18 | plan | M -->
# Load Factor & Rehashing
`HP-04.18` [Data Structures & Algorithms](../../README.md) › Data Structures › Hash-Based Structures

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Empty slots are the fuel of a hash table, and growth is the bill for refilling. The page goes from the chance that one slot is free to the pause that a hundred million keys cause in a running service.

**Needs**: [Hash Maps & Sets](../hash-maps-sets/README.md), [Collision Handling](../collision-handling/README.md), [Amortized Analysis](../../asymptotic-analysis/amortized-analysis/README.md). **Leads to**: [Incremental Rehashing](../../../data-storage/in-memory-engines/incremental-rehashing/README.md), [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Factor -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Load Factor</h3></td>
    <td><code>LF-01</code></td><td>Unsuccessful Search Cost</td><td>What an empty slot is worth at 50 %, 75 % and 90 % full, derived from α</td></tr>
    <tr><td><code>LF-02</code></td><td>Maximum Load Factor</td><td>Why 87.5 % full is still fast with 16 tags per probe</td></tr>
    <tr><td><code>LF-03</code></td><td>Load Limits by Language</td><td>0.75 in Java, 6.5 per bucket in old Go, and what each one saves</td></tr>
    <tr><td><code>LF-04</code></td><td>Wasted Slots</td><td>A table that just doubled uses 44 % of its slots</td></tr>
    <!-- Table Growth -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Table Growth</h3></td>
    <td><code>TG-05</code></td><td>Rehash Steps</td><td>Allocate, reinsert and free, with the misses of each step</td></tr>
    <tr><td><code>TG-06</code></td><td>Power-of-Two Splitting</td><td>Why one more hash bit decides whether a key stays or moves by the old size</td></tr>
    <tr><td><code>TG-07</code></td><td>Cached Hash Codes</td><td>Storing 32 or 64 bits per entry to skip the string</td></tr>
    <tr><td><code>TG-08</code></td><td>Peak Memory during Resize</td><td>Three times the memory at the worst moment, and the container that was killed</td></tr>
    <!-- Deletion & Shrinking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Deletion & Shrinking</h3></td>
    <td><code>DS-09</code></td><td>Tombstone Accumulation</td><td>Insert and delete forever, and lookups slow down at constant size</td></tr>
    <tr><td><code>DS-10</code></td><td>In-Place Rehash</td><td>When a rehash into the same size is the right answer</td></tr>
    <tr><td><code>DS-11</code></td><td>Table Shrinking</td><td>Tables that never shrink, and a one-day peak that stays for months</td></tr>
    <!-- Rehash Pauses -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Rehash Pauses</h3></td>
    <td><code>RP-12</code></td><td>Incremental Rehashing</td><td>A few buckets per operation, two tables alive, and the price of every lookup</td></tr>
    <tr><td><code>RP-13</code></td><td>Extendible Hashing</td><td>Directories and small tables, so 1/1000 of the map splits at a time</td></tr>
    <tr><td><code>RP-14</code></td><td>Preallocation</td><td>with_capacity, and the bug where capacity isn't the number of slots</td></tr>
    <tr><td><code>RP-15</code></td><td>Resize Jitter</td><td>A fleet whose tables all double at 9:00, and how to spread it</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Load Limits by Implementation</td><td>Threshold, growth rule and shrink rule of 10 real tables</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Empty slot**: The place where a failed search may stop
- [L1] **Load factor**: Full slots divided by all slots
- [L2] **Rehash**: Every entry finds a new home
- [L3] **Pause**: Milliseconds in which nobody else is served
- [L4] **Memory**: Old and new table alive together
- [L5] **Fleet**: A thousand caches that hit the same threshold

## Reference table
A Swiss table growing from 2²⁰ to 2²¹ slots at 7/8 full, 16-byte entries, on REF-M

## Running example
Insert number 917,505 arrives and the table has to double
