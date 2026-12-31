<!-- NW-11.20 | plan | M -->
# Peering & Transit
`NW-11.20` [Networking](../../README.md) › Network Foundations › Routing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The internet is held together by cables between competitors and by a percentile on an invoice. The page starts at one cross-connect in a cage and ends with the disputes in which millions of customers watched a video buffer.

**Needs**: [BGP & Autonomous Systems](../bgp-autonomous-systems/README.md). **Leads to**: [Points of Presence](../../edge-networks/points-of-presence/README.md), [CDN Servers Inside Internet Providers](../../edge-networks/cdn-servers-inside-internet-providers/README.md), [Data Transfer Costs](../../../cloud/finops/data-transfer-costs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Interconnection Agreements -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interconnection Agreements</h3></td>
    <td><code>IA-01</code></td><td>IP Transit</td><td>Paying for the whole routing table and being announced to everyone</td></tr>
    <tr><td><code>IA-02</code></td><td>Settlement-Free Peering</td><td>Swapping customers for free, and the conditions behind free</td></tr>
    <tr><td><code>IA-03</code></td><td>Tier 1 Networks</td><td>Who really buys from nobody, and why the word is worth money</td></tr>
    <!-- Traffic Billing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Traffic Billing</h3></td>
    <td><code>TB-04</code></td><td>95th Percentile Billing</td><td>8640 samples, the top 432 free, and how to use 36 hours of peak</td></tr>
    <tr><td><code>TB-05</code></td><td>Peering Break-Even</td><td>Port, cross-connect and transport against transit price, solved for traffic</td></tr>
    <tr><td><code>TB-06</code></td><td>Backhaul Cost</td><td>Why the cable to the exchange can cost more than the exchange</td></tr>
    <!-- Interconnection Points -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interconnection Points</h3></td>
    <td><code>IP-07</code></td><td>Internet Exchange Points</td><td>Route servers, one shared VLAN, and 100 sessions through one</td></tr>
    <tr><td><code>IP-08</code></td><td>Private Interconnects</td><td>When two networks outgrow the shared switch</td></tr>
    <tr><td><code>IP-09</code></td><td>Remote Peering</td><td>A neighbor that is 5 ms away and looks local in the routing table</td></tr>
    <!-- Disputes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Disputes</h3></td>
    <td><code>DI-10</code></td><td>Peering Disputes</td><td>Netflix, Comcast and Cogent, and what a full port did to viewers in 2014</td></tr>
    <tr><td><code>DI-11</code></td><td>Internet Partitions</td><td>When two large networks don't exchange routes and their customers can't meet</td></tr>
    <tr><td><code>DI-12</code></td><td>Sender-Pays Rules</td><td>What sender-pays rules changed in Korea, in latency and in price</td></tr>
    <!-- Operations -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Operations</h3></td>
    <td><code>OP-13</code></td><td>Peering Requests</td><td>PeeringDB record, policy, prefix limits and what the other side checks</td></tr>
    <tr><td><code>OP-14</code></td><td>Tromboning</td><td>Why two providers in São Paulo once met in Miami, and how IX.br changed that</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Break-Even Calculator</td><td>A program with ports, prices and percentiles as inputs</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Commit, burst, paid peering, donut peering, carrier hotel</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Norton's peering studies, PeeringDB, exchange statistics and price surveys</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cross-connect**: One pair of fibers between two cages, billed per month
- [L1] **Port**: 10, 100 or 400 Gbit/s that is empty or full
- [L2] **Session**: Two routers that exchange only their own customers' routes
- [L3] **Sample**: Traffic averaged over 5 minutes, 8640 times in 30 days
- [L4] **Contract**: A commit, a price per Mbit/s and a percentile
- [L5] **Exchange**: One switch fabric where hundreds of networks meet
- [L6] **Market**: A dozen networks that pay nobody, and everyone else

## Reference network
AS64500 with 40 Gbit/s of peak traffic, two transit contracts, 10 % commit, one 100 Gbit/s port at an exchange

## Running example
One month of 5-minute samples, sorted, and the one sample that sets the bill
