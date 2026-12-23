<!-- AD-07.78 | plan | S -->
# Refresh-Ahead
`AD-07.78` [System Design](../../README.md) › Scaling & Caching › Caching Strategies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

If a value will be needed at 12:00:01 and expires at 12:00:00, fetch it at 11:59:50. The page starts with one timestamp inside a cached value and ends with the background load that you pay for values nobody asked for again.

**Needs**: [Cache-Aside](../cache-aside/README.md). **Leads to**: [Cache Stampede](../../cache-operations/cache-stampede/README.md), [HTTP Caching (ETag, Cache-Control)](../../../apis-backend/http-messages/http-caching/README.md), [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Soft & Hard Expiry -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Soft & Hard Expiry</h3></td>
    <td><code>SH-01</code></td><td>Soft TTL & Hard TTL</td><td>Two times in one value</td></tr>
    <tr><td><code>SH-02</code></td><td>Background Refresh</td><td>Who works, who gets the old value</td></tr>
    <tr><td><code>SH-03</code></td><td>Refresh Window Width</td><td>Longer than the slowest computation</td></tr>
    <!-- Refresh Policy -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Refresh Policy</h3></td>
    <td><code>RP-04</code></td><td>Read-Triggered vs Timed Refresh</td><td>Refresh on read against refresh on a timer</td></tr>
    <tr><td><code>RP-05</code></td><td>Wasted Refreshes</td><td>Share of values that expire unread, computed</td></tr>
    <tr><td><code>RP-06</code></td><td>Refresh Failure</td><td>Serving the old value, and for how long</td></tr>
    <!-- HTTP Equivalent -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>HTTP Equivalent</h3></td>
    <td><code>HE-07</code></td><td>stale-while-revalidate</td><td>The same two clocks in an HTTP header</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Code Lab</td><td>Latency with and without the second clock</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Timestamp**: Fresh until, usable until
- [L1] **Reader**: Who triggers the work and doesn't wait
- [L2] **Window**: The seconds between soft and hard expiry
- [L3] **Key set**: What deserves to be kept warm
- [L4] **Bill**: Refreshes that nobody used

## Reference page
Maré's home page data, 700 ms to compute, 1,800 reads/s, lifetime of 60 s

## Running example
The home page at second 50 of its 60, when one reader starts a refresh and nobody waits
