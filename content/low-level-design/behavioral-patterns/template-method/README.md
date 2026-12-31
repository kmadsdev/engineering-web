<!-- HP-05.56 | plan | S -->
# Template Method
`HP-05.56` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The skeleton calls you, you don't call it. The page goes from a virtual call to your own object up to test frameworks and servers that run the steps of strangers.

**Needs**: [Abstract Classes](../../building-blocks/abstract-classes/README.md). **Leads to**: [Strategy](../strategy/README.md), [Factory Method](../../creational-patterns/factory-method/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Inversion of Control -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Inversion of Control</h3></td>
    <td><code>IC-01</code></td><td>Hollywood Principle</td><td>What changes when the library holds the main loop</td></tr>
    <tr><td><code>IC-02</code></td><td>Abstract Steps, Hooks & Final Skeletons</td><td>Abstract steps, empty hooks and final skeletons</td></tr>
    <tr><td><code>IC-03</code></td><td>Missing super Calls</td><td>How a missing line skips the parent's step without an error</td></tr>
    <!-- Alternatives to Inheritance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Alternatives to Inheritance</h3></td>
    <td><code>AT-04</code></td><td>Higher-Order Functions</td><td>The same skeleton with two function arguments</td></tr>
    <tr><td><code>AT-05</code></td><td>with, using & defer</td><td>Languages that made setup and teardown a statement</td></tr>
    <tr><td><code>AT-06</code></td><td>pytest Fixtures</td><td>How yield splits one function into setUp and tearDown</td></tr>
    <!-- Framework Hooks -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Framework Hooks</h3></td>
    <td><code>FH-07</code></td><td>JUnit Lifecycle</td><td>What runs when setUp throws</td></tr>
    <tr><td><code>FH-08</code></td><td>Hook Compatibility</td><td>How a framework adds a hook without breaking 100,000 subclasses</td></tr>
    <tr><td><code>FH-09</code></td><td>Inverted Stack Traces</td><td>Reading a stack where your code is in the middle</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Self call**: A virtual call on this
- [L1] **Hook**: An empty method you may fill
- [L2] **Skeleton**: Order, cleanup and error handling in one place
- [L3] **Framework**: Code that calls yours
- [L4] **Upgrade**: A new step in a skeleton that others have filled

## Reference skeleton
A test runner with setUp, test body and tearDown, run for 2,000 tests

## Running example
setUp fails, and the question is whether tearDown still runs
