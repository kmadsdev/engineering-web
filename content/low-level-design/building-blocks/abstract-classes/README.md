<!-- HP-05.04 | plan | S -->
# Abstract Classes
`HP-05.04` [Low-Level Design](../../README.md) › Object-Oriented Design › Building Blocks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An abstract class shares both state and an unfinished algorithm with its children. The page goes from a table slot that points at a crash handler to framework base classes that nobody can change any more.

**Needs**: [Interfaces](../interfaces/README.md), [Inheritance](../../four-pillars/inheritance/README.md). **Leads to**: [Template Method](../../behavioral-patterns/template-method/README.md), [Composition Over Inheritance](../../coupling-cohesion/composition-over-inheritance/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Compiled Form -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Compiled Form</h3></td>
    <td><code>CF-01</code></td><td>Pure Virtual Functions</td><td>Which function sits in the slot nobody filled</td></tr>
    <tr><td><code>CF-02</code></td><td>Abstract Class Constructors</td><td>Why a class you can't create still has to initialize its buffer</td></tr>
    <tr><td><code>CF-03</code></td><td>Virtual Calls in Constructors</td><td>What an overridden method sees when the parent constructor calls it</td></tr>
    <!-- Abstract Class vs Interface -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Abstract Class vs Interface</h3></td>
    <td><code>AC-04</code></td><td>Shared State</td><td>What interfaces with default methods still can't hold</td></tr>
    <tr><td><code>AC-05</code></td><td>Skeletal Implementations</td><td>How Java offers AbstractList beside List without forcing it</td></tr>
    <tr><td><code>AC-06</code></td><td>Single Inheritance Limit</td><td>What a child loses when it spends its only superclass</td></tr>
    <!-- Framework Base Classes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Framework Base Classes</h3></td>
    <td><code>FB-07</code></td><td>Protected Members</td><td>Why a field for children becomes API for strangers</td></tr>
    <tr><td><code>FB-08</code></td><td>HttpServlet & Annotations</td><td>How frameworks moved from base classes to annotations and functions</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Empty slot**: The entry for parseRecord points at a handler that aborts
- [L1] **Base part**: The parent's fields sit inside every child
- [L2] **Constructor order**: The parent runs before the child exists
- [L3] **Hierarchy**: One skeleton with 30 children
- [L4] **Framework**: A base class that customers extend

## Reference class
FileParser with a 64 KiB buffer, open and close done, parseRecord left to the child

## Running example
CsvParser reads a file of three records through the skeleton of FileParser
