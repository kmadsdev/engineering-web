<!-- AD-07.43 | plan | S -->
# Entities & Value Objects
`AD-07.43` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two bank notes of 10 are the same money, two people called Ana Silva aren't the same person. The page starts with the bytes of one amount and ends with a codebase where euros can't be added to dollars.

**Needs**: [Object Equality & Hashing](../../../low-level-design/building-blocks/object-equality-hashing/README.md). **Leads to**: [Aggregates](../aggregates/README.md), [Money & Precision](../../../apis-backend/correctness-patterns/money-precision/README.md), [Immutable Objects](../../../low-level-design/building-blocks/immutable-objects/README.md), [Slowly Changing Dimensions](../../../data-engineering/data-warehousing/slowly-changing-dimensions/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Equality -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Equality</h3></td>
    <td><code>EQ-01</code></td><td>Identity vs Value Equality</td><td>Equality by content and by identity</td></tr>
    <tr><td><code>EQ-02</code></td><td>Natural Keys as Identity</td><td>Why an email address is a bad ID</td></tr>
    <!-- Value Objects -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Value Objects</h3></td>
    <td><code>VO-03</code></td><td>Money Type</td><td>Money as a type instead of two loose fields</td></tr>
    <tr><td><code>VO-04</code></td><td>Validation at Construction</td><td>A value that can't exist in a wrong state</td></tr>
    <tr><td><code>VO-05</code></td><td>Immutability & Sharing</td><td>Why sharing an address object is safe</td></tr>
    <!-- Persistence -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Persistence</h3></td>
    <td><code>PE-06</code></td><td>Embedded Columns, JSON or Table</td><td>Storing a value without giving it an ID</td></tr>
    <tr><td><code>PE-07</code></td><td>Mutable Shared Address</td><td>How a shared entity rewrote the past</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Code Lab</td><td>Money in 40 lines, with its tests</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Value**: An amount and a currency, 12 bytes
- [L1] **Comparison**: Equal by content, or equal by identity
- [L2] **Type**: A price that can't be negative
- [L3] **Row**: A table of its own, or columns in another
- [L4] **Codebase**: Whole classes of bugs that don't compile

## Reference service
Maré's checkout in Kotlin, 4 value types (Money, Email, Weight, Address), 1 M orders per day

## Running example
The amount 19.99 EUR, from two loose fields to one value that refuses to be added to USD
