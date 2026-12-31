<!-- HP-04.02 | plan | S -->
# Best, Average & Worst Case
`HP-04.02` [Data Structures & Algorithms](../../README.md) › Complexity › Asymptotic Analysis

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One algorithm has many running times, because the input decides which branches run. The page goes from a single early exit to an attacker who picks the input, and shows why an average is a claim about a distribution and not about the code.

**Needs**: [Big O, Omega & Theta](../big-o-omega-theta/README.md). **Leads to**: [Quicksort & Quickselect](../../sorting-selection/quicksort-quickselect/README.md), [Hash Functions](../../hash-based-structures/hash-functions/README.md), [Randomized Algorithms](../../algorithm-paradigms/randomized-algorithms/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Input Dependence -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Input Dependence</h3></td>
    <td><code>ID-01</code></td><td>Early Exit</td><td>Where the spread comes from, a search costs 1 or 1,000,000 compares</td></tr>
    <tr><td><code>ID-02</code></td><td>Cases vs Bounds</td><td>A worst case also has a big O, a big Omega and a Theta</td></tr>
    <!-- Average-Case Analysis -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Average-Case Analysis</h3></td>
    <td><code>AC-03</code></td><td>Input Distributions</td><td>(n + 1)/2 compares, but only if every position is equally likely</td></tr>
    <tr><td><code>AC-04</code></td><td>Expected Running Time</td><td>Why coins tossed in the code beat luck in the data</td></tr>
    <tr><td><code>AC-05</code></td><td>Smoothed Analysis</td><td>Why the simplex method is fast although its worst case is exponential</td></tr>
    <!-- Adversarial Inputs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Adversarial Inputs</h3></td>
    <td><code>AV-06</code></td><td>Quicksort Killer Sequences</td><td>McIlroy's 1999 adversary builds it while the sort is running</td></tr>
    <tr><td><code>AV-07</code></td><td>User-Controlled Keys</td><td>Average-case code behind a public endpoint is worst-case code</td></tr>
    <!-- Latency & Guarantees -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Latency & Guarantees</h3></td>
    <td><code>LG-08</code></td><td>Tail Latency</td><td>One slow call in 1000 is hit by about half of the pages that make 700 calls</td></tr>
    <tr><td><code>LG-09</code></td><td>Worst-Case Execution Time</td><td>Why an airbag controller prefers a slower, flat algorithm</td></tr>
    <tr><td><code>LG-10</code></td><td>Hybrid Algorithms</td><td>Introsort watches its own depth and changes algorithm</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Complexity by Case</td><td>Best, average, worst and the input that causes each, for 12 algorithms</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Branch**: An early exit taken at step 1 or at step n
- [L1] **Input**: One array, one running time
- [L2] **Distribution**: All arrays with a probability on each
- [L3] **Adversary**: Someone who reads your code and sends the array
- [L4] **Percentile**: What a million requests feel, p50 to p99.9

## Reference function
Linear search and median-of-3 quicksort over 1,000,000 keys, with 4 input orders

## Running example
The same sort receives random, sorted, all-equal and hostile input
