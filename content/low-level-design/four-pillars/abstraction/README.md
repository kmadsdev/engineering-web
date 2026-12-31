<!-- HP-05.08 | plan | M -->
# Abstraction
`HP-05.08` [Low-Level Design](../../README.md) › Object-Oriented Design › Four Pillars

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An abstraction lets you think about less, and it fails when the hidden part decides the result. The page goes from a register that hides a voltage to a storage API that hides a data center.

**Needs**: [Encapsulation](../encapsulation/README.md), [Interfaces](../../building-blocks/interfaces/README.md). **Leads to**: [Deep vs Shallow Modules](../../coupling-cohesion/deep-vs-shallow-modules/README.md), [Facade](../../structural-patterns/facade/README.md), [Bounded Contexts](../../../system-design/domain-driven-design/bounded-contexts/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Information Hiding -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Information Hiding</h3></td>
    <td><code>IH-01</code></td><td>The read() System Call</td><td>Every layer that hides below one line of code</td></tr>
    <tr><td><code>IH-02</code></td><td>Relevant Details</td><td>Why a hidden detail must never decide the result for the caller</td></tr>
    <tr><td><code>IH-03</code></td><td>Specification vs Implementation</td><td>What a caller may assume, and what only happens to be true</td></tr>
    <!-- Abstraction Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Abstraction Cost</h3></td>
    <td><code>AC-04</code></td><td>Zero-Cost Abstractions</td><td>Which abstractions the compiler removes and which it can't</td></tr>
    <tr><td><code>AC-05</code></td><td>Pass-Through Layers</td><td>How seven thin layers cost more reading than they save</td></tr>
    <!-- Leaky Abstractions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Leaky Abstractions</h3></td>
    <td><code>LA-06</code></td><td>Remote Calls as Local Calls</td><td>How a loop over rows hides a network, one round trip per field</td></tr>
    <tr><td><code>LA-07</code></td><td>Row-Major vs Column-Major Order</td><td>When the cache shows through two arrays with the same interface</td></tr>
    <tr><td><code>LA-08</code></td><td>close() Errors</td><td>The error that a stream abstraction forgets to mention</td></tr>
    <tr><td><code>LA-09</code></td><td>NFS Hangs</td><td>How a network hangs a program that only reads a file</td></tr>
    <!-- Abstraction Design -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Abstraction Design</h3></td>
    <td><code>AB-10</code></td><td>Rule of Three</td><td>Why the shape is guesswork until the third caller</td></tr>
    <tr><td><code>AB-11</code></td><td>Wrong Abstraction</td><td>How to walk back from a shared function with 9 flags</td></tr>
    <tr><td><code>AB-12</code></td><td>Overloaded Domain Terms</td><td>When one word, customer, mixes two teams' ideas</td></tr>
    <tr><td><code>AB-13</code></td><td>Durable Abstractions</td><td>What files, sockets and SQL got right for 50 years</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Voltage and bit**: The first detail that gets hidden
- [L1] **Instruction**: A load that hides 4 levels of cache
- [L2] **File**: Bytes in order, wherever they live
- [L3] **Library**: One call that hides a protocol
- [L4] **Service**: An API that hides a fleet
- [L5] **Vocabulary**: The words a whole company thinks with

## Reference abstraction
A file as a stream of bytes, with open, read, write, seek and close

## Running example
One program reads line 1 of notes.txt from an SSD, a pipe, a network share and /proc
