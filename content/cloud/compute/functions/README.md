<!-- NW-13.15 | plan | L -->
# Functions (Lambda, Cloud Run Functions)
`NW-13.15` [Cloud](../../README.md) › Cloud Services › Compute

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A function service finds a warm sandbox for each request in a few milliseconds, or builds one. The page starts at the HTTP call with which the sandbox asks for its next event, explains workers, slots, queues and retries, and ends at bills where the same code is the cheapest or the most expensive choice of the company.

**Needs**: [MicroVMs](../../../operating-systems-virtualization/machine-virtualization/microvms/README.md), [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md). **Leads to**: [Cold Starts](../cold-starts/README.md), [Edge Functions (Cloudflare Workers, Lambda@Edge)](../edge-functions/README.md), [Managed Containers (ECS, Fargate, Cloud Run)](../managed-containers/README.md), [Sandboxing (gVisor, Firecracker)](../../../security/hardening/sandboxing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Execution Environment -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Execution Environment</h3></td>
    <td><code>EE-01</code></td><td>Lambda Runtime API</td><td>How a loop around one HTTP GET becomes a serverless function</td></tr>
    <tr><td><code>EE-02</code></td><td>Freeze & Thaw</td><td>What happens to threads, timers, sockets and clocks in the pause</td></tr>
    <tr><td><code>EE-03</code></td><td>Memory-to-CPU Ratio</td><td>Why 1,769 MB is one vCPU, and why more memory can cost less</td></tr>
    <tr><td><code>EE-04</code></td><td>Single-Request Concurrency</td><td>What it simplifies, and why it multiplies database connections</td></tr>
    <!-- Invocation & Scaling -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Invocation & Scaling</h3></td>
    <td><code>IS-05</code></td><td>Synchronous Invoke Path</td><td>Which services a synchronous call passes in a few milliseconds</td></tr>
    <tr><td><code>IS-06</code></td><td>Concurrency Formula</td><td>Computing 216 sandboxes from 1,200 calls per second</td></tr>
    <tr><td><code>IS-07</code></td><td>Burst Scaling Rate</td><td>How fast new sandboxes may appear, and what the others get</td></tr>
    <tr><td><code>IS-08</code></td><td>Worker Oversubscription</td><td>How far memory and CPU are oversold, and why it works</td></tr>
    <tr><td><code>IS-09</code></td><td>Lambda Outage, June 13, 2023</td><td>How a capacity threshold that was never reached before stopped Lambda in us-east-1</td></tr>
    <!-- Event Sources & Retries -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Event Sources & Retries</h3></td>
    <td><code>ES-10</code></td><td>Sync, Async & Poll Invocation</td><td>Who retries, how often, and who keeps the payload meanwhile</td></tr>
    <tr><td><code>ES-11</code></td><td>Queue Event Source Mapping</td><td>Pollers, batches, partial failures and visibility timeouts</td></tr>
    <tr><td><code>ES-12</code></td><td>Idempotent Handlers</td><td>Idempotency keys, because every path can deliver twice</td></tr>
    <tr><td><code>ES-13</code></td><td>Poison Records in Streams</td><td>How a stream shard stops until someone decides</td></tr>
    <tr><td><code>ES-14</code></td><td>Recursive Invocation</td><td>Recursive triggers, and what stops the bill</td></tr>
    <!-- Function Limits & State -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Function Limits & State</h3></td>
    <td><code>FL-15</code></td><td>Timeout, Payload & Package Limits</td><td>Which limit you meet first, and the usual way around it</td></tr>
    <tr><td><code>FL-16</code></td><td>Database Connection Storms</td><td>Connection storms and what a proxy in the middle changes</td></tr>
    <tr><td><code>FL-17</code></td><td>Reserved Concurrency</td><td>How a limit protects a database and starves a neighbor</td></tr>
    <tr><td><code>FL-18</code></td><td>VPC-Attached Functions</td><td>How a shared interface replaced one interface per sandbox</td></tr>
    <tr><td><code>FL-19</code></td><td>Workflow Engines (Step Functions)</td><td>When to use a workflow engine instead of functions that call each other</td></tr>
    <!-- Function Cost -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Function Cost</h3></td>
    <td><code>FC-20</code></td><td>Function vs Container Break-Even</td><td>At how many busy hours a container beats the function, for ticket-pdf</td></tr>
    <tr><td><code>FC-21</code></td><td>Billed Wait Time</td><td>What a slow downstream API costs when time is the product</td></tr>
    <tr><td><code>FC-22</code></td><td>Prime Video Monitoring, 2023</td><td>Why one team left step functions, and what it doesn't prove</td></tr>
    <!-- Reference -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Formulas</td><td>Concurrency, GB-seconds, break-even, batch windows</td></tr>
    <tr><td><code>RF-24</code></td><td>Code Lab</td><td>A tiny function service with a pool, a queue and a cold path</td></tr>
    <tr><td><code>RF-25</code></td><td>Limits Table</td><td>Lambda, Cloud Run functions and Azure Functions side by side</td></tr>
    <tr><td><code>RF-26</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-27</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Next event**: The sandbox asks an HTTP endpoint on its own host for work
- [L1] **Sandbox**: One microVM that serves one request at a time
- [L2] **Worker**: A bare metal host with thousands of sandboxes from many customers
- [L3] **Assignment**: A service that knows which sandboxes are free
- [L4] **Account**: A concurrency limit shared by all functions
- [L5] **Event source**: A queue, a stream or a bucket with its own idea of retries
- [L6] **Bill**: Gigabytes multiplied by seconds, plus a fee per call

## Reference function
ticket-pdf, 1,024 MB, 180 ms average, 50 million calls per month, peak 1,200 per second

## Running example
One paid order that has to become one PDF, not zero and not two
