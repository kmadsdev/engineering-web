<!-- NW-13.41 | plan | M -->
# Isolates vs Containers at the Edge
`NW-13.41` [Cloud](../../README.md) › Inside a Cloud › Cloud Internals

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An isolate is a heap and a stack inside a process that already runs, so starting one costs milliseconds and a few megabytes. The page starts at a pointer that can't name memory outside its heap, compares memory, start and switch with containers and microVMs, and ends at what a provider must do about Spectre when strangers live in one address space.

**Needs**: [JavaScript Engines (V8, JavaScriptCore)](../../../languages-compilers/language-runtimes/javascript-engines/README.md), [MicroVMs](../../../operating-systems-virtualization/machine-virtualization/microvms/README.md), [Linux Namespaces](../../../operating-systems-virtualization/kernel-isolation/linux-namespaces/README.md). **Leads to**: [Edge Functions (Cloudflare Workers, Lambda@Edge)](../../compute/edge-functions/README.md), [Sandboxing (gVisor, Firecracker)](../../../security/hardening/sandboxing/README.md), [Cloudflare](../../providers/cloudflare/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tenant Density -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tenant Density</h3></td>
    <td><code>TD-01</code></td><td>Memory per Tenant</td><td>How many tenants fit as isolates, containers and microVMs</td></tr>
    <tr><td><code>TD-02</code></td><td>Isolate Prewarming on TLS SNI</td><td>How the server name in the first packet hides a 5 ms start</td></tr>
    <tr><td><code>TD-03</code></td><td>Context Switch Avoidance</td><td>What stays in caches and TLB when two customers share a process</td></tr>
    <!-- Isolation Layers -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Isolation Layers</h3></td>
    <td><code>IL-04</code></td><td>V8 Sandbox & Pointer Compression</td><td>How compressed pointers keep a corrupted object inside its own region</td></tr>
    <tr><td><code>IL-05</code></td><td>JIT Compiler Exploits</td><td>What an attacker reaches after breaking out of JavaScript</td></tr>
    <tr><td><code>IL-06</code></td><td>Defense Layers (Seccomp, Memory Protection Keys)</td><td>Seccomp, namespaces, process groups and memory keys behind the first</td></tr>
    <tr><td><code>IL-07</code></td><td>Spectre & Frozen Timers</td><td>Why the clock doesn't advance during computation</td></tr>
    <tr><td><code>IL-08</code></td><td>Dynamic Process Isolation</td><td>How performance counters choose who gets an own process</td></tr>
    <!-- Isolate Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Isolate Limits</h3></td>
    <td><code>IS-09</code></td><td>Native Code via WebAssembly</td><td>WebAssembly as the way in, and its cost</td></tr>
    <tr><td><code>IS-10</code></td><td>CPU Time Limits</td><td>How CPU limits are enforced without a scheduler in the kernel</td></tr>
    <tr><td><code>IS-11</code></td><td>Isolate Memory Limit</td><td>Which programs don't fit into 128 MB without a disk, however short they are</td></tr>
    <!-- Containers at the Edge -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Containers at the Edge</h3></td>
    <td><code>CA-12</code></td><td>Isolates & Containers Combined</td><td>Why edge providers added containers for the programs that isolates refuse</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Code Lab</td><td>Starting 1,000 V8 contexts and 100 processes, time and memory</td></tr>
    <tr><td><code>RF-14</code></td><td>Isolation Table</td><td>Boundary, attack surface, start, memory and density of five designs</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Pointer**: An offset inside a cage of a few gigabytes
- [L1] **Heap**: A few megabytes per customer
- [L2] **Isolate**: Own objects, no shared JavaScript state
- [L3] **Process**: Thousands of isolates and one set of page tables
- [L4] **Server**: Many processes, sorted by how much they are trusted
- [L5] **City**: Memory too small for everyone, so who stays warm matters

## Reference edge server
EDGE-1, 128 threads, 512 GB, 10,000 customers per day, 2 % of them active in any second

## Running example
A Worker that runs for the first time in Lisbon while its TLS handshake is still going on
