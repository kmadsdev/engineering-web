<!-- NW-11.32 | plan | M -->
# Spectrum & Modulation (CDMA, OFDMA)
`NW-11.32` [Networking](../../README.md) › Network Foundations › Cellular Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A radio wave has two things you can change, its strength and its phase. The page puts 8 bits into one of them, slices a channel into thousands of tones, and ends with why a government can sell the air by the megahertz.

**Leads to**: [Cellular Generations (4G, 5G)](../cellular-generations/README.md), [Wi-Fi](../../local-networks/wi-fi/README.md), [Radio Access & Core Networks](../radio-access-core-networks/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Modulation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Modulation</h3></td>
    <td><code>MO-01</code></td><td>Amplitude & Phase</td><td>How two numbers make a point, drawn for 4, 16 and 256 positions</td></tr>
    <tr><td><code>MO-02</code></td><td>Quadrature Amplitude Modulation (QAM)</td><td>Gray mapping, transmission, noise, and the nearest neighbor</td></tr>
    <tr><td><code>MO-03</code></td><td>Shannon Limit</td><td>100 MHz at 25 dB, computed, and how close real systems get</td></tr>
    <tr><td><code>MO-04</code></td><td>Decibels & Noise Floor</td><td>+3 is double, +10 is ten times, and noise at -94 dBm in 100 MHz</td></tr>
    <!-- Radio Propagation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Radio Propagation</h3></td>
    <td><code>RP-05</code></td><td>Multipath</td><td>Copies that arrive microseconds late and smear one symbol into the next</td></tr>
    <tr><td><code>RP-06</code></td><td>Path Loss</td><td>What doubling the distance or the frequency costs</td></tr>
    <tr><td><code>RP-07</code></td><td>Fading & Doppler</td><td>A channel that changes completely within half a wavelength</td></tr>
    <!-- Multiple Access -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Multiple Access</h3></td>
    <td><code>MA-08</code></td><td>CDMA</td><td>How CDMA let everyone talk at once, and why power control ran 1500 times per second</td></tr>
    <tr><td><code>MA-09</code></td><td>Orthogonal Subcarriers (OFDM)</td><td>Why sine waves 30 kHz apart don't disturb each other</td></tr>
    <tr><td><code>MA-10</code></td><td>Cyclic Prefix</td><td>2.3 µs of repetition that swallows the echoes</td></tr>
    <tr><td><code>MA-11</code></td><td>OFDMA Resource Grid</td><td>Time by frequency, with phones as colored rectangles</td></tr>
    <!-- Spatial & Adaptive Techniques -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Spatial & Adaptive Techniques</h3></td>
    <td><code>SA-12</code></td><td>MIMO</td><td>Several streams on one frequency, and the matrix that separates them</td></tr>
    <tr><td><code>SA-13</code></td><td>Beamforming</td><td>64 small antennas that point without moving</td></tr>
    <tr><td><code>SA-14</code></td><td>Adaptive Modulation & Coding</td><td>How a phone's report every few ms sets the bit rate</td></tr>
    <!-- Spectrum Regulation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Spectrum Regulation</h3></td>
    <td><code>SR-15</code></td><td>Licenses & Auctions</td><td>Billions for megahertz, and the open bands that anybody may use</td></tr>
    <tr><td><code>SR-16</code></td><td>Power & Exposure Limits</td><td>Watts from the mast against microwatts at the phone</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Formulas</td><td>Shannon, Friis, thermal noise and OFDM symbol time with this channel's numbers</td></tr>
    <tr><td><code>RF-18</code></td><td>Code Lab</td><td>Modulate a byte in 256-QAM, add noise and count errors</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Shannon 1948, 3GPP TS 38.211 and 38.214, and a textbook on wireless</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Wave**: An amplitude and a phase at 3.5 GHz, 8.6 cm long
- [L1] **Point**: One of 256 positions that stands for 8 bits
- [L2] **Tone**: 30 kHz wide, one point every 35.7 µs
- [L3] **Channel**: 3276 tones side by side without touching
- [L4] **Antenna array**: 64 transmitters that add up in one direction
- [L5] **Cell**: A schedule that gives tones to phones every slot
- [L6] **Country**: A frequency table where every hertz has an owner

## Reference channel
100 MHz at 3.5 GHz, 3276 tones of 30 kHz, 256-QAM, a signal 25 dB above the noise

## Running example
The byte 0xB4 becomes one point of 256, travels as a tone, and is read back through noise
