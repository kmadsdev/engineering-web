<!-- HP-05.65 | plan | S -->
# Active Record vs Data Mapper
`HP-05.65` [Low-Level Design](../../README.md) › Design Patterns › Application Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One pattern puts save() on the object, the other keeps the object ignorant of the database. The page goes from one row and its class to a Rails monolith that needs both.

**Needs**: [Repository](../repository/README.md), [Unit of Work](../unit-of-work/README.md). **Leads to**: [Data Transfer Objects (DTOs)](../data-transfer-objects/README.md), [Anemic Domain Model](../../../engineering-craft/anti-patterns/anemic-domain-model/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Persistence Styles -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Persistence Styles</h3></td>
    <td><code>PS-01</code></td><td>Active Record save()</td><td>What happens between the call and the commit in Rails</td></tr>
    <tr><td><code>PS-02</code></td><td>Data Mapper in SQLAlchemy</td><td>How SQLAlchemy fills an object that never heard of it</td></tr>
    <tr><td><code>PS-03</code></td><td>Domain Rule Placement</td><td>Same behavior, different imports</td></tr>
    <!-- Structural Differences -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Structural Differences</h3></td>
    <td><code>SD-04</code></td><td>Object-Relational Impedance Mismatch</td><td>Inheritance, value objects and split tables</td></tr>
    <tr><td><code>SD-05</code></td><td>Model Callbacks</td><td>How after_save sends mail during a data migration</td></tr>
    <tr><td><code>SD-06</code></td><td>Test Speed</td><td>The cost of touching a database in each</td></tr>
    <tr><td><code>SD-07</code></td><td>Lazy Loading Queries</td><td>What both patterns have in common</td></tr>
    <!-- Migration Paths -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Migration Paths</h3></td>
    <td><code>MP-08</code></td><td>Selection Criteria</td><td>Rows with rules or rules with rows, a question that picks the pattern</td></tr>
    <tr><td><code>MP-09</code></td><td>Gradual Extraction</td><td>How plain objects grow beside the records</td></tr>
    <tr><td><code>MP-10</code></td><td>Typed SQL</td><td>Typed SQL as the third answer</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: 6 columns of one user
- [L1] **Object**: The row with methods, or a plain object
- [L2] **Mapping**: Convention in one, a separate description in the other
- [L3] **Test**: Milliseconds with a database, microseconds without
- [L4] **Monolith**: 1,000 models and one schema

## Reference model
User and Subscription in Rails Active Record and in SQLAlchemy, on the same 2 tables

## Running example
A trial ends, and a rule with four conditions decides about renewal
