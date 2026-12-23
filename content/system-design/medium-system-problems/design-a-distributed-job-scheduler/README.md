<!-- AD-07.99 | plan | M -->
# Design a Distributed Job Scheduler
`AD-07.99` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is time as an input, work that must begin at an hour and not when someone asks. The page starts with one row whose `run_at` has just passed and ends with 300,000 jobs that all want to start at 00:00:00.

**Needs**: [Leases](../../../distributed-systems/coordination-services/leases/README.md), [Row, Gap & Table Locks](../../../data-storage/isolation-locking/row-gap-table-locks/README.md). **Leads to**: [Durable Execution (Temporal, Step Functions)](../../../apis-backend/correctness-patterns/durable-execution/README.md), [Priority & Delayed Messages](../../../distributed-systems/messaging-models/priority-delayed-messages/README.md), [Jobs & CronJobs](../../../devops-platform/workloads/jobs-cronjobs/README.md), [Workflow Schedulers (Airflow, Dagster)](../../../data-engineering/orchestration/workflow-schedulers/README.md), [Background & Scheduled Jobs](../../../apis-backend/request-handling/background-scheduled-jobs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Average & Midnight Start Rates</td><td>The day against its first minute</td></tr>
    <!-- Timing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Timing</h3></td>
    <td><code>TI-02</code></td><td>Due-Job Lookup & Timing Wheel</td><td>An index on time, a wheel in memory, and one minute of look-ahead</td></tr>
    <tr><td><code>TI-03</code></td><td>Daylight Saving Time</td><td>Summer time, and a day with two 02:30s</td></tr>
    <tr><td><code>TI-04</code></td><td>Misfire Policy</td><td>Run all, run one, run none</td></tr>
    <!-- Single Execution -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Single Execution</h3></td>
    <td><code>SE-05</code></td><td>Job Claim (SKIP LOCKED)</td><td>Claiming with SKIP LOCKED, step by step</td></tr>
    <tr><td><code>SE-06</code></td><td>Worker Lease & Heartbeat</td><td>Lease, heartbeat, and a second start</td></tr>
    <tr><td><code>SE-07</code></td><td>Zombie Worker Fencing</td><td>A late writer and the number that stops it</td></tr>
    <tr><td><code>SE-08</code></td><td>Job Idempotency Contract</td><td>Why the scheduler can't give "once" alone</td></tr>
    <!-- Start Bursts -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Start Bursts</h3></td>
    <td><code>SB-09</code></td><td>Midnight Burst Spreading</td><td>Spreading, lanes, and the honest start time</td></tr>
    <tr><td><code>SB-10</code></td><td>Per-Tenant Job Shares</td><td>Shares per customer</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-11</code></td><td>Schedule, Run & Attempt Tables</td><td>Schedule, run and attempt with real values</td></tr>
    <tr><td><code>AR-12</code></td><td>Scheduler Diagram</td><td>Clock, claimers, queue, workers, history</td></tr>
    <tr><td><code>AR-13</code></td><td>Job Dependencies</td><td>The point where a scheduler becomes a workflow engine</td></tr>
    <tr><td><code>AR-14</code></td><td>Job Run Path</td><td>From due to done, with every write</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-15</code></td><td>Missed-Run Alerts</td><td>Alarms for something that didn't happen</td></tr>
    <tr><td><code>FS-16</code></td><td>RBS Batch Scheduler Failure, June 2012</td><td>How an upgrade of a batch scheduler stopped payments for weeks</td></tr>
    <tr><td><code>FS-17</code></td><td>Cost per Million Runs</td><td>Database writes, workers and idle time</td></tr>
    <tr><td><code>FS-18</code></td><td>Schedule Partitioning & Leaders</td><td>Schedules in pieces, and a leader per piece</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-19</code></td><td>Code Lab</td><td>A scheduler on PostgreSQL with workers that are killed</td></tr>
    <tr><td><code>RF-20</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: `run_at`, state, owner, attempt
- [L1] **Claim**: Two schedulers, one job
- [L2] **Run**: Started, alive, finished, or silent
- [L3] **Minute**: 00:00, when everyone wants to go
- [L4] **Calendar**: Summer time, leap days, holidays
- [L5] **Graph**: Jobs that wait for other jobs

## Reference scheduler
1 M schedules, 10 M runs per day, 30 % of them at minute zero, start within 5 s, 500 workers

## Running example
The payroll job of tenant 12, due on the 1st at 00:00:00, whose worker dies at 00:07
