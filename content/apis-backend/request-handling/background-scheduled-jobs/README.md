<!-- ENG-14.60 | plan | M -->
# Background & Scheduled Jobs
`ENG-14.60` [Backend & APIs](../../README.md) › Server-Side Engineering › Request Handling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A receipt email shouldn't delay a payment, so it becomes a row that a worker picks up a moment later. The page goes from one locked row to a schedule that must run at two in the morning, on a night when that hour comes twice.

**Needs**: [Isolation Levels](../../../data-storage/isolation-locking/isolation-levels/README.md), [Idempotency](../../correctness-patterns/idempotency/README.md). **Leads to**: [Durable Execution (Temporal, Step Functions)](../../correctness-patterns/durable-execution/README.md), [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md), [Design a Distributed Job Scheduler](../../../system-design/medium-system-problems/design-a-distributed-job-scheduler/README.md), [Dead-Letter Queues](../../../distributed-systems/delivery-guarantees/dead-letter-queues/README.md), [Graceful Shutdown](../../../reliability-performance/resilience-patterns/graceful-shutdown/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Job Execution -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Job Execution</h3></td>
    <td><code>JE-01</code></td><td>Deferred Work</td><td>What may wait, and what must be true before the answer</td></tr>
    <tr><td><code>JE-02</code></td><td>Database-Backed Queues</td><td>Which columns, which index and one statement that claims a row</td></tr>
    <tr><td><code>JE-03</code></td><td>SKIP LOCKED</td><td>How 20 workers take 20 different rows without waiting</td></tr>
    <tr><td><code>JE-04</code></td><td>Worker Crashes & Leases</td><td>How a lease brings the job back, and why it may then run twice</td></tr>
    <tr><td><code>JE-05</code></td><td>Idempotent Jobs</td><td>How an email is sent at most once more, and money never</td></tr>
    <!-- Queue Operations -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Queue Operations</h3></td>
    <td><code>QO-06</code></td><td>Retries & Poison Jobs</td><td>How one broken job is kept from using every worker</td></tr>
    <tr><td><code>QO-07</code></td><td>Queue Separation</td><td>Why a report shouldn't stand before 10,000 receipts</td></tr>
    <tr><td><code>QO-08</code></td><td>Database vs Message Broker</td><td>At which rate the table bloats and Redis, SQS or Kafka takes over</td></tr>
    <tr><td><code>QO-09</code></td><td>Oldest Job Age</td><td>The one number that says whether you keep up</td></tr>
    <!-- Scheduling -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Scheduling</h3></td>
    <td><code>SC-10</code></td><td>Cron Expressions</td><td>Five fields, and the two that are joined by or</td></tr>
    <tr><td><code>SC-11</code></td><td>Daylight Saving Time</td><td>What happens to a 02:30 job when the clocks change</td></tr>
    <tr><td><code>SC-12</code></td><td>Single-Firing Schedulers</td><td>How 8 instances agree who starts the job</td></tr>
    <tr><td><code>SC-13</code></td><td>Missed & Overlapping Runs</td><td>What to do after an outage, and when a run takes too long</td></tr>
    <tr><td><code>SC-14</code></td><td>Schedule Jitter</td><td>How random offsets flatten 30 jobs</td></tr>
    <tr><td><code>SC-15</code></td><td>Failures</td><td>A job that stopped and nobody noticed, invoices sent twice</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Code Lab</td><td>A queue in SQL with workers that are killed at random</td></tr>
    <tr><td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: A job with state, due time and attempts
- [L1] **Lock**: A claim that other workers skip
- [L2] **Lease**: A claim that ends by itself
- [L3] **Worker**: A loop that takes, works and reports
- [L4] **Schedule**: A rule that turns the calendar into jobs
- [L5] **Fleet**: Many schedulers, of which one may fire
- [L6] **Operations**: Someone who asks why invoices are missing

## Reference queue
2,000,000 receipt jobs a day in one PostgreSQL table, plus 30 scheduled jobs

## Running example
The receipt for ord_7Q2M9KX4 is sent by a worker that dies before it can say so
