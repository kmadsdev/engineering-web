<!-- HP-05.40 | plan | S -->
# Abstract Factory
`HP-05.40` [Low-Level Design](../../README.md) › Design Patterns › Creational Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Some objects only work with their own kind, a Metal buffer with a Metal command queue. The page goes from one table of creator functions to graphics layers and cloud toolkits that ship several families.

**Needs**: [Factory Method](../factory-method/README.md). **Leads to**: [Bridge](../../structural-patterns/bridge/README.md), [Prototype](../prototype/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Product Families -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Product Families</h3></td>
    <td><code>PF-01</code></td><td>Mixed Product Families</td><td>The crash of a Metal buffer in a Vulkan queue</td></tr>
    <tr><td><code>PF-02</code></td><td>Factory Selection at Start-Up</td><td>Where the only mention of "Metal" lives</td></tr>
    <tr><td><code>PF-03</code></td><td>Internal Down-Casts</td><td>How the queue gets the real buffer back, and what checks it</td></tr>
    <!-- Family Extension -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Family Extension</h3></td>
    <td><code>FE-04</code></td><td>New Families vs New Products</td><td>Why the fifth object touches every backend</td></tr>
    <tr><td><code>FE-05</code></td><td>Lowest Common Denominator</td><td>What to do when only two of three backends can do it</td></tr>
    <tr><td><code>FE-06</code></td><td>Associated Types</td><td>How Rust and C++ fix the family at compile time and drop the tables</td></tr>
    <!-- Real Abstract Factories -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Abstract Factories</h3></td>
    <td><code>RA-07</code></td><td>WebGPU Backends (wgpu, Dawn)</td><td>How wgpu and Dawn choose a backend</td></tr>
    <tr><td><code>RA-08</code></td><td>Widget Toolkits</td><td>Why the widget example of 1994 left the desktop</td></tr>
    <tr><td><code>RA-09</code></td><td>Multi-Cloud SDKs</td><td>Why one factory for AWS and Azure disappoints</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Handle**: A 64-bit value that only one driver understands
- [L1] **Product**: A Buffer behind a common interface
- [L2] **Family**: Four products that fit together
- [L3] **Factory**: One object that fixes the family for the whole run
- [L4] **Product line**: One codebase on three platforms

## Reference family
A GPU backend that creates Buffer, Texture, Pipeline and Queue for Vulkan, Metal or D3D12

## Running example
A game starts on a Mac and gets four Metal objects through one factory pointer
