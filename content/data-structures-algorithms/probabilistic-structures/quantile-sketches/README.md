<!-- HP-04.33 | plan | M -->
# Quantile Sketches (t-digest)
`HP-04.33` [Data Structures & Algorithms](../../README.md) › Data Structures › Probabilistic Structures

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A median needs order, order needs all the data, and nobody can keep all the data. The page goes from one latency sample to the percentiles on every dashboard of a company, and explains which of the four main methods is wrong in which way.

**Needs**: [Randomized Algorithms](../../algorithm-paradigms/randomized-algorithms/README.md), [Merge Sort](../../sorting-selection/merge-sort/README.md). **Leads to**: [Two Heaps](../../coding-patterns/two-heaps/README.md), [Reservoir Sampling](../../math-bits/reservoir-sampling/README.md), [Telemetry Downsampling](../../../iot-edge/edge-processing/telemetry-downsampling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Quantile Error -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Quantile Error</h3></td>
    <td><code>QE-01</code></td><td>Rank Error vs Value Error</td><td>Off by 1 % of positions can mean 2 s instead of 200 ms</td></tr>
    <tr><td><code>QE-02</code></td><td>Averaging Percentiles</td><td>Two hosts, two p99s and the true one, computed</td></tr>
    <tr><td><code>QE-03</code></td><td>Exact Quantile Lower Bound</td><td>The lower bound for one pass over the data</td></tr>
    <!-- Quantile Algorithms -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Quantile Algorithms</h3></td>
    <td><code>QA-04</code></td><td>t-digest</td><td>Small clusters at the ends, big ones in the middle</td></tr>
    <tr><td><code>QA-05</code></td><td>t-digest Scale Function</td><td>How an arcsine decides the size of each cluster</td></tr>
    <tr><td><code>QA-06</code></td><td>KLL Sketch</td><td>Throwing away every second item with a coin, with a proof</td></tr>
    <tr><td><code>QA-07</code></td><td>DDSketch</td><td>Buckets that grow by 2 %, and never more than 1 % off in value</td></tr>
    <tr><td><code>QA-08</code></td><td>HdrHistogram</td><td>Two digits of precision, and a bucket found by shifting bits</td></tr>
    <!-- Sketch Overhead -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Sketch Overhead</h3></td>
    <td><code>SO-09</code></td><td>Insert Cost</td><td>Buffer and sort, or one logarithm, or one shift</td></tr>
    <tr><td><code>SO-10</code></td><td>Bucket Count</td><td>1,036 buckets cover nine decades, 1 ns to 1 s, at 1 % accuracy</td></tr>
    <!-- Mergeability & Accuracy -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Mergeability & Accuracy</h3></td>
    <td><code>MA-11</code></td><td>Insertion Order Dependence</td><td>t-digest gives another answer, a histogram doesn't</td></tr>
    <tr><td><code>MA-12</code></td><td>t-digest Worst Case</td><td>Why it has no guarantee, and the sequence that shows it</td></tr>
    <tr><td><code>MA-13</code></td><td>Histogram Interpolation Error</td><td>How interpolation invents a p99 that nobody measured</td></tr>
    <tr><td><code>MA-14</code></td><td>Coordinated Omission</td><td>The slow requests that the load tool never sent</td></tr>
    <!-- High-Cardinality Percentiles -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>High-Cardinality Percentiles</h3></td>
    <td><code>HC-15</code></td><td>Per-Customer Percentiles</td><td>A million sketches, and what each byte costs</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Quantile Sketch Comparison</td><td>Error type, size, insert time and merge behavior of 6 methods</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Sample**: One latency, 8 bytes that can't be kept
- [L1] **Rank**: The position in an order that is never built
- [L2] **Bucket or centroid**: A mean and a count that stand for thousands
- [L3] **Sketch**: A few kilobytes per time window
- [L4] **Merge**: 1000 hosts, 60 minutes, one answer
- [L5] **Dashboard**: A promise to customers, checked every minute

## Reference stream
1,000,000,000 latencies from 1 µs to 100 s, target p50, p99 and p99.9

## Running example
Twelve response times are squeezed into 5 centroids and the p90 is read back
