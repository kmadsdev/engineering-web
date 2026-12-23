<!-- NW-13.40 | plan | L -->
# Virtualization Offload (Nitro)
`NW-13.40` [Cloud](../../README.md) › Inside a Cloud › Cloud Internals

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Once the network, the disks and the management of a host run on their own computer, the host has almost nothing left to steal from the guest. The page starts at one doorbell write that crosses PCI Express, follows a packet and a disk block through the card, and ends at a provider that can sell bare metal, prove that its staff has no login, and patch a million hosts without a reboot.

**Needs**: [Paravirtualized Devices (virtio)](../../../operating-systems-virtualization/machine-virtualization/paravirtualized-devices/README.md), [Hypervisors](../../../operating-systems-virtualization/machine-virtualization/hypervisors/README.md), [Virtual Machines (EC2, Compute Engine)](../../compute/virtual-machines/README.md). **Leads to**: [Virtual Private Cloud (VPC)](../../cloud-networking/virtual-private-cloud/README.md), [Block Storage (EBS)](../../../data-storage/files-blocks-objects/block-storage/README.md), [Confidential Computing](../../../security/cryptography-in-practice/confidential-computing/README.md), [Kernel Bypass (DPDK, XDP)](../../../networking/high-performance-servers/kernel-bypass/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Hypervisor Overhead -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Hypervisor Overhead</h3></td>
    <td><code>HO-01</code></td><td>Dom0 CPU Overhead</td><td>Which jobs the management VM had, and what they took from guests</td></tr>
    <tr><td><code>HO-02</code></td><td>Dom0 Jitter</td><td>How a neighbor's packets became your late timer</td></tr>
    <tr><td><code>HO-03</code></td><td>Offload Generations (C3 to C5)</td><td>In which order network, storage, management and hypervisor left the CPU</td></tr>
    <!-- Storage Offload -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Storage Offload</h3></td>
    <td><code>SO-04</code></td><td>Doorbell Writes</td><td>How a guest hands over 16 KiB without leaving guest mode</td></tr>
    <tr><td><code>SO-05</code></td><td>NVMe Emulation for Network Disks</td><td>How a card pretends to be a disk</td></tr>
    <tr><td><code>SO-06</code></td><td>Inline Encryption</td><td>Where the key lives, and why the host never sees it</td></tr>
    <tr><td><code>SO-07</code></td><td>IOMMU Isolation</td><td>What stops a card function from reading another guest's memory</td></tr>
    <tr><td><code>SO-08</code></td><td>16 KiB Write Latency Budget</td><td>Every step from the queue to the acknowledgement</td></tr>
    <!-- Network Offload -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Network Offload</h3></td>
    <td><code>NO-09</code></td><td>Hardware Flow Tables</td><td>What the card needs to know for each flow</td></tr>
    <tr><td><code>NO-10</code></td><td>Scalable Reliable Datagram (SRD)</td><td>How a reliable datagram protocol sprays packets around a bad link</td></tr>
    <tr><td><code>NO-11</code></td><td>Elastic Network Adapter Driver (ENA)</td><td>Why the guest sees the same device while cards change</td></tr>
    <!-- Card Resource Sharing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Card Resource Sharing</h3></td>
    <td><code>CR-12</code></td><td>Per-Instance Rate Limiting</td><td>How packets, operations and bytes are limited per instance</td></tr>
    <tr><td><code>CR-13</code></td><td>Card Saturation</td><td>Signs of a full card in guest counters</td></tr>
    <tr><td><code>CR-14</code></td><td>Flow Table Eviction</td><td>Flow tables, eviction and the return to a slow path</td></tr>
    <!-- Bare Metal & Thin Hypervisors -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bare Metal & Thin Hypervisors</h3></td>
    <td><code>BM-15</code></td><td>Bare Metal Instances</td><td>How a customer gets the whole machine and the provider keeps control</td></tr>
    <tr><td><code>BM-16</code></td><td>Nitro Hypervisor</td><td>What is left when it only divides memory and CPU</td></tr>
    <tr><td><code>BM-17</code></td><td>Nitro Enclaves</td><td>How a VM gives memory to a part of itself that has no network</td></tr>
    <!-- Host Trust -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Host Trust</h3></td>
    <td><code>HT-18</code></td><td>Nitro Security Chip</td><td>How firmware is measured and locked before the CPU leaves reset</td></tr>
    <tr><td><code>HT-19</code></td><td>Zero Operator Access</td><td>What replaces an administrator's shell, and what an outside review found</td></tr>
    <tr><td><code>HT-20</code></td><td>Live Patching</td><td>Updating a card or a hypervisor in milliseconds</td></tr>
    <!-- Other Offload Designs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Other Offload Designs</h3></td>
    <td><code>OO-21</code></td><td>FPGA, ASIC & Arm-Based Cards</td><td>Azure's, Google's and Alibaba's answers and what each gave up</td></tr>
    <tr><td><code>OO-22</code></td><td>Enterprise DPUs</td><td>What an enterprise gets from a card without a cloud around it</td></tr>
    <!-- Offload Economics -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Offload Economics</h3></td>
    <td><code>OE-23</code></td><td>Reclaimed Host Capacity</td><td>Dollars of capacity returned, against the price of the cards</td></tr>
    <!-- Reference -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-24</code></td><td>Code Lab</td><td>A ring with doorbells and a rate limiter, with measured batches</td></tr>
    <tr><td><code>RF-25</code></td><td>Offload Table</td><td>Function by function, who does it in each design</td></tr>
    <tr><td><code>RF-26</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-27</code></td><td>Timeline</td><td>2012 to the present, by function moved</td></tr>
    <tr><td><code>RF-28</code></td><td>Sources</td><td>Papers, talks and manuals behind each claim</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Doorbell**: One 4-byte write over PCI Express, without an exit
- [L1] **Queue pair**: Rings in guest memory that the card reads by itself
- [L2] **Card**: An Arm computer with its own memory, network and firmware
- [L3] **Thin hypervisor**: Memory and CPU partitioning, nothing else
- [L4] **Host**: Every core can be sold
- [L5] **Control plane**: Commands that arrive at the card and never at the host
- [L6] **Fleet**: A million cards with software of their own
- [L7] **Trust**: A design in which nobody can log in

## Reference host
HOST-192, 2 sockets, 192 vCPU, 768 GiB, 1 management controller, cards for 100 Gbit/s and network disks

## Running example
One 16 KiB database write, from the guest's NVMe queue through the card to a disk three racks away
