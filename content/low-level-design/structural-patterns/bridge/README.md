<!-- HP-05.45 | plan | S -->
# Bridge
`HP-05.45` [Low-Level Design](../../README.md) › Design Patterns › Structural Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

When shapes and renderers both grow, a tree needs a class for every pair. The page goes from one opaque pointer that keeps a C++ library compatible to kernels that join file systems and disks.

**Needs**: [Composition Over Inheritance](../../coupling-cohesion/composition-over-inheritance/README.md). **Leads to**: [Strategy](../../behavioral-patterns/strategy/README.md), [Abstract Factory](../../creational-patterns/abstract-factory/README.md), [Adapter](../adapter/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Independent Dimensions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Independent Dimensions</h3></td>
    <td><code>ID-01</code></td><td>Class Count Arithmetic</td><td>Why 4 × 5 classes become 4 + 5</td></tr>
    <tr><td><code>ID-02</code></td><td>Implementor Interface</td><td>SMS has 160 characters, mail has attachments</td></tr>
    <tr><td><code>ID-03</code></td><td>Bridge vs Strategy vs Adapter</td><td>The same picture drawn for three different reasons</td></tr>
    <!-- Opaque Pointers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Opaque Pointers</h3></td>
    <td><code>OP-04</code></td><td>Pimpl Idiom</td><td>How Qt adds fields for years without breaking a binary</td></tr>
    <tr><td><code>OP-05</code></td><td>Indirection Cost</td><td>The price of the hidden half</td></tr>
    <!-- System Bridges -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>System Bridges</h3></td>
    <td><code>SB-06</code></td><td>VFS & Block Layer</td><td>How 50 file systems meet every kind of disk</td></tr>
    <tr><td><code>SB-07</code></td><td>ODBC & JDBC</td><td>One narrow waist for programs and databases, and the SQL that leaks past it</td></tr>
    <tr><td><code>SB-08</code></td><td>Unneeded Bridges</td><td>How to recognize a bridge to nowhere</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Opaque pointer**: A class whose size never changes for its users
- [L1] **Two hierarchies**: 4 + 5 classes instead of 4 × 5
- [L2] **Narrow waist**: A small interface that both sides meet at
- [L3] **Binary interface**: Libraries replaced without a rebuild
- [L4] **Kernel**: Any file system on any disk

## Reference design
4 message types times 5 delivery channels, 20 classes in a tree or 9 with a bridge

## Running example
An "invoice overdue" message goes out by SMS, then by a sixth channel added later
