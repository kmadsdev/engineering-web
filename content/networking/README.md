# Networking
`NW-11` [Engineering Archive](../README.md)

The subjects of Networking. `plan` pages have the structure, `base` pages the facts with their sources. `deep` pages are learning paths that start from zero: a scene from real life, how it works, the deep dive, and something to build.

## Start here
The pages that most others stand on, in the order to read them: [TCP/IP Model](network-models/tcp-ip-model/README.md) → [Packet Encapsulation](network-models/packet-encapsulation/README.md) → [Sockets & Ports](tcp/sockets-ports/README.md) → [Bandwidth, Latency, Jitter & Packet Loss](network-models/bandwidth-latency-jitter-packet-loss/README.md) → [IPv4 & IPv6](ip-addressing/ipv4-ipv6/README.md) → [Three-Way Handshake](tcp/three-way-handshake/README.md) → [Retransmission](tcp/retransmission/README.md) → [HTTP/1.1](http-versions/http-1-1/README.md) → [UDP](udp-quic/udp/README.md).

```mermaid
flowchart TD
    nNW_11_02(["✓ TCP/IP Model"])
    nNW_11_03(["✓ Packet Encapsulation"])
    nNW_11_42(["✓ Sockets #amp; Ports"])
    nNW_11_04(["✓ Bandwidth, Latency, Jitter #amp; Packet Loss"])
    nNW_11_12(["✓ IPv4 #amp; IPv6"])
    nNW_11_35(["✓ Three-Way Handshake"])
    nNW_11_38(["✓ Retransmission"])
    nNW_11_51(["✓ HTTP/1.1"])
    nNW_11_43(["✓ UDP"])
    nNW_11_02 --> nNW_11_03
    nNW_11_02 --> nNW_11_42
    nNW_11_03 --> nNW_11_04
    nNW_11_02 --> nNW_11_12
    nNW_11_03 --> nNW_11_12
    nNW_11_03 --> nNW_11_35
    nNW_11_12 --> nNW_11_35
    nNW_11_35 --> nNW_11_38
    nNW_11_35 --> nNW_11_51
    nNW_11_42 --> nNW_11_51
    nNW_11_42 --> nNW_11_43
```
*Figure 1: The start pages. An arrow goes from what a page needs to the pages that build on it. A check mark and a rounded box mean a finished learning path.*

## Subjects
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Subject</th>
    <th>What it answers</th>
    <th>Depth</th>
