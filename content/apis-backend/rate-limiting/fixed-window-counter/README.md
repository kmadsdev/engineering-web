<!-- ENG-14.55 | plan | S -->
# Fixed Window Counter
`ENG-14.55` [Backend & APIs](../../README.md) › Traffic Policy › Rate Limiting

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Count requests per minute and start again at zero. It takes one atomic instruction, and it has a hole at every full minute. The page goes from INCR and its expiry to monthly quotas, where the hole doesn't matter and the simplicity wins.

**Needs**: [Token Bucket](../token-bucket/README.md). **Leads to**: [Sliding Window Counter](../sliding-window-counter/README.md), [429 & Retry-After](../429-retry-after/README.md), [Per-Tenant Limits & Metering](../../../system-design/multi-tenancy/per-tenant-limits-metering/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Counter Mechanics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Counter Mechanics</h3></td>
    <td><code>CM-01</code></td><td>Window Keys</td><td>How a division names the window, without any timer</td></tr>
    <tr><td><code>CM-02</code></td><td>INCR & EXPIRE</td><td>How a crash between the two blocks a customer for ever</td></tr>
    <tr><td><code>CM-03</code></td><td>Rejected Request Accounting</td><td>Whether a rejected request should use up quota</td></tr>
    <!-- Boundary Effects -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Boundary Effects</h3></td>
    <td><code>BE-04</code></td><td>Boundary Burst</td><td>The double burst on a time line, with the worst case proved</td></tr>
    <tr><td><code>BE-05</code></td><td>Synchronized Resets</td><td>How a common reset makes a peak out of polite clients</td></tr>
    <tr><td><code>BE-06</code></td><td>Per-Client Windows</td><td>What a personal start time repairs, and what it doesn't</td></tr>
    <!-- Long Windows -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Long Windows</h3></td>
    <td><code>LW-07</code></td><td>Daily & Monthly Quotas</td><td>Why a quota of 1 million a month wants exactly this</td></tr>
    <tr><td><code>LW-08</code></td><td>Billing Time Zones</td><td>Whose midnight ends the day on an invoice</td></tr>
    <tr><td><code>LW-09</code></td><td>Failures</td><td>Counters without expiry, a reset that woke up every client</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Counter**: One integer that only goes up
- [L1] **Window name**: A key that contains the minute
- [L2] **Expiry**: A second command that can get lost
- [L3] **Edge**: The instant when everybody has a full quota again
- [L4] **Fleet**: Thousands of clients that wait for the same second
- [L5] **Plan**: A monthly quota on an invoice

## Reference limit
6,000 requests per minute and key, with counters in Redis

## Running example
A script sends 6,000 requests at 12:00:59 and 6,000 more at 12:01:00
