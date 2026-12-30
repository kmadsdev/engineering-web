<!-- ENG-14.71 | plan | M -->
# Realtime Database Subscriptions
`ENG-14.71` [Backend & APIs](../../README.md) › Server-Side Engineering › Hosted Backends

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The client asks a query and wants to hear when its answer changes, which turns the database inside out. The page goes from one record in the write-ahead log to the arithmetic of 10,000 listeners who each need a permission check.

**Needs**: [WebSockets](../../push-streaming-styles/websockets/README.md), [Write-Ahead Log (WAL)](../../../data-storage/engine-internals/write-ahead-log/README.md). **Leads to**: [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Backend as a Service (Supabase, Firebase)](../backend-as-a-service/README.md), [Offline-First Sync](../../../client-engineering/app-architecture/offline-first-sync/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Change Capture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Change Capture</h3></td>
    <td><code>CC-01</code></td><td>Triggers vs Polling vs Log</td><td>Three ways to hear of an UPDATE, with cost and gaps</td></tr>
    <tr><td><code>CC-02</code></td><td>LISTEN & NOTIFY</td><td>What fits into fewer than 8,000 bytes, and who hears nothing</td></tr>
    <tr><td><code>CC-03</code></td><td>Logical Replication Slots</td><td>How a replication slot delivers every change, and fills the disk when nobody reads</td></tr>
    <!-- Subscription Matching -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Subscription Matching</h3></td>
    <td><code>SM-04</code></td><td>Fan-Out Cost</td><td>What 50 writes and 10,000 listeners cost when each is asked</td></tr>
    <tr><td><code>SM-05</code></td><td>Subscription Indexes</td><td>How to look up queries by row instead of rows by query</td></tr>
    <tr><td><code>SM-06</code></td><td>Per-Subscriber Authorization</td><td>Why the rule must run for the reader, and for the old row too</td></tr>
    <tr><td><code>SM-07</code></td><td>Batched Query Polling</td><td>How a live query is simply run once per second for a group</td></tr>
    <!-- Consistency -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Consistency</h3></td>
    <td><code>CO-08</code></td><td>Snapshot & Stream</td><td>How a client joins both without a gap, using a log position</td></tr>
    <tr><td><code>CO-09</code></td><td>Filter Exit Events</td><td>Why a row that no longer fits must still be announced</td></tr>
    <tr><td><code>CO-10</code></td><td>Resynchronization</td><td>What is replayed, and when starting over is cheaper</td></tr>
    <tr><td><code>CO-11</code></td><td>Transaction Boundaries</td><td>Whether a screen can show half a transfer</td></tr>
    <!-- Trade-offs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Trade-offs</h3></td>
    <td><code>TO-12</code></td><td>Firestore vs Supabase vs Hasura</td><td>Firestore listeners, Supabase Realtime and Hasura live queries compared</td></tr>
    <tr><td><code>TO-13</code></td><td>Row Changes vs Domain Events</td><td>When to announce an event instead of a table</td></tr>
    <tr><td><code>TO-14</code></td><td>Failures</td><td>A forgotten slot that filled the disk, hidden columns sent in the old row</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>Matching 50 changes to 10,000 filters, one by one and with an index</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Log record**: A changed row, as the database wrote it for itself
- [L1] **Decoder**: Bytes of the log turned into before and after
- [L2] **Filter**: The question whether this change concerns this client
- [L3] **Permission**: The question whether this client may see it
- [L4] **Socket**: A message on a connection that may be gone
- [L5] **Local copy**: The client's own table, kept in step
- [L6] **Fan-out**: 50 writes that become 500,000 decisions a second

## Reference channel
10,000 subscribers to orders, 50 writes/s, behind a server that reads the replication log

## Running example
ord_7Q2M9KX4 turns paid, and one of 10,000 dashboards has to show it
