<!-- NW-11.35 | deep | M -->
# Three-Way Handshake
`NW-11.35` [Networking](../../README.md) › Transport › TCP · about 68 minutes

Before two computers exchange a single byte, they make sure that each can hear the other, and tell each other from which number they count. That takes three short messages. They're part of TCP, the set of rules by which most programs on the internet talk: it numbers everything that's sent, repeats what gets lost and puts it in order. The three messages start each such conversation, and it's why a far away server feels slow before it has done any work. After this page you can read the three messages byte by byte, say what a slow or failing connection is waiting for, and you have built a handshake of your own.

**Needs**: [Packet Encapsulation](../../network-models/packet-encapsulation/README.md), [IPv4 & IPv6](../../ip-addressing/ipv4-ipv6/README.md). **Leads to**: [Flow Control](../flow-control/README.md), [Connection States & TIME_WAIT](../connection-states-time-wait/README.md), [Worker Processes & Accept Queues](../../high-performance-servers/worker-processes-accept-queues/README.md), [TLS & HTTPS](../../../security/cryptography-in-practice/tls-https/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Mountain Radio Check</a></td><td>Why two sentences aren't enough, and why both teams count</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Connection</a></td><td>The same three sentences between your phone and a server</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- Handshake Basics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Handshake Basics</h3>
    <h8>Three packets</h8></td>
    <td nowrap><code>HS-03</code></td><td><a href="#hs-03">SYN, SYN-ACK & ACK</a></td><td>What each of the three packets says</td></tr>
    <tr><td nowrap><code>HS-04</code></td><td><a href="#hs-04">Two-Way vs Three-Way Handshake</a></td><td>Why two packets aren't enough when an old SYN arrives late</td></tr>
    <tr><td nowrap><code>HS-05</code></td><td><a href="#hs-05">connect, listen & accept</a></td><td>Which call sends which packet, and what a program has to set</td></tr>
    <!-- Connecting in Practice -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Connecting in Practice</h3>
    <h8>Errors and costs</h8></td>
    <td nowrap><code>CT-06</code></td><td><a href="#ct-06">SYN Retransmission</a></td><td>When a lost SYN is sent again, and why users see exactly one second</td></tr>
    <tr><td nowrap><code>CT-07</code></td><td><a href="#ct-07">Refused, Reset & Timed-Out Connections</a></td><td>What a failed connect says about the other side</td></tr>
    <tr><td nowrap><code>CT-08</code></td><td><a href="#ct-08">Connection Setup Cost</a></td><td>What the round trips cost, and what reuse and preconnect save</td></tr>
    <tr><td nowrap><code>CT-09</code></td><td><a href="#ct-09">TCP Fast Open</a></td><td>Why data in the SYN saves a trip and still didn't win</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Packets & Numbers -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Packets & Numbers</h3>
    <h8>One connection, two clocks</h8></td>
    <td nowrap><code>PK-10</code></td><td><a href="#pk-10">connect & accept Timeline</a></td><td>When each side believes it's connected, and who may speak first</td></tr>
    <tr><td nowrap><code>PK-11</code></td><td><a href="#pk-11">SYN Segment Format</a></td><td>How to read the first packet byte by byte</td></tr>
    <tr><td nowrap><code>PK-12</code></td><td><a href="#pk-12">SYN Options</a></td><td>What is offered once and can never be added later</td></tr>
    <tr><td nowrap><code>PK-13</code></td><td><a href="#pk-13">Initial Sequence Numbers</a></td><td>Why the first number is a clock plus a secret hash</td></tr>
    <tr><td nowrap><code>PK-14</code></td><td><a href="#pk-14">Simultaneous Open</a></td><td>How two SYNs that cross make one connection without a listener</td></tr>
    <!-- SYN Floods -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>SYN Floods</h3>
    <h8>A million first packets, no second</h8></td>
    <td nowrap><code>SF-15</code></td><td><a href="#sf-15">Half-Open Connections</a></td><td>What one forged SYN costs the server</td></tr>
    <tr><td nowrap><code>SF-16</code></td><td><a href="#sf-16">SYN Cookies</a></td><td>How 32 bits of sequence number replace the server's memory</td></tr>
    <tr><td nowrap><code>SF-17</code></td><td><a href="#sf-17">SYN Flood Capacity</a></td><td>How many forged SYNs a server survives, and where to drop them</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three days on which it went wrong</h8></td>
    <td nowrap><code>RC-18</code></td><td><a href="#rc-18">Predictable Sequence Numbers (Shimomura, 1994)</a></td><td>How somebody spoke in another computer's name without hearing one answer</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">SYN Flood on Panix (1996)</a></td><td>How 48 kbit/s kept the mail of an internet provider away</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Lost SYNs in Kubernetes (XING, 2017)</a></td><td>Why requests took exactly one or three seconds longer</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps on your computer</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">Handshake over UDP</a></td><td>How to build two messages, break them, and repair them with a third</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Loopback Experiments & Exercises</a></td><td>How the real handshake of your computer behaves, and what to try next</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-23</code></td><td><a href="#rf-23">Common Misconceptions</a></td><td>What people get wrong, and why</td></tr>
    <tr><td nowrap><code>RF-24</code></td><td><a href="#rf-24">Formulas & Glossary</a></td><td>The sums and the words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Two rescue teams, two radios and bad weather. No computer needed.

<a id="id-01"></a>
## `ID-01` Mountain Radio Check
<!-- The Idea | A scene | Why two sentences aren't enough, and why both teams count -->
Somebody is missing on a mountain. Team North searches one side, team South the other. They only have radios, and no straight line of sight. A station on the hill between them passes each sentence on. Sometimes it misses one, sometimes it holds one back and sends it late, and nobody tells you which. Before North reads out where to search, it wants to be sure that South is there.

![A small brick hut with solar panels and antennas on a bare green hill, with mountains behind it](./figures/radio-repeater.jpg)
*Figure 1: Such a station of a mountain rescue team passes on what it hears from one side of the mountain to the other. If it misses a sentence, neither side is told. Photo: Alan Hughes, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Mountain_Rescue_Radio_Repeater_-_geograph.org.uk_-_7845304.jpg). Scaled down.*

So they talk like this:

1. North: "Can you hear me? I count from 40."
2. South: "Yes, you said 40. Can you hear me? I count from 700."
3. North: "Yes, you said 700."

**Saying the number back is the proof.** Only somebody who heard the 40 can repeat it.

![Three panels with a person on each of two mountains. A small table under each panel shows what North and South know after that sentence. After the third, both know that both directions work. Whether the third sentence arrived is still a question mark for North](./figures/two-teams.svg)
*Figure 2: Three sentences settle whether each side hears the other. Whether the last sentence arrived, North can't know. The talk that follows answers it.*

**Why not stop after two?** North would be content: it asked and got an answer. But look at South in the middle panel. It has spoken into the fog and heard nothing back. If it now read out the position of the injured person, it might be talking to nobody.

**Why not a fourth?** North doesn't know whether its last "yes" was heard. A fourth sentence would only move that question to South. So North simply starts talking. If South missed the "yes", it repeats its own sentence, and North says "yes" again.

**Why both count.** From now on every sentence has a number. North's next one is 41, then 42. A hole is noticed at once.

