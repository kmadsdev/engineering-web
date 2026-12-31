<!-- HP-05.22 | plan | S -->
# YAGNI Principle
`HP-05.22` [Low-Level Design](../../README.md) › Design Principles › Simplicity

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Code for an imagined future is paid for today and every day until then. The page goes from one unused branch to the few decisions, such as ids and time zones, that are cheap now and terrible later.

**Leads to**: [KISS Principle](../kiss-principle/README.md), [DRY Principle](../dry-principle/README.md), [Technical Debt](../../../engineering-craft/refactoring/technical-debt/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cost of Speculative Features -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost of Speculative Features</h3></td>
    <td><code>CS-01</code></td><td>Build, Delay, Carry & Repair Costs</td><td>Build, delay, carry and repair, computed for the 3 weeks</td></tr>
    <tr><td><code>CS-02</code></td><td>Dead Code</td><td>What dead code does to tests, binaries and attackers</td></tr>
    <tr><td><code>CS-03</code></td><td>Knight Capital Dead Code</td><td>How a reused flag cost about 460 million dollars in 45 minutes</td></tr>
    <!-- Prediction Accuracy -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Prediction Accuracy</h3></td>
    <td><code>PA-04</code></td><td>Payoff Probability</td><td>What it takes for building early to pay off</td></tr>
    <tr><td><code>PA-05</code></td><td>Extension Seams vs Features</td><td>The difference between a seam and a feature</td></tr>
    <!-- Irreversible Decisions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Irreversible Decisions</h3></td>
    <td><code>ID-06</code></td><td>One-Way Doors</td><td>Ids, time stamps with zones, wire formats and tenant columns</td></tr>
    <tr><td><code>ID-07</code></td><td>Dead Code Removal</td><td>How large codebases find code that nobody has run for a year</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Break-Even Formula</td><td>The cost formula with worked numbers</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Branch**: An if that no test and no user reaches
- [L1] **Parameter**: An option with one value in all callers
- [L2] **Subsystem**: A plugin system with one plugin
- [L3] **Schedule**: The feature that came later because of it
- [L4] **Company**: A platform built for customers who never signed

## Reference feature
Multi-currency support, 3 weeks of work, planned for a shop that sells in one country

## Running example
The shop builds it in 2023, and the first foreign order arrives in 2026 with other needs
