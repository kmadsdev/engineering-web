<!-- HP-05.132 | plan | M -->
# Design CricInfo
`HP-05.132` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A cricket match is a log of balls, and every score on the page is computed from it. The page goes from one delivery to a final watched by 25 million people at once.

**Needs**: [Command-Query Separation](../../coupling-cohesion/command-query-separation/README.md). **Leads to**: [Event Sourcing](../../../system-design/event-patterns/event-sourcing/README.md), [Observer](../../behavioral-patterns/observer/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Scoring Model -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Scoring Model</h3></td>
    <td><code>SM-01</code></td><td>Delivery Record</td><td>Which fields one ball needs, and which are derived</td></tr>
    <tr><td><code>SM-02</code></td><td>Extras</td><td>Wide, no-ball, bye and leg bye, and who each run belongs to</td></tr>
    <tr><td><code>SM-03</code></td><td>Dismissals</td><td>Ten ways out, and which of them count for the bowler</td></tr>
    <tr><td><code>SM-04</code></td><td>Strike Rotation</td><td>Who faces the next ball after 3 runs, an over or a wicket</td></tr>
    <tr><td><code>SM-05</code></td><td>Legal-Ball Counting</td><td>Why over 34 can have 8 deliveries</td></tr>
    <!-- Event Log -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Event Log</h3></td>
    <td><code>EL-06</code></td><td>Derived Scorecard</td><td>Computing batting, bowling and total from the same 600 records</td></tr>
    <tr><td><code>EL-07</code></td><td>Retroactive Corrections</td><td>What must be computed again when ball 34.2 changes</td></tr>
    <tr><td><code>EL-08</code></td><td>Incremental Aggregates</td><td>When folding 300 balls per update is still cheap enough</td></tr>
    <tr><td><code>EL-09</code></td><td>Commentary Versioning</td><td>How text stays tied to a ball that was replaced</td></tr>
    <!-- Rules and Formats -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Rules and Formats</h3></td>
    <td><code>RU-10</code></td><td>Format Rules as Data</td><td>Test, one-day and T20 without three subclasses</td></tr>
    <tr><td><code>RU-11</code></td><td>Rain-Reduced Targets</td><td>What the model must hold for the DLS method</td></tr>
    <tr><td><code>RU-12</code></td><td>Super Over</td><td>Extra innings that break a two-innings assumption</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-13</code></td><td>Scorecard Implementation</td><td>Log, fold and scorecard in Java and Python</td></tr>
    <tr><td><code>IM-14</code></td><td>Golden-Match Tests</td><td>Replaying a real scorecard ball by ball</td></tr>
    <!-- Live Audience -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Live Audience</h3></td>
    <td><code>LA-15</code></td><td>Score Fan-Out</td><td>25 million readers of a value that changes every 40 s</td></tr>
    <tr><td><code>LA-16</code></td><td>Cache Invalidation per Ball</td><td>One small object that everyone may fetch</td></tr>
    <tr><td><code>LA-17</code></td><td>Career Statistics</td><td>Averages over 150 years of matches, and late corrections</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-18</code></td><td>Glossary</td><td>Cricket terms for engineers</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Delivery**: Bowler, batter, runs, extras and a wicket
- [L1] **Over**: Six legal balls, however many are bowled
- [L2] **Innings**: A fold over about 300 deliveries
- [L3] **Match**: Two innings, a toss and a result
- [L4] **Audience**: One writer and 25 million readers

## Reference match
A one-day game with 50 overs per side, 11 players each, about 600 deliveries

## Running example
Over 34.2 is a no-ball with a run-out on the second run, and is corrected five minutes later
