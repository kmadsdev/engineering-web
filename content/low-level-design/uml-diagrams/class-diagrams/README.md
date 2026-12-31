<!-- HP-05.16 | plan | S -->
# Class Diagrams
`HP-05.16` [Low-Level Design](../../README.md) › Object-Oriented Design › UML Diagrams

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A class diagram shows the shape of a model that code spreads over 30 files. The page goes from one box and one multiplicity to diagrams that are generated because drawn ones went stale.

**Needs**: [Association](../../class-relationships/association/README.md), [Composition](../../class-relationships/composition/README.md). **Leads to**: [Sequence Diagrams](../sequence-diagrams/README.md), [Design a Library Management System](../../medium-problems/design-a-library-management-system/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- UML Notation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>UML Notation</h3></td>
    <td><code>UN-01</code></td><td>Association, Aggregation & Composition Arrows</td><td>What six line styles say about lifetime and direction</td></tr>
    <tr><td><code>UN-02</code></td><td>Multiplicity</td><td>How 0..1 at Loan becomes a nullable column and a check</td></tr>
    <tr><td><code>UN-03</code></td><td>Type vs Instance</td><td>Why Book isn't Copy, the error a diagram shows at a glance</td></tr>
    <tr><td><code>UN-04</code></td><td>Class-to-Table Mapping</td><td>The same model as Java, SQL and memory</td></tr>
    <!-- Diagram Design -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Diagram Design</h3></td>
    <td><code>DD-05</code></td><td>Diagram Scope</td><td>Why getters and types hide the point</td></tr>
    <tr><td><code>DD-06</code></td><td>Whiteboard Modeling</td><td>Order of drawing in a five-minute design interview</td></tr>
    <!-- Diagram Maintenance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Diagram Maintenance</h3></td>
    <td><code>DM-07</code></td><td>Diagrams as Code (Mermaid, PlantUML)</td><td>How Mermaid and PlantUML put the drawing into the pull request</td></tr>
    <tr><td><code>DM-08</code></td><td>Generated Dependency Diagrams</td><td>What a graph of 3,000 classes is still good for</td></tr>
    <tr><td><code>DM-09</code></td><td>Round-Trip Engineering</td><td>Why the tools of the 1990s that wrote code from boxes faded</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>UML Notation Table</td><td>Every symbol with the code it stands for</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Compartment**: Name, fields, operations
- [L1] **Line**: Six arrow styles, of which three matter
- [L2] **Multiplicity**: A number at the end of a line that becomes a constraint
- [L3] **Diagram**: One question, at most a dozen boxes
- [L4] **Repository**: A drawing that must follow the code

## Reference model
A library with Book, Copy, Member and Loan, 4 classes and 4 associations

## Running example
A reviewer finds a wrong 1 in the diagram before anyone has written code
