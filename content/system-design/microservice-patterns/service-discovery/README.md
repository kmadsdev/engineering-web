<!-- AD-07.49 | plan | M -->
# Service Discovery
`AD-07.49` [System Design](../../README.md) › Service Boundaries › Microservice Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

In a fleet that is replaced six times a day, an address is a rumor. The page starts with one IP and one port in a caller's memory and ends with 3,000 instances whose list must be right within seconds and must survive the death of the registry.

**Needs**: [DNS Resolution](../../../networking/dns/dns-resolution/README.md), [Leases](../../../distributed-systems/coordination-services/leases/README.md). **Leads to**: [Services](../../../devops-platform/cluster-networking-storage/services/README.md), [Service Mesh (Istio, Linkerd)](../../../devops-platform/cluster-networking-storage/service-mesh/README.md), [Coordination Stores (etcd, ZooKeeper, Consul)](../../../distributed-systems/coordination-services/coordination-stores/README.md), [Load Balancer Health Checks](../../../networking/load-balancing/load-balancer-health-checks/README.md), [Failure Detectors & Heartbeats](../../../distributed-systems/coordination-services/failure-detectors-heartbeats/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Registry -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Registry</h3></td>
    <td><code>RE-01</code></td><td>Address Churn</td><td>Counting address changes per day in this fleet</td></tr>
    <tr><td><code>RE-02</code></td><td>Registry Entry</td><td>Fields, lease and renewal</td></tr>
    <tr><td><code>RE-03</code></td><td>Self-Registration vs Third-Party Registration</td><td>A process, or the platform that started it</td></tr>
    <!-- Lookup -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Lookup</h3></td>
    <td><code>LO-04</code></td><td>Client-Side Discovery</td><td>Lists in the client and the library in five languages</td></tr>
    <tr><td><code>LO-05</code></td><td>Server-Side Discovery</td><td>A stable address and a hop</td></tr>
    <tr><td><code>LO-06</code></td><td>DNS-Based Discovery</td><td>What resolvers, TTLs and runtimes really do with your answer</td></tr>
    <tr><td><code>LO-07</code></td><td>Change Propagation</td><td>How long a dead address stays in 3,000 memories</td></tr>
    <!-- Stale Entries -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Stale Entries</h3></td>
    <td><code>SE-08</code></td><td>Dead but Registered Instances</td><td>Heartbeat, lease, and the seconds in between</td></tr>
    <tr><td><code>SE-09</code></td><td>Mass Deregistration</td><td>How one bad health check emptied a list</td></tr>
    <tr><td><code>SE-10</code></td><td>Registry Outage</td><td>Continuing for an hour with the last known list</td></tr>
    <tr><td><code>SE-11</code></td><td>Roblox Outage, October 2021</td><td>73 hours, and a Consul cluster that everything depended on</td></tr>
    <tr><td><code>SE-12</code></td><td>Consistency vs Availability of a Registry</td><td>Why a registry should rather be stale than silent</td></tr>
    <!-- Real Systems -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Systems</h3></td>
    <td><code>RS-13</code></td><td>Kubernetes, Consul & Eureka</td><td>The same entry in three designs</td></tr>
    <tr><td><code>RS-14</code></td><td>JVM DNS Caching</td><td>How one runtime kept calling an address from last week</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Formulas</td><td>Staleness window and heartbeat load with worked numbers</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Address**: 6 bytes that were true a moment ago
- [L1] **Entry**: Name, address, health, expiry
- [L2] **Cached list**: Held by every caller
- [L3] **Registry**: Truth, or the best available guess
- [L4] **Fleet**: 18,000 instances replaced per day
- [L5] **Region**: Callers that continue without the registry

## Reference fleet
3,000 instances of 60 services, 6 deploys per day each, 1 registry of 5 nodes

## Running example
Instance 10.4.7.31:8080 of Payments, from its first heartbeat to the last request sent to its grave
