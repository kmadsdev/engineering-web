<!-- NW-11.73 | plan | M -->
# Dynamic Proxy Configuration (xDS)
`NW-11.73` [Networking](../../README.md) › Traffic Delivery › Service Proxies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A proxy that reads a file needs a reload for each new backend, and backends change every second. The page follows one new pod through a stream of versions and nonces, and ends with a control plane that sent an empty list to everyone.

**Needs**: [Proxy Servers (NGINX, Envoy, HAProxy)](../../proxies-cdns/proxy-servers/README.md), [gRPC](../../../apis-backend/request-response-styles/grpc/README.md). **Leads to**: [Service Mesh (Istio, Linkerd)](../../../devops-platform/cluster-networking-storage/service-mesh/README.md), [Service Discovery](../../../system-design/microservice-patterns/service-discovery/README.md), [Outlier Ejection](../outlier-ejection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- xDS Resources -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>xDS Resources</h3></td>
    <td><code>XR-01</code></td><td>Listeners, Routes, Clusters & Endpoints</td><td>Four types that point to each other, with a real example of each</td></tr>
    <tr><td><code>XR-02</code></td><td>Secret Discovery (SDS)</td><td>Certificates that change without a restart</td></tr>
    <tr><td><code>XR-03</code></td><td>Static Configuration Limits</td><td>Reloads per hour when backends live for minutes</td></tr>
    <!-- xDS Protocol -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>xDS Protocol</h3></td>
    <td><code>XP-04</code></td><td>Version, Nonce, ACK</td><td>Six messages between proxy 0042 and its server</td></tr>
    <tr><td><code>XP-05</code></td><td>NACK Handling</td><td>What a proxy does with a bad route, and who notices</td></tr>
    <tr><td><code>XP-06</code></td><td>Make-Before-Break Ordering</td><td>Why clusters go first and routes last, and the 503s of a wrong order</td></tr>
    <tr><td><code>XP-07</code></td><td>Incremental xDS</td><td>One endpoint against 12,000, in bytes per change and proxy</td></tr>
    <!-- Scaling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Scaling</h3></td>
    <td><code>SC-08</code></td><td>Configuration Propagation Time</td><td>Seconds from pod to traffic, with each wait on the way</td></tr>
    <tr><td><code>SC-09</code></td><td>Fan-Out Cost</td><td>CPU and Gbit/s for a deploy, with full state and with deltas</td></tr>
    <tr><td><code>SC-10</code></td><td>Configuration Scoping</td><td>Only the services that a proxy really calls</td></tr>
    <tr><td><code>SC-11</code></td><td>Update Batching</td><td>Waiting 100 ms so that a hundred changes cost as much as one</td></tr>
    <!-- Control Plane Failure -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Control Plane Failure</h3></td>
    <td><code>CP-12</code></td><td>Last Known Good Configuration</td><td>What still works after an hour without a control plane, and what doesn't</td></tr>
    <tr><td><code>CP-13</code></td><td>Empty Endpoint Lists</td><td>Is it an outage or a deletion, and guards that ask first</td></tr>
    <tr><td><code>CP-14</code></td><td>Reconnect Storms</td><td>5000 streams that want full state in the same second</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Discovery Types</td><td>LDS, RDS, CDS, EDS, SDS and ADS with content and order</td></tr>
    <tr><td><code>RF-16</code></td><td>Proxyless gRPC</td><td>gRPC clients that speak the same protocol</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>The xDS protocol specification, Envoy source and mesh scaling reports</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Resource**: One typed message with a name and a version
- [L1] **Response**: Resources, a version and a nonce
- [L2] **Stream**: One long gRPC call per proxy
- [L3] **Snapshot**: A set that is consistent for one proxy
- [L4] **Control plane**: A program that turns intent into resources
- [L5] **Fan-out**: One change multiplied by five thousand
- [L6] **Mesh**: Traffic that must continue when the brain is gone

## Reference mesh
5000 proxies, 300 services, 12,000 endpoints, 3 control-plane servers, one deploy that replaces 100 endpoints

## Running example
Endpoint 10.30.4.17:8080 of the service photos becomes ready, and proxy 0042 sends it a request
