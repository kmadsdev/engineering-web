<!-- HP-05.09 | plan | M -->
# Inheritance
`HP-05.09` [Low-Level Design](../../README.md) › Object-Oriented Design › Four Pillars

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Inheritance puts the parent's bytes inside the child and the parent's future inside your release plan. The page goes from two table pointers in one object to frameworks whose base classes can never change.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md). **Leads to**: [Polymorphism](../polymorphism/README.md), [Abstract Classes](../../building-blocks/abstract-classes/README.md), [Liskov Substitution](../../solid/liskov-substitution/README.md), [Composition Over Inheritance](../../coupling-cohesion/composition-over-inheritance/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Object Layout -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Object Layout</h3></td>
    <td><code>OL-01</code></td><td>Base Subobject</td><td>Why the parent sits at offset 0 and a cast to it costs nothing</td></tr>
    <tr><td><code>OL-02</code></td><td>Multiple Inheritance & Thunks</td><td>Why two parents need two table pointers, and how a thunk repairs this</td></tr>
    <tr><td><code>OL-03</code></td><td>Virtual Base Classes</td><td>What C++ stores to keep only one Shape in a diamond</td></tr>
    <tr><td><code>OL-04</code></td><td>Object Slicing</td><td>What is left of a Circle that is copied into a Shape</td></tr>
    <!-- Method Lookup -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Method Lookup</h3></td>
    <td><code>ML-05</code></td><td>C3 Linearization</td><td>How Python's super() reaches a class that isn't your parent</td></tr>
    <tr><td><code>ML-06</code></td><td>Subtyping vs Subclassing</td><td>Two ideas that share one keyword</td></tr>
    <!-- Hierarchy Evolution -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Hierarchy Evolution</h3></td>
    <td><code>HE-07</code></td><td>Fragile Base Class</td><td>How HashSet.addAll counts every element twice</td></tr>
    <tr><td><code>HE-08</code></td><td>Refused Bequest</td><td>How Properties inherits Hashtable methods it would like to refuse</td></tr>
    <tr><td><code>HE-09</code></td><td>Virtual Methods & ABI Breaks</td><td>Why a C++ library can't grow its base class in the middle</td></tr>
    <tr><td><code>HE-10</code></td><td>Protected API Support</td><td>What it means to support subclasses you can't see</td></tr>
    <!-- Inheritance Control -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Inheritance Control</h3></td>
    <td><code>IC-11</code></td><td>final by Default</td><td>Why Kotlin and Effective Java close classes until someone designs them for children</td></tr>
    <tr><td><code>IC-12</code></td><td>Sealed Classes</td><td>How a closed set of children gives the compiler its checks back</td></tr>
    <tr><td><code>IC-13</code></td><td>Appropriate Uses of Inheritance</td><td>UI toolkits, exceptions and AST nodes, where the parent still wins</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Layout Lab</td><td>A program that prints addresses before and after each cast</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Base subobject**: The parent's fields at offset 0
- [L1] **Pointer adjustment**: A cast that adds 16 to an address
- [L2] **Override**: A slot in the table that now points elsewhere
- [L3] **Hierarchy**: Four levels where a reader looks for one method
- [L4] **Framework**: Base classes in other people's code

## Reference hierarchy
Shape with an id, Rectangle and Circle below it, and Sprite that inherits from Shape and Drawable

## Running example
One Sprite is passed as a Drawable pointer, and the address changes on the way
