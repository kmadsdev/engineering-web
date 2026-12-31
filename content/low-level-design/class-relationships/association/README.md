<!-- HP-05.11 | plan | S -->
# Association
`HP-05.11` [Low-Level Design](../../README.md) › Object-Oriented Design › Class Relationships

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An association is a stored way to reach another object, as a pointer, an index or an id. The page goes from 8 bytes of address to a many-to-many relation that got attributes of its own.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md). **Leads to**: [Aggregation](../aggregation/README.md), [Composition](../composition/README.md), [Dependency](../dependency/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Link Representation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Link Representation</h3></td>
    <td><code>LR-01</code></td><td>Pointers, Indexes & Ids</td><td>What each one costs to follow and what each one survives</td></tr>
    <tr><td><code>LR-02</code></td><td>Navigability</td><td>Why every direction you can walk is one you must maintain</td></tr>
    <!-- Bidirectional Links -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bidirectional Links</h3></td>
    <td><code>BL-03</code></td><td>Link Consistency</td><td>Where course.add(ana) and ana.courses can drift apart</td></tr>
    <tr><td><code>BL-04</code></td><td>Reference Cycles</td><td>What two-way links do to JSON, to equality and to reference counts</td></tr>
    <tr><td><code>BL-05</code></td><td>Link Removal</td><td>Who still points at her</td></tr>
    <!-- Association Classes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Association Classes</h3></td>
    <td><code>AC-06</code></td><td>Enrollment as a Class</td><td>Why the grade belongs to neither end</td></tr>
    <tr><td><code>AC-07</code></td><td>Many-to-Many Relations</td><td>How the same relation looks as sets and as a join table</td></tr>
    <tr><td><code>AC-08</code></td><td>Cross-Service References</td><td>Why it has to turn into an id</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Link**: A pointer, a 4-byte index or an id
- [L1] **Two ends**: A pair of links that must agree
- [L2] **Collection**: 300 lists of members, with or without duplicates
- [L3] **Model**: A relation that becomes a class
- [L4] **Data store**: A join table with two foreign keys

## Reference model
Student and Course with an Enrollment between them, 5,000 students and 300 courses

## Running example
Ana enrols in Databases, and both sides must know it
