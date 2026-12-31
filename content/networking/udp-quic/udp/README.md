<!-- NW-11.43 | deep | M -->
# UDP
`NW-11.43` [Networking](../../README.md) › Transport › UDP & QUIC · about 68 minutes

UDP sends single messages from one program to another and promises nothing: not that they arrive, not in which order, not that anybody was there. That sounds like a flaw, and it's the reason why voices, games and the address book of the internet use it. After this page you can read its 8 bytes of header, decide when to take UDP and when not, compute how long a program may sleep before messages vanish without a trace, find the counter that proves it, and build a server that strangers can't use as a weapon.

**Needs**: [Sockets & Ports](../../tcp/sockets-ports/README.md), [Packet Encapsulation](../../network-models/packet-encapsulation/README.md). **Leads to**: [QUIC](../quic/README.md), [DNS Resolution](../../dns/dns-resolution/README.md), [WebRTC](../../other-protocols/webrtc/README.md), [DoS & DDoS Protection](../../../security/web-defenses/dos-ddos-protection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Pigeon Post</a></td><td>Why a message that may get lost can be just right</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Forged Sender</a></td><td>How a small note can bury somebody who never asked</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Datagram</a></td><td>The same notes between two computers</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Using UDP -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Using UDP</h3>
    <h8>Which one, and how</h8></td>
    <td nowrap><code>US-04</code></td><td><a href="#us-04">TCP vs. UDP</a></td><td>When to take UDP, and when that's a mistake</td></tr>
    <tr><td nowrap><code>US-05</code></td><td><a href="#us-05">UDP Sockets</a></td><td>Which calls there are, and what one send has to do with one receive</td></tr>
    <tr><td nowrap><code>US-06</code></td><td><a href="#us-06">Datagram Size Limits</a></td><td>How large a datagram may be, and how large it should be</td></tr>
    <!-- What You Add -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>What You Add</h3>
    <h8>What UDP leaves to you</h8></td>
    <td nowrap><code>AR-07</code></td><td><a href="#ar-07">Application-Level Reliability</a></td><td>Which duties of TCP a UDP program takes over or gives up</td></tr>
    <tr><td nowrap><code>AR-08</code></td><td><a href="#ar-08">Real-Time Data</a></td><td>When a lost datagram is better than a late one</td></tr>
    <tr><td nowrap><code>AR-09</code></td><td><a href="#ar-09">Application Congestion Control</a></td><td>How fast a program may send when nobody slows it down</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 29 minutes</td></tr>
    <!-- Datagram Format -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Datagram Format</h3>
    <h8>Eight bytes and a payload</h8></td>
    <td nowrap><code>DF-10</code></td><td><a href="#df-10">UDP Header</a></td><td>What each of the 8 bytes says, read from a real question and its answer</td></tr>
    <tr><td nowrap><code>DF-11</code></td><td><a href="#df-11">Checksum & Pseudo-Header</a></td><td>What the checksum catches, what it misses, and when it may be zero</td></tr>
    <!-- Loss in the Host -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Loss in the Host</h3>
    <h8>Where datagrams vanish</h8></td>
    <td nowrap><code>PL-12</code></td><td><a href="#pl-12">Receive Buffer Overflow</a></td><td>How many datagrams wait for a sleeping program before the next one is lost</td></tr>
    <tr><td nowrap><code>PL-13</code></td><td><a href="#pl-13">UDP Drop Counters</a></td><td>Where to look when 3 % are missing and nobody has an error</td></tr>
    <tr><td nowrap><code>PL-14</code></td><td><a href="#pl-14">Asynchronous Socket Errors</a></td><td>Why the second send reports the failure of the first</td></tr>
    <!-- Throughput -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Throughput</h3>
    <h8>A million per second</h8></td>
    <td nowrap><code>TH-15</code></td><td><a href="#th-15">UDP Batching</a></td><td>How to send a million datagrams without a million system calls</td></tr>
    <tr><td nowrap><code>TH-16</code></td><td><a href="#th-16">Receive-Side Scaling</a></td><td>How one busy port uses more than one core</td></tr>
    <!-- Reflection Attacks -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reflection Attacks</h3>
    <h8>Your port as a weapon</h8></td>
    <td nowrap><code>RA-17</code></td><td><a href="#ra-17">Amplification Factors</a></td><td>How a small question becomes a terabit</td></tr>
    <tr><td nowrap><code>RA-18</code></td><td><a href="#ra-18">Address Validation & BCP 38</a></td><td>Two rules that would have protected the Dunnes</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">GitHub (2018)</a></td><td>1.35 terabits a second, sent by strangers' servers</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">A Million Packets per Second (2015)</a></td><td>What Cloudflare had to do to one port, step by step</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Five Seconds for a Name (2017)</a></td><td>One datagram lost inside the machine, and a wait that everybody blamed on DNS</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Numbered Notes</a></td><td>How a program builds order, repair and a deadline on top of UDP</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It: Forged Questions</a></td><td>Be the stranger, bury the Dunnes, then add the word</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Five questions with their answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>What's said about UDP, and what's true</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The sums and the words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A bicycle race in the mountains, a newspaper in the valley, and pigeons in between. No computer needed.

<a id="id-01"></a>
## `ID-01` Pigeon Post
<!-- The Idea | A scene | Why a message that may get lost can be just right -->
It's a time before radio. Fergus sits on a mountain pass with a telescope and watches a bicycle race. Every four minutes he writes the standings on a small piece of paper, ties it to a pigeon, and lets it fly. The first one leaves at 10:00. Twenty minutes later it lands at the newspaper in the valley, where Nerys takes the notes out of the loft and chalks the standings on a big board in the window.

![A wooden hut in two parts, one of them on wheels, with wire over the openings and pigeons in a cage on its roof. Two soldiers stand beside it](./figures/pigeon-loft.jpg)
*Figure 1: A real loft: a German one on wheels, captured at Roye in France in 1918. Look at the cage on the roof, where the pigeons sit. Photo: David McLellan, 1918, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:The_Hundred_Days_Offensive,_August-november_1918_Q9283.jpg).*

![A pass on the left with Fergus and a valley on the right with Nerys and her loft. Five birds are in the air between them, one of them is caught by a hawk](./figures/pass.svg)
*Figure 2: One note, one bird. Five birds are always on their way, and nobody at either end can see what happens in between.*

A note arrives whole, or it doesn't arrive. Nobody signs for it. Fergus lets a bird go and never learns what became of it. The bird of 10:04 may even land before the bird of 10:00, if the first one took a detour.

That sounds careless. For the board in the window it's just right. Say the note of 10:24 is taken by a hawk. Four minutes behind it comes the note of 10:28, and it says everything better, because it's newer. Asking for the old one would be work for nothing.

But there's also the evening edition, and it prints the complete list of the day. There a hole hurts. So Fergus does something simple: he writes a **number** on each note.

![Four pictures. Fergus sends note 7 at 10:24 and note 8 at 10:28. At 10:48 Nerys has 6 and 8 in her hand and sees the hole. She sends a bird back with the words 7, please. At 11:28 note 7 is there](./figures/notes.svg)
*Figure 3: The birds promise nothing. The number on the note shows the hole, and a bird in the other direction closes it.*

The repair took 40 minutes: 20 up to the pass, 20 back down. In that time ten more notes landed, number 8 to number 17. Nerys could chalk each of them on the board at once. She didn't have to leave them unread until number 7 was there.

One hole is invisible even with numbers. If the very last note is lost, no higher number comes behind it and gives it away. So at the end Fergus sends one more bird: "That was number 20." And he sends it again, until she answers.

**Now the loft.** It has twelve perches. A bird sits there until Nerys takes off its note. All day that's plenty. Then the whole field rides over the pass at once, and Fergus lets twenty birds go together. Nerys is writing an article and has her back to the window.

![Three pictures. Twenty birds arrive at a loft with twelve perches while Nerys writes. Twelve sit down and eight fly on. Later Nerys finds twelve notes, and nothing tells her that there were twenty](./figures/full.svg)
*Figure 4: Eight notes made the whole way down the mountain and were lost at the window. The loft wasn't too small for the day. It was too small for this one minute.*

Fergus believes that all twenty are there. Nerys believes that there were twelve. Neither is told anything.

![Three pictures. A second helper takes the notes off as they come. A larger loft has forty perches. Fergus lets one bird go per minute](./figures/relief.svg)
*Figure 5: Three ways out: somebody who's always at the window, a bigger loft, or a Fergus who spreads his birds. If Nerys is too slow all day long, the bigger loft only fills up later.*

<a id="id-02"></a>
## `ID-02` Forged Sender
<!-- The Idea |  | How a small note can bury somebody who never asked -->
The newspaper also answers questions. Farms in the valley keep a basket of their own birds there, and whoever sends a note gets the answer by bird. One day a note lands in the loft: "Please send the complete list of all riders. The Dunne farm." The list has sixty sheets. Nerys is helpful. She opens the Dunnes' basket and sends sixty birds.

