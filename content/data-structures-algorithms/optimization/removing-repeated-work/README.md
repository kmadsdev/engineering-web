<!-- HP-04.77 | plan | S -->
# Removing Repeated Work
`HP-04.77` [Data Structures & Algorithms](../../README.md) › Problem Solving › Optimization

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Most slow programs aren't slow at anything, they do something fast far too often. The page starts at a length that is computed in every round of a loop and follows the pattern to a game that made millions of players wait for minutes.

**Needs**: [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md), [Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md). **Leads to**: [Dynamic Programming](../../algorithm-paradigms/dynamic-programming/README.md), [Precomputation & Lookup Tables](../precomputation-lookup-tables/README.md), [Profiling & Flame Graphs](../../../reliability-performance/performance-practice/profiling-flame-graphs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Detection -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Detection</h3></td>
    <td><code>DE-01</code></td><td>Call Count Profiling</td><td>A profile that shows 63,000 runs of a harmless function</td></tr>
    <tr><td><code>DE-02</code></td><td>Quadratic Scaling Curve</td><td>Twice the input, four times the wait</td></tr>
    <!-- GTA Online Loading Bug -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>GTA Online Loading Bug</h3></td>
    <td><code>GO-03</code></td><td>Quadratic Duplicate Check</td><td>1.98 billion compares, n²/2 for 63,000 items, and a hash set as the cure</td></tr>
    <tr><td><code>GO-04</code></td><td>Repeated strlen</td><td>Why reading one number looked at up to 10 MB</td></tr>
    <tr><td><code>GO-05</code></td><td>Loading Time Fix</td><td>One player's fix cut loading by about 70 %, in 2021</td></tr>
    <!-- Elimination Techniques -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Elimination Techniques</h3></td>
    <td><code>ET-06</code></td><td>Loop-Invariant Code Motion</td><td>What compilers hoist, and the call they must leave alone</td></tr>
    <tr><td><code>ET-07</code></td><td>Memoization</td><td>A memo, its memory and the hidden input that makes it lie</td></tr>
    <tr><td><code>ET-08</code></td><td>Incremental Updates</td><td>Updating a total instead of recomputing it</td></tr>
    <tr><td><code>ET-09</code></td><td>Batching</td><td>One lookup per batch instead of one per item</td></tr>
    <tr><td><code>ET-10</code></td><td>Dirty Tracking</td><td>Dirty flags, versions and early cutoff</td></tr>
    <!-- Memoization Overhead -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Memoization Overhead</h3></td>
    <td><code>MO-11</code></td><td>Recompute vs Memo Lookup</td><td>A multiplication against a miss in the memo</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Repetition Patterns</td><td>10 shapes, how each looks in a profile, and the fix</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Expression**: The same value, computed again in each round
- [L1] **Call**: Same arguments, same answer
- [L2] **Scan**: The whole input read again to find the next piece
- [L3] **Batch**: Many small questions that could be one
- [L4] **Build**: Only what changed is computed again

## Reference job
A 10 MB list with 63,000 products, parsed and checked for duplicates, on REF-M

## Running example
Loading that list the way a famous game did, then with two small changes
