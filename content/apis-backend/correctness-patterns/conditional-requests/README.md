<!-- ENG-14.64 | plan | S -->
# Conditional Requests (If-Match)
`ENG-14.64` [Backend & APIs](../../README.md) › Server-Side Engineering › Correctness Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A client sends back the version it saw, and the server refuses the change when that version is no longer the current one. The page goes from one compared string to teams that edit the same object all day without a single lock held over the network.

**Needs**: [HTTP Caching (ETag, Cache-Control)](../../http-messages/http-caching/README.md), [PUT (Replace entire resource, idempotent)](../../http-methods/put/README.md). **Leads to**: [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md), [PATCH (Partially update resource, not idempotent)](../../http-methods/patch/README.md), [Leases](../../../distributed-systems/coordination-services/leases/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Version Checks -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Version Checks</h3></td>
    <td><code>VC-01</code></td><td>Lost Update</td><td>How the second clerk erases the first without an error</td></tr>
    <tr><td><code>VC-02</code></td><td>Atomic Compare & Write</td><td>Why the check and the write must be the same UPDATE</td></tr>
    <tr><td><code>VC-03</code></td><td>Strong vs Weak ETags</td><td>Why a weak ETag can't protect a write</td></tr>
    <tr><td><code>VC-04</code></td><td>If-None-Match for Creation</td><td>How If-None-Match with a star stops two creators</td></tr>
    <!-- Conflict Handling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Conflict Handling</h3></td>
    <td><code>CH-05</code></td><td>Reload, Merge & Prompt</td><td>What to do for a counter, a text and a price</td></tr>
    <tr><td><code>CH-06</code></td><td>Ambiguous 412</td><td>How to find out that the change was your own</td></tr>
    <tr><td><code>CH-07</code></td><td>428 Precondition Required</td><td>When 428 is worth the anger of old clients</td></tr>
    <tr><td><code>CH-08</code></td><td>Write Contention</td><td>How many attempts fail when 20 writers want one row</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-09</code></td><td>Object Store & Kubernetes Preconditions</td><td>How object stores and controllers live from it</td></tr>
    <tr><td><code>PR-10</code></td><td>Failures</td><td>A check in memory and a write in SQL, ETags changed by a proxy</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Version**: A number or a hash in quotes
- [L1] **Comparison**: One condition in the UPDATE itself
- [L2] **Refusal**: 412, and a decision for the client
- [L3] **Client**: Reload, merge or ask the person
- [L4] **Contract**: An API that demands a condition with 428
- [L5] **Ecosystem**: Object stores and controllers built on this one check

## Reference order
ord_7Q2M9KX4 at version 7, edited by two clerks within 40 s

## Running example
Both clerks open version 7, one saves version 8, and the other gets a 412
