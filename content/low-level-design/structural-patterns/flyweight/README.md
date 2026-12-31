<!-- HP-05.49 | plan | S -->
# Flyweight
`HP-05.49` [Low-Level Design](../../README.md) › Design Patterns › Structural Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

If most objects repeat the same facts, store the facts once and point at them. The page goes from an 8-byte pointer replaced by a 2-byte index to interned strings in compilers and JSON parsers.

**Needs**: [Immutable Objects](../../building-blocks/immutable-objects/README.md), [Object Equality & Hashing](../../building-blocks/object-equality-hashing/README.md). **Leads to**: [Object Pool](../../creational-patterns/object-pool/README.md), [Prototype](../../creational-patterns/prototype/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Shared State Split -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Shared State Split</h3></td>
    <td><code>SS-01</code></td><td>Intrinsic & Extrinsic State</td><td>Intrinsic and extrinsic state of one letter</td></tr>
    <tr><td><code>SS-02</code></td><td>Memory Savings</td><td>Why one million characters need 200 MB or 2 MB</td></tr>
    <tr><td><code>SS-03</code></td><td>Shared Object Immutability</td><td>What one write to a shared style would do</td></tr>
    <!-- Flyweight Pool -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Flyweight Pool</h3></td>
    <td><code>FP-04</code></td><td>Interning</td><td>The lookup table, its lock and its cost</td></tr>
    <tr><td><code>FP-05</code></td><td>Pointer Comparison of Symbols</td><td>How interned names make a compiler faster</td></tr>
    <tr><td><code>FP-06</code></td><td>Weak Reference Pools</td><td>Weak references and the intern pool that never shrank</td></tr>
    <!-- Flyweights in Runtimes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Flyweights in Runtimes</h3></td>
    <td><code>FR-07</code></td><td>Boxed Integer Cache</td><td>How Integer.valueOf(127) shows through ==</td></tr>
    <tr><td><code>FR-08</code></td><td>String Deduplication</td><td>How G1 shares them behind your back</td></tr>
    <tr><td><code>FR-09</code></td><td>Dictionary Encoding</td><td>The same trick in columnar files</td></tr>
    <tr><td><code>FR-10</code></td><td>Structure of Arrays</td><td>When the objects themselves shouldn't exist</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Index**: 2 bytes instead of a pointer of 8
- [L1] **Shared part**: One immutable record per style
- [L2] **Pool**: A table that finds the existing one
- [L3] **Heap**: 200 MB that become about 2
- [L4] **Fleet**: Memory per process times 10,000 processes

## Reference document
1 million characters that use 90 different glyph styles of 200 bytes each

## Running example
The letter "e" appears 110,000 times and is stored once
