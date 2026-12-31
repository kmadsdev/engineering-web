<!-- HP-04.83 | plan | S -->
# Starting from Brute Force
`HP-04.83` [Data Structures & Algorithms](../../README.md) › Problem Solving › Working Method

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A program that tries everything is easy to believe, and that makes it useful long after a faster one exists. The page follows one problem from all pairs to a single pass and shows teams that test every possible input of a function, because four billion isn't many.

**Needs**: [Reading the Constraints](../../optimization/reading-the-constraints/README.md). **Leads to**: [Removing Repeated Work](../../optimization/removing-repeated-work/README.md), [Search Pruning](../../optimization/search-pruning/README.md), [Property-Based Testing](../../../engineering-craft/test-techniques/property-based-testing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Exhaustive Enumeration -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Exhaustive Enumeration</h3></td>
    <td><code>EE-01</code></td><td>Candidate Generation & Checking</td><td>Turning a question into two loops you can trust</td></tr>
    <tr><td><code>EE-02</code></td><td>Quadratic Baseline</td><td>500 billion pairs, about 2 minutes at 3.7 billion per second</td></tr>
    <!-- Redundancy Analysis -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Redundancy Analysis</h3></td>
    <td><code>RA-03</code></td><td>Repeated Subqueries</td><td>The lowest price so far, asked a million times</td></tr>
    <tr><td><code>RA-04</code></td><td>Single-Pass Solution</td><td>From all pairs to one pass, one removed repetition at a time</td></tr>
    <tr><td><code>RA-05</code></td><td>Loop Inversion</td><td>Fixing the sale instead of the purchase shows the solution</td></tr>
    <!-- Reference Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference Implementation</h3></td>
    <td><code>RI-06</code></td><td>Differential Testing</td><td>A thousand tiny random cases find the bug that thinking missed</td></tr>
    <tr><td><code>RI-07</code></td><td>Test Case Shrinking</td><td>From 40 numbers to the 3 that matter</td></tr>
    <!-- Feasible Brute Force -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Feasible Brute Force</h3></td>
    <td><code>FB-08</code></td><td>Exhaustive Float Testing</td><td>2³² inputs are seconds of work for a one-argument function</td></tr>
    <tr><td><code>FB-09</code></td><td>Small Fixed Inputs</td><td>Ten items, 3.6 million orders, and nobody waiting</td></tr>
    <tr><td><code>FB-10</code></td><td>Linear Scan vs Index</td><td>A vectorized look at 100 rows against an index</td></tr>
    <!-- Brute-Force Industries -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Brute-Force Industries</h3></td>
    <td><code>BF-11</code></td><td>DES Cracker</td><td>56 bits, broken in 56 hours by a machine under 250,000 dollars, 1998</td></tr>
    <tr><td><code>BF-12</code></td><td>Mining & Password Cracking</td><td>Brute force as an industry, in guesses per joule</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Search Space Sizes</td><td>Candidates per second by cost of the check, on 1 to 100 cores</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Candidate**: One possible answer and a check
- [L1] **Enumeration**: All of them, in any order, exactly once
- [L2] **Waste**: What two candidates compute in common
- [L3] **Oracle**: A slow program that judges a fast one
- [L4] **Hardware**: A billion candidates per second and core

## Reference problem
Best day to buy and best day to sell in 1,000,000 daily prices of 4 bytes, on REF-M

## Running example
Prices 7, 1, 5, 3, 6, 4 with all 15 pairs, then with one pass
