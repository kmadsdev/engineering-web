<!-- HP-04.78 | plan | M -->
# Precomputation & Lookup Tables
`HP-04.78` [Data Structures & Algorithms](../../README.md) › Problem Solving › Optimization

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

If there are only 256 possible questions, answer them all once. The page goes from a table of 256 checksums to one of the most expensive mistakes in computing, five missing entries in a processor's table.

**Needs**: [Time vs Space Trade-offs](../../asymptotic-analysis/time-vs-space-trade-offs/README.md). **Leads to**: [Dynamic Programming](../../algorithm-paradigms/dynamic-programming/README.md), [Prefix Sums](../../coding-patterns/prefix-sums/README.md), [Cache-Friendly Layouts](../cache-friendly-layouts/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Table Construction -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Table Construction</h3></td>
    <td><code>TC-01</code></td><td>CRC-32 Tables</td><td>From 8 steps per byte to 1 load, with 256 entries</td></tr>
    <tr><td><code>TC-02</code></td><td>Slicing-by-8</td><td>Eight tables at once, and the instruction that ended the race</td></tr>
    <tr><td><code>TC-03</code></td><td>Compile-Time vs Runtime Tables</td><td>Compiler, start-up or first use, with binary size and boot time</td></tr>
    <tr><td><code>TC-04</code></td><td>Table Decomposition</td><td>Two tables of 65,536 instead of one of 4 billion</td></tr>
    <!-- Table Payoff -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Table Payoff</h3></td>
    <td><code>TP-05</code></td><td>Break-Even Count</td><td>How many questions until the table has paid for itself</td></tr>
    <tr><td><code>TP-06</code></td><td>Interpolated Tables</td><td>Sine from 256 points and a straight line, with its error</td></tr>
    <tr><td><code>TP-07</code></td><td>Magic Bitboards</td><td>How chess engines index attacks with one multiplication</td></tr>
    <!-- Tables in Attacks -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tables in Attacks</h3></td>
    <td><code>TA-08</code></td><td>Rainbow Tables</td><td>Answers for attackers, and why 16 random bytes per password end them</td></tr>
    <tr><td><code>TA-09</code></td><td>Cache-Timing Attacks</td><td>AES keys recovered from which table lines were touched</td></tr>
    <!-- Wrong & Stale Tables -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Wrong & Stale Tables</h3></td>
    <td><code>WS-10</code></td><td>Pentium FDIV Bug</td><td>5 missing of 1,066 used cells, and a bill of 475 million dollars</td></tr>
    <tr><td><code>WS-11</code></td><td>Stale Reference Tables</td><td>Tables of time zones, taxes and routes that expire</td></tr>
    <!-- Batch Precomputation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Batch Precomputation</h3></td>
    <td><code>BP-12</code></td><td>Nightly Precomputation</td><td>Work for users who never come, computed</td></tr>
    <tr><td><code>BP-13</code></td><td>Query Quantization</td><td>Tiles, buckets and cached answers for nearby queries</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Table vs Formula</td><td>Bytes, cycles and break-even for 8 functions</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Entry**: One answer, written down in advance
- [L1] **Table**: All answers for one byte of input
- [L2] **Cache**: The table has to live near the processor
- [L3] **Compile time**: Computed on the developer's machine
- [L4] **Silicon**: A table inside the divider of a processor
- [L5] **Fleet**: Answers for a whole night of questions

## Reference tables
CRC-32 with 1 KiB and 8 KiB of tables, over 1 GiB of data on REF-M

## Running example
The checksum of the 9 bytes "123456789", bit by bit and then byte by byte
