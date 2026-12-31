<!-- HP-05.15 | plan | S -->
# Realization
`HP-05.15` [Low-Level Design](../../README.md) › Object-Oriented Design › Class Relationships

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Realization is the link between a promise and the code that keeps it. The page goes from the compiler filling a table to certified database drivers and test kits that decide who may use a name.

**Needs**: [Interfaces](../../building-blocks/interfaces/README.md). **Leads to**: [Liskov Substitution](../../solid/liskov-substitution/README.md), [Class Diagrams](../../uml-diagrams/class-diagrams/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Compile-Time Conformance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Compile-Time Conformance</h3></td>
    <td><code>CT-01</code></td><td>Method Table Construction</td><td>At compile time in Java and Rust, at first use in Go</td></tr>
    <tr><td><code>CT-02</code></td><td>Explicit vs Implicit Conformance</td><td>How a matching method can realize an interface nobody meant</td></tr>
    <tr><td><code>CT-03</code></td><td>Orphan Rule</td><td>Why Rust limits who may connect a type to a trait</td></tr>
    <!-- Behavioural Conformance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Behavioural Conformance</h3></td>
    <td><code>BC-04</code></td><td>Comparator Overflow</td><td>How a - b lies about 2 billion and -2 billion</td></tr>
    <tr><td><code>BC-05</code></td><td>TimSort Contract Violation</td><td>How the sort notices a comparator that breaks its general contract</td></tr>
    <tr><td><code>BC-06</code></td><td>Property-Based Contract Tests</td><td>Random inputs that test sign, order and transitivity</td></tr>
    <!-- Standards & Certification -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Standards & Certification</h3></td>
    <td><code>SC-07</code></td><td>Compatibility Kits (TCK)</td><td>How the Java TCK and POSIX certification define "compatible"</td></tr>
    <tr><td><code>SC-08</code></td><td>Partial Implementations</td><td>JDBC methods that only throw "not supported"</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Slot**: A function address written into the table
- [L1] **Declaration**: implements, impl or just the right methods
- [L2] **Law**: What the compiler can't check, such as transitivity
- [L3] **Test kit**: One suite that every implementation must pass
- [L4] **Standard**: A name you may only use after the tests

## Reference contract
Comparator, realized by ByPrice and by a buggy ByPriceDescending that returns a - b

## Running example
Sorting 40 products with a comparator that breaks its own rules
