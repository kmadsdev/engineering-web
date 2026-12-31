<!-- HP-05.117 | plan | M -->
# Design a Social Network (Facebook, LinkedIn)
`HP-05.117` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Behind the news feed stands a graph with rules about sight. The page goes from one row for a friendship to a codebase where every read must pass the same check.

**Needs**: [Association](../../class-relationships/association/README.md), [Observer](../../behavioral-patterns/observer/README.md). **Leads to**: [Design Stack Overflow](../../easy-problems/design-stack-overflow/README.md), [Repository](../../application-patterns/repository/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Privacy Rules -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Privacy Rules</h3></td>
    <td><code>PR-01</code></td><td>Visibility Check</td><td>One function for posts, comments, photos and search</td></tr>
    <tr><td><code>PR-02</code></td><td>Blocking</td><td>Where the check has to sit so that nothing forgets it</td></tr>
    <tr><td><code>PR-03</code></td><td>Audience Changes</td><td>Whether a new friend sees old posts</td></tr>
    <!-- Social Graph -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Social Graph</h3></td>
    <td><code>SG-04</code></td><td>Friendship Storage</td><td>Storing a friendship so that both sides agree</td></tr>
    <tr><td><code>SG-05</code></td><td>Friend Requests</td><td>The states of an edge</td></tr>
    <tr><td><code>SG-06</code></td><td>Mutual Friends</td><td>Intersecting two sets of 200</td></tr>
    <tr><td><code>SG-07</code></td><td>Bidirectional Search</td><td>Why three steps reach millions, and how to search from both ends</td></tr>
    <!-- Posts & Feed -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Posts & Feed</h3></td>
    <td><code>PF-08</code></td><td>Reactions</td><td>One per member, changed often, counted always</td></tr>
    <tr><td><code>PF-09</code></td><td>Threaded Comments</td><td>A tree with a limit</td></tr>
    <tr><td><code>PF-10</code></td><td>Single-Database Feed</td><td>Merging 200 lists for 20 posts, computed</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-11</code></td><td>Social Graph in Java & SQL</td><td>Graph, sight and feed with tests for each audience</td></tr>
    <tr><td><code>IM-12</code></td><td>Visibility Test Matrix</td><td>Author, friend, stranger, blocked</td></tr>
    <!-- Evolution -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Evolution</h3></td>
    <td><code>EV-13</code></td><td>Account Deletion</td><td>What happens to messages and comments of others</td></tr>
    <tr><td><code>EV-14</code></td><td>Followers vs Friends</td><td>What LinkedIn's one-way edge changes</td></tr>
    <tr><td><code>EV-15</code></td><td>Distributed Boundary</td><td>The page that owns fan-out</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Edge**: Two members and a state
- [L1] **Member**: A profile with 12 fields and 4 levels of privacy
- [L2] **Post**: An author, an audience and reactions
- [L3] **Feed**: Posts of 200 friends in an order
- [L4] **Codebase**: One rule about sight, used everywhere

## Reference network
50,000 members, 200 friends each, posts for public, friends or a custom list

## Running example
Ana blocks Bruno one second after he opened her photo with 40 comments
