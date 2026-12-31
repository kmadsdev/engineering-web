<!-- HP-04.06 | plan | M -->
# P, NP & NP-Completeness
`HP-04.06` [Data Structures & Algorithms](../../README.md) › Complexity › Limits of Computation

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Checking a seating plan is easy, finding one may take longer than the universe has. The page starts at one Boolean clause, explains what NP-complete really says, and ends at solvers that settle industrial formulas with millions of variables every day.

**Needs**: [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md). **Leads to**: [Reductions](../reductions/README.md), [Approximation & Heuristics](../approximation-heuristics/README.md), [Backtracking](../../algorithm-paradigms/backtracking/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Verification vs Search -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Verification vs Search</h3></td>
    <td><code>VV-01</code></td><td>Certificates</td><td>What NP means, and why it isn't "not polynomial"</td></tr>
    <tr><td><code>VV-02</code></td><td>Exponential Search Space</td><td>2⁵⁰ assignments take 13 days at a billion per second, and one variable doubles it</td></tr>
    <tr><td><code>VV-03</code></td><td>Pseudo-Polynomial Time</td><td>Why knapsack in O(nW) isn't polynomial</td></tr>
    <!-- Complexity Classes -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Complexity Classes</h3></td>
    <td><code>CC-04</code></td><td>Cook-Levin Theorem</td><td>A computer written as a formula, tableau by tableau</td></tr>
    <tr><td><code>CC-05</code></td><td>Karp's 21 Problems</td><td>How one hard problem in 1971 became a family in 1972</td></tr>
    <tr><td><code>CC-06</code></td><td>2-SAT vs 3-SAT</td><td>2-SAT is linear, 3-SAT is complete, and what changes between them</td></tr>
    <tr><td><code>CC-07</code></td><td>NP-Intermediate Problems</td><td>Factoring and graph isomorphism, and why cryptography lives there</td></tr>
    <tr><td><code>CC-08</code></td><td>Undecidability & EXPTIME</td><td>Halting is undecidable, and generalized chess needs exponential time</td></tr>
    <!-- Solving Hard Problems -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Solving Hard Problems</h3></td>
    <td><code>SH-09</code></td><td>Phase Transitions & Parameters</td><td>Why your instance may be easy, small parameters and the clause ratio 4.27</td></tr>
    <tr><td><code>SH-10</code></td><td>Conflict-Driven Clause Learning</td><td>How CDCL solvers skip almost all of the 2ⁿ</td></tr>
    <tr><td><code>SH-11</code></td><td>Dependency Resolution</td><td>Why installing packages is NP-complete, and what installers do</td></tr>
    <tr><td><code>SH-12</code></td><td>Coping Strategies</td><td>Exact, approximate, special case or a changed question for the product owner</td></tr>
    <!-- Implications of P vs NP -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implications of P vs NP</h3></td>
    <td><code>IP-13</code></td><td>P = NP Scenario</td><td>What would fall, and why a proof might change nothing in practice</td></tr>
    <tr><td><code>IP-14</code></td><td>Average-Case Hardness</td><td>What security really assumes, and what NP-completeness doesn't give</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Hard Problems & Easy Twins</td><td>15 everyday problems next to a similar one that is easy</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Clause**: Three literals, true if one of them is
- [L1] **Certificate**: An answer that can be checked quickly
- [L2] **Machine**: A Turing machine, encoded as a formula
- [L3] **Class**: P, NP and the problems at the hard end
- [L4] **Solver**: Software that learns from every dead end
- [L5] **Industry**: Chip verification, scheduling and package managers

## Reference problem
A 3-SAT formula with 50 variables, and the dependency resolver of a package manager

## Running example
Choosing versions for 6 packages with conflicts, written as a formula and solved by hand
