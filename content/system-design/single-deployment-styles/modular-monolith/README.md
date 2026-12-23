<!-- AD-07.24 | plan | M -->
# Modular Monolith
`AD-07.24` [System Design](../../README.md) › Architecture Styles › Single-Deployment Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The boundary matters more than the wire. The page starts with one SQL join across two modules, the smallest crack in the wall, and ends with a codebase where a module can become a service in a week, or never has to.

**Needs**: [Monolith](../monolith/README.md), [High Cohesion & Low Coupling](../../../low-level-design/coupling-cohesion/high-cohesion-low-coupling/README.md). **Leads to**: [Bounded Contexts](../../domain-driven-design/bounded-contexts/README.md), [Service Decomposition](../../microservice-patterns/service-decomposition/README.md), [Microservices](../../distributed-styles/microservices/README.md), [Encapsulation](../../../low-level-design/four-pillars/encapsulation/README.md), [Plug-In Architecture (Microkernel)](../plug-in-architecture/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Module Boundaries -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Module Boundaries</h3></td>
    <td><code>MB-01</code></td><td>Cross-Module Joins</td><td>How a boundary dies in one line of SQL</td></tr>
    <tr><td><code>MB-02</code></td><td>Public Module Interface</td><td>Public interface, hidden inside</td></tr>
    <tr><td><code>MB-03</code></td><td>Compiler-Enforced Visibility</td><td>Packages, visibility and build targets in Java, Go and Ruby</td></tr>
    <tr><td><code>MB-04</code></td><td>Architecture Tests</td><td>Dependency tests and what to do with 400 old violations</td></tr>
    <!-- Module Data -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Module Data</h3></td>
    <td><code>MD-05</code></td><td>Schema per Module</td><td>Roles and grants that make the rule real</td></tr>
    <tr><td><code>MD-06</code></td><td>Cross-Module Transactions</td><td>When to allow it and what it costs later</td></tr>
    <tr><td><code>MD-07</code></td><td>In-Process Events</td><td>Decoupling without a broker, and its crash window</td></tr>
    <tr><td><code>MD-08</code></td><td>Cross-Module Reads</td><td>Call, copy or view</td></tr>
    <!-- Teams & Evolution -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Teams & Evolution</h3></td>
    <td><code>TE-09</code></td><td>Code Ownership</td><td>How review rights follow the walls</td></tr>
    <tr><td><code>TE-10</code></td><td>Single Deployment Limit</td><td>What modules don't fix</td></tr>
    <tr><td><code>TE-11</code></td><td>Module Extraction</td><td>The week in which Shipping becomes a service</td></tr>
    <tr><td><code>TE-12</code></td><td>Shopify Packwerk</td><td>What Packwerk found and what they changed their mind about</td></tr>
    <tr><td><code>TE-13</code></td><td>Shared-Kernel Creep</td><td>How the tenth module swallowed the other nine</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Code Lab</td><td>A script that finds forbidden imports in a small repository</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Import**: The crack that starts the erosion
- [L1] **Interface**: The only door of a module
- [L2] **Schema**: Tables that only one module may touch
- [L3] **Transaction**: The temptation to change two modules at once
- [L4] **Artifact**: Nine modules, one deploy
- [L5] **Option**: A module that could leave

## Reference shop
Maré in 2023, 1 artifact, 9 modules, 26 engineers, 1 PostgreSQL with 9 schemas

## Running example
The module Shipping, from a folder that everybody imports to a wall with one door
