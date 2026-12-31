<!-- NW-11.75 | plan | S -->
# North-South vs East-West Traffic
`NW-11.75` [Networking](../../README.md) › Traffic Delivery › Service Proxies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Traffic that enters and traffic that stays inside need different doors, checks and cables. The page follows one page view, counts the bytes in both directions, puts a proxy beside each service, and ends with a cloud region jammed by its own internal calls.

**Needs**: [Spine-Leaf Topology](../../routing/spine-leaf-topology/README.md), [Forward vs Reverse Proxy](../../proxies-cdns/forward-vs-reverse-proxy/README.md). **Leads to**: [Service Mesh (Istio, Linkerd)](../../../devops-platform/cluster-networking-storage/service-mesh/README.md), [Ingress & Gateway API](../../../devops-platform/cluster-networking-storage/ingress-gateway-api/README.md), [Network Segmentation](../../../security/hardening/network-segmentation/README.md), [Data Transfer Costs](../../../cloud/finops/data-transfer-costs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Traffic Patterns -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Traffic Patterns</h3></td>
    <td><code>TP-01</code></td><td>Request Fan-Out</td><td>Calls, bytes and depth of /photos/42</td></tr>
    <tr><td><code>TP-02</code></td><td>Data Center Cabling</td><td>From three tiers to a fabric with equal paths</td></tr>
    <tr><td><code>TP-03</code></td><td>Cross-Zone Traffic</td><td>The same calls inside one zone and across three, in ms and in dollars</td></tr>
    <!-- East-West Proxies -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>East-West Proxies</h3></td>
    <td><code>EW-04</code></td><td>Sidecar Traffic Interception</td><td>iptables rules, original destination, and four stack trips</td></tr>
    <tr><td><code>EW-05</code></td><td>Sidecar, Node Proxy & Proxyless</td><td>Memory and delay for 1000 pods in three designs</td></tr>
    <!-- Security -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Security</h3></td>
    <td><code>SE-06</code></td><td>Lateral Movement</td><td>How one stolen host moves sideways, and what identity per call stops</td></tr>
    <!-- Congestion & Policy -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Congestion & Policy</h3></td>
    <td><code>CP-07</code></td><td>Internal Network Congestion</td><td>How calls between services can jam a network that no user touches</td></tr>
    <tr><td><code>CP-08</code></td><td>Edge Gateway vs Internal Policy</td><td>What belongs at the edge gateway and what between services</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Sources</td><td>Traffic studies of data centers, the AWS summary and mesh measurements</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call**: A few KB between two processes
- [L1] **Fan-out**: One request that becomes fifty-two
- [L2] **Sidecar**: A proxy that a packet meets without knowing it
- [L3] **Rack & zone**: Free, or billed twice per gigabyte
- [L4] **Fabric**: Cables sized for the inside
- [L5] **Perimeter**: One door, and nothing behind it asks who you are
- [L6] **Region**: Internal traffic that can jam itself

## Reference request
One page view with 1 request and 80 KB outside, 52 calls and 2.3 MB inside, 14 services, 3 zones

## Running example
The page view of /photos/42, drawn as every call it causes
