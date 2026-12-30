<!-- ENG-14.23 | plan | S -->
# OPTIONS (Describe communication options)
`ENG-14.23` [Backend & APIs](../../README.md) › API Contracts › HTTP Methods

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

OPTIONS asks about a resource instead of using it, and today nearly every one of them is a browser checking a cross-origin call. The page goes from an Allow line to a dashboard where the question costs as much time as the answer.

**Needs**: [Headers](../../http-messages/headers/README.md). **Leads to**: [Same-Origin Policy & CORS](../../../security/web-defenses/same-origin-policy-cors/README.md), [Gateway Offloading](../../api-gateway/gateway-offloading/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Capability Discovery -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Capability Discovery</h3></td>
    <td><code>CD-01</code></td><td>Allow & 405</td><td>Why the same list belongs in two different answers</td></tr>
    <tr><td><code>CD-02</code></td><td>Asterisk Form</td><td>What OPTIONS * asks, and why few servers care</td></tr>
    <tr><td><code>CD-03</code></td><td>Accept-Patch, Accept-Query & Link</td><td>What Accept-Patch, Accept-Query and links can announce, and who reads them</td></tr>
    <!-- CORS Preflight -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>CORS Preflight</h3></td>
    <td><code>CP-04</code></td><td>Preflight Headers</td><td>What the browser sends and what lets the call pass</td></tr>
    <tr><td><code>CP-05</code></td><td>Preflight Latency & Max-Age</td><td>How a kept answer or one shared origin removes the trip</td></tr>
    <tr><td><code>CP-06</code></td><td>Gateway Preflight Handling</td><td>Why an OPTIONS must pass before authentication</td></tr>
    <tr><td><code>CP-07</code></td><td>Failures</td><td>401 on a preflight, OPTIONS counted against the rate limit</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Allow line**: The methods this URL accepts right now
- [L1] **Asterisk**: A question to the whole server, not to a resource
- [L2] **Preflight**: A browser asking on behalf of a page
- [L3] **Gateway**: The place that can answer without waking a service
- [L4] **Fleet**: Request counts, logs and bills full of questions

## Reference endpoint
OPTIONS /v1/orders from dashboard.orchard.example, 80 ms from the API

## Running example
A dashboard makes 12 calls, and 24 requests arrive
