<!-- ENG-14.20 | plan | M -->
# PATCH (Partially update resource, not idempotent)
`ENG-14.20` [Backend & APIs](../../README.md) › API Contracts › HTTP Methods

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A patch is a description of a change, and JSON offers two of them that disagree about null and arrays. The page goes from the value null in one field to update masks and to configuration objects edited by several controllers at once.

**Needs**: [PUT (Replace entire resource, idempotent)](../put/README.md). **Leads to**: [Conditional Requests (If-Match)](../../correctness-patterns/conditional-requests/README.md), [Field Ownership (Server-Side Apply)](../../../devops-platform/kubernetes-internals/field-ownership/README.md), [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Patch Formats -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Patch Formats</h3></td>
    <td><code>PF-01</code></td><td>JSON Merge Patch</td><td>How null deletes, and why it can never store a null</td></tr>
    <tr><td><code>PF-02</code></td><td>JSON Patch</td><td>Six operations with paths, and the order they run in</td></tr>
    <tr><td><code>PF-03</code></td><td>Array Updates</td><td>Why one format replaces the whole list and the other counts positions</td></tr>
    <tr><td><code>PF-04</code></td><td>Patch Size Comparison</td><td>The same two changes as merge patch, JSON Patch and full PUT</td></tr>
    <!-- Server Processing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Server Processing</h3></td>
    <td><code>SP-05</code></td><td>Absent vs Null in Parsers</td><td>How Go, Java and TypeScript lose the difference while parsing</td></tr>
    <tr><td><code>SP-06</code></td><td>Patch Atomicity</td><td>What must happen when operation 3 of 4 fails</td></tr>
    <tr><td><code>SP-07</code></td><td>Result Validation</td><td>Why the patched order must be checked, not the patch</td></tr>
    <tr><td><code>SP-08</code></td><td>Protected Fields</td><td>How a status set by a client skips the payment</td></tr>
    <!-- Repeatability -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Repeatability</h3></td>
    <td><code>RE-09</code></td><td>Patch Idempotency</td><td>Why replace can be repeated and add to a list can't</td></tr>
    <tr><td><code>RE-10</code></td><td>Patch Preconditions</td><td>Two ways to patch only the version you have seen</td></tr>
    <!-- Production -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-11</code></td><td>Field Masks</td><td>How protobuf APIs name the fields that a patch may touch</td></tr>
    <tr><td><code>PR-12</code></td><td>Public API Conventions</td><td>Stripe's POST, GitHub's PATCH and the three patch types of Kubernetes</td></tr>
    <tr><td><code>PR-13</code></td><td>Accept-Patch</td><td>What Accept-Patch and 415 tell a client</td></tr>
    <tr><td><code>PR-14</code></td><td>Failures</td><td>Notes erased by a null default, the wrong item changed by index</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Null**: One word with two possible meanings
- [L1] **Operation**: add, remove, replace, move, copy and test
- [L2] **Patch document**: A media type that says how to read the change
- [L3] **Application**: All operations or none
- [L4] **Handler**: The difference between absent and null in a typed language
- [L5] **Concurrent editors**: Two changes that touch the same list
- [L6] **Platform**: Public APIs that had to choose one format for everybody

## Reference endpoint
PATCH /v1/orders/ord_7Q2M9KX4 with Merge Patch, JSON Patch and a field mask

## Running example
A clerk removes the delivery note and changes the second of three items
