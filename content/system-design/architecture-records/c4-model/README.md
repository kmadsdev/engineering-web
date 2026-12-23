<!-- AD-07.18 | plan | S -->
# C4 Model
`AD-07.18` [System Design](../../README.md) › Design Process › Architecture Records

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Most architecture drawings mix a server, a team and a class in the same color. The page starts with one arrow that has no label and ends with four maps of the same shop that a director, a new hire and an auditor can each use.

**Needs**: [Core Entities & Interfaces](../../requirements/core-entities-interfaces/README.md). **Leads to**: [Architecture Decision Records (ADRs)](../architecture-decision-records/README.md), [Class Diagrams](../../../low-level-design/uml-diagrams/class-diagrams/README.md), [Sequence Diagrams](../../../low-level-design/uml-diagrams/sequence-diagrams/README.md), [Context Mapping](../../domain-driven-design/context-mapping/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Notation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Notation</h3></td>
    <td><code>NO-01</code></td><td>Arrow Labels</td><td>Six meanings of the same line</td></tr>
    <tr><td><code>NO-02</code></td><td>Container (C4 Term)</td><td>What the word means here and why it confuses</td></tr>
    <!-- Diagram Levels -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Diagram Levels</h3></td>
    <td><code>DL-03</code></td><td>Context Diagram</td><td>One box, its users and its neighbors</td></tr>
    <tr><td><code>DL-04</code></td><td>Container Diagram</td><td>What is deployed and how it talks</td></tr>
    <tr><td><code>DL-05</code></td><td>Component & Code Diagrams</td><td>When the lower two levels are worth drawing</td></tr>
    <tr><td><code>DL-06</code></td><td>Dynamic Diagram</td><td>Showing one request on top of a static picture</td></tr>
    <!-- Maintenance -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Maintenance</h3></td>
    <td><code>MA-07</code></td><td>Diagrams as Code (Structurizr, Mermaid)</td><td>Structurizr, Mermaid and a review in a pull request</td></tr>
    <tr><td><code>MA-08</code></td><td>Outdated Diagrams</td><td>How a drawing that nobody could edit misled an incident</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Arrow**: A verb, a protocol, a direction
- [L1] **Box**: A name, a technology, a responsibility
- [L2] **Diagram**: A single zoom level for a single reader
- [L3] **Four maps**: Context, container, component, code
- [L4] **Company**: Hundreds of systems on one landscape

## Reference shop
Maré drawn four times, 1 system, 12 services, 9 components, 1 class

## Running example
The arrow between "Checkout" and "Payments", at four zoom levels
