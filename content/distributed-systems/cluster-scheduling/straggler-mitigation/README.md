<!-- AD-08.106 | plan | M -->
# Straggler Mitigation (Backup Tasks)
`AD-08.106` [Distributed Systems](../../README.md) › Cluster Management › Cluster Scheduling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

999 tasks are done and one machine with a sick disk is still at 40 %. The whole job waits for it. Start that task again somewhere else and take whichever finishes first. The page measures the wait, chooses the moment and the victim, and makes two copies of one task safe.

**Needs**: [MapReduce](../../../data-engineering/batch-processing/mapreduce/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md). **Leads to**: [Hedged Requests](../../../reliability-performance/resilience-patterns/hedged-requests/README.md), [Shuffles & Data Skew](../../../data-engineering/batch-processing/shuffles-data-skew/README.md), [Gray Failures](../../../reliability-performance/failure-modes/gray-failures/README.md), [Apache Spark](../../../data-engineering/batch-processing/apache-spark/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Straggler Causes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Straggler Causes</h3></td>
    <td><code>SC-01</code></td><td>Single Slow Disk</td><td>One bad disk, and 4 minutes for everyone</td></tr>
    <tr><td><code>SC-02</code></td><td>Maximum of 1,000 Tasks</td><td>How the tail of one task becomes the usual case of a job, computed</td></tr>
    <tr><td><code>SC-03</code></td><td>Faults, Contention & Skew</td><td>Three causes, of which a copy cures only two</td></tr>
    <!-- Speculative Execution -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Speculative Execution</h3></td>
    <td><code>SE-04</code></td><td>MapReduce Backup Tasks</td><td>What Google measured in 2004 with and without backups</td></tr>
    <tr><td><code>SE-05</code></td><td>Straggler Detection (LATE)</td><td>Rate, remaining time and median, on task 731</td></tr>
    <tr><td><code>SE-06</code></td><td>Speculation Limits</td><td>Limits on copies, and the wave that made everything slower</td></tr>
    <tr><td><code>SE-07</code></td><td>Task Cloning (Dolly)</td><td>Two of each for small jobs, and what it costs</td></tr>
    <tr><td><code>SE-08</code></td><td>Output Commit</td><td>Atomic rename, and the copy that wrote half a file</td></tr>
    <!-- Alternatives -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Alternatives</h3></td>
    <td><code>AL-09</code></td><td>Tiny Tasks</td><td>Why 10,000 tasks of 6 s hide a slow machine</td></tr>
    <tr><td><code>AL-10</code></td><td>Machine Blocklists</td><td>Block lists fed by task times</td></tr>
    <tr><td><code>AL-11</code></td><td>Partial Barriers</td><td>Partial results in training and in approximate queries</td></tr>
    <tr><td><code>AL-12</code></td><td>Skew Handling</td><td>One key with half the data, in two lines and a link</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-13</code></td><td>Hadoop, Spark & Borg Defaults</td><td>Defaults and the ones people switch off</td></tr>
    <tr><td><code>PR-14</code></td><td>Duplicate Side Effects</td><td>Side effects in tasks that may run in parallel</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>A job with one slow machine, with and without copies</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Disk**: Reads that need five tries
- [L1] **Task**: Progress that can be compared with its brothers
- [L2] **Stage**: As slow as its last task
- [L3] **Scheduler**: A bet that costs one free slot
- [L4] **Job**: Minutes saved by a few percent more work
- [L5] **Fleet**: Sick machines found by the jobs they slow

## Reference job
1,000 tasks of 60 s on 200 machines, one machine 5 times slower, backup after 1.5 times the median

## Running example
Task 731 crawls at 1 MB/s on a machine whose disk retries every read
