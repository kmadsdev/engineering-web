<!-- NW-13.14 | plan | M -->
# Managed Kubernetes (EKS, GKE, AKS)
`NW-13.14` [Cloud](../../README.md) › Cloud Services › Compute

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The provider runs etcd and the API servers, and hands you a URL with a version number that expires. The page starts at the two network interfaces that tie a foreign control plane to your VPC, continues with pod addresses and pod identities, and ends at the yearly upgrade of 40 clusters. How Kubernetes itself works is at ENG-15.

**Needs**: [Control Plane](../../../devops-platform/cluster-architecture/control-plane/README.md), [Worker Nodes](../../../devops-platform/cluster-architecture/worker-nodes/README.md), [Virtual Private Cloud (VPC)](../../cloud-networking/virtual-private-cloud/README.md). **Leads to**: [Node Autoscaling (Karpenter, Cluster Autoscaler)](../../../devops-platform/scheduling-scaling/node-autoscaling/README.md), [Workload Identity Federation](../../accounts-access/workload-identity-federation/README.md), [Rightsizing](../../finops/rightsizing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Managed Control Plane -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Managed Control Plane</h3></td>
    <td><code>MC-01</code></td><td>Cross-Account Network Interfaces</td><td>How a control plane in another account reaches your nodes</td></tr>
    <tr><td><code>MC-02</code></td><td>Managed etcd</td><td>Backups, size limits and scaling that you can feel but not see</td></tr>
    <tr><td><code>MC-03</code></td><td>API Priority & Fairness</td><td>How one bad controller uses up the shared control plane</td></tr>
    <!-- Cloud Integration -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cloud Integration</h3></td>
    <td><code>CI-04</code></td><td>Pod IP Exhaustion</td><td>How many addresses 4,200 pods reserve, and how prefixes help</td></tr>
    <tr><td><code>CI-05</code></td><td>Pod Identity (IRSA, Workload Identity)</td><td>How a service account token becomes cloud credentials</td></tr>
    <tr><td><code>CI-06</code></td><td>Load Balancer Controllers</td><td>Which controller creates them, and which ones stay behind after a delete</td></tr>
    <tr><td><code>CI-07</code></td><td>Zonal Volumes</td><td>Why a pod can't start again two buildings away</td></tr>
    <!-- Cluster Upgrades -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cluster Upgrades</h3></td>
    <td><code>CU-08</code></td><td>Version Skew</td><td>What an upgrade does in order, and the version skew it allows</td></tr>
    <tr><td><code>CU-09</code></td><td>Removed Kubernetes APIs</td><td>How to find the manifest that breaks before the cluster does</td></tr>
    <tr><td><code>CU-10</code></td><td>Cluster Count & Blast Radius</td><td>Blast radius against fixed fees and upgrade hours</td></tr>
    <!-- Cluster Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Cluster Cost</h3></td>
    <td><code>CC-11</code></td><td>Node Utilization</td><td>Why nodes at 25 % CPU are the normal case</td></tr>
    <tr><td><code>CC-12</code></td><td>Autopilot & Pod-Based Billing</td><td>What you give up when the provider bills pods instead of nodes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>EKS, GKE & AKS Compared</td><td>Versions, fees, limits and identity side by side</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Pod address**: A real address of the VPC, and therefore scarce
- [L1] **Node**: A VM with a kubelet version of its own
- [L2] **Endpoint**: The door to API servers in an account you never see
- [L3] **Control plane**: Replicated etcd that someone else backs up
- [L4] **Version**: About 14 months of support, then a surcharge or a forced upgrade
- [L5] **Cluster fleet**: 40 clusters at different ages

## Reference cluster
mar-prod-1, 180 nodes of 16 vCPU, 4,200 pods, 3 zones, upgraded 3 times per year

## Running example
One pod of the seatmap service that gets an address, a role and a node that is about to be replaced
