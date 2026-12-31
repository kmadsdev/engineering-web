<!-- HP-05.21 | plan | S -->
# DRY Principle
`HP-05.21` [Low-Level Design](../../README.md) › Design Principles › Simplicity

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

DRY is about knowledge, not about lines that look the same. The page goes from one constant that lives in two files to a shared library that stops 40 teams from releasing on their own.

**Leads to**: [YAGNI Principle](../yagni-principle/README.md), [High Cohesion & Low Coupling](../../coupling-cohesion/high-cohesion-low-coupling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Knowledge Duplication -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Knowledge Duplication</h3></td>
    <td><code>KD-01</code></td><td>Common Reason to Change</td><td>Do both copies change on the same day for the same reason</td></tr>
    <tr><td><code>KD-02</code></td><td>Coincidental Duplication</td><td>Why a shipping fee and a tax of 20 must never share a constant</td></tr>
    <tr><td><code>KD-03</code></td><td>Cross-Representation Duplication</td><td>The same rule as code, as a check constraint and as text in the help page</td></tr>
    <!-- Deduplication -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Deduplication</h3></td>
    <td><code>DE-04</code></td><td>Code Generation from a Schema</td><td>When one schema writes the client, the server and the table</td></tr>
    <tr><td><code>DE-05</code></td><td>Flag Arguments</td><td>How a function with nine flags follows from merging two callers too early</td></tr>
    <tr><td><code>DE-06</code></td><td>Compiler Code Duplication</td><td>Inlining and templates copy code that you wrote once</td></tr>
    <!-- Shared Code Coupling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Shared Code Coupling</h3></td>
    <td><code>SC-07</code></td><td>Shared Library Upgrades</td><td>How one library ties 40 release trains together</td></tr>
    <tr><td><code>SC-08</code></td><td>Deliberate Copying</td><td>Why Go developers copy ten lines instead of adding a dependency</td></tr>
    <tr><td><code>SC-09</code></td><td>Clone Detection</td><td>What copy detectors report and which of it to ignore</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Literal**: The number 0.20 in four files
- [L1] **Function**: One place that knows how to add tax
- [L2] **Schema**: One definition that generates code for three languages
- [L3] **Library**: A version that 40 services must upgrade
- [L4] **Company**: One team that owns the fact

## Reference rule
A 20 % VAT rate that appears in a price service, an invoice template, a mobile app and a SQL report

## Running example
The rate changes from 20 % to 21 % at midnight, and one of the four copies is missed
