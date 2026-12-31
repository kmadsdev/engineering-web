<!-- AD-08.18 | plan | M -->
# Bounded Clock Uncertainty (TrueTime)
`AD-08.18` [Distributed Systems](../../README.md) › Theory › Time & Order

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

TrueTime doesn't return a time. It returns an interval that surely contains it, and a transaction waits until its own timestamp is surely in the past. The page goes from GPS antennas and atomic clocks to a commit that waits 8 ms so that the whole planet agrees on the order.

**Needs**: [Clock Skew & NTP](../clock-skew-ntp/README.md), [Linearizability](../../consistency-models/linearizability/README.md). **Leads to**: [Cross-Shard Commits (Percolator, Spanner)](../../transaction-protocols/cross-shard-commits/README.md), [Hybrid Logical Clocks](../hybrid-logical-clocks/README.md), [Distributed SQL (CockroachDB, Spanner, TiDB)](../../../data-storage/relational-engines/distributed-sql/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- TrueTime -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>TrueTime</h3></td>
    <td><code>TR-01</code></td><td>TT.now Interval</td><td>What TT.now returns and what must be true of it</td></tr>
    <tr><td><code>TR-02</code></td><td>Uncertainty Growth</td><td>How 200 ppm over 30 s adds 6 ms to a base of 1 ms</td></tr>
    <tr><td><code>TR-03</code></td><td>GPS & Atomic Time Masters</td><td>Why two kinds of masters fail in different ways</td></tr>
    <tr><td><code>TR-04</code></td><td>Faulty Time Master Rejection</td><td>How a server finds the liar among its time sources</td></tr>
    <!-- Commit Wait -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Commit Wait</h3></td>
    <td><code>CW-05</code></td><td>Commit Wait Rule</td><td>Why two times the average error makes the order certain</td></tr>
    <tr><td><code>CW-06</code></td><td>Cross-Continent Commit Order</td><td>Both commits with intervals drawn to scale</td></tr>
    <tr><td><code>CW-07</code></td><td>Overlap with Consensus</td><td>How it overlaps with the consensus round trip</td></tr>
    <tr><td><code>CW-08</code></td><td>Violated Clock Bounds</td><td>Which guarantee breaks, and how rare Google measured it to be</td></tr>
    <!-- Alternatives -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Alternatives</h3></td>
    <td><code>AL-09</code></td><td>AWS ClockBound</td><td>What microsecond intervals on ordinary instances change</td></tr>
    <tr><td><code>AL-10</code></td><td>Read Restarts</td><td>How CockroachDB trades commit wait for read restarts</td></tr>
    <tr><td><code>AL-11</code></td><td>Central Timestamp Service</td><td>What TiDB and Percolator do instead, and its round trip</td></tr>
    <tr><td><code>AL-12</code></td><td>External Consistency Use Cases</td><td>Workloads where external order is worth the wait</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Formulas & Constants</td><td>Uncertainty, wait and throughput per row with numbers</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Oscillator**: Local quartz trusted to 200 millionths
- [L1] **Time master**: A GPS antenna or an atomic clock in each data center
- [L2] **Interval**: Earliest and latest instead of now
- [L3] **Commit**: A wait until the timestamp is surely past
- [L4] **Database**: Reads without locks at one global time
- [L5] **Planet**: External consistency between continents

## Reference clock
sync every 30 s, assumed drift 200 ppm, uncertainty from 1 to 7 ms, 4 ms on average

## Running example
Transfer T1 gets a timestamp, waits out the uncertainty, and only then tells Ana that it's done
