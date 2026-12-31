<!-- NW-11.29 | plan | M -->
# Optical Links & Transceivers
`NW-11.29` [Networking](../../README.md) › Network Foundations › Network Hardware

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A laser is made brighter and darker 53 billion times per second, and a diode far away has to tell four levels apart. The page follows one symbol from the module to the photodiode, and ends with cables across oceans and links that rot slowly.

**Needs**: [Ethernet & MAC Addresses](../../local-networks/ethernet-mac-addresses/README.md). **Leads to**: [Switching Chips & Forwarding Tables](../switching-chips-forwarding-tables/README.md), [Spine-Leaf Topology](../../routing/spine-leaf-topology/README.md), [GPU Interconnects (NVLink, InfiniBand)](../../../hardware-silicon/buses-interconnects/gpu-interconnects/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Optical Signaling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Optical Signaling</h3></td>
    <td><code>OS-01</code></td><td>PAM4 Modulation</td><td>PAM4, its Gray code, and the noise margin it gives away</td></tr>
    <tr><td><code>OS-02</code></td><td>Lasers & Modulators</td><td>Switching the laser itself or a shutter in front of it</td></tr>
    <tr><td><code>OS-03</code></td><td>Fiber Loss & Dispersion</td><td>Loss per km, dispersion, and why both colors are used</td></tr>
    <tr><td><code>OS-04</code></td><td>Photodetection</td><td>How a few microwatts become a clean number</td></tr>
    <!-- Link Design -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Link Design</h3></td>
    <td><code>LD-05</code></td><td>Power Budget</td><td>Launch power minus fiber, connectors and margin, worked for 500 m and 10 km</td></tr>
    <tr><td><code>LD-06</code></td><td>Forward Error Correction</td><td>A line at 2 × 10⁻⁴ that users see as perfect</td></tr>
    <tr><td><code>LD-07</code></td><td>Single-Mode vs Multimode Fiber</td><td>Price of the module against price of the glass</td></tr>
    <!-- Long-Distance Optics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Long-Distance Optics</h3></td>
    <td><code>LO-08</code></td><td>Wavelength-Division Multiplexing</td><td>Wavelength grids, amplifiers and terabits per fiber</td></tr>
    <tr><td><code>LO-09</code></td><td>Coherent Optics</td><td>Reading phase and polarization, and 400 Gbit/s over 100 km in one plug</td></tr>
    <tr><td><code>LO-10</code></td><td>Submarine Cables</td><td>Fiber pairs, repeaters, shore power, and a ship that repairs it</td></tr>
    <!-- Data Center Optics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Data Center Optics</h3></td>
    <td><code>DC-11</code></td><td>Copper, Active Cables & Optics</td><td>Reach, watts and price for 3 m, 30 m and 500 m</td></tr>
    <tr><td><code>DC-12</code></td><td>Transceiver Form Factors</td><td>From SFP to OSFP, with lanes and heat</td></tr>
    <tr><td><code>DC-13</code></td><td>Optical Link Degradation</td><td>Dust, bent fiber and slow lasers, found in the module's own readings</td></tr>
    <tr><td><code>DC-14</code></td><td>Link Failure Rates</td><td>Failures per day for 100,000 modules, and the 43 s that cost GitHub a day</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Optics Table</td><td>Names such as SR8, DR4 and LR4 decoded into lanes, color and reach</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>IEEE 802.3, ITU-T G.652 and G.694.1, datasheets and field studies of optics</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Photon**: 1.5 × 10⁻¹⁹ J at 1310 nm, thousands of them per symbol
- [L1] **Symbol**: One of 4 brightness levels, 19 ps long
- [L2] **Lane**: 53 billion symbols per second on one fiber
- [L3] **Module**: Lasers, modulator, diode and signal processor in 10 to 15 W
- [L4] **Span**: 80 km of glass between two amplifiers
- [L5] **System**: About 100 colors on one fiber
- [L6] **Ocean**: Repeaters on the sea floor, fed with kilovolts from shore
- [L7] **Data center**: Hundreds of thousands of modules, of which some fail every day

## Reference link
400GBASE-DR4, 4 fibers per direction, 100 Gbit/s each, 1310 nm, 500 m, next to a 10,000 km sea cable

## Running example
The bits 11 become the third of four light levels and cross a data hall in 2.4 µs
