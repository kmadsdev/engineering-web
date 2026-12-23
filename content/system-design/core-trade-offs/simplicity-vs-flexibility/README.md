<!-- AD-07.16 | plan | S -->
# Simplicity vs Flexibility
`AD-07.16` [System Design](../../README.md) › Design Process › Core Trade-offs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every configuration flag is a bet that a certain future comes. The page starts with one `if` that someone made configurable and ends with an internal platform that can do everything and that nobody can change.

**Needs**: [Functional Requirements](../../requirements/functional-requirements/README.md). **Leads to**: [YAGNI Principle](../../../low-level-design/simplicity/yagni-principle/README.md), [Deep vs Shallow Modules](../../../low-level-design/coupling-cohesion/deep-vs-shallow-modules/README.md), [Architecture Decision Records (ADRs)](../../architecture-records/architecture-decision-records/README.md), [Metadata-Driven Platforms](../../../internet-platforms/enterprise-systems/metadata-driven-platforms/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cost of Options -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost of Options</h3></td>
    <td><code>CO-01</code></td><td>Configuration State Explosion</td><td>What each switch does to the states you must test</td></tr>
    <tr><td><code>CO-02</code></td><td>Rule of Three</td><td>Why two examples lie and three begin to tell the truth</td></tr>
    <tr><td><code>CO-03</code></td><td>Reversible Decisions</td><td>Paying for flexibility only where a change of mind is expensive</td></tr>
    <!-- Kinds of Flexibility -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Kinds of Flexibility</h3></td>
    <td><code>KF-04</code></td><td>Configurable vs Changeable</td><td>Small code is often the more flexible one</td></tr>
    <tr><td><code>KF-05</code></td><td>Seams</td><td>Keeping a door open for the price of a function call</td></tr>
    <!-- Case Studies -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Case Studies</h3></td>
    <td><code>CS-06</code></td><td>Feature Option Audit</td><td>An audit of a discount engine</td></tr>
    <tr><td><code>CS-07</code></td><td>Inner-Platform Effect</td><td>How configuration lost its tests, reviews and debugger</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Branch**: An `if` that a reader understands
- [L1] **Option**: A flag, two paths, both tested
- [L2] **Combination**: 10 flags make 1,024 systems
- [L3] **Framework**: A language that only two people speak
- [L4] **Company**: The cost of saying "it's configurable"

## Reference shop
Maré's discount engine, 4 rules in code in 2022, 61 options in 2026, 3 of them used

## Running example
The discount "10 % for students", in 12 lines of code and in a rules engine of 9,000
