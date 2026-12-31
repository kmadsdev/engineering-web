<!-- HP-05.27 | plan | M -->
# Liskov Substitution
`HP-05.27` [Low-Level Design](../../README.md) › Design Principles › SOLID

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A subtype must keep every promise of its parent, and signatures record only a few of them. The page goes from one failed assertion about a width to storage engines and clouds that claim to be compatible.

**Needs**: [Inheritance](../../four-pillars/inheritance/README.md), [Interfaces](../../building-blocks/interfaces/README.md). **Leads to**: [Composition Over Inheritance](../../coupling-cohesion/composition-over-inheritance/README.md), [Realization](../../class-relationships/realization/README.md), [Generics & Variance](../../../languages-compilers/types-paradigms/generics-variance/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Substitutability -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Substitutability</h3></td>
    <td><code>SU-01</code></td><td>Square-Rectangle Problem</td><td>Which sentence of the contract the lying subtype breaks</td></tr>
    <tr><td><code>SU-02</code></td><td>Mutability & Subtyping</td><td>Why an immutable square is a fine rectangle</td></tr>
    <tr><td><code>SU-03</code></td><td>Client Assumptions</td><td>The caller's assumptions define the contract, the author doesn't</td></tr>
    <!-- Subtype Rules -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Subtype Rules</h3></td>
    <td><code>SR-04</code></td><td>Preconditions & Postconditions</td><td>What a child may do to pre- and postconditions</td></tr>
    <tr><td><code>SR-05</code></td><td>Liskov-Wing Constraint on History</td><td>Why a mutable child of an immutable parent is illegal</td></tr>
    <tr><td><code>SR-06</code></td><td>Exception Compatibility</td><td>A new error type is a broken postcondition</td></tr>
    <tr><td><code>SR-07</code></td><td>Performance Expectations</td><td>Whether a subtype may be 1,000 times slower</td></tr>
    <!-- Variance -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Variance</h3></td>
    <td><code>VA-08</code></td><td>Covariance & Contravariance</td><td>Contravariance and covariance with one animal shelter</td></tr>
    <tr><td><code>VA-09</code></td><td>Java Array Covariance</td><td>Why storing an Integer in an Object[] can crash at run time</td></tr>
    <!-- Library Violations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Library Violations</h3></td>
    <td><code>LV-10</code></td><td>UnsupportedOperationException</td><td>Arrays.asList, a List that can't add</td></tr>
    <tr><td><code>LV-11</code></td><td>Short Reads</td><td>An input stream that returns fewer bytes, and half the callers get it wrong</td></tr>
    <tr><td><code>LV-12</code></td><td>Wire-Compatible Products</td><td>How far S3-compatible and Kafka-compatible really go</td></tr>
    <!-- Violation Detection -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Violation Detection</h3></td>
    <td><code>VD-13</code></td><td>Inherited Test Suites</td><td>How one suite serves 12 implementations</td></tr>
    <tr><td><code>VD-14</code></td><td>instanceof Checks</td><td>The smell that shows substitution already failed</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Contract Lab</td><td>One test suite that Rectangle passes and Square fails</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Assertion**: One line in a caller that suddenly fails
- [L1] **Method rule**: Accept at least as much, promise at least as much
- [L2] **History rule**: Never allow a change the parent forbids
- [L3] **Type system**: Variance, the part a compiler can check
- [L4] **Test suite**: The parent's tests run against every child
- [L5] **Market**: Products that claim to speak another product's protocol

## Reference types
Rectangle with width and height, Square below it, and a caller that stretches the width

## Running example
stretch(shape) doubles the width and expects the height to stay 5
