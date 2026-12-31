<!-- HP-05.61 | plan | S -->
# Interpreter
`HP-05.61` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

If users keep asking for new rules, give them a language, but a small one. The page goes from a node with an eval method to filter languages that a kernel compiles and proves safe.

**Needs**: [Composite](../../structural-patterns/composite/README.md). **Leads to**: [Visitor](../visitor/README.md), [Interpreters & Bytecode](../../../languages-compilers/from-source-to-execution/interpreters-bytecode/README.md), [Design a Rules Engine](../../hard-problems/design-a-rules-engine/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Expression Evaluation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Expression Evaluation</h3></td>
    <td><code>EE-01</code></td><td>Expression Trees</td><td>What the parser hands over and what eval does</td></tr>
    <tr><td><code>EE-02</code></td><td>Tree Walking, Closures & Bytecode</td><td>Tree walk, closures and bytecode, measured</td></tr>
    <tr><td><code>EE-03</code></td><td>Syntax Error Messages</td><td>Position, expected token and a hint</td></tr>
    <!-- Untrusted Expressions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Untrusted Expressions</h3></td>
    <td><code>UE-04</code></td><td>Non-Turing-Complete Languages</td><td>Why some languages leave out loops on purpose</td></tr>
    <tr><td><code>UE-05</code></td><td>eval() Injection</td><td>How handing the text to Python hands over the server</td></tr>
    <tr><td><code>UE-06</code></td><td>eBPF Verifier</td><td>Checking before running</td></tr>
    <!-- Language Growth -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Language Growth</h3></td>
    <td><code>LG-07</code></td><td>Configuration Language Creep</td><td>How 6 operators grow into a programming language</td></tr>
    <tr><td><code>LG-08</code></td><td>Embedded Languages (CEL, Lua, Starlark)</td><td>SQL, CEL, Lua and Starlark as ready answers</td></tr>
    <tr><td><code>LG-09</code></td><td>Language Versioning</td><td>Why version 2 needs the filters of all customers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Filter Lab</td><td>A complete filter language in 90 lines of Python</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Node**: An object with an eval method
- [L1] **Tree**: 7 nodes for one filter
- [L2] **Bytecode**: A flat list that avoids the pointers
- [L3] **Sandbox**: Limits on time, memory and reach
- [L4] **Product**: A language that customers write and you maintain for ever

## "Reference language
Alert filters such as cpu > 90 and region = \"eu\", with 6 operators"

## Running example
That filter runs against 50,000 metrics per second
