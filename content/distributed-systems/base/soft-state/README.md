<!-- AD-08.26 | plan | S -->
# Soft State
`AD-08.26` [Distributed Systems](../../README.md) › Replica Consistency › BASE

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A node announces itself every 10 s and disappears from the list after 30 s of silence. Nobody ever has to delete it. The page takes that one idea, repeat instead of repair, from a table row with an expiry to service registries, DNS and routing.

**Leads to**: [Leases](../../coordination-services/leases/README.md), [Gossip Protocols](../../coordination-services/gossip-protocols/README.md), [Service Discovery](../../../system-design/microservice-patterns/service-discovery/README.md), [DNS TTL & Propagation](../../../networking/dns/dns-ttl-propagation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Expiring State -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Expiring State</h3></td>
    <td><code>ES-01</code></td><td>Timeout-Based Removal</td><td>How cart-17 leaves the list without anyone removing it</td></tr>
    <tr><td><code>ES-02</code></td><td>Hard State</td><td>What must survive a restart and what only has to be repeated</td></tr>
    <tr><td><code>ES-03</code></td><td>State Rebuild After Restart</td><td>How a restarted registry fills itself in one period</td></tr>
    <!-- Parameters -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Parameters</h3></td>
    <td><code>PA-04</code></td><td>Refresh Interval</td><td>1,000 entries at 1 s, 10 s and 60 s, computed</td></tr>
    <tr><td><code>PA-05</code></td><td>Missed-Refresh Tolerance</td><td>Why expiry is a multiple of the period, with loss of 1 %</td></tr>
    <tr><td><code>PA-06</code></td><td>Mass Expiry Protection</td><td>How a registry outage deletes healthy instances, and the brake for it</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Soft State by Protocol</td><td>DNS, ARP, leases, Eureka and gossip, by period and expiry</td></tr>
    <tr><td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Entry**: A fact with an expiry time
- [L1] **Refresh**: The owner repeats it before it expires
- [L2] **Table**: Rebuilt from nothing within one period
- [L3] **Protocol**: Wrong for a while, never wrong forever
- [L4] **Service**: Registries, routes and caches without cleanup jobs

## Reference registry
1,000 instances, refresh every 10 s, expiry after 30 s, 200 bytes per entry

## Running example
Instance cart-17 loses power at 10:00:02 and is gone from the registry by 10:00:32
