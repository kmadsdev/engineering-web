<!-- AD-07.51 | plan | S -->
# Sidecar & Ambassador
`AD-07.51` [System Design](../../README.md) › Service Boundaries › Microservice Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Put the code that every service needs in a neighbor that shares its network and its fate. The page starts with one packet over the loopback interface and ends with a fleet where the helpers use more memory than the services.

**Needs**: [Microservices](../../distributed-styles/microservices/README.md). **Leads to**: [Service Mesh (Istio, Linkerd)](../../../devops-platform/cluster-networking-storage/service-mesh/README.md), [Init Containers](../../../devops-platform/workloads/init-containers/README.md), [Proxy Servers (NGINX, Envoy, HAProxy)](../../../networking/proxies-cdns/proxy-servers/README.md), [Pods](../../../devops-platform/workloads/pods/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Co-Located Process -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Co-Located Process</h3></td>
    <td><code>CL-01</code></td><td>Loopback Hop Cost</td><td>What an extra hop costs in microseconds</td></tr>
    <tr><td><code>CL-02</code></td><td>Lifecycle Coupling</td><td>Starting first, stopping last, dying together</td></tr>
    <tr><td><code>CL-03</code></td><td>Sidecar vs Ambassador</td><td>Helping the service, or speaking for it to the outside</td></tr>
    <!-- Alternatives -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Alternatives</h3></td>
    <td><code>AL-04</code></td><td>Multi-Language Libraries</td><td>The case for the neighbor</td></tr>
    <tr><td><code>AL-05</code></td><td>Sidecar Memory Overhead</td><td>The case against, multiplied</td></tr>
    <tr><td><code>AL-06</code></td><td>Per-Node Agent</td><td>Who suffers when the helper crashes</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-07</code></td><td>Shutdown Order</td><td>How every deploy dropped the last requests</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Loopback hop**: Two copies and two wake-ups
- [L1] **Pair**: Same host, same life, separate code
- [L2] **Upgrade**: A new helper without a new service
- [L3] **Fleet**: 60 MB times 3,000 pods
- [L4] **Platform team**: Features shipped to services they never saw

## Reference fleet
3,000 pods, one helper of 60 MB each, 5 languages, 9,000 requests/s

## Running example
One call from the catalog service to Payments, through the helper on each side
