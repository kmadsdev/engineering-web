<!-- HP-05.14 | plan | M -->
# Dependency
`HP-05.14` [Low-Level Design](../../README.md) › Object-Oriented Design › Class Relationships

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A depends on B when a change in B can break A. The page goes from an undefined symbol in an object file to a build graph where one header triggers a two-hour rebuild.

**Needs**: [Static vs Dynamic Linking](../../../languages-compilers/compiler-back-end/static-vs-dynamic-linking/README.md), [Directed Acyclic Graphs (DAGs)](../../../data-structures-algorithms/graphs/directed-acyclic-graphs/README.md). **Leads to**: [Dependency Inversion](../../solid/dependency-inversion/README.md), [Dependency Injection](../../coupling-cohesion/dependency-injection/README.md), [High Cohesion & Low Coupling](../../coupling-cohesion/high-cohesion-low-coupling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Kinds of Dependency -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Kinds of Dependency</h3></td>
    <td><code>KD-01</code></td><td>Undefined Symbols</td><td>What the linker needs from another file</td></tr>
    <tr><td><code>KD-02</code></td><td>Hidden Dependencies</td><td>Parameter, import, global or clock, and which ones the signature shows</td></tr>
    <tr><td><code>KD-03</code></td><td>Compile-Time vs Run-Time Dependencies</td><td>Which ones break the build and which ones break the night</td></tr>
    <tr><td><code>KD-04</code></td><td>Shared Database Tables</td><td>The dependency that no import reveals</td></tr>
    <!-- Dependency Graph -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Dependency Graph</h3></td>
    <td><code>DG-05</code></td><td>Fan-In & Fan-Out</td><td>Why common is dangerous and main isn't</td></tr>
    <tr><td><code>DG-06</code></td><td>Dependency Cycles</td><td>Why two modules in a cycle are one module</td></tr>
    <tr><td><code>DG-07</code></td><td>Transitive Impact</td><td>How far a change to Money travels, and what must be rebuilt</td></tr>
    <tr><td><code>DG-08</code></td><td>Dependency Breaking</td><td>Invert it, move the type, or copy ten lines</td></tr>
    <!-- Third-Party Packages -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Third-Party Packages</h3></td>
    <td><code>TP-09</code></td><td>Diamond Dependencies</td><td>What happens when two libraries want different versions of a third</td></tr>
    <tr><td><code>TP-10</code></td><td>Transitive Dependencies</td><td>How one direct import brings in packages that nobody chose</td></tr>
    <tr><td><code>TP-11</code></td><td>Total Cost of a Dependency</td><td>Updates, licenses, start-up time and attack surface</td></tr>
    <!-- Architecture Enforcement -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Architecture Enforcement</h3></td>
    <td><code>AE-12</code></td><td>Architecture Tests</td><td>How ArchUnit and import linters hold a layer rule</td></tr>
    <tr><td><code>AE-13</code></td><td>Header Include Cost</td><td>What one header included everywhere costs 1,000 engineers per day</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Graph Lab</td><td>A script that finds cycles and rebuild sets in a real import graph</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Symbol**: A name in an object file that someone else must define
- [L1] **Import**: One line that ties two files together
- [L2] **Module graph**: 120 nodes that must not form a cycle
- [L3] **Package**: Versions chosen by a resolver
- [L4] **Build**: A changed node rebuilds everything above it
- [L5] **Supply chain**: Code by people you don't know

## Reference codebase
shop, with 120 modules, 640 import edges and one module called common

## Running example
One field is renamed in common/Money, and the change walks through the graph
