<!-- HP-04.62 | plan | S -->
# Reservoir Sampling
`HP-04.62` [Data Structures & Algorithms](../../README.md) › Algorithms › Math & Bits

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Keep the first ones, then let every newcomer fight for a place with a fair chance. The page goes from one random number per item to a method that skips millions of items, and to the statistics behind a database's query plans.

**Needs**: [Randomized Algorithms](../../algorithm-paradigms/randomized-algorithms/README.md). **Leads to**: [Quantile Sketches (t-digest)](../../probabilistic-structures/quantile-sketches/README.md), [Trace Sampling](../../../reliability-performance/monitoring-practice/trace-sampling/README.md), [Query Planner & Statistics](../../../data-storage/query-performance/query-planner-statistics/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Uniformity -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Uniformity</h3></td>
    <td><code>UN-01</code></td><td>Inclusion Probability</td><td>The i-th item enters with k/i, and early and late items end up equal</td></tr>
    <tr><td><code>UN-02</code></td><td>Worked Example</td><td>Two of five by hand, with all probabilities as fractions</td></tr>
    <tr><td><code>UN-03</code></td><td>Off-by-One Bias</td><td>The usual bug, and a test that finds it</td></tr>
    <!-- Skip-Based Sampling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Skip-Based Sampling</h3></td>
    <td><code>SB-04</code></td><td>Expected Replacements</td><td>About 1,611 for 100 of a billion, against a billion random numbers</td></tr>
    <tr><td><code>SB-05</code></td><td>Algorithm L</td><td>Drawing the length of the next jump</td></tr>
    <tr><td><code>SB-06</code></td><td>I/O Bound</td><td>Lines whose end is unknown must still be read</td></tr>
    <!-- Sampling Variants -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Sampling Variants</h3></td>
    <td><code>SV-07</code></td><td>Weighted Sampling</td><td>One key per item, u^(1/w), and a heap of the largest</td></tr>
    <tr><td><code>SV-08</code></td><td>Distributed Sampling</td><td>Merging by weight, not by halves</td></tr>
    <tr><td><code>SV-09</code></td><td>Time-Decayed Sampling</td><td>Samples that forget, for questions about the last hour only</td></tr>
    <!-- Databases & Metrics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Databases & Metrics</h3></td>
    <td><code>DM-10</code></td><td>PostgreSQL ANALYZE</td><td>30,000 rows chosen in two stages, whatever the table size</td></tr>
    <tr><td><code>DM-11</code></td><td>Reservoir Percentiles</td><td>Why a metrics library reported yesterday's latency</td></tr>
    <tr><td><code>DM-12</code></td><td>Rare Event Loss</td><td>100 of a billion will miss an error that happened 1000 times</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Sampling Method Comparison</td><td>Random numbers, memory and bias of 5 methods</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Draw**: One random number decides about one item
- [L1] **Slot**: A place in the sample that can be lost
- [L2] **Stream**: An end that nobody announces
- [L3] **Skip**: How many items can be ignored without looking
- [L4] **Statistics**: Row samples that steer a planner

## Reference stream
1,000,000,000 log lines of unknown count, sample of 100

## Running example
Two winners are drawn from 5 people who arrive one by one
