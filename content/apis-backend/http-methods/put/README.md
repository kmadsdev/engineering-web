<!-- ENG-14.19 | plan | S -->
# PUT (Replace entire resource, idempotent)
`ENG-14.19` [Backend & APIs](../../README.md) › API Contracts › HTTP Methods

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

PUT means that afterwards the resource is what was sent, so a repeat is harmless and a missing field is a deletion. The page goes from one absent key to a ten-year-old client that quietly erases a field added last month.

**Needs**: [REST](../../request-response-styles/rest/README.md). **Leads to**: [PATCH (Partially update resource, not idempotent)](../patch/README.md), [Conditional Requests (If-Match)](../../correctness-patterns/conditional-requests/README.md), [Idempotency](../../correctness-patterns/idempotency/README.md), [DELETE (Remove data, idempotent)](../delete/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Replacement Semantics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Replacement Semantics</h3></td>
    <td><code>RS-01</code></td><td>Missing, Null & Default</td><td>Which of the three a server should store for an absent field</td></tr>
    <tr><td><code>RS-02</code></td><td>Create at a Known URL</td><td>When 201 answers a PUT, and why object stores work this way</td></tr>
    <tr><td><code>RS-03</code></td><td>Status Codes on Repeat</td><td>Why the second PUT may return 200 instead of 201</td></tr>
    <tr><td><code>RS-04</code></td><td>Read-Only Fields</td><td>What to do with an id, a total and a created_at in the body</td></tr>
    <!-- Concurrency & Evolution -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Concurrency & Evolution</h3></td>
    <td><code>CE-05</code></td><td>Delayed Retries</td><td>How a delayed retry brings back an old address</td></tr>
    <tr><td><code>CE-06</code></td><td>Lost Updates</td><td>What is lost without If-Match, in four steps</td></tr>
    <tr><td><code>CE-07</code></td><td>Old Clients & New Fields</td><td>Why every new field makes PUT more dangerous</td></tr>
    <tr><td><code>CE-08</code></td><td>PUT vs PATCH</td><td>A choice by size, writers and age of clients</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Absent key**: A field that isn't in the body
- [L1] **Whole representation**: The complete new state, not a change
- [L2] **Target**: A URL the client itself may choose
- [L3] **Repeat**: The same end state after one or five requests
- [L4] **Two writers**: The second one wins without knowing it
- [L5] **Old client**: Software that replaces what it can't see

## Reference endpoint
PUT /v1/orders/ord_7Q2M9KX4/address, with a delivery_note field added in 2026

## Running example
The client from 2016 corrects a street name and wipes the delivery note
