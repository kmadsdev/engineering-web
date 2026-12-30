<!-- ENG-14.39 | plan | M -->
# Long-Running Operations
`ENG-14.39` [Backend & APIs](../../README.md) › API Contracts › Contract Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

When work takes longer than a connection may stay open, the work itself has to become a resource with an address. The page goes from a 202 with a link to exports of 40 million orders that survive deploys, impatience and cancellation.

**Needs**: [2xx Success](../../http-status-codes/2xx-success/README.md). **Leads to**: [Background & Scheduled Jobs](../../request-handling/background-scheduled-jobs/README.md), [Durable Execution (Temporal, Step Functions)](../../correctness-patterns/durable-execution/README.md), [Webhooks](../../push-streaming-styles/webhooks/README.md), [Leases](../../../distributed-systems/coordination-services/leases/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Operation Resource -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Operation Resource</h3></td>
    <td><code>OR-01</code></td><td>Synchronous Time Limit</td><td>Which time limit on the path decides, and why 10 s is already late</td></tr>
    <tr><td><code>OR-02</code></td><td>202 Response</td><td>What the 202 contains, and when the job must be stored</td></tr>
    <tr><td><code>OR-03</code></td><td>Operation States</td><td>Which steps are allowed, and why "done" needs an error inside</td></tr>
    <tr><td><code>OR-04</code></td><td>Duplicate Starts</td><td>How the second click finds the first export</td></tr>
    <!-- Completion Signals -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Completion Signals</h3></td>
    <td><code>CS-05</code></td><td>Polling Interval</td><td>How the server tells the client when to come back</td></tr>
    <tr><td><code>CS-06</code></td><td>Blocking Wait</td><td>How a request that blocks up to 10 s spares most clients a second one</td></tr>
    <tr><td><code>CS-07</code></td><td>Completion Webhooks</td><td>When a webhook is better, and why polling must stay possible</td></tr>
    <tr><td><code>CS-08</code></td><td>Progress Reporting</td><td>How to report percent when nobody knows the total</td></tr>
    <!-- Execution -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Execution</h3></td>
    <td><code>EX-09</code></td><td>Checkpoints</td><td>What is lost when a worker dies in minute 50 of 67</td></tr>
    <tr><td><code>EX-10</code></td><td>Cancellation</td><td>Why it is a request and not a fact, and what stays behind</td></tr>
    <tr><td><code>EX-11</code></td><td>Zombie Workers</td><td>How a job that was given away twice writes only one result</td></tr>
    <tr><td><code>EX-12</code></td><td>Fair Scheduling</td><td>How a 2 s job avoids waiting behind 67 minutes</td></tr>
    <tr><td><code>EX-13</code></td><td>Result Expiry</td><td>Where the file lies, who may fetch it and until when</td></tr>
    <tr><td><code>EX-14</code></td><td>Failures</td><td>Jobs that stay "running" for ever, exports started 40 times by a refresh</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Operation APIs Compared</td><td>Google operations, Azure headers, AWS describe calls and Stripe reports</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Link**: A Location that points to the work, not to the result
- [L1] **Operation**: A row with state, progress, result or error
- [L2] **Worker**: A process that can die at any row
- [L3] **Checkpoint**: The place where the next worker goes on
- [L4] **Client**: A loop that asks, or a webhook that waits
- [L5] **Queue**: Fair turns between a small job and a huge one
- [L6] **Product**: A progress bar that people believe

## Reference job
An export of 40,000,000 orders at 10,000 rows/s, which takes 67 minutes

## Running example
A customer starts the export, closes the laptop, starts it again and then cancels one
