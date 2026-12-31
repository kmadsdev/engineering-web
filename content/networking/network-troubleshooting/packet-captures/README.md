<!-- NW-11.82 | deep | M -->
# Packet Captures (tcpdump, Wireshark)
`NW-11.82` [Networking](../../README.md) › Traffic Delivery › Network Troubleshooting · about 59 minutes

A packet capture is a list of everything that passed one point of a network, with the time of each piece. When two sides quarrel about who is slow or who lost something, it's the witness that belongs to neither. After this page you can choose the place for a capture, read its lines, compare two of them, tell its own mistakes from the network's, and write a program that does all this.

**Needs**: [Packet Encapsulation](../../network-models/packet-encapsulation/README.md), [Three-Way Handshake](../../tcp/three-way-handshake/README.md), [Retransmission](../../tcp/retransmission/README.md). **Leads to**: [Connection Tables (ss, netstat)](../connection-tables/README.md), [Request Timing (curl)](../request-timing/README.md), [Flow Logs](../flow-logs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 7 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Milk Cans & Two Notebooks</a></td><td>Why two honest people quarrel for three weeks, and what ends it</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">What a Notebook Can't Show</a></td><td>The seat, the watch, the missed line and the locked can</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Packet Capture</a></td><td>The same two notebooks, between a web server and your browser</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Capturing -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Capturing</h3>
    <h8>From the question to the file</h8></td>
    <td nowrap><code>CA-04</code></td><td><a href="#ca-04">Capture Points</a></td><td>Why the same lost packet is visible in one place and not in the other</td></tr>
    <tr><td nowrap><code>CA-05</code></td><td><a href="#ca-05">Capture Filters</a></td><td>From the symptom to the filter, and to what you'd see</td></tr>
    <tr><td nowrap><code>CA-06</code></td><td><a href="#ca-06">tcpdump Output</a></td><td>What each part of the line means, with the start of photo 42</td></tr>
    <tr><td nowrap><code>CA-07</code></td><td><a href="#ca-07">Request Delay Breakdown</a></td><td>Whose fault each of the 1,120 milliseconds is, from one file</td></tr>
    <tr><td nowrap><code>CA-08</code></td><td><a href="#ca-08">Two-Sided Captures</a></td><td>How to match two files, and what each result proves</td></tr>
    <tr><td nowrap><code>CA-09</code></td><td><a href="#ca-09">Rotating Capture Files</a></td><td>Catching a fault that comes once a day without filling the disk</td></tr>
    <tr><td nowrap><code>CA-10</code></td><td><a href="#ca-10">Capture Privacy</a></td><td>What a file contains that nobody may pass on, and how to cut it out</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Conversation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Conversation</h3>
    <h8>Photo 42 again</h8></td>
    <td nowrap><code>CV-11</code></td><td><a href="#cv-11">Packet Loss in Two Captures</a></td><td>One lost piece costs 200 ms and the other one nothing: the slow motion</td></tr>
    <tr><td nowrap><code>CV-12</code></td><td><a href="#cv-12">Time-Sequence Graphs</a></td><td>Three shapes that tell loss, distance and a full receiver apart at a glance</td></tr>
    <!-- Kernel Tap -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Kernel Tap</h3>
    <h8>Where the copy is made</h8></td>
    <td nowrap><code>KT-13</code></td><td><a href="#kt-13">Kernel Tap</a></td><td>The two lines of the kernel that decide what tcpdump can't see</td></tr>
    <tr><td nowrap><code>KT-14</code></td><td><a href="#kt-14">BPF Filter Programs</a></td><td>What tcp port 80 becomes, and which packets it silently skips</td></tr>
    <tr><td nowrap><code>KT-15</code></td><td><a href="#kt-15">Capture Drops</a></td><td>How long tcpdump may look away before its own notebook has holes</td></tr>
    <tr><td nowrap><code>KT-16</code></td><td><a href="#kt-16">Offload Artifacts</a></td><td>Packets of 65,000 bytes and wrong checksums that never left the machine</td></tr>
    <!-- File & Clock -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>File & Clock</h3>
    <h8>What's in the file</h8></td>
    <td nowrap><code>FO-17</code></td><td><a href="#fo-17">pcap & pcapng Formats</a></td><td>The whole file with one packet, byte by byte</td></tr>
    <tr><td nowrap><code>FO-18</code></td><td><a href="#fo-18">Clock Alignment</a></td><td>How far two watches differ, from the two files alone</td></tr>
    <tr><td nowrap><code>FO-19</code></td><td><a href="#fo-19">TLS in Captures</a></td><td>What a locked can still tells, and the file that opens it</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three stories, step by step</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">GitHub: 100 ms Before the Application</a></td><td>A capture shows that no application is to blame, and pings show the shape of a queue</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Cloudflare: The Ping That Waited 1.3 Seconds</a></td><td>Two lines of tcpdump clear the network and accuse the kernel</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">libvirt: Two Captures in One Computer Disagree</a></td><td>A checksum that everybody thought somebody else had finished</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Four steps</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Write, Read & Compare</a></td><td>From one packet in a file to the lost pieces between two files</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Three tasks from a filter to a file that may leave the house</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 1 minute</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Ten sentences from real discussions, and what's true</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Milk cans disappear between a farm and a dairy. No computer needed.

<a id="id-01"></a>
## `ID-01` Milk Cans & Two Notebooks
<!-- The Idea | A scene | Why two honest people quarrel for three weeks, and what ends it -->
Every morning Elspeth's farm puts 40 cans of milk on a cart. Every morning Morag, at the dairy, takes 38 off it. "We sent 40." "We got 38." It has gone on for three weeks, and both of them count carefully.

![Seven silver milk cans with lids stand on a wooden platform in evening light. Two carry the name of a dairy in raised letters](./figures/milk-cans.jpg)
*Figure 1: From outside one can looks like the next. Without a number on the lid, "two are missing" is all that anybody can say. Photo: RichardBH, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Milk_Cans_group.jpg). Scaled down.*

