<!-- AD-07.25 | plan | S -->
# Plug-In Architecture (Microkernel)
`AD-07.25` [System Design](../../README.md) › Architecture Styles › Single-Deployment Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A small core that knows nothing about tax, and a plug-in that knows only tax. The page starts with one function pointer in a table and ends with an extension market where one plug-in can slow down a million editors.

**Needs**: [Interfaces](../../../low-level-design/building-blocks/interfaces/README.md). **Leads to**: [Extension Ecosystems (PostGIS, pgvector)](../../../data-storage/database-extensibility/extension-ecosystems/README.md), [Proxy Filter Chains](../../../networking/service-proxies/proxy-filter-chains/README.md), [App Marketplaces for Stores](../../../internet-platforms/online-stores/app-marketplaces-for-stores/README.md), [Strategy](../../../low-level-design/behavioral-patterns/strategy/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Core & Plug-Ins -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Core & Plug-Ins</h3></td>
    <td><code>CP-01</code></td><td>Extension Points</td><td>The lowest form of a plug-in</td></tr>
    <tr><td><code>CP-02</code></td><td>Minimal Core</td><td>Keeping tax out of 4,000 lines</td></tr>
    <tr><td><code>CP-03</code></td><td>Plug-In Discovery & Loading</td><td>How Eclipse, VS Code and PostgreSQL find theirs</td></tr>
    <!-- Third-Party Code -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Third-Party Code</h3></td>
    <td><code>TP-04</code></td><td>Plug-In API Stability</td><td>Versions, deprecated hooks and Hyrum's law</td></tr>
    <tr><td><code>TP-05</code></td><td>Isolation Levels for Plug-Ins</td><td>In process, own process, WebAssembly, and the price of each call</td></tr>
    <tr><td><code>TP-06</code></td><td>Hook Order</td><td>Two plug-ins that both want to be last</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-07</code></td><td>Slow Extension on the Main Thread</td><td>One slow hook on the main thread</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Pointer**: A slot that someone else fills
- [L1] **Contract**: What the core promises for years
- [L2] **Lifecycle**: Find, load, start, stop, replace
- [L3] **Fence**: Same process, other process, sandbox
- [L4] **Market**: Code from people you never met

## Reference app
Folha's tax engine, a core of 4,000 lines and 27 country plug-ins

## Running example
The plug-in for Brazilian tax, from discovery at startup to its crash on 31 December
