<!-- HP-05.23 | plan | S -->
# KISS Principle
`HP-05.23` [Low-Level Design](../../README.md) › Design Principles › Simplicity

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Simple isn't the same as short or familiar, and it can be counted. The page goes from the paths through one function to choosing one database server over a cluster.

**Leads to**: [YAGNI Principle](../yagni-principle/README.md), [Deep vs Shallow Modules](../../coupling-cohesion/deep-vs-shallow-modules/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Complexity Metrics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Complexity Metrics</h3></td>
    <td><code>CM-01</code></td><td>Cyclomatic Complexity</td><td>Why 14 conditions give up to 16,384 paths, and nesting beats testing</td></tr>
    <tr><td><code>CM-02</code></td><td>Simple vs Easy</td><td>Hickey's distinction between untangled and familiar</td></tr>
    <tr><td><code>CM-03</code></td><td>Essential & Accidental Complexity</td><td>What Brooks says no tool can remove</td></tr>
    <!-- Simplification -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Simplification</h3></td>
    <td><code>SI-04</code></td><td>Table-Driven Code</td><td>How 12 table rows replace the nested conditions</td></tr>
    <tr><td><code>SI-05</code></td><td>Kernighan's Law</td><td>Why clever code is twice as hard to debug at 3 a.m</td></tr>
    <tr><td><code>SI-06</code></td><td>Conservation of Complexity</td><td>Who gets the work when an API becomes simpler</td></tr>
    <!-- Technology Choice -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Technology Choice</h3></td>
    <td><code>TC-07</code></td><td>Single-Server Capacity</td><td>Load arithmetic for 100,000 users on one PostgreSQL</td></tr>
    <tr><td><code>TC-08</code></td><td>Innovation Tokens</td><td>How many new technologies a team can carry</td></tr>
    <tr><td><code>TC-09</code></td><td>Oversimplified Models</td><td>What happened to time, names and money in simple models</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Branch**: Each one doubles what a test may have to cover
- [L1] **Function**: As much as a reader can hold in mind
- [L2] **Module**: The number of ideas needed before the first change
- [L3] **System**: The parts that can fail at three in the morning
- [L4] **Company**: The number of technologies on call

## Reference function
shippingCost, once with 14 nested conditions, once as a table with 12 rows

## Running example
A new rule for islands is added to both versions
