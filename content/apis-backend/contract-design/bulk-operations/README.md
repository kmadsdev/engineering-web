<!-- ENG-14.38 | plan | M -->
# Bulk Operations
`ENG-14.38` [Backend & APIs](../../README.md) › API Contracts › Contract Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Putting 1,000 changes into one request saves round trips and creates a new problem, a result that is neither success nor failure. The page goes from one bad row in a batch to nightly imports that hold locks while customers try to pay.

**Needs**: [POST (Create data, not safe, not idempotent)](../../http-methods/post/README.md), [Idempotency](../../correctness-patterns/idempotency/README.md). **Leads to**: [Long-Running Operations](../long-running-operations/README.md), [2xx Success](../../http-status-codes/2xx-success/README.md), [Noisy Neighbors](../../../system-design/multi-tenancy/noisy-neighbors/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Batch Semantics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Batch Semantics</h3></td>
    <td><code>BS-01</code></td><td>Round-Trip Savings</td><td>1,000 changes one by one at 80 ms against one request, 80 s against 1</td></tr>
    <tr><td><code>BS-02</code></td><td>Atomic vs Independent Items</td><td>Which one a price list needs, and which one a payroll</td></tr>
    <tr><td><code>BS-03</code></td><td>Partial Failure Response</td><td>How to name the 3 failures so that a program can fix only those</td></tr>
    <tr><td><code>BS-04</code></td><td>Duplicate Items</td><td>What two changes of one order in one batch should do</td></tr>
    <!-- Retries -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Retries</h3></td>
    <td><code>RE-05</code></td><td>Item-Level Idempotency Keys</td><td>How row 601 is found after the connection broke</td></tr>
    <tr><td><code>RE-06</code></td><td>Continuation Tokens</td><td>How a server that stopped early says where to go on</td></tr>
    <!-- Database Execution -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Database Execution</h3></td>
    <td><code>DE-07</code></td><td>Multi-Row Statements</td><td>What the database does with 1,000 rows in one INSERT, and with 1,000 INSERTs</td></tr>
    <tr><td><code>DE-08</code></td><td>Batch Size</td><td>Where bigger stops being faster, measured in rows per second</td></tr>
    <tr><td><code>DE-09</code></td><td>Lock Ordering & Deadlocks</td><td>Why two batches in different order block each other for ever</td></tr>
    <!-- Limits & Alternatives -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Limits & Alternatives</h3></td>
    <td><code>LA-10</code></td><td>Rate Limit Accounting</td><td>Whether 1,000 items cost 1 token or 1,000</td></tr>
    <tr><td><code>LA-11</code></td><td>File Imports</td><td>When JSON arrays end and an upload with a job begins</td></tr>
    <tr><td><code>LA-12</code></td><td>HTTP Request Batching</td><td>Why some APIs wrapped whole requests in one, and gave it up</td></tr>
    <tr><td><code>LA-13</code></td><td>Failures</td><td>A retry that raised prices twice, a batch that filled the lock table</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Code Lab</td><td>Rows per second against batch size on a real database</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Item**: One change with its own key and its own result
- [L1] **Batch**: An array in a single request
- [L2] **Transaction**: Everything together, or groups of 100
- [L3] **Answer**: A list of results that must match the input
- [L4] **Lock**: Rows that other customers wait for
- [L5] **Import job**: A file with a million lines and a report
- [L6] **Neighbors**: Interactive users who share the database with it

## Reference batch
POST /v1/orders/bulk with 1,000 price corrections, 3 of them invalid

## Running example
The connection breaks after row 600, and the client sends all 1,000 again
