<!-- HP-04.61 | plan | M -->
# Combinatorics
`HP-04.61` [Data Structures & Algorithms](../../README.md) › Algorithms › Math & Bits

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Before you search a space or trust a random id, count it. The page goes from one choice after another to id collisions, lost replicas and test plans, always with the number that decides the design.

**Leads to**: [Collision Handling](../../hash-based-structures/collision-handling/README.md), [Subsets & Permutations](../../coding-patterns/subsets-permutations/README.md), [Randomized Algorithms](../../algorithm-paradigms/randomized-algorithms/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Counting Rules -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Counting Rules</h3></td>
    <td><code>CR-01</code></td><td>Permutations & Combinations</td><td>Four formulas from two questions</td></tr>
    <tr><td><code>CR-02</code></td><td>Binomial Coefficients</td><td>5 of 52 gives 2,598,960 hands, and Pascal's triangle without overflow</td></tr>
    <tr><td><code>CR-03</code></td><td>Stars & Bars</td><td>Sharing 10 servers among 3 teams, with minimum shares</td></tr>
    <tr><td><code>CR-04</code></td><td>Complement Counting</td><td>At least one is everything minus none</td></tr>
    <tr><td><code>CR-05</code></td><td>Inclusion-Exclusion</td><td>Correcting for what was counted twice</td></tr>
    <!-- Large Numbers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Large Numbers</h3></td>
    <td><code>LN-06</code></td><td>Factorial Overflow</td><td>21! breaks a 64-bit integer, and the order of steps that avoids it</td></tr>
    <tr><td><code>LN-07</code></td><td>Log-Space Computation</td><td>Stirling, lgamma and a binomial of a million</td></tr>
    <tr><td><code>LN-08</code></td><td>Combinatorial Explosion</td><td>The largest n you can list for 2ⁿ, n! and nⁿ in one second and in one day</td></tr>
    <!-- Collision Probability -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Collision Probability</h3></td>
    <td><code>CP-09</code></td><td>Birthday Bound</td><td>77,163 random 32-bit ids give even odds of a duplicate</td></tr>
    <tr><td><code>CP-10</code></td><td>UUID Collisions</td><td>2.7 × 10¹⁸ ids for a coin toss, if the generator is good</td></tr>
    <tr><td><code>CP-11</code></td><td>Short Link Length</td><td>Characters needed for a billion items and one error in a million</td></tr>
    <!-- Counting in System Design -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Counting in System Design</h3></td>
    <td><code>CS-12</code></td><td>Pigeonhole Principle</td><td>A proof in one line that a limit must be hit</td></tr>
    <tr><td><code>CS-13</code></td><td>Copyset Replication</td><td>Which three machines hold your data, and why random triples lose some</td></tr>
    <tr><td><code>CS-14</code></td><td>Pairwise Testing</td><td>4,096 flag states, and a dozen tests that cover every pair of settings</td></tr>
    <tr><td><code>CS-15</code></td><td>Password Search Space</td><td>Password length against hardware, in days</td></tr>
    <!-- Probability Mistakes -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Probability Mistakes</h3></td>
    <td><code>PM-16</code></td><td>Union Bound vs Exact Probability</td><td>100 chances of 1 % aren't a certainty but 63 %</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Counting Formulas</td><td>14 counts with a worked number and its overflow limit</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Choice**: m options, then n options, m × n in all
- [L1] **Arrangement**: Order counts, n!
- [L2] **Selection**: Order doesn't count, n choose k
- [L3] **Collision**: Pairs grow with the square
- [L4] **Logarithm**: Counts too big for any integer
- [L5] **System**: Ids, replicas, passwords and test matrices

## Reference counts
A 32-bit id, a UUIDv4 with 122 random bits, and 12 feature flags

## Running example
How many orders of 5 toppings, how many pizzas, and when two guests order the same one
