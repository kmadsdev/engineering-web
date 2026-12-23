<!-- AD-07.23 | plan | S -->
# Layered Monolith
`AD-07.23` [System Design](../../README.md) › Architecture Styles › Single-Deployment Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Presentation calls logic, logic calls data, and never the other way. The page starts with one import that breaks the rule and ends with teams split by layer who need three meetings to add a field.

**Needs**: [Monolith](../monolith/README.md). **Leads to**: [Vertical Slice Architecture](../../code-organization-styles/vertical-slice-architecture/README.md), [Hexagonal Architecture (Ports & Adapters)](../../code-organization-styles/hexagonal-architecture/README.md), [Separation of Concerns](../../../low-level-design/coupling-cohesion/separation-of-concerns/README.md), [MVC, MVP & MVVM](../../../low-level-design/application-patterns/mvc-mvp-mvvm/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Layer Rules -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Layer Rules</h3></td>
    <td><code>LR-01</code></td><td>Downward Dependencies</td><td>What a layer may know about its neighbor</td></tr>
    <tr><td><code>LR-02</code></td><td>Closed & Open Layers</td><td>When skipping a floor is allowed</td></tr>
    <tr><td><code>LR-03</code></td><td>Dependency Tests for Layers</td><td>A build that fails on a wrong import</td></tr>
    <!-- Costs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Costs</h3></td>
    <td><code>CO-04</code></td><td>Shotgun Surgery</td><td>Following a tax number from column to screen</td></tr>
    <tr><td><code>CO-05</code></td><td>Sinkhole Antipattern</td><td>Counting methods that add nothing</td></tr>
    <tr><td><code>CO-06</code></td><td>Database-Driven Design</td><td>How the table design leaks up to the screen</td></tr>
    <!-- Organization -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Organization</h3></td>
    <td><code>OR-07</code></td><td>Component Teams & Handoffs</td><td>Why the split by technology slows every feature</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Import**: An arrow that may only point down
- [L1] **Field**: Repeated in four shapes
- [L2] **Layer**: Code grouped by technical job
- [L3] **Program**: Four layers over one database
- [L4] **Organization**: A team per layer, a ticket per crossing

## Reference app
Folha in 2019, 4 layers, 310 classes, 1 database, 9 engineers

## Running example
The field "tax number" on an invoice, through every layer it has to be added to
