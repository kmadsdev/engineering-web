<!-- HP-04.82 | plan | S -->
# Clarifying Inputs & Edge Cases
`HP-04.82` [Data Structures & Algorithms](../../README.md) › Problem Solving › Working Method

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

"Split the bill equally" sounds complete until the bill is 100.00 and there are three guests. The page takes that sentence, finds the questions hidden in it, and ends with a content file of 21 fields that met code expecting 20.

**Leads to**: [Starting from Brute Force](../starting-from-brute-force/README.md), [Property-Based Testing](../../../engineering-craft/test-techniques/property-based-testing/README.md), [Reading the Constraints](../../optimization/reading-the-constraints/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Bill Splitting Questions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Bill Splitting Questions</h3></td>
    <td><code>BS-01</code></td><td>Remainder Distribution</td><td>Who gets the extra cent, and proving that shares add up</td></tr>
    <tr><td><code>BS-02</code></td><td>Division by Zero</td><td>Zero guests as an error, an empty list or a crash</td></tr>
    <tr><td><code>BS-03</code></td><td>Negative, Overflowing & NaN Inputs</td><td>Refunds, overflow in the middle and a float that came in</td></tr>
    <tr><td><code>BS-04</code></td><td>Currency Minor Units</td><td>Yen has none, the Tunisian dinar has three digits</td></tr>
    <!-- Edge Case Discovery -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Edge Case Discovery</h3></td>
    <td><code>EC-05</code></td><td>Boundary Values</td><td>Zero, one, last, last plus one, computed for the function</td></tr>
    <tr><td><code>EC-06</code></td><td>Interacting Limits</td><td>When each value is legal and the pair isn't</td></tr>
    <tr><td><code>EC-07</code></td><td>Degenerate Lists</td><td>Empty, one, equal, sorted and reversed, the shapes that break algorithms</td></tr>
    <tr><td><code>EC-08</code></td><td>Explicit Assumptions</td><td>A written assumption that can be checked beats a silent one</td></tr>
    <!-- Input Contracts -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Input Contracts</h3></td>
    <td><code>IC-09</code></td><td>Input Validation</td><td>Refusing at the door, by parsing into a type that can't hold a bad value</td></tr>
    <tr><td><code>IC-10</code></td><td>Property Specifications</td><td>Shares add up and differ by at most one, for a million random bills</td></tr>
    <!-- Unchecked Input Outages -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Unchecked Input Outages</h3></td>
    <td><code>UI-11</code></td><td>CrowdStrike Outage (2024)</td><td>21 fields where 20 were expected, 19 July, about 8.5 million machines</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Edge Case Checklist</td><td>40 values by type, with the bug each one finds</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Value**: Zero, one, the largest, one more than that
- [L1] **Type**: Values that the type allows and the problem doesn't
- [L2] **Contract**: What the caller promises, what the function promises
- [L3] **Boundary**: Where strangers' data enters
- [L4] **Fleet**: One unforeseen input on millions of machines

## Reference function
split(total, guests), with total in cents as a signed 64-bit integer

## Running example
100.00 for three guests, then 0 guests, minus 30.00, and a currency without cents
