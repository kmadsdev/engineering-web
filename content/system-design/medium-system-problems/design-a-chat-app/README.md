<!-- AD-07.94 | base | L -->
# Design a Chat App (WhatsApp)
`AD-07.94` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

A chat service moves short texts between phones that disappear without saying goodbye. This page starts at one TCP socket whose phone drove into a tunnel and ends at 150 gateways that hold 100 million people and keep almost nothing. After it you can size such a service, write its frames and tables, and say for each crash why no message is lost and none appears twice.

**Needs**: [WebSockets](../../../apis-backend/push-streaming-styles/websockets/README.md), [Message Ordering](../../../distributed-systems/delivery-guarantees/message-ordering/README.md). **Leads to**: [Presence & Typing Indicators](../../../internet-platforms/social-platforms/presence-typing-indicators/README.md), [At-Least-Once Delivery](../../../distributed-systems/delivery-guarantees/at-least-once-delivery/README.md), [Consumer Groups](../../../distributed-systems/messaging-models/consumer-groups/README.md), [NAT Traversal (STUN, TURN, ICE)](../../../networking/udp-quic/nat-traversal/README.md), [Event-Driven Servers (the C10k Problem)](../../../networking/high-performance-servers/event-driven-servers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Requirements -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Requirements</h3>
    <h8>Promises</h8></td>
    <td><code>RQ-01</code></td><td><a href="#rq-01">Requirements</a></td><td>What the service promises, in numbers, and what it refuses to do</td></tr>
    <!-- Load Estimates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Estimates</h3>
    <h8>How much</h8></td>
    <td><code>LE-02</code></td><td><a href="#le-02">Message Rate</a></td><td>20 B messages per day, and how high the peak really is</td></tr>
    <tr><td><code>LE-03</code></td><td><a href="#le-03">Connection Memory</a></td><td>What one open connection costs, and how many servers that means</td></tr>
    <tr><td><code>LE-04</code></td><td><a href="#le-04">Transient Message Storage</a></td><td>What is stored when messages leave after delivery</td></tr>
    <!-- Data Model & Protocol -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Data Model & Protocol</h3>
    <h8>Shape of the system</h8></td>
    <td><code>DM-05</code></td><td><a href="#dm-05">Chat System Diagram</a></td><td>Which parts exist, and which of them may forget</td></tr>
    <tr><td><code>DM-06</code></td><td><a href="#dm-06">Frame Types</a></td><td>The eight frames between phone and server, and their bytes</td></tr>
    <tr><td><code>DM-07</code></td><td><a href="#dm-07">Message, Member & Mailbox Tables</a></td><td>Rows with real values, and the key that each question needs</td></tr>
    <!-- Connections -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Connections</h3>
    <h8>Phones that vanish</h8></td>
    <td><code>CO-08</code></td><td><a href="#co-08">Half-Open Connections</a></td><td>Why both ends think they're still connected</td></tr>
    <tr><td><code>CO-09</code></td><td><a href="#co-09">Heartbeat Interval</a></td><td>Every 30 s or every 4 min, in battery, detection and lost connections</td></tr>
    <tr><td><code>CO-10</code></td><td><a href="#co-10">Session Registry</a></td><td>A register with 100 M entries that change 313,000 times per second</td></tr>
    <tr><td><code>CO-11</code></td><td><a href="#co-11">Wake-Up via Push Notifications</a></td><td>Waking a closed app through Apple and Google, who promise nothing</td></tr>
    <!-- Message Delivery -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Message Delivery</h3>
    <h8>From thumb to screen</h8></td>
    <td><code>MD-12</code></td><td><a href="#md-12">Message Delivery Path</a></td><td>Where 180 ms go, and which machine may say each tick</td></tr>
    <tr><td><code>MD-13</code></td><td><a href="#md-13">Client Message ID & Deduplication</a></td><td>The ID from the phone, and the two tables that remember it</td></tr>
    <tr><td><code>MD-14</code></td><td><a href="#md-14">Per-Conversation Sequence Numbers</a></td><td>One counter per conversation, and why clocks can't order a chat</td></tr>
    <tr><td><code>MD-15</code></td><td><a href="#md-15">Offline Mailbox</a></td><td>Why each crash on the way loses nothing</td></tr>
    <!-- Groups -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Groups</h3>
    <h8>One to many</h8></td>
    <td><code>GR-16</code></td><td><a href="#gr-16">Group Fan-Out (1,024 Members)</a></td><td>Copy at sending time, or one log that all read</td></tr>
    <!-- Extended Features -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Extended Features</h3>
    <h8>Beyond text</h8></td>
    <td><code>EF-17</code></td><td><a href="#ef-17">End-to-End Encryption & Multi-Device</a></td><td>What a server that can't read forces on the rest of the design</td></tr>
    <tr><td><code>EF-18</code></td><td><a href="#ef-18">Media Messages</a></td><td>Why the message carries only a key and an address</td></tr>
    <!-- Failures -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Failures</h3>
    <h8>What breaks</h8></td>
    <td><code>FA-19</code></td><td><a href="#fa-19">Gateway Crash & Reconnect Storm</a></td><td>33 million phones that come back at once</td></tr>
    <tr><td><code>FA-20</code></td><td><a href="#fa-20">Meta Outage, 4 October 2021</a></td><td>WhatsApp gone for five and a half hours, and 70 million new users for Telegram</td></tr>
    <!-- Cost & Scale -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost & Scale</h3>
    <h8>The bill</h8></td>
    <td><code>CS-21</code></td><td><a href="#cs-21">Chat Cost per User</a></td><td>What one user costs per month, and which line dominates</td></tr>
    <tr><td><code>CS-22</code></td><td><a href="#cs-22">WhatsApp, Messenger, Discord & Slack Designs</a></td><td>Four published systems, and the one question that separates them</td></tr>
    <tr><td><code>CS-23</code></td><td><a href="#cs-23">Regional Mailboxes & 100 Times the Load</a></td><td>What breaks first at a hundredth, at this size, and at a hundred times</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td><code>RF-24</code></td><td><a href="#rf-24">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-25</code></td><td><a href="#rf-25">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Socket**: 31.6 kB of server memory that can't tell whether its phone is still there.
    - Topics: [LE-03](#le-03), [CO-08](#co-08), [CO-09](#co-09)
- [L1] **Message**: 9 bytes of text, a 16-byte ID made by the phone, 344 bytes on the wire.
    - Topics: [DM-06](#dm-06), [MD-12](#md-12), [MD-13](#md-13)
- [L2] **Conversation**: a counter that only goes up.
    - Topics: [MD-14](#md-14)
- [L3] **Mailbox**: what waits for a phone that is off, row by row.
    - Topics: [LE-04](#le-04), [DM-07](#dm-07), [MD-15](#md-15)
- [L4] **Server**: a gateway with 667,000 connections, and a register that says who is where.
    - Topics: [DM-05](#dm-05), [CO-10](#co-10), [CO-11](#co-11)
- [L5] **Group**: 1,023 deliveries for one sentence.
    - Topics: [GR-16](#gr-16)
- [L6] **Fleet**: 33 million phones that return in the same minute.
    - Topics: [LE-02](#le-02), [FA-19](#fa-19), [FA-20](#fa-20), [CS-23](#cs-23)
- [L7] **Company**: a promise with numbers, a bill, and content that the operator can't read.
    - Topics: [RQ-01](#rq-01), [EF-17](#ef-17), [CS-21](#cs-21), [CS-22](#cs-22)

## Reference app
| Parameter | Value | Origin |
|---|---|---|
| Daily users, messages sent, open connections at peak | 500 M, 20 B per day, 100 M | set |
| Copies delivered per message | 40 B / 19 B = 2.11 | **calc** from WhatsApp, 2014 [[1]](#r1) |
| Largest group | 1,024 members | set, WhatsApp's limit since 2022 [[2]](#r2) |
| Regions | São Paulo, Frankfurt, Mumbai, 3 zones each | set |
| Gateways | 3 × 50 = 150 `r7g.4xlarge`: 16 vCPU, 128 GiB, $0.8568 per hour | set, price [[3]](#r3) |
| Mailbox servers | 3 × 16 = 48, every row in 3 zones | set |
| Phone to nearest gateway | 25 ms one way: 20 ms radio + 5 ms carrier | set |
| Frankfurt to São Paulo | 100 ms one way, 2.08 times the 48 ms that light needs in 9,800 km of glass | set |
| Lisbon to Frankfurt | 1,890 km × 4.9 µs × 2.08 = 19 ms one way | **calc** |

## Running example
On 21 September 2026 at 14:15:23 UTC, Ana in Lisbon sends **"On my way"** to Rui in São Paulo. His train entered a tunnel 33 seconds earlier. The message has these IDs on the whole page:
- **Client message ID**, made by Ana's phone: `3eb0c431-c26a-19d8-f0a2-7b5c4e11d2a7`. **Conversation** `0x7A31`, where it becomes number **4712**.
- **Devices**: `ana.0` phone, `ana.1` laptop, `rui.0` phone, `rui.1` tablet. In the mailbox of `rui.0` it gets position **882**.
- **Connection** of `rui.0`: number 71 on gateway `sp-17`, after the tunnel 72 on `sp-31`.

<a id="rq-01"></a>
## `RQ-01` Requirements
<!-- Requirements | Promises | What the service promises, in numbers, and what it refuses to do -->
"Fast and reliable" can't be tested. A chat service needs a promise for loss, order, delay and downtime, and each one decides a part of the design.

| Promise | Value (**set**) | What it forces |
|---|---|---|
| Loss | none after the first tick, even if a zone dies | tick only after 2 of 3 zones have the message |
| Duplicates | never two on the screen | an ID from the phone, remembered in two places |
| Order | the same for every member of a conversation | one counter per conversation |
| Delay, both online | p50 200 ms, p99 1 s from tap to screen, across an ocean | no disk read on the path, no polling |
| Delay, app closed | best effort | the last step belongs to Apple and Google |
| Waiting | up to 30 days for a phone that is off | a mailbox per device |
| Availability | 99.99 % of sends get a tick within 5 s | 30 days × 0.01 % = 4.3 minutes per month (**calc**) |

**It refuses** to keep history (the phones are the archive, see [LE-04](#le-04)), to read or search content ([EF-17](#ef-17)), to order messages between two conversations (nobody can see it), and to promise that "last seen" is right.
<!-- deepen: how each promise is measured (probe, percentile, exclusions), sending limits against abuse with numbers -->

<a id="le-02"></a>
## `LE-02` Message Rate
<!-- Load Estimates | How much | 20 B messages per day, and how high the peak really is -->
The usual exercise multiplies the average by 5 or 10 "for the peak". A worldwide messenger doesn't have to guess, because WhatsApp published both numbers in 2014: 19 B messages in per day with a peak of 342,000/s, and 40 B out with 712,000/s. [[1]](#r1) The peak is only 342,000 / (19 B / 86,400) = **1.56 times** the average, since evening travels around the Earth. An app used in one country must measure its own factor.

| Reference app (**calc**) | Average | Daily peak | Per gateway |
|---|---:|---:|---:|
| Messages in | 20 B / 86,400 = 231,481/s | × 1.56 = 360,000/s | 2,400/s |
| Messages out | × 2.11 = 487,329/s | × 1.54 = 749,474/s | 4,996/s |
| Logins | | 100 M / 639 s = 156,463/s | 1,043/s |

- **The line people forget is the login.** WhatsApp had 147 M connections and 230,000 logins per second at peak. [[1]](#r1) By [Little's law](../../../reliability-performance/performance-laws/littles-law/README.md) a connection lived 147 M / 230,000 = **639 s**, 11 minutes (21 if the published number counts connects and disconnects together).
<!-- deepen: New Year's Eve hour by hour with time zones, bytes per second in and out per region -->

<a id="le-03"></a>
## `LE-03` Connection Memory
<!-- Load Estimates |  | What one open connection costs, and how many servers that means -->
100 M open connections sound like the hard part. In memory they aren't. In January 2012 WhatsApp showed 2,277,845 sockets on one server, with 35 GB active, 14 GB inactive and 18 GB wired memory. [[4]](#r4) That's 67 GiB / 2,277,845 = **31.6 kB per connection**, everything included (**calc**).

| Connections per server | Memory (**calc**) | Servers for 100 M | People cut off when one dies |
|---:|---:|---:|---:|
| 4.4 M | 128 GiB, full | 23 | 4.4 % |
| 2.3 M | 73 GB | 44 | 2.3 % |
| **0.67 M, normal** | 21 GB | **150** | 0.67 % |
| 1.0 M, one region gone | 32 GB | 100 | 1 % |

- **Decision**: 150 gateways. The alternative of 44 full ones saves 106 machines, $66,000 a month. It loses because after the loss of a region the other two must take 33.3 M phones and still have CPU for their logins. WhatsApp also went back from 2 million to about 1 million phones per server, to keep head room. [[1]](#r1)
- **What people get wrong**: "65,535 ports, so 65,535 clients". A connection is named by both addresses and both ports ([Sockets & Ports](../../../networking/tcp/sockets-ports/README.md)), and all clients share the server's port 443.
<!-- deepen: the 31.6 kB split into socket, buffers, TLS state and process heap, measured on Linux with two tcp_rmem settings -->

<a id="le-04"></a>
## `LE-04` Transient Message Storage
<!-- Load Estimates |  | What is stored when messages leave after delivery -->
"20 billion messages a day, so we need a huge write-heavy database" is the most common wrong turn of this problem. If a message leaves after delivery, what you store is **rate × waiting time**.

| Deliveries, 42.1 B per day | Share (set) | Mean wait (set) | Rows waiting (**calc**) |
|---|---:|---:|---:|
| Phone is reachable | 90 % | under 1 s | under 0.5 M |
| Phone is off or away | 9.9 % | 4 h | 42.1 B × 9.9 % × 4 / 24 = 0.69 B |
| Phone never comes back | 0.1 % | 30 days | 42.1 B × 0.1 % × 30 = 1.26 B |
| **Together** | | | **1.96 B × 198 B = 388 GB** |

- **65 % of the stored mail belongs to dead phones**, so the expiry date decides the size. Keeping every message once would be 20 B × 365 × 198 B = 1.45 PB per year, 3,728 times more. The 198 B per row are measured in PostgreSQL 17 with a 65-byte body and the index ([tables.sql](tables.sql)).
- **The writes stay**: 749,474 rows per second go to a log in 3 zones, 148 MB/s for the whole fleet. Only what's still there after 60 s gets a place in the table on disk. At WhatsApp about half of the messages were read within 60 s, and a write-back cache in front of the files was hit 98 % of the time. [[1]](#r1)
<!-- deepen: measured waiting-time curve, cost of deletes (vacuum, tombstones) at 749,474 per second -->

<a id="dm-05"></a>
## `DM-05` Chat System Diagram
<!-- Data Model & Protocol | Shape of the system | Which parts exist, and which of them may forget -->
The socket must live on one machine, and the message must survive any machine. So the design cuts there: gateways hold connections and may die at any time, mailboxes hold messages and may not.

```text
 Ana, Lisbon                                                           Rui, Sao Paulo
 +---------+  wss                                                 wss  +---------+
 | ana.0   |=======+                                         +=========| rui.0   |
 | outbox  |       |                                         |         | history |
 +---------+       v                                         v         +---------+
             +-----------+        SEND               +-----------+          ^
             | Gateway   |----------------+          | Gateway   |          | push: "wake up"
             | fra-08    |                |          | sp-17     |          |
             | 667k conn |                |          | 667k conn |     +---------+
             +-----------+                |          +-----------+     | Apple / |
               Frankfurt                  |            ^       |       | Google  |
             - - - - - - - - - - - - - - -|- - - - - - | - - - | - -   +---------+
               Sao Paulo                  v            |       v            ^
                                    +------------------+-+  +----------+    |
                                    | Conversation shard |  | Session  |    |
                                    |  1 seen before?    |  | registry |    |
                                    |  2 next number     |->| rui.0 -> |--->+ no connection
                                    |  3 into mailboxes  |  | sp-17,71 |
                                    +--------------------+  +----------+
                                      log on 3 zones          memory only
 Photos: phone ==HTTPS==> blob store ==HTTPS==> phone   (the message carries only address and key)
```

- **If all of it is lost**: gateways and register come back by themselves, because phones log in again. The conversation shard with its mailboxes is the only part that can lose a message, so it's the only one written to 3 zones.
- **Decision**: the message is stored in **Rui's** region before Ana gets her tick, after 289 ms (**calc**, [MD-12](#md-12)). A queue in Frankfurt could answer after 5 + 39 + 1 + 4 + 39 = 88 ms, but every message between regions would be written twice, and the tick would only say "still an ocean away". Ana sees her text at once anyway.
<!-- deepen: table of every part with state, size, replication and recovery time -->

<a id="dm-06"></a>
## `DM-06` Frame Types
<!-- Data Model & Protocol |  | The eight frames between phone and server, and their bytes -->
A 9-byte text shouldn't travel in hundreds of bytes of HTTP headers. After one login, phone and gateway exchange small binary frames over a [WebSocket](../../../apis-backend/push-streaming-styles/websockets/README.md). The layout is set for this page, WhatsApp doesn't document its own.

| Type | Frame | Direction | Fields | Bytes (**calc**) |
|---:|---|---|---|---:|
| `0x00` | HELLO | phone to server | device, last mailbox position, session token | 52 |
| `0x01` | SEND | phone to server | client ID, conversation, phone clock, one ciphertext per device | 262 |
| `0x02` | SENT | server to phone | client ID, sequence number, server clock | 36 |
| `0x03` | DELIVER | server to phone | position, conversation, number, sender, client ID, clock, ciphertext | 127 |
| `0x04` | ACK | phone to server | "I have stored everything up to position 882" | 12 |
| `0x05` | RECEIPT | both | conversation, delivered or read up to number | 21 |
| `0x06` | TYPING | both | conversation, on or off. Never stored, first to be dropped | 13 |
| `0x07` | PING, PONG | both | none | 4 |

```text
0000  01 00 01 02 3e b0 c4 31 c2 6a 19 d8 f0 a2 7b 5c
      |  |  |     +-- client ID, 16 bytes ...
      |  |  +-- 0x0102 = 258 bytes follow
      |  +-- flags        +-- type SEND
0010  4e 11 d2 a7 00 00 00 00 00 00 7a 31 00 00 01 a0
      ... client ID |  conversation 0x7A31     | phone clock ...
0020  c4 52 4e 40 03 5c 10 00 00 00 07 01 00 00 41 00
      ... clock  | 3 devices | rui.0 = 5c10000000070100 | 0x0041 = 65 bytes of ciphertext
```

- **On the wire** (**calc**, [frame.py](frame.py)): 262 B + 8 B WebSocket + 22 B TLS 1.3 + 52 B TCP/IPv4 = 344 B for 9 letters, and 205 B for DELIVER. The 65 B per device are 41 B ratchet header, 16 B padded text and 8 B checksum. [[5]](#r5)[[6]](#r6)[[7]](#r7)
- **SENT and ACK mean different things**: "the service has it" and "Rui's phone has it in its database". ACK is cumulative, so 12 bytes confirm a whole night of messages.
<!-- deepen: HELLO with a resume token and its error answers, version negotiation with phones that are 3 years old -->

<a id="dm-07"></a>
## `DM-07` Message, Member & Mailbox Tables
<!-- Data Model & Protocol |  | Rows with real values, and the key that each question needs -->
There's no `messages` table that everything reads. Each question gets its own small table, with a key that lets one shard answer it.

```text
conversation   (id)                        shard key: conversation
  0x7A31 | last_seq 4712 | kind one-to-one | home sao-paulo
member         (conversation, user)        shard key: conversation
  0x7A31 | ana | devices ana.0 ana.1 | delivered_up_to 4712 | read_up_to 4711
  0x7A31 | rui | devices rui.0 rui.1 | delivered_up_to 4711 | read_up_to 4709
seen           (sender_device, client_id)  shard key: conversation, expires after 24 h
  ana.0 | 3eb0c431... | seq 4712 | 14:15:23.605
box            (device)                    shard key: device
  rui.0 | last_pos 882 | push token 9f2c...
mailbox        (device, pos)               shard key: device, expires after 30 days
  rui.0 | 881 | 0x7A31 | seq 4711 | rui.1 | (Rui's own answer, sent from his tablet) | 65 B
  rui.0 | 882 | 0x7A31 | seq 4712 | ana.0 | 3eb0c431... | 65 B
```

- **Never number a mailbox with `max(pos) + 1`.** It's empty most of the time, so the next message would be number 1 again, and a phone that asks for "after 881" would never see it. The counter lives in `box` and survives the delete.
- **Decision**: rows per device, not per user. With one row per user, the ACK of Rui's tablet would delete the message before his phone has it. The price is one row of 198 B for each extra device (**calc**).
<!-- deepen: shard count and split of a hot shard, the same keys in ScyllaDB with tombstones, rows of a group -->

<a id="co-08"></a>
## `CO-08` Half-Open Connections
<!-- Connections | Phones that vanish | Why both ends think they're still connected -->
Rui's phone lost its radio in the tunnel and couldn't say so. For gateway `sp-17` nothing has changed: the socket is open, and writing to it works.

| Time (UTC) | At Rui's phone | At the gateways |
|---|---|---|
| 14:14:50 | tunnel, radio gone | `sp-17`: connection 71 open |
| 14:15:23.6 | nothing arrives | writes DELIVER 882, `send()` returns success, starts a 10 s timer |
| 14:15:24 to 33 | | the kernel repeats the packet again and again, silently |
| 14:15:33.6 | | no ACK frame: closes 71, clears the register, asks for a push |
| 14:17:05.0 | light, radio back, often with a new address | |
| 14:17:05.2 | HELLO "I have 881", connection 72 | `sp-31` sends 882, gets ACK 882, row 882 is deleted |

| Who notices the dead phone | After | Origin |
|---|---:|---|
| TCP keepalive, Linux defaults | 7,200 + 9 × 75 = 7,875 s | **calc** [[8]](#r8) |
| TCP retransmission of unanswered data | at least 924.6 s | [[9]](#r9) |
| PING every 240 s + 10 s of patience | 250 s at worst | **calc** |
| Missing ACK frame after a DELIVER | 10 s | set |

- **What people get wrong**: "TCP is reliable, so it arrived". `send()` returning means that the bytes are in your own kernel. Even a TCP acknowledgment only means that they're in the other kernel. [chat_lab.py](chat_lab.py) freezes the receiving process before it reads. Its output on an M1 Max: `send() returned 9, no error, and the app read 0 bytes`.
- **A wrong verdict is cheap**: a phone that was only slow reconnects in 3 round trips (TCP, TLS 1.3, HELLO), 3 × 50 = 150 ms (**calc**), and the message is still in the mailbox. So the timer may be impatient.
- **Everyday image**: a phone call where the other side has walked away. You notice only when you ask something.
<!-- deepen: the retransmissions with their 16 timeouts, TCP_USER_TIMEOUT, a packet trace of the tunnel -->

<a id="co-09"></a>
## `CO-09` Heartbeat Interval
<!-- Connections |  | Every 30 s or every 4 min, in battery, detection and lost connections -->
A quiet connection dies in two ways: the phone disappears, or a NAT box of the carrier forgets it. A small PING discovers the first and prevents the second. But it wakes the radio, and an LTE radio stays awake for 11.576 s after the last packet, at 1.06 W. [[10]](#r10)

| PING every | Radio awake per day (**calc**) | Of a 15.4 Wh battery | Dead phone found within | Carriers of 73 that cut the line first [[11]](#r11) | PINGs of 100 M phones |
|---:|---:|---:|---:|---:|---:|
| 30 s | 2,880 × 11.576 s = 9.26 h | 64 % | 40 s | at most 4 | 3.33 M/s |
| **240 s** | 1.16 h | 8 % | 250 s | at most 4 | 416,667/s |
| 540 s | 0.51 h | 3.5 % | 550 s | 4 to 11 | 185,185/s |
| 1,800 s | 0.15 h | 1.1 % | 1,810 s | 25 | 55,556/s |

- **Decision**: 240 s with the screen off, 30 s while the chat is open and the radio is awake anyway. The power was measured on early LTE phones without other traffic, so read it as an upper bound.
- **The standard doesn't save you.** RFC 5382 asks NAT boxes to keep idle TCP connections for at least 2 hours 4 minutes. [[12]](#r12) A third of the measured carriers cut them within 30 minutes.
- **Load**: with 20 % of phones in use (set), 20 M / 30 s + 80 M / 240 s = 1.0 M PINGs per second (**calc**), more than the messages going out. They end at the gateway and touch only a timer.
<!-- deepen: interval that probes each carrier's limit, timer wheel for 667,000 timers, a source for 5G inactivity timers -->

<a id="co-10"></a>
## `CO-10` Session Registry
<!-- Connections |  | A register with 100 M entries that change 313,000 times per second -->
Rui can be on any of 150 gateways, and the shard with his message must find the right one. A register in memory maps `rui.0` to `sp-17, connection 71`: 100 M × 64 B (set) = 6.4 GB, changed by 156,463 logins and as many ends per second (**calc**). Asking all gateways instead would cost 749,474 × 150 = 112 M requests per second.

The register may be wrong at any time, because the mailbox is the truth. The races are what needs care:

| Race | Danger | Defense |
|---|---|---|
| `sp-17` notices the death of 71 after Rui already logged in on `sp-31` | it deletes the new entry, Rui is online and gets nothing | delete only if the entry still says connection 71 |
| The register says `sp-17`, Rui leaves before the frame | DELIVER goes into a dead socket | the row stays until ACK, HELLO asks for it again |
| 883 arrives while the backlog from 882 is still streaming | 883 overtakes, and the cumulative ACK deletes 882 unread | one sender per connection, strictly by position |
| ACK 882 arrives on 71 and on 72 | second delete | `delete where pos <= 882` may run any number of times |

- **An open socket isn't an online person.** In the example the register was wrong from 14:14:50 to 14:15:33. And telling 200 contacts (set) about each login would be 31 M messages per second (**calc**), 42 times the real ones. So only phones with that chat open ask for it: [Presence](../../../internet-platforms/social-platforms/presence-typing-indicators/README.md).
<!-- deepen: 32 shards and their failover, consistent hashing as the alternative and why it fits channels better than phones -->

<a id="co-11"></a>
## `CO-11` Wake-Up via Push Notifications
<!-- Connections |  | Waking a closed app through Apple and Google, who promise nothing -->
A closed app has no socket. Only the operating system keeps one, to Apple (APNs) or Google (FCM), and your server may ask them to knock. Nothing may break when the knock never comes.

| | APNs (Apple) | FCM (Google) |
|---|---|---|
| Largest payload | 4,096 B [[13]](#r13) | 4,096 B [[14]](#r14) |
| Promise | "best-effort service", may reorder [[15]](#r15) | order not guaranteed [[16]](#r16) |
| Phone is off | keeps **one** notification per app, usually the latest, for 30 days or less [[15]](#r15) | keeps up to 28 days [[17]](#r17) |
| Wakes a sleeping phone | visible alert, priority 10. A silent push is low priority, throttled, not guaranteed [[19]](#r19) | high priority, even in Doze mode [[18]](#r18) |

- **The push is a doorbell, never the letter.** If 40 messages wait for an iPhone, Apple stores one notification. An app that shows only what the push carried loses 39. So it carries the ciphertext if that fits, and always position 882, so that the app knows what to ask for.
- It's sent at once if the register has no entry, else after the 10 s without ACK. Tokens and retries: [Design a Notification Service](../../easy-system-problems/design-a-notification-service/README.md).
<!-- deepen: one APNs and one FCM request with headers and answer codes, cleanup of dead tokens, time limit of the iOS extension -->

<a id="md-12"></a>
## `MD-12` Message Delivery Path
<!-- Message Delivery | From thumb to screen | Where 180 ms go, and which machine may say each tick -->
First the good case: Rui is still on the platform. The message crosses one ocean and one durable write.

| Step | Takes | Clock (**calc**) |
|---|---:|---:|
| 1. Phone encrypts for 3 devices, writes to its outbox, shows a clock icon | 5 ms (set) | 5 ms |
| 2. Radio, then Lisbon to Frankfurt | 20 + 19 ms | 44 ms |
| 3. Gateway `fra-08` finds the shard of 0x7A31, frame crosses to São Paulo | 1 + 100 ms | 145 ms |
| 4. Shard: seen before? next number, log in 2 of 3 zones | 4 ms (set) | 149 ms |
| 5. Register lookup, gateway `sp-17`, carrier and radio to Rui | 1 + 25 ms | 175 ms |
| 6. Rui's phone decrypts, writes to its own database, shows it | 5 ms (set) | **180 ms** |

| Sign | Says | Said by | Ana sees it after (**calc**) |
|---|---|---|---:|
| One tick | it's in 2 of 3 zones | conversation shard (SENT) | 149 + 100 + 1 + 39 = 289 ms |
| Two ticks | it's in Rui's own database | Rui's phone (ACK) | 180 + 25 + 1 + 100 + 1 + 39 = 346 ms |
| Blue ticks | it was on the screen | Rui's app (RECEIPT) | when he looks |

- **Distance and radio take 164 of the 180 ms, servers take 6.** A faster database is worth nothing here. Rui even reads the text 109 ms before Ana gets her first tick.
- **Frequent mistakes**: the gateway says "delivered" when its `send()` succeeds, so in the tunnel Ana would have seen two ticks 102 s too early. Or the phone sends ACK before its database has committed: the row is deleted, the battery dies, and the message exists nowhere.
<!-- deepen: the same path at p99 with one lost packet per leg, QUIC when the network changes, trace ID through all steps -->

<a id="md-13"></a>
## `MD-13` Client Message ID & Deduplication
<!-- Message Delivery |  | The ID from the phone, and the two tables that remember it -->
Ana's phone sent the frame and hears nothing. Was the frame lost, or the answer? It can't know, so it must send again. **Exactly once on the wire doesn't exist.** What exists is sending [at least once](../../../distributed-systems/delivery-guarantees/at-least-once-delivery/README.md), plus an ID and a table.

```sql
-- in one transaction on the shard of conversation 0x7A31 (function send() in tables.sql)
select last_seq from conversation where id = 0x7A31 for update;            -- one sender at a time
select seq from seen where device = 'ana.0' and client_id = '3eb0c431-...'; -- found: return it, stop
update conversation set last_seq = last_seq + 1 ...;                        -- 4712
insert into seen ...;  insert into mailbox ...;                             -- one row per device
```
```text
first try, seq | 4712
mailbox | 7 | 882 | 4712 | 3eb0c431-c26a-19d8-f0a2-7b5c4e11d2a7 | 65      <- device 7 stands for rui.0
                     (Rui's ACK deletes row 882, then Ana's late retry comes)
retry after delivery and delete, seq | 4712
rows in the mailbox now | 0
```

- **The trap**: looking for duplicates in the mailbox isn't enough, because the row is gone seconds after delivery. `seen` must outlive the message it protects. Without the insert into `seen`, the same script gives the retry number 4713 and Rui reads "On my way" twice.
- **Decision**: `seen` keeps 24 h, 20 B × 108 B (measured) = 2.16 TB (**calc**), 5.6 times the mail itself. 7 days would be 15.1 TB. A later retry is delivered again, and Rui's phone drops it: its database has a unique index on (sender device, client ID) that never expires.
- **Make the ID before the first send** and store it with the text. An app that makes a new ID per try has no protection. A hash of the text is wrong too: "ok" sent twice is two messages.

[chat_lab.py](chat_lab.py) sends 10,000 messages, loses 10 % of frames and 10 % of answers, and delays the rest at random:
```text
dedupe=False sort by seq=False  frames=12316  lost=0  twice=1064  out of order=3848
dedupe=True  sort by seq=False  frames=12339  lost=0  twice=0  out of order=3608
dedupe=True  sort by seq=True   frames=12339  lost=0  twice=0  out of order=0
```
<!-- deepen: a counter per device instead of the table (sizes, what a stuck photo upload blocks), reinstalled phones -->

<a id="md-14"></a>
## `MD-14` Per-Conversation Sequence Numbers
<!-- Message Delivery |  | One counter per conversation, and why clocks can't order a chat -->
Two people type at once, on two phones with two clocks. Somebody has to decide which message is first, and the answer must be the same on every screen. In the tunnel Rui typed "Where are you?". His clock is 3 minutes slow, and the message waits in his outbox.

| Message | Real time of the tap | Clock of the phone | Number from the shard |
|---|---|---|---|
| Rui: "Where are you?" | 14:15:10 | 14:12:10 | 4713, given at 14:17:05 |
| Ana: "On my way" | 14:15:23 | 14:15:23 | **4712**, given at 14:15:23 |

- **Sorted by clock**, Rui's message would appear above texts that Ana read minutes ago, and she'd miss it. Sorted by number, both screens end with "On my way", "Where are you?". It isn't the order of the taps, it's the order in which the service accepted them. The clock is only printed next to the text.
- **An answer never comes before its question**: whoever answers has received the question, so that already has a lower number. A gap is information too: a phone with 4710 and 4712 asks for 4711.
- **Decision**: one counter per conversation. If each write waits alone for its 4 ms, it gives 1 / 4 ms = 250 numbers per second (**calc**), enough for 1,024 people. One counter for the whole service would have to give 360,000, an ocean away for most, to order things nobody compares. Theory: [Message Ordering](../../../distributed-systems/delivery-guarantees/message-ordering/README.md).
<!-- deepen: moving a conversation without giving a number twice (epoch), edits and deletes as new numbers -->

<a id="md-15"></a>
## `MD-15` Offline Mailbox
<!-- Message Delivery |  | Why each crash on the way loses nothing -->
The message has two owners after another: Ana's phone until the mailbox has it, the mailbox until Rui's phone has it. An owner lets go only when the next one has confirmed.

| Crash | State left behind | What repairs it |
|---|---|---|
| `fra-08` dies after reading SEND | only in Ana's outbox | no SENT, the phone resends with the same ID |
| Shard dies after the log write, before SENT | stored, Ana doesn't know | resend, `seen` answers 4712 |
| `sp-17` dies after writing DELIVER | row 882 still there | HELLO "I have 881", sent again |
| Rui's phone stored 882, the ACK is lost | row 882 still there | sent again, the unique index drops it, ACK 882 |
| **The whole region São Paulo is lost** | the last second may not be copied to another region yet (set) | Ana's phone keeps each message until the second tick and sends it again to the new region |

- **The last row is the best trick of the design**: the sender's phone is a free backup of all undelivered mail. That's the [end-to-end argument](../../../distributed-systems/fundamental-limits/end-to-end-argument/README.md).
- **After a night offline**: 500 messages × 205 B = 102.5 kB (**calc**), sent in order of position. After 30 days the rows expire, which is also WhatsApp's published policy for undelivered messages. [[20]](#r20)
<!-- deepen: log format and flush of the mailbox with bytes, a backlog of 100,000 messages after 29 days -->

<a id="gr-16"></a>
## `GR-16` Group Fan-Out (1,024 Members)
<!-- Groups | One to many | Copy at sending time, or one log that all read -->
Ana sends "On my way" to a group of 1,024. Somebody has to turn one message into 1,023. The question is who, and when.

| Per message (**calc**) | 1,024 members | 100,000 members |
|---|---:|---:|
| A full copy per member, 198 B | 203 kB | 19.8 MB |
| Text once + a 48 B pointer per member | **49 kB** | 4.8 MB |
| One process sends to all, 70 µs each | 72 ms | 7.0 s |
| Messages per second that equal the peak of the whole service | 749,474 / 1,023 = 733 | **7.5** |

- **Decision**: up to 1,024, text once and pointers into the mailboxes, so a phone in 300 groups reads 1 mailbox and not 300 logs. For groups of 100,000, one log that gateways subscribe to, since 8 messages per second would double the load of the company. General trade: [Fan-Out on Write vs on Read](../../core-trade-offs/fan-out-on-write-vs-on-read/README.md).
- **The 70 µs are real.** Discord measured 30 to 70 µs per Erlang `send/2`, so one event for 30,000 people took 0.9 to 2.1 s. Its answer was one send per target **machine**, which distributes locally. [[21]](#r21) Here that's at most 150 sends.
- **Read receipts**: 1,000 messages a day × 1,023 members × 2 = 2,046,000 receipts. "Read up to 4712", sent at 10 openings a day (set), is 10,230 with the same information (**calc**). It only works because messages have numbers.
<!-- deepen: fan-out worker that dies after member 600, joining and leaving during a fan-out -->

<a id="ef-17"></a>
## `EF-17` End-to-End Encryption & Multi-Device
<!-- Extended Features | Beyond text | What a server that can't read forces on the rest of the design -->
If the operator can't read messages, the phones have to do the work: encrypt once per device, search, filter, and hand history to a new laptop. Since 2021 each WhatsApp device has its own key and connection, one phone and up to four others. [[22]](#r22)

| Ana sends | Work of her phone (**calc**) |
|---|---|
| To Rui, both with 2 devices | 3 ciphertexts: `rui.0`, `rui.1` and her own laptop `ana.1` |
| To Rui, both with 5 devices | 5 + 4 = 9 ciphertexts |
| First message to a group, 1,024 × 5 devices | hands out a **sender key**: 5,119 × 75 B = 384 kB |
| Every later message to the group | 1 ciphertext, copied by the server [[23]](#r23) |
| After anyone leaves the group | all clear their sender keys [[23]](#r23), so 384 kB again for each person who writes |

- **What the server loses**: search, spam filters on content, text in the push, and history for a new device. The old phone encrypts a bundle of recent chats for the new one instead. [[22]](#r22) What it still sees is who writes to whom, and when.
- The protocol belongs to [End-to-End Encryption](../../../security/cryptography-in-practice/end-to-end-encryption/README.md).
<!-- deepen: feature by feature table (server reads, server can't), signed device lists, encrypted backups -->

<a id="ef-18"></a>
## `EF-18` Media Messages
<!-- Extended Features |  | Why the message carries only a key and an address -->
Rui answers with a photo of 200 kB. In the chat connection it would block all texts behind it. So his phone encrypts it with a random 32-byte key, uploads it to a blob store over HTTPS, and only then sends a normal message, number 4714, with address, key and SHA-256 hash.

| Per day (**calc**, 5 % of messages with 200 kB, set) | Text | Media |
|---|---:|---:|
| Upload | 20 B × 344 B = 6.9 TB | 1 B × 200 kB = 200 TB |
| Download | 42.1 B × 205 B = 8.6 TB | × 2.11 = 421 TB, 39 Gbit/s |
| Stored | 388 GB | 30 days × 200 TB = 6.0 PB |

- **By count media is a detail, by bytes it's the whole service.** WhatsApp in 2014: 900 M media among 19 B messages (4.7 %, **calc**), but about 250 of 550 servers for multimedia against about 150 for chat. [[1]](#r1)
- **Forwarding** sends address and key again, not the photo. One picture was downloaded 32 million times on a New Year's Eve. [[1]](#r1) Caches work although it's encrypted, because the ciphertext is the same for all.
<!-- deepen: resumable upload step by step, preview and transcoding on the phone, deletion when all have downloaded -->

<a id="fa-19"></a>
## `FA-19` Gateway Crash & Reconnect Storm
<!-- Failures | What breaks | 33 million phones that come back at once -->
One dead gateway is a small thing: 666,667 phones spread over 149 others, 4,474 each. A lost region isn't: 33.3 M phones land on 100 gateways, 333,333 each. A gateway accepts 10,000 logins per second (set), 10 times its normal load. From [chat_lab.py](chat_lab.py):

```text
all in the first second  peak 333,333/s per gateway  longest queue 323,323  all back after  34 s
random in 30 s           peak  11,306/s per gateway  longest queue  33,333  all back after  34 s
random in 120 s          peak   2,918/s per gateway  longest queue       0  all back after 120 s
```

- **The first line looks harmless and isn't.** The simulated phones wait patiently. Real ones give up after some seconds and start again, while the server still works on the old request, and the queue never ends.
- **Decision**: a random wait inside 30 s, then doubling up to 120 s, always random ([backoff with jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md)). Above its limit the gateway refuses before TLS, because a handshake costs about 100 µs of CPU (one ECDSA P-256 signature of 22.5 µs, two X25519 operations of 38.6 µs, OpenSSL 4.1 on one M1 Max core) and a refused packet almost nothing.
- **A clean crash is worse than a power cut.** When a process dies, its kernel closes all sockets and 667,000 phones know at once. When the power fails, each phone finds out at its next PING, spread over 240 s.
- **Real case: WhatsApp, 22 February 2014, 210 minutes.** Not caused by load. A router dropped a VLAN, and nodes throughout the cluster disconnected and reconnected. The process-group module `pg2` then sent n³ messages, queues went from zero to 4 million within seconds, and the system had to be stopped and started again. [[1]](#r1) The storm was **between the servers**.
<!-- deepen: simulation with impatient phones (useful logins over time), draining a gateway for a deploy, who gets in first -->

<a id="fa-20"></a>
## `FA-20` Meta Outage, 4 October 2021
<!-- Failures |  | WhatsApp gone for five and a half hours, and 70 million new users for Telegram -->
The best chat design is down when its address can't be found.

| UTC | Event |
|---|---|
| about 15:40 | A maintenance command takes down all connections of Meta's backbone. The audit tool that should have stopped it had a bug. [[25]](#r25)[[26]](#r26) |
| 15:50 to 15:58 | Meta's DNS sites can't reach the data centers, judge themselves unhealthy and withdraw their own routes. [[25]](#r25)[[26]](#r26) |
| during | Apps and people keep asking: resolvers see 30 times more queries. [[26]](#r26) Engineers must go to the data centers, since remote access and tools are down too. [[25]](#r25) |
| 21:20 | `facebook.com` resolves again. [[26]](#r26) Services return step by step, to avoid new crashes from the surge. [[25]](#r25) |

- 330 minutes use up the promise of 4.3 minutes per month for 76 months (**calc**).
- **The other side**: Telegram got over 70 million new users in one day, ten times its normal growth, and some users in the Americas saw slower speed. [[27]](#r27) That's 810 registrations per second on average (**calc**).
- **In this design**: the last healthy region never withdraws its own address. And 100 M phones that retry every 60 s on average are 1.67 M tries per second. After 10 minutes the limit grows from 2 to 15 minutes, which makes 222,222/s (**calc**), near the normal login rate.
<!-- deepen: hard-coded fallback addresses in the app, order of restart for registry, shards and gateways -->

<a id="cs-21"></a>
## `CS-21` Chat Cost per User
<!-- Cost & Scale | The bill | What one user costs per month, and which line dominates -->
The part that's hard to build, 100 M connections, isn't the part that's expensive.

| Per month | Arithmetic (**calc**, [capacity.py](capacity.py)) | Cost |
|---|---|---:|
| Gateways | 150 × $0.8568 × 730 h | $93,820 |
| 48 mailbox servers, 30 for routing and register | 78 × $0.8568 × 730 h | $48,786 |
| Traffic out | (421 media + 8.6 text + 6.9 PONG) TB × 30.4 days × $0.02 per GB (set) | $265,450 |
| Blobs | 6.0 PB × $0.02 per GB (set) | $120,000 |
| **Together** | / 500 M daily users = **0.11 cents each** | **$528,056** |

- **71 % is media.** Photos of 150 kB instead of 200 kB save $94,000, more than all gateways cost. Even the PONGs (80 B each) cost almost as much traffic as the texts.
- Servers are at list price. Engineers, registration by SMS and calls are missing, and each can be larger than this table.
<!-- deepen: SMS codes and calls with sourced prices, own hardware against rented, disks of the mailbox servers -->

<a id="cs-22"></a>
## `CS-22` WhatsApp, Messenger, Discord & Slack Designs
<!-- Cost & Scale |  | Four published systems, and the one question that separates them -->
The four look alike on the phone. Behind it, almost everything follows from one question: **does the server keep the history?**

| | WhatsApp (2014) [[1]](#r1) | Messenger (2014) [[28]](#r28) | Discord (2017, 2023) [[21]](#r21)[[29]](#r29) | Slack (2023) [[24]](#r24) |
|---|---|---|---|---|
| History on the server | no | yes | yes | yes |
| Central object | mailbox | ordered queue per user | channel | channel |
| Online path | Erlang, about 1 M phones per server | Iris queue, pushed over MQTT | Elixir process per community | channel servers in memory, gateways per region |
| Published scale | 147 M connections, 712,000/s out | 40 % less non-media data than before | 5 M concurrent users | tens of millions of channels per host, 500 ms across the world |
| Storage | offline store, 98 % cache hits | disk tier with its own pointer | ScyllaDB, trillions of messages | database behind the web application |

- **Messenger's Iris** is the mailbox of this page with one more idea: several pointers into one queue, one for the phone and one for the disk. A slow disk doesn't delay the phone. [[28]](#r28)
- **Discord's hard part is reading.** Popular channels made hot partitions. Merging equal requests and moving from 177 Cassandra to 72 ScyllaDB nodes brought the p99 for old messages from 40 to 125 ms down to 15 ms. [[29]](#r29)
- **Check of this design**: WhatsApp carried 1.47 times our connections (**calc**) on about 150 chat servers. Our 150 gateways aren't bold, and a design that needs thousands has a mistake in it.
<!-- deepen: schema of Discord with its time buckets, life of a Slack message through its four server types -->

<a id="cs-23"></a>
## `CS-23` Regional Mailboxes & 100 Times the Load
<!-- Cost & Scale |  | What breaks first at a hundredth, at this size, and at a hundred times -->
The design is right for one size. Smaller, most of it is waste. Larger, the parts that know everybody break first.

| (**calc**) | 1/100 | This design | × 100 |
|---|---|---|---|
| Connections | 1 M | 100 M | 10 B, machines and not people |
| Messages out at peak | 7,495/s | 749,474/s | 75 M/s |
| Gateways | 1, plus 1 for its death | 150 | 15,000 |
| Register | in the gateway | 6.4 GB | 640 GB, 31 M changes per second |
| **Breaks first** | the deploy that disconnects everyone | a region that goes away | the register, and each server knowing each other |
| **Answer** | two gateways, random reconnect | 3 regions, each at 67 % | [cells](../../distributed-styles/cell-based-architecture/README.md): 100 copies of this design |

- **Start on the left**: one PostgreSQL holds the mailboxes. But IDs from the phone, numbers per conversation and ACK before delete are needed from the first day, because old apps can't be changed later.
- **A mailbox in the wrong region costs an ocean, twice.** Two friends in Lisbon whose mailbox is in São Paulo wait 295 ms, after the move to Frankfurt 94 ms (**calc**). **Decision**: move it after 7 days in another region (set), not at once, or each stopover copies a mailbox. The position counter moves with the rows, or 882 is given twice.
<!-- deepen: the move as a race table, the two paths step by step, loss of a region with takeover time -->

<a id="rf-24"></a>
## `RF-24` Glossary
<!-- Reference | Look it up | Terms with an everyday image -->
| Term | Meaning | Image |
|---|---|---|
| Gateway | server that holds the sockets of phones | the doorman, not the archive |
| Half-open connection | one side is gone, the other doesn't know | talking after the call dropped |
| Mailbox | rows that wait for one device | a post office box, emptied on pickup |
| Client message ID | random number made before the first send | the tracking number on a parcel |
| Cumulative ACK | "I have everything up to 882" | a bookmark |
| Fan-out | one message becomes many deliveries | a photocopier |
| Sender key | one key per sender and group | a key cut once for every neighbor |
| Jitter | random part of a waiting time | not everyone leaves the stadium at once |

<a id="rf-25"></a>
## `RF-25` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | "How WhatsApp Grew to Nearly 500 Million Users, 11,000 cores, and 70 Million Messages a Second", *High Scalability*, 31 March 2014. Notes of Rick Reed's talk "That's 'Billion' with a 'B'", Erlang Factory 2014 [link](https://highscalability.com/how-whatsapp-grew-to-nearly-500-million-users-11000-cores-an/) | `read` |
| <a id="r2"></a>2 | WhatsApp, "Communities Now Available!", 2022 [link](https://blog.whatsapp.com/communities-now-available) | `read` |
| <a id="r3"></a>3 | Vantage, "r7g.4xlarge pricing and specs", opened December 2026 [link](https://instances.vantage.sh/aws/ec2/r7g.4xlarge) | `read` |
| <a id="r4"></a>4 | WhatsApp, "1 million is so 2011", January 2012 [link](https://blog.whatsapp.com/1-million-is-so-2011) | `read` |
| <a id="r5"></a>5 | Fette, Melnikov, "The WebSocket Protocol", RFC 6455, 2011 (frame header sizes) [link](https://www.rfc-editor.org/rfc/rfc6455.txt) | `lit` |
| <a id="r6"></a>6 | Rescorla, "The Transport Layer Security (TLS) Protocol Version 1.3", RFC 8446, 2018 (record overhead) [link](https://www.rfc-editor.org/rfc/rfc8446.txt) | `lit` |
| <a id="r7"></a>7 | Signal, "The Double Ratchet Algorithm" (message header with ratchet key and two counters) [link](https://signal.org/docs/specifications/doubleratchet/) | `lit` |
| <a id="r8"></a>8 | Linux manual, `tcp(7)`: keepalive time, probes and interval [link](https://man7.org/linux/man-pages/man7/tcp.7.html) | `read` |
| <a id="r9"></a>9 | Linux kernel documentation, "IP Sysctl": `tcp_retries2` [link](https://docs.kernel.org/networking/ip-sysctl.html) | `read` |
| <a id="r10"></a>10 | Junxian Huang, dissertation, University of Michigan, 2013: LTE tail of 11.576 s at 1,060 mW [link](https://web.eecs.umich.edu/~zmao/Papers/Thesis/JunxianHuangThesis2013.pdf) | `read` |
| <a id="r11"></a>11 | Wang, Qian, Xu, Mao, Zhang, "An Untold Story of Middleboxes in Cellular Networks", SIGCOMM 2011, table 5 [link](https://web.eecs.umich.edu/~zmao/Papers/netpiculet.pdf) | `read` |
| <a id="r12"></a>12 | Guha et al., "NAT Behavioral Requirements for TCP", RFC 5382, 2008, REQ-5 [link](https://www.rfc-editor.org/rfc/rfc5382.txt) | `read` |
| <a id="r13"></a>13 | Apple, "Generating a remote notification" [link](https://developer.apple.com/tutorials/data/documentation/usernotifications/generating-a-remote-notification.json) | `read` |
| <a id="r14"></a>14 | Google, "Firebase Cloud Messaging message types" [link](https://firebase.google.com/docs/cloud-messaging/customize-messages/set-message-type) | `read` |
| <a id="r15"></a>15 | Apple, "Sending notification requests to APNs" [link](https://developer.apple.com/tutorials/data/documentation/usernotifications/sending-notification-requests-to-apns.json) | `read` |
| <a id="r16"></a>16 | Google, "Non-collapsible and collapsible messages" [link](https://firebase.google.com/docs/cloud-messaging/customize-messages/collapsible-message-types) | `read` |
| <a id="r17"></a>17 | Google, "Set the lifespan of a message" [link](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan) | `read` |
| <a id="r18"></a>18 | Google, "Set the priority of a message" [link](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-priority) | `read` |
| <a id="r19"></a>19 | Apple, "Pushing background updates to your App" [link](https://developer.apple.com/tutorials/data/documentation/usernotifications/pushing-background-updates-to-your-app.json) | `read` |
| <a id="r20"></a>20 | WhatsApp, "Privacy Policy", section on undelivered messages [link](https://www.whatsapp.com/legal/privacy-policy) | `read` |
| <a id="r21"></a>21 | Discord, "How Discord Scaled Elixir to 5,000,000 Concurrent Users", 2017 [link](https://discord.com/blog/how-discord-scaled-elixir-to-5-000-000-concurrent-users) | `read` |
| <a id="r22"></a>22 | Meta, "How WhatsApp enables multi-device capability", 14 July 2021 [link](https://engineering.fb.com/2021/07/14/security/whatsapp-multi-device/) | `read` |
| <a id="r23"></a>23 | WhatsApp, "Encryption Overview", version 10, 30 October 2026 [link](https://www.whatsapp.com/security/WhatsApp-Security-Whitepaper.pdf) | `read` |
| <a id="r24"></a>24 | Slack, "Real-time Messaging", 2023 [link](https://slack.engineering/real-time-messaging/) | `read` |
| <a id="r25"></a>25 | Meta, "More details about the October 4 outage", 5 October 2021 [link](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/) | `read` |
| <a id="r26"></a>26 | Cloudflare, "Understanding How Facebook Disappeared from the Internet", October 2021 [link](https://blog.cloudflare.com/october-2021-facebook-outage/) | `read` |
| <a id="r27"></a>27 | Pavel Durov, Telegram channel, message 170, October 2021 [link](https://t.me/s/durov/170) | `read` |
| <a id="r28"></a>28 | Facebook, "Building Mobile-First Infrastructure for Messenger", 9 October 2014 [link](https://engineering.fb.com/2014/10/09/production-engineering/building-mobile-first-infrastructure-for-messenger/) | `read` |
| <a id="r29"></a>29 | Discord, "How Discord Stores Trillions of Messages", 2023 [link](https://discord.com/blog/how-discord-stores-trillions-of-messages) | `read` |
