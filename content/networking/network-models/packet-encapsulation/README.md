<!-- NW-11.03 | deep | M -->
# Packet Encapsulation
`NW-11.03` [Networking](../../README.md) › Network Foundations › Network Models · about 61 minutes

Whatever a computer sends is wrapped several times before it reaches the cable, like a note in an envelope in an envelope in a mail bag. Each wrapping is written for somebody else on the way. After this page you can say who reads which wrapping, read a packet byte by byte, compute what the wrapping costs, and explain why a tunnel lets small messages through and swallows large ones.

**Needs**: [TCP/IP Model](../tcp-ip-model/README.md). **Leads to**: [MTU & Fragmentation](../mtu-fragmentation/README.md), [Ethernet & MAC Addresses](../../local-networks/ethernet-mac-addresses/README.md), [Packet Captures (tcpdump, Wireshark)](../../network-troubleshooting/packet-captures/README.md), [Bandwidth, Latency, Jitter & Packet Loss](../bandwidth-latency-jitter-packet-loss/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Nested Mail Envelopes</a></td><td>Why a note of 1 gram travels in 70 grams of paper and cloth</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Courier's Box</a></td><td>Why the short note arrives and the full report doesn't</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Packet</a></td><td>The same envelopes around everything your phone sends</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Wrapping -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Wrapping</h3>
    <h8>Who adds what</h8></td>
    <td nowrap><code>WR-04</code></td><td><a href="#wr-04">Encapsulation & Decapsulation</a></td><td>What segment, packet and frame are, and who reads each header</td></tr>
    <tr><td nowrap><code>WR-05</code></td><td><a href="#wr-05">Next-Protocol Fields</a></td><td>How a receiver knows what's in the next envelope</td></tr>
    <tr><td nowrap><code>WR-06</code></td><td><a href="#wr-06">Packet Captures with tcpdump</a></td><td>What the wrappings look like in the tool that every engineer uses</td></tr>
    <!-- Cost -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost</h3>
    <h8>What wrapping costs</h8></td>
    <td nowrap><code>CO-07</code></td><td><a href="#co-07">Goodput & Efficiency</a></td><td>94.1 % for full packets, 1.1 % for a single byte</td></tr>
    <tr><td nowrap><code>CO-08</code></td><td><a href="#co-08">Small-Packet Rates</a></td><td>Why 10 Gbit/s can mean 14.88 million packets a second, or 0.81</td></tr>
    <tr><td nowrap><code>CO-09</code></td><td><a href="#co-09">Tunnel Overhead & MTU</a></td><td>Which tunnel adds how much, and how to set the limit so that downloads don't hang</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- The Packet's Way -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Packet's Way</h3>
    <h8>From write to read</h8></td>
    <td nowrap><code>PA-10</code></td><td><a href="#pa-10">Packet Walkthrough</a></td><td>Who adds, changes and removes which bytes, and when</td></tr>
    <tr><td nowrap><code>PA-11</code></td><td><a href="#pa-11">Header Byte Offsets</a></td><td>Where every field of Ethernet, IPv4 and TCP sits in one hex dump</td></tr>
    <tr><td nowrap><code>PA-12</code></td><td><a href="#pa-12">Network Byte Order</a></td><td>Why port 80 is 00 50, and what a forgotten htons connects to</td></tr>
    <tr><td nowrap><code>PA-13</code></td><td><a href="#pa-13">Internet Checksum</a></td><td>How f2e6 is computed, and which damage each of the three checks misses</td></tr>
    <!-- Kernel & Router -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Kernel & Router</h3></td>
    <td nowrap><code>KE-14</code></td><td><a href="#ke-14">Socket Buffer Headroom</a></td><td>How the kernel prepends three headers without moving the data</td></tr>
    <tr><td nowrap><code>KE-15</code></td><td><a href="#ke-15">Segmentation & Receive Offload</a></td><td>Why tcpdump shows 64 KB packets that never existed on the cable</td></tr>
    <tr><td nowrap><code>KE-16</code></td><td><a href="#ke-16">Router Header Rewriting</a></td><td>New MAC addresses, TTL minus 1, a checksum patched instead of recomputed</td></tr>
    <!-- Tunnels -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tunnels</h3>
    <h8>A frame in a packet</h8></td>
    <td nowrap><code>TU-17</code></td><td><a href="#tu-17">VXLAN Frame Layout</a></td><td>What the second set of envelopes looks like, byte by byte</td></tr>
    <tr><td nowrap><code>TU-18</code></td><td><a href="#tu-18">Tunnel Checksums & Offload</a></td><td>Why one mark about the checksum isn't enough when there are two of them</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three failures in one header</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Kubernetes: 63 Seconds to Connect</a></td><td>How a switched-off checksum was switched on by accident</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Cloudflare: The Card That Went to the Wrong Server</a></td><td>How tunnel users lost their connections because of a load balancer</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Twitter: Damaged Data with a Correct Receipt</a></td><td>How a virtual cable told the kernel that broken packets had been checked</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps in Python</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Wrap a Request</a></td><td>Three headers in 30 lines, then their checksums</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Unwrap & Forward</a></td><td>The receiver, a router, and a wrong bit that only one check finds</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Add a Tunnel</a></td><td>Why ping works and the download hangs</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>From one row of a table to a damage that nobody notices</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Header Sizes</a></td><td>Every common header with its smallest, usual and largest size</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A note travels from Porto to Oslo. No computer needed.

<a id="id-01"></a>
## `ID-01` Nested Mail Envelopes
<!-- The Idea | A scene | Why a note of 1 gram travels in 70 grams of paper and cloth -->
Rita keeps the accounts of a company in Porto. Nils works in Sales, in the office in Oslo. He has asked her how many invoices are missing. Rita writes the answer on a slip of paper: "5". The slip weighs 1 gram, about as much as a paper clip.

It can't travel like that. Three different people have to handle it, and each needs other information:

1. **The mail room in Oslo** has to know which department gets it. So Rita puts the slip into a thick inner envelope with "for: Sales". That's 32 grams more.
2. **The stations on the way** have to know which city it goes to. So the mail room in Porto puts it into a post envelope with "to: Oslo" and "from: Porto". Another 20 grams.
3. **The driver** only has to know where to stop next. So the post envelope goes into a mail bag with the label "next stop: Madrid". Another 18 grams, and 4 of them are the seal that closes the bag.

Each wrapping also carries a small number: what its letters and digits add up to. If rain blurs one of them on the way, the number doesn't fit any more, and the reader knows.

![Four pictures. A note with the number 5 weighs 1 gram. The inner envelope says for Sales and adds 32 grams. The post envelope around it says to Oslo and adds 20. The mail bag around that says next stop Madrid and adds 18. Together 71 grams](./figures/wrapping.svg)
*Figure 1: Each wrapping has one reader. The note has become 71 grams, and 70 of them are wrapping.*

Nobody puts anything into somebody else's envelope, and nobody has to read it. The driver doesn't care about the city. The stations don't care about the department. That's why the post can carry everything: it never has to understand what's inside.

![Old photo of a large sorting room with tall windows. Men stand at sloping shelves full of letters. In the middle dozens of open mail bags hang side by side in a long frame](./figures/sorting-room.jpg)
*Figure 2: The General Post Office in Wellington, around 1900. Look at the bags in the middle: each hangs open and collects what leaves in the same direction. The men at the shelves read addresses and open no letters. Photo: Archives New Zealand, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:General_Post_Office_mail_sorting_room,_Wellington_c.1900s.jpg). Scaled down.*

**What happens at a station.** In Madrid Karl opens the bag and takes the post envelope out. The bag has done its work. He reads "to: Oslo", and he knows that the way to Oslo goes through Paris. So he puts the envelope into a new bag: "next stop: Paris". Before that he crosses off one of the 64 little boxes printed on the envelope. An envelope without an open box is thrown away. That way a letter that two stations keep sending to each other doesn't travel forever.

![Karl at the station in Madrid has taken the post envelope out of the old bag for Madrid. It says to Oslo. He crosses one of its 64 boxes off, 63 are left, and puts it into a new bag for Paris. Nobody opens the envelope](./figures/station.svg)
*Figure 3: At every station the bag is new and the envelope is the same, with one box less.*

In Oslo the mail room unpacks in the opposite order: bag off, post envelope off, "for: Sales". Nils opens the inner envelope and reads "5". He sees exactly what Rita wrote, and nothing of the way.

<a id="id-02"></a>
## `ID-02` The Courier's Box
<!-- The Idea |  | Why the short note arrives and the full report doesn't -->
One day the stretch from Madrid to Paris is handed to a private courier. He breaks the seal off Rita's bag, puts the bag into a box of his own, writes his labels on the box, and hangs it into a bag of his own. For him Rita's bag is just cargo. In Paris the box is opened, and the journey goes on as if nothing had happened.

On that road there's a scale that lets nothing over 1,500 grams pass. It weighs what's inside the outermost bag. Without the courier that was only Rita's envelope. Now it's the envelope, her old bag (14 grams without the seal) and the box with its labels (36 grams): 50 grams more.

![Four shapes in each other. Outside the courier's bag, which isn't weighed. In it the box with labels, 36 grams, in it Rita's old bag, 14 grams, and inside that Rita's envelope](./figures/box.svg)
*Figure 4: What was the outermost bag is now cargo, and counts.*

Rita knows this limit. She has always packed her envelopes so that they weigh 1,500 grams at most. She doesn't know about the box.

![Three pictures. Rita's note goes through the courier's box and weighs 103 grams on the scale, which takes up to 1,500. Her full report weighs 1,500 with its envelopes and 1,550 with the box: too heavy. Nils in Oslo has the 5 and waits for the report](./figures/too-heavy.svg)
*Figure 5: The box is invisible as long as people send notes. The first full envelope is 50 grams too heavy.*

**That's what makes it hard to find.** Every test passes, because people test with something small. "Did you get my note?" "Yes!" Then the report disappears. The station that refuses it should send Rita a card: "Too heavy, 1,450 is the limit here." If that card gets lost as well, she sends the same heavy envelope again and again.

![Three pictures of the cure. The sign in Rita's office lowers the limit for an envelope from 1,500 to 1,450 grams, and the report goes into two envelopes. With the courier's box the first weighs exactly 1,500 and passes. Nils has both parts](./figures/cure.svg)
*Figure 6: The cure is to leave room for the box: 1,500 - 50 = 1,450. The other cure is a scale that allows more.*

<a id="id-03"></a>
## `ID-03` Packet
<!-- The Idea |  | The same envelopes around everything your phone sends -->
Computers do the same with every piece of a web page, a call or a photo. A text of a few letters is wrapped three times before it goes onto the cable. Computers count in bytes instead of grams: one byte holds one plain letter or digit. All the weights above are real sizes, gram for byte. The inner envelope has 32 bytes, the post envelope 20, the bag 18.

And as between two bags on a cart, there's a gap between two messages on a cable, with a signal that announces the next one. Together they take as long as 20 more bytes. So the single digit "5" occupies the cable for 1 + 32 + 20 + 18 + 20 = 91 bytes. Of 91 parts, one is the message.

