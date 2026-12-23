<!-- NW-13.42 | plan | M -->
# Custom Cloud Processors (Graviton, Axion, Cobalt)
`NW-13.42` [Cloud](../../README.md) › Inside a Cloud › Cloud Internals

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A provider that knows its workloads and buys its own wafers can leave out what it doesn't sell. The page starts at one atomic instruction that made old binaries slow on many cores, moves a service from x86 to Arm step by step, and ends at the margin between a licensed core on a 5 nm wafer and a processor bought from a vendor.

**Needs**: [x86 & ARM](../../../hardware-silicon/instruction-sets/x86-arm/README.md), [Virtual Machines (EC2, Compute Engine)](../../compute/virtual-machines/README.md). **Leads to**: [Rightsizing](../../finops/rightsizing/README.md), [Virtualization Offload (Nitro)](../virtualization-offload/README.md), [Power, Performance & Area](../../../hardware-silicon/chip-trade-offs/power-performance-area/README.md), [TPUs & Custom Chips](../../../hardware-silicon/specialized-chips/tpus-custom-chips/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Core & Chip Design -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Core & Chip Design</h3></td>
    <td><code>CC-01</code></td><td>Single-Threaded vCPUs</td><td>What disappears with the second thread, in speed and in side channels</td></tr>
    <tr><td><code>CC-02</code></td><td>Clock Speed vs Memory Channels</td><td>Why cloud chips look slow in a benchmark and good under load</td></tr>
    <tr><td><code>CC-03</code></td><td>Arm Neoverse</td><td>Licensed core, own mesh, own memory and I/O</td></tr>
    <!-- x86-to-Arm Migration -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>x86-to-Arm Migration</h3></td>
    <td><code>XT-04</code></td><td>Large System Extensions (LSE Atomics)</td><td>How one compiler flag changes a contended lock on 64 cores</td></tr>
    <tr><td><code>XT-05</code></td><td>Weak Memory Ordering</td><td>What a weaker memory order uncovers in old C++ and Java</td></tr>
    <tr><td><code>XT-06</code></td><td>Multi-Architecture Images</td><td>How builds, registries and nodes agree on the architecture</td></tr>
    <tr><td><code>XT-07</code></td><td>Intrinsics & Native Dependencies</td><td>Finding the 3 dependencies that don't build</td></tr>
    <tr><td><code>XT-08</code></td><td>Production A/B Benchmark</td><td>Comparing p99 and requests per dollar without fooling yourself</td></tr>
    <!-- Chip Economics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Chip Economics</h3></td>
    <td><code>CE-09</code></td><td>Tape-Out & Qualification</td><td>Masks, first silicon, qualification, and what one respin costs in months</td></tr>
    <tr><td><code>CE-10</code></td><td>Die Cost & Yield</td><td>Estimating dies, yield and design cost against a list price</td></tr>
    <tr><td><code>CE-11</code></td><td>Omitted Features</td><td>Turbo, sockets, threads and legacy that a cloud doesn't need</td></tr>
    <tr><td><code>CE-12</code></td><td>Supplier Negotiation</td><td>What an own chip changes in the price of the others</td></tr>
    <!-- x86 Strongholds -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>x86 Strongholds</h3></td>
    <td><code>XS-13</code></td><td>x86-Only Workloads</td><td>Licenses per core, vector code and software without source</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Graviton, Axion & Cobalt Compared</td><td>Cores, process, memory channels and year of the three families</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Instruction**: One atomic add against a loop of load and store
- [L1] **Core**: One thread per vCPU, wide and at a moderate clock
- [L2] **Chip**: 64 to 192 equal cores on a mesh
- [L3] **Host**: Designed with the provider's own card and board
- [L4] **Service**: Requests per dollar after a rebuild
- [L5] **Provider**: Design cost spread over a million chips

## Reference migration
checkout, 260 instances of REF-VM at peak, from $0.192 on x86 to $0.163 on Arm, Java 21

## Running example
One release of checkout, built for two architectures and compared on real orders for a week
