<!-- HP-05.66 | plan | S -->
# Data Transfer Objects (DTOs)
`HP-05.66` [Low-Level Design](../../README.md) › Design Patterns › Application Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A public answer is a promise, an internal class is a draft, and mixing them breaks one of the two. The page goes from the bytes of one JSON field to the mass assignment that made a stranger an administrator.

**Needs**: [Encapsulation](../../four-pillars/encapsulation/README.md). **Leads to**: [Backward Compatibility & Editions](../../../languages-compilers/language-evolution/backward-compatibility-editions/README.md), [Adapter](../../structural-patterns/adapter/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Internal vs External Models -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Internal vs External Models</h3></td>
    <td><code>IV-01</code></td><td>Data Exposure</td><td>How a serialized entity leaks a password hash in a new column</td></tr>
    <tr><td><code>IV-02</code></td><td>Mass Assignment</td><td>isAdmin in the body, and what it did to GitHub in 2012</td></tr>
    <tr><td><code>IV-03</code></td><td>Round-Trip Reduction</td><td>The original reason, round trips in 2002</td></tr>
    <!-- Object Mapping -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Object Mapping</h3></td>
    <td><code>OM-04</code></td><td>Manual, Reflective & Generated Mappers</td><td>Cost per object and errors found at build time</td></tr>
    <tr><td><code>OM-05</code></td><td>Null vs Absent Fields</td><td>Three meanings of a missing field in PATCH</td></tr>
    <tr><td><code>OM-06</code></td><td>Redundant Mapping Layers</td><td>When layers of shapes are only ceremony</td></tr>
    <!-- DTO Evolution -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>DTO Evolution</h3></td>
    <td><code>DE-07</code></td><td>Field Renames</td><td>Add, fill both, wait, remove</td></tr>
    <tr><td><code>DE-08</code></td><td>Input Parsing</td><td>Why the incoming shape is where checking belongs</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Field**: A name and a value on the wire
- [L1] **Mapper**: Fourteen fields in, five out
- [L2] **Endpoint**: One shape per promise
- [L3] **Public API**: Shapes that live longer than the code
- [L4] **Fleet**: Two versions of a shape in flight at once

## Reference type
User with 14 internal fields, and UserView with the 5 that may leave the building

## Running example
PATCH /me arrives with a field called isAdmin
