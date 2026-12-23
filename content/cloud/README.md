# Cloud
`NW-13` [Engineering Archive](../README.md)

The subjects of Cloud. `plan` pages have the structure, `base` pages the facts with their sources. `deep` pages are learning paths that start from zero: a scene from real life, how it works, the deep dive, and something to build.

## Start here
The pages that most others stand on, in the order to read them: [Regions & Availability Zones](cloud-models/regions-availability-zones/README.md) → [Functions (Lambda, Cloud Run Functions)](compute/functions/README.md) → [Virtual Private Cloud (VPC)](cloud-networking/virtual-private-cloud/README.md) → [Cloud IAM Roles & Policies](accounts-access/cloud-iam-roles-policies/README.md) → [Warehouse-Scale Computers](cloud-internals/warehouse-scale-computers/README.md) → [Virtual Machines (EC2, Compute Engine)](compute/virtual-machines/README.md) → [Security Groups & Network ACLs](cloud-networking/security-groups-network-acls/README.md) → [Cost Allocation & Showback](finops/cost-allocation-showback/README.md) → [Data Transfer Costs](finops/data-transfer-costs/README.md).

```mermaid
flowchart LR
    nNW_13_03(["✓ Regions #amp; Availability Zones"])
    nNW_13_15(["✓ Functions (Lambda, Cloud Run Functions)"])
    nNW_13_19(["✓ Virtual Private Cloud (VPC)"])
    nNW_13_26(["✓ Cloud IAM Roles #amp; Policies"])
    nNW_13_39(["✓ Warehouse-Scale Computers"])
    nNW_13_12(["✓ Virtual Machines (EC2, Compute Engine)"])
    nNW_13_21(["✓ Security Groups #amp; Network ACLs"])
    nNW_13_32(["✓ Cost Allocation #amp; Showback"])
    nNW_13_36(["✓ Data Transfer Costs"])
    nNW_13_03 --> nNW_13_12
    nNW_13_19 --> nNW_13_21
    nNW_13_03 --> nNW_13_36
```
*Figure 1: The start pages. An arrow goes from what a page needs to the pages that build on it. A check mark and a rounded box mean a finished learning path.*

## Subjects
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Subject</th>
    <th>What it answers</th>
    <th>Depth</th>
