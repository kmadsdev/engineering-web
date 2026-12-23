<!-- AD-07.84 | plan | S -->
# Negative Caching
`AD-07.84` [System Design](../../README.md) › Scaling & Caching › Cache Operations

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

"Not found" is an answer, and the most expensive one if you look for it every time. The page starts with one lookup for a user who doesn't exist and ends with a domain that the internet considered gone for a day.

**Needs**: [Cache-Aside](../../caching-strategies/cache-aside/README.md). **Leads to**: [Bloom Filters](../../../data-structures-algorithms/probabilistic-structures/bloom-filters/README.md), [DNS TTL & Propagation](../../../networking/dns/dns-ttl-propagation/README.md), [4xx Client Errors](../../../apis-backend/http-status-codes/4xx-client-errors/README.md), [Cache Invalidation](../cache-invalidation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Absent Results -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Absent Results</h3></td>
    <td><code>AR-01</code></td><td>Repeated Miss Cost</td><td>What absent names cost the database</td></tr>
    <tr><td><code>AR-02</code></td><td>Absent, Error & Forbidden</td><td>Three answers that mustn't share a marker</td></tr>
    <tr><td><code>AR-03</code></td><td>Negative TTL</td><td>Choosing the lifetime from the chance of a birth</td></tr>
    <!-- Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-04</code></td><td>Create after Negative Entry</td><td>Removing the marker when the row appears</td></tr>
    <tr><td><code>LI-05</code></td><td>Cache Penetration Attack</td><td>Why markers alone fill your memory, and what a filter does</td></tr>
    <!-- DNS -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>DNS</h3></td>
    <td><code>DN-06</code></td><td>SOA Minimum & Negative TTL</td><td>How a name's owner sets the lifetime of its absence</td></tr>
    <tr><td><code>DN-07</code></td><td>Slack DNSSEC Outage, 2021</td><td>How a rollback of DNSSEC left a domain missing in resolvers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Miss**: A question that always goes to the disk
- [L1] **Marker**: A few bytes that say "nothing here"
- [L2] **Birth**: The marker is now a lie
- [L3] **Attack**: Millions of names that never existed
- [L4] **Internet**: Resolvers that remember your absence

## Reference lookup
Praça's user names, 300 M names, 12,000 lookups/s, 40 % of them for names that don't exist

## Running example
The name `ana.silva9`, free at 10:00:00, taken at 10:00:02, and still "free" at 10:00:40
