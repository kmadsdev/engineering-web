<!-- NW-13.22 | plan | M -->
# Internet & NAT Gateways
`NW-13.22` [Cloud](../../README.md) › Cloud Services › Cloud Networking

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An internet gateway swaps one address for another and remembers nothing. A NAT gateway remembers every flow. The page starts at the rewritten source port of one packet, explains the distributed service behind the word gateway, and ends at the invoice line that surprises most companies in their first year.

**Needs**: [Private Addresses & NAT](../../../networking/ip-addressing/private-addresses-nat/README.md), [Public & Private Subnets](../public-private-subnets/README.md), [Connection States & TIME_WAIT](../../../networking/tcp/connection-states-time-wait/README.md). **Leads to**: [Private Endpoints (PrivateLink)](../private-endpoints/README.md), [Data Transfer Costs](../../finops/data-transfer-costs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Address Translation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Address Translation</h3></td>
    <td><code>AT-01</code></td><td>Stateless One-to-One NAT</td><td>What the internet gateway does with a public address</td></tr>
    <tr><td><code>AT-02</code></td><td>Stateful Source NAT</td><td>Which fields a NAT rewrites and what it must store</td></tr>
    <tr><td><code>AT-03</code></td><td>Public IP Visibility in the Guest</td><td>Why the guest only ever sees 10.40.12.7</td></tr>
    <!-- NAT Port Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>NAT Port Limits</h3></td>
    <td><code>NP-04</code></td><td>Source Port Limit per Destination</td><td>Computing the limit from ports, addresses and destinations</td></tr>
    <tr><td><code>NP-05</code></td><td>Cloud NAT Port Allocation</td><td>How fixed port blocks per VM fail earlier and quieter</td></tr>
    <tr><td><code>NP-06</code></td><td>NAT Idle Timeout</td><td>What a reset after 350 seconds does to a payment client</td></tr>
    <tr><td><code>NP-07</code></td><td>Port Exhaustion</td><td>Symptoms, metrics and the order of repairs</td></tr>
    <!-- NAT Gateway Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>NAT Gateway Architecture</h3></td>
    <td><code>NG-08</code></td><td>Distributed Flow State (Hyperplane)</td><td>How one entry survives the loss of a machine</td></tr>
    <tr><td><code>NG-09</code></td><td>NAT Gateway Bandwidth</td><td>What scales by itself from 5 to 100 Gbit/s, and which bursts are dropped</td></tr>
    <tr><td><code>NG-10</code></td><td>Zonal NAT Gateways</td><td>What is saved and lost when three zones share a single gateway</td></tr>
    <!-- NAT Alternatives -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>NAT Alternatives</h3></td>
    <td><code>NA-11</code></td><td>Gateway Endpoint Offload</td><td>Finding the traffic to S3 and registries in 450 TB</td></tr>
    <tr><td><code>NA-12</code></td><td>NAT Instances</td><td>What a $30 machine does well, and who gets the pager</td></tr>
    <tr><td><code>NA-13</code></td><td>Egress-Only Internet Gateway</td><td>How an egress-only gateway keeps strangers out without translation</td></tr>
    <tr><td><code>NA-14</code></td><td>Elastic IP Allow Lists</td><td>Why partners ask for your 3 addresses, and what that ties down</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Port Arithmetic</td><td>Formula with 4 cases, from a crawler to one busy API</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Source port**: 16 bits that must be unique per destination
- [L1] **Translation entry**: Who asked, and under which borrowed port
- [L2] **Flow service**: A shared fleet that splits flows by hash
- [L3] **Gateway**: A name, an address, a zone
- [L4] **Zone**: The unit in which the door exists
- [L5] **Invoice**: An hourly fee and a fee per gigabyte

## Reference door
3 NAT gateways, 1 per zone, 450 TB per month, 2,100 instances behind them

## Running example
One call from a private instance to a payment provider, and the same call 55,001 times at once