| Word | On the way to Oslo | What it means |
|---|---|---|
| Byte | a gram | room for one plain letter or digit |
| Header | what's written on an envelope | the few bytes that one part of the network puts in front of the data, for its counterpart on the other side |
| Encapsulation | putting an envelope into the next one | everything that comes from above is treated as sealed cargo, and gets one more header |
| Packet | the post envelope with everything in it | the unit that travels from one end of the network to the other |
| Frame | the mail bag | the unit that travels over one stretch of the way, to the next router or to the end |
| Router | Karl's station | a machine that takes packets out of one frame and puts them into the next |
| Tunnel | the courier's box | a whole packet or frame as the cargo of another packet |
| Size limit, called MTU | the scale: 1,500 grams | the largest packet that a cable takes, usually 1,500 bytes |
| Checksum | a number on the envelope that says what its letters add up to | a small number computed from the bytes, so that the receiver notices damage |

**Where the picture stops being true.** A real mail bag holds many envelopes, and a frame holds one packet. A station keeps your letter for hours, a router for millionths of a second. The envelope around the note is opaque, but a header hides nothing: whoever holds a packet can read all of it, unless the sender has encrypted the inside. And a computer often doesn't stop at three wrappings. A web page usually has one more, the encryption, and in a data center or a company network there's often a tunnel as well.

**Where you've met it.** Every page, message and video call on your phone travels like this. If your work laptop reaches the office through a protected connection (a VPN), all its packets sit in a second set of envelopes. If it connects but some pages never finish loading, you may have met the scale.

**In one breath.** Each part of the network puts its own envelope around whatever it gets, and reads only the envelope that its counterpart wrote. On the way the outer bag is replaced at every station, and the inside stays shut. The wrapping costs little for large messages and nearly everything for tiny ones, and one envelope too many makes a full one too big to pass.

Which wrappings are there in a real network, who writes them, and what do you see when you look at one?

# Level 2: How it works
The note is now a request for a web page, Rita is a program on a laptop, and Nils is a web server. There are 14 stations between them. Nobody can look into bags by hand any more: a fast network card sees more than 10 million of them in a second.

A few words that this level needs:

- **Program, kernel, network card**: the browser is a program. It hands its text to the kernel, the core of the operating system, which runs all programs and talks to the hardware. The network card is the piece of hardware with the cable.
- **TCP** writes the inner envelope. It makes sure that everything arrives once and in order, or tells the program that it couldn't. The name of the department is a **port**, a number from 0 to 65,535: web servers listen on port 80 or 443.
- **UDP** is TCP's small sister: 8 bytes with two ports, a length and a checksum. It sends and doesn't care whether anything arrives. Calls, games and most tunnels use it.
- **IP** writes the post envelope. The city is an **IP address** such as `198.51.100.80`.
- **Ethernet** writes the bag. The next stop is a **MAC address**, the number of a network card, such as `00:00:5e:00:53:01`.
- **TTL**, time to live, is the row of little boxes: it starts at 64 here, and each router takes 1 away.
- **CRC** is the seal of the bag: the checksum at the end of a frame. The card writes it and the next card checks it.
- **Switch**: a box with many sockets that connects the machines of one building or one rack. It reads the label of the bag and passes the bag on as it is. A router opens the bag, a switch doesn't.
- **ICMP** carries the cards that the network itself sends, such as "too big". The test command `ping` uses it too.
- **Segment, packet, frame**: the same bytes with one, two or three wrappings around the data.
- **ns**: a nanosecond, a billionth of a second. Light in a cable gets 20 cm far in it. 1,000 ns are 1 µs.
- **Hexadecimal** is how bytes are printed: two characters per byte, each from 0 to f. `50` is 5 × 16 + 0 = 80.

![Laptop and server have four layers: program, TCP, IP and card. Routers 1 and 14 between them have only two, Ethernet and IP](./figures/towers.svg)
*Figure 7: The laptop wraps from top to bottom, the server unwraps from bottom to top. A router goes up only as far as IP, then down again.*

One request goes this way:

1. The program calls `write` with 44 bytes: `GET / HTTP/1.1` and the name of the site. That asks for the start page.
2. TCP puts 32 bytes in front: the two ports, a number for the order, a checksum.
3. IP puts 20 bytes in front: the two addresses and the TTL.
4. Ethernet puts 14 bytes in front: the MAC address of the first router, the card's own, and "IP is inside".
5. The card adds 4 bytes of CRC at the end and sends everything.
6. Each router checks the CRC, removes the Ethernet part, looks up the address, lowers the TTL, and writes a new Ethernet part for the next one.
7. The server's card checks the CRC. Its kernel removes the three headers, and the web server gets the same 44 bytes from `read`.

