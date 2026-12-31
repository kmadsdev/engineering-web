<!-- NW-11.62 | plan | S -->
# Sticky Sessions
`NW-11.62` [Networking](../../README.md) › Traffic Delivery › Load Balancing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Stickiness is a promise by the balancer that hides state inside a server. The page shows where the promise is stored, how it skews the load, and what happens to the shopping carts when that one server restarts.

**Needs**: [Layer 4 vs Layer 7 Balancing](../layer-4-vs-layer-7-balancing/README.md). **Leads to**: [Server-Side Sessions](../../../security/authentication/server-side-sessions/README.md), [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Affinity Methods -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Affinity Methods</h3></td>
    <td><code>AM-01</code></td><td>Cookie Affinity</td><td>Written by the proxy, signed or not, with the bytes</td></tr>
    <tr><td><code>AM-02</code></td><td>Source IP Affinity</td><td>3000 people behind one address, and a phone with a new one every hour</td></tr>
    <tr><td><code>AM-03</code></td><td>Hash vs Stored Affinity</td><td>Which users move when a backend is added</td></tr>
    <!-- Operational Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Operational Cost</h3></td>
    <td><code>OC-04</code></td><td>Load Skew After Scaling</td><td>Load on new servers after 1, 10 and 30 minutes, computed</td></tr>
    <tr><td><code>OC-05</code></td><td>Session Loss on Deploy</td><td>Carts lost, users drained, and a deploy that takes 30 minutes</td></tr>
    <!-- Alternatives -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Alternatives</h3></td>
    <td><code>AL-06</code></td><td>Soft Affinity</td><td>Affinity as a hint for speed and never for correctness</td></tr>
    <tr><td><code>AL-07</code></td><td>Externalized Session State</td><td>Shared store or signed cookie, in milliseconds and bytes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Sources</td><td>Documentation of three proxies and two clouds, and session studies</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cookie**: A few bytes that name a server
- [L1] **Table or hash**: Remember the choice, or compute it again
- [L2] **Server memory**: The cart that exists nowhere else
- [L3] **Pool**: Old servers full, new ones empty
- [L4] **Deploy**: A sticky user who has to be let go
- [L5] **Architecture**: A cache that became the only copy

## Reference shop
40 backends, 200,000 active sessions of 30 minutes, cart in server memory, one office of 3000 people behind one address

## Running example
Ana's cart lives on backend 9, and backend 9 is deployed at 15:00
