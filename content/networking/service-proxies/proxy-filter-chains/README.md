<!-- NW-11.76 | plan | S -->
# Proxy Filter Chains
`NW-11.76` [Networking](../../README.md) › Traffic Delivery › Service Proxies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A filter is a function that may read, change, stop or delay a request on its way through. The page sends one upload through seven of them, measures the microseconds, and ends with a wrong order that let requests skip the login.

**Needs**: [Proxy Servers (NGINX, Envoy, HAProxy)](../../proxies-cdns/proxy-servers/README.md). **Leads to**: [Envoy Proxy](../../../systems/envoy-proxy/README.md), [Web Application Firewall (WAF)](../../../security/web-defenses/web-application-firewall/README.md), [WebAssembly Runtimes & WASI](../../../languages-compilers/language-runtimes/webassembly-runtimes-wasi/README.md), [Gateway Offloading](../../../apis-backend/api-gateway/gateway-offloading/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Filter Execution -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Filter Execution</h3></td>
    <td><code>FE-01</code></td><td>Filter Callback Order</td><td>Order of callbacks for request and answer, on a time axis</td></tr>
    <tr><td><code>FE-02</code></td><td>Iteration Pause & Resume</td><td>Asking an authentication service while the client keeps sending</td></tr>
    <tr><td><code>FE-03</code></td><td>Body Buffering in Filters</td><td>One filter that needs the whole body, and memory for all</td></tr>
    <!-- Filter Order -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Filter Order</h3></td>
    <td><code>FO-04</code></td><td>Authentication & Path Rewriting</td><td>How a rewritten path slipped past a rule</td></tr>
    <tr><td><code>FO-05</code></td><td>Rate Limit Placement</td><td>What an attacker can make you compute</td></tr>
    <!-- Custom Filters -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Custom Filters</h3></td>
    <td><code>CF-06</code></td><td>Native, Lua, Wasm & External Filters</td><td>Microseconds, safety and deploys for each</td></tr>
    <tr><td><code>CF-07</code></td><td>Filter Failure Policy</td><td>Failing open or closed, and what the default does</td></tr>
    <tr><td><code>CF-08</code></td><td>Filter Latency Budget</td><td>Share of the p99, and how to refuse the next request for one</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Code Lab</td><td>A small chain with stop, resume and a filter in the wrong place</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Envoy filter documentation, NGINX phases, the Proxy-Wasm specification</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Callback**: A function called with headers or a piece of body
- [L1] **Return value**: Continue, stop, or stop and keep the bytes
- [L2] **Filter**: State for one request, created and destroyed with it
- [L3] **Chain**: An order that is also a security decision
- [L4] **Sandbox**: Foreign code with its own memory and limits
- [L5] **Platform**: Dozens of teams that want their rule in the path

## Reference chain
TLS, HTTP parser, request ID, authentication, rate limit, Lua rule and router, 8000 requests per second on 8 cores

## Running example
POST /photos with a body of 5 MB, through seven filters and back in reverse
