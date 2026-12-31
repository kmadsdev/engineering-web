<!-- AD-08.104 | plan | S -->
# Gang Scheduling
`AD-08.104` [Distributed Systems](../../README.md) › Cluster Management › Cluster Scheduling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A training job needs 64 machines and gets 63. Those 63 sit idle and hold what another job is waiting for, and neither ever starts. The page resolves that deadlock, fills the gaps with small jobs, and prices an hour of 512 waiting GPUs.

**Needs**: [Task Placement & Bin Packing](../task-placement-bin-packing/README.md). **Leads to**: [Distributed Training (FSDP, Tensor Parallelism)](../../../machine-learning/pretraining/distributed-training/README.md), [Collective Communication (All-Reduce, NCCL)](../../../machine-learning/framework-internals/collective-communication/README.md), [Deadlock](../../../low-level-design/concurrency-challenges/deadlock/README.md), [Scheduler Plugins](../../../devops-platform/kubernetes-internals/scheduler-plugins/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Co-Scheduling -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Co-Scheduling</h3></td>
    <td><code>CS-01</code></td><td>Partial Allocation</td><td>Why a partial start does no work at all</td></tr>
    <tr><td><code>CS-02</code></td><td>Allocation Deadlock</td><td>The deadlock, and the atomic grant that prevents it</td></tr>
    <tr><td><code>CS-03</code></td><td>Resource Reservation</td><td>Hours of idle reservation, computed</td></tr>
    <tr><td><code>CS-04</code></td><td>Backfill Scheduling</td><td>Backfill, and the run time that users guess wrong</td></tr>
    <tr><td><code>CS-05</code></td><td>Topology-Aware Placement</td><td>Placement by switch, and its effect on each step</td></tr>
    <tr><td><code>CS-06</code></td><td>Worker Failure</td><td>Restart all, use a spare or shrink the gang</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Gang Schedulers</td><td>Slurm, Volcano, Kueue and Borg, with their unit</td></tr>
    <tr><td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Step**: 2 s of work that waits for the slowest worker
- [L1] **Gang**: 64 workers that are useless alone
- [L2] **Deadlock**: Two halves that wait for each other
- [L3] **Queue**: A reservation with small jobs in the gaps
- [L4] **Fleet**: GPUs that cost the same when idle

## Reference job
512 GPUs on 64 machines of 8, all-reduce after each step of 2 s, cluster of 128 machines

## Running example
Jobs A and B both need 80 machines of 128 and each holds 64
