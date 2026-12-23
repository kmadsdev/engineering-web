<!-- AD-07.74 | plan | S -->
# Read-Through
`AD-07.74` [System Design](../../README.md) › Scaling & Caching › Caching Strategies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Move the three lines of cache-aside behind one call, and the cache becomes the only door. The page starts with one `get` that takes 6 ms instead of 0.2 and ends with one loader that fifty services share, with its bugs.

**Needs**: [Cache-Aside](../cache-aside/README.md). **Leads to**: [Request Coalescing](../../../reliability-performance/performance-practice/request-coalescing/README.md), [Refresh-Ahead](../refresh-ahead/README.md), [Write-Through](../write-through/README.md), [Proxy](../../../low-level-design/structural-patterns/proxy/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Loader -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Loader</h3></td>
    <td><code>LO-01</code></td><td>Load Latency</td><td>0.2 ms or 6 ms behind the same name</td></tr>
    <tr><td><code>LO-02</code></td><td>Per-Key Load Lock</td><td>Why the owner of the miss can do what callers can't</td></tr>
    <tr><td><code>LO-03</code></td><td>Loader Errors</td><td>Remember the error, repeat it, or return the old value</td></tr>
    <!-- Consequences -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Consequences</h3></td>
    <td><code>CO-04</code></td><td>Key-Only Access</td><td>Queries that a function from key to value can't express</td></tr>
    <tr><td><code>CO-05</code></td><td>In-Process & Remote Read-Through</td><td>Caffeine, DAX and a CDN as the same idea</td></tr>
    <tr><td><code>CO-06</code></td><td>Cache as Hard Dependency</td><td>A cache that you can no longer walk around</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-07</code></td><td>Recursive Loader Deadlock</td><td>How a load inside a load blocked every thread</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Code Lab</td><td>A loading cache in 60 lines</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Get**: A hit or a hidden query
- [L1] **Loader**: A function from key to value
- [L2] **Key under load**: One thread works, 29 wait
- [L3] **Cache**: The only door to the data
- [L4] **Company**: A loader that fifty callers trust

## Reference library
A Caffeine cache in Maré's catalog service, 200,000 entries, loader of 6 ms

## Running example
The key `category:42`, asked for by 30 threads in the same millisecond