![Three pictures. Elspeth at the farm says I sent 40. Morag at the dairy says I got 38. In the third they stand opposite each other and Elspeth says: Then somebody can't count](./figures/quarrel.svg)
*Figure 2: Each of them knows her own end. Neither knows the way between.*

Then Callum, who is eleven, does what nobody has done so far. He sits down at the farm's gate with a notebook. For every can that passes he writes one line: the time, the number on the lid, and where it's going. His sister Isla does the same at the dairy's gate.

![Callum sits at the farm's gate on the left and has written 6:20 lid 1, 6:20 lid 2. Isla sits at the dairy's gate on the right and has written 6:15 lid 1, 6:15 lid 2. Between them a cart with cans drives toward a ford](./figures/gates.svg)
*Figure 3: Two people who own no milk, at two gates. They stop nothing and change nothing. They write down what passes.*

In the evening they lay the notebooks side by side. Callum has 40 lines, Isla has 38. They go through the numbers on the lids. 11 is in both. 12 is only in Callum's. 31 is only in Callum's, too.

![Three pictures. Callum holds 40 lines, Isla 38, and he says: You have no 12. Then Morag says to Elspeth: So we're both right, because 12 and 31 left the farm and never reached the dairy. The next morning both stand at the ford, and Elspeth says: There, in the water](./figures/evening.svg)
*Figure 4: The notebooks don't say where the cans are. They say between which two gates to look.*

So 12 and 31 left the farm, and they never came to the dairy. Nobody asks any more who is lying. The next morning Elspeth and Morag walk the way between the two gates, and halfway, in the ford, where the cart tilts, two cans lie in the water.

<a id="id-02"></a>
## `ID-02` What a Notebook Can't Show
<!-- The Idea |  | The seat, the watch, the missed line and the locked can -->
The notebooks were right that evening. But each of them can mislead, in four ways.

1. **The seat decides what you see.** Callum alone could prove "sent". "Arrived" would still be open. If he sat inside the farm, behind the gate, he'd write down cans that never left the yard.
2. **Watches differ.** Callum wrote down lid 1 at 6:20, as the cart rolled out. Isla has the same lid at 6:15. A can that arrives before it leaves? No: the dairy's watch is 25 minutes behind. That's why they compared the lids and not the times.
3. **A writer can miss a line.** If Callum wrote down what's in each can, how full it is and how it smells, the next three would roll past him. In the evening they'd look like lost milk. The label is enough.
4. **Some cans are locked.** Then he can't say what's inside. He still sees that a can came, when, for whom, and how heavy it was. That's more than most people think.

And there's a fifth thing. The notebook now holds who sends how much to whom, every day. It was written to find two cans. Whoever finds the notebook can read all the rest, too.

<a id="id-03"></a>
## `ID-03` Packet Capture
<!-- The Idea |  | The same two notebooks, between a web server and your browser -->
A photo doesn't travel through the internet in one piece. The server cuts it into small numbered ones, called **packets**, and each finds its way alone. In this page's example a photo has 40 pieces, and 12 and 31 get lost.

Ask the server: "I sent everything." Ask the browser: "It was slow, I don't know why." Both are honest. So an engineer starts a small program on each of the two computers. It copies every packet that goes past into a file, with the time. The two files are the two notebooks.

![The server on the left has sent 40 pieces, the browser on the right has 38 at first. Beside each of them a notebook gets a copy: in the first 12 and 31 are there, in the second they aren't. Between them the network, into which nobody can see](./figures/computers.svg)
*Figure 5: The photo takes the way in the middle. The notebooks only get copies. A writer who can't keep up misses lines, but the photo doesn't wait for him.*

| Word | At the farm | What it means |
|---|---|---|
| Packet | a can | one numbered piece of what computers send each other, with a label for the way |
| Packet capture | the notebook | the file with a copy of every packet that passed one point |
| Capture point | the gate where Callum sits | the place at which packets are copied |
| Filter | "only cans for the dairy" | a rule for which packets are copied at all |
| Snap length | "only the label" | how much of each packet is kept |
| Dropped by the capture | the three cans he missed while writing | packets that passed, but that the capture was too slow to copy |
| Encryption | the lock | a scrambling that only the two ends can undo. The label stays readable |

**Where the picture stops being true.** Elspeth and Morag quarreled for three weeks before anybody looked. A computer notices a missing piece within a fraction of a second and sends it again by itself. So your photo isn't missing two pieces in the end, it's only late. Computers also have no Callum who understands milk: the file is just bytes, and somebody has to read it. And a real capture often sits inside the computer, one step before the cable. There a packet can still look unfinished, like a can whose lid somebody is about to close.

**Where you've met it.** When the support of an internet provider asks you to "record a trace", this is what they want. It's also why you shouldn't send such a file to just anybody. In an open café network, anyone with a laptop may be able to write such a notebook, which is one reason why nearly every website is locked today.

**In one breath.** Programs tell you what they believe, a capture tells you what passed one point. With two of them, one at each end, you find between which two points something was lost or late. But the notebook has a seat, a watch and a slow hand of its own, and it holds secrets: whatever isn't locked, and even with locked cans who sent how much to whom.

Where exactly does the copy come from, what does a line look like, and how do you find a lost second in it?

# Level 2: How it works
The farm is now a web server in Frankfurt, and the dairy is a browser. The server sends photos to thousands of people at once, and somebody in São Paulo says: "Photo 42 is slow." The words for this level:

- **Client** and **server**: the program that asks (a browser) and the one that answers.
- **HTTP**: the language in which a browser asks for a page. `GET /photos/42` is such a question.
- **Address** and **port**: the number of a computer, and the number of a program on it. `198.51.100.80:80` is port 80, the usual one for web pages without a lock.
- **Kernel**: the core of the operating system, separate from all programs. It owns the network card, cuts data into packets, puts them together again and confirms them by itself. Its **firewall** refuses packets that a rule forbids.
- **TCP**: the rules by which two kernels number the bytes, confirm them, and send lost ones again. A confirmation is called an **ACK**. The **sequence number** in a packet says which bytes it carries, and its **flags** are marks, one bit each. The first packet of a connection has the mark **SYN**, its answer **SYN-ACK**.
- **Round trip**: the time for a packet there and its answer back. Here 200 ms (thousandths of a second).
- **tcpdump** and **Wireshark**: the two usual programs. tcpdump prints lines in a terminal and writes files. Wireshark shows the same files in windows. **pcap** is the name of the file format.

![Two time lines. The browser in São Paulo sends SYN, gets SYN-ACK, asks for photo 42, and gets a receipt at 400 ms. After 120 ms of work the server sends pieces 1 to 10, then 11 to 30, then 12 again with 31 to 40, and at last 31 again, which arrives at 1,120 ms](./figures/way.svg)
*Figure 6: The way of one photo, from top to bottom in 1,120 ms. The browser's receipts between the pieces are left out. A capture writes down where these arrows begin or end.*

How it's done, from the complaint to the answer:

1. Ask one question: "Did the photo's packets get lost, and where?"
2. Choose two points, one on each side of what you suspect.
3. Write a filter, so that only this conversation is copied.
4. Start both captures, repeat the slow request, stop.
5. Look for the longest silence, and for packets that are in only one of the files.

## Reference capture
| Parameter | Value | Origin |
|---|---|---|
| Client | 192.0.2.10, port 51000, in São Paulo | set |
| Server | 198.51.100.80, port 80, in Frankfurt | set |
| Way | 100 ms in each direction, 1 Gbit/s | set |
| Answer | photo 42 with its header, 57,920 bytes = 40 pieces of 1,448 bytes | set |
| Work of the server | 120 ms | set |
| Lost on the way | the first copies of pieces 12 and 31 | set |
| Whole download, seen from the client | 1,120 ms | calc |
| `server.pcap`, `client.pcap` | 80 and 78 packets, 67,853 and 64,793 bytes | calc |
| Kept per packet | everything by default, 128 bytes for long captures | set |
| Traffic past a long capture | 20 Mbit/s | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The two files were written by the page's own program, packet by packet, with addresses that are reserved for examples. No real network was recorded. The lines that tcpdump prints below are real: it read these files.

<a id="ca-04"></a>
## `CA-04` Capture Points
<!-- Capturing | From the question to the file | Why the same lost packet is visible in one place and not in the other -->
Callum's seat at the gate is a decision, and so is this one. A capture on the client shows what the client's computer sent and got. It can't show what the server did.

![Three capture points between browser and server: A on the client's computer, B in the network, C on the server's computer. A table below shows for five faults which of them sees the packet](./figures/points.svg)
*Figure 7: One place rarely answers the question. The fault lies between the last point that has the packet and the first that hasn't.*

- **On both ends** is the normal case. A and C cost nothing but administrator rights ("root"), also on your own laptop.
- **In the middle (B)** you need help. A switch, the box that connects the computers of a building, sends each packet only to where it belongs. So a third computer sees nothing of a foreign conversation, unless the switch is told to **mirror** a port, that is, to send copies of its traffic to another one. A card also ignores what's meant for others, so tcpdump switches it to take everything ("promiscuous mode"). And a mirror can overflow: the two directions of a 1 Gbit/s cable don't fit into one port of the same speed. Then copies are missing [[25]](#r25), and tcpdump can't count what never reached its computer.
- **In a cloud** nobody can touch the switch. The providers sell the mirror as a service. On AWS the copies arrive wrapped in an outer packet, 54 bytes larger with IPv4. Packets that the security rules refused on arrival are missing from them. [[16]](#r16)
- **In a container** (a program with a network of its own inside a computer), the capture has to run in that same network. Kubernetes, a system that runs containers on many computers, has a command that starts a second container in the same network: `kubectl debug`, with the profile `netadmin`. [[17]](#r17) (After the manual, not run here.)

![A small black computer without a case lies on a network switch. Yellow, gray and black network cables run into the switch's sockets, and green lights shine above them](./figures/managed-switch.jpg)
*Figure 8: What point B can look like: a small computer on a switch, with a cable of its own. Look at the row of sockets. Without a mirror, the traffic between two of the others never comes out of the one that you're plugged into. Photo: RAIL P, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Raspberry_Pi_4_on_a_network_switch.jpg). Scaled down.*

**Common mistake**: "tcpdump on the server shows the question, so the server's firewall let it through." It didn't have to. The copy is made before the firewall ([Kernel Tap](#kt-13)).

<a id="ca-05"></a>
## `CA-05` Capture Filters
<!-- Capturing |  | From the symptom to the filter, and to what you'd see -->
"Only cans for the dairy" saves Callum most of his writing. A filter does the same: the kernel looks at each packet and copies only what fits.

There are two languages, and mixing them up is everybody's first error. **Capture filters** (`host 192.0.2.10 and tcp port 80`) decide what gets into the file. What they refuse is gone. **Display filters** of Wireshark (`ip.addr == 192.0.2.10 && tcp.port == 80`) only hide lines of a file that you already have. So capture a little too much, and hide later.

`tcp[14:2]` means: 2 bytes of the TCP header from byte 14 on, counted from 0. `tcp[tcpflags]` is the byte with the marks, and `&` keeps only the marks named behind it. ICMP is the kind of message by which routers report trouble.

| Symptom | Capture filter | What you'd see |
|---|---|---|
| nobody answers | `tcp[tcpflags] & tcp-syn != 0` | the first packet, called SYN, three or four times, and no SYN-ACK |
| connection breaks off | `tcp[tcpflags] & tcp-rst != 0` | an RST ("reset"). The side that sent it is the one to ask |
| slow, with gaps | `host 192.0.2.10 and tcp port 80` | at the sender the same sequence number twice, at the receiver a number that comes late |
| stops, then goes on | `tcp[14:2] = 0 and tcp[tcpflags] & (tcp-syn\|tcp-fin\|tcp-rst) = 0` | a [window of zero](../../tcp/flow-control/README.md): the receiver has no room |
| small answers work, large ones hang | `icmp[icmptype] = icmp-unreach and icmp[icmpcode] = 4` | a router says "too big". Seeing none is a sign, too, if it's filtered on the way |
| slow before anything starts | `udp port 53 or tcp port 53` | the question for the address of a name (DNS), and its answer late |
| nothing at all | `udp port 4789`, or `vlan and tcp port 80` | the conversation, wrapped in the packets of a tunnel or behind a VLAN label |

The program `filters.py` ran each of these over files with one packet for every fault, and tcpdump picked what it should.

**Filters with brackets see only IPv4.** On IPv6 `tcp[tcpflags]` finds nothing, even if the packets are there. [[3]](#r3) Capture with `ip6 and tcp port 80`, and pick the marks later in Wireshark (`tcp.flags.syn == 1`). Or count from the IPv6 header, which has 40 bytes: `ip6[53] & 2 != 0` finds a SYN, as long as no other header stands between. A router's "too big" is `icmp6 and ip6[40] = 2` there.

**The last row holds a trap.** A packet with a VLAN label (a mark for a separate network on the same cable) doesn't match `tcp port 80`, because everything behind the label has moved by 4 bytes. The word `vlan` shifts the counting for the rest of the filter, also behind an `or`. [[3]](#r3) So put it last: `tcp port 80 or (vlan and tcp port 80)` finds both kinds.

<a id="ca-06"></a>
## `CA-06` tcpdump Output
<!-- Capturing |  | What each part of the line means, with the start of photo 42 -->
Each line in Callum's notebook had a time, a lid and a goal. tcpdump prints one line per packet, and the first eight of the client's file tell the whole beginning:

```text
$ python3 lines.py client 1 8
1    0.000000 IP 192.0.2.10.51000 > 198.51.100.80.80: Flags [S], seq 1000, win 64240, options [mss 1460,sackOK,TS val 4096 ecr 0,nop,wscale 7], length 0
2    0.200000 IP 198.51.100.80.80 > 192.0.2.10.51000: Flags [S.], seq 7000, ack 1001, win 64240, options [mss 1460,sackOK,TS val 9100 ecr 4096,nop,wscale 7], length 0
3    0.200010 IP 192.0.2.10.51000 > 198.51.100.80.80: Flags [.], ack 1, win 502, options [nop,nop,TS val 4296 ecr 9100], length 0
4    0.200050 IP 192.0.2.10.51000 > 198.51.100.80.80: Flags [P.], seq 1:78, ack 1, win 502, options [nop,nop,TS val 4296 ecr 9100], length 77: HTTP: GET /photos/42 HTTP/1.1
5    0.400070 IP 198.51.100.80.80 > 192.0.2.10.51000: Flags [.], ack 78, win 502, options [nop,nop,TS val 9300 ecr 4296], length 0
6    0.520050 IP 198.51.100.80.80 > 192.0.2.10.51000: Flags [.], seq 1:1449, ack 78, win 502, options [nop,nop,TS val 9420 ecr 4296], length 1448: HTTP: HTTP/1.1 200 OK
7    0.520062 IP 198.51.100.80.80 > 192.0.2.10.51000: Flags [.], seq 1449:2897, ack 78, win 502, options [nop,nop,TS val 9420 ecr 4296], length 1448: HTTP
8    0.520064 IP 192.0.2.10.51000 > 198.51.100.80.80: Flags [.], ack 2897, win 502, options [nop,nop,TS val 4616 ecr 9420], length 0
```

![The fourth line taken apart: time, sender, receiver, flags, sequence numbers, confirmation, window, length, and a guess at the content](./figures/anatomy.svg)
*Figure 9: Line 4, the request for photo 42, piece by piece.*

- **Flags** are the marks of the packet: `S` opens a connection (SYN), `.` confirms, `P` says "hand this to the program now", `F` closes, `R` breaks off.
- **`seq 1:78`** means bytes 1 to 77. The end isn't included. tcpdump counts from the start of the connection, only the first packet of each side shows the real number.
- **`ack 78`** in line 5 means "I have everything below 78". It's a promise about bytes, not about packets.
- **`win 502`** is multiplied by 128 here, because line 1 agreed on that (`wscale 7`: 2^7 = 128). A file that begins later doesn't know the factor.
- **Lines 1 to 3** are the [handshake](../../tcp/three-way-handshake/README.md): SYN, SYN-ACK, ACK.

The command behind it: `tcpdump -nn -ttttt --number -r client.pcap`. `-r` reads a file, which needs no special rights. [[2]](#r2) `-nn` prints numbers instead of names. Without it tcpdump asks a name server about each address, and these questions may land in your own capture.

<a id="ca-07"></a>
## `CA-07` Request Delay Breakdown
<!-- Capturing |  | Whose fault each of the 1,120 milliseconds is, from one file -->
The person in São Paulo says "slow". A capture turns that into a bill. Each long silence has somebody who should have spoken.

```text
$ python3 bill.py
connect: first packet to its answer       200.0 ms, until   200.0
network: request to its receipt           200.1 ms, until   400.1
server: receipt to the first piece        120.0 ms, until   520.0
waiting for permission to send, twice     400.1 ms, until   920.1
repeat of piece 31                        200.0 ms, until  1120.1
```

![A bar of 1,120 ms with five parts: 200 connect, 200 request there and receipt back, 120 server works, 400 server waits for permission to send more, 200 piece 31 again](./figures/budget.svg)
*Figure 10: Only 120 of the 1,120 ms are the server's own work. A faster server could save 11 % at most.*

- **Network or server?** Line 5 decides it. The server's kernel confirms the request at once, at 400.1 ms. The program behind it answers at 520.0. So 200 ms belong to the way, and the 120 ms between the two lines belong to the program.
- **When the kernel saves the extra confirmation** and sends it together with the answer, line 5 is missing. Then subtract the round trip of the handshake: 320 - 200 = 120 ms.
- **The 400 ms** in the middle look like waiting for nothing. A server doesn't know how much the way can take. So a new connection sends 10 pieces, waits a round trip for the confirmations, sends 20, and waits again.
- **The 200 ms at the end** are piece 31. Piece 12 was lost, too, and yet it isn't on the bill: its repeat came together with new pieces that were on their way anyway.

**Common mistake**: "the longest gap is the fault." Here four of the six gaps are plain distance, one is the server's work, and one is the lost piece 31. That one is just as long as the innocent ones. So compare each gap with the round trip, and then ask what ended it: a new piece, or a repeat.

<a id="ca-08"></a>
## `CA-08` Two-Sided Captures
<!-- Capturing |  | How to match two files, and what each result proves -->
One notebook proves "sent". Only the second one proves "never arrived". Laid side by side, the two files of photo 42 say:

```text
$ python3 step3.py
server.pcap: 80 packets, 67,853 bytes
client.pcap: 78 packets, 64,793 bytes
server: 42 pieces sent     client: 40 pieces received
  lost: piece 12, IP number 514, sent again after 200.1 ms as IP number 537, arrived
  lost: piece 31, IP number 533, sent again after 200.0 ms as IP number 544, arrived
  only at the client: 0
```

**Match by numbers, never by time.** Two numbers in each packet make it recognizable: the sequence number says which bytes it carries, and the IP number (a counter of the sender's kernel) says which copy it is. That's how you know that it was the first copy of 12 that got lost, and that the second one arrived.

```mermaid
flowchart TB
    Q["Packet is in the<br/>sender's file?"] -- no --> A["In the receiver's file?<br/>Then this notebook missed it.<br/>If not: program, firewall<br/>or queue of the sender"]
    Q -- yes --> R["Also in the<br/>receiver's file?"]
    R -- yes --> D["It arrived. What the<br/>receiver did with it<br/>is another question"]
    R -- no --> C["Did the receiver<br/>confirm its bytes, and<br/>was it the only copy?"]
    C -- yes --> M["The notebook missed it"]
    C -- no --> L["Lost between<br/>the two points"]
```
*Figure 11: Before you blame the network, ask whether the receiver confirmed the packet. Then it was there, and the capture was too slow.*

Three things on the way spoil the matching:

- **Address translation**, for example in a home router, changes addresses and ports between the two points. Sequence numbers normally stay. A middleman (a proxy or load balancer) that ends the connection and opens a new one changes everything: those are two conversations.
- **Offloading** glues packets together inside a computer ([Offload Artifacts](#kt-16)). Then compare ranges of bytes instead of counting packets.
- **IPv6 has no IP number**, and some IPv4 packets carry 0. Then take TCP's own time stamp (`TS val`): the first copy of piece 12 says 9620, the repeat 9820. If that's missing as well, two copies look alike.

Wireshark, which calls a TCP packet a segment, writes its own opinion beside such lines. It's computed from this one file, so read it as a guess:

| Wireshark says | What it saw | What it can also be |
|---|---|---|
| Previous segment not captured | the sequence number jumps [[11]](#r11) | lost on the way, or missed by the capture |
| ACKed unseen segment | bytes are confirmed that aren't in the file [[11]](#r11) | a hole in the capture itself: the other side does have these bytes |
| Out-Of-Order | an older number, very soon after a newer one: within 3 ms, or within the first round trip if the file has the handshake [[11]](#r11) | a repeat that came quickly |

<a id="ca-09"></a>
## `CA-09` Rotating Capture Files
<!-- Capturing |  | Catching a fault that comes once a day without filling the disk -->
Nobody can sit at the gate for a month. If the slow photo comes once a day, let the capture run in a ring: a fixed number of files, and the oldest is overwritten.

```bash
tcpdump -i eth0 -nn -s 128 -B 65536 -C 100 -W 20 -w /var/tmp/slow.pcap 'host 192.0.2.10 and tcp port 80'
```

![Five files in a row. Files 0 and 1 are full, file 2 is being written, file 3 is the oldest and overwritten next](./figures/ring.svg)
*Figure 12: A ring, drawn with 5 files instead of 20. At this page's rate a file of 100 MB is full after 332 s, so a new one starts about every 5.5 minutes.*

`-i` names the network card and `-w` the file. `-C 100 -W 20` makes 20 files of 100 million bytes. `-s 128` keeps the first 128 bytes of each packet. `-B 65536` asks for a buffer of 64 MiB, the room in which copies wait until tcpdump writes them. [[2]](#r2) How far back does that reach?

At 20 Mbit/s about 1,626 full packets pass each second (20,000,000 / (1,538 × 8)). With `-s 128` each takes 16 + 128 = 144 bytes in the file. The receipts of the other side count, too: one for every second packet, 16 + 66 = 82 bytes each. That's 1,626 × 144 + 813 × 82 = 300,800 bytes a second. So 2 GB last about 6,650 s, or 111 minutes. Whole packets would last only 13. (From `sizes.py`.) Just after a change of files the oldest is empty again, so count on 19 files: 105 minutes.

**So somebody has to stop it in time.** The program that notices the slow request ends tcpdump right then, with a plain `kill` (after `kill -9` the last packets, still in tcpdump's memory, are missing), or copies the files away. If the message comes three hours later, the evidence is gone.

- **`-G` isn't `-C`.** With `-G 600 -W 20` tcpdump starts a new file every 10 minutes, and after 20 files it *ends*. With `-C`, `-G` and `-W` together, `-W` has no effect except on the names, and nothing limits the disk. [[2]](#r2)
- **Rights.** Started as root, many builds of tcpdump switch to an ordinary user before they open the output file. `-Z` names the user. [[2]](#r2) If that user can't write in the folder, you get "Permission denied" although you're root.
- **It isn't free.** Every packet that fits is copied, and writing costs processor time and disk. On a busy server filter narrowly, don't write to the disk that the service needs, and watch the server meanwhile.

This command wasn't run for this page, because capturing needs administrator rights. The options are those of the manual.

<a id="ca-10"></a>
## `CA-10` Capture Privacy
<!-- Capturing |  | What a file contains that nobody may pass on, and how to cut it out -->
Callum's notebook tells everybody how much milk the farm sells. A capture tells more. The cookie in the request for photo 42 is the number by which the website knows its customer again. Whoever has it needs no password.

| What's in the file | Who can use it |
|---|---|
| `Cookie: session=7f3a91` | whoever sends it is that customer |
| `GET /photos/42` | everybody learns what was looked at |
| 192.0.2.10, 06:20:00, 57,920 bytes | who, when, how much, also with encryption |

- **What else can be in there**: without encryption passwords, messages, whole photos. With encryption usually still the names of the websites, in the first message and in the questions to the name server. The addresses alone can lead to a person.
- **The file talks about you, too.** Wireshark's own format can hold the names of your system and network card, comments, and even keys ([pcap & pcapng Formats](#fo-17)). The older pcap format has no room for them.
- **Capture less.** One host, one port, only the headers, for as short a time as possible. What isn't in the file can't get out.
- **A short snap length isn't a protection.** `-s 96` still holds the first 30 bytes of the request, and `-s 128` reaches into the cookie line ([Exercises](#by-24), number 3). To be safe, cut each packet exactly where its headers end.
- **Before the file leaves the team**: remove the contents, replace addresses by the same rule everywhere, and keep times, sizes and sequence numbers. They're what the other side needs. Times and sizes can still give something away, so a cleaned file isn't an anonymous one.
- **Ask first and delete on time.** You're recording other people's conversations. Who may do that, and for how long the file lives, is settled before the capture starts.

You can now find the guilty side of a slow request. But who makes the copy, why do some packets in it have 65,000 bytes and a wrong checksum, and what stands in the file, byte by byte?

# Level 3: Under the hood
The same photo, packet by packet, and then the machine that writes it down. What engineers need besides:

| Parameter | Value | Origin |
|---|---|---|
| Kernel, library | Linux 6.18, libpcap 1.10.5 | set |
| Buffer between kernel and tcpdump | 2 MiB if you say nothing [[8]](#r8) | default |
| Kept per packet | 262,144 bytes if you say nothing [[2]](#r2) | default |
| tcpdump on this page | 4.99.1, Apple's version, reading files | set |
| Full packet | 1,514 bytes in the file, 1,538 byte times on the cable | calc |

<a id="cv-11"></a>
## `CV-11` Packet Loss in Two Captures
<!-- Conversation | Photo 42 again | One lost piece costs 200 ms and the other one nothing: the slow motion -->
Callum's line for can 12, and the gap in Isla's book, are now packets. Everything below stands in the two files.

![Slow motion in 11 steps. The server sends pieces 11 to 30, 12 disappears, the client keeps asking for 12, the server repeats it. Then 31 disappears and is repeated. Two notebooks fill up along the way](./figures/slowmo.svg)
*Figure 13: In the end the server's notebook has 12 and 31 twice, the client's once. That difference is the whole proof.*

| Time | What happens | Server's file | Client's file |
|---|---|---|---|
| 520 ms | pieces 1 to 10 have arrived | 10 pieces | 10 pieces |
| 620 ms | the server sends 11 to 30 | 12 is there | |
| 670 ms | 12 disappears on the way | | |
| 720 ms | 11 and 13 to 30 arrive. For each piece behind the gap the client says "still waiting for 12" | | no 12 |
| 820 ms | these receipts arrive, new pieces go out, 31 as well | 31 is there | |
| 820.1 ms | the third receipt that skips 12: the server repeats it | **12 a second time** | |
| 870 ms | 31 disappears | | |
| 920 ms | 12 arrives, together with 32 to 40 | | 12, but no 31 |
| 1,020 ms | the third receipt that skips 31: repeated | **31 a second time** | |
| 1,120 ms | 31 arrives, the photo is complete | | 31 |

In the client's file the gap looks like this. The numbers in `sack` are the bytes that have already arrived behind the hole:

```text
$ python3 lines.py client 23 28
23    0.720090 IP 192.0.2.10.51000 > 198.51.100.80.80: Flags [.], ack 15929, win 502, options [nop,nop,TS val 4816 ecr 9620,nop,nop,sack 1 {17377:18825}], length 0
24    0.720100 IP 198.51.100.80.80 > 192.0.2.10.51000: Flags [.], seq 18825:20273, ack 78, win 502, options [nop,nop,TS val 9620 ecr 4616], length 1448: HTTP
25    0.720102 IP 192.0.2.10.51000 > 198.51.100.80.80: Flags [.], ack 15929, win 502, options [nop,nop,TS val 4816 ecr 9620,nop,nop,sack 1 {17377:20273}], length 0
26    0.720112 IP 198.51.100.80.80 > 192.0.2.10.51000: Flags [.], seq 20273:21721, ack 78, win 502, options [nop,nop,TS val 9620 ecr 4616], length 1448: HTTP
27    0.720114 IP 192.0.2.10.51000 > 198.51.100.80.80: Flags [.], ack 15929, win 502, options [nop,nop,TS val 4816 ecr 9620,nop,nop,sack 1 {17377:21721}], length 0
28    0.720124 IP 198.51.100.80.80 > 192.0.2.10.51000: Flags [.], seq 21721:23169, ack 78, win 502, options [nop,nop,TS val 9620 ecr 4616], length 1448: HTTP
```

Piece 12 is bytes 15,929 to 17,376 (11 × 1,448 + 1 = 15,929). From line 23 on, here in lines 23, 25 and 27, the client confirms everything below 15,929 again and again, while the range behind it grows. Why the third such receipt triggers the repeat is told on [Retransmission](../../tcp/retransmission/README.md).

**Why 12 was free and 31 wasn't.** When 12 was repeated, ten new pieces still had to go out, and they needed until 920 ms anyway. When 31 was repeated, nothing else was left. A loss near the end of an answer costs a round trip, one in the middle often costs only speed. So "2 packets of 42 lost" doesn't tell you what the user felt.

**One honest limit**: the order of the packets after the loss was written down by hand after the rules of TCP. A real kernel may send a new piece one receipt earlier or later.

<a id="cv-12"></a>
## `CV-12` Time-Sequence Graphs
<!-- Conversation |  | Three shapes that tell loss, distance and a full receiver apart at a glance -->
Eighty lines are too many to read. Draw them: time to the right, bytes upward, one dot per piece. Wireshark has this picture under Statistics, TCP Stream Graphs. [[30]](#r30) These three come from files that were captured, in the program, at the server.

![Three graphs side by side. Healthy: three steps of dots. With loss: the same steps, and two orange dots lower than the others. Window full: two steps, then a pause of 780 ms while the limit line touches the dots, then the rest](./figures/shapes.svg)
*Figure 14: Loss is a dot below the highest one. A full window is a flat line that touches the limit. Distance is a stair. Computed by shapes.py.*

```text
$ python3 shapes.py
healthy      40 pieces sent from 420 to 820 ms, 0 below the highest one, longest pause 200 ms from 420, smallest window 64 KB
with loss    42 pieces sent from 420 to 1020 ms, 2 below the highest one, longest pause 200 ms from 820, smallest window 64 KB
window full  40 pieces sent from 420 to 1400 ms, 0 below the highest one, longest pause 780 ms from 620, smallest window 0 KB
```

- **Healthy**: steps of one round trip, 200 ms wide. The pause belongs to the distance. More bandwidth changes nothing.
- **With loss**: a dot that's lower than one that was sent before it. On the client's side the same thing looks different: a dot that comes late.
- **Window full**: the client's kernel has room for 20 pieces, and its program doesn't read until 1,300 ms. The sent line reaches the limit and stops for 780 ms. Here neither the network nor the server is at fault. (The small probes that a real server sends meanwhile are left out.)
- **Take the graph on the sender's side.** The limit and the pause are the sender's view. In a file from the receiver everything is shifted by the way.

<a id="kt-13"></a>
## `KT-13` Kernel Tap
<!-- Kernel Tap | Where the copy is made | The two lines of the kernel that decide what tcpdump can't see -->
Callum sits just inside the farm's gate. So does tcpdump: between the network card's driver and everything else that the kernel does.

![Two rows. Incoming: card, tap, firewall and queues, TCP, program. Outgoing: program and TCP, firewall, traffic control with its queues, tap, card](./figures/tap.svg)
*Figure 15: On the way in the tap comes first, on the way out last. So it's on the side of the cable, but not on the cable.*

- **Coming in**: the function `__netif_receive_skb_core` first walks through the list of listeners (`ptype_all`) and gives each one the packet. Only after that come traffic control and the firewall (`sch_handle_ingress`, `nf_ingress`). [[5]](#r5)
- **Going out**: `xmit_one` calls `dev_queue_xmit_nit`, which serves the listeners, and hands the packet to the driver in the next step. [[5]](#r5) The firewall and the queues are behind it by then.

| You see in tcpdump on this machine | That proves | It doesn't prove |
|---|---|---|
| an incoming packet | it reached the kernel | that the firewall or the program got it |
| no incoming packet | it didn't reach the tap | that the network lost it: the card's queue may have been full, or an XDP program (code that runs in the card's driver, before the tap [[26]](#r26)) threw it away |
| an outgoing packet | it left firewall and queues | that it left the card, or in which pieces |
| no outgoing packet | it was stopped before the tap | that the program never sent it |

**The time in the file is the time at the tap.** For an incoming packet that's when the kernel got around to it, not when the card received it. [[4]](#r4) If a processor core is busy for 100 ms, all waiting packets get their time afterward, close together. The first [real case](#rc-20) lives in this gap.

<a id="kt-14"></a>
## `KT-14` BPF Filter Programs
<!-- Kernel Tap |  | What tcp port 80 becomes, and which packets it silently skips -->
"Only cans for the dairy" has to be decided for each can, in passing. So tcpdump translates the filter into a tiny program and hands it to the kernel, which runs it on each packet before anything is copied. The idea is from a paper of 1993. Its alternative on Sun's machines copied every packet first and filtered afterward. In the paper BPF was 10 to 150 times faster than that. [[9]](#r9)

`tcpdump -r client.pcap -d 'tcp port 80'` prints the program. (Without a file tcpdump asks the network card for its kind, and on a Mac that's refused without administrator rights.) It has 20 instructions, two registers called A and X, and no loops:

```text
(000) ldh      [12]                         A = bytes 12 and 13: what's in the frame?
(001) jeq      #0x86dd          jt 2  jf 8  IPv6: go to 2, otherwise to 8 (2 to 7 left out here)
(008) jeq      #0x800           jt 9  jf 19 IPv4?
(009) ldb      [23]                         A = byte 23: which protocol?
(010) jeq      #0x6             jt 11 jf 19 TCP?
(011) ldh      [20]
(012) jset     #0x1fff          jt 19 jf 13 a later fragment has no ports: refuse
(013) ldxb     4*([14]&0xf)                 X = length of the IP header
(014) ldh      [x + 14]                     A = source port
(015) jeq      #0x50            jt 18 jf 16 80?
(016) ldh      [x + 16]                     A = destination port
(017) jeq      #0x50            jt 18 jf 19 80?
(018) ret      #262144                      keep up to 262,144 bytes
(019) ret      #0                           keep nothing
```

(The remarks on the right are added here.) A small interpreter shows which way five packets take:

```text
$ python3 bpf.py
SYN to port 80    keep 262144  after 13 steps: 0 1 8 9 10 11 12 13 14 15 16 17 18
UDP to port 53    keep      0  after  6 steps: 0 1 8 9 10 19
a later fragment  keep      0  after  8 steps: 0 1 8 9 10 11 12 19
TCP to port 443   keep      0  after 13 steps: 0 1 8 9 10 11 12 13 14 15 16 17 19
9 bytes           keep      0  after  1 steps: 0
```

- **The answer is a number of bytes**, not yes or no. That's how `-s 128` works: the last instruction becomes `ret #128`.
- **Later fragments are lost.** If a large packet was divided on the way, only its first part has ports. To see them all, filter by `host`.
- **IPv6 is simpler, and has a hole.** The branch for IPv6 (instructions 2 to 7) looks at byte 20 and expects TCP right there. If another header stands between, the packet doesn't match, although it is TCP to port 80.

<a id="kt-15"></a>
## `KT-15` Capture Drops
<!-- Kernel Tap |  | How long tcpdump may look away before its own notebook has holes -->
Callum writes slowly, and the cans don't wait. The kernel puts copies into a buffer, and tcpdump empties it. If tcpdump is held up, by a slow disk or a busy core, the buffer fills. Then the kernel throws copies away and counts them. [[6]](#r6) The real packets go on undisturbed.

**One value by hand.** At 1 Gbit/s 81,274 full packets arrive in a second (10^9 / (1,538 × 8)). In the buffer each takes 1,600 bytes: 86 for the kernel's own notes, 1,514 of packet. [[6]](#r6)[[7]](#r7)[[8]](#r8) For every second one a receipt of 152 bytes goes the other way, which makes 1,676 per packet. So 2 MiB hold 2,097,152 / 1,676 = 1,251 packets with their receipts, and they're full after 1,251 / 81,274 s = 15.4 ms.

![Three rising lines: the larger the buffer, the longer the pause it survives. With 2 MiB and whole packets at 1 Gbit/s it's 15 ms](./figures/pause.svg)
*Figure 16: The default of 2 MiB survives a pause of 15 ms. Keeping 128 bytes helps as much as a buffer nearly six times as large. Computed by sizes.py.*

These are upper bounds: the kernel hands the buffer over in blocks, so a part of it is always in use. Small packets are the harder case, because each needs its 86 bytes of notes as well.

At the end tcpdump prints three counts: captured, received by filter, dropped by kernel. **If the last one isn't 0, a gap in your file may be your own.** On systems that don't report the number, it's 0, too. [[2]](#r2) Four cures, the cheapest first:

1. a tighter filter, because what isn't copied needs no room
2. `-s 128`: 216 instead of 1,600 bytes per full packet, 88 ms instead of 15
3. `-w` instead of printing. Turning packets into text costs far more than writing them
4. `-B` for a larger buffer. It helps against pauses. It doesn't help if tcpdump is too slow all the time: then every buffer fills

<a id="kt-16"></a>
## `KT-16` Offload Artifacts
<!-- Kernel Tap |  | Packets of 65,000 bytes and wrong checksums that never left the machine -->
At the farm's gate somebody still closes the lids. Whoever looks before that sees open cans and reports a scandal. On a computer the network card does such last steps: it cuts large packets into small ones and fills in the checksums, the small numbers by which a receiver notices damage. How it does that is told on [Packet Encapsulation](../../network-models/packet-encapsulation/README.md). Here's what it does to a notebook, with the same 65,160 bytes written down in both places:

```text
$ python3 offload.py
captured on the sender: 1 packet, 65,226 bytes. The first:
    198.51.100.80.80 > 192.0.2.10.51000: Flags [.], cksum 0xeb3d (incorrect -> 0x6f70), seq 7001:72161, ack 1078, win 502, length 65160: HTTP
on the cable: 45 packets, 68,130 bytes. The first:
    198.51.100.80.80 > 192.0.2.10.51000: Flags [.], cksum 0x6851 (correct), seq 7001:8449, ack 1078, win 502, length 1448: HTTP
large packet: unfinished, so it says nothing about the data
first small one: right
small one with a flipped bit: damaged
large one with a flipped bit: unfinished, so it says nothing about the data
```

- **Too large.** One packet with `length 65160` became 45 of 1,448 bytes on the cable. In a capture on the receiver the kernel may have glued them together again. So never compute the number of packets, the loss rate or the size limit of the way from such a file.
- **`cksum incorrect`.** The kernel fills the field with a half-finished value, the sum over the addresses, and marks the packet for the card. Wireshark leaves this check off by default for the same reason: such packets are found on the machine that sends them. [[12]](#r12) On loopback, and on `veth`, the usual pair of virtual cards between containers, the driver tells the kernel that its hardware finishes checksums. [[27]](#r27)[[28]](#r28) There is no hardware, so the field can stay half-finished all the way, and the receiver's capture shows it as wrong, too. The same happens to virtual machines on one host ([a real case](#rc-22)).
- **Damaged or only unfinished?** The program computes the sum over addresses, protocol and length alone. If exactly that stands in the field, the checksum was never finished, and it says nothing about the data: the large packet with a flipped bit looks no different. In a finished packet the flipped bit shows. To test for damage, capture behind the card.
- **To see the cable**, capture on another machine or on a mirrored port. Switching the offloads off for the test works as well, but it costs processor time, and it changes the thing that you're measuring.

<a id="fo-17"></a>
## `FO-17` pcap & pcapng Formats
<!-- File & Clock | What's in the file | The whole file with one packet, byte by byte -->
A page of Callum's notebook has a heading, and then one line per can. A pcap file is just as simple: 24 bytes once, then 16 bytes in front of each packet.

![Two tables of bytes. The file header: magic, version 2.4, two reserved fields, snap length, link type. The line in front of a packet: seconds, microseconds, kept bytes, real length, and then the packet](./figures/pcap.svg)
*Figure 17: Everything that's needed to read a capture. There's no table of contents, no count of packets and no checksum.*

Here is a complete file with one packet, the SYN of photo 42. Each byte is written as two hexadecimal digits (0 to 9, then a to f for 10 to 15):

```text
$ python3 step1.py
114 bytes: 24 for the file, 16 for the line, 74 for the packet
  0  d4 c3 b2 a1 02 00 04 00 00 00 00 00 00 00 00 00
 16  00 00 04 00 01 00 00 00
 24  90 a2 34 6b 90 d0 03 00 4a 00 00 00 4a 00 00 00
 40  00 00 5e 00 53 01 00 00 5e 00 53 10 08 00 45 00
 56  00 3c 00 07 40 00 40 06 4e 27 c0 00 02 0a c6 33
 72  64 50 c7 38 00 50 00 00 03 e8 00 00 00 00 a0 02
 88  fa f0 85 10 00 00 02 04 05 b4 04 02 08 0a 00 00
104  10 00 00 00 00 00 01 03 03 07
```

| Bytes | Content | Meaning |
|---|---|---|
| 0 to 3 | `d4 c3 b2 a1` | the magic number a1b2c3d4, written with its smallest byte first, as this computer does. A reader sees from it which way round all other numbers are |
| 4 to 7 | `02 00 04 00` | version 2.4 |
| 16 to 19 | `00 00 04 00` | snap length 0x40000 = 262,144 |
| 20 to 23 | `01 00 00 00` | link type 1: the packets begin with an Ethernet header |
| 24 to 27 | `90 a2 34 6b` | 0x6b34a290 = 1,798,611,600 seconds since 1970: 30 December 2026, 06:20:00 UTC |
| 28 to 31 | `90 d0 03 00` | 250,000 microseconds |
| 32 to 35 | `4a 00 00 00` | 74 bytes are kept |
| 36 to 39 | `4a 00 00 00` | the packet had 74 bytes. If this is larger than the field before, it was cut |

- **The magic number `a1b23c4d`** means the same format with billionths of a second. [[1]](#r1) A reader that doesn't know it has to refuse the file. One that takes the field for microseconds is wrong by up to 1,000 seconds.
- **Fields of the packet itself are the other way round**, largest byte first, as on every network. Mixing the two up is the classic error in a homemade reader.
- **Two files can't simply be joined.** The second header would stand in the middle, as nonsense. That's what Wireshark's `mergecap` is for. [[29]](#r29)

**pcapng**, the format that Wireshark writes today, is a chain of blocks. Each has a type, its length, its content, and its length again. It adds what pcap can't say: several network cards in one file (each packet names its own), names, comments, a counter of dropped packets, finer clocks, and a block for the keys of encrypted connections. A file begins with the block type `0a 0d 0d 0a`. If somebody transfers it as text and its line ends get changed, the first four bytes already show it. The description is still a draft, version 06 of September 2026. [[10]](#r10)

<a id="fo-18"></a>
## `FO-18` Clock Alignment
<!-- File & Clock |  | How far two watches differ, from the two files alone -->
Isla's watch was 25 minutes behind. They could find that out without a third watch, because the cart comes back. It left the farm at 6:20 and was back at 7:10, so it was away for 50 minutes. At the dairy it stood for 10, from 6:15 to 6:25 on her watch. That leaves 40 minutes of driving, 20 each way. So it arrived at 6:40, and her watch said 6:15.

With packets it's the same sum. Say the server's clock is 40 ms ahead:

![Two time lines. A packet leaves the client at 0 and arrives at 140 on the server's clock. Another leaves the server at 260 and arrives at 320. The first way looks like 140 ms, the second like 60](./figures/clocks.svg)
*Figure 18: The error is added on one way and subtracted on the other. The sum is right, and half the difference is the error of the clock.*

```text
$ python3 step4.py 40
client to server: 140.0 ms by the two clocks, server to client: 60.0 ms
round trip: 200.0 ms, whatever the clocks say
the server's clock is ahead by 40.0 ms, if both ways take equally long
if they don't, this estimate is off by 100.0 ms at most
```

**The assumption is in the last line.** The files alone can't show whether both ways take equally long. If the way there takes 120 ms and the way back 80, the program is wrong by half the difference, 20 ms, and nothing in its output tells you:

```text
$ python3 step4.py 40 120 80
client to server: 160.0 ms by the two clocks, server to client: 40.0 ms
round trip: 200.0 ms, whatever the clocks say
the server's clock is ahead by 60.0 ms, if both ways take equally long
if they don't, this estimate is off by 100.0 ms at most
```

- **Take the fastest packet of each direction**, not the first or the mean. Whatever waited in a queue only adds to the time.
- **Clocks also drift.** At 20 millionths (**typ** for a computer without correction) two files of one hour come apart by 72 ms. Align long files at the beginning and at the end. More is in [Clock Skew & NTP](../../../distributed-systems/time-order/clock-skew-ntp/README.md).
- **Then shift the file**: `editcap -t -0.040 server.pcap shifted.pcap` moves all times by 40 ms. [[15]](#r15) (After the manual, not run here.)

<a id="fo-19"></a>
## `FO-19` TLS in Captures
<!-- File & Clock |  | What a locked can still tells, and the file that opens it -->
Callum can't look into a locked can, but he can weigh it. TLS, the lock of the web, hides the content and leaves the envelope open. A program sent the request for photo 42 through a real TLS 1.3 connection, inside one computer, and wrote down every record that passed. The last lines of its output:

```text
$ python3 tls.py
...
client  sealed                   94 bytes
server  sealed                16,401 + 16,401 + 16,401 + 8,785 bytes
readable name: www.photos.example
size of the answer from outside: 57,920 bytes, really 57,920
cookie in the capture: False     photo's address in the capture: False
the key log has 5 lines:
  SERVER_HANDSHAKE_TRAFFIC_SECRET   32 bytes to find the connection, 48 bytes of secret
  EXPORTER_SECRET                   32 bytes to find the connection, 48 bytes of secret
  SERVER_TRAFFIC_SECRET_0           32 bytes to find the connection, 48 bytes of secret
  CLIENT_HANDSHAKE_TRAFFIC_SECRET   32 bytes to find the connection, 48 bytes of secret
  CLIENT_TRAFFIC_SECRET_0           32 bytes to find the connection, 48 bytes of secret
```

![Bars for the parts of the connection. The two hellos are readable. Certificate, request and photo are sealed. The photo's bar has 57,988 bytes](./figures/tls.svg)
*Figure 19: Sealed, but with a visible size. 57,988 bytes minus 4 × 17 of packing are exactly the 57,920 of the photo. From tls.py.*

- **Still readable**: addresses, ports, times, sizes, and in the first message the name of the website. (A newer extension, ECH, seals the name as well, if both sides use it. [[31]](#r31))
- **The size is a fingerprint.** If each photo on the site has another length, an observer who knows the lengths knows the photo. TLS 1.3 allows padding against that. [[32]](#r32) This connection used none.
- **All of TCP is still there.** Loss, windows, round trips and the 120 ms of the server can be found without any key. [QUIC](../../udp-quic/quic/README.md) is different: it also seals the receipts and hides the packet numbers, so an outsider can't see which piece was repeated. [[24]](#r24)

**To read your own traffic** you need the secrets of that one connection. Firefox, Chrome and curl write them to a file if the variable `SSLKEYLOGFILE` names one when they start, and Wireshark takes that file in its TLS settings. [[14]](#r14) Each line has a label, 32 bytes to find the connection, and the secret. The server's private key is no help with TLS 1.3. [[14]](#r14) A curl built with LibreSSL writes no secrets for TLS 1.3. [[33]](#r33)

**The key file is as secret as everything it opens.** Together with the capture it opens each recorded connection, also weeks later. So when you're done, delete it, and remove the variable: every browser started with it goes on writing. The standard that describes the format since July 2026 says that this mechanism must not be used in production systems. [[13]](#r13) `editcap --inject-secrets` puts the keys into a pcapng file. [[15]](#r15) (After the manual, not run here.) That's handy inside a team. Outside it, you've sent the lock with its key.

<a id="rc-20"></a>
## `RC-20` GitHub: 100 ms Before the Application
<!-- Real Cases | Three stories, step by step | A capture shows that no application is to blame, and pings show the shape of a queue -->
**What people saw** (report of November 2019). Services in GitHub's Kubernetes clusters now and then needed 100 ms and more for connections that should take far less. MySQL queries that the database finished in a few milliseconds took 100 ms from the view of the program that asked. [[18]](#r18)

**Step 1: the capture.** During a load test tcpdump showed the delay between SYN and SYN-ACK. [[18]](#r18) That's the first exchange of a connection, made by the kernels alone. So the work of the application wasn't the cause. In the language of the farm: the can was late before anybody opened it.

**Step 2: a smaller test.** With `hping3` they sent one packet every 10 ms and printed only the slow answers. Then they took one layer after the other away: the address rewriting, TCP, the tunnel. The delay stayed, even with a plain ping between two machines. [[18]](#r18)

**Step 3: both ends.** They captured on the sending and on the receiving machine. The sender's file showed the pause, the receiver's didn't. [[18]](#r18) The report leaves it at that. It fits the place of the tap: the receiver's kernel writes the time when it gets around to the packet, and that's after the pause ([Kernel Tap](#kt-13)).

**Step 4: the shape.** The slow answers came in rows, each about 10 ms faster than the one before:

![Five measured dots fall in a straight line from 99 ms for ping 1953 to 59 ms for ping 1957. Five expected ones continue it down to 9 ms for ping 1962](./figures/stall.svg)
*Figure 20: The pings were sent 10 ms apart, and each waited 10 ms less. So they were all answered at the same moment. Source: the report's table [[18]](#r18). Its test hid answers below 50 ms, so the last five are what it expects.*

A slow way would delay each ping by the same time. A falling line says something else: all of them stood in one queue, and the queue was opened once, about 100 ms after ping 1953 came. (99 + 0 × 10, 89 + 1 × 10, 79 + 2 × 10: always 99.) The report's trace of the kernel shows all ten, 1953 to 1962, handled one after the other. [[18]](#r18)

**What happened inside.** A network card spreads the packets over several queues, each with its own processor core. TCP connections are spread by address *and* port, pings only by address. All pings between two machines stalled, but only some TCP connections, which pointed to a single receiving queue. Tracing in the kernel showed the program `cadvisor` on core 11 each time just before the backlog. It measures how much memory containers use, and for that it read the file `memory.stat`. The kernel needed that long for this one read, and meanwhile the core handled no packets. Many "zombie" groups, containers long gone whose cached files still counted, made it slow. [[18]](#r18)

**What was changed.** Emptying the cache made the delay disappear, which proved the cause. Kernels from 4.19 on have a faster `memory.stat`. Until they had them, existing tools found the affected machines, moved their work to other machines and restarted them. [[18]](#r18)

**The rule**: measure between SYN and SYN-ACK first. If that's slow, the program's work on this request isn't the cause, because it hasn't seen the request yet. (A program that accepts connections too slowly can still be: then the queue in front of it fills, and SYNs are repeated after a second or more.) And a quick SYN-ACK in the server's own file doesn't clear the server. Compare it with the sender's. In one sentence: nobody lost a can, but the gatekeeper was counting old cans in the barn while the cart stood outside.

<a id="rc-21"></a>
## `RC-21` Cloudflare: The Ping That Waited 1.3 Seconds
<!-- Real Cases |  | Two lines of tcpdump clear the network and accuse the kernel -->
**What people saw** (November 2015). A customer reported that some answers took 30 seconds. It was rare, and NGINX, the web server, reported no slow requests. Of thousands of test requests five took about a second. [[19]](#r19)

**Step 1: two pings.** One to the router in front of the servers, one to a server behind it. The way to the router was steady, but for two peaks of about 120 ms that came from the testing machine. To the server the slowest ping needed 1.8 s. [[19]](#r19) That's the farm again: two gates, and the fault is between them.

**Step 2: the capture on the server itself.** These two lines are from the report:

```text
$ tcpdump -ttt -n -i eth2 icmp
00:00.000000 IP x.x.x.a > x.x.x.b: ICMP echo request, id 19283
00:01.296841 IP x.x.x.b > x.x.x.a: ICMP echo reply, id 19283
```

Both lines come from one clock, and both were written on the server. A ping is answered by the kernel, no program is needed. So for 1.3 seconds the kernel itself was late.

**What happened inside.** Measuring kernel functions led to `tcp_collapse`. If the receive buffer of a connection runs short, it tidies up and packs data closer together. With buffers of up to 32 MiB one run took up to 21 ms, and the function that handles all incoming packets had runs of up to 23 ms. [[19]](#r19)

**What was changed.** The largest receive buffer went from 32 to 4 MiB. In a test with 2 MiB the longest run had fallen from 23 to 3 ms, but the report advises against 2 MiB, because it can slow down fast connections over long distances. [[19]](#r19)

**What stays open.** 23 ms aren't 1.3 s. The report says that several such stalls can add up and packets can be dropped. It doesn't show the sum, and it doesn't come back to the 30 seconds.

**The rule**: if question and answer are in the same capture, the time between them belongs to what's behind the tap. In one sentence: the can stood inside the dairy's gate for the whole morning, and both lines are in Isla's book.

<a id="rc-22"></a>
## `RC-22` libvirt: Two Captures in One Computer Disagree
<!-- Real Cases |  | A checksum that everybody thought somebody else had finished -->
**What people saw.** In April 2010 virtual machines on Linux suddenly got no address any more. The host's DHCP server, which hands out addresses, answered, and the machine ignored the answer. [[20]](#r20)

**What happened inside.** The packets never touched a cable, so host and guest had agreed to skip the checksum, and a half-finished one stood in the packet. The guest's kernel knew about this. But the DHCP client reads raw packets, past the kernel's own processing, as tcpdump does. It saw a wrong checksum and threw the answer away. [[20]](#r20) It's the "cksum incorrect" of [Offload Artifacts](#kt-16), with a program that believed it.

**The first cure**: the DHCP client learned to accept such packets, apparently only in its part for Linux, and libvirt, the software that manages the virtual machines, added a firewall rule that finished the checksum. [[20]](#r20)

**In 2024 it came back.** libvirt had moved to a newer firewall that has no such rule, and a FreeBSD guest got no address. A new rule set the checksum to 0, which means "none" in this protocol. The first tests were good. After it was published, it turned out that it broke the addresses of *all* guests with a certain emulated network card, the e1000, and it was withdrawn. [[20]](#r20)[[21]](#r21)

**The captures.** A NetBSD guest with an e1000 card still got no address. One developer measured at two points in the same host:

![The DHCP server's answer passes virbr0, where a capture shows checksum 0, then vnetNNN, where a second capture shows a bad checksum, and then the guest, which throws it away](./figures/dhcp.svg)
*Figure 21: With only the first capture the new rule works. The second one, one step closer to the guest, shows that something behind it writes into the field again.*

At the bridge `virbr0` the checksum was 0, as planned. At `vnetNNN`, the last stretch to the guest, it was wrong again. The counter of the rule showed that the packets had passed it. [[22]](#r22)

**What was changed.** libvirt 11.0.0 contains a rule of another kind. It computes the complete checksum when the packet leaves the bridge. [[23]](#r23)

**The rule**: a capture is right for its own point and for no other. Between the tap and the receiver, the packet can still change. In one sentence: Callum wrote "lid closed", and that was true at his gate.

# Build your own
A notebook, a reader that refuses torn pages, two gates, and two watches. All in Python without extra libraries. No administrator rights are needed, because the program writes the packets itself.

<a id="by-23"></a>
## `BY-23` Write, Read & Compare
<!-- Build Your Own | Four steps | From one packet in a file to the lost pieces between two files -->
**Step 1: write a file.** The function `packet` builds the headers, `write` puts the 24 and 16 bytes in front. `struct.pack` turns numbers into bytes: `H` makes two, `I` four, `!` puts the largest first, `<` the smallest. `fold` adds up a packet for its checksum, the number by which a receiver notices damage. Its output stands in [pcap & pcapng Formats](#fo-17).

```python
# Step 1: write a capture file with one packet in it, and print all its bytes.
# Run: python3 step1.py
import os
import struct
import tempfile

CLIENT, SERVER = ("192.0.2.10", 51000), ("198.51.100.80", 80)       # addresses for documentation
START = 1798611600                                                  # 30 December 2026, 06:20:00 UTC


def fold(data):                                                     # the checksum of IP and TCP, not yet inverted
    data += bytes(len(data) % 2)
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return total


def packet(source, to, seq, ack, flags, data=b"", options=b"", window=502, number=0):
    a, b = (bytes(map(int, address.split("."))) for address, port in (source, to))
    tcp = struct.pack("!HHIIBBHHH", source[1], to[1], seq, ack, (20 + len(options)) << 2, flags, window, 0, 0)
    tcp += options + data
    check = 0xFFFF - fold(a + b + struct.pack("!HH", 6, len(tcp)) + tcp)
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(tcp), number, 0x4000, 64, 6, 0, a, b)
    ip = ip[:10] + struct.pack("!H", 0xFFFF - fold(ip)) + ip[12:]
    macs = bytes.fromhex("00005e005301 00005e005310" if source == CLIENT else "00005e005310 00005e005301")
    return macs + b"\x08\x00" + ip + tcp[:16] + struct.pack("!H", check) + tcp[18:]


def write(name, records, snap=262144):
    with open(name, "wb") as file:
        file.write(struct.pack("<IHHIIII", 0xA1B2C3D4, 2, 4, 0, 0, snap, 1))
        for time, frame in records:                                 # time in microseconds
            kept = frame[:snap]
            file.write(struct.pack("<IIII", time // 10**6, time % 10**6, len(kept), len(frame)) + kept)


HELLO = bytes.fromhex("020405b4 0402 080a 00001000 00000000 01 030307")  # the options of the first packet
SYN = packet(CLIENT, SERVER, 1000, 0, 0x02, options=HELLO, window=64240, number=7)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        name = os.path.join(folder, "one.pcap")
        write(name, [(START * 10**6 + 250000, SYN)])
        data = open(name, "rb").read()
    print(len(data), "bytes: 24 for the file, 16 for the line,", len(SYN), "for the packet")
    for at in [0, 16, *range(24, len(data), 16)]:
        end = 24 if at == 16 else at + 16
        print(f"{at:3}  {data[at:end].hex(' ')}")
```

**Step 2: read it.** The reader takes nothing for granted. It finds out the byte order, and it refuses a file that ends too early, that claims impossible lengths, or that's something else.

```python
# Step 2: read a capture file and print one line per packet. Broken files are refused with a reason.
# Run: python3 step2.py          or with a file: python3 step2.py server.pcap
import sys
from step1 import *

KINDS = {0xA1B2C3D4: 1, 0xA1B23C4D: 1000}                           # units per microsecond


def read(name):
    with open(name, "rb") as file:
        data = file.read()
    if data[:4] == b"\n\r\r\n":
        raise ValueError("this is pcapng, the newer format")
    order = next((o for o in "<>" if len(data) >= 24 and struct.unpack(o + "I", data[:4])[0] in KINDS), None)
    if order is None:
        raise ValueError("not a capture file")
    magic, major, _, _, _, snap, link = struct.unpack(order + "IHHIIII", data[:24])
    if major != 2 or link & 0xFFFF != 1:
        raise ValueError(f"version {major}, link type {link & 0xFFFF}: this reader knows 2 and Ethernet (1)")
    at, records = 24, []
    while at < len(data):
        if at + 16 > len(data):
            raise ValueError(f"the file ends inside the line of packet {len(records) + 1}")
        seconds, part, kept, length = struct.unpack(order + "IIII", data[at:at + 16])
        if kept > length or kept > 262144:
            raise ValueError(f"packet {len(records) + 1} claims {kept} kept bytes of {length}")
        if at + 16 + kept > len(data):
            raise ValueError(f"the file ends inside packet {len(records) + 1}")
        records.append((seconds * 10**6 + part // KINDS[magic], data[at + 16:at + 16 + kept], length))
        at += 16 + kept
    return records


def parse(frame):                                                   # what the headers say, or None
    if len(frame) < 54 or frame[12:15] != b"\x08\x00\x45" or frame[23] != 6:
        return None
    total, number = struct.unpack("!HH", frame[16:20])
    source, to, seq, ack, offset, flags, window = struct.unpack("!HHIIBBH", frame[34:50])
    header = 14 + 20 + (offset >> 4) * 4
    if offset >> 4 < 5 or 14 + total < header:
        return None
    return dict(source=source, to=to, seq=seq, ack=ack, flags=flags, window=window, number=number,
                length=14 + total - header, options=frame[54:header], header=header, data=frame[header:14 + total])


def name_flags(flags):
    return "".join(letter for bit, letter in ((2, "S"), (1, "F"), (4, "R"), (8, "P"), (16, ".")) if flags & bit)


def show(records):
    for count, (time, frame, length) in enumerate(records, 1):
        p = parse(frame)
        text = "not plain IPv4 with TCP" if p is None else (
            f"{p['source']} > {p['to']} [{name_flags(p['flags'])}] seq {p['seq']} ack {p['ack']} length {p['length']}")
        cut = "" if len(frame) == length else f"   ({len(frame)} of {length} bytes kept)"
        print(f"{count:3}  {(time % 60_000_000) / 1e6:9.6f}  {text}{cut}")


if __name__ == "__main__":
    try:
        if len(sys.argv) > 1:
            show(read(sys.argv[1]))
        else:
            with tempfile.TemporaryDirectory() as folder:
                name = os.path.join(folder, "one.pcap")
                for snap in (262144, 60):
                    write(name, [(START * 10**6 + 250000, SYN)], snap)
                    show(read(name))
                whole = open(name, "rb").read()
                for title, data in (("a cut file", whole[:70]), ("a text", b"GET / HTTP/1.1\r\n" * 3)):
                    open(name, "wb").write(data)
                    try:
                        show(read(name))
                    except ValueError as problem:
                        print(f"{title}: {problem}")
    except (OSError, ValueError) as problem:
        sys.exit(f"can't read it: {problem}")
```

```text
$ python3 step2.py
  1   0.250000  51000 > 80 [S] seq 1000 ack 0 length 0
  1   0.250000  51000 > 80 [S] seq 1000 ack 0 length 0   (60 of 74 bytes kept)
a cut file: the file ends inside packet 1
a text: not a capture file
```

The second line is the same packet with a snap length of 60. The addresses and the numbers survive. The last 14 bytes, with the factor for the window, are gone.

**Step 3: two gates.** The download itself is in [`download.py`](./build/download.py), which you copy into the same folder. It only says which packet goes out when, and which ones get lost. New here are the two notebooks and the comparison.

```python
# Step 3: one download, written down at both ends, and the two files side by side.
# Run: python3 step3.py          python3 step3.py 60 keeps 60 bytes per packet
#      python3 step3.py files    leaves server.pcap and client.pcap in this folder
import sys
from download import *
from step2 import *


def notebooks(log, ahead=0, there=WAY, back=WAY):                   # what each end sees. The server's clock may be ahead
    server, client = [], []
    for who, time, frame, gone in log:
        here, other, way = (client, server, there) if who == "client" else (server, client, back)
        here.append((time + (ahead if here is server else 0), frame))
        if not gone:
            other.append((time + way + (ahead if other is server else 0), frame))
    base = START * 10**6
    return [sorted(((base + time, frame) for time, frame in book), key=lambda line: line[0]) for book in (server, client)]


def compare(server, client):                                        # match by IP number and sequence number, never by time
    def lines(records, port):
        return {(p["number"], p["seq"]): (time, p) for time, frame, _ in records
                if (p := parse(frame)) and p["source"] == port and p["length"]}
    sent, came = lines(server, 80), lines(client, 80)
    print(f"server: {len(sent)} pieces sent     client: {len(came)} pieces received")
    for key in sorted(sent.keys() - came.keys()):
        time, p = sent[key]
        again = [k for k in sent if k[1] == key[1] and k[0] > key[0]]
        text = "never sent again"
        if again:
            wait = (sent[again[0]][0] - time) / 1000
            text = f"sent again after {wait:.1f} ms as IP number {again[0][0]}, " + ("arrived" if again[0] in came else "lost too")
        print(f"  lost: piece {(p['seq'] - S0 - 1) // SIZE + 1}, IP number {key[0]}, {text}")
    print(f"  only at the client: {len(came.keys() - sent.keys())}")


def both(folder, log, snap=262144, ahead=0, there=WAY, back=WAY):
    names = [os.path.join(folder, n) for n in ("server.pcap", "client.pcap")]
    for name, records in zip(names, notebooks(log, ahead, there, back)):
        write(name, records, snap)
    return names


if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) > 1 else "262144"
    if word == "files":
        print("written:", *both(".", download()))
    elif word.isascii() and word.isdigit() and 54 <= int(word) <= 262144:
        with tempfile.TemporaryDirectory() as folder:
            names = both(folder, download(), int(word))
            for name in names:
                print(f"{os.path.basename(name)}: {len(read(name))} packets, {os.path.getsize(name):,} bytes")
            compare(*map(read, names))
    else:
        sys.exit("python3 step3.py, or a number of bytes to keep (54 to 262144), or files")
```

Its output is the one in [Two-Sided Captures](#ca-08). `python3 step3.py files` leaves both files in the folder. Open them in Wireshark, or read them with `tcpdump -nn -r client.pcap`.

**Break it: only the label.** Keep 60 bytes per packet:

```text
$ python3 step3.py 60
server.pcap: 80 packets, 6,104 bytes
client.pcap: 78 packets, 5,952 bytes
server: 42 pieces sent     client: 40 pieces received
  lost: piece 12, IP number 514, sent again after 200.1 ms as IP number 537, arrived
  lost: piece 31, IP number 533, sent again after 200.0 ms as IP number 544, arrived
  only at the client: 0
```

The files shrink to a tenth, and the two lost pieces are still found. That's Callum's third rule. What you can't do any more is see the photo or multiply the window.

**Step 4: two watches.** The server's clock is wrong. The fastest packet of each direction tells by how much.

```python
# Step 4: the server's clock is wrong. Find out by how much, from the two files alone.
# Run: python3 step4.py 40              the server's clock is 40 ms ahead
#      python3 step4.py 40 120 80       and the way there takes 120 ms, the way back 80
import sys
from step3 import *


def ways(server, client):                                           # the shortest time in each direction, as the clocks tell it
    def times(records):
        return {(p["source"], p["number"]): time for time, frame, _ in records if (p := parse(frame))}
    s, c = times(server), times(client)
    pairs = s.keys() & c.keys()
    return (min(s[k] - c[k] for k in pairs if k[0] != 80), min(c[k] - s[k] for k in pairs if k[0] == 80))


if __name__ == "__main__":
    try:
        if len(sys.argv) not in (1, 2, 4):
            raise ValueError
        ahead, there, back = [int(w) for w in sys.argv[1:]] + [0, 100, 100][len(sys.argv) - 1:]
        if not (-10**6 <= ahead <= 10**6 and 1 <= there <= 1000 and 1 <= back <= 1000):
            raise ValueError
    except ValueError:
        sys.exit("python3 step4.py AHEAD [THERE BACK], whole milliseconds, ways from 1 to 1000")
    there, back = there * 1000, back * 1000
    with tempfile.TemporaryDirectory() as folder:
        log = download(there=there, back=back)
        server, client = map(read, both(folder, log, ahead=ahead * 1000, there=there, back=back))
    to, fro = ways(server, client)
    print(f"client to server: {to / 1000:.1f} ms by the two clocks, server to client: {fro / 1000:.1f} ms")
    print(f"round trip: {(to + fro) / 1000:.1f} ms, whatever the clocks say")
    print(f"the server's clock is ahead by {(to - fro) / 2000:.1f} ms, if both ways take equally long")
    print(f"if they don't, this estimate is off by {(to + fro) / 2000:.1f} ms at most")
```

**Break it: the wrong clock.** The output for 40 stands in [Clock Alignment](#fo-18). `python3 step4.py 140` shows 240 ms for one way and -40 for the other: answers arrive before they were sent. The one-way times are nonsense, their sum is still right. Step 3 compares by numbers, so a wrong clock can't disturb it.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Three tasks from a filter to a file that may leave the house -->
Each answer is a file of its own in `build/`.

**1.** Write a filter that keeps only packets with a certain flag. How many packets of the client's file have a SYN, how many a reset?

<details><summary>Answer</summary>

```python
# Exercise 1: a filter for single flags, like tcpdump's tcp[tcpflags].
from step3 import *


def wanted(records, bits):
    return [r for r in records if (p := parse(r[1])) and p["flags"] & bits]


with tempfile.TemporaryDirectory() as folder:
    client = read(both(folder, download())[1])
print("with SYN:")
show(wanted(client, 0x02))
print("with RST:", len(wanted(client, 0x04)), "   with PSH:", len(wanted(client, 0x08)))
```

```text
$ python3 answer1.py
with SYN:
  1   0.000000  51000 > 80 [S] seq 1000 ack 0 length 0
  2   0.200000  80 > 51000 [S.] seq 7000 ack 1001 length 0
with RST: 0    with PSH: 2
```

Two packets open the connection, none resets it. The two with PSH are the request and the last piece.

</details>

**2.** Take piece 20 out of the client's file, as if tcpdump had been too slow. What does step 3 say, and how do you clear the network?

<details><summary>Answer</summary>

```python
# Exercise 2: piece 20 is missing in the client's file. Did the network lose it, or did the notebook?
from step3 import *

with tempfile.TemporaryDirectory() as folder:
    server, client = map(read, both(folder, download()))
place = S0 + 1 + SIZE * 19
client = [r for r in client if parse(r[1])["seq"] != place or not parse(r[1])["length"]]   # tcpdump on the client was too slow
compare(server, client)
sent = {parse(f)["seq"]: parse(f)["length"] for _, f, _ in server if parse(f)["source"] == 80}
came = {parse(f)["seq"] for _, f, _ in client}
confirmed = max(parse(f)["ack"] for _, f, _ in client if parse(f)["source"] != 80)
for seq in sorted(sent.keys() - came):
    if sent[seq] and seq + sent[seq] <= confirmed:
        print(f"piece {(seq - S0 - 1) // SIZE + 1}: the client confirmed it, so it came. The notebook missed it.")
```

```text
$ python3 answer2.py
server: 42 pieces sent     client: 39 pieces received
  lost: piece 12, IP number 514, sent again after 200.1 ms as IP number 537, arrived
  lost: piece 20, IP number 522, never sent again
  lost: piece 31, IP number 533, sent again after 200.0 ms as IP number 544, arrived
  only at the client: 0
piece 20: the client confirmed it, so it came. The notebook missed it.
```

"Never sent again" is the hint. A server doesn't give up on a lost piece while the connection goes on. The proof is the receipt: the client confirmed bytes that aren't in its own file.

</details>

**3.** The file has to go to another company. What does each snap length still show of the request? Then write a cleaner that keeps the evidence.

<details><summary>Answer</summary>

```python
# Exercise 3: what of the request is left at which snap length, and a file that may leave the house.
from step3 import *

with tempfile.TemporaryDirectory() as folder:
    log = download()
    for snap in (66, 96, 128, 262144):
        request = next(p for _, f, _ in read(both(folder, log, snap)[1]) if (p := parse(f)) and p["length"] == len(REQUEST))
        print(f"-s {snap:<6} {request['data']!r}")

    names = {}                                                      # one list for both files, or the same host gets two names

    def clean(records):                                             # headers only, addresses replaced
        result = []
        for time, frame, length in records:
            p = parse(frame)
            if p is None:
                continue                                            # what this program doesn't understand stays at home
            head = bytearray(frame[:p["header"]])
            for at in (26, 30):
                old = bytes(head[at:at + 4])
                head[at:at + 4] = bytes([10, 0, 0, names.setdefault(old, len(names) + 1)])
            head[0:12] = bytes(12)
            head[24:26] = head[50:52] = b"\0\0"                     # the old checksums would give the old addresses away
            result.append((time, bytes(head) + bytes(len(frame) - len(head)), length))
        return result
    server, client = map(read, both(folder, log))
    write("server-clean.pcap", [(t, f) for t, f, _ in clean(server[1:])])   # one capture may well start a packet later
    write("client-clean.pcap", [(t, f) for t, f, _ in clean(client)])
    server, client = read("server-clean.pcap"), read("client-clean.pcap")
    assert server[0][1][26:30] == client[1][1][26:30]               # the server has the same new address in both
    compare(server, client)
    text = open("server-clean.pcap", "rb").read() + open("client-clean.pcap", "rb").read()
    print("cookie left:", b"session" in text, "   old addresses left:", bytes([192, 0, 2, 10]) in text or bytes([198, 51, 100, 80]) in text)
```

```text
$ python3 answer3.py
-s 66     b''
-s 96     b'GET /photos/42 HTTP/1.1\r\nHost:'
-s 128    b'GET /photos/42 HTTP/1.1\r\nHost: www.photos.example\r\nCookie: ses'
-s 262144 b'GET /photos/42 HTTP/1.1\r\nHost: www.photos.example\r\nCookie: session=7f3a91\r\n\r\n'
server: 42 pieces sent     client: 40 pieces received
  lost: piece 12, IP number 514, sent again after 200.1 ms as IP number 537, arrived
  lost: piece 31, IP number 533, sent again after 200.0 ms as IP number 544, arrived
  only at the client: 0
cookie left: False    old addresses left: False
```

With 96 bytes the address of the photo is still there, with 128 the beginning of the cookie. So the cleaner keeps the headers, overwrites everything behind them with zeros, and writes two new files. It replaces the addresses with one common list for both files. With a list per file, the same server would get two names as soon as one capture starts later. And it empties the checksums, because they were computed from the old addresses. The lost pieces can still be found. Ports, times and sizes remain, and so does the pattern of who talked how much.

</details>

The other programs of this page: `lines.py` (tcpdump's lines), `bill.py` (the 1,120 ms; `python3 bill.py steps` prints the times of the slow motion), `filters.py`, `shapes.py`, `bpf.py`, `offload.py`, `sizes.py` and `tls.py`.

# Reference
For looking up: the usual errors and the sources.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Look it up | Ten sentences from real discussions, and what's true -->
| People say | What's true |
|---|---|
| "tcpdump shows what's on the cable" | it shows what's between the kernel and the driver. The card still cuts and fills in ([KT-16](#kt-16)) |
| "The packet is in the capture, so the firewall let it in" | the tap comes before the firewall on the way in ([KT-13](#kt-13)) |
| "The packet isn't in the client's file, so the network lost it" | or the capture missed it. Look at "dropped by kernel" and at the receipts ([CA-08](#ca-08)) |
| "cksum incorrect: the network damages our data" | on the sending machine it's normal. On the receiving one it's a real sign only after a real cable, not between virtual machines or containers on one host ([KT-16](#kt-16), [RC-22](#rc-22)) |
| "It arrived 40 ms before it was sent" | two clocks. Compare numbers, not times ([FO-18](#fo-18)) |
| "It's encrypted, so a capture is useless" | loss, distance, windows and the server's time are all visible with TLS over TCP ([FO-19](#fo-19)) |
| "It's encrypted, so the file is harmless" | names, addresses, times and sizes are in it ([CA-10](#ca-10)) |
| "With the server's private key we can read it" | not with TLS 1.3. You need the key log of that connection ([FO-19](#fo-19)) |
| "`-G` and `-W` make a ring" | `-C` and `-W` do. With `-G`, tcpdump ends after the last file ([CA-09](#ca-09)) |
| "Two lost packets cost two round trips" | here one of them cost nothing ([CV-11](#cv-11)) |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | libpcap manual, `pcap-savefile(5)`, January 2025 [link](https://www.tcpdump.org/manpages/pcap-savefile.5.html) | `read` |
| <a id="r2"></a>2 | tcpdump manual, `tcpdump(1)` [link](https://www.tcpdump.org/manpages/tcpdump.1.html) | `read` |
| <a id="r3"></a>3 | libpcap manual, `pcap-filter(7)` [link](https://www.tcpdump.org/manpages/pcap-filter.7.html) | `read` |
| <a id="r4"></a>4 | libpcap manual, `pcap-tstamp(7)` [link](https://www.tcpdump.org/manpages/pcap-tstamp.7.html) | `read` |
| <a id="r5"></a>5 | Linux 6.18, `net/core/dev.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/core/dev.c) | `read` |
| <a id="r6"></a>6 | Linux 6.18, `net/packet/af_packet.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/packet/af_packet.c) | `read` |
| <a id="r7"></a>7 | Linux 6.18, `include/uapi/linux/if_packet.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/uapi/linux/if_packet.h) | `read` |
| <a id="r8"></a>8 | libpcap 1.10.5, `pcap-linux.c` [link](https://raw.githubusercontent.com/the-tcpdump-group/libpcap/libpcap-1.10.5/pcap-linux.c) | `read` |
| <a id="r9"></a>9 | McCanne, Jacobson, "The BSD Packet Filter", USENIX Winter 1993 [link](https://www.tcpdump.org/papers/bpf-usenix93.pdf) | `read` |
| <a id="r10"></a>10 | "PCAP Now Generic (pcapng) Capture File Format", draft 06, September 2026 [link](https://www.ietf.org/archive/id/draft-ietf-opsawg-pcapng-06.txt) | `read` |
| <a id="r11"></a>11 | Wireshark User's Guide, "TCP Analysis" [link](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvTCPAnalysis.html) | `read` |
| <a id="r12"></a>12 | Wireshark Wiki, "Offloading" [link](https://wiki.wireshark.org/CaptureSetup/Offloading) | `read` |
| <a id="r13"></a>13 | RFC 9850, "The SSLKEYLOGFILE Format for TLS", July 2026 [link](https://www.rfc-editor.org/rfc/rfc9850.txt) | `read` |
| <a id="r14"></a>14 | Wireshark Wiki, "TLS" [link](https://wiki.wireshark.org/TLS) | `read` |
| <a id="r15"></a>15 | Wireshark manual, `editcap(1)` [link](https://www.wireshark.org/docs/man-pages/editcap.html) | `read` |
| <a id="r16"></a>16 | AWS, "Understand traffic mirror target concepts" [link](https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-considerations.html) | `read` |
| <a id="r17"></a>17 | Kubernetes, "Debug Running Pods" [link](https://kubernetes.io/docs/tasks/debug/debug-application/debug-running-pod/) | `read` |
| <a id="r18"></a>18 | Theo Julienne, GitHub, "Debugging network stalls on Kubernetes", November 21, 2019 [link](https://github.blog/engineering/infrastructure/debugging-network-stalls-on-kubernetes/) | `read` |
| <a id="r19"></a>19 | Marek Majkowski, Cloudflare, "The story of one latency spike", November 19, 2015 [link](https://blog.cloudflare.com/the-story-of-one-latency-spike/) | `read` |
| <a id="r20"></a>20 | Laine Stump, libvirt, patch "add rule to nftables backend that zeroes checksum of DHCP responses", October 25, 2024 [link](https://lists.libvirt.org/archives/list/devel@lists.libvirt.org/thread/66VWWRRLYUSAG2PIIC6EZYYBHONFD4QH/) | `read` |
| <a id="r21"></a>21 | Laine Stump, libvirt, the patch that takes it back, October 30, 2024 [link](https://lists.libvirt.org/archives/list/devel@lists.libvirt.org/thread/IAELOESFKDQB4XSBUJEYI4FDKAMAOLDR) | `read` |
| <a id="r22"></a>22 | libvirt mailing list, discussion of the captures, October 29, 2024 [link](https://lists.libvirt.org/archives/list/devel@lists.libvirt.org/message/DEGDOA6I3WBX2VNVMGN6QGM65X2ADRZ3) | `read` |
| <a id="r23"></a>23 | libvirt 11.0.0, `src/network/network_nftables.c` [link](https://raw.githubusercontent.com/libvirt/libvirt/v11.0.0/src/network/network_nftables.c) | `read` |
| <a id="r24"></a>24 | RFC 9001, "Using TLS to Secure QUIC" [link](https://www.rfc-editor.org/rfc/rfc9001.txt) | `read` |
| <a id="r25"></a>25 | Wireshark Wiki, "Ethernet capture setup" [link](https://wiki.wireshark.org/CaptureSetup/Ethernet) | `read` |
| <a id="r26"></a>26 | Cilium 1.18, "BPF and XDP Reference Guide: Program Types" [link](https://docs.cilium.io/en/v1.18/reference-guides/bpf/progtypes/) | `read` |
| <a id="r27"></a>27 | Linux 6.18, `drivers/net/loopback.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/net/loopback.c) | `read` |
| <a id="r28"></a>28 | Linux 6.18, `drivers/net/veth.c`: `VETH_FEATURES` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/net/veth.c) | `read` |
| <a id="r29"></a>29 | Wireshark manual, `mergecap(1)` [link](https://www.wireshark.org/docs/man-pages/mergecap.html) | `read` |
| <a id="r30"></a>30 | Wireshark User's Guide, "TCP Stream Graphs" [link](https://www.wireshark.org/docs/wsug_html_chunked/ChStatTCPStreamGraphs.html) | `read` |
| <a id="r31"></a>31 | RFC 9849, "TLS Encrypted Client Hello" [link](https://www.rfc-editor.org/rfc/rfc9849.txt) | `read` |
| <a id="r32"></a>32 | RFC 8446, "TLS 1.3", section 5.4 [link](https://www.rfc-editor.org/rfc/rfc8446.txt) | `read` |
| <a id="r33"></a>33 | "Everything curl", SSLKEYLOGFILE [link](https://everything.curl.dev/usingcurl/tls/sslkeylogfile.html) | `read` |
