<!-- AD-07.35 | plan | S -->
# Clean & Onion Architecture
`AD-07.35` [System Design](../../README.md) › Architecture Styles › Code Organization Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Hexagon, onion and clean architecture share one rule, dependencies point inwards. The page starts with that arrow between two files and ends with a team that deleted two of its four rings and lost nothing.

**Needs**: [Hexagonal Architecture (Ports & Adapters)](../hexagonal-architecture/README.md). **Leads to**: [Vertical Slice Architecture](../vertical-slice-architecture/README.md), [Dependency Inversion](../../../low-level-design/solid/dependency-inversion/README.md), [Data Transfer Objects (DTOs)](../../../low-level-design/application-patterns/data-transfer-objects/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Dependency Rule -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Dependency Rule</h3></td>
    <td><code>DR-01</code></td><td>Inward Dependencies</td><td>The dependency rule on two real files</td></tr>
    <tr><td><code>DR-02</code></td><td>Hexagonal vs Onion vs Clean</td><td>Three drawings from 2005, 2008 and 2012 laid over each other</td></tr>
    <!-- Rings -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Rings</h3></td>
    <td><code>RI-03</code></td><td>Entities & Use Cases</td><td>Rules of the business and rules of the application</td></tr>
    <tr><td><code>RI-04</code></td><td>Boundary Data Structures</td><td>Who defines the data that passes</td></tr>
    <!-- Evaluation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Evaluation</h3></td>
    <td><code>EV-05</code></td><td>File Count per Use Case</td><td>What to count before adding a ring</td></tr>
    <tr><td><code>EV-06</code></td><td>Anemic Core</td><td>How a service that only stores forms got four layers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Arrow**: Source code that points inwards
- [L1] **Ring**: Code that changes for the same reason
- [L2] **Use case**: A class for one thing a user does
- [L3] **Service**: Rings around rules, or around nothing
- [L4] **Team**: Agreement that costs less than the rings

## Reference service
Folha's invoice service, 4 rings, 212 files, 11 use cases

## Running example
The use case "send invoice", through four rings and then through two
