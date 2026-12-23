<!-- NW-13.13 | plan | M -->
# Managed Containers (ECS, Fargate, Cloud Run)
`NW-13.13` [Cloud](../../README.md) › Cloud Services › Compute

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

You hand over an image and a number, and someone else keeps that number true. The page starts at one image layer pulled into a fresh microVM, shows how a scheduler and an agent agree on what runs, and ends at a company that compares paid idle capacity with the premium for never seeing a host.

**Needs**: [Images & Layers](../../../devops-platform/container-basics/images-layers/README.md), [MicroVMs](../../../operating-systems-virtualization/machine-virtualization/microvms/README.md). **Leads to**: [Managed Kubernetes (EKS, GKE, AKS)](../managed-kubernetes/README.md), [Cold Starts](../cold-starts/README.md), [Autoscaling Groups](../autoscaling-groups/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Task Startup -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Task Startup</h3></td>
    <td><code>TS-01</code></td><td>Image Pull & Lazy Loading</td><td>How layer order and lazy loading decide how fast seatmap can grow</td></tr>
    <tr><td><code>TS-02</code></td><td>Task Network Interfaces</td><td>What the network interface of a task costs in time and in subnet space</td></tr>
    <tr><td><code>TS-03</code></td><td>Execution Role vs Task Role</td><td>Who pulls the image and who reads the database</td></tr>
    <!-- Service Scheduling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Service Scheduling</h3></td>
    <td><code>SS-04</code></td><td>Container Agent Disconnects</td><td>What happens to tasks when a host stops reporting</td></tr>
    <tr><td><code>SS-05</code></td><td>Rolling Task Replacement</td><td>Minimum healthy percent, draining and the stop signal</td></tr>
    <tr><td><code>SS-06</code></td><td>Container Concurrency</td><td>Why Cloud Run sends 80 requests where a function gets one</td></tr>
    <tr><td><code>SS-07</code></td><td>Scale to Zero</td><td>What wakes the service, and who waits for it</td></tr>
    <!-- Serverless vs Own Hosts -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Serverless vs Own Hosts</h3></td>
    <td><code>SV-08</code></td><td>Fargate Premium</td><td>At which bin-packing efficiency your own instances win</td></tr>
    <tr><td><code>SV-09</code></td><td>Request-Based CPU Allocation</td><td>What stops working when the processor is taken away between calls</td></tr>
    <tr><td><code>SV-10</code></td><td>Task Isolation Boundary</td><td>Which boundary separates two customers here</td></tr>
    <!-- Service Choice & Deployment -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Service Choice & Deployment</h3></td>
    <td><code>SC-11</code></td><td>Managed Containers vs Kubernetes</td><td>What seatmap would gain and what the team would have to learn</td></tr>
    <tr><td><code>SC-12</code></td><td>Deployment Circuit Breaker</td><td>Health checks, crash loops and the circuit breaker that ends them</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Price Worksheet</td><td>Fargate, Cloud Run and own hosts for seatmap, with packing as the variable</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Task, service, revision, capacity provider</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Layer**: Compressed bytes that must arrive before main() runs
- [L1] **Task**: One or more containers with one address and one role
- [L2] **Sandbox**: A microVM or a user-space kernel around the task
- [L3] **Scheduler**: Compares the wanted number with the running number
- [L4] **Service**: A stable name in front of changing tasks
- [L5] **Capacity**: Your hosts with holes in them, or theirs at a premium

## Reference service
seatmap, 90 tasks of 1 vCPU and 2 GiB, image of 420 MB, 18,000 requests per second at peak

## Running example
One new version of seatmap, from the pushed image to the last old task that stops
