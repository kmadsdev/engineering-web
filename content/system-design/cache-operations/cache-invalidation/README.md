<!-- AD-07.81 | plan | L -->
# Cache Invalidation
`AD-07.81` [System Design](../../README.md) › Scaling & Caching › Cache Operations

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

There is no moment at which a database and its copies change together, so every design chooses who may be wrong and for how long. The page starts with two messages, delete and commit, that cross on the way and ends with a company that measures the share of right answers in its cache with many nines.

**Needs**: [Cache-Aside](../../caching-strategies/cache-aside/README.md), [Replication Lag](../../../distributed-systems/replication-mechanics/replication-lag/README.md). **Leads to**: [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md), [Cache Coherence (MESI)](../../../hardware-silicon/memory-hierarchy/cache-coherence/README.md), [Bounded Staleness](../../../distributed-systems/consistency-models/bounded-staleness/README.md), [Cache Layers](../cache-layers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Invalidation Order -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Invalidation Order</h3></td>
    <td><code>IO-01</code></td><td>Delete before or after Commit</td><td>Two orders, two races, drawn</td></tr>
    <tr><td><code>IO-02</code></td><td>Delete vs Update</td><td>Why deleting is safer than updating</td></tr>
    <tr><td><code>IO-03</code></td><td>Lost Invalidation</td><td>What one lost delete per million means at 1,200 changes/s</td></tr>
    <tr><td><code>IO-04</code></td><td>TTL as Backstop</td><td>Choosing a lifetime from the cost of a wrong answer</td></tr>
    <!-- Versioning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Versioning</h3></td>
    <td><code>VE-05</code></td><td>Version in the Value</td><td>Refusing the older of two</td></tr>
    <tr><td><code>VE-06</code></td><td>Version in the Key</td><td>Changing the name instead of removing the content</td></tr>
    <tr><td><code>VE-07</code></td><td>Namespace Version</td><td>Forgetting a whole category with one increment</td></tr>
    <tr><td><code>VE-08</code></td><td>Version Sources</td><td>Row version, log position, clock, and their holes</td></tr>
    <!-- Dependency Tracking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Dependency Tracking</h3></td>
    <td><code>DT-09</code></td><td>Fragment Dependencies</td><td>Keeping a list of who depends on what</td></tr>
    <tr><td><code>DT-10</code></td><td>Cache Tags</td><td>Purging by meaning instead of by name</td></tr>
    <tr><td><code>DT-11</code></td><td>List & Query Results</td><td>Results that a new row makes wrong without a key of its own</td></tr>
    <!-- Invalidation Transport -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Invalidation Transport</h3></td>
    <td><code>IT-12</code></td><td>Application-Side Invalidation</td><td>Easy, and blind to every other writer</td></tr>
    <tr><td><code>IT-13</code></td><td>Log-Based Invalidation (CDC)</td><td>Deletes that follow the commit order</td></tr>
    <tr><td><code>IT-14</code></td><td>Pub/Sub Message Loss</td><td>What a subscriber misses while it's disconnected</td></tr>
    <tr><td><code>IT-15</code></td><td>Cross-Region Invalidation</td><td>A delete that arrives before the data does</td></tr>
    <tr><td><code>IT-16</code></td><td>Remote Markers</td><td>Reading from the far master for a moment</td></tr>
    <!-- Local Caches -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Local Caches</h3></td>
    <td><code>LC-17</code></td><td>Invalidation Broadcast</td><td>Broadcasting, and what a slow one still serves</td></tr>
    <tr><td><code>LC-18</code></td><td>Client-Side Caching (Redis Tracking)</td><td>Tracking in Redis and its memory</td></tr>
    <!-- Verification -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Verification</h3></td>
    <td><code>VR-19</code></td><td>Cache Consistency Monitoring (Meta Polaris)</td><td>How Meta watches its cache and what it reported</td></tr>
    <tr><td><code>VR-20</code></td><td>Read-Your-Writes with a Cache</td><td>A different promise for the one who wrote</td></tr>
    <tr><td><code>VR-21</code></td><td>Facebook Outage, 23 September 2010</td><td>How a check that deleted bad entries took down the site</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-22</code></td><td>Formulas</td><td>Wrong answers per hour from loss rate, lifetime and read rate</td></tr>
    <tr><td><code>RF-23</code></td><td>Code Lab</td><td>Run a million interleavings and count stale keys per strategy</td></tr>
    <tr><td><code>RF-24</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-25</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Copy**: Right until someone changes the original
- [L1] **Order**: Commit, delete, and what happens in between
- [L2] **Message**: "Forget this key", lost once in a million
- [L3] **Version**: A number that tells old from new
- [L4] **Dependency**: One price, 38 fragments
- [L5] **Region**: A replica that is older than the message
- [L6] **Measurement**: The share of answers that were right
- [L7] **Company**: Rules for who may cache what

## Reference shop
Maré's cache, 40 M fragments, 1,200 changes/s, São Paulo and Virginia with 115 ms between them, PostgreSQL 17

## Running example
The price of the red shoe falls to 49, and 38 cached fragments in two regions have to hear of it
