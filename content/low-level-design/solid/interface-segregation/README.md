<!-- HP-05.28 | plan | S -->
# Interface Segregation
`HP-05.28` [Low-Level Design](../../README.md) › Design Principles › SOLID

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A wide interface ties together people who have never met. The page goes from the rebuild that one new method causes to permission scopes that follow the same rule.

**Needs**: [Interfaces](../../building-blocks/interfaces/README.md). **Leads to**: [Dependency Inversion](../dependency-inversion/README.md), [Adapter](../../structural-patterns/adapter/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Fat Interfaces -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Fat Interfaces</h3></td>
    <td><code>FI-01</code></td><td>Xerox Job Class</td><td>Where the principle comes from, and what the builds cost</td></tr>
    <tr><td><code>FI-02</code></td><td>Unsupported Methods</td><td>How to spot a promise that was too wide</td></tr>
    <tr><td><code>FI-03</code></td><td>Test Double Size</td><td>What a fake with 14 methods says about the interface</td></tr>
    <!-- Interface Splitting -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Interface Splitting</h3></td>
    <td><code>IS-04</code></td><td>Client-Based Interfaces</td><td>How to find the three roles in 14 methods</td></tr>
    <tr><td><code>IS-05</code></td><td>Interface Composition in Go</td><td>How Reader, Writer and Closer combine into larger interfaces</td></tr>
    <tr><td><code>IS-06</code></td><td>Role Interfaces</td><td>How the same driver appears narrow to each caller</td></tr>
    <tr><td><code>IS-07</code></td><td>Interface Fragmentation</td><td>What 14 interfaces of one method do to readers</td></tr>
    <!-- Segregation Beyond Classes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Segregation Beyond Classes</h3></td>
    <td><code>SB-08</code></td><td>Over-Fetching</td><td>The same rule in REST answers and GraphQL queries</td></tr>
    <tr><td><code>SB-09</code></td><td>Least Privilege</td><td>Scopes that hide the dangerous methods</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Method**: One line that forces 30 classes to change
- [L1] **Role**: The 3 methods this caller needs
- [L2] **Build**: Files recompiled for a method they never call
- [L3] **Test**: A fake with 14 methods to test a call to one
- [L4] **Permission**: A token that can only read

## Reference interface
A printer driver interface with 14 methods for print, scan, fax and staple

## Running example
A label printer has to implement fax()