</tr></thead><tbody>
    <!-- Network Models -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Network Models</h3>
    <h8>Network Foundations</h8></td>
    <td nowrap><code>NW-11.01</code></td><td><a href="network-models/osi-model/README.md">OSI Model</a></td><td>Which part of a real packet belongs to which of the seven layers, and where the model stops being true</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.02</code></td><td><a href="network-models/tcp-ip-model/README.md">TCP/IP Model</a></td><td>Why the internet puts reliability in the end hosts and leaves the middle with one simple packet</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.03</code></td><td><a href="network-models/packet-encapsulation/README.md">Packet Encapsulation</a></td><td>How one byte of data becomes 91 bytes on the wire, and who adds and removes each header</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.04</code></td><td><a href="network-models/bandwidth-latency-jitter-packet-loss/README.md">Bandwidth, Latency, Jitter & Packet Loss</a></td><td>Which of the four numbers limits a transfer, and why more bandwidth often changes nothing</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.05</code></td><td><a href="network-models/mtu-fragmentation/README.md">MTU & Fragmentation</a></td><td>What happens to a packet that is one byte too large, and why the sender often never hears about it</td><td>plan</td></tr>
    <!-- Local Networks -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Local Networks</h3>
    <h8>Network Foundations</h8></td>
    <td nowrap><code>NW-11.06</code></td><td><a href="local-networks/ethernet-mac-addresses/README.md">Ethernet & MAC Addresses</a></td><td>How a frame finds one card on a shared network, from the first preamble bit to the CRC</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.07</code></td><td><a href="local-networks/arp/README.md">ARP</a></td><td>How an IP address becomes a MAC address, and why anyone on the network can lie about it</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.08</code></td><td><a href="local-networks/switches-vlans/README.md">Switches & VLANs</a></td><td>How a box with no configuration learns where everyone is, and how one tag makes it many boxes</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.09</code></td><td><a href="local-networks/wi-fi/README.md">Wi-Fi</a></td><td>How dozens of radios share one channel without a conductor, and why 1200 Mbit/s feels like 300</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.10</code></td><td><a href="local-networks/dhcp/README.md">DHCP</a></td><td>How a machine without an address asks for one, and what happens when the server is gone</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.11</code></td><td><a href="local-networks/spanning-tree-protocol/README.md">Spanning Tree Protocol</a></td><td>How switches agree which cables to leave dark, and why that took a hospital offline for days</td><td>plan</td></tr>
    <!-- IP Addressing -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>IP Addressing</h3>
    <h8>Network Foundations</h8></td>
    <td nowrap><code>NW-11.12</code></td><td><a href="ip-addressing/ipv4-ipv6/README.md">IPv4 & IPv6</a></td><td>What every router reads in a packet, why 32 bits ran out, and why 128 took 25 years to spread</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.13</code></td><td><a href="ip-addressing/subnetting-cidr/README.md">Subnetting & CIDR</a></td><td>How one AND instruction decides local or remote, and how a slash number divides the internet</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.14</code></td><td><a href="ip-addressing/private-addresses-nat/README.md">Private Addresses & NAT</a></td><td>How thousands of machines share one address, and what the table in the middle breaks</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.15</code></td><td><a href="ip-addressing/unicast-multicast-anycast/README.md">Unicast, Multicast & Anycast</a></td><td>What changes when an address means one machine, a group, or the nearest of many</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.16</code></td><td><a href="ip-addressing/icmp/README.md">ICMP</a></td><td>How the network reports that a packet died, and why blocking those reports breaks TCP</td><td>plan</td></tr>
    <!-- Routing -->
    <tr><td rowspan="9" align="left" valign="middle">
    <h3>Routing</h3>
    <h8>Network Foundations</h8></td>
    <td nowrap><code>NW-11.17</code></td><td><a href="routing/routing-tables/README.md">Routing Tables</a></td><td>How a machine picks one next hop out of a million prefixes, in nanoseconds</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.18</code></td><td><a href="routing/bgp-autonomous-systems/README.md">BGP & Autonomous Systems</a></td><td>How over 75,000 networks that don't trust each other agree on a path to every address</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.19</code></td><td><a href="routing/interior-routing/README.md">Interior Routing (OSPF)</a></td><td>How every router in one company builds the same map, and repairs it in under a second</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.20</code></td><td><a href="routing/peering-transit/README.md">Peering & Transit</a></td><td>Who pays whom when a packet crosses the border between two networks</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.21</code></td><td><a href="routing/equal-cost-multipath/README.md">Equal-Cost Multipath (ECMP)</a></td><td>How a router spreads flows over equal links with one hash, and why two big flows still collide</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.22</code></td><td><a href="routing/software-defined-overlay-networks/README.md">Software-Defined & Overlay Networks (VXLAN)</a></td><td>How a cloud gives every customer a private 10.0.0.0/8 on the same cables</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.23</code></td><td><a href="routing/wide-area-links/README.md">Wide-Area Links (MPLS, SD-WAN)</a></td><td>How companies and carriers steer traffic across a continent, by label or by tunnel</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.24</code></td><td><a href="routing/quality-of-service/README.md">Quality of Service (QoS)</a></td><td>Who waits when a link is full, and how a router decides which packet to delay or kill</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.25</code></td><td><a href="routing/spine-leaf-topology/README.md">Spine-Leaf Topology</a></td><td>How cheap identical switches give any two of 100,000 servers the same bandwidth</td><td>plan</td></tr>
    <!-- Network Hardware -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Network Hardware</h3>
    <h8>Network Foundations</h8></td>
    <td nowrap><code>NW-11.26</code></td><td><a href="network-hardware/switching-chips-forwarding-tables/README.md">Switching Chips & Forwarding Tables</a></td><td>How one chip decides about billions of packets per second, one per pipeline and clock cycle</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.27</code></td><td><a href="network-hardware/programmable-data-planes/README.md">Programmable Data Planes (P4)</a></td><td>What a program for packets looks like when every line must finish in one clock cycle</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.28</code></td><td><a href="network-hardware/network-automation/README.md">Network Automation (NETCONF, gNMI)</a></td><td>How 10,000 routers get the right configuration without anyone typing on them</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.29</code></td><td><a href="network-hardware/optical-links-transceivers/README.md">Optical Links & Transceivers</a></td><td>How light carries 400 Gbit/s through a strand of glass, and when it no longer arrives</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.30</code></td><td><a href="network-hardware/gateway-redundancy/README.md">Gateway Redundancy (VRRP, HSRP)</a></td><td>How two routers share one address so that a dead gateway costs seconds, not an evening</td><td>plan</td></tr>
    <!-- Cellular Networks -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cellular Networks</h3>
    <h8>Network Foundations</h8></td>
    <td nowrap><code>NW-11.31</code></td><td><a href="cellular-networks/cellular-generations/README.md">Cellular Generations (4G, 5G)</a></td><td>What really changed from 1G to 5G, in hertz, milliseconds and bits per second</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.32</code></td><td><a href="cellular-networks/spectrum-modulation/README.md">Spectrum & Modulation (CDMA, OFDMA)</a></td><td>How bits ride on a radio wave, and how a thousand phones use the same air at once</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.33</code></td><td><a href="cellular-networks/radio-access-core-networks/README.md">Radio Access & Core Networks</a></td><td>What stands between a phone's antenna and the internet, and which part can silence a country</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.34</code></td><td><a href="cellular-networks/cell-handover/README.md">Cell Handover</a></td><td>How a call survives a change of mast at 120 km/h</td><td>plan</td></tr>
    <!-- TCP -->
    <tr><td rowspan="8" align="left" valign="middle">
    <h3>TCP</h3>
    <h8>Transport</h8></td>
    <td nowrap><code>NW-11.35</code></td><td><a href="tcp/three-way-handshake/README.md">Three-Way Handshake</a></td><td>What two machines must agree on before the first byte, and what a flood of half-agreements does</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.36</code></td><td><a href="tcp/flow-control/README.md">Flow Control</a></td><td>How a slow receiver stops a fast sender, and why a small buffer wastes a long link</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.37</code></td><td><a href="tcp/congestion-control/README.md">Congestion Control (CUBIC, BBR)</a></td><td>How millions of senders share links they can't see, using nothing but the timing of their own packets</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.38</code></td><td><a href="tcp/retransmission/README.md">Retransmission</a></td><td>How a sender decides that a packet is lost and not just late, without being told</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.39</code></td><td><a href="tcp/connection-states-time-wait/README.md">Connection States & TIME_WAIT</a></td><td>Why a closed connection stays in memory for a minute, and why CLOSE_WAIT is always your bug</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.40</code></td><td><a href="tcp/head-of-line-blocking/README.md">Head-of-Line Blocking</a></td><td>Why one lost packet stops six streams that had nothing to do with it</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.41</code></td><td><a href="tcp/nagles-algorithm-delayed-acks/README.md">Nagle's Algorithm & Delayed ACKs</a></td><td>How two good ideas from the 1980s add 40 ms to a request when they meet</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.42</code></td><td><a href="tcp/sockets-ports/README.md">Sockets & Ports</a></td><td>How the kernel finds the right process for a packet, and how many connections one machine can hold</td><td>deep</td></tr>
    <!-- UDP & QUIC -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>UDP & QUIC</h3>
    <h8>Transport</h8></td>
    <td nowrap><code>NW-11.43</code></td><td><a href="udp-quic/udp/README.md">UDP</a></td><td>What you get for 8 bytes of header, and what you then have to build yourself</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.44</code></td><td><a href="udp-quic/quic/README.md">QUIC</a></td><td>How a new transport was built on top of UDP so that nobody in the middle could freeze it</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.45</code></td><td><a href="udp-quic/connection-migration/README.md">Connection Migration</a></td><td>How a download survives when the phone leaves Wi-Fi and its address changes in the middle</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.46</code></td><td><a href="udp-quic/nat-traversal/README.md">NAT Traversal (STUN, TURN, ICE)</a></td><td>How two laptops behind two routers reach each other although neither can be called</td><td>plan</td></tr>
    <!-- DNS -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>DNS</h3>
    <h8>Network Protocols</h8></td>
    <td nowrap><code>NW-11.47</code></td><td><a href="dns/dns-resolution/README.md">DNS Resolution</a></td><td>How a name becomes an address through four strangers, usually in less than a millisecond</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.48</code></td><td><a href="dns/dns-record-types/README.md">DNS Record Types</a></td><td>What a name can say besides an address, and which record breaks which others</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.49</code></td><td><a href="dns/dns-ttl-propagation/README.md">DNS TTL & Propagation</a></td><td>Why nothing propagates in DNS, and how to move a service without losing a user</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.50</code></td><td><a href="dns/dnssec-encrypted-dns/README.md">DNSSEC & Encrypted DNS</a></td><td>How an answer proves it's real, how a question stays private, and why these are two problems</td><td>plan</td></tr>
    <!-- HTTP Versions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>HTTP Versions</h3>
    <h8>Network Protocols</h8></td>
    <td nowrap><code>NW-11.51</code></td><td><a href="http-versions/http-1-1/README.md">HTTP/1.1</a></td><td>Where one message ends and the next begins on a wire that carries only text</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.52</code></td><td><a href="http-versions/http-2/README.md">HTTP/2</a></td><td>How a hundred requests share one connection, and which new problems that made possible</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.53</code></td><td><a href="http-versions/http-3/README.md">HTTP/3</a></td><td>What is left of HTTP/2 when the transport already has streams, and who gets faster by it</td><td>plan</td></tr>
    <!-- Other Protocols -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Other Protocols</h3>
    <h8>Network Protocols</h8></td>
    <td nowrap><code>NW-11.54</code></td><td><a href="other-protocols/webrtc/README.md">WebRTC</a></td><td>How two browsers send voice in under 150 ms over a network that loses and delays packets</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.55</code></td><td><a href="other-protocols/adaptive-streaming/README.md">Adaptive Streaming (HLS, DASH)</a></td><td>How a player chooses the quality of the next few seconds without knowing the future</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.56</code></td><td><a href="other-protocols/ssh/README.md">SSH</a></td><td>How a shell on another machine stays secret, and how one key opens a thousand servers</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.57</code></td><td><a href="other-protocols/email/README.md">Email (SMTP, IMAP, SPF, DKIM, DMARC)</a></td><td>How a message crosses servers that trust nobody, and what decides between inbox and spam</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.58</code></td><td><a href="other-protocols/vpns/README.md">VPNs (IPsec, WireGuard)</a></td><td>How a packet crosses a hostile network inside another packet, and what that costs in bytes and time</td><td>plan</td></tr>
    <!-- Load Balancing -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Load Balancing</h3>
    <h8>Traffic Delivery</h8></td>
    <td nowrap><code>NW-11.59</code></td><td><a href="load-balancing/layer-4-vs-layer-7-balancing/README.md">Layer 4 vs Layer 7 Balancing</a></td><td>What a balancer can do when it reads only ports, and what it pays to read the request</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.60</code></td><td><a href="load-balancing/balancing-algorithms/README.md">Balancing Algorithms</a></td><td>Why looking at two random servers is almost as good as looking at all of them</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.61</code></td><td><a href="load-balancing/load-balancer-health-checks/README.md">Load Balancer Health Checks</a></td><td>How a balancer decides that a server is dead, and how that decision can kill the living</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.62</code></td><td><a href="load-balancing/sticky-sessions/README.md">Sticky Sessions</a></td><td>What it costs to send a user back to the same server every time</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.63</code></td><td><a href="load-balancing/global-load-balancing/README.md">Global Load Balancing (GeoDNS, Anycast)</a></td><td>How a user in Lima ends up in the right city before the first packet reaches you</td><td>plan</td></tr>
    <!-- Proxies & CDNs -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Proxies & CDNs</h3>
    <h8>Traffic Delivery</h8></td>
    <td nowrap><code>NW-11.64</code></td><td><a href="proxies-cdns/forward-vs-reverse-proxy/README.md">Forward vs Reverse Proxy</a></td><td>Whom the machine in the middle works for, and what it may see and change</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.65</code></td><td><a href="proxies-cdns/proxy-servers/README.md">Proxy Servers (NGINX, Envoy, HAProxy)</a></td><td>What a proxy does between the last byte of a request and the first byte of the answer</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.66</code></td><td><a href="proxies-cdns/content-delivery-networks/README.md">Content Delivery Networks (CDNs)</a></td><td>How a photo in Frankfurt reaches São Paulo in 10 ms, and who pays for the copy</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.67</code></td><td><a href="proxies-cdns/edge-cache-keys-purging/README.md">Edge Cache Keys & Purging</a></td><td>Which bytes of a request decide that two users get the same copy, and how to take it back</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.68</code></td><td><a href="proxies-cdns/origin-shielding/README.md">Origin Shielding</a></td><td>How 100 cities ask the origin once instead of 100 times</td><td>plan</td></tr>
    <!-- High-Performance Servers -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>High-Performance Servers</h3>
    <h8>Traffic Delivery</h8></td>
    <td nowrap><code>NW-11.69</code></td><td><a href="high-performance-servers/event-driven-servers/README.md">Event-Driven Servers (the C10k Problem)</a></td><td>How one thread serves ten thousand clients that are mostly silent</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.70</code></td><td><a href="high-performance-servers/kernel-bypass/README.md">Kernel Bypass (DPDK, XDP)</a></td><td>What is left of a packet's cost when the kernel is skipped, and what you must rebuild</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.71</code></td><td><a href="high-performance-servers/tls-termination-session-resumption/README.md">TLS Termination & Session Resumption</a></td><td>Where encryption ends, how the second visit saves a round trip, and who holds the keys</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.72</code></td><td><a href="high-performance-servers/worker-processes-accept-queues/README.md">Worker Processes & Accept Queues</a></td><td>Where a finished connection waits until a program takes it, and why some never get out</td><td>plan</td></tr>
    <!-- Service Proxies -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Service Proxies</h3>
    <h8>Traffic Delivery</h8></td>
    <td nowrap><code>NW-11.73</code></td><td><a href="service-proxies/dynamic-proxy-configuration/README.md">Dynamic Proxy Configuration (xDS)</a></td><td>How 5000 proxies learn about a new server within a second and never see half a change</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.74</code></td><td><a href="service-proxies/outlier-ejection/README.md">Outlier Ejection</a></td><td>How a proxy throws out one bad server by watching real answers, and when it must stop</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.75</code></td><td><a href="service-proxies/north-south-vs-east-west-traffic/README.md">North-South vs East-West Traffic</a></td><td>Why one click from a user becomes fifty calls inside the building</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.76</code></td><td><a href="service-proxies/proxy-filter-chains/README.md">Proxy Filter Chains</a></td><td>How a proxy grows features without a new proxy, and what each one adds to every request</td><td>plan</td></tr>
    <!-- Edge Networks -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Edge Networks</h3>
    <h8>Traffic Delivery</h8></td>
    <td nowrap><code>NW-11.77</code></td><td><a href="edge-networks/points-of-presence/README.md">Points of Presence</a></td><td>What stands in the building where a global network meets a city, and where to build the next one</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.78</code></td><td><a href="edge-networks/cdn-servers-inside-internet-providers/README.md">CDN Servers Inside Internet Providers</a></td><td>Why a provider lets Netflix and Google put servers in its own racks, for free</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.79</code></td><td><a href="edge-networks/route-hijacks-rpki/README.md">Route Hijacks & RPKI</a></td><td>How someone else can announce your addresses, and which part of that a signature stops</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.80</code></td><td><a href="edge-networks/edge-to-origin-routing/README.md">Edge-to-Origin Routing</a></td><td>How a request that no cache can answer gets home, and why a detour can be faster</td><td>plan</td></tr>
    <!-- Network Troubleshooting -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Network Troubleshooting</h3>
    <h8>Traffic Delivery</h8></td>
    <td nowrap><code>NW-11.81</code></td><td><a href="network-troubleshooting/ping-traceroute/README.md">Ping & Traceroute</a></td><td>What two old tools really measure, and why a bad-looking hop is usually innocent</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.82</code></td><td><a href="network-troubleshooting/packet-captures/README.md">Packet Captures (tcpdump, Wireshark)</a></td><td>How to find the guilty side of a slow request in the packets, and where the capture itself lies</td><td>deep</td></tr>
    <tr><td nowrap><code>NW-11.83</code></td><td><a href="network-troubleshooting/dns-lookups/README.md">DNS Lookups (dig)</a></td><td>How to find out which of five machines gives the wrong answer to a name</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.84</code></td><td><a href="network-troubleshooting/connection-tables/README.md">Connection Tables (ss, netstat)</a></td><td>What the kernel knows about every connection, and which of its numbers names the slow side</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.85</code></td><td><a href="network-troubleshooting/request-timing/README.md">Request Timing (curl)</a></td><td>How eight timestamps split a slow request into name, distance, encryption, server and size</td><td>plan</td></tr>
    <tr><td nowrap><code>NW-11.86</code></td><td><a href="network-troubleshooting/flow-logs/README.md">Flow Logs</a></td><td>What a network remembers about a conversation when it can't keep the packets</td><td>plan</td></tr>
</tbody></table>
