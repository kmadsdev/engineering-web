<!-- NW-13.11 | plan | M -->
# Specialist Clouds (Hetzner, CoreWeave)
`NW-13.11` [Cloud](../../README.md) › Cloud Fundamentals › Providers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One kind of specialist sells plain servers with thin margins, another sells racks of GPUs with borrowed money. The page starts at the price of one core hour and at one optical link in a training cluster, and ends at debt, customer concentration and what happens to your data when a small provider fails.

**Needs**: [Virtual Machines (EC2, Compute Engine)](../../compute/virtual-machines/README.md), [Rack-Scale Systems](../../../hardware-silicon/server-design/rack-scale-systems/README.md). **Leads to**: [Unit Economics](../../finops/unit-economics/README.md), [Warehouse-Scale Computers](../../cloud-internals/warehouse-scale-computers/README.md), [Distributed Training (FSDP, Tensor Parallelism)](../../../machine-learning/pretraining/distributed-training/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Low-Cost Clouds -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Low-Cost Clouds</h3></td>
    <td><code>LC-01</code></td><td>Price per Core Breakdown</td><td>Price per core split into hardware, power, transit, services and margin</td></tr>
    <tr><td><code>LC-02</code></td><td>Included Traffic</td><td>How 20 TB per server is possible at European exchange points</td></tr>
    <tr><td><code>LC-03</code></td><td>Self-Managed Databases</td><td>What a team takes back when no managed service exists</td></tr>
    <!-- GPU Clouds -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>GPU Clouds</h3></td>
    <td><code>GC-04</code></td><td>Non-Blocking GPU Fabric</td><td>Cables, switches and optics of one training cluster</td></tr>
    <tr><td><code>GC-05</code></td><td>Bare Metal Kubernetes</td><td>Why the hypervisor is left out and what isolates tenants instead</td></tr>
    <tr><td><code>GC-06</code></td><td>GPU Failures & Spare Nodes</td><td>How spare nodes, burn-in and checkpoints decide the useful hours</td></tr>
    <tr><td><code>GC-07</code></td><td>Goodput per Dollar</td><td>Why the cheaper hourly price can be the dearer training run</td></tr>
    <!-- Provider Risk -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Provider Risk</h3></td>
    <td><code>PR-08</code></td><td>Customer Concentration</td><td>What CoreWeave's filing says about concentration and debt</td></tr>
    <tr><td><code>PR-09</code></td><td>GPU Depreciation</td><td>How 4 or 6 years of assumed life change profit and price</td></tr>
    <tr><td><code>PR-10</code></td><td>Off-Provider Backups</td><td>Which backups you must keep somewhere else</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Provider Price Table</td><td>Core, GB, TB and GPU hour at six providers on one date</td></tr>
    <tr><td><code>RF-12</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Price pages and filings behind each number</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Core hour**: The same silicon with a different price tag
- [L1] **Server**: Consumer parts, auctioned leftovers, or 8 GPUs at 10 kW
- [L2] **Fabric**: 400 or 800 Gbit/s per GPU, where the training job waits
- [L3] **Hall**: Built for cheap air, or for 130 kW per rack
- [L4] **Customer list**: Thousands of small ones, or two that pay most of the bill
- [L5] **Lender**: Loans secured by chips that age in years

## Reference comparison
48 cores, 256 GB, 20 TB out per month, and 1,024 GPUs for 30 days

## Running example
Marola's image resizer, moved from 40 rented instances to 6 dedicated servers