![Three pictures. A stranger ties a note to a bird and signs it with the Dunnes' name. Nerys sends sixty birds. The Dunnes stand before their white roof and never asked](./figures/trick.svg)
*Figure 6: One bird from a stranger became sixty birds for the Dunnes. Nerys did the work, and it was her good will that was used.*

The Dunnes never asked. Somebody who wanted to annoy them signed with their name. One bird moved sixty, and whoever sent it is nowhere to be seen. If the same note goes to every newspaper in the country, the farm disappears under pigeons.

Nerys can't tell from the paper who wrote it. So she makes a new rule:

![Three pictures. Nerys sends one bird to the Dunnes with a word. The Dunnes never asked and don't answer, so nothing more comes. Anton really asked, sends the word back and gets his sixty birds](./figures/heather.svg)
*Figure 7: One bird first, with a word that only somebody at that farm can read. The long answer goes to whoever sends the word back.*

The trick still sends the Dunnes one bird for one bird. That's no longer worth the trouble. Whoever really asks pays with one more flight there and back.

<a id="id-03"></a>
## `ID-03` Datagram
<!-- The Idea |  | The same notes between two computers -->
Computers send each other notes like these all the time. They're called **datagrams**: a short message with an address, which arrives whole or not at all. The rule book for them is **UDP**, the User Datagram Protocol, from 1980.

![Left a paper note with from, to and a text. Right the same as a datagram: address and number of the sender, address and number of the receiver, a length, a check number and the content](./figures/computer.svg)
*Figure 8: What stands on a datagram. There's no line for "please confirm", none for "number 7", and none for "slower, please". If a program wants that, it writes it into the text itself.*

| Word | At the newspaper | What it means |
|---|---|---|
| Datagram | one note | a message that travels alone and arrives whole or not at all |
| Address | the pass, the newspaper, a farm | the number of a computer on the network |
| Port | "for Nerys", not only "for the newspaper" | a number that says which program on the computer is meant |
| Loss | the hawk | a datagram that never arrives, and nobody is told |
| Receive buffer | the twelve perches | the place where datagrams wait until the program fetches them |
| Sequence number | the 7 on the note | a number that the sender's program adds, so that holes can be seen |
| Real time | the board in the window | uses in which something new is worth more than something complete |
| Reflection attack | the note signed "Dunne" | a small question with a forged sender, whose large answer hits somebody else |

**Where the picture stops being true.** A real pigeon only flies home. It knows one place, so it can carry a note in one direction, and for the way back somebody has to bring other birds up in a basket. A datagram has the address written on it and needs no basket to fly. But most homes and offices have a gatekeeper, who lets a note in only if somebody inside has written to its sender shortly before. And birds don't get in each other's way, however many there are. Datagrams share cables with everybody else's. If a program sends too many, it takes the room of others.

![A blue triangular stamp from 1899 with a flying pigeon and the words Great Barrier Island Pigeongram, Auckland, New Zealand, sixpence](./figures/pigeongram-stamp.jpg)
*Figure 9: This was once a real business. A stamp of the Great Barrier Pigeongram Agency in New Zealand, 1899, for a message by pigeon. Design: Harry Wrigg, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:MA_I149530_TePapa_Great-Barrier-Pigeongram_full.jpg). Scaled down.*

Engineers know the comparison too. The people who write the rules of the internet published a joke on 1 April 1990 that looks exactly like a real rule: how to send the internet's messages by pigeon. It warns that this takes long and carries little [[1]](#r1).

**Where you've met it.** In a call over the internet, when a syllable is missing and the talk simply goes on. In an online game, when another player jumps a little instead of standing still. And before nearly every website you open: your computer first asks for the site's address, and that small question is usually a datagram.

**In one breath.** A datagram is like a note on a pigeon: quick, whole or not at all, and nobody tells you if it's lost. That's just right for a voice or a game, where the next message replaces the last one, and whoever needs every message puts numbers on them and asks again. A server that answers such notes should first make sure that the sender's name is true, or it will be used to bury somebody else.

Which programs should work like this, and what exactly must they add themselves?

# Level 2: How it works
A year later the race is on the internet. Races run all over the world, and 10,000 bikes carry a small camera and a transmitter. Each sends 100 datagrams a second to one computer in Frankfurt. Fergus is now the program on a bike, and Nerys the program in Frankfurt that takes in **1,000,000 datagrams a second**. The words for this level:

- **Packet**: what travels through the network, up to 1,500 bytes on most of its way. A **byte** is eight **bits**, enough for one letter. A datagram lies inside a packet, behind a **header**, the lines on the envelope.
- **IP** is the part of the internet that carries packets to an **IP address** such as 198.51.100.53. **Router**: a computer on the way that passes packets on.
- **TCP** is the other way to send data. Two computers first agree with a short exchange, the **handshake**, and then have a **connection**. What goes in comes out at the other end as one **stream**: a row of bytes, complete and in order.
- **QUIC** is a newer way that does most of what TCP does, and it's built out of datagrams. Browsers use it for many websites.
- **Ethernet**: the rules for the cable itself. It adds 38 bytes to each packet.
- **Kernel**: the core of the operating system. It takes packets from the network card and hands them to programs. A program asks for something with a **system call**.
- **Socket**: a program's own mailbox at the kernel, bound to a port.
- **Queue**: things that wait in a line. The **receive buffer** is the queue of a socket.
- **Round trip**: the time to the other side and back. Here it's 200 ms (thousandths of a second; 1 ms is 1,000 µs).
- **DNS**: the address book of the internet. A program asks for a name and gets an IP address.
- **NAT**: the box at home or in the office that lets many devices share one public address. It remembers who's talking to whom, and forgets after some silence.
- **RFC**: the numbered documents in which the internet's rules are written.

![The way of a datagram: program on the bike, kernel, network with routers, network card with its ring, receive buffer of the socket, program in Frankfurt. Three places are marked where it can vanish](./figures/parts.svg)
*Figure 10: From the bike to the program. Most losses happen at the three red marks, and at none of them does the bike hear of it.*

This is the way of one datagram:

1. The program on the bike calls `sendto` with some bytes and an address. The kernel puts 8 bytes in front, passes the datagram to the network, and says "done". It means "I took it", not "it arrived".
2. Routers pass the packet on. If the queue of one of them is full, it throws the packet away.
3. The network card in Frankfurt puts the packet into a ring of waiting places. If the ring is full, the packet is gone.
4. The kernel looks at the port, finds the socket, and lays the datagram into its receive buffer. If that's full, the datagram is gone.
5. The program calls `recvfrom` and gets exactly one datagram, with the sender's address.

No step sends anything back. What the bike learns, it learns from an answer that the program writes itself.

## Reference receiver
| Parameter | Value | Origin |
|---|---|---|
| Way | São Paulo to Frankfurt, 200 ms round trip, 0.1 % of the packets lost at random, packets of up to 1,500 bytes | set |
| Sender, receiver | 192.0.2.10 port 51000, 198.51.100.53 port 53 for the DNS question | set |
| The same sender behind a NAT | seen as 203.0.113.7 port 40000 | set |
| Load | 10,000 bikes × 100 datagrams = 1,000,000 a second, with 1,200 bytes of content each | set |
| Load on the wire | (1,200 + 8 UDP + 20 IP + 38 Ethernet) × 8 × 1,000,000 = 10.1 Gbit/s, 1.01 Mbit/s per bike | calc |
| Voice of the commentator | 50 datagrams a second, one every 20 ms | set |
| Fergus's clock | 1 minute at the pass = 5 ms here: a note every 20 ms, a flight of 100 ms | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="us-04"></a>
## `US-04` TCP vs. UDP
<!-- Using UDP | Which one, and how | When to take UDP, and when that's a mistake -->
TCP is a messenger who comes back and reports. UDP is the pigeon. The question isn't which one is faster, since both travel through the same cables. The question is what a program does while something is missing.

| | TCP | UDP |
|---|---|---|
| Unit | a stream of bytes without borders | single messages |
| Before the first byte | a handshake of one round trip | nothing |
| Something is lost | TCP sends it again, and everything behind it waits | it's gone, the rest goes on |
| Order | kept | as they arrive |
| Receiver too slow | the sender is told to wait | datagrams vanish |
| Network too full | the sender slows down | the program has to do it |
| One sender, many receivers | not possible | possible inside one network: one datagram, and every computer that wants it gets a copy (multicast) |
| Header | at least 20 bytes | 8 bytes |

```mermaid
flowchart TB
    A{"Does something new<br/>replace what was lost?"} -->|"yes: voice, positions,<br/>measurements"| U["UDP, with numbers"]
    A -->|no| B{"One small question,<br/>one small answer?"}
    B -->|"yes: DNS, time"| V["UDP, ask again<br/>after a while"]
    B -->|no| C{"Many independent streams,<br/>or a changing network?"}
    C -->|yes| Q["QUIC, which stands on UDP"]
    C -->|no| T["TCP"]
```
*Figure 11: UDP for things that age, and for questions that fit on one note. For everything else somebody has already built the rest.*

The first datagram already carries the question. Over TCP it starts after one round trip, so on the reference way the answer is there after 400 ms instead of 200. [Three-Way Handshake](../../tcp/three-way-handshake/README.md) shows what that round trip buys.

A mistake that's made often: taking UDP for a file "because it's faster", then adding confirmations, repeats, order and pace. That's TCP again, with new bugs.

<a id="us-05"></a>
## `US-05` UDP Sockets
<!-- Using UDP |  | Which calls there are, and what one send has to do with one receive -->
One send makes one datagram, and one receive returns one datagram. Nerys never finds half a note on a perch, or two glued together. A stream has no such borders: what went in as three pieces may come out as one.

![Above, TCP: three sends of 3, 5 and 2 bytes become one row of ten bytes, and the reads cut it at other places. Below, UDP: three datagrams stay three datagrams, and the third is lost as a whole](./figures/borders.svg)
*Figure 12: TCP keeps every byte and loses the borders. UDP keeps the borders and may lose a whole message.*

The border has a trap. What doesn't fit into the program's memory is cut off and gone, it doesn't wait for the next call:

| Call for a datagram with 36 bytes | Returns | What happens to the rest |
|---|---|---|
| `recv(fd, buf, 512, 0)` | 36 | nothing is left |
| `recv(fd, buf, 20, 0)` | 20 | 16 bytes are thrown away |
| `recv(fd, buf, 20, MSG_TRUNC)` on Linux | 36, the real size | thrown away too, but the program can notice it [[2]](#r2) |
| `recvmsg` | 20, with `MSG_TRUNC` set in `msg_flags` | the same |

- **0 isn't the end.** A receive that returns 0 bytes got a datagram without content, which is allowed. A loop copied from a TCP server stops there.
- **`connect` sends nothing.** On a UDP socket it writes down one partner: from then on `send` needs no address, datagrams from anybody else are ignored, and errors find their way back ([PL-14](#pl-14)).
- **One socket serves everybody.** A TCP server has one socket per client. Nerys has one for 10,000 bikes and tells them apart by the sender's address in each datagram. [Sockets & Ports](../../tcp/sockets-ports/README.md) shows how the kernel finds the right socket.

<a id="us-06"></a>
## `US-06` Datagram Size Limits
<!-- Using UDP |  | How large a datagram may be, and how large it should be -->
A pigeon carries a small note, not a book. On paper a datagram may have 65,535 bytes. The way allows far less, and everything above it is cut into **fragments**, pieces that all have to arrive.

| Content | Limit | Where it comes from |
|---:|---|---|
| 65,507 bytes | the most that IPv4, today's older kind of address, allows | 65,535 − 20 − 8 (**calc**) |
| 9,216 | default on macOS | `net.inet.udp.maxdgram`. With 9,217 the call fails (`EMSGSIZE`, measured by `vanish.py`), unless the program raises `SO_SNDBUF` |
| 1,472 | one Ethernet packet | 1,500 − 20 − 8 (**calc**) |
| 1,232 | the smallest packet that IPv6, the newer kind, guarantees | 1,280 − 40 − 8 (**calc**) |
| 1,200 | what every way for QUIC must carry | RFC 9000 [[3]](#r3) |
| 512 | the old limit for DNS over UDP [[44]](#r44) | every computer must accept a packet of 576 bytes: 512 of content and 64 for headers [[45]](#r45) |

**Take 1,200 bytes** if you don't know the way. Fragments multiply the loss: a datagram with 8,192 bytes fills 8,200 / 1,480 = 5.5, so 6 packets, and at a loss of 0.1 % each it dies with 1 − 0.999⁶ = 0.60 % (**calc**). With 65,507 bytes it's 45 packets and 4.4 %. One lost piece, and all are thrown away.

**Linux cuts in silence.** The kernel remembers the limit of each way, as far as it knows it. By default a larger datagram is cut into fragments on the sending machine, and `sendto` reports success, over IPv4 and IPv6 alike [[41]](#r41)[[43]](#r43). (The manual page `udp(7)` promises the error `EMSGSIZE` here [[4]](#r4). The code and a newer manual page say otherwise [[40]](#r40).)

- **A datagram that fits** the known limit leaves with the mark "don't fragment". If a router further on allows less, it throws the datagram away and sends an error message back. The kernel notes the smaller limit and cuts from then on. The first datagram is lost. A socket with `connect` gets `EMSGSIZE` at its next call, any other hears nothing [[21]](#r21).
- **With the option `IP_MTU_DISCOVER` set to `IP_PMTUDISC_DO`**, `sendto` itself refuses what's larger than the known limit, with `EMSGSIZE` [[40]](#r40). A program that looks for the largest size that passes wants this.
- **macOS cuts as well.** Over the computer's connection to itself, whose packets hold 16,384 bytes, 30,000 bytes arrived whole once `SO_SNDBUF` was raised. With the option `IP_DONTFRAG` the same call failed with `EMSGSIZE` (tried on macOS 27.3).

How a program finds the limit of a way is told in [MTU & Fragmentation](../../network-models/mtu-fragmentation/README.md).

<a id="ar-07"></a>
## `AR-07` Application-Level Reliability
<!-- What You Add | What UDP leaves to you | Which duties of TCP a UDP program takes over or gives up -->
Numbers, "7, please", "that was number 20": Fergus and Nerys built what the birds lack. A program does the same. Each promise of TCP that's missing is either built by the program or given up on purpose.

| Duty | What the program does | A DNS question | QUIC |
|---|---|---|---|
| Notice loss | numbers its messages | the answer is the confirmation | packet numbers and confirmations |
| Repair | keeps the data, asks or repeats after a time limit | asks again after 5 s, 2 attempts in all (Linux with glibc) [[5]](#r5) | sends it again in a new packet |
| Order | sorts, or lets each message stand alone | one message | inside each stream only |
| Copies | remembers numbers. A copy may come up to 2 minutes late [[6]](#r6) | a second answer is ignored | each number counts once |
| Receiver too slow | tells the sender, or drops on purpose | small answers | the receiver says how much may still come |
| Network too full | slows down ([AR-09](#ar-09)) | one question at a time | required |
| Size | stays small ([US-06](#us-06)) | at most 1,400 bytes recommended, above that TCP [[7]](#r7) | 1,200 bytes, then it probes |
| NAT forgets | sends something small now and then, if it must | done before it matters | small empty messages |
| Is the sender real? | a word that has to come back ([RA-18](#ra-18)) | mostly nothing, hence [RA-17](#ra-17) | the same word, called a token |

What a simple protocol costs is shown by DNS. The question or its answer is lost with 1 − 0.999² = 0.2 % (**calc**). Then the program waits 5 s, 25 round trips. One lookup in 500 takes 5 s longer, and no server has an error in its log.

- **How long to wait**: RFC 8085 recommends 1 s as long as you know nothing about the way [[6]](#r6). After the first answer, measure, but never with a question that was sent twice: the answer could belong to either copy. The rest is told in [Retransmission](../../tcp/retransmission/README.md).
- **Copies are normal.** Whoever asks again gets some things twice. So make sure that doing it twice does no harm.
- **Silence closes the NAT.** A keepalive, a datagram that only says "I'm still here", holds it open. RFC 8085 doesn't recommend that in general. A program that can't do without sends one at most every 15 s, and less often where it can. NATs should remember for at least 2 minutes, and many don't [[6]](#r6). The Linux kernel forgets after 30 s if no answer ever came, and after 120 s if answers come and the exchange has lasted longer than two seconds [[8]](#r8). At one every 15 s a phone sends 5,760 a day (**calc**).
- **"Did my last message arrive?"** has no final answer. The confirmation can get lost too, and the confirmation of the confirmation. That's the [Two Generals Problem](../../../distributed-systems/fundamental-limits/two-generals-problem/README.md).
- **If you need six rows of this table, take QUIC.** Its builders have already found the mistakes that you're about to make. For games there are finished libraries: Valve's sends messages of both kinds over UDP, those that are repeated and those that aren't [[9]](#r9).

<a id="ar-08"></a>
## `AR-08` Real-Time Data
<!-- What You Add |  | When a lost datagram is better than a late one -->
A piece of a voice is worth something until the moment at which it should be heard. After that it's like the standings of 10:24 at noon.

The commentator's voice is cut into pieces of 20 ms, one datagram each. Piece 7 is lost. If order is kept, as TCP does it, nothing behind it may be handed to the program until the repeat is there:

![Time runs to the right. Pieces 8 to 17 arrive one after the other between 240 and 420 ms. Piece 7 arrives at 440 ms. With order kept, all of them are handed out at 440. Without it, each is played at its moment, and only piece 7 is silent](./figures/waiting.svg)
*Figure 13: One lost piece of 20 ms. In order, ten healthy pieces lie there unread, for up to 200 ms. Without order the listener misses 20 ms. Computed by build/step4.py.*

These are Nerys's ten notes, 8 to 17. TCP usually waits for more evidence than one missing number before it repeats, so there it takes somewhat longer. The problem has a name, [Head-of-Line Blocking](../../tcp/head-of-line-blocking/README.md).

**The jitter buffer.** Datagrams don't come evenly. One takes 100 ms, the next 113. So the receiver plays everything a fixed time later than it could, and uses that time to wait for late ones. How long is a trade: too short makes holes, too long makes people talk over each other.

![A curve falls from 100 percent silent pieces without a buffer over 1.9 percent at 40 ms to a floor of 0.1 percent](./figures/jitter.svg)
*Figure 14: Waiting helps against late pieces and never against lost ones. Note the uneven steps of the left axis. Model with an extra delay of 10 ms on average, computed by voice.py.*

By hand for 40 ms: 0.1 % are lost. Of the rest, each further 10 ms of waiting leave only 36.8 % still missing, so after four times that it's 0.368 × 0.368 × 0.368 × 0.368 = 1.8 %. (In a formula: e^(−40/10), with e = 2.718.) Together 1.93 %, one silent piece every 1.04 s. With 80 ms it's one every 14.98 s. Real delays have rare large peaks that this model lacks, so real programs measure and adjust the buffer while they run.

**Who does it this way**: Discord, a voice service for groups. Its voice data goes over UDP: a small header with a number and a time stamp, then the encrypted sound [[10]](#r10). In September 2018 it reported more than 2.6 million people talking at once, more than 220 Gbit/s and 120 million packets a second out of its servers [[11]](#r11). That's about 220 / 8 / 0.12 = 229 bytes per packet (**calc**). A voice is many small notes.

The same thinking fits positions in a game and readings of a sensor. It doesn't fit a payment.

<a id="ar-09"></a>
## `AR-09` Application Congestion Control
<!-- What You Add |  | How fast a program may send when nobody slows it down -->
Birds don't wear out the sky. Datagrams use up the room of others. TCP slows down when the network loses packets. A UDP program that doesn't takes the space of everyone who does, and loses its own data in the queue that it filled. RFC 8085 says what's fair on the open internet [[6]](#r6):

| Traffic | Limit | On the reference way, 1,200 bytes each (**calc**) |
|---|---|---:|
| A lot, more than a few datagrams per round trip | slow down like TCP, or by a similar formula | changes all the time |
| Little, round trip known | on average one per round trip | 1,200 × 8 / 0.2 s = 48 kbit/s |
| Nothing ever comes back | one every 3 s, or less | 1,200 × 8 / 3 s = 3.2 kbit/s |

All three are advice, not law. An RFC writes it as "SHOULD". Nobody enforces them: the kernel sends as fast as the program calls. The bikes send 1 Mbit/s each, so they belong in the first row: they need an answer from Frankfurt now and then that says how much was lost, and a picture that gets smaller when it's too much. In a private network with room reserved for it, other rules can hold.

**Pacing** is the second half: ten datagrams sent at once reach the narrowest line as one block, and a short queue there loses its tail. Spread over a round trip of 200 ms they'd leave every 20 ms, as evenly as Fergus's notes on a normal day. How a sender finds its speed is told in [Congestion Control](../../tcp/congestion-control/README.md).

What exactly is in the 8 bytes, how many datagrams fit into the buffer, and where do you look when 3 % are missing and nobody has an error?

# Level 3: Under the hood
The bytes, the queue, the counters and the attacks. Two more tables of values hold for this part:

| Machine in Frankfurt | Value | Origin |
|---|---|---|
| System | Linux 6.18, x86-64, memory pages of 4 KiB, network card with the `i40e` driver, port of 25 Gbit/s | set |
| Receive buffer | 212,992 bytes by default, 8,388,608 with the largest `SO_RCVBUF` | [[12]](#r12), calc |
| Memory per datagram | 2,048 bytes of buffer + 256 of description (`sk_buff`) = 2,304 | [[13]](#r13)[[14]](#r14), calc |
| Ring of the card | 512 waiting places per queue | [[15]](#r15) |
| Work of the program | 0.5 µs per datagram when it runs, so it's busy half of the time. That's a fast program that takes many datagrams per call ([TH-15](#th-15)). Cloudflare's single thread needed 2.7 µs in 2015 ([RC-20](#rc-20)) | set |
| Pause of the program | 10 ms, such as one garbage collection or one slow write to a log | set |

| At the newspaper | In Frankfurt |
|---|---|
| 12 perches, 20 birds, 8 fly on | 92 places, 100 datagrams, 8 vanish |
| Nerys writes an article | the program sleeps for 10 ms |
| one note from a stranger, 60 birds | 4 bytes in, 12,000 out in the toy. At real servers one byte in, up to 51,000 out |

<a id="df-10"></a>
## `DF-10` UDP Header
<!-- Datagram Format | Eight bytes and a payload | What each of the 8 bytes says, read from a real question and its answer -->
IP carries a packet to a machine, and the machine runs many programs. UDP adds what's needed to find the program, to know the length and to notice damage. RFC 768 describes it on three pages, and the header hasn't changed since August 1980 [[16]](#r16).

A fan's computer asks for the address of www.photos.example, where the pictures of the race are. Question and answer, each from the IP header on:

```text
$ python3 wire.py
question
0000  45 00 00 40 04 d2 40 00 40 11 49 68 c0 00 02 0a  E..@..@.@.Ih....
0010  c6 33 64 35 c7 38 00 35 00 2c c2 ef 1a 2b 01 00  .3d5.8.5.,...+..
0020  00 01 00 00 00 00 00 00 03 77 77 77 06 70 68 6f  .........www.pho
0030  74 6f 73 07 65 78 61 6d 70 6c 65 00 00 01 00 01  tos.example.....
answer
0000  45 00 00 50 91 c3 40 00 40 11 bc 66 c6 33 64 35  E..P..@.@..f.3d5
0010  c0 00 02 0a 00 35 c7 38 00 3c 56 8b 1a 2b 81 80  .....5.8.<V..+..
0020  00 01 00 01 00 00 00 00 03 77 77 77 06 70 68 6f  .........www.pho
0030  74 6f 73 07 65 78 61 6d 70 6c 65 00 00 01 00 01  tos.example.....
0040  c0 0c 00 01 00 01 00 00 01 2c 00 04 c6 33 64 50  .........,...3dP
```

![The question of 64 bytes as three blocks: 20 bytes of IP, 8 bytes of UDP with source port 51000, destination port 53, length 44 and checksum c2ef, then 36 bytes of DNS](./figures/header.svg)
*Figure 15: Four fields of two bytes each. What comes behind them is the program's own business. Bytes from wire.py.*

| Offset | Question | Answer | Field | Meaning |
|---:|---|---|---|---|
| 0x09 | `11` | `11` | IP protocol | hex 11 = 17 = UDP |
| 0x14 | `c7 38` | `00 35` | Source port | 51000 asks, 53 answers. May be 0 if no answer is expected |
| 0x16 | `00 35` | `c7 38` | Destination port | the two have changed places |
| 0x18 | `00 2c` | `00 3c` | Length | 44 = 8 + 36, and 60 = 8 + 52. Never below 8 |
| 0x1a | `c2 ef` | `56 8b` | Checksum | over addresses, header and content |
| 0x1c | `1a 2b` | `1a 2b` | first bytes of DNS | the number of the question. That's how the answer finds it |

- **What isn't there**: no sequence number, no confirmation, no window, no flag. A lost datagram leaves no gap that anybody could see.
- **`1a 2b` is the 7 on the note.** UDP doesn't know it. DNS wrote it into the content, because it needs it.
- **The answer names the address in its last four bytes**, `c6 33 64 50` = 198.51.100.80.
- **The length is there twice.** IP says 64 bytes in all, 64 − 20 = 44. In 2025 the redundancy got a use: RFC 9868 puts options into the space behind a UDP length that's shorter than IP's [[17]](#r17). What old devices on the way do with it has to be tested before you rely on it.

<a id="df-11"></a>
## `DF-11` Checksum & Pseudo-Header
<!-- Datagram Format |  | What the checksum catches, what it misses, and when it may be zero -->
A bird can land in the wrong loft with a perfectly readable note. UDP notices that, because its checksum covers more than its own bytes. It includes the two IP addresses, the protocol number and the UDP length as a **pseudo-header**: 12 bytes that are summed and never sent [[16]](#r16).

The rule: add everything as numbers of 16 bits, add what runs over at the top back in at the bottom, and turn every bit around.

```text
$ python3 wire.py sum
pseudo-header  1ecaf
UDP header      c799
payload        388c2
together       63d0a
carry added     3d10
inverted        c2ef
behind the NAT 73ea
two words of the name swapped: c2ef
```

By hand: the pseudo-header is c000 + 020a + c633 + 6435 + 0011 + 002c = 1ecaf: the two addresses, protocol 17, length 44. All together make 63d0a. The 6 ran over: 3d0a + 6 = 3d10. Turned around: ffff − 3d10 = c2ef, the bytes at 0x1a.

| Checksum field is 0 | IPv4 | IPv6 |
|---|---|---|
| Meaning | the sender computed none, allowed [[16]](#r16) | forbidden by default, the receiver has to throw the datagram away [[18]](#r18) |
| Why | the IP header protects its addresses with its own checksum | the IPv6 header has none, so nothing would protect the addresses |
| Exception | not needed | tunnels, port by port, under the rules of RFC 6936 [[18]](#r18)[[19]](#r19) |
| The sum itself gives 0 | sent as `ffff` | sent as `ffff` |

- **A NAT must repair it.** Behind 203.0.113.7 port 40000 the same question needs the checksum `73ea`. The content is untouched, and still the field changes, because the address is part of the sum. How a NAT works is told in [Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md).
- **What it misses**: adding doesn't care about order. The last line of the output swaps two words of the name, and the checksum stays `c2ef`. A program that needs certainty brings its own check, as QUIC does with its encryption.
- **UDP-Lite**, a variant whose checksum covers only a part, was still in Linux 7.0 [[20]](#r20). Its file is gone in 7.1.

<a id="pl-12"></a>
## `PL-12` Receive Buffer Overflow
<!-- Loss in the Host | Where datagrams vanish | How many datagrams wait for a sleeping program before the next one is lost -->
This is the loft with its perches. Between the network and the program lies one queue with a limit in bytes. When it's full, the kernel throws the new datagram away. A TCP receiver would tell the sender to wait. UDP has no message for that.

![A burst of 100 datagrams runs into a receive buffer with 92 places while the program sleeps. After 92 microseconds it's full, 8 datagrams vanish, and the sender's counter shows 100 accepted](./figures/burst.svg)
*Figure 16: Slow motion of twenty birds and twelve perches, in microseconds. The sender has been told "accepted" a hundred times. Times from loft.py.*

```text
$ python3 loft.py burst
    time  what happens                      in the buffer  lost
    1 µs  datagram   1 finds a place                  1      0
    2 µs  datagram   2 finds a place                  2      0
   92 µs  datagram  92 finds a place                 92      0
   93 µs  datagram  93 is thrown away                92      1
  100 µs  datagram 100 is thrown away                92      8
10000.5 µs  the program has read  1                 91      8
10046.0 µs  the program has read 92                  0      8
```

| Time | At the newspaper | In the kernel |
|---:|---|---|
| 0 | Nerys turns to her article | the program goes to sleep for 10 ms |
| 1 µs | the first bird sits down | datagram 1 finds a place |
| 92 µs | the last perch is taken | datagram 92 fills the buffer |
| 93 µs | bird 13 flies on | datagram 93 is thrown away, two counters go up |
| 100 µs | eight have flown on | the burst is over, 8 are lost |
| 10,000 µs | Nerys turns around | the program wakes up |
| 10,046 µs | she has read twelve notes | 92 are read, and nothing says that there were 100 |

The rule stands in `__udp_enqueue_schedule_skb` of Linux 6.18 [[21]](#r21), shortened:

```c
rmem = memory already waiting at this socket;
size = skb->truesize;                       /* memory of the packet, not its content */
if (rmem + size > sk->sk_rcvbuf)
        if (rmem) goto drop;                /* an empty queue takes one datagram of any size */
```

**Memory counts, not content.** With packets of 1,500 bytes and pages of 4 KiB, the driver `i40e` gives each packet half a page, 2,048 bytes [[13]](#r13). The description adds 256 [[14]](#r14). The kernel calls the sum `truesize`, and another driver has another one. So a datagram costs 2,304 bytes, whether it carries 1,200 bytes or 36. By hand for the default buffer: 212,992 / 2,304 = 92.4, so 92 fit, and at a million a second they arrive in 92 µs.

![A green network card with a socket for a cable on the left, one large chip in the middle and a row of gold contacts at the bottom](./figures/network-card.jpg)
*Figure 17: The door through which the birds come. A card of about 2000: cable on the left, the chip that takes packets in, and at the bottom the contacts through which it writes them into the computer's memory. The ring lies in that memory. Photo: CEphoto, Uwe Aranas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:3Com-Etherlink-Network-Interface-Card-01.jpg). Scaled down.*

What one pause of 10 ms costs, in which 10,000 datagrams arrive. This is a model of the kernel's rules, computed and not measured on a Linux machine:

```text
$ python3 loft.py
    buffer  places  full after  lost in the pause  after it  three pauses a second
    212992      92       92 µs               9908        11            2.98 % of all
   8388608    3640     3640 µs               6360       455            2.04 % of all
  23040000   10000    10000 µs                  0      1249            0.37 % of all
  30720000   13333    13333 µs                  0         0            0.00 % of all
```

The first row by hand: 10,000 arrive, 92 find a place, 9,908 are lost.

**The loss goes on after the program has woken up.** Linux doesn't give back the memory of each datagram when it's read. It collects a quarter of the buffer first (`forward_threshold` in the same file [[21]](#r21)). In the third row 10,000 places are exactly enough for the pause. But then the buffer is full, and the first place comes free only when 2,500 have been read. That takes 2,500 × 0.5 = 1,250 µs, and in that time 1,250 more arrive and are lost (the model counts one less at the edge).

- **The doubling.** Linux stores twice the value that you set with `SO_RCVBUF`, for its own overhead [[12]](#r12). The second row is `SO_RCVBUF` = 4,194,304.
- **The silent cap.** A value above `net.core.rmem_max` is cut without an error [[12]](#r12). The cap is 4 MiB in 6.18. Up to 6.17 it was 212,992, the same as the default, so asking for more only doubled the buffer. Read the value back with `getsockopt`. The last two rows need a raised cap.
- **The size you need** = datagrams per second × longest pause × 2,304 × 4/3. The 4/3 is for the quarter that comes back late, and it's safe for every program that reads faster than datagrams arrive. Here that's 30.7 MB, the last row. (This program reads twice as fast as they arrive, so in the model 8/7 is enough, 26.3 MB.) An average says nothing: this program is idle half of the time.
- **Another system, another count.** macOS charges a datagram its content and 32 bytes more, so its default buffer of 786,896 bytes holds 638 datagrams of 1,200 bytes. Of 5,000 datagrams with 36 bytes only 4,099 stayed, although 11,572 would fit by that sum: there a second limit, on memory, is reached first (measured by `vanish.py` on macOS 27.3).
- **Waiting has a price.** A datagram at the end of a full queue of 3,640 is read 3,640 × 0.5 µs = 1.8 ms after the program wakes up. For voice an old datagram in a long queue is worse than none.

**A larger buffer helps against pauses, not against a slow program.** Here the reader works 50 µs on each datagram, and the sender gets faster:

![Loss against rate. Up to 15,000 datagrams a second next to nothing is lost. Above 18,000 the loss rises steeply, with the large buffer a little later](./figures/flood.svg)
*Figure 18: The knee lies at the pace of the reader. A buffer 40 times larger only moves it, because in one second it fills up as well. Lines computed, dots measured by flood.py on an Apple M1 Max, macOS 27.3, one second per dot.*

```text
$ python3 flood.py
the reader manages 18,367 datagrams a second
buffer in bytes  sent per second  lost  by hand
         100000            5,000   0.0%    0.0%
         100000           10,000   0.0%    0.0%
         100000           15,000   0.4%    0.0%
         100000           18,000   5.3%    0.0%
         100000           20,000   9.1%    7.8%
         100000           25,000  26.6%   26.2%
         100000           30,000  39.4%   38.5%
         100000           40,000  54.0%   53.9%
        4000000            5,000   0.0%    0.0%
        4000000           10,000   0.0%    0.0%
        4000000           15,000   0.0%    0.0%
        4000000           18,000   0.0%    0.0%
        4000000           20,000   0.0%    0.0%
        4000000           25,000  13.7%   13.5%
        4000000           30,000  28.1%   28.0%
        4000000           40,000  46.2%   46.0%
```

These runs are on macOS, over the computer's connection to itself. `flood.py` sends 1,200 bytes each, and macOS counts them as 1,200 + 32 = 1,232 bytes of buffer, not as the 2,304 of the Linux machine.

By hand for 40,000 a second and the small buffer: the reader takes one second's worth, 18,367, and the buffer holds 100,000 / 1,232 = 81 more. The rest is lost. With the large buffer 4,000,000 / 1,232 = 3,246 more find a place. If the flood lasted a minute, the two curves would lie nearly on top of each other.

At 18,000 a second, just below the reader's pace, the small buffer lost 5.3 % and the large one 0.0 %. In two other runs the small one lost nothing at this rate, so this dot is chance and no property of the buffer. The likely reason is a hiccup of the computer: 81 places last for only 4.5 ms. It wasn't traced further. The knee doesn't depend on it, it shows in the rows from 20,000 up.

<a id="pl-13"></a>
## `PL-13` UDP Drop Counters
<!-- Loss in the Host |  | Where to look when 3 % are missing and nobody has an error -->
A fault that takes hours: 3 % of all measurements are missing in the evening's evaluation. The bikes report no error. The program in Frankfurt has nothing in its log. The processor is half idle. So everybody suspects the network.

![One second as a bar with three short pauses of 10 ms. In each pause the buffer is full after 92 µs, and 9,919 datagrams are lost. Together 29,757 of a million](./figures/three.svg)
*Figure 19: Three pauses of 10 ms in each second, 3 % of the time. The buffer covers a hundredth of each pause, so nearly 3 % of the datagrams vanish. Computed by loft.py.*

Three garbage collections a second are enough: 3 × (9,908 + 11) = 29,757 of a million, 2.98 %. The network of this example loses 0.1 %, thirty times less.

The receiving machine has counted them. Nearly every place where a datagram can die has its own counter. Read them from the card upward. The first one that grows names the place:

| Order | Place | Read it with | Grows when | Remedy |
|---:|---|---|---|---|
| 1 | ring of the card: 512 places = 512 µs at a million a second on one queue (**calc**) | `ethtool -S eth0`, names differ per driver | the processor core doesn't empty it | more queues, larger ring |
| 2 | firewall and list of connections, if there is one | `conntrack -S`, fields `insert_failed` and `drop`, and "table full" in the kernel's log [[42]](#r42) | the list is full, or two packets clash ([RC-21](#rc-21)) | no tracking for this port, or a larger list |
| 3 | damaged datagram | `nstat -az UdpInCsumErrors` | the sum is wrong | find the broken device |
| 4 | nobody listens | `nstat -az UdpNoPorts` | no socket on this port. An error message goes back [[21]](#r21) | start or repair the program |
| 5 | receive buffer | `nstat -az UdpRcvbufErrors`, per socket `ss -uanm`, field `d` | [PL-12](#pl-12) | shorter pauses, larger buffer, more sockets |
| 6 | memory of all UDP sockets | `nstat -az UdpMemErrors` | the limit `udp_mem` is reached | fewer or smaller buffers |

The names that begin with Udp are those of Linux 6.18 [[22]](#r22). The sender has queues too, and `tc -s qdisc` shows what they dropped. The commands weren't run for this page, which was made on a Mac.

- **A trap in the numbers**: a full receive buffer is counted twice, in `UdpRcvbufErrors` and in `UdpInErrors` [[21]](#r21). Whoever adds the two gets too much. [RC-20](#rc-20) shows it in a well-known article.
- **The order of the cures** for this fault: in the model a buffer of 30.7 MB loses nothing. The largest one without raising the cap still loses 6,815 per pause, 2.04 % in all. A second program that only reads and passes on is the helper at Nerys's window.
- **The counter needs a watcher.** Put `UdpRcvbufErrors` on a dashboard with an alarm above 0. It's the one line that turns hours into minutes.

<a id="pl-14"></a>
## `PL-14` Asynchronous Socket Errors
<!-- Loss in the Host |  | Why the second send reports the failure of the first -->
Sometimes a bird does come back with bad news: "There's no loft here any more." It comes a round trip later, when Fergus is already writing the next note.

If no program listens at a port, the other machine may send an error message of IP's own (ICMP, "port unreachable"). The call that sent the datagram has returned long before. If the socket has a fixed partner through `connect`, the kernel keeps the error and hands it to the next call:

```text
$ python3 vanish.py
...
closed port, plain socket, send 1: accepted 5
closed port, plain socket, send 2: accepted 5
closed port, plain socket, send 3: accepted 5
closed port, connected socket, send 1: accepted 5
closed port, connected socket, send 2: ECONNREFUSED
closed port, connected socket, send 3: accepted 5
```

Measured on macOS 27.3. The second send reports what happened to the first, and its own datagram isn't sent. Then the error is used up, and the third is accepted again.

- **Linux needs `connect` too, although its manual says otherwise.** The manual promises the errors to all sockets [[4]](#r4). In the code of 6.18 the error is dropped if the socket is neither connected nor set to `IP_RECVERR` [[21]](#r21). A server with one socket for everybody never hears of a client that went away.
- **Windows does tell the server.** After a send to a closed port, the next `recvfrom` fails with `WSAECONNRESET` [[23]](#r23). A server that takes every error for the end stops because one client has left.
- **Silence proves nothing.** Firewalls swallow the error message, and machines limit how many they send. Only an answer proves that somebody is there.

<a id="th-15"></a>
## `TH-15` UDP Batching
<!-- Throughput | A million per second | How to send a million datagrams without a million system calls -->
Fergus could put sixty notes on one sledge and have them cut apart at the edge of the valley. Each `sendto` goes the whole way through the kernel for one datagram. `sendmmsg` hands over many in one [system call](../../../operating-systems-virtualization/processes-scheduling/system-calls/README.md). **GSO** (generic segmentation offload) also saves the way through the kernel: one large block goes through and is cut into datagrams as late as possible [[4]](#r4).

Sending as fast as a line of 10 Gbit/s allows, one core of an Intel Xeon E5-2696, Linux 4.19-rc8, 2018 [[24]](#r24):

| Way of sending | Calls per second | Million cycles per second | Cycles per packet (**calc**) |
|---|---:|---:|---:|
| UDP, one datagram per call | 812,000 | 2,801 | 3,450 |
| UDP with GSO, cut by the kernel | 18,248 | 1,727 | 2,127 |
| TCP, cut by the card | 19,040 | 618 | 761 |

By hand: 2,801 million / 812,000 = 3,450 cycles, the steps of the processor's clock. GSO makes 44 times fewer calls and saves 38 % of the work. Most of what's left between UDP and TCP is work that this card did for TCP and not for UDP.

With 1,200 bytes each, one block holds 65,507 / 1,200 = 54 datagrams. A million a second then need 18,519 calls (**calc**). Linux 6.18 allows up to 128 pieces [[25]](#r25), so here the 64 KB end first. All 54 leave as one burst, so pacing matters more.

**Receiving has the same two tools.** `recvmmsg` takes many datagrams in one call, and each stays separate. `UDP_GRO`, since Linux 5.0 [[4]](#r4), goes further and breaks the rule "one receive, one datagram": the program gets a block and has to cut it itself.

<a id="th-16"></a>
## `TH-16` Receive-Side Scaling
<!-- Throughput |  | How one busy port uses more than one core -->
One loft with one door is slow, however many helpers sit inside. One socket has one queue with one lock, a door that lets one core through at a time. So a busy port gets several of both:

![The card spreads packets by a hash over four queues, each served by a core. A second hash spreads them over four sockets with 92 places each](./figures/rss.svg)
*Figure 20: Two sorters in a row. The first one is the card (receive-side scaling), the second one the kernel, with the option SO_REUSEPORT.*

A **hash** turns the addresses and ports into a number that looks random and is always the same for the same sender. So all datagrams of one bike go to the same socket and keep their order there.

Four sockets with `SO_REUSEPORT` get 250,000 a second each, and each brings its own buffer. It then lasts 92 / 250,000 = 368 µs instead of 92, and a pause of one program part touches a quarter of the bikes (**calc**).

- **Sorting isn't balancing.** One loud sender stays on one core. With few senders two can land on the same socket while others stay empty ([RC-20](#rc-20)).
- **A card may sort by addresses only, without ports.** Then everything between two machines goes into one queue. `ethtool -n eth0 rx-flow-hash udp4` shows the setting.
- **A new socket changes the sorting.** After a restart some senders land elsewhere. That hurts programs that remember something about each sender.

<a id="ra-17"></a>
## `RA-17` Amplification Factors
<!-- Reflection Attacks | Your port as a weapon | How a small question becomes a terabit -->
The Dunnes and their sixty birds, in bytes. UDP has no handshake, so a server believes the sender's address in the packet. An attacker writes the victim's address there and asks small questions that have large answers. Strangers' servers **reflect** the traffic and **amplify** it.

The factor is bytes of content in the answer per byte in the question. Values from the list of the US agency CISA, last revised in December 2019 [[26]](#r26), and what an attack of 1.35 Tbit/s, the size of the one on GitHub ([RC-19](#rc-19)), would need with each:

```text
$ python3 mirror.py
service                      factor   forged questions needed
memcached             10000 to 51000   135 Mbit/s to 26 Mbit/s
NTP                            556.9   2.4 Gbit/s
CLDAP                       56 to 70   24.1 Gbit/s to 19.3 Gbit/s
DNS                         28 to 54   48.2 Gbit/s to 25.0 Gbit/s
SSDP                            30.8   43.8 Gbit/s
this page's question           1.444   934.6 Gbit/s
bytes per packet at GitHub: 1330
on the wire: 549 packets, 804234 bytes for 84, factor 9574 instead of 51200
```

![Bytes of answer per byte of question on a logarithmic axis: memcached 10,000 to 51,000, NTP 557, CLDAP 56 to 70, DNS 28 to 54, SSDP 31, the question of this page 1.4](./figures/factors.svg)
*Figure 21: Each step of the axis is ten times the one before. memcached lies 18 to 92 times above the next service. Values from CISA, the last one computed.*

By hand for memcached, a store for quick answers that's meant for a company's own network: 1.35 Tbit/s / 51,000 = 26 Mbit/s of questions. A home connection can send that. For NTP, the service that sets clocks, it's 2.4 Gbit/s.

**The factor flatters the attacker.** Cloudflare saw a question of 15 bytes bring 750 kB from memcached, 768,000 bytes: a factor of 51,200 [[27]](#r27). But the shortest packet takes as long on an Ethernet cable as 84 bytes do. The answer comes as 549 packets with 66 bytes around each. So on the cable the factor is 9,574 (**calc**). Still, one bird for thousands.

<a id="ra-18"></a>
## `RA-18` Address Validation & BCP 38
<!-- Reflection Attacks |  | Two rules that would have protected the Dunnes -->
Nerys's rule was: one bird with a word first. That's the first cure, and it's in your hands. **Until a server knows that the client can receive at its address, it sends at most a small multiple of what it got.** QUIC allows three times [[3]](#r3).

```mermaid
sequenceDiagram
    participant A as Anton
    participant N as Server
    participant D as The Dunnes
    participant S as Stranger
    A->>N: LIST, filled up to 21 bytes
    N->>A: WORD c41f... (21 bytes)
    A->>N: LIST c41f...
    N->>A: 60 datagrams
    Note over A,S: And with a forged sender
    S->>N: LIST, signed "the Dunnes"
    N->>D: WORD 7be0... (21 bytes)
    Note over D: never asked,<br/>doesn't answer
```
*Figure 22: The word is computed from the address and a secret, so the server remembers nobody. [BY-23](#by-23) builds it.*

| Way | Costs | Loses when |
|---|---|---|
| answers no larger than questions | short answers, or questions filled up with blanks. That's why a QUIC client fills its first datagram to 1,200 bytes [[3]](#r3) | answers are large by nature |
| a word that has to come back | one more round trip, 200 ms here | every question comes from a new client that asks only once |
| no public address | nothing | the service is meant for strangers |

The third way is the first to try. memcached and its like never needed to be reachable by strangers. The word doesn't protect the server from being flooded itself, and it doesn't hide it from somebody on the way who can read the packets.

**The second cure is in the hands of providers.** Only the network where a packet starts can see that its sender is forged. **BCP 38** has asked for this filter since May 2000: let out only packets that carry an address of your own customers [[28]](#r28). Volunteers test it for the CAIDA institute. Tests of one year, opened on 22 December 2026 [[29]](#r29):

| Blocks of 256 IPv4 addresses | Tested | Let forged packets out |
|---|---:|---:|
| without a NAT on the way | 1,635 | 251 = 15.4 % |
| all tests | 13,143 | 900 = 6.8 % |

(shares **calc**, and volunteers aren't a random sample) A NAT writes its own address over the forged one by accident, and that explains the difference. The filter costs the provider work and protects only others. That's why 26 years of a good rule haven't ended the attack.

<a id="rc-19"></a>
## `RC-19` GitHub (2018)
<!-- Real Cases | What really happened | 1.35 terabits a second, sent by strangers' servers -->
**What people saw.** On Wednesday, 28 February 2018, GitHub.com couldn't be reached from 17:21 to 17:26 UTC, and only now and then until 17:30 [[30]](#r30).

![A time line from 17:21 to 18:00. At 17:21 the alarm, at 17:26 the order to move all traffic to Akamai, at 17:30 full recovery, at 17:34 the last routes withdrawn, after 18:00 a second peak of 400 gigabits](./figures/github.svg)
*Figure 23: Nine minutes. The cure wasn't a stronger server, it was a bigger door in front of it. Times from GitHub's report.*

**What happened inside.** The packets came from tens of thousands of machines in over a thousand networks. They weren't the attacker's. They were memcached servers that anybody on the internet could reach over UDP. Somebody sent them small questions with GitHub's address as the sender. The peak was 1.35 Tbit/s and 126.9 million packets a second, 1,330 bytes each (**calc**), so nearly full packets.

**The cause** was a combination: a service without any check of who asks, a port open to the whole internet, and networks that let forged senders out. GitHub's report names the open servers and the forged addresses. The attacker puts a large value into such a server first and then asks for it. That's how 15 bytes can bring 750 kB ([RA-17](#ra-17)).

**What was changed.**
- At GitHub, during the attack: more than 100 Gbit/s came into one building. At 17:26 the team had all traffic go through Akamai, a company with far more lines, where filters threw the packets away. GitHub wrote that it was looking into doing this without a person next time. That was a plan.
- At memcached: version 1.5.6, dated 27 February, the day before, switched UDP off by default. Its author wrote that he hadn't heard of anybody using it in years [[31]](#r31). A new default doesn't reach servers that nobody updates.

In the language of the scene: a stranger wrote "GitHub" on a pile of notes, and tens of thousands of friendly newspapers sent everything they had.

<a id="rc-20"></a>
## `RC-20` A Million Packets per Second (2015)
<!-- Real Cases |  | What Cloudflare had to do to one port, step by step -->
**What people saw.** Cloudflare's engineers wanted one Linux program to receive a million small datagrams a second. The first try managed between 197,000 and 350,000, on a machine with two processors of six cores at 2 GHz and a card with 11 queues [[32]](#r32).

![Datagrams a second: one pinned thread 0.37 million, two queues of the card 0.65, four sockets with SO_REUSEPORT 1.1, all on one processor 1.4](./figures/million.svg)
*Figure 24: Each step removes the queue that was the narrowest. None of them makes the program itself faster. Source: Cloudflare's article [[32]](#r32).*

**What happened inside**, one queue after the other:

1. The program already took up to 1,024 datagrams per call, with `recvmmsg`, but it jumped between cores. Fixed to one core, it got a steady 370,000.
2. The card sorted only by addresses, not by ports. Two machines talk with one pair of addresses, so everything went into one of 11 queues, and one core did nothing but empty it. Two target addresses gave 650,000.
3. Now the socket's buffer ran over, because one program part couldn't read faster. Several readers on one socket fought for its lock. Four sockets with `SO_REUSEPORT` gave 1.1 million, although two of them got everything and two nothing.
4. With queues and readers in step on one processor it was 1.4 million. Across two processors, at best a million.

**A number to check.** At step 3 the article shows 437,000 received a second, 386,900 "receive errors" and 123,800 `RcvbufErrors`, and adds the last two up. In the code of Linux 4.0 a full receive buffer goes into both counters. A comment there says "charged twice" [[33]](#r33). The article doesn't name its kernel, so this is a conclusion and not a finding: if that machine did the same, the loss was 387,000 of 824,000 = 47 %, not 511,000 of 948,000 = 54 % (**calc**). The conclusion of the article stays the same.

In the language of the scene: a second helper at the same window only got in Nerys's way. It took a second window.

<a id="rc-21"></a>
## `RC-21` Five Seconds for a Name (2017)
<!-- Real Cases |  | One datagram lost inside the machine, and a wait that everybody blamed on DNS -->
**What people saw.** In December 2017 a user of Kubernetes, a system that runs programs on many machines, reported: "DNS lookup is sometimes taking 5 seconds" [[34]](#r34). Others saw 10 or 15. Quentin Machu met it in April 2018: programs ran into time limits, not all of them and not always, on idle machines [[35]](#r35). He exchanged three parts of the system one after the other, and it stayed.

![Two questions leave the same mailbox at the same moment. Both find no entry in the NAT's list, both get a different DNS server. The first writes its entry. The second clashes with it and is thrown away. After 5 seconds it's asked again](./figures/race.svg)
*Figure 25: Two birds through one gate at once. Only one of them fits into the gatekeeper's book. Addresses from the text of the kernel's repair.*

**What happened inside.** The program asks twice for each name: for the old kind of address (A) and the new kind (AAAA). glibc, the library that does it, sends both at once from the same socket. On the way out Linux gives each a DNS server by NAT and writes it into a list of connections. UDP has no first packet that opens a connection, so the entry is made on the way, by whichever packet comes. Two came at once. Both found no entry, both got one, and the second one clashed with the first. The kernel threw the packet away and raised a counter, `insert_failed`. Machu found thousands there.

**The cause** of the 5 s is the time limit of glibc from [AR-07](#ar-07). The loss took microseconds. The multiple of 5 s was the trace that led to it: "5s is pretty much ALWAYS indicating a DNS timeout", wrote one of the maintainers in the report [[34]](#r34).

**What was changed.** Three repairs in the kernel: in July 2018 and in January 2019 for the cases in which both packets belong to the same entry or should have [[36]](#r36)[[37]](#r37), and in February 2020 for the case in the figure, two different servers [[38]](#r38). Until then people had glibc ask one after the other (`single-request`), an option that musl, the library of Alpine Linux, doesn't know. Machu delayed every AAAA question by some 4 ms, and wrote that far less than one percent of the races were left. Kubernetes also documents a DNS cache on each machine that avoids the list altogether [[39]](#r39).

In the language of the scene: nobody shot the bird. It was turned away at the paper's own gate, and Nerys waited for five seconds, because nobody told her.

# Build your own
The race, the birds and the loft in five small programs. You need Python 3.9 or later and a terminal. All of them talk only to your own computer.

<a id="by-22"></a>
## `BY-22` Numbered Notes
<!-- Build Your Own | Five steps | How a program builds order, repair and a deadline on top of UDP -->
**Step 1: three notes.** The smallest thing that works. Save it as `step1.py`:

```python
# Two mailboxes and three notes. Run: python3 step1.py
import socket


def mailbox():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)    # SOCK_DGRAM means UDP
    s.bind(("127.0.0.1", 0))                                # this computer only, any free port
    s.settimeout(1)                                         # never wait forever for a note
    return s


if __name__ == "__main__":
    fergus, nerys = mailbox(), mailbox()
    loft = nerys.getsockname()
    print("sendto returns", fergus.sendto(b"NOTE 1 Moreau leads", loft))
    print("sendto returns", fergus.sendto(b"NOTE 2 Costa 40 s behind", loft))
    print("read up to 100 bytes:", nerys.recvfrom(100)[0])
    print("read up to  10 bytes:", nerys.recvfrom(10)[0])
    nerys.close()                                           # the loft is gone
    print("sendto returns", fergus.sendto(b"NOTE 3 Moreau has a flat", loft))
```

```text
$ python3 step1.py
sendto returns 19
sendto returns 24
read up to 100 bytes: b'NOTE 1 Moreau leads'
read up to  10 bytes: b'NOTE 2 Cos'
sendto returns 24
```

`sendto` returns the number of bytes that the kernel took. The second note was read with room for 10 bytes, and the rest is gone. The third one went to a loft that no longer exists, and `sendto` was as content as before. (Windows reports an error at the short read. macOS and Linux cut in silence.)

**Step 2: numbers, and a sky with a hawk.** On your own computer hardly anything gets lost. So this program has a sky: it carries real datagrams, but on a pretended clock, and it loses what you tell it to. That makes every run the same.

```python
# Numbers on the notes, and a sky that loses one. Run: python3 step2.py
import heapq
import itertools
import re

from step1 import mailbox


class Sky:
    """Carries real datagrams on a pretended clock: a flight takes 100 ms, some take longer, some never end."""

    def __init__(self, lost=(), slow=()):
        self.now, self.plan, self.order = 0, [], itertools.count()
        self.lost, self.slow, self.homes = list(lost), dict(slow), {}

    def at(self, time, action, *args):
        heapq.heappush(self.plan, (time, next(self.order), action, args))

    def home(self, box, reader):
        self.homes[box.getsockname()] = (box, reader)

    def fly(self, sender, text, to):
        name = " ".join(text.split()[:2])                   # such as "NOTE 7"
        if name in self.lost:
            self.lost.remove(name)                          # a hawk takes it, and nobody is told
        else:
            self.at(self.now + 100 + self.slow.pop(name, 0), self.land, sender, text, to)

    def land(self, sender, text, to):
        box, reader = self.homes[to]
        sender.sendto(text.encode(), to)                    # the real datagram
        reader(*box.recvfrom(2048))

    def run(self):
        while self.plan:
            self.now, _, action, args = heapq.heappop(self.plan)
            action(*args)


def clock(ms):
    """5 ms of the computer are 1 minute at the pass, and the race starts at 10:00."""
    return f"{10 + ms // 300}:{ms // 5 % 60:02}"


def number(data, word):
    """The number behind a word, or None for everything that isn't exactly a word and a number."""
    m = re.fullmatch(word.encode() + rb" ([1-9][0-9]{0,3})( [ -~]*)?", data)
    return int(m[1]) if m else None


if __name__ == "__main__":
    sky, fergus, nerys = Sky(lost=["NOTE 7"], slow={"NOTE 1": 30}), mailbox(), mailbox()
    seen = set()

    def board(data, sender):
        n = number(data, "NOTE")
        newest = max(seen, default=0)
        seen.add(n)
        if n != newest + 1:
            gap = [m for m in range(1, n) if m not in seen]
            print(f"{sky.now:4} ms  {clock(sky.now)}  note {n} lands,", f"missing: {gap}" if n > newest else f"but {newest} is newer")

    sky.home(nerys, board)
    for n in range(1, 21):
        sky.at(20 * (n - 1), sky.fly, fergus, f"NOTE {n}", nerys.getsockname())
    sky.run()
    print(len(seen), "of 20 notes landed, and Fergus knows nothing about it")
```

```text
$ python3 step2.py
 120 ms  10:24  note 2 lands, missing: [1]
 130 ms  10:26  note 1 lands, but 2 is newer
 240 ms  10:48  note 8 lands, missing: [7]
19 of 20 notes landed, and Fergus knows nothing about it
```

These are the times of the scene: note 8 lands at 10:48, and 7 is missing. Note 1 was only late. `number` is strict on purpose: it takes a word and a number of at most four digits, and nothing else.

**Step 3: "7, please".** Fergus keeps his notes and answers requests. Nerys asks for each hole, again after 400 ms, and at most five times. At the end he says how many there were, until she answers.

```python
# "7, please": the missing notes are asked for. Run: python3 step3.py, or with one of the words last, generals
import sys

from step1 import mailbox
from step2 import Sky, clock, number

PATIENCE, TRIES, AHEAD = 400, 5, 64                         # two round trips, then ask again


class Fergus:
    def __init__(self, sky, box, to, count, end=True):
        self.sky, self.box, self.to, self.count, self.done = sky, box, to, count, False
        sky.home(box, self.read)
        for n in range(1, count + 1):
            sky.at(20 * (n - 1), sky.fly, box, f"NOTE {n}", to)
        if end:
            sky.at(20 * count, self.end, 1)

    def end(self, attempt):                                 # says how many there were, until somebody answers
        if self.done:
            return
        if attempt > TRIES:
            return print(f"{self.sky.now:4} ms  Fergus gives up. Does she have all? He can't know")
        self.sky.fly(self.box, f"END {self.count}", self.to)
        self.sky.at(self.sky.now + PATIENCE, self.end, attempt + 1)

    def read(self, data, sender):
        n = number(data, "PLEASE")
        if n and n <= self.count:
            self.sky.fly(self.box, f"NOTE {n}", self.to)
        self.done = self.done or data == b"DONE"


class Nerys:
    def __init__(self, sky, box, to):
        self.sky, self.box, self.to = sky, box, to
        self.notes, self.asked, self.total = {}, set(), None  # notes: number -> time of landing
        sky.home(box, self.read)

    def read(self, data, sender):
        n, end = number(data, "NOTE"), number(data, "END")
        if sender != self.to or not (n or end) or (n or end) > max(self.notes, default=0) + AHEAD:
            return                                          # a stranger, nonsense, or a number out of the blue
        if n in self.notes:
            return print(f"{self.sky.now:4} ms  {clock(self.sky.now)}  note {n} again, thrown away")
        if n:
            self.notes[n] = self.sky.now
        self.total = end or self.total
        for m in range(1, (end or n) + 1):
            if m not in self.notes and m not in self.asked:
                self.asked.add(m)
                self.ask(m, 1)
        if self.total and len(self.notes) == self.total:
            self.sky.fly(self.box, "DONE", self.to)

    def ask(self, m, attempt):
        if m in self.notes or attempt > TRIES:
            return
        print(f"{self.sky.now:4} ms  {clock(self.sky.now)}  \"{m}, please\"" + (f", attempt {attempt}" if attempt > 1 else ""))
        self.sky.fly(self.box, f"PLEASE {m}", self.to)
        self.sky.at(self.sky.now + PATIENCE, self.ask, m, attempt + 1)


def race(lost, slow=(), count=20, end=True):
    sky, pass_box, loft_box = Sky(lost, slow), mailbox(), mailbox()
    fergus = Fergus(sky, pass_box, loft_box.getsockname(), count, end)
    nerys = Nerys(sky, loft_box, pass_box.getsockname())
    sky.run()
    return fergus, nerys


if __name__ == "__main__":
    if sys.argv[1:] == ["last"]:
        for end in (False, True):
            fergus, nerys = race(["NOTE 20"], end=end)
            print("with END:   " if end else "without END:", len(nerys.notes), "notes, Nerys thinks the list is", "complete" if nerys.total == len(nerys.notes) else "... she can't say")
    elif sys.argv[1:] == ["generals"]:                      # every bird with "DONE" is caught
        print("Nerys has", len(race(["DONE"] * TRIES)[1].notes), "of 20 notes")
    else:
        fergus, nerys = race(["NOTE 7"], {"NOTE 1": 30})
        print(len(nerys.notes), "of 20 notes, note 7 landed at", nerys.notes[7], "ms =", clock(nerys.notes[7]))
```

```text
$ python3 step3.py
 120 ms  10:24  "1, please"
 240 ms  10:48  "7, please"
 320 ms  11:04  note 1 again, thrown away
20 of 20 notes, note 7 landed at 440 ms = 11:28
```

Note 7 is there at 11:28. The program asks at once, so it also asked for note 1, which was only late. The copy that came was thrown away. And this is why the last bird is needed:

```text
$ python3 step3.py last
without END: 19 notes, Nerys thinks the list is ... she can't say
 500 ms  11:40  "20, please"
with END:    20 notes, Nerys thinks the list is complete
```

**Step 4: three readers.** The same flight for the board, which wants the newest, for a voice with a buffer of 40 ms, and for a list in order:

```python
# One flight, three readers: the board, the commentator's voice, the final list. Run: python3 step4.py, or python3 step4.py 200
import contextlib
import io
import sys

from step3 import race


def readers(landed, buffer):
    """For each note: played in time by the voice? And when is it readable if order is kept?"""
    ready = 0
    for n in sorted(landed):
        due = 20 * (n - 1) + 100 + buffer                   # a set delay behind the moment of speaking
        ready = max(ready, landed[n])                       # in order: nothing before its predecessor
        yield n, landed[n], landed[n] <= due, ready


if __name__ == "__main__":
    buffer = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    with contextlib.redirect_stdout(io.StringIO()):
        landed = race(["NOTE 7"], {"NOTE 1": 30})[1].notes
    rows = list(readers(landed, buffer))
    newest = 0
    print("note  lands  board     voice     in order  waited")
    for n, time, in_time, ready in sorted(rows, key=lambda r: r[1]):
        board = "shows it" if n > newest else "too old"
        newest = max(newest, n)
        if n < 4 or 6 <= n <= 9 or 16 <= n <= 18:
            print(f"{n:4}  {time:5}  {board:10}{'plays' if in_time else 'silence':8}{ready:10}{ready - time:8}")
    print("silent pieces:", sum(not r[2] for r in rows), " notes that waited for note 7:", sum(r[0] > 7 and r[3] > r[1] for r in rows))
```

```text
$ python3 step4.py
note  lands  board     voice     in order  waited
   2    120  shows it  plays          130      10
   1    130  too old   plays          130       0
   3    140  shows it  plays          140       0
   6    200  shows it  plays          200       0
   8    240  shows it  plays          440     200
   9    260  shows it  plays          440     180
  16    400  shows it  plays          440      40
  17    420  shows it  plays          440      20
   7    440  too old   silence        440       0
  18    440  shows it  plays          440       0
silent pieces: 1  notes that waited for note 7: 10
```

Every row is a note in the order of landing. Number 8 waits 200 ms if order is kept, number 17 waits 20, and number 18 lands together with the repeat. For the voice the repeat comes 180 ms too late, so one piece of 20 ms is silent. The board never misses anything.

<a id="by-23"></a>
## `BY-23` Break It: Forged Questions
<!-- Build Your Own |  | Be the stranger, bury the Dunnes, then add the word -->
Now you're the stranger. Writing a forged address into a packet needs administrator rights, so this program simply sends from the Dunnes' own mailbox. For the server it looks the same.

```python
# A server that anybody can use as a slingshot, and the word that stops it. Run: python3 step5.py
import hashlib
import hmac
import os
import socket
import time

from step1 import mailbox

SECRET, SHEETS, SHEET = os.urandom(32), 60, b"S" * 200
WORD = 16                                                   # length of the word, in hex digits


def word_for(address, slot):
    """Computed from the address, so the server has to remember nobody."""
    return hmac.new(SECRET, f"{address[0]}:{address[1]}:{slot}".encode(), hashlib.sha256).hexdigest()[:WORD].encode()


def trusting(question, address):
    return [SHEET] * SHEETS if question.startswith(b"LIST") else []


def careful(question, address, now=None):
    slot = int(time.time() if now is None else now) // 30   # a word is good for 30 to 60 s
    if not question.startswith(b"LIST "):
        return []
    said = question[5:5 + WORD]
    if any(hmac.compare_digest(said, word_for(address, s)) for s in (slot, slot - 1)):
        return [SHEET] * SHEETS
    answer = b"WORD " + word_for(address, slot)
    return [answer] if len(question) >= len(answer) else []  # never more bytes than came in


def ask(server, rule, client, question):
    """One question from the client's mailbox, and everything that lands there because of it."""
    client.sendto(question, server.getsockname())
    data, address = server.recvfrom(2048)
    for answer in rule(data, address):
        server.sendto(answer, address)                      # to whoever is written on the note
    client.settimeout(0.1)
    got = []
    try:
        while True:
            got.append(client.recvfrom(2048)[0])
    except socket.timeout:                                  # nothing more within 0.1 s
        return got


def show(label, question, got):
    print(f"{label:34}{len(question):4} bytes in  {len(got):3} datagrams, {sum(map(len, got)):6} bytes out")


if __name__ == "__main__":
    nerys, dunnes, anton = mailbox(), mailbox(), mailbox()
    blank = b"LIST ".ljust(5 + WORD, b".")                  # filled up to the length of the answer
    short = b"LIST "                                        # the right form, but shorter than any answer
    forged = b"LIST"                                        # sent from the Dunnes' own mailbox: to Nerys it looks the same
    show("trusting, forged question", forged, ask(nerys, trusting, dunnes, forged))
    show("careful,  forged, short", short, ask(nerys, careful, dunnes, short))
    show("careful,  forged, filled up", blank, ask(nerys, careful, dunnes, blank))
    first = ask(nerys, careful, anton, blank)
    show("careful,  Anton asks", blank, first)
    second = b"LIST " + first[0][5:]
    show("careful,  Anton with his word", second, ask(nerys, careful, anton, second))
    show("careful,  Anton's word, forged", second, ask(nerys, careful, dunnes, second))
```

```text
$ python3 step5.py
trusting, forged question            4 bytes in   60 datagrams,  12000 bytes out
careful,  forged, short              5 bytes in    0 datagrams,      0 bytes out
careful,  forged, filled up         21 bytes in    1 datagrams,     21 bytes out
careful,  Anton asks                21 bytes in    1 datagrams,     21 bytes out
careful,  Anton with his word       21 bytes in   60 datagrams,  12000 bytes out
careful,  Anton's word, forged      21 bytes in    1 datagrams,     21 bytes out
```

The trusting server makes 12,000 bytes out of 4. The careful one sends nothing for a short question, because even the word would be larger than the question. For one that's filled up it sends as much as it got. Anton pays one more round trip and gets his sixty sheets. His word is worth nothing in the Dunnes' name, because their address is part of it.

`hmac.new` makes a fingerprint that only somebody with the secret can make. `compare_digest` compares in a time that doesn't betray how many signs were right. A server that restarts has a new secret, and then clients have to ask twice.

**Break the end as well.** What if every "DONE" from Nerys is caught?

```text
$ python3 step3.py generals
2400 ms  Fergus gives up. Does she have all? He can't know
Nerys has 20 of 20 notes
```

She has everything, and he'll never know. No number of birds changes that ([Two Generals Problem](../../../distributed-systems/fundamental-limits/two-generals-problem/README.md)).

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Five questions with their answers -->
1. A datagram begins with `00 35 c7 38 00 3c 56 8b`. Who sends it, and how many bytes of content does it have?
2. A server gets 20,000 datagrams a second, and its longest pause is 50 ms. How large must its receive buffer be on the machine of Level 3, and which value do you give to `SO_RCVBUF`?
3. How long must the buffer of the voice be, so that note 7 is repaired in time? Why does nobody do that in a phone call?
4. Change Nerys so that she waits for one more note before she asks. What does it save, and what does it cost?
5. How long is a word of `step5.py` good? What if somebody steals one?

The answers to 3, 4 and 5 are in a program, `answers.py`, which imports the steps:

<details><summary>Answers</summary>

```python
# The answers to the exercises that need a program. Run: python3 answers.py, and then patient or word
import sys

import step3
import step4
import step5

if sys.argv[1:] == ["patient"]:
    class Patient(step3.Nerys):
        def ask(self, m, attempt):
            if attempt > 1:
                return super().ask(m, attempt)
            self.sky.at(self.sky.now + 20, super().ask, m, 1)   # one more note may land first

    step3.Nerys = Patient
    fergus, nerys = step3.race(["NOTE 7"], {"NOTE 1": 30})
    print(len(nerys.notes), "of 20 notes, note 7 landed at", nerys.notes[7], "ms")
elif sys.argv[1:] == ["word"]:
    here, there = ("127.0.0.1", 5000), ("127.0.0.1", 5001)
    question = b"LIST " + step5.word_for(here, 0)               # a word made in second 0
    for second, address in ((0, here), (59, here), (60, here), (0, there)):
        print("second", second, "port", address[1], "->", len(step5.careful(question, address, now=second)), "datagrams")
else:
    landed = {7: 440}
    for buffer in (200, 219, 220):
        print("buffer", buffer, "ms: note 7", "plays" if next(step4.readers(landed, buffer))[2] else "is silent")
```

**1.** The port of the sender is hex 0035 = 53, so a DNS server answers. The length is hex 003c = 60 bytes, 8 of them header: 52 bytes of content.

**2.** 20,000 × 0.05 = 1,000 datagrams have to wait. 1,000 × 2,304 × 4/3 = 3,072,000 bytes. Linux doubles what you set, so `SO_RCVBUF` = 1,536,000. That's below the cap of Linux 6.18 (4,194,304), and above the one of 6.17 (212,992), where you must raise `net.core.rmem_max` first.

**3.** 220 ms. Note 7 should have been played 100 ms after it was spoken at 120 ms, so at 220, and it lands at 440:

```text
$ python3 answers.py
buffer 200 ms: note 7 is silent
buffer 219 ms: note 7 is silent
buffer 220 ms: note 7 plays
```

Then every word would be heard at least 100 + 220 = 320 ms after it was spoken, and people would start to talk at the same time. If the way is short, with a round trip of 20 ms, asking again pays.

**4.** It saves the needless request for note 1 and its copy. It costs 20 ms for each real hole: note 7 lands at 460 ms instead of 440.

```text
$ python3 answers.py patient
 260 ms  10:52  "7, please"
20 of 20 notes, note 7 landed at 460 ms
```

**5.** Between 30 and 60 s, because the word of the running half minute and that of the one before are taken. In its last second it's still good, one second later it isn't:

```text
$ python3 answers.py word
second 0 port 5000 -> 60 datagrams
second 59 port 5000 -> 60 datagrams
second 60 port 5000 -> 1 datagrams
second 0 port 5001 -> 1 datagrams
```

A stolen word only works from the address that it was made for. Somebody who can read packets on the way to that address could use it to bury exactly this one, for less than a minute.

</details>

The other programs of the page: `wire.py` makes the bytes and checksums, `loft.py` the buffer and the pauses, `voice.py` the jitter buffer, `mirror.py` the factors. `flood.py` and `vanish.py` measure your own computer. The second one is made for macOS.

# Reference
Look it up.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Look it up | What's said about UDP, and what's true -->
| People say | What's true |
|---|---|
| "UDP is faster than TCP" | the same cables, the same speed. It saves the first round trip and doesn't wait for lost pieces ([US-04](#us-04)). Per packet it was dearer for the processor in a test of 2018 ([TH-15](#th-15)) |
| "The network loses the datagrams" | often it's the receiver's own buffer. Three pauses of 10 ms a second lose thirty times what the example's network loses ([PL-13](#pl-13)) |
| "`sendto` returned without an error, so it arrived" | the kernel took it, nothing more ([BY-22](#by-22)) |
| "A larger buffer solves it" | it helps against pauses, not against a program that's too slow ([PL-12](#pl-12)) |
| "UDP has no checksum" | it has one, over addresses too. In IPv4 the sender may leave it out ([DF-11](#df-11)) |
| "UDP keeps the order as long as the way is the same" | nobody promises it, and copies happen too |
| "We're too small to be attacked" | a reflection attack looks for your open port, not for you ([RA-17](#ra-17)) |
| "Adding `UdpInErrors` and `UdpRcvbufErrors` gives the loss" | the second is part of the first ([PL-13](#pl-13)) |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The sums and the words of this page in one line each -->
| Formula | Example |
|---|---|
| places = buffer / memory per datagram | 212,992 / 2,304 = 92 |
| lost in a pause = rate × pause − places, and some more until a quarter of the buffer is read (model) | 10,000 − 92 = 9,908, and 11 |
| buffer needed = rate × longest pause × 2,304 × 4/3 | 1,000,000 × 0.01 × 2,304 × 4/3 = 30.7 MB |
| loss of a cut-up datagram = 1 − (1 − p)^pieces | 1 − 0.999⁶ = 0.60 % |
| silent share = p + (1 − p) × e^(−buffer / mean delay) | 0.1 % + 99.9 % × e^(−4) = 1.93 % |
| forged traffic needed = attack / factor | 1.35 Tbit/s / 51,000 = 26 Mbit/s |

| Term | Meaning |
|---|---|
| Amplification factor | bytes of content in the answer per byte in the question |
| BCP 38 | the rule that a network lets out only packets with its own sender addresses |
| GSO, GRO | one large block that's cut into datagrams late on the way out, or joined early on the way in |
| Jitter | datagrams of the same way need different times |
| Pacing | sending at even distances instead of in one block |
| Pseudo-header | addresses, protocol and length that go into the checksum and aren't sent |
| Reflection | a server's answer goes to a victim whose address was forged |
| Ring | the waiting places that the network card fills |
| RSS | receive-side scaling: the card spreads packets over queues by a hash |
| `SO_RCVBUF` | option for the size of the receive buffer, doubled by Linux and capped by `rmem_max` |
| Truesize | all memory that a packet occupies, content and description |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | D. Waitzman, RFC 1149, "A Standard for the Transmission of IP Datagrams on Avian Carriers", 1 April 1990 [link](https://www.rfc-editor.org/rfc/rfc1149.txt) | `read` |
| <a id="r2"></a>2 | Linux manual, `recv(2)` [link](https://man7.org/linux/man-pages/man2/recv.2.html) | `read` |
| <a id="r3"></a>3 | RFC 9000, QUIC, May 2021, sections 8.1 and 14 [link](https://www.rfc-editor.org/rfc/rfc9000.txt) | `read` |
| <a id="r4"></a>4 | Linux manual, `udp(7)` [link](https://man7.org/linux/man-pages/man7/udp.7.html) | `read` |
| <a id="r5"></a>5 | Linux manual, `resolv.conf(5)` [link](https://man7.org/linux/man-pages/man5/resolv.conf.5.html) | `read` |
| <a id="r6"></a>6 | RFC 8085, UDP Usage Guidelines, March 2017, sections 3.1 to 3.5 [link](https://www.rfc-editor.org/rfc/rfc8085.txt) | `read` |
| <a id="r7"></a>7 | RFC 9715, IP Fragmentation Avoidance in DNS over UDP [link](https://www.rfc-editor.org/rfc/rfc9715.txt) | `read` |
| <a id="r8"></a>8 | Linux 6.18, `nf_conntrack_proto_udp.c`, `udp_timeouts` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/nf_conntrack_proto_udp.c) | `read` |
| <a id="r9"></a>9 | Valve, GameNetworkingSockets, README [link](https://raw.githubusercontent.com/ValveSoftware/GameNetworkingSockets/27706bd740db333167f4c6b7f7bf7723479f8aaa/README.md) | `read` |
| <a id="r10"></a>10 | Discord, documentation for developers, "Voice", opened December 2026 [link](https://docs.discord.com/developers/topics/voice-connections) | `read` |
| <a id="r11"></a>11 | J. Vass, "How Discord Handles Two and Half Million Concurrent Voice Users using WebRTC", 10 September 2018 [link](https://discord.com/blog/how-discord-handles-two-and-half-million-concurrent-voice-users-using-webrtc) | `read` |
| <a id="r12"></a>12 | Linux 6.18, `net/core/sock.c`: `rmem_max`, `SO_RCVBUF`, doubling (6.16 and 6.17 compared) [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/core/sock.c) | `read` |
| <a id="r13"></a>13 | Linux 6.18, `i40e_main.c`: `xdp_init_buff` with half a page [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/net/ethernet/intel/i40e/i40e_main.c) | `read` |
| <a id="r14"></a>14 | Linux 6.18, `net/core/skbuff.c`: `__finalize_skb_around` sets the truesize [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/core/skbuff.c) | `read` |
| <a id="r15"></a>15 | Linux 6.18, `i40e.h`: `I40E_DEFAULT_NUM_DESCRIPTORS` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/net/ethernet/intel/i40e/i40e.h) | `read` |
| <a id="r16"></a>16 | J. Postel, RFC 768, "User Datagram Protocol", August 1980 [link](https://www.rfc-editor.org/rfc/rfc768.txt) | `read` |
| <a id="r17"></a>17 | J. Touch, C. Heard (eds.), RFC 9868, "Transport Options for UDP", October 2025 [link](https://www.rfc-editor.org/rfc/rfc9868.txt) | `read` |
| <a id="r18"></a>18 | RFC 8200, IPv6, July 2017, section 8.1 [link](https://www.rfc-editor.org/rfc/rfc8200.txt) | `read` |
| <a id="r19"></a>19 | RFC 6935, IPv6 and UDP Checksums for Tunneled Packets, April 2013 [link](https://www.rfc-editor.org/rfc/rfc6935.txt) | `read` |
| <a id="r20"></a>20 | Linux 7.0, `net/ipv4/udplite.c`, missing in 7.1 [link](https://raw.githubusercontent.com/torvalds/linux/v7.0/net/ipv4/udplite.c) | `read` |
| <a id="r21"></a>21 | Linux 6.18, `net/ipv4/udp.c`: `__udp_enqueue_schedule_skb`, `__udp4_lib_err`, counters [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/udp.c) | `read` |
| <a id="r22"></a>22 | Linux 6.18, `net/ipv4/proc.c`: names of the counters [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/proc.c) | `read` |
| <a id="r23"></a>23 | Microsoft, *recvfrom function (winsock.h)*, `WSAECONNRESET`, page of 22 December 2026 [link](https://learn.microsoft.com/en-us/windows/win32/api/winsock/nf-winsock-recvfrom) | `read` |
| <a id="r24"></a>24 | W. de Bruijn, E. Dumazet, "Optimizing UDP for content delivery: GSO, pacing and zerocopy", Linux Plumbers Conference 2018, figure 1 and appendix A [link](http://vger.kernel.org/lpc_net2018_talks/willemdebruijn-lpc2018-udpgso-paper-DRAFT-1.pdf) | `read` |
| <a id="r25"></a>25 | Linux 6.18, `include/linux/udp.h`: `UDP_MAX_SEGMENTS` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/udp.h) | `read` |
| <a id="r26"></a>26 | CISA, TA14-017A, "UDP-Based Amplification Attacks", revised 18 December 2019, archived [link](https://www.cisa.gov/news-events/alerts/2014/01/17/udp-based-amplification-attacks) | `read` |
| <a id="r27"></a>27 | Cloudflare, "Memcrashed: Major amplification attacks from UDP port 11211", February 2018 [link](https://blog.cloudflare.com/memcrashed-major-amplification-attacks-from-port-11211/) | `read` |
| <a id="r28"></a>28 | RFC 2827 (BCP 38), Network Ingress Filtering, May 2000 [link](https://www.rfc-editor.org/rfc/rfc2827.txt) | `read` |
| <a id="r29"></a>29 | CAIDA, Spoofer project, summary [link](https://spoofer.caida.org/summary.php) | `read` |
| <a id="r30"></a>30 | S. Kottler, "February 28th DDoS Incident Report", GitHub, 1 March 2018 [link](https://github.blog/2018-03-01-ddos-incident-report/) | `read` |
| <a id="r31"></a>31 | memcached, release notes of 1.5.6, 27 February 2018 [link](https://github.com/memcached/memcached/wiki/ReleaseNotes156) | `read` |
| <a id="r32"></a>32 | Cloudflare, "How to receive a million packets per second", 2015 [link](https://blog.cloudflare.com/how-to-receive-a-million-packets/) | `read` |
| <a id="r33"></a>33 | Linux 4.0, `net/ipv4/udp.c`, `__udp_queue_rcv_skb` [link](https://raw.githubusercontent.com/torvalds/linux/v4.0/net/ipv4/udp.c) | `read` |
| <a id="r34"></a>34 | Kubernetes, issue 56903, "DNS intermittent delays of 5s", opened 6 December 2017 [link](https://github.com/kubernetes/kubernetes/issues/56903) | `read` |
| <a id="r35"></a>35 | Q. Machu, "5 – 15s DNS lookups on Kubernetes?", 24 June 2018 [link](https://blog.quentin-machu.fr/2018/06/24/5-15s-dns-lookups-on-kubernetes/) | `read` |
| <a id="r36"></a>36 | M. Pumputis, "netfilter: nf_conntrack: resolve clash for matching conntracks", July 2018 [link](https://github.com/torvalds/linux/commit/ed07d9a021df6da53456663a76999189badc432a.patch) | `read` |
| <a id="r37"></a>37 | M. Pumputis, "netfilter: nf_nat: skip nat clash resolution for same-origin entries", January 2019 [link](https://github.com/torvalds/linux/commit/4e35c1cb9460240e983a01745b5f29fe3a4d8e39.patch) | `read` |
| <a id="r38"></a>38 | F. Westphal, "netfilter: conntrack: allow insertion of clashing entries", February 2020 [link](https://github.com/torvalds/linux/commit/6a757c07e51f80ac34325fcd558490d2d1439e1b.patch) | `read` |
| <a id="r39"></a>39 | Kubernetes, "Using NodeLocal DNSCache in Kubernetes Clusters", opened December 2026 [link](https://kubernetes.io/docs/tasks/administer-cluster/nodelocaldns/) | `read` |
| <a id="r40"></a>40 | Linux manual, `IP_MTU_DISCOVER(2const)` [link](https://man7.org/linux/man-pages/man2/IP_MTU_DISCOVER.2const.html) | `read` |
| <a id="r41"></a>41 | Linux 6.18, `net/ipv4/af_inet.c`, `inet_create` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/af_inet.c) | `read` |
| <a id="r42"></a>42 | Linux 6.18, `nf_conntrack_core.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/nf_conntrack_core.c) | `read` |
| <a id="r43"></a>43 | Linux 6.18, `net/ipv4/ip_output.c`, `__ip_append_data` and `__ip_make_skb`. For IPv6 `ip6_output.c` beside it [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/ip_output.c) | `read` |
| <a id="r44"></a>44 | P. Mockapetris, RFC 1035, November 1987, section 2.3.4 [link](https://www.rfc-editor.org/rfc/rfc1035.txt) | `read` |
| <a id="r45"></a>45 | J. Postel, RFC 791, "Internet Protocol", September 1981, section 3.1 [link](https://www.rfc-editor.org/rfc/rfc791.txt) | `read` |
