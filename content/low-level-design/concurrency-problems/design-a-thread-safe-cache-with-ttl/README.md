<!-- HP-05.148 | plan | M -->
# Design a Thread-Safe Cache with TTL
`HP-05.148` [Low-Level Design](../../README.md) › LLD Practice Problems › Concurrency Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Adding a time limit to a cache adds three races, at expiry, at loading and at invalidation. The page goes from one timestamp per entry to the second in which a popular key expires for 200 threads.

**Needs**: [Design an LRU Cache](../../medium-problems/design-an-lru-cache/README.md), [Futures & Async/Await](../../execution-models/futures-async-await/README.md). **Leads to**: [Design a Concurrent HashMap](../design-a-concurrent-hashmap/README.md), [Reader-Writer Pattern](../../concurrency-patterns/reader-writer-pattern/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Expiry -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Expiry</h3></td>
    <td><code>EX-01</code></td><td>Monotonic Deadline</td><td>Why the wall clock must not decide</td></tr>
    <tr><td><code>EX-02</code></td><td>Lazy Expiry</td><td>Checking on read, and the memory that nobody frees</td></tr>
    <tr><td><code>EX-03</code></td><td>Expiry Queue</td><td>A heap, a list or a wheel for 100,000 deadlines</td></tr>
    <tr><td><code>EX-04</code></td><td>TTL Jitter</td><td>Entries born together that die together</td></tr>
    <!-- Concurrent Loading -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Concurrent Loading</h3></td>
    <td><code>CL-05</code></td><td>Single-Flight Loading</td><td>One load, 199 waiting, with a future as the entry</td></tr>
    <tr><td><code>CL-06</code></td><td>Loader Failure</td><td>Who gets the exception, and who tries again</td></tr>
    <tr><td><code>CL-07</code></td><td>Slow Loader Isolation</td><td>Why the load must not run under the map's lock</td></tr>
    <tr><td><code>CL-08</code></td><td>Stale-While-Revalidate</td><td>The old value for one second more</td></tr>
    <tr><td><code>CL-09</code></td><td>Probabilistic Early Refresh</td><td>Threads that throw a die before the deadline</td></tr>
    <!-- Invalidation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Invalidation</h3></td>
    <td><code>IN-10</code></td><td>Load-Invalidate Race</td><td>An old value that is stored after it was deleted</td></tr>
    <tr><td><code>IN-11</code></td><td>Versioned Entries</td><td>The number that stops the late writer</td></tr>
    <tr><td><code>IN-12</code></td><td>Negative Caching</td><td>Remembering for 5 s that something doesn't exist</td></tr>
    <!-- Eviction -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Eviction</h3></td>
    <td><code>EV-13</code></td><td>Size and Age Together</td><td>Which entry goes when both limits are reached</td></tr>
    <tr><td><code>EV-14</code></td><td>Removal Listeners</td><td>Closing files once, and never under the lock</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-15</code></td><td>TTL Cache Implementation</td><td>Java and Python, with a clock as a parameter</td></tr>
    <tr><td><code>IM-16</code></td><td>Stampede Test</td><td>200 threads, 1 expired key and a count of loads</td></tr>
    <tr><td><code>IM-17</code></td><td>Hit Path Measurement</td><td>Nanoseconds per hit from 1 to 10 threads</td></tr>
    <!-- Growth -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Growth</h3></td>
    <td><code>GR-18</code></td><td>Per-Process Copies</td><td>50 servers with 50 different answers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-19</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-20</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Timestamp**: When this entry stops being true
- [L1] **Entry**: A value, a deadline and perhaps a load in progress
- [L2] **Segment**: A lock over part of the keys
- [L3] **Cache**: Limits on number and age
- [L4] **Service**: 200 threads and one database behind them

## Reference cache
100,000 entries, TTL 60 s, a loader of 80 ms, 200 threads

## Running example
Key "home" expires at 12:00:00 while 200 threads ask for it
