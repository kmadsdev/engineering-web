<!-- HP-05.112 | plan | M -->
# Design a Task Management System
`HP-05.112` [Low-Level Design](../../README.md) › LLD Practice Problems › Easy Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A task list is a graph with a sort order that people drag around. The page goes from one field changed by two people to boards with 200,000 tasks.

**Needs**: [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md), [Association](../../class-relationships/association/README.md). **Leads to**: [Design a Meeting Scheduler](../../medium-problems/design-a-meeting-scheduler/README.md), [Topological Sort](../../../data-structures-algorithms/graph-algorithms/topological-sort/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Ordering & Dependencies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Ordering & Dependencies</h3></td>
    <td><code>OD-01</code></td><td>Fractional Indexing</td><td>A key between 12 and 13, and why renumbering 1,200 rows is wrong</td></tr>
    <tr><td><code>OD-02</code></td><td>Order Key Exhaustion</td><td>What happens after 50 moves to the same spot</td></tr>
    <tr><td><code>OD-03</code></td><td>Blocking Cycles</td><td>Finding the circle before saving the link</td></tr>
    <!-- Task Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Task Model</h3></td>
    <td><code>TM-04</code></td><td>Configurable Workflows</td><td>Workflows as data</td></tr>
    <tr><td><code>TM-05</code></td><td>Change History</td><td>Who set the date, and what it was before</td></tr>
    <tr><td><code>TM-06</code></td><td>Custom Fields</td><td>Columns, a document or rows of names and values</td></tr>
    <tr><td><code>TM-07</code></td><td>Recurring Tasks</td><td>Creating Monday's task without creating 500</td></tr>
    <!-- Concurrent Editing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Concurrent Editing</h3></td>
    <td><code>CE-08</code></td><td>Field-Level Updates</td><td>Why saving the whole task loses one of them</td></tr>
    <tr><td><code>CE-09</code></td><td>Write Conflicts</td><td>Version check or last one wins</td></tr>
    <tr><td><code>CE-10</code></td><td>Notification Batching</td><td>One mail for ten changes in a minute</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-11</code></td><td>Task Board in Java & TypeScript</td><td>Order keys, workflow and circle check</td></tr>
    <tr><td><code>IM-12</code></td><td>Reordering Property Tests</td><td>Random moves that must never change the order of others</td></tr>
    <!-- Scaling -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Scaling</h3></td>
    <td><code>SC-13</code></td><td>Assigned-Tasks Query</td><td>The one query that everyone runs every morning</td></tr>
    <tr><td><code>SC-14</code></td><td>Board Pagination</td><td>What the page loads and what it doesn't</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Field**: A title, a date, one person
- [L1] **Task**: A state and a history
- [L2] **Links**: Parent, blocks, blocked by
- [L3] **Board**: Columns with an order chosen by hand
- [L4] **Company**: Projects with their own rules

## Reference board
Project APOLLO with 1,200 tasks, 5 columns, 14 people and 310 blocking links

## Running example
Task 88 is dragged between tasks 12 and 13, while someone else sets a blocker that closes a circle
