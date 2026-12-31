<!-- HP-05.108 | plan | M -->
# Design Stack Overflow
`HP-05.108` [Low-Level Design](../../README.md) › LLD Practice Problems › Easy Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A vote moves two scores, and it can be taken back, limited or reversed as fraud. The page goes from one row that says +1 to a site that serves pages from a few servers.

**Needs**: [Association](../../class-relationships/association/README.md), [Unit of Work](../../application-patterns/unit-of-work/README.md). **Leads to**: [Design a Social Network (Facebook, LinkedIn)](../../medium-problems/design-a-social-network/README.md), [Repository](../../application-patterns/repository/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Voting -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Voting</h3></td>
    <td><code>VO-01</code></td><td>Score & Reputation Update</td><td>Score of the post and points of its author, in one step</td></tr>
    <tr><td><code>VO-02</code></td><td>Vote Reversal</td><td>Why +1 to -1 changes the score by 2 and the author by 12</td></tr>
    <tr><td><code>VO-03</code></td><td>Vote Uniqueness</td><td>The unique key that makes a double click harmless</td></tr>
    <tr><td><code>VO-04</code></td><td>Daily Reputation Cap</td><td>Points that don't count, and what happens when a vote is undone</td></tr>
    <!-- Content Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Content Model</h3></td>
    <td><code>CM-05</code></td><td>Post Types</td><td>One type or three, and what comments need</td></tr>
    <tr><td><code>CM-06</code></td><td>Accepted Answers</td><td>One per question, changed at any time</td></tr>
    <tr><td><code>CM-07</code></td><td>Reputation Events</td><td>Recomputing 1,240 from the history</td></tr>
    <tr><td><code>CM-08</code></td><td>Revisions & Soft Deletion</td><td>Nothing is ever really gone</td></tr>
    <!-- Community Rules -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Community Rules</h3></td>
    <td><code>CR-09</code></td><td>Privilege Levels</td><td>Rights as data instead of ifs</td></tr>
    <tr><td><code>CR-10</code></td><td>Self-Vote Prevention</td><td>Where such rules live in the code</td></tr>
    <tr><td><code>CR-11</code></td><td>Tags</td><td>At most five, with synonyms that merge later</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-12</code></td><td>Voting in Java & SQL</td><td>Complete code with a test for each change of mind</td></tr>
    <tr><td><code>IM-13</code></td><td>Concurrent Vote Test</td><td>The hot answer, tested with threads</td></tr>
    <!-- Scaling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Scaling</h3></td>
    <td><code>SC-14</code></td><td>Question Page Queries</td><td>One query or nine, and what to keep in a cache</td></tr>
    <tr><td><code>SC-15</code></td><td>Vote Fraud Reversal</td><td>How a nightly job undoes 300 votes and corrects both numbers</td></tr>
    <tr><td><code>SC-16</code></td><td>Read Scaling</td><td>Why reading scales long before voting has to</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Vote row**: A user, a post and +1 or -1
- [L1] **Score**: A sum that is stored because it's read so often
- [L2] **Reputation**: Points derived from events, with a daily cap
- [L3] **Question**: A page with answers, comments and one accepted answer
- [L4] **Site**: Rights that grow with reputation

## Reference post
Question 4711 with 3 answers, scores 12, 7 and -2, and an author with 1,240 reputation

## Running example
Ana votes answer 2 up, changes to down, and an hour later her votes are reversed as serial voting