</tr></thead><tbody>
    <!-- Cloud Models -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Cloud Models</h3>
    <h8>Cloud Fundamentals</h8></td>
    <td nowrap><code>NW-13.01</code></td><td><a href="cloud-models/iaas-paas-saas-faas/README.md">IaaS, PaaS, SaaS & FaaS</a></td><td>Which layers you rent, what unit the meter counts, and who is awake when a layer breaks</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.02</code></td><td><a href="cloud-models/shared-responsibility-model/README.md">Shared Responsibility Model</a></td><td>Which control failed when data leaks from a cloud, and whose job that control was</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.03</code></td><td><a href="cloud-models/regions-availability-zones/README.md">Regions & Availability Zones</a></td><td>What really fails together in a cloud, and what the distance between two buildings costs</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.04</code></td><td><a href="cloud-models/public-private-hybrid-multi-cloud/README.md">Public, Private, Hybrid & Multi-Cloud</a></td><td>When owning servers beats renting them, and what a second cloud really adds</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.05</code></td><td><a href="cloud-models/vendor-lock-in-portability/README.md">Vendor Lock-In & Portability</a></td><td>What it would cost to leave, in bytes, in code and in months, and when that price is fine</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.06</code></td><td><a href="cloud-models/well-architected-reviews/README.md">Well-Architected Reviews</a></td><td>How two hours of precise questions find the risk that a year of dashboards didn't show</td><td>plan</td></tr>
    <!-- Providers -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Providers</h3>
    <h8>Cloud Fundamentals</h8></td>
    <td nowrap><code>NW-13.07</code></td><td><a href="providers/aws/README.md">AWS</a></td><td>How one signed HTTPS request reaches one of 200 services, and why they fail the way they do</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.08</code></td><td><a href="providers/google-cloud/README.md">Google Cloud (GCP)</a></td><td>What changes for a customer when the cloud is cut out of one planet-wide private system</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.09</code></td><td><a href="providers/cloudflare/README.md">Cloudflare</a></td><td>How a cloud works when every server in every city runs every service</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.10</code></td><td><a href="providers/microsoft-azure/README.md">Microsoft Azure</a></td><td>Why Azure thinks in tenants and resource groups, and what sits between a PUT and a server</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.11</code></td><td><a href="providers/specialist-clouds/README.md">Specialist Clouds (Hetzner, CoreWeave)</a></td><td>What a provider leaves out to sell the same core for a fraction, or a GPU before anyone else</td><td>plan</td></tr>
    <!-- Compute -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Compute</h3>
    <h8>Cloud Services</h8></td>
    <td nowrap><code>NW-13.12</code></td><td><a href="compute/virtual-machines/README.md">Virtual Machines (EC2, Compute Engine)</a></td><td>What happens between an API call and a login prompt, and what you really bought by the second</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.13</code></td><td><a href="compute/managed-containers/README.md">Managed Containers (ECS, Fargate, Cloud Run)</a></td><td>Who starts your container, on what machine, and what the missing machine costs you</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.14</code></td><td><a href="compute/managed-kubernetes/README.md">Managed Kubernetes (EKS, GKE, AKS)</a></td><td>Which half of Kubernetes the provider runs, and what is left to break in yours</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.15</code></td><td><a href="compute/functions/README.md">Functions (Lambda, Cloud Run Functions)</a></td><td>Who holds your code between two requests, and why one request per sandbox shapes everything</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.16</code></td><td><a href="compute/edge-functions/README.md">Edge Functions (Cloudflare Workers, Lambda@Edge)</a></td><td>Which code is worth running 10 ms from the user, when the data is still 100 ms away</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.17</code></td><td><a href="compute/autoscaling-groups/README.md">Autoscaling Groups</a></td><td>Why new machines arrive minutes after the load, and how to make that harmless</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.18</code></td><td><a href="compute/cold-starts/README.md">Cold Starts</a></td><td>Where 900 ms go before the first line of your handler, and which of them you control</td><td>plan</td></tr>
    <!-- Cloud Networking -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Cloud Networking</h3>
    <h8>Cloud Services</h8></td>
    <td nowrap><code>NW-13.19</code></td><td><a href="cloud-networking/virtual-private-cloud/README.md">Virtual Private Cloud (VPC)</a></td><td>How millions of customers all use 10.0.0.0/16 on the same cables without meeting</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.20</code></td><td><a href="cloud-networking/public-private-subnets/README.md">Public & Private Subnets</a></td><td>Why one line in a route table is the whole difference, and what else must be true to be reachable</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.21</code></td><td><a href="cloud-networking/security-groups-network-acls/README.md">Security Groups & Network ACLs</a></td><td>Where a packet is judged, what the judge remembers, and what happens when its memory is full</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.22</code></td><td><a href="cloud-networking/internet-nat-gateways/README.md">Internet & NAT Gateways</a></td><td>How a private machine reaches the internet, and why its door runs out of ports before bandwidth</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.23</code></td><td><a href="cloud-networking/vpc-peering-transit-gateways/README.md">VPC Peering & Transit Gateways</a></td><td>How 80 private networks become one, and how they stay apart where they must</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.24</code></td><td><a href="cloud-networking/private-endpoints/README.md">Private Endpoints (PrivateLink)</a></td><td>How to call one service in someone else's network without joining the networks</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.25</code></td><td><a href="cloud-networking/hybrid-links/README.md">Hybrid Links (Direct Connect, Site-to-Site VPN)</a></td><td>What it takes to make a warehouse in Hamburg and a VPC behave like one network</td><td>plan</td></tr>
    <!-- Accounts & Access -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Accounts & Access</h3>
    <h8>Cloud Services</h8></td>
    <td nowrap><code>NW-13.26</code></td><td><a href="accounts-access/cloud-iam-roles-policies/README.md">Cloud IAM Roles & Policies</a></td><td>How a cloud decides hundreds of millions of times per second whether this caller may do this</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.27</code></td><td><a href="accounts-access/landing-zones-account-structure/README.md">Landing Zones & Account Structure</a></td><td>How many accounts a company needs, and what must exist before the first one is used</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.28</code></td><td><a href="accounts-access/workload-identity-federation/README.md">Workload Identity Federation</a></td><td>How a build server gets cloud access without owning a secret</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.29</code></td><td><a href="accounts-access/service-quotas/README.md">Service Quotas</a></td><td>Which numbers stop you although you pay, whom they protect, and how to see them coming</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.30</code></td><td><a href="accounts-access/resource-tagging/README.md">Resource Tagging</a></td><td>How two short strings decide who pays, who gets paged, and who may delete</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.31</code></td><td><a href="accounts-access/hybrid-identity/README.md">Hybrid Identity (Entra ID, Active Directory)</a></td><td>How one employee is the same person in a 1999 directory and a cloud, and which side an attacker prefers</td><td>plan</td></tr>
    <!-- FinOps -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>FinOps</h3>
    <h8>Cloud Cost</h8></td>
    <td nowrap><code>NW-13.32</code></td><td><a href="finops/cost-allocation-showback/README.md">Cost Allocation & Showback</a></td><td>How millions of metered seconds become one number per team that the team believes</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.33</code></td><td><a href="finops/rightsizing/README.md">Rightsizing</a></td><td>How to give a machine what it needs when its graph says 12 % and its owner says no</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.34</code></td><td><a href="finops/savings-plans-reserved-capacity/README.md">Savings Plans & Reserved Capacity</a></td><td>How much to promise for how long, and what an empty promise costs</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.35</code></td><td><a href="finops/spot-instances/README.md">Spot Instances</a></td><td>What you really buy at 60 to 90 % off, and which work survives losing it in two minutes</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.36</code></td><td><a href="finops/data-transfer-costs/README.md">Data Transfer Costs</a></td><td>What one gigabyte costs on each path, and why the same byte can be billed four times</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.37</code></td><td><a href="finops/unit-economics/README.md">Unit Economics</a></td><td>Whether two cents per order is good news, and what it becomes at ten times the orders</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.38</code></td><td><a href="finops/budgets-anomaly-alerts/README.md">Budgets & Anomaly Alerts</a></td><td>How to learn about a $9,000 mistake on Saturday instead of on the third of next month</td><td>plan</td></tr>
    <!-- Cloud Internals -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cloud Internals</h3>
    <h8>Inside a Cloud</h8></td>
    <td nowrap><code>NW-13.39</code></td><td><a href="cloud-internals/warehouse-scale-computers/README.md">Warehouse-Scale Computers</a></td><td>Why a building with 56,000 servers is designed, programmed and paid for as one machine</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-13.40</code></td><td><a href="cloud-internals/virtualization-offload/README.md">Virtualization Offload (Nitro)</a></td><td>What happens when the hypervisor's work moves to a card, and who the card answers to</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.41</code></td><td><a href="cloud-internals/isolates-vs-containers-at-the-edge/README.md">Isolates vs Containers at the Edge</a></td><td>How 10,000 customers share one process, and what guards them from each other</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.42</code></td><td><a href="cloud-internals/custom-cloud-processors/README.md">Custom Cloud Processors (Graviton, Axion, Cobalt)</a></td><td>Why cloud companies design processors, and what your code must do to profit</td><td>plan</td></tr>
    <!-- Data Centers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Data Centers</h3>
    <h8>Inside a Cloud</h8></td>
    <td nowrap><code>NW-13.43</code></td><td><a href="data-centers/region-planning/README.md">Region Planning</a></td><td>How a site for 290 megawatts is chosen, built in steps and filled over ten years</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.44</code></td><td><a href="data-centers/power-efficiency/README.md">Power Efficiency (PUE)</a></td><td>What happens to a watt between the substation and a transistor, and what the ratio leaves out</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-13.45</code></td><td><a href="data-centers/sovereign-clouds/README.md">Sovereign Clouds</a></td><td>Who can be forced to open your data or to switch you off, and which designs change the answer</td><td>plan</td></tr>
</tbody></table>
