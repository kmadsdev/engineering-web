<!-- HP-05.57 | plan | M -->
# Visitor
`HP-05.57` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A visitor picks code by two types, the node's and the operation's, in languages that can only pick by one. The page goes from two virtual calls in a row to compilers with 100 passes over the same tree.

**Needs**: [Polymorphism](../../four-pillars/polymorphism/README.md), [Composite](../../structural-patterns/composite/README.md). **Leads to**: [Interpreter](../interpreter/README.md), [Abstract Syntax Trees](../../../languages-compilers/compiler-front-end/abstract-syntax-trees/README.md), [Algebraic Data Types](../../../languages-compilers/types-paradigms/algebraic-data-types/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Double Dispatch -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Double Dispatch</h3></td>
    <td><code>DD-01</code></td><td>accept & visit</td><td>How two single dispatches make a double one</td></tr>
    <tr><td><code>DD-02</code></td><td>instanceof Chains</td><td>Order, forgotten cases and cost</td></tr>
    <tr><td><code>DD-03</code></td><td>Pattern Matching</td><td>Sealed types and switch in Java 21, match in Rust</td></tr>
    <tr><td><code>DD-04</code></td><td>Visitor vs Switch Benchmark</td><td>Two calls against one switch, measured on a million nodes</td></tr>
    <!-- Traversal -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Traversal</h3></td>
    <td><code>TR-05</code></td><td>Traversal Responsibility</td><td>The node, the visitor or a separate walker</td></tr>
    <tr><td><code>TR-06</code></td><td>Result Accumulation</td><td>Return values, fields and a stack of scopes</td></tr>
    <tr><td><code>TR-07</code></td><td>Enter & Leave Hooks</td><td>Why a scope needs both moments</td></tr>
    <tr><td><code>TR-08</code></td><td>Tree Rewriting</td><td>Rebuild, replace or edit in place</td></tr>
    <!-- Node Type Evolution -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Node Type Evolution</h3></td>
    <td><code>NT-09</code></td><td>New Node Types</td><td>Every visitor breaks at node type 61, and why that may be what you want</td></tr>
    <tr><td><code>NT-10</code></td><td>Default Visitor Methods</td><td>How a base visitor turns a compile error into a silent skip</td></tr>
    <!-- Visitors in Compilers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Visitors in Compilers</h3></td>
    <td><code>VC-11</code></td><td>RecursiveASTVisitor</td><td>How Clang visits nodes without virtual calls</td></tr>
    <tr><td><code>VC-12</code></td><td>ESLint Rule Traversal</td><td>How 200 lint rules share one walk</td></tr>
    <tr><td><code>VC-13</code></td><td>ANTLR Visitors</td><td>What ANTLR writes from a grammar</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Expression Lab</td><td>Three operations as visitor and as pattern match, in Java and Python</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Two indirect calls**: accept, then visit
- [L1] **Node**: A type that lets a stranger in
- [L2] **Pass**: One operation over all node types, in one file
- [L3] **Compiler**: 100 passes over a tree of a million nodes
- [L4] **Tool ecosystem**: Linters written by people who don't own the tree

## Reference tree
An expression language with Number, Add, Multiply and Variable, and 3 operations

## Running example
(2 + x) * 3 is printed, evaluated with x = 4, and simplified
