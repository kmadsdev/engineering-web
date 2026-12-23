<!-- AD-07.15 | plan | M -->
# Fan-Out on Write vs on Read
`AD-07.15` [System Design](../../README.md) › Design Process › Core Trade-offs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One post has to meet all its readers, and someone must do the introductions. The page starts with one row copied into one follower's list and ends with a mixed design where 0.1 % of the accounts are treated differently.

**Needs**: [Access Patterns & Read/Write Ratio](../../requirements/access-patterns-read-write-ratio/README.md), [Push vs Pull](../push-vs-pull/README.md). **Leads to**: [Design a News Feed (X, Instagram)](../../medium-system-problems/design-a-news-feed/README.md), [Design a Notification Service](../../easy-system-problems/design-a-notification-service/README.md), [Social Graph Stores (TAO)](../../../internet-platforms/social-platforms/social-graph-stores/README.md), [Views & Materialized Views](../../../data-storage/sql/views-materialized-views/README.md), [Feed Ranking](../../../internet-platforms/social-platforms/feed-ranking/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cost Model -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost Model</h3></td>
    <td><code>CM-01</code></td><td>Write Fan-Out Cost</td><td>116 posts/s become 23,200 writes/s</td></tr>
    <tr><td><code>CM-02</code></td><td>Read Fan-Out Cost</td><td>5,787 opens/s become 1.7 million reads/s</td></tr>
    <tr><td><code>CM-03</code></td><td>Break-Even Point</td><td>Followers, reads per post, and where the costs cross</td></tr>
    <!-- Skewed Followers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Skewed Followers</h3></td>
    <td><code>SF-04</code></td><td>Celebrity Accounts</td><td>How long the queue is behind one celebrity</td></tr>
    <tr><td><code>SF-05</code></td><td>Hybrid Fan-Out</td><td>Merge a prepared list with a few live ones</td></tr>
    <tr><td><code>SF-06</code></td><td>Inactive Followers</td><td>Copies for accounts asleep since March</td></tr>
    <!-- Consistency of Copies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Consistency of Copies</h3></td>
    <td><code>CC-07</code></td><td>Deletes, Edits & Blocks</td><td>Changing what already sits in 20 million lists</td></tr>
    <tr><td><code>CC-08</code></td><td>Ordering of Late Copies</td><td>Two posts that reach two followers in different order</td></tr>
    <tr><td><code>CC-09</code></td><td>Reference vs Full Copy</td><td>What to copy and what to look up</td></tr>
    <!-- Other Uses -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Other Uses</h3></td>
    <td><code>OU-10</code></td><td>Group Chat, Permissions & Materialized Views</td><td>Group chat, notifications, permissions, materialized views</td></tr>
    <tr><td><code>OU-11</code></td><td>Unbounded Group Size</td><td>How a limit of 50 members was quietly raised to 5,000</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Code Lab</td><td>Simulate both costs over a skewed follower graph</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Copy**: A post ID of 8 bytes in one follower's list
- [L1] **Post**: 200 copies, or 20 million
- [L2] **Read**: One list, or 300 lists merged
- [L3] **Queue**: Copies still on their way
- [L4] **Product**: Fresh for everyone, or cheap for everyone

## Reference app
Praça, 116 posts/s, 200 followers on average, 5,787 feed opens/s, one singer with 20 M followers

## Running example
One photo from a user with 200 followers, then the same photo from the singer with 20 million