## Reference packet
| Parameter | Value | Origin |
|---|---|---|
| Laptop | 192.0.2.10, port 51000, MAC `00:00:5e:00:53:10` | set |
| Server | 198.51.100.80, port 80, 14 routers away, 100 ms for one way | set |
| First router | MAC `00:00:5e:00:53:01` on the laptop's side | set |
| Headers of one packet | TCP 20 + 12 of options (the sender's clock and the last clock value it heard, for measuring the way there and back), IP 20, Ethernet 14 in front and 4 behind | calc |
| Outside the frame | 8 bytes of signal that announce it (called preamble and start mark), and a gap of 12 behind it | the Ethernet standard [[1]](#r1), the same numbers in RFC 2544 [[39]](#r39) |
| Full packet | 1,448 of data + 52 = 1,500 (MTU), + 18 = 1,518 (frame), + 20 = 1,538 byte times on the cable | calc |
| Request | 44 of data, 96 as a packet, 114 as a frame, 134 on the cable | calc |
| Tunnel | VXLAN, a kind of tunnel that carries whole frames in UDP packets, between 10.30.0.11 and 10.30.0.12, network number 42, on cables with an MTU of 1,500 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A byte time is the time that the cable needs for one byte. IP means version 4 unless the text says IPv6. Before the first request, laptop and server have agreed on a connection with three small packets ([Three-Way Handshake](../../tcp/three-way-handshake/README.md)). Here that has already happened. The MAC addresses are from the range reserved for documentation. [[2]](#r2)

<a id="wr-04"></a>
## `WR-04` Encapsulation & Decapsulation
<!-- Wrapping | Who adds what | What segment, packet and frame are, and who reads each header -->
Every layer gets a block of bytes from above, doesn't look inside, and puts its header in front. On the other side the same layer takes exactly this header off again. So each layer talks only to its counterpart, and any of them can be replaced: the same IP packet travels over a cable, over Wi-Fi and through a tunnel.

![A strip to scale. 8 bytes of preamble, 14 of Ethernet, 20 of IP, 32 of TCP, 44 of request, 4 of check, 12 of gap. Brackets below show segment 76, packet 96, frame 114 and 134 on the cable](./figures/sizes.svg)
*Figure 8: The request to scale. The names segment, packet and frame say how much of the wrapping is meant.*

| Header | Written by | Read by | Says | Lives |
|---|---|---|---|---|
| TCP, 32 bytes | the laptop's kernel | the server's kernel | which program, which place in the order | the whole way |
| IP, 20 bytes | the laptop's kernel | every router, and the server | which machine, how many routers still | the whole way, with a new TTL each time |
| Ethernet, 14 + 4 bytes | kernel and card of the laptop, then of each router | the switches on this stretch, then the next router or the server | which card is next | up to the next router |

- **The MAC address on the first frame is the router's, not the server's.** The laptop never learns the server's MAC address, and doesn't need it.
- **A switch between laptop and router changes nothing.** It reads the two MAC addresses: the sender's, to remember behind which socket that card is, and the receiver's, to choose the socket. Then it sends the same 114 bytes out. The one exception is a VLAN tag: 4 bytes behind the MAC addresses that say to which of several separate networks a frame belongs, when they share a cable. A switch adds or removes them.
- **Encryption is one more layer.** With HTTPS the request is encrypted by a method called TLS, which puts it into a wrapping of its own (a record) with at least 22 bytes. It lies between TCP and the request, and everything inside it is unreadable on the way. The three outer headers stay readable. More in [TCP/IP Model](../tcp-ip-model/README.md).

<a id="wr-05"></a>
## `WR-05` Next-Protocol Fields
<!-- Wrapping |  | How a receiver knows what's in the next envelope -->
A header doesn't say what it is. The one in front of it does. (IP adds its version, 4 or 6, as its first half byte.) A receiver walks through the frame from link to link: read the type, skip the header, read the next type.

```text
byte 12        byte 23          bytes 36-37           agreed by the two programs
0800    --->   06      --->     0050          --->    text of HTTP/1.1
IPv4           TCP              port 80
```

| Field | Common values |
|---|---|
| EtherType, 2 bytes | `0800` IPv4, `86dd` IPv6, `0806` ARP, `8100` VLAN tag, then another EtherType |
| Protocol, 1 byte (IPv6: next header) | 1 ICMP, 6 TCP, 17 UDP, 47 GRE, 50 ESP (IPsec), 58 ICMPv6 |
| Port, 2 bytes | 80 and 443 for the web, 53 DNS, 4789 VXLAN. A habit, not a proof of what's inside |

- **The last link is the weak one.** Nothing in the packet says "HTTP". Tools guess it from the port, and a firewall that trusts port 443 trusts the sender.
- **An unknown type ends the walk.** A router in the middle that doesn't know protocol 132 can still forward the packet, because it only needs the IP header. A home router that shares one address needs the ports as well, and may drop it.

Sources: [[1]](#r1)[[3]](#r3)[[14]](#r14)

<a id="wr-06"></a>
## `WR-06` Packet Captures with tcpdump
<!-- Wrapping |  | What the wrappings look like in the tool that every engineer uses -->
`tcpdump` copies the packets that pass a network card and prints their headers, from the outside in. On a server the command is `tcpdump -e -nn -vv -i eth0 'port 80 or udp port 4789'`, and it needs administrator rights. Here a program writes the request into a capture file, once plain and once in a tunnel, and lets tcpdump read it.

```text
$ python3 capture.py
00:00:5e:00:53:10 > 00:00:5e:00:53:01, ethertype IPv4 (0x0800), length 110: (tos 0x0, ttl 64, id 23331, offset 0, flags [DF], proto TCP (6), length 96)
    192.0.2.10.51000 > 198.51.100.80.80: Flags [P.], cksum 0x2edf (correct), seq 981405893:981405937, ack 3253078867, win 502, options [nop,nop,TS val 171728600 ecr 2065757352], length 44: HTTP, length: 44
    GET / HTTP/1.1
    Host: www.photos.example

00:00:5e:00:53:41 > 00:00:5e:00:53:42, ethertype IPv4 (0x0800), length 160: (tos 0x0, ttl 64, id 23331, offset 0, flags [DF], proto UDP (17), length 146)
    10.30.0.11.50247 > 10.30.0.12.4789: [no cksum] VXLAN, flags [I] (0x08), vni 42
00:00:5e:00:53:3b > 00:00:5e:00:53:3c, ethertype IPv4 (0x0800), length 110: (tos 0x0, ttl 50, id 23331, offset 0, flags [DF], proto TCP (6), length 96)
    192.0.2.10.51000 > 198.51.100.80.80: Flags [P.], cksum 0x2edf (correct), seq 0:44, ack 1, win 502, options [nop,nop,TS val 171728600 ecr 2065757352], length 44: HTTP, length: 44
    GET / HTTP/1.1
    Host: www.photos.example
```

How to read the first packet:

- `00:00:5e:00:53:10 > 00:00:5e:00:53:01` is the bag, from the laptop to the first router. The option `-e` shows it.
- `ethertype IPv4` and `proto TCP (6)` are the two links of the chain. `length 110` is the frame without its CRC, `length 96` the IP packet, `length 44` the data.
- `cksum` is the checksum, and `cksum 0x2edf (correct)` means that tcpdump computed the TCP checksum itself and got the same value.
- `Flags [P.]` are the marks "hand this to the program now" and "I confirm what I got".

The second packet starts again after `vni 42`: a whole frame inside another one, with its own MAC addresses and a TTL of 50, because it has 14 routers behind it. `[no cksum]` is no fault. It becomes important in the first of the [real cases](#rc-19).

**A filter looks only at the outer envelope.** With `port 80` alone the second packet doesn't appear, because its outer port is 4789. Whoever looks for a tunneled request on the wrong side believes that nothing arrives. Either catch port 4789 on the real card, or `port 80` on the tunnel's own interface (`-i vxlan42`).

**What a capture doesn't show**: the announcement before the frame, the gap, and nearly always the CRC. It also shows things that never were on the cable ([Segmentation & Receive Offload](#ke-15)).

<a id="co-07"></a>
## `CO-07` Goodput & Efficiency
<!-- Cost | What wrapping costs | 94.1 % for full packets, 1.1 % for a single byte -->
Around the data of each packet there are 90 byte times without data: 32 + 20 + 14 + 4 + 8 + 12. Whether that's much depends only on how much data travels between them. The useful share of the cable is called goodput.

![A curve that rises steeply from 1.1 percent at 1 byte over 32.8 percent at 44 bytes and flattens toward 94.1 percent at 1,448 bytes](./figures/share.svg)
*Figure 9: Below 90 bytes of data the wrapping takes more than half of the cable. Above 1,000 there's little left to win. Computed by `rates.py`.*

```text
$ python3 rates.py share
data  packet  frame  cable  useful
   1      53     71     91    1.1%
  44      96    114    134   32.8%
1448    1500   1518   1538   94.1%
1428    1500   1518   1538   92.8%
8948    9000   9018   9038   99.0%
```

One row by hand, the request: 44 + 32 + 20 = 96 bytes of packet, 96 + 18 = 114 of frame, 114 + 20 = 134 on the cable. 44 / 134 = 32.8 %. The fourth row is a full packet over IPv6, whose header has 40 bytes instead of 20. The last one is a jumbo packet with an MTU of 9,000, which many data centers use.

**What's left of the largest frame.** The MTU limits the packet, not the frame. So what stands in front of the packet makes the frame longer, and what stands inside it takes room away from the data:

```text
$ python3 rates.py room
full frame                  frame  packet  headers  data
TCP without options          1518    1500       40  1460
with two clock values        1518    1500       52  1448
the same, one VLAN tag       1522    1500       52  1448
the same, two VLAN tags      1526    1500       52  1448
IPv6 with clock values       1518    1500       72  1428
jumbo with clock values      9018    9000       52  8948
```

- **A VLAN tag costs no data.** The frame may grow from 1,518 to 1,522 bytes, and the packet inside keeps its 1,500. [[33]](#r33) An old device that doesn't allow the 4 bytes drops only the full frames, just like the scale.
- **1,460 or 1,448?** Both are right. In the [handshake](../../tcp/three-way-handshake/README.md) each side announces how much data one segment may carry (MSS). It's 1,500 minus 20 for IP and 20 for TCP without options = 1,460. The 12 bytes of clock values in every packet then leave 1,448.

**What it means.**

- **For a long-distance network**: 1 TB in full packets drags 1 TB × 90 / 1,448 = 62 GB of wrapping along. If the receiver confirms every second packet, another 31 GB flow in the other direction, in packets without data (**calc**).
- **Jumbo packets win little here**: 99.0 against 94.1 %. Their larger gain is that there are only a sixth as many packets, for machines whose work is counted per packet.

<a id="co-08"></a>
## `CO-08` Small-Packet Rates
<!-- Cost |  | Why 10 Gbit/s can mean 14.88 million packets a second, or 0.81 -->
A cable is sold in bits per second, but a router, a firewall or a kernel works per packet. The smallest Ethernet frame has 64 bytes. Shorter ones are filled up with zeros. With announcement and gap it takes 84 byte times, 672 bits. 10,000,000,000 / 672 = 14.88 million per second. RFC 2544, a guide for testing network devices, counts the same way and lists 14,880 for the Ethernet of its time, with a thousandth of this speed. [[39]](#r39)

![A curve that falls from 14.88 million packets a second for the smallest frame over 9.33 million for the request to 0.81 million for full packets](./figures/pace.svg)
*Figure 10: The same 10 Gbit/s are 18 times as much work if the packets are small. Computed by `rates.py`.*

```text
$ python3 rates.py packets
link          smallest frames/s    each     full frames/s
  1 Gbit/s      1.488 million  672.00 ns   0.081 million
 10 Gbit/s     14.881 million   67.20 ns   0.813 million
100 Gbit/s    148.810 million    6.72 ns   8.127 million
```

- **For a processor**: at 3 GHz, 67.2 ns are 202 steps for one packet. One trip to main memory takes about 100 ns (**typ**). A single core that wanted to keep up would need everything in its [caches](../../../hardware-silicon/memory-hierarchy/cpu-caches/README.md), the small fast memory next to the core, so real machines spread the packets over many cores.
- **Read data sheets with it**: a "40 Gbit/s firewall" measured with full packets handles 4 × 0.813 = 3.25 million packets a second. If its limit is packets, small ones reach that number at 3.25 million × 672 bits = 2.2 Gbit/s. That's why attackers like small packets.

Sources: [[1]](#r1)[[24]](#r24)

<a id="co-09"></a>
## `CO-09` Tunnel Overhead & MTU
<!-- Cost |  | Which tunnel adds how much, and how to set the limit so that downloads don't hang -->
The courier's box has several makers. Each adds its own number of bytes, and what's added has to be taken off the largest inner packet.

![Five bars that end at the same limit of 1,500 bytes. Plain IPv4 leaves 1,448 for data. A VLAN tag sits outside the limit and leaves the same. IPv6 leaves 1,428, VXLAN 1,398 and WireGuard 1,388](./figures/room.svg)
*Figure 11: Everything between the two black lines counts for the MTU. The VLAN tag stands outside, the tunnels stand inside. The headers are to scale, the data is shortened. Numbers from `rates.py`.*

```text
$ python3 rates.py tunnels
tunnel                added  inner MTU  data  useful
none                      0       1500  1448   94.1%
GRE                      24       1476  1424   92.6%
VXLAN                    50       1450  1398   90.9%
ESP                      54       1446  1394   90.6%
WireGuard                60       1440  1388   90.2%
VXLAN over IPv6          70       1430  1378   89.6%
WireGuard over IPv6      80       1420  1368   88.9%
```

| Tunnel | Added over IPv4 | Take it when |
|---|---|---|
| GRE | IP 20, GRE 4 | two routers need a simple pipe for packets, without encryption |
| VXLAN | IP 20, UDP 8, VXLAN 8, inner Ethernet 14 | many virtual networks should look like one switch each, as in data centers and container networks |
| IPsec ESP with AES-GCM | IP 20, ESP 8, start value for the encryption 8, filling 2 to 5, proof that nobody changed anything 16: 54 to 57 | company sites are joined with encryption, often between devices of different makers |
| WireGuard | IP 20, UDP 8, header 16, proof 16 | laptops and servers need encryption with little to configure |

One row by hand, VXLAN: 1,500 - 50 = 1,450 for the inner packet, minus 52 for its own IP and TCP headers = 1,398 of data. 1,398 / 1,538 = 90.9 %. If the outer packet is IPv6, each tunnel adds 20 more.

**Two of them also fill up.** ESP rounds to 4 bytes: 1,446 of packet and its 2 bytes of length and type are 1,448, a multiple of 4, so a full packet needs no filling and costs 54. [[16]](#r16) WireGuard rounds short packets up to a multiple of 16 bytes, but never beyond the tunnel's own limit. [[40]](#r40) So a full packet costs 60, and a short one up to 15 more.

**Setting it up.** On Linux a VXLAN tunnel and its limit are two commands. The first creates it: `id` is the network number, `dstport` the UDP port, `local` and `remote` are the two ends, `dev` is the real card. The second sets the limit. (From the manual, not run here.) [[23]](#r23)

```bash
ip link add vxlan42 type vxlan id 42 dstport 4789 local 10.30.0.11 remote 10.30.0.12 dev eth0
ip link set vxlan42 mtu 1450 up
```

Because the first line names `dev eth0`, Linux 6.18 starts the tunnel with eth0's MTU minus 50 by itself, and refuses more than that in the second line. [[34]](#r34) Without `dev` it knows no card to compare with and does neither, so the second line is a good habit. In both cases it can't check the machines behind the tunnel.

**The test that finds the scale in a minute.** A normal ping sends 84 bytes and proves nothing about size. This one sends a full packet (`-s` is the number of bytes to send along) and forbids cutting it (`-M do`): [[22]](#r22)

```bash
ping -M do -s 1472 198.51.100.80     # 1472 + 8 ICMP + 20 IP = 1500. No answer, or "message too long"?
ping -M do -s 1422 198.51.100.80     # 1450. If this one is answered, the limit lies between 1450 and 1499
```

Sizes in between find the exact limit, and the limit names the cause: 1,492 is a home line whose modem adds 8 bytes for the login (PPPoE [[38]](#r38)), 1,450 VXLAN, 1,420 the default of WireGuard.

- **Two cures**: lower the inner limit, or raise the MTU of the cables underneath to 1,550 or more. The VXLAN standard recommends the second, and data centers do it with 9,000. The first is what's left on the public internet, where you don't own the cables. [[14]](#r14)
- **The patch when you can't reach the machines behind the tunnel**: the router at its entrance rewrites the MSS in the first packets of each connection to what fits (on Linux with the firewall rule `TCPMSS --clamp-mss-to-pmtu`). Both sides then send smaller segments. It helps TCP only. Large UDP packets still vanish. [[35]](#r35)
- **The most common accident**: the tunnel gets 1450, and the containers or [virtual machines](../../../cloud/compute/virtual-machines/README.md) behind it keep their 1500. The limit has to be on every interface that builds packets for the tunnel.
- **What happens at the scale** depends on the outer packet. If its "don't cut" bit (DF) is set, it's dropped, as in this page's packets. Linux leaves the bit off for VXLAN by default. [[23]](#r23) Then a router on the way may cut the packet in two. That costs speed, and the far end of the tunnel may throw such pieces away. [[14]](#r14) So don't count on it.
- **They add up.** A container network with VXLAN inside a WireGuard link takes 50 + 60 = 110 bytes.
- **WireGuard's own default is 1420**, not 1440: it keeps room for an outer IPv6 header, 40 + 8 + 32 = 80 bytes. [[15]](#r15)

Sources: [[14]](#r14)[[15]](#r15)[[16]](#r16)

How the sender finds the limit by itself is in [MTU & Fragmentation](../mtu-fragmentation/README.md), how an inner address finds its tunnel in [Software-Defined & Overlay Networks (VXLAN)](../../routing/software-defined-overlay-networks/README.md).

Now you know who wraps what. What do these bytes look like one by one, how does a kernel write three headers without moving the data, and how can one wrong pair of bytes delay a connection by 63 seconds?

# Level 3: Under the hood
One request in slow motion, then its bytes, the memory in which they're written, the second set of envelopes, and three failures in which one header or one checksum was the cause.

| Machine or setting | Value | Origin |
|---|---|---|
| Laptop and server | Linux 6.18, default settings | set |
| All cables on the way | 1 Gbit/s, the first one 10 m long | set |
| Kernel work per request, each side | 10 µs | set |
| One router, from the last bit in to the first bit out | 5 µs | set |
| Home router with NAT, only in [KE-16](#ke-16) | outside address 203.0.113.7, picked port 40001 | set |

<a id="pa-10"></a>
## `PA-10` Packet Walkthrough
<!-- The Packet's Way | From write to read | Who adds, changes and removes which bytes, and when -->
Rita's note took days, and the packing took minutes. Here it's the same: of 100 ms, the two kernels need 20 µs. The rest is distance and waiting in routers.

![Animation in ten steps. The laptop puts TCP, IP and Ethernet in front of the request, router 1 replaces the Ethernet part and lowers the TTL to 63, and the server removes the headers one after the other until the 44 bytes are left](./figures/walk.svg)
*Figure 12: Watch the Ethernet row of router 1. It's removed and written again, while TCP and the request pass unread. Times from `walk.py`.*

```text
$ python3 walk.py
        0.00 us  laptop    program calls write                     44 bytes
        4.00 us  laptop    TCP adds 32                             76 bytes
        7.00 us  laptop    IP adds 20                              96 bytes
        9.00 us  laptop    Ethernet adds 14                       110 bytes
       10.00 us  card      card adds CRC 4, preamble 8, gap 12    134 bytes
       11.03 us  router 1  CRC checked, 18 bytes removed           96 bytes
       16.03 us  router 1  TTL 63, new MACs, new CRC, sent        134 bytes
  100,000.00 us  server    card checks the CRC, TTL is 50         110 bytes
  100,003.00 us  server    Ethernet and IP removed                 76 bytes
  100,010.00 us  server    TCP removed, read returns               44 bytes
```

The number at the end is the size of what this place holds after the step. With 134 the announcement and the gap are counted too. By hand: announcement and frame are 8 + 114 = 122 bytes, 122 × 8 bits / 1 Gbit/s = 0.976 µs, plus 10 m at 200 m per µs = 0.05 µs. So router 1 has the last bit at 10 + 0.976 + 0.05 = 11.026 µs. The gap comes after it and only delays the next frame. The tunnel of [TU-17](#tu-17) is left out here.

| # | Time | Place | Bytes added, changed or removed |
|---:|---:|---|---|
| 1 | 0 µs | laptop, program | 44 bytes of request |
| 2 | 4 µs | laptop, TCP | + 32: ports, numbers, clocks |
| 3 | 7 µs | laptop, IP | + 20: addresses, TTL 64, header checksum |
| 4 | 9 µs | laptop, Ethernet | + 14: router 1 as the next stop |
| 5 | 10 µs | laptop, card | the TCP checksum is filled in, + 4 of CRC, + 20 around the frame |
| 6 | 11.03 µs | router 1, in | CRC checked, 18 bytes removed |
| 7 | 16.03 µs | router 1, out | TTL and header checksum changed, 18 new bytes |
| 8 | 100,000 µs | server, card | CRC and TCP checksum checked, CRC removed. TTL is 50 |
| 9 | 100,003 µs | server, Ethernet and IP | 34 bytes skipped |
| 10 | 100,010 µs | server, TCP | 32 bytes skipped, `read` returns 44 bytes |

- **The order on the way out is the order of the knowledge.** TCP must be finished before IP can write the total length, and IP must know the address before Ethernet can look up the next card.
- **"Removed" means skipped.** Nothing is erased on the server. A pointer moves forward ([Socket Buffer Headroom](#ke-14)).

<a id="pa-11"></a>
## `PA-11` Header Byte Offsets
<!-- The Packet's Way |  | Where every field of Ethernet, IPv4 and TCP sits in one hex dump -->
This is the whole bag, opened. Each of the 114 bytes has one owner, and somebody on the way who reads it.

![All 114 bytes of the frame in rows of 16, colored by owner: 14 of Ethernet, 20 of IP, 32 of TCP, 44 of the request, 4 of Ethernet at the end](./figures/frame-bytes.svg)
*Figure 13: The request on the cable, without announcement and gap. The numbers on the left count bytes from 0. Printed by `build/step2.py`.*

| Bytes | Header | Field | Value here | Written by |
|---|---|---|---|---|
| 0 to 5 | Ethernet | destination MAC | `00005e005301`, the first router, not the server | kernel |
| 6 to 11 | Ethernet | source MAC | `00005e005310` | kernel |
| 12 to 13 | Ethernet | EtherType | `0800` = IPv4 follows | kernel |
| 14 | IPv4 | version, header length | `45` = version 4, 5 words of 4 bytes | kernel |
| 16 to 17 | IPv4 | total length | `0060` = 96 = 20 + 32 + 44 | kernel |
| 20 to 21 | IPv4 | flags, place of a fragment | `4000` = don't cut this packet | kernel |
| 22 | IPv4 | time to live | `40` = 64, Karl's boxes | kernel |
| 23 | IPv4 | protocol | `06` = TCP follows | kernel |
| 24 to 25 | IPv4 | header checksum | `f2e6`, over these 20 bytes only | kernel |
| 26 to 33 | IPv4 | addresses | `c000020a` = 192.0.2.10, `c6336450` = 198.51.100.80 | kernel |
| 34 to 37 | TCP | ports | `c738` = 51000, `0050` = 80 | kernel |
| 38 to 45 | TCP | sequence, acknowledgment | `3a7f10c5`, `c1e60b53` | kernel |
| 46 to 47 | TCP | header length, flags | `80` = 32 bytes, `18` = PSH and ACK | kernel |
| 48 to 49 | TCP | window | `01f6` = 502, times 128 by the scale of the handshake | kernel |
| 50 to 51 | TCP | checksum | `2edf`, over addresses, header and data | card, usually |
| 54 to 65 | TCP | padding and timestamps | `0101 080a`, then two clocks of 4 bytes | kernel |
| 66 to 109 | | data | `474554` = GET ... | program |
| 110 to 113 | Ethernet | frame check sequence | `e00e990c`, CRC-32 over bytes 0 to 109 | card |

- **Not in the table**: byte 15 (class of service, 0), 18 and 19 (`5b23`, a number that would tie fragments together) and 52 and 53 (urgent pointer, 0).
- **The destination comes first**, so a switch can choose the exit after 6 bytes.
- **Who reads this must distrust it.** Every length in a header is a claim of the sender. A program that reads on for 96 bytes because the header says so, without comparing it with what arrived, reads somebody else's memory.

Sources: [[1]](#r1)[[3]](#r3)[[4]](#r4)

<a id="pa-12"></a>
## `PA-12` Network Byte Order
<!-- The Packet's Way |  | Why port 80 is 00 50, and what a forgotten htons connects to -->
A number of two bytes can be stored with either byte first. The headers of the internet send the big end first. x86 and Arm machines, as commonly set up, store the small end first. So a program that fills in a header by hand has to swap, with the C function `htons` or its relatives.

| Port | On the cable | As a small-endian processor stores the plain number | Sent without `htons`, the server sees (**calc**) |
|---:|---|---|---:|
| 80 | `00 50` | `50 00` | 80 × 256 + 0 = 20,480 |
| 443 | `01 bb` | `bb 01` | 187 × 256 + 1 = 47,873 |

**How the bug looks**: "connection refused" on a port that nobody asked for. If a trace shows 20480 or 47873, somebody forgot the swap. Not every protocol sends the big end first: WireGuard uses the small end. [[36]](#r36) Why two orders exist is in [Endianness](../../../languages-compilers/data-representation/endianness/README.md).

<a id="pa-13"></a>
## `PA-13` Internet Checksum
<!-- The Packet's Way |  | How f2e6 is computed, and which damage each of the three checks misses -->
Each header that matters has a small number that tells whether it was damaged. The internet's version is as simple as adding up: take the bytes in pairs, add them, and if the sum gets longer than 16 bits, add the overflow at the bottom again. Then turn every bit around.

```text
4500 + 0060 + 5b23 + 4000 + 4006 + c000 + 020a + c633 + 6450  =  3 0d16      IP header without its checksum
                                                 0d16 + 3     =    0d19      the overflow comes back in
                                                 ~0d19        =    f2e6      all bits turned around
```

The receiver adds everything including the checksum. If the result is `ffff`, it's fine: 0d19 + f2e6 = ffff.

| Check | Covers | Computed again | Misses |
|---|---|---|---|
| CRC, 4 bytes | the whole frame | by each router | damage inside a router: the router computes a new CRC over the damaged bytes |
| IP checksum, 2 bytes | the IP header | adjusted by each router | everything behind the header. IPv6 has none |
| TCP checksum, 2 bytes | addresses, TCP header, data | by the receiver | two pairs that changed places, or two errors that cancel each other out |

- **Only the TCP checksum goes from end to end**, though a NAT adjusts it on the way, and it's a sum. A sum doesn't notice order. [Exercise 4](#by-25) damages the request in a way that all three checks accept.
- **The rule**: whoever marks a packet as "checked" must have checked it, and whoever needs certainty adds a stronger check around the data. Encryption brings one along. The [third case](#rc-21) shows what happens otherwise.

Sources: [[3]](#r3)[[4]](#r4)[[18]](#r18)

<a id="ke-14"></a>
## `KE-14` Socket Buffer Headroom
<!-- Kernel & Router |  | How the kernel prepends three headers without moving the data -->
An envelope goes around a letter, but a header goes in front, and memory grows toward the back. If each layer had to shift the data to make room, one packet would be copied three times. So the kernel leaves room free at the start and fills it backwards.

![The same block of memory four times. The 44 bytes of the request never move. TCP, IP and Ethernet are written into the free room in front, and the data pointer moves left](./figures/headroom.svg)
*Figure 14: The green block stays where it is. Only the pointer `data` moves to the left, by 32, 20 and 14 bytes.*

- **How much is reserved**: 128 bytes for IP and TCP, plus the largest header of a cable or radio, plus 48 if tunnels are compiled in, rounded up to a line of the processor cache. With support for wireless mesh that's 128 + 128 + 48 = 304, rounded to 320 (**calc**). [[5]](#r5)[[6]](#r6)
- **How much this request needs**: 32 + 20 + 14 = 66 bytes. Inside VXLAN 66 + 50 = 116.
- **On the way in** the same pointer moves right, one header at a time.
- **If the room is too small**, for example with several tunnels in each other, the kernel allocates a larger block and copies. The structure behind it, `sk_buff`, is described in [Kernel Network Stack](../../../operating-systems-virtualization/kernel-internals/kernel-network-stack/README.md).

<a id="ke-15"></a>
## `KE-15` Segmentation & Receive Offload
<!-- Kernel & Router |  | Why tcpdump shows 64 KB packets that never existed on the cable -->
Rita would go mad if she had to address 45 envelopes for one long report. She hands over the whole pile with one address, and a machine at the exit does the rest. At 100 Gbit/s a full packet arrives every 123 ns, about as long as one trip to main memory (**typ** 100 ns). So the kernel handles one large packet, and something at the edge cuts it into real ones, or glues real ones together.

![On the sender one packet of 65,160 bytes is cut by the card into 45 frames. On the receiver the kernel glues 45 frames into one packet. tcpdump looks above the cut on both sides](./figures/offload.svg)
*Figure 15: tcpdump looks at the wrong side of the knife. It sees the one large packet, not the 45 small ones.*

| Name | Who does it | What it does |
|---|---|---|
| TSO | network card | cuts TCP. Needs checksums that the card computes too [[7]](#r7) |
| GSO | kernel, just before the driver | the same in software, for cards or tunnels that can't |
| GRO | kernel, just after the driver | glues packets of one connection before TCP sees them |

- **Why 64 KB**: the length field of IPv4 has 16 bits. Linux 6.18 sets both limits, `gso_max_size` and `gro_max_size`, to 65,536 for a new device. [[8]](#r8) 45 × 1,448 = 65,160 bytes of data, and a 46th piece doesn't fit.
- **What it saves**: at 100 Gbit/s 8.13 million packets a second become 181,000, one every 5.5 µs (**calc**).
- **More than 64 KB** is possible since Linux 5.19 for IPv6 and since 6.3 for IPv4, under the name BIG TCP. Someone has to raise the device's limit first. [[9]](#r9)[[10]](#r10)[[11]](#r11)
- **Slow connections look different, if the way is long.** From a round trip of about 3 ms on, TCP sizes a burst to about 1 ms of its current rate. So 64 KB appear only from about 520 Mbit/s on (65,536 × 8 / 1 ms, **calc**). [[12]](#r12)
- **What it does to a capture**: on the sender tcpdump reports "cksum incorrect" for nearly every packet, because the card hasn't filled the field in yet. That's normal. To see the cable, capture on another machine, or switch the offloads off for the test: `ethtool -K eth0 tx off tso off gso off gro off`. `tx off` makes the kernel fill in the checksums before tcpdump looks, the other three stop the large packets. It costs processor time, so switch all four on again.

![Green circuit board with a metal strip at one end. The strip has a socket for a network cable, and small black chips sit on the board](./figures/network-card.jpg)
*Figure 16: A network card for a desktop computer, 1 Gbit/s. tcpdump works on the computer's side of the gold contacts, the cable starts at the socket. What the chips do in between, no capture on this machine shows. Photo: Harke, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:GB_Network_PCI_Card.jpg). Scaled down.*

<a id="ke-16"></a>
## `KE-16` Router Header Rewriting
<!-- Kernel & Router |  | New MAC addresses, TTL minus 1, a checksum patched instead of recomputed -->
Karl's two movements, new bag and one box less, in bytes. The router takes the Ethernet part off, chooses the next stop by the destination address, and writes a new one. Of the IPv4 packet inside it normally changes two fields: the TTL, and the checksum that covers it.

```text
from the laptop    0000 5e00 5301  0000 5e00 5310  0800  ... 4006 f2e6 ...  e00e 990c
behind router 1    0000 5e00 5322  0000 5e00 5321  0800  ... 3f06 f3e6 ...  a915 b3f7
                   next card       sender          IPv4      TTL  checksum  CRC
```

**The patch.** The checksum doesn't have to be added up again. RFC 1624 gives the formula for replacing one pair of bytes `m` by `m'`: `HC' = ~(~HC + ~m + m')`. [[13]](#r13)

```text
 ~HC   = ~f2e6 = 0d19
 ~m    = ~4006 = bff9
  m'   =         3f06
 sum   =       1 0c18   the overflow comes back in -> 0c19
 HC'   = ~0c19 = f3e6
```

**Three machines, three depths.** A switch reads only the bag. A router opens it. A home router with NAT, which lets many devices share one address, also writes on both envelopes. The program sends the request through each of them. In the last column router 1 is a home router with the outside address 203.0.113.7 and has picked port 40001:

```text
$ python3 hops.py
               from laptop    after switch   after router   after router with NAT
MAC to         00005e005301   00005e005301   00005e005322 * 00005e005322 *
MAC from       00005e005310   00005e005310   00005e005321 * 00005e005321 *
TTL            40             40             3f *           3f *
IP checksum    f2e6           f2e6           f3e6 *         79e9 *
from address   c000020a       c000020a       c000020a       cb007107 *
to address     c6336450       c6336450       c6336450       c6336450
from port      c738           c738           c738           9c41 *
to port        0050           0050           0050           0050
TCP checksum   2edf           2edf           2edf           dfd8 *
data, 4 of 44  47455420       47455420       47455420       47455420
CRC            e00e990c       e00e990c       a915b3f7 *     f610b989 *
* changed
```

| Field | Switch | Router | Router with NAT | Why |
|---|---|---|---|---|
| MAC addresses | same | new | new | they name the two ends of one stretch |
| CRC | same | new | new | it covers the whole frame |
| TTL | same | minus 1, thrown away at 0 | minus 1 | a loop must end |
| IPv4 checksum | same | patched | patched | it covers TTL and addresses |
| Sender's address and port | same | same | replaced, and put back in the answers | many devices share one address |
| TCP checksum | same | same | patched | it covers addresses and ports |
| Sequence numbers, data | same | same | same | they belong to the two ends |

If the switch adds or removes a VLAN tag, the CRC is new as well.

![Green circuit board of a network switch. Black square chips stand in a row behind the clear plastic light guides of the sockets](./figures/switch-chip.jpg)
*Figure 17: Inside a network switch. Behind the row of sockets stand the chips that turn bytes into signals on the cable and back. A frame passes such a box unchanged. Photo: Grape.gay, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Broadcom_BCM54684D1KFBG_on_a_Cisco_Catalyst_2960-S_network_switch.jpg). Scaled down.*

- **One addition is enough**: the TTL is the high byte of its pair, so one less there is always `0100` more in the checksum, with the overflow added at the bottom. f2e6 + 0100 = f3e6. Linux does exactly that. [[17]](#r17)
- **After 14 routers** the server sees 64 - 14 = 50 and can guess the distance from it.
- **Two bits more**: a congested router may mark a packet for the receiver (ECN).
- **The NAT patch has one exception.** The standard says it in one sentence: UDP headers with a checksum of 0 should not be modified. [[32]](#r32) The 63 seconds of the [first case](#rc-19) come from breaking it. The other way round, if a patched UDP checksum comes out as 0, the NAT writes `ffff`, or the receiver would take it for "not used". [[25]](#r25) How a NAT remembers its ports is in [Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md).

<a id="tu-17"></a>
## `TU-17` VXLAN Frame Layout
<!-- Tunnels | A frame in a packet | What the second set of envelopes looks like, byte by byte -->
In the server's data center the last stretch is a tunnel: the machine at the entrance (10.30.0.11) puts the whole frame into a UDP packet for the machine on which the web server runs (10.30.0.12). The routers between them see only the outer addresses.

![All 160 bytes of the VXLAN frame in rows of 16. The first 50 belong to the tunnel, then follow the 110 bytes of the inner frame](./figures/tunnel-bytes.svg)
*Figure 18: The courier's box around the bag. Pink is new, everything from byte 50 on is the frame from behind router 14. Printed by `capture.py hex`, without the CRC.*

| Bytes | Field | Value here |
|---|---|---|
| 0 to 13 | outer Ethernet | next card `...42`, IPv4 follows |
| 14 to 33 | outer IP | `0092` = 146 bytes, TTL 64, `11` = 17 = UDP, 10.30.0.11 to 10.30.0.12 |
| 34 to 35 | UDP source port | `c447` = 50247, computed from the inner addresses and ports |
| 36 to 37 | UDP destination port | `12b5` = 4789 = VXLAN |
| 38 to 39 | UDP length | `007e` = 126 = 8 + 8 + 110 |
| 40 to 41 | UDP checksum | `0000` = not used |
| 42 to 49 | VXLAN | `08` = the number is valid, `00002a` = network 42, the rest reserved |
| 50 to 159 | the inner frame | without its old CRC |

- **Where the 50 bytes come from.** The frame grows from 114 to 164 bytes, by 20 + 8 + 8 and one more Ethernet header of 14. Which one you call new depends on where you stand: for the MTU the outer Ethernet header doesn't count, but the inner one does.
- **The source port is a trick.** Between the same two machines all tunnel packets would look like one connection, and routers that spread load by addresses and ports would send all of it over one path. So the sender computes a port number from the inner addresses and ports. Each inner connection keeps its path, and many connections use many paths. [[14]](#r14)

<a id="tu-18"></a>
## `TU-18` Tunnel Checksums & Offload
<!-- Tunnels |  | Why one mark about the checksum isn't enough when there are two of them -->
A packet in a tunnel has an inner and an outer checksum. The kernel notes on each packet how far the work on "the checksum" has come, in one field called `ip_summed`. [[37]](#r37) With two sets of headers, everybody who reads the field has to know which set is meant.

| Mark on the packet | Means |
|---|---|
| `CHECKSUM_PARTIAL` | on the way out: the card shall finish it |
| `CHECKSUM_UNNECESSARY` | on the way in: the card has checked it, it's right |
| `CHECKSUM_NONE` | on the way in: nobody has confirmed it. The kernel has to check |
| `CHECKSUM_COMPLETE` | on the way in: the card has added up the whole packet, the kernel compares |

- **Outer UDP checksum**: over IPv4 a sender may switch it off by writing `0000`. A computed checksum that happens to be 0 is sent as `ffff`, so the two can't be confused. The VXLAN standard recommends 0, because the inner packet has its own, and a receiver must accept it. [[14]](#r14)[[31]](#r31)
- **Cutting needs both sets too.** A card can only do TSO for a tunnel if it knows how to repeat the outer and the inner headers on every piece (`ethtool -k eth0 | grep udp_tnl` shows it). If it can't, the kernel cuts in software. [[7]](#r7) That's why a tunnel can cost a server far more work than its 50 bytes suggest.
- **The rule**: whoever changes a header decides by the header itself whether its checksum is in use. A mark from another layer can be about another envelope. [[21]](#r21)

<a id="rc-19"></a>
## `RC-19` Kubernetes: 63 Seconds to Connect
<!-- Real Cases | Three failures in one header | How a switched-off checksum was switched on by accident -->
**What people saw.** On March 9, 2020 a user of Kubernetes, a system that runs programs on many servers, reported a strange delay. A request to a service was answered at once if the program ran on the same server. If it ran on the other one, the connection took 63 seconds. The report shows the reason for this number: the first packet of the connection, the SYN, was sent again after 1, 2, 4, 8, 16 and 32 seconds. Only the seventh got an answer. [[19]](#r19)

![A time axis of 63 seconds. Six red dots at 0, 1, 3, 7, 15 and 31 seconds are attempts that were thrown away. The green one at 63 seconds arrives](./figures/sixty-three.svg)
*Figure 19: The delay is made of waiting, not of work. Times from the report.*

**What happened inside.** The packets for the other server went through a VXLAN tunnel, and two mistakes met:

1. **Kubernetes rewrote the packet twice.** It marks packets whose sender address has to be replaced. The kernel uses the same packet object for the outer packet, with the mark still on it. So the address translation ran a second time, over the tunnel's own UDP header, and gave it a new random source port. [[20]](#r20)
2. **The kernel repaired a checksum that wasn't in use.** The outer field said `0000`, not used. But the mark `CHECKSUM_PARTIAL`, which was about the inner packet, made the code believe that there was something to update. It wrote a number into the field, and a wrong one. [[21]](#r21)

The line that decided it, from Linux 5.6: [[25]](#r25)

```c
do_csum = hdr->check || skb->ip_summed == CHECKSUM_PARTIAL;     /* before */
!!hdr->check                                                    /* after: only the field itself decides */
```

`nat.py` follows this code with the frame of this page. If the outer address stays the same, the arithmetic turns `0000` into `ffff`, a value that we computed from the code and that no report names. [[26]](#r26) It means "please check me":

```text
$ python3 nat.py
before NAT           0000 not used, accepted
after NAT, old code  ffff WRONG, 8891 would be right, dropped
after NAT, new code  0000 not used, accepted
waits before the seventh SYN: 1 + 2 + 4 + 8 + 16 + 32 = 63 s
```

A participant found that the packets did arrive at the other server and were dropped by its tunnel interface, most likely because of this checksum. [[19]](#r19)

**What was changed.** The kernel patch is dated April 21, 2020. Kubernetes merged its own repair on June 16: it removes the mark before it rewrites the address, so the tunnel's packet is left alone. Until then people switched the checksum work of the card off (`ethtool -K flannel.1 tx-checksum-ip-generic off`). Each of the two repairs alone ends the bad checksum, says the author of the second. Kubernetes removed the double rewriting all the same: it was superfluous, and not everybody can easily upgrade the kernel. During the review a tester reported a delay of 1 second with a newer kernel and a first version of the change, which didn't remove the mark. The report doesn't explain that second. [[20]](#r20) Why the seventh attempt got through was asked in the report, and we found no answer there.

**The rule** is older than all of this. The description of NAT from 2001 says that a UDP checksum of 0 should be left alone. [[32]](#r32)

In the language of the scene: on the courier's box stood "sum not filled in". A clerk read a remark that was meant for the envelope inside, wrote a wrong sum on the box, and the far end threw the box away.

<a id="rc-20"></a>
## `RC-20` Cloudflare: The Card That Went to the Wrong Server
<!-- Real Cases |  | How tunnel users lost their connections because of a load balancer -->
**What people saw.** In a report of February 4, 2015, Cloudflare wrote that "last week" a very small number of users couldn't reach its services: those with IP tunnels, mostly IPv6 carried inside IPv4. [[27]](#r27)

**What happened inside.** With a tunnel, the largest packet is smaller than 1,500 bytes. A router that can't pass a packet sends a card back, an ICMP message with the right limit. Cloudflare had just extended a scheme in which a router spreads connections over many servers. It chooses the server by a number computed from the addresses and ports. The card has no ports, and it comes from the address of a router on the way. So it was sometimes given to another server than the one that had sent the large packet.

```mermaid
sequenceDiagram
    participant S as Server 7
    participant B as Cloudflare router
    participant T as Tunnel entrance
    participant O as Server 3
    S->>B: full packet
    B->>T: full packet
    Note over T: too large with<br/>its second envelope
    T->>B: ICMP: too big,<br/>here is the limit
    B->>O: chosen by the<br/>addresses alone
    Note over O: knows nothing<br/>of this connection
    Note over S: never hears of it
```
*Figure 20: The message is sent, arrives in the right building, and is given to the wrong person. The server numbers are examples.*

**What was changed.** First a workaround: all IPv6 paths got an MTU of 1,280, the smallest that IPv6 allows, so no packet needed the card any more. For IPv4 they switched on a method in which TCP itself tries smaller packets when large ones vanish. Then they wrote a small program that repeats each such ICMP message to all servers. When the report was published, on February 4, it was being rolled out.

In the language of the scene: the station did send the card "too heavy", but it was put on the desk of somebody who had sent nothing.

<a id="rc-21"></a>
## `RC-21` Twitter: Damaged Data with a Correct Receipt
<!-- Real Cases |  | How a virtual cable told the kernel that broken packets had been checked -->
**What people saw.** One weekend in November (2015, judging by the date of the patch), engineers of many services at Twitter were called. Applications showed impossible errors, such as strange characters in texts and missing fields. After a day the errors were traced to certain racks. Without those racks, they were gone. [[28]](#r28)

**What happened inside.** Some network switches damaged packets, on some of them as many as about 10 %. That alone should have been harmless: the TCP checksum catches nearly all of it, and in tests on ordinary servers it did. But the affected programs ran in containers. A container gets its packets over `veth`, a virtual cable inside the kernel. Its code did this:

```mermaid
flowchart LR
    A["Switch<br/>damages bytes"] --> B["Network card<br/>checksum wrong:<br/>CHECKSUM_NONE"]
    B --> C["veth<br/>NONE becomes<br/>UNNECESSARY"]
    C --> D["TCP in the container<br/>doesn't check"]
    D --> E["Program reads<br/>damaged data"]
```
*Figure 21: The third box turns "nobody has confirmed it" into "it's right".*

The authors believe that it was meant to save work for packets between two containers on one machine, which never touch a real cable. For those it did nothing, because they carry another mark, `CHECKSUM_PARTIAL`. It applied to packets from outside instead. [[29]](#r29)

**What was changed.** The patch, dated December 18, 2015, takes these lines out of the driver. [[29]](#r29) Twitter had already protected its own servers by switching the receive checksum offload off on veth devices. One of the two authors concluded that a program shouldn't rely on the TCP checksum alone, and should attach a stronger one such as CRC32C, or encrypt. [[30]](#r30)

In the language of the scene: the mail room in Oslo stamped "contents checked" on envelopes that arrived torn.

# Build your own
You write Rita's three envelopes, Karl's station and the courier's box yourself: 5 small files, `step1.py` to `step5.py`, each imports the one before it. Save all of them in one folder and run them there. Python is enough, and nothing is sent, so nothing can break.

<a id="by-22"></a>
## `BY-22` Wrap a Request
<!-- Build Your Own | Five steps in Python | Three headers in 30 lines, then their checksums -->
**Step 1: three envelopes.** `struct.pack` writes numbers as bytes. The `!` means big end first, `B` is one byte, `H` two, `I` four.

```python
# Step 1: put 44 bytes of text into three wrappers, checksums still empty.
# Run: python3 step1.py
import struct
from socket import inet_aton

DATA = b"GET / HTTP/1.1\r\nHost: www.photos.example\r\n\r\n"
CLIENT, SERVER = "192.0.2.10", "198.51.100.80"
LAPTOP, ROUTER1 = "00005e005310", "00005e005301"          # MAC addresses in hex


def tcp(data):
    ports_and_numbers = struct.pack("!HHII", 51000, 80, 0x3A7F10C5, 0xC1E60B53)
    rest = struct.pack("!BBHHH", 0x80, 0x18, 502, 0, 0)     # length, flags, window, checksum
    clocks = struct.pack("!BBBBII", 1, 1, 8, 10, 0x0A3C5ED8, 0x7B20F4A8)
    return ports_and_numbers + rest + clocks + data


def ip(segment, source=CLIENT, target=SERVER, ttl=64, protocol=6):
    first = struct.pack("!BBHHH", 0x45, 0, 20 + len(segment), 0x5B23, 0x4000)
    return first + struct.pack("!BBH", ttl, protocol, 0) + inet_aton(source) + inet_aton(target) + segment


def ethernet(packet, target=ROUTER1, source=LAPTOP):
    return bytes.fromhex(target + source) + struct.pack("!H", 0x0800) + packet


if __name__ == "__main__":
    segment = tcp(DATA)
    packet = ip(segment)
    frame = ethernet(packet)
    for name, thing in ("data", DATA), ("+ TCP", segment), ("+ IP", packet), ("+ Ethernet", frame):
        print(f"{name:11}{len(thing):4} bytes, starts with {thing[:8].hex(' ')}")
```

```text
$ python3 step1.py
data         44 bytes, starts with 47 45 54 20 2f 20 48 54
+ TCP        76 bytes, starts with c7 38 00 50 3a 7f 10 c5
+ IP         96 bytes, starts with 45 00 00 60 5b 23 40 00
+ Ethernet  110 bytes, starts with 00 00 5e 00 53 01 00 00
```

Compare with the weights of Level 1: 32, 20, 14. The checksums are still 0, and no kernel would accept this.

**Step 2: the check values.** `ones_sum` is the sum from [PA-13](#pa-13). The TCP checksum also covers the two addresses, so that a packet delivered to the wrong machine is noticed. The CRC goes to the end.

```python
# Step 2: fill in the three check values, then print every byte.
# Run: python3 step2.py
import zlib
from step1 import *


def ones_sum(data):
    data += b"\0" * (len(data) % 2)                        # an odd byte gets a zero behind it
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)           # the carry comes back in at the bottom
    return total


def put(data, at, value):
    return data[:at] + struct.pack("!H", value) + data[at + 2:]


def pseudo(packet):                                        # what TCP checks besides its own bytes
    return packet[12:20] + struct.pack("!HH", packet[9], len(packet) - 20)


def fill(packet):
    if packet[9] == 6:                                     # TCP
        packet = put(packet, 36, 0)                        # the field itself counts as zero
        packet = put(packet, 36, ones_sum(pseudo(packet) + packet[20:]) ^ 0xFFFF)
    packet = put(packet, 10, 0)
    return put(packet, 10, ones_sum(packet[:20]) ^ 0xFFFF)


def crc(frame):
    return frame + struct.pack("<I", zlib.crc32(frame))


def dump(data):
    for at in range(0, len(data), 16):
        row = data[at:at + 16]
        print(f"  {at:03d}  {row.hex(' ', 2):39}  {''.join(chr(b) if 32 <= b < 127 else '.' for b in row)}")


REQUEST = fill(ip(tcp(DATA)))
FRAME = crc(ethernet(REQUEST))

if __name__ == "__main__":
    print(f"IP checksum {REQUEST[10:12].hex()}, TCP checksum {REQUEST[36:38].hex()}, CRC {FRAME[-4:].hex()}, {len(FRAME)} bytes")
    dump(FRAME)
```

```text
$ python3 step2.py
IP checksum f2e6, TCP checksum 2edf, CRC e00e990c, 114 bytes
  000  0000 5e00 5301 0000 5e00 5310 0800 4500  ..^.S...^.S...E.
  016  0060 5b23 4000 4006 f2e6 c000 020a c633  .`[#@.@........3
  032  6450 c738 0050 3a7f 10c5 c1e6 0b53 8018  dP.8.P:......S..
  048  01f6 2edf 0000 0101 080a 0a3c 5ed8 7b20  ...........<^.{
  064  f4a8 4745 5420 2f20 4854 5450 2f31 2e31  ..GET / HTTP/1.1
  080  0d0a 486f 7374 3a20 7777 772e 7068 6f74  ..Host: www.phot
  096  6f73 2e65 7861 6d70 6c65 0d0a 0d0a e00e  os.example......
  112  990c                                     ..
```

`f2e6` is the value computed by hand, and tcpdump called `2edf` correct. On the right you can read the request.

<a id="by-23"></a>
## `BY-23` Unwrap & Forward
<!-- Build Your Own |  | The receiver, a router, and a wrong bit that only one check finds -->
**Step 3: the receiver.** It follows the chain: EtherType, length, protocol, port. It compares every length in a header with what has really arrived before it uses it. `flip` turns one bit around for the test.

```python
# Step 3: the receiver. Each header says what comes next and how long it is.
# Run: python3 step3.py, or python3 step3.py bit, or python3 step3.py long
import sys
from step2 import *


def flip(data, at, mask=0x01):
    return data[:at] + bytes([data[at] ^ mask]) + data[at + 1:]


def unwrap(frame):
    seen = []
    seen.append("CRC " + ("ok" if crc(frame[:-4]) == frame else "WRONG"))
    kind, packet = frame[12:14].hex(), frame[14:-4]
    if kind != "0800":
        return seen + [f"EtherType {kind}: not for me"], b""
    head = (packet[0] & 15) * 4                            # length of the IP header
    total = int.from_bytes(packet[2:4], "big")             # a claim of the sender
    if not 20 <= head <= total - 20 <= len(packet) - 20:
        return seen + [f"IP says {total} bytes, {len(packet)} arrived: thrown away"], b""
    packet = packet[:total]                                # cut off padding
    seen.append("IP checksum " + ("ok" if ones_sum(packet[:head]) == 0xFFFF else "WRONG"))
    if packet[9] != 6:
        return seen + [f"protocol {packet[9]}: not TCP"], b""
    segment = packet[head:]
    seen.append("TCP checksum " + ("ok" if ones_sum(pseudo(packet) + segment) == 0xFFFF else "WRONG"))
    start = (segment[12] >> 4) * 4                         # length of the TCP header
    if not 20 <= start <= len(segment):
        return seen + [f"TCP header of {start} bytes: thrown away"], b""
    return seen + [f"port {int.from_bytes(segment[2:4], 'big')}"], segment[start:]


if __name__ == "__main__":
    frame = flip(FRAME, 70) if "bit" in sys.argv else FRAME
    if "long" in sys.argv:                                 # a sender that claims 1,500 bytes, with a right checksum
        frame = crc(ethernet(fill(put(REQUEST, 2, 1500))))
    seen, data = unwrap(frame)
    print(", ".join(seen))
    print(data)
```

```text
$ python3 step3.py
CRC ok, IP checksum ok, TCP checksum ok, port 80
b'GET / HTTP/1.1\r\nHost: www.photos.example\r\n\r\n'
```

```text
$ python3 step3.py bit
CRC WRONG, IP checksum ok, TCP checksum WRONG, port 80
b'GET . HTTP/1.1\r\nHost: www.photos.example\r\n\r\n'
```

**The first thing broken**: one wrong bit on the cable made `/` a `.`. Two of three checks see it. The IP checksum doesn't, because it covers only its own header. A real card would have thrown the frame away at the CRC.

**A lie about the length.** Here a sender claims 1,500 bytes and computes a correct checksum for its claim:

```text
$ python3 step3.py long
CRC ok, IP says 1500 bytes, 96 arrived: thrown away
b''
```

Without the comparison a program in C would read 1,404 bytes of somebody else's memory. The toy checks IPv4 and TCP only, and it doesn't put fragments together.

**Step 4: the router.** It patches the checksum instead of computing it, and the `assert` proves that both ways give the same.

```python
# Step 4: a router. New Ethernet header, TTL minus 1, checksum patched, nothing else.
# Run: python3 step4.py, or python3 step4.py bit
from step3 import *


def router(frame, target, source):
    packet = frame[14:-4]
    old, check = struct.unpack("!HH", packet[8:12])        # TTL and protocol, checksum
    if old >> 8 <= 1:
        raise SystemExit("TTL is used up, packet thrown away")
    new = old - 0x0100
    patched = ones_sum(struct.pack("!HHH", check ^ 0xFFFF, old ^ 0xFFFF, new)) ^ 0xFFFF
    packet = put(put(packet, 8, new), 10, patched)
    assert packet == fill(packet)                          # as if computed from scratch
    return crc(ethernet(packet, target, source))


def travel(frame, routers=14):
    for n in range(1, routers + 1):                        # the MACs of the toy count up: 21 to 22, 23 to 24 ...
        frame = router(frame, f"00005e0053{0x20 + 2 * n:02x}", f"00005e0053{0x1F + 2 * n:02x}")
        yield n, frame


if __name__ == "__main__":
    print("behind       to            from          TTL  IP check  TCP check  CRC")
    for n, frame in [(0, FRAME)] + list(travel(FRAME)):
        if n in (0, 1, 2, 14):
            print(f"router {n:2}    {frame[:6].hex()}  {frame[6:12].hex()}  {frame[22]:3}  {frame[24:26].hex()}"
                  f"      {frame[50:52].hex()}       {frame[-4:].hex()}")
    if "bit" in sys.argv:
        print("a bit flips in the memory of router 3, before it computes the new CRC:")
        *_, (_, third) = travel(FRAME, 3)
        broken = crc(flip(third, 70)[:-4])
        print(", ".join(unwrap(broken)[0]))
```

```text
$ python3 step4.py bit
behind       to            from          TTL  IP check  TCP check  CRC
router  0    00005e005301  00005e005310   64  f2e6      2edf       e00e990c
router  1    00005e005322  00005e005321   63  f3e6      2edf       a915b3f7
router  2    00005e005324  00005e005323   62  f4e6      2edf       3c010248
router 14    00005e00533c  00005e00533b   50  00e7      2edf       162119fd
a bit flips in the memory of router 3, before it computes the new CRC:
CRC ok, IP checksum ok, TCP checksum WRONG, port 80
```

Row "router 0" is the laptop itself. Follow the columns: `to`, `from` and CRC are new each time, the IP check grows by `0100`, and the TCP check never changes. For router 14 the sum passes `ffff`: f2e6 + 0e00 = 1 00e6, and the overflow comes back in: `00e7`.

**The second thing broken** is in the last line. If the bit flips inside a router, the CRC is computed afterwards, over the damaged bytes, and it's right. Only the TCP checksum still notices.

<a id="by-24"></a>
## `BY-24` Add a Tunnel
<!-- Build Your Own |  | Why ping works and the download hangs -->
**Step 5: the courier's box and the scale.** `vxlan` puts the whole frame into a UDP packet. `cable` is the scale.

```python
# Step 5: a VXLAN tunnel around the frame, and a cable that takes 1500 bytes.
# Run: python3 step5.py, or python3 step5.py 1450
from step4 import *

EDGE, HOST = "10.30.0.11", "10.30.0.12"                    # the two ends of the tunnel


def vxlan(frame, network=42):
    inner = frame[:-4]                                     # the old CRC stays behind
    flow = inner[26:38]                                    # both addresses and ports: the same for a whole connection
    source_port = 49152 + zlib.crc32(flow) % 16384
    header = struct.pack("!II", 0x08000000, network << 8)
    udp = struct.pack("!HHHH", source_port, 4789, 16 + len(inner), 0)   # checksum 0 = not used
    return fill(ip(udp + header + inner, EDGE, HOST, protocol=17))


def cable(packet, mtu=1500):                               # never cuts a packet in two
    return "passes" if len(packet) <= mtu else f"DROPPED, {len(packet) - mtu} too many"


if __name__ == "__main__":
    inner_mtu = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    full = min(inner_mtu, 1500)
    ports = {vxlan(crc(ethernet(ip(tcp(b"x" * n)))))[20:22] for n in (1, 44, 1448)}
    assert len(ports) == 1                                 # one connection, one path
    print(f"inner MTU {inner_mtu}")
    for name, size in ("ping", 84), ("handshake", 60), ("the request", 96), ("full packet of the answer", full):
        packet = ip(b"x" * (size - 20))
        outer = vxlan(crc(ethernet(packet)))
        print(f"{name:26}{size:5} inside {len(outer):5} outside  {cable(outer)}")
```

```text
$ python3 step5.py
inner MTU 1500
ping                         84 inside   134 outside  passes
handshake                    60 inside   110 outside  passes
the request                  96 inside   146 outside  passes
full packet of the answer  1500 inside  1550 outside  DROPPED, 50 too many
```

Everything that a person tries first passes: the ping, the opening of the connection, the request. The first full packet of the answer doesn't. The connection opens, and the page never comes. The toy's cable never cuts a packet in two. A real one might, if the outer packet allows it ([CO-09](#co-09)).

```text
$ python3 step5.py 1450
inner MTU 1450
ping                         84 inside   134 outside  passes
handshake                    60 inside   110 outside  passes
the request                  96 inside   146 outside  passes
full packet of the answer  1450 inside  1500 outside  passes
```

With the lower limit inside, the full packet is exactly 1,500 bytes outside.

The other programs of this page: `rates.py` (cost), `walk.py` (times), `capture.py` (tcpdump), `hops.py` (switch, router, NAT), `nat.py` (the 63 seconds) and `answers.py` (the exercises).

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | From one row of a table to a damage that nobody notices -->
**1. Easy.** A game sends 10 bytes per packet, with TCP and its 32-byte header over IPv4. How many bytes are on the cable, and which share is useful?

<details><summary>Answer</summary>

```text
$ python3 answers.py 1
packet 62, frame 80, wire 100, useful 10%
```

10 + 52 = 62, + 18 = 80, + 20 = 100. Nine of ten bytes are wrapping. Real games send UDP with 8 bytes instead of 32, and get 10 / 84 = 12 %, because the frame then falls to the smallest size of 64.

</details>

**2. Easy.** Change one letter of the request. Which of the three check values change?

<details><summary>Answer</summary>

```text
$ python3 answers.py 2
IP checksum  f2e6      -> f2e6     the same
TCP checksum 2edf      -> 25df     changed
CRC          e00e990c  -> c0d57d71 changed
```

Here `GET` became `PET`. The IP checksum covers only the 20 bytes of its header, and nothing changed there.

</details>

**3. Medium.** A program forgets `htons`. At which port does the server see a connection meant for 8080? Which port would arrive correctly?

<details><summary>Answer</summary>

```text
$ python3 answers.py 3
80 arrives as 20480
443 arrives as 47873
8080 arrives as 36895
257 arrives as 257
```

8080 is `1f90`, and `901f` is 36,895. A port whose two bytes are equal survives the mistake, such as 257 = `0101`.

</details>

**4. Hard.** Damage the request inside a router so that all three checks still say "ok".

<details><summary>Answer</summary>

```text
$ python3 answers.py 4
CRC ok, IP checksum ok, TCP checksum ok, port 80
b'T GE/ HTTP/1.1'
```

The two pairs `GE` and `T `, bytes 66 to 69 of the frame, changed places. A sum doesn't depend on the order, so the TCP checksum stays the same, and the router has computed a new CRC over the result.

</details>

**5. Hard.** A container network uses VXLAN, and its packets cross a WireGuard link over IPv4 with an MTU of 1,500. Which MTU must the containers have, and what does a full packet still carry?

<details><summary>Answer</summary>

```text
$ python3 answers.py 5
inner MTU 1390, data 1338, useful 87.0%, lost against no tunnel 110 bytes per packet
```

1,500 - 60 - 50 = 1,390, minus 52 = 1,338. If WireGuard keeps its default of 1420, it's 1,420 - 50 = 1,370.

</details>

<details><summary>The program that computes the five answers</summary>

```python
# The answers to the exercises, computed. Run: python3 answers.py 1 (to 5)
from step5 import *


def one():
    data = 10
    packet = data + 32 + 20
    wire = max(64, packet + 18) + 20
    print(f"packet {packet}, frame {packet + 18}, wire {wire}, useful {data / wire:.0%}")


def two():
    other = crc(ethernet(fill(ip(tcp(DATA.replace(b"GET", b"PET"))))))
    for name, at, size in ("IP checksum", 24, 2), ("TCP checksum", 50, 2), ("CRC", -4, 4):
        old, new = (f[at:][:size].hex() for f in (FRAME, other))
        print(f"{name:13}{old:9} -> {new:9}{'changed' if old != new else 'the same'}")


def three():
    for port in 80, 443, 8080, 257:
        print(port, "arrives as", int.from_bytes(port.to_bytes(2, "little"), "big"))


def four():
    swapped = bytearray(FRAME[:-4])
    swapped[66:68], swapped[68:70] = swapped[68:70], swapped[66:68]
    seen, data = unwrap(crc(bytes(swapped)))               # a router with bad memory computes a new CRC
    print(", ".join(seen))
    print(data[:14])


def five():
    outer_payload = 1500 - 60                              # WireGuard over IPv4
    inner_mtu = outer_payload - 50                         # VXLAN inside it
    data = inner_mtu - 52
    print(f"inner MTU {inner_mtu}, data {data}, useful {data / 1538:.1%}, lost against no tunnel {1448 - data} bytes per packet")


[one, two, three, four, five][int(sys.argv[1]) - 1]()
```

</details>

# Reference
For looking up: what people get wrong, every size and formula, and the sources.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right -->
| People say | In fact |
|---|---|
| "Our MTU must be 64 KB, tcpdump shows it" | the capture was taken before the card cut the packet ([KE-15](#ke-15)) |
| "tcpdump says bad checksum, so the network is broken" | on the sender the card hasn't filled it in yet. On the receiver it would be a real sign |
| "The frame is addressed to the server" | to the next router. Only the IP address is the server's |
| "Ping works, so the tunnel works" | a ping of 84 bytes fits nearly everywhere. Test with `-M do -s 1472` |
| "Ethernet has a CRC, so data can't be damaged" | each router removes the CRC. It can damage bytes and compute a correct new one |
| "Jumbo frames make the network six times faster" | they win 4.9 points of goodput. A sixth is the number of packets |
| "A tunnel hides my traffic" | only one with encryption. VXLAN and GRE are readable for everybody on the way |
| "Port 443 means HTTPS" | it's a habit. Any program can use it |

<a id="rf-27"></a>
## `RF-27` Header Sizes
<!-- Reference |  | Every common header with its smallest, usual and largest size -->
Look up the size here, then use the formulas below it.

| Header | Smallest | Usual | Largest | What makes it grow |
|---|---:|---:|---:|---|
| Ethernet, with CRC | 18 | 18 | 22 or 26 | one or two VLAN tags of 4 bytes |
| IPv4 | 20 | 20 | 60 | options, almost never used |
| IPv6 | 40 | 40 | no fixed limit | extension headers |
| TCP | 20 | 32 | 60 | options, at most 40 bytes |
| UDP | 8 | 8 | 8 | nothing |
| GRE | 4 | 4 | 16 | checksum, key, sequence number |
| VXLAN | 8 | 8 | 8 | nothing |
| WireGuard data, with proof | 32 | 32 | 32 | filling is extra |
| TLS 1.3 record, with proof | 22 | 22 | | 5 + 1 + 16, for up to 16 KB of data |

| To compute | Formula |
|---|---|
| Bytes on the cable | max(64, data + headers + 18) + 20 |
| Goodput | data / bytes on the cable |
| Packets per second | bits per second / (8 × bytes on the cable) |
| Inner MTU | MTU of the cable - bytes that the tunnel adds |
| Largest TCP data with timestamps | MTU - 52 over IPv4, MTU - 72 over IPv6 |

| Term | Meaning |
|---|---|
| Segment, packet, frame | the TCP, IP and Ethernet view of the same bytes |
| Offload | work of the kernel that the card does instead |
| ICMP | the messages of the network about itself, such as "too big" |
| NAT | rewriting of addresses and ports on the way |

Sources: [[3]](#r3)[[4]](#r4)[[14]](#r14)[[15]](#r15)[[18]](#r18)

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | IEEE 802.3, *Ethernet*: frame format, preamble, gap, smallest frame | `lit` |
| <a id="r2"></a>2 | RFC 9542, *IANA Considerations and IETF Protocol and Documentation Usage for IEEE 802 Parameters*, 2024 [link](https://www.rfc-editor.org/rfc/rfc9542.txt) | `read` |
| <a id="r3"></a>3 | RFC 791, *Internet Protocol*, 1981 [link](https://www.rfc-editor.org/rfc/rfc791.txt) | `read` |
| <a id="r4"></a>4 | RFC 9293, *Transmission Control Protocol*, 2022 [link](https://www.rfc-editor.org/rfc/rfc9293.txt) | `read` |
| <a id="r5"></a>5 | Linux 6.18, `include/linux/netdevice.h`: `LL_MAX_HEADER` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/netdevice.h) | `read` |
| <a id="r6"></a>6 | Linux 6.18, `include/net/tcp.h`: `MAX_TCP_HEADER` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/tcp.h) | `read` |
| <a id="r7"></a>7 | Linux 6.18, `Documentation/networking/segmentation-offloads.rst` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/segmentation-offloads.rst) | `read` |
| <a id="r8"></a>8 | Linux 6.18, `net/core/dev.c`: default limits of a new device [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/core/dev.c) | `read` |
| <a id="r9"></a>9 | Corbet, "Going big with TCP packets", *LWN.net*, 2022 [link](https://lwn.net/Articles/884104/) | `read` |
| <a id="r10"></a>10 | Kernel Newbies, *Linux 5.19*: TCPv6 segments larger than 64 KB [link](https://kernelnewbies.org/Linux_5.19) | `read` |
| <a id="r11"></a>11 | Kernel Newbies, *Linux 6.3*: IPv4 BIG TCP [link](https://kernelnewbies.org/Linux_6.3) | `read` |
| <a id="r12"></a>12 | Linux 6.18, `net/ipv4/tcp_output.c`: `tcp_tso_autosize` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_output.c) | `read` |
| <a id="r13"></a>13 | RFC 1624, *Computation of the Internet Checksum via Incremental Update*, 1994 [link](https://www.rfc-editor.org/rfc/rfc1624.txt) | `read` |
| <a id="r14"></a>14 | RFC 7348, *Virtual eXtensible Local Area Network (VXLAN)*, 2014 [link](https://www.rfc-editor.org/rfc/rfc7348.txt) | `read` |
| <a id="r15"></a>15 | Linux 6.18, `drivers/net/wireguard/device.c`: overhead and MTU [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/net/wireguard/device.c) | `read` |
| <a id="r16"></a>16 | RFC 4106, *The Use of Galois/Counter Mode (GCM) in IPsec Encapsulating Security Payload (ESP)*, 2005 [link](https://www.rfc-editor.org/rfc/rfc4106.txt) | `read` |
| <a id="r17"></a>17 | Linux 6.18, `include/net/ip.h`: `ip_decrease_ttl` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/ip.h) | `read` |
| <a id="r18"></a>18 | RFC 8200, *Internet Protocol, Version 6*, 2017 [link](https://www.rfc-editor.org/rfc/rfc8200.txt) | `read` |
| <a id="r19"></a>19 | Kubernetes issue 88986, "Bare Metal K8S 63 Second Service Routing Delay", 2020 [link](https://github.com/kubernetes/kubernetes/issues/88986) | `read` |
| <a id="r20"></a>20 | Winship, Kubernetes pull request 92035, "unmark packets before masquerading them", 2020 [link](https://github.com/kubernetes/kubernetes/pull/92035) | `read` |
| <a id="r21"></a>21 | Nault, Linux commit ea64d8d6c675, "netfilter: nat: never update the UDP checksum when it's 0", 2020 [link](https://github.com/torvalds/linux/commit/ea64d8d6c675c0bb712689b13810301de9d8f77a.patch) | `read` |
| <a id="r22"></a>22 | iputils, *ping(8)* manual page: `-M`, `-s` [link](https://man7.org/linux/man-pages/man8/ping.8.html) | `read` |
| <a id="r23"></a>23 | iproute2, *ip-link(8)* manual page: VXLAN type [link](https://man7.org/linux/man-pages/man8/ip-link.8.html) | `read` |
| <a id="r24"></a>24 | RFC 894, *A Standard for the Transmission of IP Datagrams over Ethernet Networks*, 1984 [link](https://www.rfc-editor.org/rfc/rfc894.txt) | `read` |
| <a id="r25"></a>25 | Linux 5.6, `net/netfilter/nf_nat_proto.c`: `udp_manip_pkt` [link](https://raw.githubusercontent.com/torvalds/linux/v5.6/net/netfilter/nf_nat_proto.c) | `read` |
| <a id="r26"></a>26 | Linux 5.6, `net/core/utils.c`: `inet_proto_csum_replace4` [link](https://raw.githubusercontent.com/torvalds/linux/v5.6/net/core/utils.c) | `read` |
| <a id="r27"></a>27 | Majkowski, "Path MTU discovery in practice", *Cloudflare Blog*, 2015 [link](https://blog.cloudflare.com/path-mtu-discovery-in-practice/) | `read` |
| <a id="r28"></a>28 | Pandurangan, "Linux kernel bug delivers corrupt TCP/IP data to Mesos, Kubernetes, Docker containers", 2016 [link](https://tech.vijayp.ca/linux-kernel-bug-delivers-corrupt-tcp-ip-data-to-mesos-kubernetes-docker-containers-4986f88f7a19) | `read` |
| <a id="r29"></a>29 | Pandurangan, Jones, Linux commit ce8c839b74e3, "veth: don't modify ip_summed", 2015 [link](https://github.com/torvalds/linux/commit/ce8c839b74e3017996fad4e1b7ba2e2625ede82f.patch) | `read` |
| <a id="r30"></a>30 | Jones, "Corrupt data over TCP: It was a kernel bug!", 2016 [link](https://www.evanjones.ca/checksum-failure-is-a-kernel-bug.html) | `read` |
| <a id="r31"></a>31 | RFC 768, *User Datagram Protocol*, 1980 [link](https://www.rfc-editor.org/rfc/rfc768.txt) | `read` |
| <a id="r32"></a>32 | RFC 3022, *Traditional IP Network Address Translator (Traditional NAT)*, 2001: section 4.1 [link](https://www.rfc-editor.org/rfc/rfc3022.txt) | `read` |
| <a id="r33"></a>33 | Linux 6.18, `include/linux/if_vlan.h`: a tag of 4 bytes, the payload stays 1,500 [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/if_vlan.h) | `read` |
| <a id="r34"></a>34 | Linux 6.18, `drivers/net/vxlan/vxlan_core.c`: `vxlan_change_mtu` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/net/vxlan/vxlan_core.c) | `read` |
| <a id="r35"></a>35 | *iptables-extensions(8)* manual page: `TCPMSS` [link](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html) | `read` |
| <a id="r36"></a>36 | Linux 6.18, `drivers/net/wireguard/messages.h`: `__le32`, `__le64` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/net/wireguard/messages.h) | `read` |
| <a id="r37"></a>37 | Linux 6.18, `include/linux/skbuff.h`: the values of `ip_summed` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/skbuff.h) | `read` |
| <a id="r38"></a>38 | RFC 2516, *A Method for Transmitting PPP Over Ethernet (PPPoE)*, 1999 [link](https://www.rfc-editor.org/rfc/rfc2516.txt) | `read` |
| <a id="r39"></a>39 | RFC 2544, *Benchmarking Methodology for Network Interconnect Devices*, 1999: appendix B, preamble 64 bits, gap 96 bits [link](https://www.rfc-editor.org/rfc/rfc2544.txt) | `read` |
| <a id="r40"></a>40 | Linux 6.18, `drivers/net/wireguard/send.c`: `calculate_skb_padding` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/net/wireguard/send.c) | `read` |
