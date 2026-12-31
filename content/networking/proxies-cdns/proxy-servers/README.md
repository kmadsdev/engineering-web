<!-- NW-11.65 | plan | L -->
# Proxy Servers (NGINX, Envoy, HAProxy)
`NW-11.65` [Networking](../../README.md) › Traffic Delivery › Proxies & CDNs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A proxy is two state machines that share a buffer, a hundred thousand times over. The page follows one request through accept, parse, route, pool and copy, compares how three programs do it, and ends with a config file that stopped a tenth of the web.

**Needs**: [Forward vs Reverse Proxy](../forward-vs-reverse-proxy/README.md), [Event-Driven Servers (the C10k Problem)](../../high-performance-servers/event-driven-servers/README.md), [HTTP/1.1](../../http-versions/http-1-1/README.md). **Leads to**: [Nginx](../../../systems/nginx/README.md), [Envoy Proxy](../../../systems/envoy-proxy/README.md), [Proxy Filter Chains](../../service-proxies/proxy-filter-chains/README.md), [Dynamic Proxy Configuration (xDS)](../../service-proxies/dynamic-proxy-configuration/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Request Lifecycle -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Request Lifecycle</h3></td>
    <td><code>RL-01</code></td><td>Request Phases</td><td>Accept to log line, each step with its time and memory</td></tr>
    <tr><td><code>RL-02</code></td><td>Streaming HTTP Parsers</td><td>How much must be read before a backend can be picked</td></tr>
    <tr><td><code>RL-03</code></td><td>Route Matching</td><td>Hash, prefix trie or regular expressions in order, and their cost</td></tr>
    <tr><td><code>RL-04</code></td><td>Upstream Connection Selection</td><td>Reuse, open or wait, and the queue nobody monitors</td></tr>
    <tr><td><code>RL-05</code></td><td>Data Copying & Splice</td><td>Buffer, splice, and what TLS on both sides takes away</td></tr>
    <!-- Buffers & Memory -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Buffers & Memory</h3></td>
    <td><code>BM-06</code></td><td>Body Buffering vs Streaming</td><td>Protecting the backend against delay and disk</td></tr>
    <tr><td><code>BM-07</code></td><td>Memory per Idle Connection</td><td>100,000 of them in kernel, TLS and proxy, added up</td></tr>
    <tr><td><code>BM-08</code></td><td>High & Low Watermarks</td><td>How a full buffer on one side stops reading on the other</td></tr>
    <!-- Proxy Architectures -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Proxy Architectures</h3></td>
    <td><code>PA-09</code></td><td>NGINX Workers</td><td>Processes, phases, shared memory, and pools that aren't shared</td></tr>
    <tr><td><code>PA-10</code></td><td>Envoy Threads</td><td>One listener set per worker, config by snapshot, filters in a chain</td></tr>
    <tr><td><code>PA-11</code></td><td>HAProxy Streams & Queues</td><td>One process, two state machines per stream, and queues as a feature</td></tr>
    <tr><td><code>PA-12</code></td><td>Configuration Comparison</td><td>Routes, pool, checks and timeouts side by side</td></tr>
    <!-- Timeouts & Retries -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Timeouts & Retries</h3></td>
    <td><code>TR-13</code></td><td>Proxy Timeouts</td><td>Which phase each one guards, and values that agree with the backend</td></tr>
    <tr><td><code>TR-14</code></td><td>Retry Budgets</td><td>Connect failures, idempotent methods and a budget of 20 %</td></tr>
    <tr><td><code>TR-15</code></td><td>502, 503 & 504</td><td>Which event produces which code, and how to prove whose fault it is</td></tr>
    <tr><td><code>TR-16</code></td><td>Keep-Alive Race</td><td>One reset in ten thousand, and the timeout that must be longer</td></tr>
    <!-- Live Changes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Live Changes</h3></td>
    <td><code>LC-17</code></td><td>Graceful Reload</td><td>Two generations of workers, and WebSockets that keep the old one alive</td></tr>
    <tr><td><code>LC-18</code></td><td>Listener Handover</td><td>Handing sockets to a new process without a lost SYN</td></tr>
    <tr><td><code>LC-19</code></td><td>Configuration Rollout</td><td>Validation, canary and the size at which a reload hurts</td></tr>
    <!-- Observability -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Observability</h3></td>
    <td><code>OB-20</code></td><td>Access Logs</td><td>Every time in it, and which subtraction finds the culprit</td></tr>
    <tr><td><code>OB-21</code></td><td>Saturation Metrics</td><td>Pool overflow, pending, resets and retries before error rates</td></tr>
    <!-- Performance & Failures -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Performance & Failures</h3></td>
    <td><code>PF-22</code></td><td>Proxy Throughput per Core</td><td>Small answers, TLS, HTTP/2 and big files, measured</td></tr>
    <tr><td><code>PF-23</code></td><td>Blocking Disk I/O in Workers</td><td>One slow open call that holds up thousands of requests in the same process</td></tr>
    <tr><td><code>PF-24</code></td><td>Cloudbleed</td><td>What Cloudbleed taught about parsers in C</td></tr>
    <tr><td><code>PF-25</code></td><td>Pingora</td><td>Pingora, connection reuse and memory safety</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-26</code></td><td>Default Values</td><td>Timeouts, buffers and limits of the three programs, and which to change</td></tr>
    <tr><td><code>RF-27</code></td><td>Code Lab</td><td>A proxy with a pool in 100 lines, then the same with one bug</td></tr>
    <tr><td><code>RF-28</code></td><td>Glossary</td><td>Upstream, downstream, cluster, listener, splice, drain</td></tr>
    <tr><td><code>RF-29</code></td><td>Sources</td><td>Source code and documentation of the three, Pingora posts and postmortems</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Event**: A socket that became readable
- [L1] **Buffer**: 16 KB that two connections take turns with
- [L2] **Connection pair**: A downstream, an upstream and what ties them
- [L3] **Worker**: One loop per core, thousands of pairs each
- [L4] **Pool**: Open connections that wait for the next request
- [L5] **Process**: Old and new configuration side by side for hours
- [L6] **Fleet**: Hundreds of proxies that change together
- [L7] **Web**: A few programs that answer most requests

## Reference proxy
8 cores, 32 GB, 100,000 client connections, 8000 requests per second, 40 backends, 16 KB buffers

## Running example
POST /photos with 5 MB from a slow phone, through each of the three programs