![South's notebook with the numbers 40, 41, 42, a question mark and 44. An arrow leads to the words: 43 is missing, please say it again](./figures/notebook.svg)
*Figure 3: Without numbers South would never learn that a sentence was lost. With them it asks for number 43.*

**The late message.** Suppose the station held back a sentence of North's for a few minutes. The talk it belonged to is long over. Now it comes out, and South hears: "Can you hear me? I count from 90." It can't know that this is old. So it answers as always. What saves it is that it waits for the third sentence:

![Three pictures. An old sentence with the number 90 comes out of the station. South answers and writes 90, waiting, in its notebook. North says: 90? Not from now, forget it. South crosses the line out](./figures/late-message.svg)
*Figure 4: South can't recognize an old sentence, but North can. With only two sentences South would have started to talk before North could object.*

**What if a sentence is lost?** Whoever waits for an answer and hears nothing says the same sentence again after a while. How long to wait is a hard question. Too short, and you talk over the answer. Too long, and you lose time.

<a id="id-02"></a>
## `ID-02` Connection
<!-- The Idea |  | The same three sentences between your phone and a server -->
Your phone has the same problem each time it wants something from another computer. Between them lie cables and a dozen machines that pass messages on. Any of them can lose one, and usually nobody says so. So the phone and the other computer begin with the three sentences of the rescue teams.

![A phone and a server with three arrows between them: can you hear me, I count from 40. Yes, 40, can you hear me, I count from 700. Yes, 700, and here is my request](./figures/phone-server.svg)
*Figure 5: The phone may send its request right behind the third sentence. It has waited for one trip there and back.*

| Word | On the mountain | What it means |
|---|---|---|
| Packet | one sentence on the radio | one message on the network |
| Address | the name of a team | the number under which a computer is reached, like the one on an envelope. Each packet carries two: where it goes, and where it says it comes from |
| Client | North | the computer that speaks first, here your phone |
| Server | South | the computer that waits to be asked |
| Connection | both teams have noted the other's number | a note in each of the two computers: the other one hears me, and it counts from here |
| Handshake | the three sentences | the three messages that make a connection |
| Sequence number | 40, 41, 42 | the number that a message carries, so that holes and old messages are noticed |
| Round trip | from the question to the answer | the time for a message to get there and for the answer to come back |

**Where the picture stops being true.** The teams keep a radio channel for themselves. A connection reserves nothing on the way: every packet travels on its own, two packets may take different roads, and most machines between the two don't know that a connection exists. The teams also know each other's voices. A computer sees only the sender's address on a packet, and anybody can write a false sender on an envelope. That's why the first number isn't 40. It's a number of up to ten digits that no stranger should be able to guess. And a server doesn't talk to one team, but to thousands at once. For each one that has said only the first sentence it keeps a note, and strangers can fill its notebook with first sentences.

**Where you've met it.** When you send an email, open most web pages or log in to a computer at work, your device first shakes hands like this. It does so once per connection, not once per request: a connection stays open for a while, and many requests travel over it. You don't notice, because a round trip inside your country takes a few hundredths of a second. From Brazil to Germany it's about 0.2 seconds, the blink of an eye. A program that opens a new connection for each of ten requests, one after the other, makes you wait nine blinks longer for the handshakes alone. If the connection is also encrypted, as most are, it's at least eighteen.

**In one breath.** Each side asks "can you hear me?", says from which number it counts, and hears its own number back. With two messages the second speaker wouldn't know whether its voice arrives, and an old message could start a talk that nobody wants. The third fixes both, and the first useful word has to wait for one trip there and back.

What do these three messages look like in a real network, and what does a program have to do to send them?

# Level 2: How it works
The same conversation as a client in São Paulo and a server in Frankfurt have it, with its rules, its errors and its price.

## Reference path
Every example on this page uses these two computers. The words in the table:

- **Port**: a number that says which program on a computer is meant. 443 is the web server.
- **Kernel**: the core of the operating system. It sends and receives the packets, programs only ask it to.
- **TTL**, time to live: a counter in each packet that every router on the way lowers by one. At zero the packet is thrown away.
- **MTU and MSS**: the largest packet the path carries, and the most data that fits in it after 20 bytes of address header (IP) and 20 bytes of TCP header. A packet of TCP is also called a segment.
- **Loopback**: a network connection of a computer to itself, good for experiments.
- **Window**: how many bytes one side may send before it has to wait for a confirmation. The other side sets it. The field for it holds at most 65,535, and an agreed **window scale** of 7 means: times 2⁷ = 128.
- **Half open**: the server has answered the first message and waits for the third.
- **SYN cookie**: a trick that lets a server answer without writing anything down ([SF-16](#sf-16)).
- **Firewall with connection tracking**: a filter in front of the server that keeps a list of all connections passing through it.

| Parameter | Value | Origin |
|---|---|---|
| Client | 192.0.2.10, port 51000, in São Paulo | set |
| Server | 198.51.100.80, port 443, in Frankfurt | set |
| Distance | 9,800 km | set |
| Round trip | 200 ms, taken as 100 ms each way | set |
| Routers on the way | 14, so a TTL of 64 arrives as 50 | set, calc |
| Largest packet (MTU) | 1500 bytes, so MSS = 1500 - 20 - 20 = 1460 bytes | set, calc |
| Random loss | 0.1 % in each direction | set |
| Bottleneck | 1 Gbit/s | set |
| Server under attack | 10 Gbit/s card, room for 4,096 half-open connections, SYN cookies on (the default), firewall with connection tracking for 262,144 connections | set |
| Kernel on both sides | Linux 6.5 or later, default settings, unless the text says otherwise | set |
| Measurements | Apple M1 Max, macOS 27.3, loopback interface | set |

<a id="hs-03"></a>
## `HS-03` SYN, SYN-ACK & ACK
<!-- Handshake Basics | Three packets | What each of the three packets says -->
The three sentences have names. "Can you hear me? I count from x" is the **SYN**, short for synchronize. "Yes, x. Can you hear me? I count from y" is the **SYN-ACK**. "Yes, y" is the **ACK**, short for acknowledgment. All three are ordinary TCP packets. SYN and ACK are single bits in them.

```mermaid
sequenceDiagram
    autonumber
    participant C as Client, São Paulo
    participant S as Server, Frankfurt
    C->>S: SYN, seq = x
    Note over S: half open
    S->>C: SYN-ACK, seq = y, ack = x + 1
    Note over C: connected
    C->>S: ACK, ack = y + 1
    Note over S: connected
    C->>S: first data, seq = x + 1
```
*Figure 6: Each side sends its number once and gets it back plus one. The client is connected half a round trip earlier than the server.*

North's 40 and South's 700 were easy to say. In the real packets of [PK-11](#pk-11), x is 981,405,892 and y is 3,253,078,866. Computers print them in base 16, with the digits 0 to 9 and a to f, two per byte: `3a7f10c4` and `c1e60b52`.

| Packet | Says | Also carries | Lost? Who repeats |
|---|---|---|---|
| SYN | my first number is x | what I can do, as a list of **options** at the end of the header: packet size, larger windows, reports of gaps | the client, after 1 s |
| SYN-ACK | I got x, my first number is y | what I can do | the server after 1 s, and the client repeats its SYN |
| ACK | I got y | may already carry data | nobody needs to, if data follows. Otherwise the server repeats its SYN-ACK |

- **"Plus one" means "I expect this one next".** The SYN counts as one byte, so x + 1 is the number of the first byte of data. That's how a flag without data can be confirmed and sent again. [[1]](#r1)
- **Why not four?** Two numbers, each sent and confirmed, make four messages. The server's confirmation and its own number travel together, so three are enough.
- **Afterwards both sides are equal.** Client and server are only names for who started.

<a id="hs-04"></a>
## `HS-04` Two-Way vs Three-Way Handshake
<!-- Handshake Basics |  | Why two packets aren't enough when an old SYN arrives late -->
South can't know that a message is old, and neither can a server. A SYN that was held up somewhere looks like a new one. The third packet asks the client: did you really mean this? The specification names this as the principal reason for three packets. [[1]](#r1)

![Two time lines side by side. In both, an old SYN reaches the server at 100 ms and the client's reset at 300 ms. With two packets the server's program has had the connection for those 200 ms, with three it hears nothing](./figures/old-syn.svg)
*Figure 7: The same old SYN and the same reset. With two packets it comes 200 ms after the program got the connection. With three it comes in time.*

| With an old SYN, number 90 | Two packets | Three packets |
|---|---|---|
| Server after its answer, 100 ms | connected, tells the program, may send data | half open, the program knows nothing |
| Client reads "ack 91", 200 ms | sends a reset (**RST**) with number 91 | the same |
| RST arrives, 300 ms | ends a connection that the program already uses | server is back in LISTEN, the state in which it waits for a first message |
| If the RST is lost | the connection stays until some timeout | the half-open entry expires by itself |

- **How old can a packet be?** The specification assumes at most 2 minutes, the maximum segment lifetime (MSL), and calls that an engineering choice. [[1]](#r1) The dangerous copies come from an earlier connection between the same addresses and ports, or from before a restart. First numbers that move on with a clock ([PK-13](#pk-13)) and the waiting time after a close ([TIME_WAIT](../connection-states-time-wait/README.md)) protect against them too.
- **What it doesn't prove**: who the client is. It proves only that somebody receives packets at the client's address. That's still worth a lot, because a forged address can't finish the handshake ([SF-16](#sf-16)).
- **What it can't promise**: North's open question from Figure 2. The client doesn't know whether its last ACK arrived. TCP lives with that, because the first data carries the same confirmation again.
- **An old SYN can also hit a connection that's open.** Then the server doesn't close it. It answers with a "challenge ACK" that names the number it expects, and drops the SYN. A real peer that has restarted replies with a matching RST. [[1]](#r1)

You can build the left side yourself in [BY-21](#by-21), with 34 lines of Python.

<a id="hs-05"></a>
## `HS-05` connect, listen & accept
<!-- Handshake Basics |  | Which call sends which packet, and what a program has to set -->
A program never sees the three packets. It makes a call, and the operating system does the talking. The server says once that it's ready to listen, the client asks for a connection, and each gets a socket, the handle to read and write with.

```python
import socket

# Server
listener = socket.create_server(("", 443), backlog=4096)    # bind and listen: from now on SYNs are answered
conn, address = listener.accept()                           # returns when a handshake is complete

# Client
sock = socket.create_connection(("198.51.100.80", 443), timeout=3.5)    # SYN out, returns with the SYN-ACK
```

```mermaid
stateDiagram-v2
    direction LR
    [*] --> LISTEN: listen()
    [*] --> SYN_SENT: connect(), send SYN
    LISTEN --> SYN_RECEIVED: SYN arrives, send SYN-ACK
    SYN_SENT --> ESTABLISHED: SYN-ACK arrives, send ACK
    SYN_RECEIVED --> ESTABLISHED: ACK arrives
    SYN_RECEIVED --> LISTEN: RST arrives
```
*Figure 8: The client takes the way over SYN_SENT, the server the one over LISTEN. ESTABLISHED is the word for connected. Tools such as `ss` and `netstat` print these names or short forms of them.*

| Setting | Default | What to know |
|---|---|---|
| `backlog` in `listen()` | set by the program | places in the accept queue. A larger value is cut without a warning to `somaxconn`, a setting of the whole machine, 4,096 since version 5.4 [[8]](#r8) |
| Timeout of `connect()` | the system's: 131 s on Linux | always set your own, a little above 3 s here ([CT-06](#ct-06)) |
| `TCP_SYNCNT` | 6 | how often this socket repeats its SYN with doubled waits. Since Linux 6.5 four repetitions one second apart come before that [[36]](#r36)[[40]](#r40) |
| `TCP_DEFER_ACCEPT` | off | wakes the server only when data has arrived, not at the ACK [[36]](#r36) |

**Two waiting rooms.** The kernel keeps new connections in two places before your program sees them. The first holds the half-open ones, from the SYN to the ACK. The second is the **accept queue**: finished handshakes that your program hasn't picked up yet. The kernel puts them in, and each `accept()` takes one out. `backlog` is the number of places.

![A SYN goes into the half-open list, the last ACK moves the connection to the accept queue, accept() hands it to the program. If the accept queue is full, new SYNs and last ACKs are dropped](./figures/queues.svg)
*Figure 9: A slow program fills the second room. From then on the kernel drops packets at two doors, and the client sees two different things.*

- **A new SYN is dropped.** The client sees silence and tries again a second later. [[12]](#r12)
- **The last ACK is dropped, if the queue filled up in between.** The client has its SYN-ACK, so `connect()` succeeds. It sends its request and hears nothing: connected, then silent. The server still has a half-open entry. It repeats the SYN-ACK, and the next ACK or request that finds a free place gets in. With `tcp_abort_on_overflow` = 1 it sends an RST instead, but the default is 0. [[8]](#r8)[[20]](#r20)[[30]](#r30)
- **How many places the first room needs**: connections per second × round trip. 1,000 per second × 0.2 s = 200 half-open connections of honest clients at any moment (**calc**).
- **The kernel answers, not the program.** A server that hangs and never calls `accept()` still completes handshakes until its queue is full. So "I can connect" doesn't mean "it works". The queues belong to [Worker Processes & Accept Queues](../../high-performance-servers/worker-processes-accept-queues/README.md).
- **Many connects at once**: normally `connect()` stops the program until the answer is there. A socket can be switched to non-blocking. Then the call returns at once with the code `EINPROGRESS`, "I'm working on it", and the program does something else. When the kernel reports that the socket can be written to, the attempt is over, well or badly. The option `SO_ERROR` says which. [[37]](#r37)

<a id="ct-06"></a>
## `CT-06` SYN Retransmission
<!-- Connecting in Practice | Errors and costs | When a lost SYN is sent again, and why users see exactly one second -->
If no answer comes, say it again. But after how long? For a lost data packet the sender knows the round trip and waits a little longer than that. For a SYN it knows nothing, so it waits a fixed second. RFC 6298, one of the documents in which the internet's rules are written, set that second in 2011, it was 3 before. [[5]](#r5) How the timer works later is in [Retransmission](../retransmission/README.md).

![Step chart of SYNs sent over 131 seconds. Linux since 6.5 has sent six after five seconds and 11 at the end, Linux before 6.5 three and 7](./figures/syn-retries.svg)
*Figure 10: Newer systems knock every second for five seconds, then ever more rarely. Older ones doubled the wait from the start: three SYNs after five seconds instead of six, and 7 instead of 11 in all. Computed by [`arithmetic.py`](arithmetic.py).*

| Sender | Sent again at (s after the first) | Gives up at | How it's known |
|---|---|---:|---|
| Linux client before 6.5 | 1, 3, 7, 15, 31, 63 | 127 s | **calc**: 1+2+4+8+16+32+64 |
| Linux client since 6.5 (2023) | 1, 2, 3, 4, 5, 7, 11, 19, 35, 67 | 131 s | **calc**, same totals in the documentation [[8]](#r8)[[9]](#r9)[[10]](#r10) |
| Linux server, SYN-ACK, old and new | 1, 3, 7, 15, 31 | 63 s | **calc** and [[8]](#r8) |
| macOS 27.3 client | 1, 2, 3, 4, 5, 7, 11, 19, 35, 67 | 75 s | table in the kernel [[28]](#r28), end and steps from 5 s on measured |

- **Two settings add up.** Linux first waits the same second four times (`tcp_syn_linear_timeouts` = 4, "linear" because the wait doesn't grow). Then it repeats six more times with doubled waits (`tcp_syn_retries` = 6): 1, 2, 4, 8, 16 and 32 s. That makes 10 repetitions, and after the last one it waits 64 s. Google added the first because an early retry gives routers a chance to pick another path. The commit message says that macOS and iOS had done so for over a decade. [[9]](#r9)
- **SYN-ACKs keep the old list.** The documentation says that the linear waits have no effect on the passive side. [[8]](#r8) A repeated SYN from the client also triggers a new SYN-ACK at once. [[30]](#r30)
- **How often it happens**: one of two packets is lost with 1 - 0.999² = 0.2 % (**calc**). A service that opens 1,000 connections per second on this path has two users per second waiting 1.2 s instead of 0.2.
- **How to recognize it**: a latency histogram with a small bump at 1 s above normal, and on old clients at 3 s and 7 s. Slow software makes smooth tails, timers make bumps.
- **A second loss costs more than time.** A new connection doesn't know how much the path carries. So a sender starts with 10 packets and doubles that after each round trip in which the answers arrive (slow start, see [Congestion Control](../congestion-control/README.md)). A Linux side that had to repeat its own SYN or SYN-ACK more than once starts with 1. [[12]](#r12) A page of 30 KB is 21 segments (**calc**):

| The server's SYN-ACK was repeated | Packets per round trip | Round trips |
|---|---|---:|
| at most once | 10, 11 | 2 |
| twice or more | 1, 2, 4, 8, 6 | 5, so 600 ms more |

- **Each side counts only its own.** If the client's SYN was lost twice and never reached the server, the server still starts with 10. Only what the client itself sends, such as an upload, starts slowly.
- **What to do**: set your own connect timeout, a little above 1 s plus the round trip, or above 3 s. A timeout of exactly 1 s gives up just before the retry could have worked.
- **Own number of tries**: `tcp_syn_retries` counts for the whole machine, `TCP_SYNCNT` for one socket. [[36]](#r36)

<a id="ct-07"></a>
## `CT-07` Refused, Reset & Timed-Out Connections
<!-- Connecting in Practice |  | What a failed connect says about the other side -->
"Go away" is an answer, silence isn't. A connect fails in three ways, and the time it takes says as much as the error. An answer within one round trip means that a machine is there. Silence means that a packet was dropped, and it doesn't say where.

| What comes back | Error | After | What it means |
|---|---|---|---|
| RST and ACK, `seq 0`, `ack` = SYN + 1 | `ECONNREFUSED` | 200 ms, one round trip | the machine is up, nothing listens on this port, or a firewall is set to reject |
| "unreachable" from a router (an ICMP packet, the network's error message) | `EHOSTUNREACH`, `ENETUNREACH` | below 200 ms, or only at the timeout | no route, or a filter. The specification calls most of these soft errors: the client should note them and keep trying, because the route may come back [[1]](#r1) |
| nothing | `ETIMEDOUT` | 131 s Linux, 75 s macOS, usually your own timeout first | firewall that drops, dead address, lost route, or a **full accept queue** |
| SYN-ACK, then nothing | none from `connect()`, your read times out | your own timeout | the last ACK met a **full accept queue** ([HS-05](#hs-05)), or the program hangs |
| SYN-ACK, later RST | `ECONNRESET` on read or write | any time | connected, then the other side or a box between them gave up |

- **Overload looks like loss.** Linux drops the new SYN or the last ACK when the accept queue is full and sends no RST. [[12]](#r12)[[30]](#r30) So a process that is too slow looks like a bad network. A counter on the server tells them apart, because it counts both kinds: if `nstat -az TcpExtListenOverflows` grows, it's overload. If it stands still while clients time out, look at the network. [[29]](#r29)
- **Seen on this machine**: a closed port on loopback, the computer talking to itself, refused after 85 µs, an address without an answer after 75.0 s ([BY-22](#by-22)).
- **Refused is good news for a client with several addresses.** It can try the next one after one round trip instead of after its timeout.
- **Silence is why browsers don't wait.** With an IPv6 and an IPv4 address for the same name, they start the second attempt while the first is still open. RFC 8305 recommends 250 ms between them and calls the first repeated SYN the natural moment. [[38]](#r38)

<a id="ct-08"></a>
## `CT-08` Connection Setup Cost
<!-- Connecting in Practice |  | What the round trips cost, and what reuse and preconnect save -->
The three packets are tiny. What they cost is waiting: one trip there and back before the first useful byte. On this path a round trip takes 200 ms and can't take less than about 96, because light in glass needs that long. So the only way to a faster start is fewer round trips before the request leaves.

![Line graph of the time to the first byte against distance for four ways to start. At 9,800 km they take 800, 600, 400 and 200 ms. The point of 122 ms at 2,000 km is marked on the line of TLS 1.3](./figures/setup-cost.svg)
*Figure 11: Next door nobody notices the difference. Across an ocean the kind of start decides between 200 and 800 ms. Computed by [`arithmetic.py`](arithmetic.py), with the detours of the reference path at every distance: a straight line, while real short paths have a floor of some milliseconds. QUIC is a new connection. The variants with early data are only in the table.*

**One point by hand**: the reference path has 200 ms for 9,800 km. At 2,000 km that's 2,000 / 9,800 = 0.204 of it, so a round trip takes 0.204 × 200 = 40.8 ms. A new connection with TLS 1.3 needs three: 3 × 40.8 = 122 ms (**calc**). TLS is the encryption that follows the handshake, and it has its own round trips. QUIC is a younger protocol that can take the place of TCP. It does both at once:

| Start | Needs | TCP, round trips | TLS, round trips | Request and first byte, round trips | Total (**calc**) |
|---|---|---:|---:|---:|---:|
| New connection, TLS 1.2 | nothing, first visit | 1 | 2 | 1 | 800 ms |
| New connection, TLS 1.3 | nothing, first visit | 1 | 1 | 1 | 600 ms |
| TLS 1.3 with early data (the request travels with the first TLS message) | a ticket from an earlier visit, and a request that may arrive twice | 1 | 0 | 1 | 400 ms |
| QUIC, new | nothing, first visit | 0 | 1 | 1 | 400 ms |
| QUIC with early data | the same ticket and kind of request | 0 | 0 | 1 | 200 ms |
| **Connection that's already open** | an earlier request | 0 | 0 | 1 | **200 ms** |

- **Reuse beats every protocol trick.** An open connection costs what QUIC with early data costs, without the risk of a repeated request. A client that opens one per request pays 600 ms for 200 ms of work, and starts with 10 segments each time.
- **Preconnect** does the same work earlier. A browser that is told the host while it parses the page has the 400 ms of TCP and TLS 1.3 behind it when the first request comes. It pays off only for hosts you're sure to use, because an unused connection costs the server memory and a TLS signature.
- **Move the end of the connection.** With a proxy 5 ms from the user, the two setup trips take 10 ms instead of 400. The proxy keeps its long connection to Frankfurt open. The first byte then comes after 5 + 5 + 205 = 215 ms (**calc**).
- **Details elsewhere**: the TLS trips in [TLS & HTTPS](../../../security/cryptography-in-practice/tls-https/README.md), the joint handshake in [QUIC](../../udp-quic/quic/README.md).

<a id="ct-09"></a>
## `CT-09` TCP Fast Open
<!-- Connecting in Practice |  | Why data in the SYN saves a trip and still didn't win -->
Why not ask the question in the first sentence? A returning client could send its request in the SYN. What stops it is forged addresses: the server would do work for anybody. Fast Open (RFC 7413, 2014, experimental) solves that with a cookie of 4 to 16 bytes that proves "I've been at this address before". [[7]](#r7)

| Visit | In the SYN | Server's program gets the request | First byte back (**calc**) |
|---|---|---:|---:|
| normal handshake | nothing | 300 ms | 400 ms |
| first, with Fast Open | request for a cookie | 300 ms | 400 ms |
| next, with Fast Open | cookie and request | 100 ms | 200 ms |

1. **First visit**: the client sends an empty option 34 and gets a cookie in the SYN-ACK. No time saved.
2. **Next visit**: SYN with cookie and data. The server checks the cookie and gives the data to the application at 100 ms, before the handshake ends. The first byte is back at 200 ms instead of 400 (**calc**).
3. **Wrong or missing cookie**: the server acknowledges only the SYN, and the client sends the data again.

- **The data can arrive twice**, because a copied SYN looks like a new one. Only requests that may be repeated are safe. [[7]](#r7)
- **What went wrong**: Apple, which ran it in its clients, reported an 80 % success rate, as a measurement paper of 2017 cites it. The main causes were stripped options and firewalls on access networks that swallow the packets. [[24]](#r24) Some of these devices even let the handshake pass and then blocked the whole connection. [[25]](#r25)
- **And at the server**: a study of 2019 found that the first return to a site that supports it fails in 40 % of cases, because a big site has many servers, and the next visit is sent to another one of them, at another address, for which the client has no cookie. [[26]](#r26)
- **Today**: Linux has the client side on and the server side off by default. It can switch the client side off for a while after a path swallowed such packets without a word, but that is off by default too. [[8]](#r8) Firefox removed its code. [[27]](#r27) Its idea lives on in QUIC, which hides the handshake from the firewalls and other boxes in between.

The packets, the timers and the errors have been names so far. What exactly is on the wire, what does the server write down, and who has abused it?

# Level 3: Under the hood
One connection of the reference path in slow motion, then its bytes, its numbers, the attack on its weak spot, and three days on which it went wrong.

<a id="pk-10"></a>
## `PK-10` connect & accept Timeline
<!-- Packets & Numbers | One connection, two clocks | When each side believes it's connected, and who may speak first -->
The two teams aren't sure at the same moment, and neither are the two computers. The client is done after one round trip, the server half a round trip later. In between, the client may already send, and usually does.

![Animation in eight steps: the SYN travels to the server in 100 ms, the SYN-ACK back until 200 ms, connect returns, the ACK arrives at 300.1 ms, accept returns, and the answer is back at 400.2 ms](./figures/handshake.svg)
*Figure 12: Watch the boxes connect() and accept(). The first returns at 200.0 ms, the second at 300.1 ms. For 100 ms only one side is connected.*

| # | Time | Where | What happens | Client | Server |
|---:|---:|---|---|---|---|
| 1 | 0.0 ms | client | `connect()`: picks `3a7f10c4`, sends the SYN | SYN-SENT | LISTEN |
| 2 | 100.0 ms | server | SYN arrives, a request socket of 320 bytes is stored | SYN-SENT | SYN-RECEIVED |
| 3 | 100.0 ms | server | picks `c1e60b52`, sends the SYN-ACK within microseconds | SYN-SENT | SYN-RECEIVED |
| 4 | 200.0 ms | client | SYN-ACK arrives, **`connect()` returns** | ESTABLISHED | SYN-RECEIVED |
| 5 | 200.1 ms | client | ACK leaves, the request follows at 200.2 ms | ESTABLISHED | SYN-RECEIVED |
| 6 | 300.1 ms | server | ACK arrives, full socket made, it moves to the accept queue. The program already waits in **`accept()`, which returns** | ESTABLISHED | ESTABLISHED |
| 7 | 300.2 ms | server | the request is there, the answer leaves | ESTABLISHED | ESTABLISHED |
| 8 | 400.2 ms | client | the first byte of the answer arrives | ESTABLISHED | ESTABLISHED |

The listening socket itself stays in LISTEN the whole time. SYN-RECEIVED belongs to the new connection.

| Gap in a capture | Taken on the client | Taken on the server |
|---|---|---|
| SYN to SYN-ACK | **200 ms, the round trip** | microseconds, the server's own work |
| SYN-ACK to ACK | 0.1 ms, the client's own work | **200 ms, the round trip** |

- **Which clock says what**: subtract only times from the same capture. Two machines whose clocks differ by 5 ms turn a one-way delay of 100 ms into 95 or 105. The timestamp option is no help, because each side counts from its own start.
- **The round trip ends where TCP ends.** Behind a load balancer that terminates connections, the 200 ms describe the way to the balancer, not to the server behind it.
- **If the third packet is lost**, nobody notices when the client speaks first, because every later packet carries the same acknowledgment. If the server speaks first (SMTP, MySQL), both wait. The server's timer sends the SYN-ACK again 1 s after the first, at 1,100 ms, and the greeting arrives at 1,400 ms instead of 400 (**calc**).

<a id="pk-11"></a>
## `PK-11` SYN Segment Format
<!-- Packets & Numbers |  | How to read the first packet byte by byte -->
A server that gets the first packet knows nothing about the sender. So the SYN must carry everything: who, to which port, starting at which number, with which abilities. That fits in 60 bytes, 20 of IP and 40 of TCP. They're printed in base 16, two digits per byte: `c738` is 0xc7 × 256 + 0x38 = 199 × 256 + 56 = port 51,000.

![The 40 bytes of the TCP part of the SYN in rows of four bytes: ports, sequence number, an empty acknowledgment number, length, flags, window, checksum, then the options](./figures/syn-bytes.svg)
*Figure 13: The TCP part of the SYN, four bytes per row. The first five rows are in every TCP packet, the last five are options. Values from [`packets.py`](packets.py).*

```text
SYN      0.0 ms, client sends, 60 bytes, IP checksum f30c, TCP checksum e3fd
  00  4500 003c 5b21 4000 4006 f30c c000 020a c633 6450      IP header
  20  c738 01bb 3a7f 10c4 0000 0000 a002 faf0 e3fd 0000      TCP header
  40  0204 05b4 0402 080a 0a3c 5e10 0000 0000 0103 0307      TCP options
SYN-ACK  200.0 ms, client receives, 60 bytes, IP checksum 5c2e, TCP checksum a352
  00  4500 003c 0000 4000 3206 5c2e c633 6450 c000 020a
  20  01bb c738 c1e6 0b52 3a7f 10c5 a012 fe88 a352 0000
  40  0204 05b4 0402 080a 7b20 f4a8 0a3c 5e10 0103 0307
ACK      200.1 ms, client sends, 52 bytes, IP checksum f313, TCP checksum cde9
  00  4500 0034 5b22 4000 4006 f313 c000 020a c633 6450
  20  c738 01bb 3a7f 10c5 c1e6 0b53 8010 01f6 cde9 0000
  40  0101 080a 0a3c 5ed8 7b20 f4a8
```

[`packets.py`](packets.py) builds these bytes and computes the checksums (**calc**). The field order is from the specification. [[1]](#r1)

| Byte of packet | Byte of TCP | SYN | Meaning |
|---:|---:|---|---|
| 8 | | `40` | TTL 64. In the SYN-ACK it's `32` = 50, after 14 routers |
| 20 | 0 | `c738` `01bb` | ports 51000 and 443 |
| 24 | 4 | `3a7f10c4` | the client's initial sequence number, North's 40. Random to an outsider |
| 28 | 8 | `00000000` | nothing to acknowledge yet |
| 32 | 12 | `a0` | header length: 10 words of 4 bytes = 40 bytes |
| 33 | 13 | `02` | flags: SYN = `02`, SYN and ACK = `12`, ACK = `10`, RST and ACK = `14` |
| 34 | 14 | `faf0` | window 64,240 bytes, never scaled in a SYN [[3]](#r3) |
| 36 | 16 | `e3fd` | checksum over addresses, protocol, length, header and data |
| 40 | 20 | 20 bytes | options, decoded in [PK-12](#pk-12) |

- **Follow the numbers.** The SYN has `3a7f10c4`, the SYN-ACK confirms `3a7f10c5`. It brings `c1e60b52`, and the ACK confirms `c1e60b53`.
- **The third window isn't 502 bytes.** `01f6` = 502 is shifted by the client's window scale of 7: 502 × 128 = 64,256 bytes (**calc**). A capture that starts after the handshake can't know the 7 and shows a window 128 times too small.
- **Wrong checksums in your own capture are normal.** When the network card computes them, a capture on the sending machine sees the packet before that. Judge checksums on the receiving side.

<a id="pk-12"></a>
## `PK-12` SYN Options
<!-- Packets & Numbers |  | What is offered once and can never be added later -->
The first sentence is also the only chance to say what you can do. The TCP header of 1981 has a 16-bit window and no room for new ideas. Everything since then is an option, and most options count only if both SYNs carry them. What gets lost here stays lost until the connection closes.

The hex in the first column is from the client's SYN.

| Bytes in the SYN | Kind, length | Option | Sent by | If it's missing |
|---|---|---|---|---|
| `0204 05b4` | 2, 4 | maximum segment size: 1460 | both, SYN only | sender must assume 536 bytes on IPv4, 1220 on IPv6 [[1]](#r1) |
| `0402` | 4, 2 | selective acknowledgment allowed | both, SYN only | repair of several losses gets slow [[4]](#r4) |
| `080a 0a3c5e10 00000000` | 8, 10 | timestamps: my clock, echo of yours | both, the server only if the client's SYN had it | no protection against wrapped numbers [[3]](#r3) |
| `01` | 1, 1 | padding (NOP) | anyone | nothing |
| `0303 07` | 3, 3 | window scale: shift by 7 | both, SYN only, the server only if the client's SYN had it | window stays at 65,535 bytes [[3]](#r3) |
| not used here | 34, 6 to 18 | Fast Open cookie | both, SYN only | normal handshake [[7]](#r7) |

- **What a lost window scale costs** depends on the path. Without it a connection gets at most 65,535 bytes per round trip, here 2.62 Mbit/s (**calc**). On a path of the same length without loss that carries 1,000 Mbit/s, that's 380 times slower, and nothing in the logs of either side says why. On the reference path you'd hardly notice: with 0.1 % loss one connection reaches only about 3.3 Mbit/s anyway ([Congestion Control](../congestion-control/README.md)).
- **MSS isn't negotiated.** Each side announces what it can receive, and the two directions may differ. The announced 1460 becomes 1448 bytes of data per packet, because the timestamps take 12 bytes in each one.
- **The space is nearly full.** A TCP header has at most 60 bytes, 40 of them options. This SYN uses 20. A Fast Open cookie of 8 bytes takes 10 more.

<a id="pk-13"></a>
## `PK-13` Initial Sequence Numbers
<!-- Packets & Numbers |  | Why the first number is a clock plus a secret hash -->
North counts from 40, but a computer must not pick a number that a stranger could guess. The first sequence number has two enemies: packets of an earlier connection with the same addresses and ports, and an attacker who wants to guess it and speak in the client's name. A clock beats the first, because an old packet is gone after 2 minutes, the MSL of [HS-04](#hs-04), and all clocks below need longer for a full turn. A keyed hash beats the second. RFC 6528 adds them: `ISN = clock + F(addresses, ports, secret)`. [[2]](#r2)

| Clock | Tick | 2³² ticks last (**calc**) |
|---|---:|---:|
| RFC 793 and RFC 6528, as written | 4 µs | 17,180 s = 4.77 h |
| RFC 9293, "approximately every 4.55 hours" [[1]](#r1) | 3.81 µs, if it's 2¹⁸ ticks per second | 16,384 s = 4.55 h |
| Linux, `ktime_get_real_ns() >> 6` [[14]](#r14) | 64 ns | 274.9 s = 4.6 min |

- **What the hash does**: every pair of address and port gets its own offset. Attackers who connect from their own address learn the clock, but not the offset of someone else's connection. Linux uses SipHash with a random key made at the first use. [[14]](#r14)
- **Why Linux ticks faster**: a new connection on the same ports must start above the old one. The clock gains one number per 64 ns, so it stays ahead of a sender of up to 1 byte per 64 ns = 125 Mbit/s (**calc**). Above that, timestamps have to tell old from new. [[1]](#r1)
- **The attack on predictable numbers** was described by Morris in 1985 and became widely known about ten years later. The attacker sends a SYN with a trusted machine's address, never sees the SYN-ACK, and still sends a valid ACK by guessing the number. [[2]](#r2) [RC-18](#rc-18) shows it packet by packet.
- **Common mistake**: "it starts at 0". Wireshark and tcpdump show relative numbers by default. The real ones are in the hex dump.

<a id="pk-14"></a>
## `PK-14` Simultaneous Open
<!-- Packets & Numbers |  | How two SYNs that cross make one connection without a listener -->
Both teams press the button at the same moment and ask "Can you hear me?" In TCP, if both sides call `connect()` to each other at the same time, there's no server. The protocol allows it, and every implementation must support it. [[1]](#r1) The result is one connection, not two.

Each side sends a SYN and waits in SYN-SENT. Then a SYN without an ACK arrives. Each moves to SYN-RECEIVED and answers with a SYN-ACK that repeats its own sequence number. When the other's SYN-ACK arrives, it's ESTABLISHED. That's four packets instead of three.

- **It works today**: 300 of 300 pairs of sockets on loopback connected to each other without `listen()` (experiment 3 in [BY-22](#by-22)). Without a packet capture it isn't shown how many of the SYNs really crossed.
- **Where it's used**: two clients behind address translators can open a direct connection this way, if both know the other's outer address and port. That's [NAT Traversal](../../udp-quic/nat-traversal/README.md).
- **Where it surprises**: a client that loops on `connect()` to a local port from the ephemeral range, while the server is down, can be given that same port as its source. Linux then connects the socket to itself, and the real server can't bind its port any more. macOS refuses: a socket that connected to its own port got `EINVAL`. How ports are chosen is in [Sockets & Ports](../sockets-ports/README.md).

| Time | Side A | Side B | On the way |
|---:|---|---|---|
| 0 ms | SYN-SENT, first number 100 | SYN-SENT, first number 300 | two SYNs |
| 100 ms | SYN-RECEIVED | SYN-RECEIVED | two SYN-ACKs: seq 100, ack 301 and seq 300, ack 101 |
| 200 ms | ESTABLISHED | ESTABLISHED | nothing |

<a id="sf-15"></a>
## `SF-15` Half-Open Connections
<!-- SYN Floods | A million first packets, no second | What one forged SYN costs the server -->
Imagine a hundred voices that each ask South "Can you hear me?" and then fall silent. South keeps a line in its notebook for each, and the real team finds no line free. A SYN costs the sender nothing to remember. The server has to store the options, the numbers and a timer, because the third packet doesn't repeat them. Whoever sends SYNs with forged addresses makes the server remember people who don't exist.

| | Value | Origin |
|---|---:|---|
| Request socket, Linux 4.14 (`inet_request_sock`) | 256 bytes | [[20]](#r20) |
| Request socket, Linux 7.3 (`tcp_request_sock`) | 320 bytes | **calc**, counted from the headers in [`request_sock.c`](request_sock.c) [[16]](#r16) |
| Life of an entry if nobody answers | 63 s, 5 repeated SYN-ACKs | [[8]](#r8) |
| 1,000,000 SYN/s without a limit | 10⁶ × 63 × 320 B = 20.2 GB | **calc** |
| With a limit of 4,096 entries (`somaxconn` since Linux 5.4 [[8]](#r8), if the server asks for that many) | 1.25 MiB, full after 4.1 ms | **calc** |

- **So memory isn't what breaks.** The limit protects it. Without cookies, as in 1996, what breaks is the real client, whose SYN finds no place: 65 forged SYNs per second keep 4,096 places taken for 63 s each (4,096 / 63, **calc**). With cookies, the default today, that's only the rate at which they begin ([SF-16](#sf-16)). What gives way next is in [SF-17](#sf-17).
- **Linux shortens the life under pressure.** When the queue is more than half full of old entries, it gives them down to 2 retries instead of 5. [[11]](#r11) They die after 7 s, and the attacker needs 585 SYN/s (**calc**).
- **There's no SYN queue any more, only a count.** Since Linux 4.4 request sockets live in the same global hash table as finished connections, so the ACK finds its entry without locking the listener. The listener only counts them. [[15]](#r15)[[20]](#r20) The word stayed.

<a id="sf-16"></a>
## `SF-16` SYN Cookies
<!-- SYN Floods |  | How 32 bits of sequence number replace the server's memory -->
A notebook that nobody writes in can never be full. If memory is the target, keep none. The server puts what it must remember into the sequence number of its SYN-ACK and forgets the client. A real client sends the number back in its ACK, plus one. Bernstein proposed this on 16 September 1996, ten days after the attack on Panix began. [[17]](#r17)

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: SYN, seq = x
    Note over S: y = stamp of address,<br/>x, minute and secret
    S->>C: SYN-ACK, seq = y
    Note over S: forgets everything
    C->>S: ACK, ack = y + 1
    Note over S: stamps again.<br/>Equal? Open
```
*Figure 14: The client carries the server's note for it. A forged address never sees y, so it can't bring it back.*

```text
Bernstein, 1996:  server number - client number =
  | 5 bits: time, one step per 64 s | 3 bits: MSS table | 24 bits: secret hash of addresses, ports, time |

Linux:            server number = client number + H1(addresses, ports)
  + | 8 bits: minute counter | 24 bits: H2(addresses, ports, minute) + index in MSS table (0 to 3) |
    MSS table on IPv4: 536, 1300, 1440, 1460. The client's value is rounded down.

Linux, lowest 6 bits of the timestamp in the SYN-ACK:
  | 31 ... 6: clock | 5: ECN | 4: SACK | 3 2 1 0: window scale, 15 = none |
```

- **Checking**: subtract H1 and the client's number, read the minute, subtract H2. If 0 to 3 is left and the cookie is less than 2 minutes old, it's genuine, and what's left is the MSS. [[13]](#r13)
- **Example** (**calc**): the client offered scale 7 and SACK, so the bits are 0, 1, 0111 = `17` in hex. The clock `7b20f4a8` becomes `7b20f497`, 17 ms in the past, because the kernel never sends a time from the future. The client echoes it, and the server learns the options from its own packet.
- **Without timestamps the options are gone**: no window scale and no SACK. [[13]](#r13) The connection works, at no more than 2.62 Mbit/s on this path.
- **Odds of a guess**: 2 valid minutes × 4 table entries out of 2³² = 1 in 537 million. At a million forged ACKs per second, one succeeds about every 9 minutes (**calc**), and only while the SYN flood goes on too: Linux looks at cookies only if the listener overflowed in the last 2 minutes.
- **What's lost for good**: a SYN-ACK can't be sent again, because nobody remembers it. If the ACK is lost and the server should speak first, the client waits forever.
- **When Linux uses them**: `tcp_syncookies` = 1, the default, only when the count of half-open connections is over the limit. [[8]](#r8) They never help against a full accept queue: that SYN is dropped before a cookie is made. [[12]](#r12) So "Possible SYN flooding" in the log of a busy server can also mean that the backlog is too small.

**What to look at on a live server**, with the commands of Linux. The outputs are from servers of Cloudflare, 2018. [[20]](#r20)

```text
$ ss -plnt sport = :6443
State   Recv-Q  Send-Q  Local Address:Port  Peer Address:Port
LISTEN  0       1024    *:6443              *:*
$ ss -n state syn-recv sport = :80 | wc -l
119
```

| Look at | It says |
|---|---|
| `ss -lnt`, Recv-Q and Send-Q of a listening socket | finished connections that wait for `accept()`, and the backlog. Here 0 of 1,024 |
| `ss -n state syn-recv` | the half-open connections. Here about 119 on port 80 |
| `nstat -az TcpExtListenOverflows` | SYNs and last ACKs dropped because the accept queue was full |
| `TcpExtTCPReqQFullDoCookies`, `TcpExtSyncookiesSent` | SYNs answered with a cookie because the half-open list was full |
| `TcpExtSyncookiesRecv`, `TcpExtSyncookiesFailed` | ACKs that brought a genuine cookie back, and those that didn't. Many sent and few received means a flood |
| `TcpExtTCPReqQFullDrop` | SYNs that met a full list with cookies switched off [[12]](#r12) |
| kernel log: "Possible SYN flooding on port ... Sending cookies." | the list was full at least once. The message comes once per listening socket [[12]](#r12) |

[`build/cookie.py`](build/cookie.py) makes and checks such a number ([BY-21](#by-21)).

<a id="sf-17"></a>
## `SF-17` SYN Flood Capacity
<!-- SYN Floods |  | How many forged SYNs a server survives, and where to drop them -->
Cookies save memory, but each forged SYN still costs a trip through the network stack and an answer. Above a few million per second the CPU is the limit, and the question is how early you can throw a packet away.

A SYN with 20 bytes of options takes 98 byte times on Ethernet (14 + 60 + 4 + 8 + 12), so the server's 10 Gbit/s carry 12.76 million per second. Without options it's the shortest frame, 84 byte times, 14.88 million per second, or 1.488 million over the 1 Gbit/s of the reference path (**calc**).

![Bar chart of the packets that one CPU can drop per second: 0.608 million in INPUT, 1.69 in raw, 1.8 in tc, 10.1 in XDP](./figures/drop-rates.svg)
*Figure 15: The earlier a packet is dropped, the cheaper. In the driver one CPU drops 17 times as many as in the usual firewall rule. Measured by Cloudflare in 2018 [[21]](#r21), drawn from the table below.*

| Where it's dropped | Packets/s, one CPU [[21]](#r21) | CPUs for 14.88 million/s (**calc**) |
|---|---:|---:|
| Firewall rule after routing (`INPUT`) | 0.608 million | 24.5 |
| Firewall rule before routing (`raw`) | 1.688 million | 8.8 |
| Traffic control on ingress | 1.8 million | 8.3 |
| XDP, a program in the driver, before memory is allocated | 10.1 million | 1.5 |

Cloudflare measured this in 2018 with tiny UDP packets. The rules matched an address and a port. A rule for SYNs should cost about the same, but that isn't in the measurement.

- **The table in front of the listener fills first.** A firewall with connection tracking writes an entry for every SYN, cookies or not. Linux has room for 262,144 by default if the machine has 4 GiB or more, and a half-open entry stays 60 s when the server has answered. [[32]](#r32) So 262,144 / 60 = 4,369 SYN/s fill it, 2.9 Mbit/s of the shortest frames (**calc**).
- **What a full table does**: for each new SYN Linux throws out a half-open entry nearby and spares finished connections. [[31]](#r31) The victim is one from a few neighboring places, not the oldest, so an entry lives 262,144 / rate on average. At 1.3 million SYN/s that's 0.2 s, one round trip of this path (**calc**), and most real clients have lost their entry when their ACK arrives. By default the firewall takes such an ACK for the start of a new connection. [[32]](#r32) The client fails if `nf_conntrack_tcp_loose` is 0, or if the rules let only SYNs open something new. A `raw` rule works before connection tracking, and that's why it's in the table above. Such tables are explained in [Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md) and [Stateful Firewalls](../../../security/network-security/stateful-firewalls/README.md).
- **How far the listener itself goes**: a patch of April 2016 reports 3.2 instead of 2.4 million SYN/s for one listening socket on one test machine. [[23]](#r23) Half a year earlier, 320,000 SYN/s made another test machine send 1.4 million SYN-ACKs per second, because each SYN got up to 6. [[22]](#r22) With cookies it's one.
- **Which packets to drop**: a forged flood often has the same shape: same options, window, TTL. Cloudflare matches such fingerprints in the firewall and reports attacks of more than 200 million packets per second, where answering each with a cookie would only litter the internet. [[20]](#r20)
- **What a single server can't do**: free a full cable. Beyond its line rate the flood must be spread over many cities and dropped there, see [DoS & DDoS Protection](../../../security/web-defenses/dos-ddos-protection/README.md).

<a id="rc-18"></a>
## `RC-18` Predictable Sequence Numbers (Shimomura, 1994)
<!-- Real Cases | Three days on which it went wrong | How somebody spoke in another computer's name without hearing one answer -->
On 25 December 1994 somebody broke into the computers of the researcher Tsutomu Shimomura. The packets had been logged, and a month later Shimomura published them. [[33]](#r33) They show a handshake whose second packet the attacker never saw.

Three computers play in it. `x-terminal`, a workstation without a disk, is the victim. It kept a list of computers that may run commands on it without a password, the file `.rhosts`. `server` was trusted in this way. The attacker sat somewhere else and knew no password, so they made packets that said they came from `server`. The program that takes such commands is called `rsh`, remote shell.

**What people saw**: `x-terminal` suddenly trusted every computer in the world. The command that did it had come from the address of `server`, and `server` had never sent it.

![Three columns: server, attacker, x-terminal. The attacker floods the server, probes x-terminal 20 times, sends a SYN in the server's name, doesn't see the SYN-ACK, sends the computed ACK and then the command](./figures/spoof-1994.svg)
*Figure 16: The answer in step 4 goes to a computer that has been silenced. The attacker doesn't need it, because its number can be computed. Seconds after 14:18, from Shimomura's log [[33]](#r33).*

| Time (PST) | Step | What the log shows |
|---:|---:|---|
| 14:09:32 | | questions to the machines: who is logged in, who trusts whom |
| 14:18:22.5 | 1 | 30 SYNs from an unused address to `server`. It answers the first 8, then its queue is full. On this port it now stays silent, also when a surprising SYN-ACK comes in |
| 14:18:25.9 to 35.9 | 2 | answers to 20 SYNs from another machine to `x-terminal`. The attacker reads the first number of each, and cancels each attempt with an RST so that nothing stays open |
| 14:18:36.245 | 3, 4 | a forged SYN "from `server`" to `x-terminal`. The SYN-ACK goes to the real `server`, which is mute |
| 14:18:36.756 | 5 | a forged ACK with the number 2024384001. **It's right** |
| 14:18:37.3 to 38.3 | 6 | 32 bytes of data: `rsh x-terminal "echo + + >>/.rhosts"`. It adds a line to the list, and `+ +` means any user from any computer |

The last probe, as `tcpdump` printed it. `S` is SYN, `R` is RST, and the number before the colon is the first number:

```text
14:18:35.735077 apollo.it.luc.edu.981 > x-terminal.shell: S 1382727009:1382727009(0) win 4096
14:18:35.905684 x-terminal.shell > apollo.it.luc.edu.981: S 2024256000:2024256000(0) ack 1382727010 win 4096
14:18:35.983078 apollo.it.luc.edu.981 > x-terminal.shell: R 1382727010:1382727010(0) win 0
```

![Scatter graph of 20 first numbers against the number of the connection. They lie on a straight line, and the number that the attacker guessed is the 21st point on it](./figures/isn-1994.svg)
*Figure 17: Twenty first numbers of the same computer. Each is 128,000 above the last, so the 21st is no secret. Data from Shimomura's log [[33]](#r33), in [`isn_1994.py`](isn_1994.py).*

```text
$ python3 isn_1994.py
steps between answers: {128000}
gaps in time: 0.39 to 0.63 s, mean 0.52 s
half seconds of the 20 answers and the forged SYN: 52 to 72
one half-second tick + one connection: 128000
last answer + step + 1 = 2024384001 | sent by the attacker: 2024384001 | True
```

- **The cause is the number.** 19 steps of exactly 128,000, although the gaps between them vary from 0.39 to 0.63 s. The log doesn't say by which rule, and two fit. The simple one is 128,000 per connection. The other is in the source of 4.3BSD, the system many Unix versions of the time came from: 64,000 at each half-second tick, and 64,000 for each connection. [[39]](#r39) Every answer in the log, and the forged SYN after them, falls into the next half second, so each step would be 64,000 + 64,000 = 128,000 (**calc**). In that case the steady rhythm of the probes was part of the trick.
- **It was no news.** In 1989 Bellovin had described this kind of number in Berkeley systems, and this attack. [[34]](#r34)
- **The second cause is trust in an address.** `rsh` let in whoever came from the right address. The 32 bytes arrived as 2, 5 and 25. That fits its protocol, in which each field ends with a zero byte: `0` = 1 + 1 = 2. `root`, the user there = 4 + 1 = 5. `root`, the user here, and the command of 19 characters = 5 + 20 = 25 (**calc**).
- **What the flood was for**: a healthy `server` would have answered the surprising SYN-ACK with an RST, and the forged connection would have been gone. That's the reset of [HS-04](#hs-04) at work, and it had to be silenced first.
- **What was changed**: first numbers with a secret hash ([PK-13](#pk-13)), and logins that prove a key instead of an address. A single blind guess now hits 1 of 4.3 billion numbers.
- **On the mountain**: somebody imitates North's voice, can't hear South's answer, and still says "Yes, you said 700", because South always counts on by the same amount.

<a id="rc-19"></a>
## `RC-19` SYN Flood on Panix (1996)
<!-- Real Cases |  | How 48 kbit/s kept the mail of an internet provider away -->
In September 1996 the mail servers of Panix, an internet provider in New York, stopped taking mail. The attack that did it would have fitted through a telephone line.

**What people saw**: from Friday, 6 September, real connections to the mail ports found no place. The notice of Panix to its users reported on average 150 SYNs per second, 50 per host, from random addresses. Within days the attack reached the ports for news, web and login too. [[18]](#r18)[[19]](#r19)

**What happened inside**: each forged SYN took a place in the queue for half-open connections and kept it until a timer gave up. RFC 4987 gives 75 s as an example. [[6]](#r6)

![Two graphs. Left, the first 0.4 seconds: the forged SYNs cross the line at 8 places after 0.16 s, and from then on real mail servers are turned away. Right, 150 seconds: the demand rises to 3,750 at 75 s and stays there, below a line at 4,096](./figures/panix.svg)
*Figure 18: Left the moment it breaks, right what the flood asks for in the long run. The queue size and timer of Panix aren't public: 8 places are those of the server in Shimomura's log, 75 s is the example in RFC 4987. Computed by [`arithmetic.py`](arithmetic.py).*

- **By hand**: 8 places / 50 per second = 0.16 s until the queue is full. 50 per second × 75 s = 3,750 half-open connections per host in the long run (**calc**). Default queues held between half a dozen and several dozen. [[6]](#r6)
- **How little it took**: 150 packets of 40 bytes are 48 kbit/s (**calc**), less than one ISDN line of 64.
- **The cause** was a fixed small number of places, held for a fixed long time, for anybody who asks. No program had an error.
- **What was changed**: ten days after it began, Bernstein proposed SYN cookies. [[17]](#r17) RFC 4987 lists larger queues and shorter timers as the other remedies. [[6]](#r6) Linux now switches cookies on by itself when the queue is full. The same 50 SYNs per second would fill 50 × 63 = 3,150 of 4,096 places today (**calc**), and nobody would notice.
- **On the mountain**: voices that never answer fill South's notebook, and the real team finds no free line.

<a id="rc-20"></a>
## `RC-20` Lost SYNs in Kubernetes (XING, 2017)
<!-- Real Cases |  | Why requests took exactly one or three seconds longer -->
In autumn 2017 XING, a German career network, moved its applications to Kubernetes, a system that runs programs in containers on shared machines. About once a second, one request to their first large application was slow. Not by a random amount, but by exactly 1 or 3 seconds. [[35]](#r35)

**What people saw**: 1 and 3 s are the first two steps of the older line in Figure 10. Somebody was losing SYNs, and only SYNs. A capture at three points of one host showed the first SYN leaving the container at 13:42:23.828 and never reaching the outer network interface. The second one left at 24.826, after 0.998 s, and got through. [[35]](#r35)

**What happened inside**: containers have private addresses. On the way out the host replaces them with its own and picks a source port, as a home router does ([Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md)). Picking the port and writing it into the table are two separate steps. If two containers connect to the same destination at the same moment, both searches can start at the same port. In XING's test most conflicts came from connections that began within 2 microseconds of each other. [[35]](#r35)

```mermaid
sequenceDiagram
    participant A as SYN of container A
    participant T as Host's address table
    participant B as SYN of container B
    A->>T: is port 10011 free?
    T->>A: yes
    B->>T: is port 10011 free?
    T->>B: yes
    A->>T: write 10011
    Note over A: sent
    B->>T: write 10011
    Note over T: already there:<br/>insert_failed + 1
    Note over B: dropped silently
```
*Figure 19: Both SYNs ask before either writes. The second is thrown away, and its container waits for its timer. The port number is an example.*

- **The cause** showed in one counter: `insert_failed` in `conntrack -S` rose by one for each request that took 1 s, and by two for each that took 3 s. It happened so often because most containers called the same few servers, so that only the port could tell their connections apart.
- **What was changed**: the host now starts its search for a free port at a random place (the flag `NF_NAT_RANGE_PROTO_RANDOM_FULLY`). The tool `iptables` couldn't set that flag, so they patched it, and Flannel, the program that writes the rules. In a test with 10 to 80 threads 2 to 4 % of the insertions had failed, then none. In production the errors fell from one every few seconds per machine to one every few hours in all clusters. [[35]](#r35)
- **Where it holds**: Kubernetes 1.8, Docker 17.06 and Flannel 1.9.0 on Ubuntu Xenial. Whether a kernel of today still has the race isn't in the source.
- **The lesson**: a delay of exactly 1 s is a lost SYN until proven otherwise. Look for who drops it on your own machine before you blame the network. On the mountain: the station lost the sentence, not the fog.

Each of these cases is a few lines of logic. You can build that logic, and break it, on your own computer.

# Build your own
A handshake in Python over [UDP](../../udp-quic/udp/README.md). UDP is TCP's plain sister: `sendto` puts one packet on the way, `recvfrom` takes one that has arrived, and nobody numbers, confirms or repeats anything. So everything that TCP does for you, you do yourself here. Afterwards you look at the real handshake of your operating system.

<a id="by-21"></a>
## `BY-21` Handshake over UDP
<!-- Build Your Own | Five steps on your computer | How to build two messages, break them, and repair them with a third -->
You play both teams: one program opens two sockets on your own computer. Each has its own port, and a packet sent to the port of one can be read from it, as if it had come from far away. Everything needs only Python 3.9 or later. The three programs are in the folder [`build`](build) next to this page, 177 lines in all, and the text shows them whole. The random numbers have a fixed seed, so you get the same ones as here.

**Step 1: two messages.** The client says HELLO with its number, the server says YES with its own number and the client's plus one. This is all of [`build/hello2.py`](build/hello2.py). Its last block is step 2:

```python
# Steps 1 and 2: a connection with two messages, and how an old message breaks it.
# Run: python3 hello2.py
import random
import socket

random.seed(1994)                     # the same numbers as on the page
client, server = (socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(2))
for sock in (client, server):
    sock.bind(("127.0.0.1", 0))
    sock.settimeout(1)
opened = []                           # what the server believes


def server_reads_one():
    text, sender = server.recvfrom(100)
    word, number = text.decode().split()
    mine = random.randrange(10_000)
    opened.append(int(number))        # two messages: open at once
    server.sendto(f"YES {mine} {int(number) + 1}".encode(), sender)
    print(f"  server  got {word} {number}, says YES {mine} {int(number) + 1}: OPEN")


print("Step 1: two messages")
mine = random.randrange(10_000)
client.sendto(f"HELLO {mine}".encode(), server.getsockname())
print(f"  client  says HELLO {mine}")
server_reads_one()
print(f"  client  got {client.recv(100).decode()}: OPEN")

print("Step 2: an old HELLO comes out of the network")
client.sendto(b"HELLO 90", server.getsockname())     # the client didn't mean to send this
server_reads_one()
print(f"  client  got {client.recv(100).decode()}: not from now, and no word to say so")
print(f"  server believes in {len(opened)} connections: {opened}. The client has 1.")
```

**Step 2: break it.** The program sends `HELLO 90`, as if the network had held it back for a few minutes.

```text
$ python3 build/hello2.py
Step 1: two messages
  client  says HELLO 7872
  server  got HELLO 7872, says YES 7361 7873: OPEN
  client  got YES 7361 7873: OPEN
Step 2: an old HELLO comes out of the network
  server  got HELLO 90, says YES 4830 91: OPEN
  client  got YES 4830 91: not from now, and no word to say so
  server believes in 2 connections: [7872, 90]. The client has 1.
```

The client knows that something is wrong, but these two messages have no word for it. You could add one. It would still come after the server has opened and told its program, as on the left of Figure 7.

**Step 3: three messages.** In [`build/hello3.py`](build/hello3.py) the messages have their real names, and each side has a state. The server is open only when its own number comes back. A client that gets an answer to something it didn't say sends RST.

The program begins with what both sides share. `say` and `tick` are the subject of step 4, for now read it as "send this". In the file the parts stand in this order: this one, the two functions of step 4, the two sides, the rest.

```python
# Steps 3 and 4: three messages, then a line that loses some of them.
# Run: python3 hello3.py
import random
import select
import socket
import time

random.seed(1994)
WAIT = 0.2                            # seconds before the first repetition, then doubled


class Side:
    def __init__(self, name, lose=()):
        self.name, self.lose = name, set(lose)      # lose: which of my messages vanish
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind(("127.0.0.1", 0))
        self.state, self.sent, self.timer = "CLOSED", 0, None

    def log(self, text):
        print(f"  {time.monotonic() - start:4.2f} s  {self.name}  {text:<34} {self.state}")
```

Then the two sides. Look at `Server.read`: the word ESTABLISHED stands only in the branch where its own number has come back.

```python
class Client(Side):
    def connect(self, to):
        self.number, self.state = random.randrange(10_000), "SYN-SENT"
        self.say(f"SYN {self.number}", to, WAIT)

    def read(self, text, sender):
        word, number, ack = text.split()
        if int(ack) != self.number + 1:             # an answer to something I didn't say
            return self.say(f"RST {ack}", sender)
        self.state, self.timer = "ESTABLISHED", None
        self.say(f"ACK {int(number) + 1}", sender)


class Server(Side):
    asked = None                                    # who said SYN, and with which number

    def draw(self):
        return random.randrange(10_000)

    def read(self, text, sender):
        word, number = text.split()
        if word == "SYN" and self.state != "ESTABLISHED":
            if self.asked != (sender, number):      # a repeated SYN gets the same number again
                self.asked, self.number = (sender, number), self.draw()
            self.state = "SYN-RECEIVED"
            self.say(f"SYN-ACK {self.number} {int(number) + 1}", sender, WAIT)
        elif word == "ACK" and int(number) == self.number + 1:
            self.state, self.timer = "ESTABLISHED", None
            self.log(f"got {text}")
        elif word == "RST":
            self.state, self.timer, self.asked = "LISTEN", None, None
            self.log(f"got {text}, forgets it")
```

The rest delivers the packets and calls the four runs:

```python
def run(title, client, server, old=None, seconds=1.0):
    global start
    print(title)
    start, server.state = time.monotonic(), "LISTEN"
    there = server.sock.getsockname()
    if old:
        print(f"  0.00 s  network delivers an old {old}")
        client.sock.sendto(old.encode(), there)     # a copy that was late
    else:
        client.connect(there)
    while time.monotonic() - start < seconds:
        for sock in select.select([client.sock, server.sock], [], [], 0.01)[0]:
            text, sender = sock.recvfrom(100)
            (client if sock is client.sock else server).read(text.decode(), sender)
        client.tick()
        server.tick()
    print(f"  end: client {client.state}, server {server.state}")


if __name__ == "__main__":
    run("Step 3a: three messages", Client("client"), Server("server"), seconds=0.1)
    late = Client("client")
    late.number = 4711                              # what it really said last
    run("Step 3b: the old SYN 90 again", late, Server("server"), old="SYN 90", seconds=0.1)
    run("Step 4a: the first two SYNs are lost", Client("client", lose=[1, 2]), Server("server"))
    run("Step 4b: the ACK is lost", Client("client", lose=[2]), Server("server"))
```

```text
$ python3 build/hello3.py
Step 3a: three messages
  0.00 s  client  says SYN 7872                      SYN-SENT
  0.00 s  server  says SYN-ACK 7361 7873             SYN-RECEIVED
  0.00 s  client  says ACK 7362                      ESTABLISHED
  0.00 s  server  got ACK 7362                       ESTABLISHED
  end: client ESTABLISHED, server ESTABLISHED
Step 3b: the old SYN 90 again
  0.00 s  network delivers an old SYN 90
  0.00 s  server  says SYN-ACK 4830 91               SYN-RECEIVED
  0.00 s  client  says RST 91                        CLOSED
  0.00 s  server  got RST 91, forgets it             LISTEN
  end: client CLOSED, server LISTEN
```

**Step 4: a line that loses messages.** `Client(lose=[1, 2])` throws away the client's first two messages. What helps is a timer. `say` counts the messages, throws away the ones listed in `lose`, and notes when to send again. `tick` runs a hundred times per second and looks at that note:

```python
    def say(self, text, to, wait=None):
        """Send. With `wait`, send again later unless an answer stops the timer."""
        self.sent += 1
        lost = self.sent in self.lose
        self.log(f"says {text}" + (" (lost)" if lost else ""))
        if not lost:
            self.sock.sendto(text.encode(), to)
        if wait:
            self.timer = (time.monotonic() + wait, text, to, wait * 2)     # next time twice as long

    def tick(self):
        if self.timer and time.monotonic() >= self.timer[0]:
            self.say(*self.timer[1:])
```

```text
Step 4a: the first two SYNs are lost
  0.00 s  client  says SYN 6970 (lost)               SYN-SENT
  0.21 s  client  says SYN 6970 (lost)               SYN-SENT
  0.61 s  client  says SYN 6970                      SYN-SENT
  0.61 s  server  says SYN-ACK 6112 6971             SYN-RECEIVED
  0.61 s  client  says ACK 6113                      ESTABLISHED
  0.61 s  server  got ACK 6113                       ESTABLISHED
  end: client ESTABLISHED, server ESTABLISHED
Step 4b: the ACK is lost
  0.00 s  client  says SYN 9829                      SYN-SENT
  0.00 s  server  says SYN-ACK 2573 9830             SYN-RECEIVED
  0.00 s  client  says ACK 2574 (lost)               ESTABLISHED
  0.21 s  server  says SYN-ACK 2573 9830             SYN-RECEIVED
  0.21 s  client  says ACK 2574                      ESTABLISHED
  0.21 s  server  got ACK 2574                       ESTABLISHED
  end: client ESTABLISHED, server ESTABLISHED
```

In 4a the waits are 0.2 and 0.4 s, so the third SYN leaves at 0.6 s, or up to two hundredths later, because `tick` looks only a hundred times per second. With TCP's first wait of 1 s that was the old Linux: 1 and 3 s. In 4b the client is connected from the start and the server isn't, until its own timer helps. (Printed on an Apple M1 Max. Your times may differ by a few hundredths.)

**Step 5: a server without memory.** [`build/cookie.py`](build/cookie.py) doesn't draw its number, it computes it from the address, the client's number, the minute and a secret. `hmac` turns text and secret into a number that nobody can compute without the secret. When the ACK comes back, the server computes it again and compares. Next to it stands a server that writes every SYN down, and both get the same flood.

```python
# Step 5: a server that writes every SYN down, and one that remembers nothing.
# Run: python3 cookie.py
import hashlib
import hmac
import random
import tracemalloc

SECRET = b"only the server knows this"      # os.urandom(16) in real life


def stamp(address, client_number, minute):
    """The server's first number: not random, but computed from what it would have to remember."""
    text = f"{address} {client_number} {minute}".encode()
    return int.from_bytes(hmac.new(SECRET, text, hashlib.sha256).digest()[:4], "big")


def genuine(address, client_number, ack, minute):
    return any(ack == (stamp(address, client_number, m) + 1) % 2**32 for m in (minute, minute - 1))


class Notebook:                             # what a server without cookies does
    def __init__(self):
        self.half_open = {}

    def syn(self, address, client_number):
        self.half_open[address, client_number] = random.randrange(2**32)
        return self.half_open[address, client_number]


class Cookies(Notebook):                    # has the same notebook, and never writes in it
    def syn(self, address, client_number):
        return stamp(address, client_number, minute=7)


for server in (Notebook(), Cookies()):      # a flood from addresses that never answer
    tracemalloc.start()
    for i in range(100_000):
        server.syn(f"203.0.113.{i % 256}:{i}", i)
    grown = tracemalloc.get_traced_memory()[0] / 1e6
    tracemalloc.stop()
    print(f"{type(server).__name__:<9} 100,000 forged SYNs, {len(server.half_open):>7,} entries, {grown:4.1f} MB more memory")
number = stamp("192.0.2.10:51000", 4711, minute=7)
print("real client gets number", number)
for what, args in (("its ACK, one minute later", ("192.0.2.10:51000", 4711, number + 1, 8)),
                   ("the same ACK from another address", ("203.0.113.9:51000", 4711, number + 1, 8)),
                   ("the same ACK after three minutes", ("192.0.2.10:51000", 4711, number + 1, 10))):
    print(f"  {what:<34}", "OPEN" if genuine(*args) else "refused")
```

```text
$ python3 build/cookie.py
Notebook  100,000 forged SYNs, 100,000 entries, 23.6 MB more memory
Cookies   100,000 forged SYNs,       0 entries,  0.0 MB more memory
real client gets number 2493366101
  its ACK, one minute later          OPEN
  the same ACK from another address  refused
  the same ACK after three minutes   refused
```

The first server holds 100,000 notes about people who don't exist, about 236 bytes each in Python. The second holds none and still recognizes the real client. (The megabytes depend on the version of Python.)

What your handshake doesn't have: checksums, options, more than one connection per server, and a number space that wraps around.

<a id="by-22"></a>
## `BY-22` Loopback Experiments & Exercises
<!-- Build Your Own |  | How the real handshake of your computer behaves, and what to try next -->
Now the real one. A lost SYN is easy to make: a server with a backlog of 1 that doesn't call `accept()`. [`loopback.py`](loopback.py) runs only on macOS and takes about 80 seconds, nearly all of them for experiment 4. This is a part of its output on an Apple M1 Max with macOS 27.3.

```text
$ python3 loopback.py
1. A thousand connects, then one to a closed port
    median 53 us, 99th percentile 148 us, slowest 3529 us
    the last one agreed on: timestamps, SACK, window scale 6 and 6, 16332 bytes per segment
    closed port: ECONNREFUSED after 85 us
2. Backlog of 1, already full. The server accepts after 2.5 s
     [...]    five earlier SYNs
     1.058 s  next SYN in 960 ms
     2.021 s  next SYN in 1920 ms
     2.500 s  accept() frees a place
     3.940 s  connected
```

- **A real handshake carries the options of [PK-12](#pk-12)**: the same three as our Linux client, with other values. The window scale is 6 instead of 7, and a segment holds 16,332 bytes instead of 1,448, because loopback has no cable that limits a packet to 1,500.
- **A free place isn't noticed at once.** `accept()` freed a place in the accept queue at 2.500 s. The client learned it at 3.940 s, when its next SYN was due. For 1.4 s both sides were ready and nothing happened.
- **The first waits are shorter on loopback** than the 1 s toward an unknown address, so the first five lines are left out. Toward an address that never answered (experiment 4) macOS started with 1,000 ms, stayed there for 5 s, then doubled, and gave up with `ETIMEDOUT` after 75.0 s.
- **Two sockets that connect to each other** (experiment 3) succeeded in all 300 of 300 pairs.

**See your own three packets.** You need the administrator's password for this, on macOS or Linux (there the interface is called `lo`). It wasn't run for this page, so there's no output to compare with. Start each line in its own window. `--bind 127.0.0.1` matters: without it, everybody in your network can read the folder you're in.

```bash
python3 -m http.server 8080 --bind 127.0.0.1
sudo tcpdump -i lo0 -nn -S -X 'tcp port 8080'
curl http://127.0.0.1:8080/
```

Find the first three packets. `Flags [S]`, `[S.]` and `[.]` are SYN, SYN-ACK and ACK, and `-S` prints the real first numbers. Compare the hex with the table in [PK-11](#pk-11): ports, first number, flags, window, options. The ACK number of the second packet must be the first number plus one.

The page's other programs: [`packets.py`](packets.py) builds the packets of [PK-11](#pk-11), [`arithmetic.py`](arithmetic.py) computes the timers, clocks and floods, [`isn_1994.py`](isn_1994.py) the case of 1994, [`request_sock.c`](request_sock.c) counts the bytes of a half-open entry.

**Exercises**

1. *Easy.* A server is 3,000 km away. How long does a new connection with TLS 1.3 take to the first byte, with the detours of the reference path?
2. *Easy.* A log shows requests of 0.21 s, 0.20 s, 1.21 s and 2.20 s. What happened to the last two, and is the client's system old or new?
3. *Medium.* In `hello3.py`, lose the server's first message instead: `Server("server", lose=[1])`. Say first who will repeat what, then run it.
4. *Hard.* In `hello3.py`, let the server's `draw` return a counter that all connections share and that grows by 128 each time. How does an attacker who never sees the SYN-ACK open a connection?

<details><summary>Answers</summary>

1. 3,000 / 9,800 × 200 = 61.2 ms per round trip, three of them: 184 ms.
2. The first of them lost one SYN, the second lost two. The second repetition came 1 s after the first, so the waits don't double yet: Linux 6.5 or later, or macOS. An older Linux would show 3.2 s.
3. Both timers run out after 0.2 s. The client repeats its SYN and the server its SYN-ACK, with the same number, because `asked` remembers whose SYN it was. The client gets the SYN-ACK twice and confirms it twice, which does no harm. The lines come from [`build/answers.py`](build/answers.py):

```text
Exercise 3: the server's first message is lost
  0.00 s  client  says SYN 7872                      SYN-SENT
  0.00 s  server  says SYN-ACK 7361 7873 (lost)      SYN-RECEIVED
  0.20 s  client  says SYN 7872                      SYN-SENT
  0.20 s  server  says SYN-ACK 7361 7873             SYN-RECEIVED
  0.20 s  client  says ACK 7362                      ESTABLISHED
  0.20 s  server  says SYN-ACK 7361 7873             SYN-RECEIVED
  0.20 s  client  says ACK 7362                      ESTABLISHED
  0.20 s  server  got ACK 7362                       ESTABLISHED
  0.20 s  server  got ACK 7362                       ESTABLISHED
  end: client ESTABLISHED, server ESTABLISHED
```

4. Send a SYN of your own, read the number n from the answer, and cancel with an RST, as in [RC-18](#rc-18). Now the server listens again. Send `SYN 5` from another socket, in somebody else's name. The answer goes there and you never read it, but it must contain n + 128. So you send `ACK` with n + 129, and the server is open. Here n is 1128. This is the second half of [`build/answers.py`](build/answers.py):

```python
class Counting(hello3.Server):
    last = 1000                              # shared by all connections, as in x-terminal

    def draw(self):
        Counting.last += 128
        return Counting.last


def send(sock, text):
    print(f"        {'attacker' if sock is attacker else 'forged  '} says {text}")
    sock.sendto(text.encode(), server.sock.getsockname())
    server.read(*(lambda text, sender: (text.decode(), sender))(*server.sock.recvfrom(100)))


print("Exercise 4: a blind handshake against a counter")
hello3.start, server = time.monotonic(), Counting("server")
server.state = "LISTEN"
attacker, forged = (socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(2))
send(attacker, "SYN 1")
n = int(attacker.recv(100).split()[1])       # the only answer that the attacker reads
send(attacker, "RST 2")                      # cancelled, so the server listens again
send(forged, "SYN 5")                        # the answer goes to `forged`, nobody reads it
send(forged, f"ACK {n + 128 + 1}")
print("  the server is", server.state)
```

```text
Exercise 4: a blind handshake against a counter
        attacker says SYN 1
  0.00 s  server  says SYN-ACK 1128 2                SYN-RECEIVED
        attacker says RST 2
  0.00 s  server  got RST 2, forgets it              LISTEN
        forged   says SYN 5
  0.00 s  server  says SYN-ACK 1256 6                SYN-RECEIVED
        forged   says ACK 1257
  0.00 s  server  got ACK 1257                       ESTABLISHED
  the server is ESTABLISHED
```

</details>

# Reference
Look it up.

<a id="rf-23"></a>
## `RF-23` Common Misconceptions
<!-- Reference | Look it up | What people get wrong, and why -->
| People say | What's true |
|---|---|
| "The third packet confirms that both sides know everything" | the client doesn't know whether its ACK arrived. The first data repeats it ([HS-04](#hs-04)) |
| "A connection is a line through the network" | it's a note in two computers. Each packet finds its own way ([ID-02](#id-02)) |
| "Sequence numbers start at 0" | tools subtract the first number. The real one is a clock plus a secret hash ([PK-13](#pk-13)) |
| "If I can connect, the service works" | the operating system answers, also for a program that hangs ([HS-05](#hs-05)) |
| "A timeout means the network is bad" | a full accept queue looks the same, also after `connect()` succeeded. Compare `ListenOverflows` ([CT-07](#ct-07)) |
| "SYN cookies protect from every flood" | they save memory. The CPU, the firewall's table and the cable can still fill up ([SF-17](#sf-17)) |
| "The handshake checks who the client is" | it checks only that somebody receives packets at that address ([HS-04](#hs-04)) |

<a id="rf-24"></a>
## `RF-24` Formulas & Glossary
<!-- Reference |  | The sums and the words of this page in one line each -->
| Formula | Example |
|---|---|
| first byte = round trips × round trip time | 3 × 200 ms = 600 ms |
| half-open connections = SYNs per second × life of an entry | flood: 50 × 75 = 3,750. Honest clients live one round trip: 1,000 × 0.2 = 200 |
| rate that keeps a queue full = places / life | 4,096 / 63 = 65 per second |
| largest rate without window scale = 65,535 bytes / round trip | 65,535 × 8 / 0.2 = 2.62 Mbit/s |

| Term | Meaning |
|---|---|
| Backlog | the limit a server passes to `listen()`, cut to `somaxconn` |
| ISN | initial sequence number, the first number of one direction |
| MSL | maximum segment lifetime, how long an old packet may live. Taken as 2 minutes |
| MSS | maximum segment size, the most data in one packet that a side can receive |
| Request socket | the small record that Linux keeps for a half-open connection |
| RST | reset, "this connection doesn't exist" |
| RTO | retransmission timeout, the wait before a packet is sent again |
| SACK | selective acknowledgment, tells the sender which later packets arrived |
| SYN | flag that says "this is my first sequence number" |

<a id="rf-25"></a>
## `RF-25` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | W. Eddy (ed.), RFC 9293, "Transmission Control Protocol", 2022 [link](https://www.rfc-editor.org/rfc/rfc9293.txt) | `read` |
| <a id="r2"></a>2 | F. Gont, S. Bellovin, RFC 6528, "Defending against Sequence Number Attacks", 2012 [link](https://www.rfc-editor.org/rfc/rfc6528.txt) | `read` |
| <a id="r3"></a>3 | D. Borman et al., RFC 7323, "TCP Extensions for High Performance", 2014 [link](https://www.rfc-editor.org/rfc/rfc7323.txt) | `read` |
| <a id="r4"></a>4 | M. Mathis et al., RFC 2018, "TCP Selective Acknowledgment Options", 1996 [link](https://www.rfc-editor.org/rfc/rfc2018.txt) | `read` |
| <a id="r5"></a>5 | V. Paxson et al., RFC 6298, "Computing TCP's Retransmission Timer", 2011 [link](https://www.rfc-editor.org/rfc/rfc6298.txt) | `read` |
| <a id="r6"></a>6 | W. Eddy, RFC 4987, "TCP SYN Flooding Attacks and Common Mitigations", 2007 [link](https://www.rfc-editor.org/rfc/rfc4987.txt) | `read` |
| <a id="r7"></a>7 | Y. Cheng et al., RFC 7413, "TCP Fast Open", 2014 [link](https://www.rfc-editor.org/rfc/rfc7413.txt) | `read` `exp` |
| <a id="r8"></a>8 | Linux 7.3 documentation, `ip-sysctl.rst` [link](https://raw.githubusercontent.com/torvalds/linux/v7.3/Documentation/networking/ip-sysctl.rst) | `read` |
| <a id="r9"></a>9 | D. Morley, commit ccce324dabfe, "tcp: make the first N SYN RTO backoffs linear", May 2023 [link](https://github.com/torvalds/linux/commit/ccce324dabfe2.patch) | `read` |
| <a id="r10"></a>10 | Kernel Newbies, "Linux 6.5", 2023 [link](https://kernelnewbies.org/Linux_6.5) | `read` |
| <a id="r11"></a>11 | Linux, `net/ipv4/inet_connection_sock.c`, timer of the request sockets [link](https://raw.githubusercontent.com/torvalds/linux/v7.3/net/ipv4/inet_connection_sock.c) | `read` |
| <a id="r12"></a>12 | Linux, `net/ipv4/tcp_input.c`, `tcp_conn_request` and `tcp_init_transfer` [link](https://raw.githubusercontent.com/torvalds/linux/v7.3/net/ipv4/tcp_input.c) | `read` |
| <a id="r13"></a>13 | Linux, `net/ipv4/syncookies.c` [link](https://raw.githubusercontent.com/torvalds/linux/v7.3/net/ipv4/syncookies.c) | `read` |
| <a id="r14"></a>14 | Linux, `net/core/secure_seq.c` [link](https://raw.githubusercontent.com/torvalds/linux/v7.3/net/core/secure_seq.c) | `read` |
| <a id="r15"></a>15 | E. Dumazet, commit 079096f103fa, "tcp/dccp: install syn_recv requests into ehash table", October 2015 [link](https://github.com/torvalds/linux/commit/079096f103faca2dd87342cca6f23d4b34da8871.patch) | `read` |
| <a id="r16"></a>16 | Linux, `include/linux/tcp.h`, with `request_sock.h`, `inet_sock.h` and `sock.h` in `include/net` [link](https://raw.githubusercontent.com/torvalds/linux/v7.3/include/linux/tcp.h) | `read` |
| <a id="r17"></a>17 | D. J. Bernstein, "SYN cookies", 1996 and later [link](https://cr.yp.to/syncookies.html) | `read` |
| <a id="r18"></a>18 | D. Frissell, "Re: PANIX.COM down: denial of service attack", Cypherpunks list, 12 September 1996, quotes the notice of Panix [link](https://diswww.mit.edu/menelaus/cpunks/65294) | `read` |
| <a id="r19"></a>19 | A. Rosen (owner of Panix), "Understanding and Defending Against SYN Attacks", abstract, DIMACS workshop [link](https://archive.dimacs.rutgers.edu/Workshops/Threats/Rosen.html) | `read` |
| <a id="r20"></a>20 | M. Majkowski, "SYN packet handling in the wild", Cloudflare, 2018 [link](https://blog.cloudflare.com/syn-packet-handling-in-the-wild/) | `read` |
| <a id="r21"></a>21 | M. Majkowski, "How to drop 10 million packets per second", Cloudflare, 2018 [link](https://blog.cloudflare.com/how-to-drop-10-million-packets/) | `read` |
| <a id="r22"></a>22 | E. Dumazet, commit ca6fb0651883, attaches SYN-ACKs to request sockets, October 2015 [link](https://github.com/torvalds/linux/commit/ca6fb06518836ef9b65dc0aac02ff97704d52a05.patch) | `read` |
| <a id="r23"></a>23 | E. Dumazet, commit 3b24d854cb35, "tcp/dccp: do not touch listener sk_refcnt under synflood", April 2016 [link](https://github.com/torvalds/linux/commit/3b24d854cb35383c30642116e5992fd619bdc9bc.patch) | `read` |
| <a id="r24"></a>24 | B. Trammell, I. Learmonth, M. Kühlewind, G. Fairhurst, "Tracking transport-layer evolution with PATHspider", *Applied Networking Research Workshop*, 2017 [link](https://www.irtf.org/anrw/2017/anrw17-final16.pdf) | `read` |
| <a id="r25"></a>25 | C. Paasch (Apple), "Network support for TCP Fast Open", NANOG 67, 2016 [link](https://archive.nanog.org/sites/default/files/Paasch_Network_Support.pdf) | `read` |
| <a id="r26"></a>26 | E. Sy et al., "Enhanced Performance and Privacy for TLS over TCP Fast Open", 2019 [link](https://arxiv.org/pdf/1905.03518) | `read` |
| <a id="r27"></a>27 | Mozilla, bug 1689604, "Remove TCP FastOpen" [link](https://bugzilla.mozilla.org/show_bug.cgi?id=1689604) | `read` |
| <a id="r28"></a>28 | Apple, XNU, `bsd/netinet/tcp_timer.c`, `tcp_syn_backoff` [link](https://raw.githubusercontent.com/apple-oss-distributions/xnu/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/bsd/netinet/tcp_timer.c) | `read` |
| <a id="r29"></a>29 | Linux, `net/ipv4/proc.c`, names of the counters [link](https://raw.githubusercontent.com/torvalds/linux/v7.3/net/ipv4/proc.c) | `read` |
| <a id="r30"></a>30 | Linux, `net/ipv4/tcp_minisocks.c`, `tcp_check_req` [link](https://raw.githubusercontent.com/torvalds/linux/v7.3/net/ipv4/tcp_minisocks.c) | `read` |
| <a id="r31"></a>31 | Linux 6.18, `net/netfilter/nf_conntrack_core.c`, `early_drop` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/nf_conntrack_core.c) | `read` |
| <a id="r32"></a>32 | Linux 6.18, `Documentation/networking/nf_conntrack-sysctl.rst`: size of the table and timeouts [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/nf_conntrack-sysctl.rst) | `read` |
| <a id="r33"></a>33 | T. Shimomura, "Technical details of the attack described by Markoff in NYT", comp.security.misc, 25 January 1995, with packet logs [link](https://aeb.win.tue.nl/linux/hh/shimomura-25jan95.txt) | `read` |
| <a id="r34"></a>34 | S. M. Bellovin, "Security Problems in the TCP/IP Protocol Suite", 1989 [link](https://www.cs.columbia.edu/~smb/papers/ipext.pdf) | `read` |
| <a id="r35"></a>35 | M. Lagresle (XING), "A reason for unexplained connection timeouts on Kubernetes/Docker", 22 February 2018 [link](https://maximelagresle.medium.com/a-reason-for-unexplained-connection-timeouts-on-kubernetes-docker-abd041cf7e02) | `read` |
| <a id="r36"></a>36 | Linux manual page tcp(7) [link](https://man7.org/linux/man-pages/man7/tcp.7.html) | `read` |
| <a id="r37"></a>37 | Linux manual page connect(2) [link](https://man7.org/linux/man-pages/man2/connect.2.html) | `read` |
| <a id="r38"></a>38 | D. Schinazi, T. Pauly, RFC 8305, "Happy Eyeballs Version 2", 2017 [link](https://www.rfc-editor.org/rfc/rfc8305.txt) | `read` |
| <a id="r39"></a>39 | 4.3BSD-Tahoe, 1988, `netinet/tcp_seq.h` (`TCP_ISSINCR`), with `tcp_timer.c`, `tcp_input.c` and `h/protosw.h`, in the Unix history repository of D. Spinellis [link](https://raw.githubusercontent.com/dspinellis/unix-history-repo/BSD-4_3_Tahoe/usr/src/sys/netinet/tcp_seq.h) | `read` |
| <a id="r40"></a>40 | Linux, `net/ipv4/tcp_timer.c`, `tcp_write_timeout` [link](https://raw.githubusercontent.com/torvalds/linux/v7.3/net/ipv4/tcp_timer.c) | `read` |
