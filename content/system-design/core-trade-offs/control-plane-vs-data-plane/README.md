<!-- AD-07.17 | plan | M -->
# Control Plane vs Data Plane
`AD-07.17` [System Design](../../README.md) › Design Process › Core Trade-offs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One part decides what the system should look like, the other does the work, a million times more often. The page starts with one packet that follows a table entry and ends with cloud regions that keep serving while nobody can change anything.

**Needs**: [Stateless vs Stateful Services](../stateless-vs-stateful-services/README.md). **Leads to**: [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md), [Cell-Based Architecture](../../distributed-styles/cell-based-architecture/README.md), [Dynamic Proxy Configuration (xDS)](../../../networking/service-proxies/dynamic-proxy-configuration/README.md), [Control Plane](../../../devops-platform/cluster-architecture/control-plane/README.md), [Staged Configuration Rollouts](../../../devops-platform/release-strategies/staged-configuration-rollouts/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Separation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Separation</h3></td>
    <td><code>SE-01</code></td><td>Change Rate vs Request Rate</td><td>Why the two jobs want different machines</td></tr>
    <tr><td><code>SE-02</code></td><td>Forwarding Tables</td><td>What the data plane must hold to work alone</td></tr>
    <tr><td><code>SE-03</code></td><td>Consistency vs Availability per Plane</td><td>Consistency for the one, availability for the other</td></tr>
    <!-- Configuration Distribution -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Configuration Distribution</h3></td>
    <td><code>CD-04</code></td><td>Distribution Pipeline</td><td>Validate, version, publish, fetch, swap</td></tr>
    <tr><td><code>CD-05</code></td><td>Snapshots vs Deltas</td><td>Why a snapshot survives what a delta doesn't</td></tr>
    <tr><td><code>CD-06</code></td><td>Version Tracking</td><td>Versions, acknowledgments and the proxy still on yesterday's table</td></tr>
    <tr><td><code>CD-07</code></td><td>Reconnect Overload</td><td>400 data nodes that reconnect at once to 3 control nodes</td></tr>
    <!-- Control Plane Outages -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Control Plane Outages</h3></td>
    <td><code>CP-08</code></td><td>Last Known Good Configuration</td><td>How long an old table is still right</td></tr>
    <tr><td><code>CP-09</code></td><td>Hidden Runtime Dependencies</td><td>The request path that asks the control plane "just once"</td></tr>
    <tr><td><code>CP-10</code></td><td>Circular Recovery Dependencies</td><td>Scaling out during an outage of the thing that scales</td></tr>
    <tr><td><code>CP-11</code></td><td>Google Cloud Outage, 12 June 2025</td><td>Blank policy fields, copied worldwide within seconds, and a missing check</td></tr>
    <!-- Real Systems -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Real Systems</h3></td>
    <td><code>RS-12</code></td><td>Kubernetes, Envoy, DNS & S3</td><td>Where the line runs in four systems</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Lookup**: A packet or request matched against a table in memory
- [L1] **Entry**: The route that someone put there
- [L2] **Agent**: Fetches tables and swaps them without a pause
- [L3] **Control plane**: Truth, checks, distribution
- [L4] **Region**: Serves old answers when nobody can decide
- [L5] **Provider**: Creating a machine fails, running machines don't

## Reference proxy fleet
400 proxies, 1.2 M requests/s, 30 route changes per hour, one configuration store

## Running example
One route change, from an engineer's command to the 400th proxy, while 1.2 million requests per second pass
