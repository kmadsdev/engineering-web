<!-- NW-11.56 | plan | M -->
# SSH
`NW-11.56` [Networking](../../README.md) › Network Protocols › Other Protocols

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

SSH replaced passwords in clear text with a handshake, an encrypted packet stream and channels inside it. The page reads the first packets, follows one keystroke, and ends with the backdoor of 2024 that almost reached every server.

**Needs**: [Three-Way Handshake](../../tcp/three-way-handshake/README.md), [Key Exchange (Diffie-Hellman)](../../../security/cryptographic-primitives/key-exchange/README.md). **Leads to**: [VPNs (IPsec, WireGuard)](../vpns/README.md), [Zero Trust Network Access (ZTNA)](../../../security/network-security/zero-trust-network-access/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Connection Setup -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Connection Setup</h3></td>
    <td><code>CS-01</code></td><td>Version Exchange & KEXINIT</td><td>Text first, then lists, and how both sides pick one algorithm</td></tr>
    <tr><td><code>CS-02</code></td><td>SSH Key Exchange</td><td>From two public values to six keys, and the hash that names the session</td></tr>
    <tr><td><code>CS-03</code></td><td>Host Key Verification</td><td>known_hosts, first contact, and the warning people ignore</td></tr>
    <tr><td><code>CS-04</code></td><td>User Authentication</td><td>What the client signs, and why the signature can't be reused</td></tr>
    <tr><td><code>CS-05</code></td><td>Login Round Trips</td><td>6 or more round trips on the reference path, counted</td></tr>
    <!-- Transport & Channels -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Transport & Channels</h3></td>
    <td><code>TC-06</code></td><td>Binary Packet Protocol</td><td>Length, padding, payload and tag for the letter l</td></tr>
    <tr><td><code>TC-07</code></td><td>Channels & Windows</td><td>Why a copy at 200 ms is limited by 2 MB of window, computed</td></tr>
    <tr><td><code>TC-08</code></td><td>Port Forwarding</td><td>Local, remote and dynamic tunnels as packets and listeners</td></tr>
    <tr><td><code>TC-09</code></td><td>Keystroke Timing</td><td>What an observer learns from gaps, and the noise added against it</td></tr>
    <!-- Fleet Access -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Fleet Access</h3></td>
    <td><code>FA-10</code></td><td>Jump Hosts & Agent Forwarding</td><td>Why forwarding the agent trusts the middle, and ProxyJump doesn't</td></tr>
    <tr><td><code>FA-11</code></td><td>SSH Certificates</td><td>One authority, expiry in hours, and no authorized_keys to clean</td></tr>
    <tr><td><code>FA-12</code></td><td>Connection Multiplexing</td><td>One connection for a hundred deploy commands</td></tr>
    <!-- Vulnerabilities -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Vulnerabilities</h3></td>
    <td><code>VU-13</code></td><td>Terrapin</td><td>How deleting packets before encryption starts went unnoticed</td></tr>
    <tr><td><code>VU-14</code></td><td>regreSSHion</td><td>A race in a signal handler, fixed in 2006 and back in 2020</td></tr>
    <tr><td><code>VU-15</code></td><td>xz Backdoor</td><td>Half a second of extra login time that saved the internet</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Hardened SSH Configuration</td><td>Algorithms, limits and options with a reason for each</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>RFC 4251 to 4254, OpenSSH documents, CVE-2023-48795, 2024-6387 and 2024-3094</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Keystroke**: 1 byte that becomes a packet of at least 36
- [L1] **Binary packet**: Length, padding, payload and tag
- [L2] **Handshake**: Two lists of algorithms and one shared secret
- [L3] **Channel**: A shell, a file copy or a tunnel, each with a window
- [L4] **Agent**: A program that signs without showing the key
- [L5] **Fleet**: Thousands of hosts and people who come and go
- [L6] **Supply chain**: One compression library under every login

## Reference login
ana@bastion, then app-17 behind it, Ed25519 keys, 200 ms round trip, 1200 servers

## Running example
The command ssh app-17 through the bastion, from TCP connect to the prompt, then the letter l
