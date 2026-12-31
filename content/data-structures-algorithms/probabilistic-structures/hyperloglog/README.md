<!-- HP-04.32 | plan | M -->
# HyperLogLog
`HP-04.32` [Data Structures & Algorithms](../../README.md) › Data Structures › Probabilistic Structures

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

If someone tells you they saw ten heads in a row, you can guess how long they were tossing coins. The page goes from the zeros at the start of one hash to the dashboards that count unique users over months, by keeping nothing but the longest run.

**Needs**: [Hash Functions](../../hash-based-structures/hash-functions/README.md), [Bit Manipulation](../../math-bits/bit-manipulation/README.md). **Leads to**: [Quantile Sketches (t-digest)](../quantile-sketches/README.md), [Metric Cardinality](../../../reliability-performance/monitoring-practice/metric-cardinality/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Probabilistic Counting -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Probabilistic Counting</h3></td>
    <td><code>PC-01</code></td><td>Leading Zeros</td><td>Why seeing 20 of them suggests a million different items</td></tr>
    <tr><td><code>PC-02</code></td><td>Duplicate Insensitivity</td><td>The property that makes it count distinct</td></tr>
    <tr><td><code>PC-03</code></td><td>Register Selection</td><td>14 bits choose one of 16,384 registers, 50 bits toss the coins</td></tr>
    <!-- Cardinality Estimation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cardinality Estimation</h3></td>
    <td><code>CE-04</code></td><td>Harmonic Mean</td><td>Why one lucky register must not ruin the estimate</td></tr>
    <tr><td><code>CE-05</code></td><td>Standard Error</td><td>1.04 / √m, so halving the error costs four times the memory</td></tr>
    <tr><td><code>CE-06</code></td><td>Linear Counting</td><td>Small counts read the empty registers, below about 40,000</td></tr>
    <tr><td><code>CE-07</code></td><td>Bias Correction</td><td>The bias Google measured and corrected in HLL++</td></tr>
    <!-- Register Encoding -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Register Encoding</h3></td>
    <td><code>RE-08</code></td><td>Sparse Representation</td><td>How Redis stores a small sketch in a few hundred bytes</td></tr>
    <tr><td><code>RE-09</code></td><td>4-Bit & 3-Bit Registers</td><td>Offsets from a common base, and the overflow list</td></tr>
    <tr><td><code>RE-10</code></td><td>Branch-Free Update</td><td>Count leading zeros, compare, store</td></tr>
    <!-- Set Operations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Set Operations</h3></td>
    <td><code>SO-11</code></td><td>Lossless Union</td><td>Merging without double counting, exact to the bit</td></tr>
    <tr><td><code>SO-12</code></td><td>Intersection Error</td><td>The error of the big set swallows the small answer</td></tr>
    <tr><td><code>SO-13</code></td><td>Theta Sketches</td><td>Keeping real hash values when overlaps matter</td></tr>
    <!-- Sketches in Analytics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Sketches in Analytics</h3></td>
    <td><code>SA-14</code></td><td>Distinct Count Rollups</td><td>Why 7 daily unique counts don't sum to a week</td></tr>
    <tr><td><code>SA-15</code></td><td>Sketch Compatibility</td><td>Changing either one orphans years of stored sketches</td></tr>
    <tr><td><code>SA-16</code></td><td>Privacy & Manipulation</td><td>What a sketch leaks, and how chosen inputs fake a crowd</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Error by Sketch Size</td><td>Memory, standard error and 99 % range from 1 KiB to 64 KiB</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Leading zero**: One coin toss per bit of the hash
- [L1] **Register**: 6 bits that remember the longest run
- [L2] **Average**: 16,384 bad guesses become one good one
- [L3] **Merge**: The larger of two registers, nothing else
- [L4] **Database**: COUNT(DISTINCT) that fits in a row
- [L5] **Company**: Unique users per day, week and country

## Reference sketch
16,384 registers of 6 bits, 12 KiB, 64-bit hashes, standard error 0.81 %

## Running example
Eight visitor ids go into 4 registers, and the estimate is worked out by hand
