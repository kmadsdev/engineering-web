<!-- ENG-14.58 | plan | M -->
# Middleware & Interceptors
`ENG-14.58` [Backend & APIs](../../README.md) › Server-Side Engineering › Request Handling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Middleware is a function that wraps a function, repeated 12 times, and most outages in it are a wrong order. The page goes from the call stack of one request to a company library that adds identity, logs and limits to 40 services.

**Needs**: [Headers](../../http-messages/headers/README.md), [Chain of Responsibility](../../../low-level-design/behavioral-patterns/chain-of-responsibility/README.md). **Leads to**: [Gateway Offloading](../../api-gateway/gateway-offloading/README.md), [Proxy Filter Chains](../../../networking/service-proxies/proxy-filter-chains/README.md), [Distributed Tracing](../../../reliability-performance/telemetry/distributed-tracing/README.md), [Graceful Shutdown](../../../reliability-performance/resilience-patterns/graceful-shutdown/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Execution Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Execution Model</h3></td>
    <td><code>EM-01</code></td><td>Function Composition</td><td>How next() makes an onion, shown with the call stack</td></tr>
    <tr><td><code>EM-02</code></td><td>Short-Circuiting</td><td>Which layers still run when the third one answers 401</td></tr>
    <tr><td><code>EM-03</code></td><td>Response Phase</td><td>What can still be changed when the headers are already sent</td></tr>
    <tr><td><code>EM-04</code></td><td>Framework Comparison</td><td>The same layer in Go, Express, ASP.NET Core and gRPC</td></tr>
    <!-- Layer Order -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Layer Order</h3></td>
    <td><code>LO-05</code></td><td>Reference Order</td><td>Why the request id comes first and the body parser late</td></tr>
    <tr><td><code>LO-06</code></td><td>Conflicting Layers</td><td>Compression with signatures, cache with identity, errors with logs</td></tr>
    <tr><td><code>LO-07</code></td><td>Exception Propagation</td><td>Who turns an error into an answer, and who sees it first</td></tr>
    <!-- Request State -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Request State</h3></td>
    <td><code>RS-08</code></td><td>Request Context</td><td>How a user id reaches the database layer without 9 parameters</td></tr>
    <tr><td><code>RS-09</code></td><td>Async Context Loss</td><td>How a context vanishes in callbacks, threads and pools</td></tr>
    <tr><td><code>RS-10</code></td><td>Response Wrappers</td><td>How a logging layer broke streaming by hiding flush</td></tr>
    <!-- Organization Scale -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Organization Scale</h3></td>
    <td><code>OS-11</code></td><td>Layer Overhead</td><td>What 12 layers take from one request, measured</td></tr>
    <tr><td><code>OS-12</code></td><td>Middleware vs Gateway vs Sidecar</td><td>Where a check should run, by language and trust</td></tr>
    <tr><td><code>OS-13</code></td><td>Failures</td><td>A login check after the handler, next() called twice, bodies read and gone</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Code Lab</td><td>A chain of 5 layers and what each wrong order does</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Closure**: A function that holds the next one
- [L1] **Call stack**: 12 frames down, 12 frames up
- [L2] **Context**: Values that travel with a request, not in global state
- [L3] **Chain**: An order that nobody sees in the handler
- [L4] **Framework**: Rules for errors, async code and early answers
- [L5] **Shared library**: One version of the chain in 40 services
- [L6] **Company**: A policy that every request meets

## Reference chain
12 layers around GET /v1/orders/{id}, in Go, Express, ASP.NET Core and gRPC

## Running example
An exception passes five layers on its way out, and one of them hides it
