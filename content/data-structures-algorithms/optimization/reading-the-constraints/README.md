<!-- HP-04.76 | plan | S -->
# Reading the Constraints
`HP-04.76` [Data Structures & Algorithms](../../README.md) › Problem Solving › Optimization

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A computer does about a billion simple steps per second, and that sentence decides most designs. The page takes one problem, computes which running times fit into its limit, and applies the same arithmetic to a service that must answer in 50 ms.

**Needs**: [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md). **Leads to**: [Starting from Brute Force](../../working-method/starting-from-brute-force/README.md), [Latency Numbers](../../../system-design/capacity-estimation/latency-numbers/README.md), [Clarifying Inputs & Edge Cases](../../working-method/clarifying-inputs-edge-cases/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Operation Budget -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operation Budget</h3></td>
    <td><code>OB-01</code></td><td>Steps & Cache Misses per Second</td><td>A billion steps or ten million misses, and why the two differ by 100</td></tr>
    <tr><td><code>OB-02</code></td><td>Input Size to Complexity</td><td>20 allows 2ⁿ, 500 allows n³, 200,000 rules out n²</td></tr>
    <tr><td><code>OB-03</code></td><td>Quadratic Infeasibility</td><td>20 billion pairs of 200,000 orders need over 5 s, at one pair per cycle</td></tr>
    <!-- Implicit Constraints -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Implicit Constraints</h3></td>
    <td><code>IC-04</code></td><td>Small Value Ranges</td><td>Amounts up to 10,000 make a table instead of a sort</td></tr>
    <tr><td><code>IC-05</code></td><td>Memory Limit</td><td>How many 4-byte cells fit in 256 MB, and which table is impossible</td></tr>
    <tr><td><code>IC-06</code></td><td>Combined Limits</td><td>n × q queries, and when to answer them in another order</td></tr>
    <tr><td><code>IC-07</code></td><td>Missing Constraints</td><td>Questions that extract one, and a safe assumption</td></tr>
    <!-- Duplicate Totals Problem -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Duplicate Totals Problem</h3></td>
    <td><code>DT-08</code></td><td>Candidate Solutions</td><td>Pairs, sort, hash set and bitmap against the limits, with steps and bytes</td></tr>
    <!-- Service Constraints -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Service Constraints</h3></td>
    <td><code>SC-09</code></td><td>Latency Budget</td><td>50 ms at 2,000 requests per second, divided into steps, misses and calls</td></tr>
    <tr><td><code>SC-10</code></td><td>Bottleneck Resource</td><td>Memory, time or bandwidth at ten times the data</td></tr>
    <tr><td><code>SC-11</code></td><td>Comair Crew System Failure</td><td>The 32,768th change met a limit nobody had written down, 2004</td></tr>
    <!-- Estimation Errors -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Estimation Errors</h3></td>
    <td><code>EE-12</code></td><td>Hidden Constants</td><td>Constants of 50, slow input parsing and a cold start</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Running Time by Input Size</td><td>8 growth rates, 7 sizes, computed for REF-M</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cycle**: 3.7 billion per second
- [L1] **Step**: One to a hundred cycles, by where the data lies
- [L2] **Budget**: Steps that fit into the limit
- [L3] **Growth rate**: The slowest one that still fits
- [L4] **Service**: Requests, cores and a deadline instead of one input

## Reference limit
200,000 orders, 1 second, 256 MB, on one core of REF-M at 3.7 GHz

## Running example
Finding two orders with equal totals inside those limits, in four attempts
