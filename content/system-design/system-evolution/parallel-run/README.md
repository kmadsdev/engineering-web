<!-- AD-07.64 | plan | M -->
# Parallel Run (Shadow Traffic)
`AD-07.64` [System Design](../../README.md) › Service Boundaries › System Evolution

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Tests check what you thought of, production sends the rest. The page starts with one request that is answered twice and one difference of 0.01 and ends with a bank that switches over after 30 days with no unexplained difference.

**Needs**: [Synchronous vs Asynchronous Communication](../../core-trade-offs/synchronous-vs-asynchronous-communication/README.md). **Leads to**: [Canary Releases](../../../devops-platform/release-strategies/canary-releases/README.md), [Live Data Migration (Dual Writes)](../live-data-migration/README.md), [Reconciliation](../../../apis-backend/correctness-patterns/reconciliation/README.md), [Strangler Fig](../strangler-fig/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Request Duplication -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Request Duplication</h3></td>
    <td><code>RE-01</code></td><td>Shadow Request Isolation</td><td>Where to split and what to drop first</td></tr>
    <tr><td><code>RE-02</code></td><td>Side-Effect Suppression</td><td>Emails, payments and writes of the shadow</td></tr>
    <tr><td><code>RE-03</code></td><td>Shared Dependency Load</td><td>The database that serves both</td></tr>
    <!-- Result Comparison -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Result Comparison</h3></td>
    <td><code>RC-04</code></td><td>Nondeterministic Fields</td><td>Removing differences that mean nothing</td></tr>
    <tr><td><code>RC-05</code></td><td>Rounding Differences</td><td>When the old answer was wrong for nine years</td></tr>
    <tr><td><code>RC-06</code></td><td>Mismatch Triage</td><td>Grouping by cause and starting with the largest</td></tr>
    <tr><td><code>RC-07</code></td><td>Read Timing Mismatches</td><td>Two correct answers from two different moments</td></tr>
    <!-- Cutover Criteria -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cutover Criteria</h3></td>
    <td><code>CC-08</code></td><td>Sample Size & Error Bound</td><td>How many comparisons prove which error rate</td></tr>
    <tr><td><code>CC-09</code></td><td>Role Reversal</td><td>New answers, old checks, and the way back</td></tr>
    <tr><td><code>CC-10</code></td><td>Shadow Testing Limits</td><td>Clients, retries, and load that reacts to answers</td></tr>
    <!-- Case Studies -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Case Studies</h3></td>
    <td><code>CS-11</code></td><td>GitHub Scientist</td><td>Comparing two permission checks inside one process</td></tr>
    <tr><td><code>CS-12</code></td><td>Live Side Effect from a Shadow</td><td>How a copied call reached a live partner</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Code Lab</td><td>Compare two functions with noise filters and a report</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Request**: Copied, answered twice, returned once
- [L1] **Difference**: 0.01, and whose fault it is
- [L2] **Comparison**: Noise removed, meaning kept
- [L3] **Night**: 6 M pairs of answers
- [L4] **Decision**: A number of clean days, agreed in advance

## Reference bank
Ipê's interest calculation, old and new side by side, 6 M accounts per night, 30 nights

## Running example
Account 5-1187, where the old code says 12.34 and the new one 12.35, and both have a reason
