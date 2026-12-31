<!-- HP-05.41 | plan | S -->
# Builder
`HP-05.41` [Low-Level Design](../../README.md) › Design Patterns › Creational Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A builder collects changes in private and publishes one valid object. The page goes from appending bytes to a growing buffer to typed builders that refuse to compile without a URL.

**Needs**: [Immutable Objects](../../building-blocks/immutable-objects/README.md). **Leads to**: [Factory Method](../factory-method/README.md), [Prototype](../prototype/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Construction Parameters -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Construction Parameters</h3></td>
    <td><code>CP-01</code></td><td>Telescoping Constructors</td><td>Which mistakes fourteen arguments hide</td></tr>
    <tr><td><code>CP-02</code></td><td>Named Arguments</td><td>Why Python, Kotlin and Swift rarely need the pattern</td></tr>
    <tr><td><code>CP-03</code></td><td>Functional Options</td><td>How C, Go and Rust solve the same problem</td></tr>
    <!-- Builder Mechanics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Builder Mechanics</h3></td>
    <td><code>BM-04</code></td><td>StringBuilder</td><td>Why 10,000 appends copy 50 million characters without it</td></tr>
    <tr><td><code>BM-05</code></td><td>Cross-Field Validation</td><td>Rules between fields, such as a GET with a body</td></tr>
    <tr><td><code>BM-06</code></td><td>Method Chaining</td><td>When the builder object never reaches the heap</td></tr>
    <tr><td><code>BM-07</code></td><td>Typestate</td><td>How a missing URL becomes a compile error</td></tr>
    <!-- Builder Pitfalls -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Builder Pitfalls</h3></td>
    <td><code>BP-08</code></td><td>Builder Reuse</td><td>When two requests share one header list</td></tr>
    <tr><td><code>BP-09</code></td><td>New Required Fields</td><td>Why year three breaks every caller at run time</td></tr>
    <tr><td><code>BP-10</code></td><td>Protobuf Builders</td><td>What copies cost at 100,000 messages per second</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Buffer**: Bytes appended in place, doubled when full
- [L1] **Step**: One call that changes private state
- [L2] **Build**: The moment where all rules are checked at once
- [L3] **Type**: A compiler that knows which steps are missing
- [L4] **Public API**: A new option without breaking 10,000 callers

## Reference object
HttpRequest with a URL, a method, 12 optional settings and a body

## Running example
A POST with a 5 s timeout and two headers, once complete, once without its URL
