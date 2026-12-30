<!-- ENG-14.65 | plan | L -->
# Durable Execution (Temporal, Step Functions)
`ENG-14.65` [Backend & APIs](../../README.md) › Server-Side Engineering › Correctness Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The runtime writes down each finished step, and after a crash it runs the function again from the top and hands back the old results. The page goes from one recorded event to companies that run orders, deployments and AI agents as long functions.

**Needs**: [Idempotency](../idempotency/README.md), [Background & Scheduled Jobs](../../request-handling/background-scheduled-jobs/README.md). **Leads to**: [Sagas](../../../distributed-systems/transaction-protocols/sagas/README.md), [Event Sourcing](../../../system-design/event-patterns/event-sourcing/README.md), [Orchestration vs Choreography](../../../system-design/event-patterns/orchestration-vs-choreography/README.md), [Workflows vs Agents](../../../ai-engineering/workflow-patterns/workflows-vs-agents/README.md), [Workflow Schedulers (Airflow, Dagster)](../../../data-engineering/orchestration/workflow-schedulers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Problem -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Problem</h3></td>
    <td><code>PR-01</code></td><td>Partial Completion</td><td>Where a crash leaves a paid order that never ships</td></tr>
    <tr><td><code>PR-02</code></td><td>Handwritten State Machines</td><td>What the same process needs in tables, cron jobs and flags</td></tr>
    <!-- Replay -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Replay</h3></td>
    <td><code>RE-03</code></td><td>Event History</td><td>Every event of one order, in the order it was written</td></tr>
    <tr><td><code>RE-04</code></td><td>Replay Execution</td><td>How line 1 to line 40 pass in milliseconds after a crash</td></tr>
    <tr><td><code>RE-05</code></td><td>Commands & Events</td><td>What the code asks for, and what the service records</td></tr>
    <tr><td><code>RE-06</code></td><td>Workflow Determinism</td><td>Why a clock, a random number or a map order breaks a replay</td></tr>
    <tr><td><code>RE-07</code></td><td>Non-Determinism Errors</td><td>How the runtime notices that code and history disagree</td></tr>
    <tr><td><code>RE-08</code></td><td>Durable Timers</td><td>How a timer needs no thread and no memory</td></tr>
    <!-- External Effects -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>External Effects</h3></td>
    <td><code>EE-09</code></td><td>Activities</td><td>Why the only honest promise is at least once</td></tr>
    <tr><td><code>EE-10</code></td><td>Activity Timeouts & Heartbeats</td><td>How the service learns that a step is dead and not slow</td></tr>
    <tr><td><code>EE-11</code></td><td>Compensation</td><td>How a refund after step 4 becomes ordinary error handling</td></tr>
    <tr><td><code>EE-12</code></td><td>Signals & Queries</td><td>How a person, a webhook or another workflow talks to a running one</td></tr>
    <!-- Runtime Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Runtime Architecture</h3></td>
    <td><code>RA-13</code></td><td>Task Queues & Workers</td><td>How work finds a process, and why workers call out and not in</td></tr>
    <tr><td><code>RA-14</code></td><td>Shards & Storage</td><td>What one step costs in writes, and which limit comes first</td></tr>
    <tr><td><code>RA-15</code></td><td>Sticky Execution</td><td>How a warm copy avoids most replays</td></tr>
    <tr><td><code>RA-16</code></td><td>Continue-As-New</td><td>When a workflow has to start again as its own successor</td></tr>
    <!-- Code Evolution -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Code Evolution</h3></td>
    <td><code>CE-17</code></td><td>Workflow Versioning</td><td>How a version mark lets both paths live</td></tr>
    <tr><td><code>CE-18</code></td><td>Version Branch Removal</td><td>How to find runs from last month before deleting a branch</td></tr>
    <tr><td><code>CE-19</code></td><td>Replay Tests</td><td>How a build replays last week's runs</td></tr>
    <!-- Trade-offs -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Trade-offs</h3></td>
    <td><code>TO-20</code></td><td>Temporal vs Step Functions</td><td>Temporal beside Step Functions on the same six steps</td></tr>
    <tr><td><code>TO-21</code></td><td>Database-Backed Libraries</td><td>How small libraries do it with one table</td></tr>
    <tr><td><code>TO-22</code></td><td>Queue vs Cron vs Workflow</td><td>From which number of steps it starts to pay</td></tr>
    <tr><td><code>TO-23</code></td><td>Durable AI Agents</td><td>Why model calls became steps in a history</td></tr>
    <tr><td><code>TO-24</code></td><td>Failures</td><td>A changed loop that stopped 10,000 runs, payloads that filled the history</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-25</code></td><td>Code Lab</td><td>A replay engine in 100 lines, killed after each step</td></tr>
    <tr><td><code>RF-26</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-27</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Event**: One line in a history, such as timer fired
- [L1] **Replay**: The same code run again with remembered answers
- [L2] **Workflow function**: Ordinary code under strict rules
- [L3] **Activity**: The step that touches the world and may run twice
- [L4] **Worker**: A process that holds nothing worth keeping
- [L5] **Service**: Histories, timers and queues, kept safe by a database
- [L6] **Deploy**: New code for functions that started last month
- [L7] **Company**: Processes that people used to follow in spreadsheets

## Reference workflow
fulfil_order with 6 steps, a wait of up to 30 days, and a history of about 40 events

## Running example
ord_7Q2M9KX4 is paid, its worker dies, the parcel ships, and a refund arrives on day 29
