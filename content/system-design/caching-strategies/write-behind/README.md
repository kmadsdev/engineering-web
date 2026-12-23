<!-- AD-07.76 | plan | M -->
# Write-Behind
`AD-07.76` [System Design](../../README.md) › Scaling & Caching › Caching Strategies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Say yes from memory, write to disk in a moment, and hope for that moment. The page starts with one counter that changes 800 times per second and is stored once and ends with the oldest write-behind cache of all, the one in your operating system, and the databases that trusted it.

**Needs**: [Write-Through](../write-through/README.md), [Durability (Stays saved)](../../../data-storage/acid/durability/README.md). **Leads to**: [Write-Ahead Log (WAL)](../../../data-storage/engine-internals/write-ahead-log/README.md), [Group Commit](../../../data-storage/read-vs-write-trade-offs/group-commit/README.md), [Snapshots & Append-Only Files](../../../data-storage/in-memory-engines/snapshots-append-only-files/README.md), [Space-Based Architecture](../../distributed-styles/space-based-architecture/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Deferred Writes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Deferred Writes</h3></td>
    <td><code>DW-01</code></td><td>Write Coalescing</td><td>How merging turns 90,000 writes/s into far fewer</td></tr>
    <tr><td><code>DW-02</code></td><td>Loss Window</td><td>Expected loss per crash, computed</td></tr>
    <tr><td><code>DW-03</code></td><td>Cache as Source of Truth</td><td>Why the database is now the stale copy</td></tr>
    <!-- Flush -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Flush</h3></td>
    <td><code>FL-04</code></td><td>Flush Triggers</td><td>Age, count and memory as three triggers</td></tr>
    <tr><td><code>FL-05</code></td><td>Partial Batch Failure</td><td>Retry, order, and one poisoned row</td></tr>
    <tr><td><code>FL-06</code></td><td>Delta vs Absolute Writes</td><td>Why <code>+= 4000</code> run twice is a bug and <code>= 91204</code> isn't</td></tr>
    <tr><td><code>FL-07</code></td><td>Flush Backlog</td><td>What happens when the database is slower than the memory</td></tr>
    <!-- Durability Options -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Durability Options</h3></td>
    <td><code>DO-08</code></td><td>Append Log before Acknowledgment</td><td>Buying back durability for one append</td></tr>
    <tr><td><code>DO-09</code></td><td>Replicated Buffer</td><td>A copy on another machine, and correlated crashes</td></tr>
    <tr><td><code>DO-10</code></td><td>Drain on Shutdown</td><td>Emptying the buffer before the process ends</td></tr>
    <!-- Real Systems -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Systems</h3></td>
    <td><code>RS-11</code></td><td>Page Cache & Disk Write Cache</td><td>The same bargain in the kernel and in the drive</td></tr>
    <tr><td><code>RS-12</code></td><td>PostgreSQL fsync Errors, 2018</td><td>How an error during write-back was reported once and then forgotten</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Formulas</td><td>Write reduction and expected loss with worked numbers</td></tr>
    <tr><td><code>RF-14</code></td><td>Code Lab</td><td>A write-behind counter with a kill switch</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Increment**: A yes from memory in 100 µs
- [L1] **Dirty entry**: True in RAM, old on disk
- [L2] **Flush**: 4,000 changes, one row
- [L3] **Crash**: The last 5 s are gone
- [L4] **Layer up**: Page cache, disk cache, database buffer
- [L5] **Decision**: Which data may lose five seconds

## Reference counter
Praça's view counts, 90,000 increments/s, 2 M active posts, flush every 5 s

## Running example
The view count of one viral video, 4,000 increments in 5 s and one UPDATE
