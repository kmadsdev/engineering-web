<!-- NW-11.42 | deep | M -->
# Sockets & Ports
`NW-11.42` [Networking](../../README.md) › Transport › TCP · about 61 minutes

Many programs on one computer talk to many other computers at the same time, and every piece of data has to reach the right one. Two things make that work: the port, a number that travels in each message, and the socket, a record that the computer keeps for each conversation. They decide which program gets an answer, why a restarted server says "address already in use", and why a busy machine can fail while it's nearly idle. After this page you can follow one message to its program, say which limit refuses the next connection, and you have built a socket table of your own.

**Needs**: [Packet Encapsulation](../../network-models/packet-encapsulation/README.md), [Three-Way Handshake](../three-way-handshake/README.md). **Leads to**: [UDP](../../udp-quic/udp/README.md), [Connection States & TIME_WAIT](../connection-states-time-wait/README.md), [I/O Multiplexing (select, epoll, kqueue)](../../../operating-systems-virtualization/input-output/io-multiplexing/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Checkers by Postcard</a></td><td>How one card finds its board among 300</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Miriam's Numbers</a></td><td>Why Miriam can't write any more while Ansgar has plenty of room</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Socket & Port</a></td><td>The same labels inside every phone, laptop and server</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Socket Calls -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Socket Calls</h3>
    <h8>Four calls for a server</h8></td>
    <td nowrap><code>SO-04</code></td><td><a href="#so-04">socket, bind, listen & accept</a></td><td>What a server gets for each connection, and what stays shared</td></tr>
    <tr><td nowrap><code>SO-05</code></td><td><a href="#so-05">bind & SO_REUSEADDR</a></td><td>When an address is refused, and why a restart fails</td></tr>
    <tr><td nowrap><code>SO-06</code></td><td><a href="#so-06">UDP Sockets</a></td><td>One socket for all peers, and what connect does without a connection</td></tr>
    <!-- Ports -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Ports</h3>
    <h8>Who chooses the number</h8></td>
    <td nowrap><code>PO-07</code></td><td><a href="#po-07">Port Ranges</a></td><td>Which numbers are agreed on, and why 443 needs a right that 8443 doesn't</td></tr>
    <tr><td nowrap><code>PO-08</code></td><td><a href="#po-08">Ephemeral Ports</a></td><td>Which number the client gets, and when it's free again</td></tr>
    <tr><td nowrap><code>PO-09</code></td><td><a href="#po-09">65,535-Connection Myth</a></td><td>Why a server's port isn't used up by its connections</td></tr>
    <tr><td nowrap><code>PO-10</code></td><td><a href="#po-10">SO_REUSEPORT</a></td><td>How several processes listen on one port, and what gets worse</td></tr>
    <!-- Diagnosis -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Diagnosis</h3>
    <h8>See the table</h8></td>
    <td nowrap><code>DI-11</code></td><td><a href="#di-11">ss & netstat</a></td><td>How to read the kernel's list of sockets</td></tr>
    <tr><td nowrap><code>DI-12</code></td><td><a href="#di-12">EADDRINUSE & EADDRNOTAVAIL</a></td><td>Two messages that sound the same, and which side each one blames</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 23 minutes</td></tr>
    <!-- Lookup -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Lookup</h3>
    <h8>From four numbers to a program</h8></td>
    <td nowrap><code>LO-13</code></td><td><a href="#lo-13">Segment Lookup</a></td><td>Three segments, three ways through the table, step by step</td></tr>
    <tr><td nowrap><code>LO-14</code></td><td><a href="#lo-14">Established Hash Table</a></td><td>The bytes, the hash, the slot, and what a million sockets cost</td></tr>
    <!-- Port Stock -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Port Stock</h3>
    <h8>How the numbers run out</h8></td>
    <td nowrap><code>PC-15</code></td><td><a href="#pc-15">connect Port Search</a></td><td>How connect picks a free port, and why the second half is slow</td></tr>
    <tr><td nowrap><code>PC-16</code></td><td><a href="#pc-16">Bind Before Connect</a></td><td>How one early call turns a limit per destination into one for all</td></tr>
    <tr><td nowrap><code>PC-17</code></td><td><a href="#pc-17">Port Exhaustion</a></td><td>Why a proxy fails at 470 connections a second, and which cure is enough</td></tr>
    <!-- Capacity -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Capacity</h3>
    <h8>What ends first</h8></td>
    <td nowrap><code>CA-18</code></td><td><a href="#ca-18">Connection Limits & Memory</a></td><td>Which limit refuses the next connection, and what a million connections cost</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What broke</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Lichess: 64,512 Connections</a></td><td>How a chess site used up the ports between its own machines</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Heroku: The Call That Nobody Wrote (2016)</a></td><td>Why a client got "address already in use" far below every limit</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Bluesky: The Spiral of Resting Ports (2026)</a></td><td>How a few large requests a second took half of the users offline</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, five steps</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">A Socket Table</a></td><td>Boards, desks, tickets, and what happens with three numbers</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Numbers with a Rest</a></td><td>Run out of ports in 30 seconds, without waiting for them</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Real Sockets</a></td><td>Ask your own kernel, and let two programs share a port</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Five questions, from arithmetic to a surprise on the Mac</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Seven beliefs, and what's true</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Socket Errors & Glossary</a></td><td>What each refusal says about the limit behind it, and the words in one line each</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A lighthouse, a mail boat and 300 checkers boards. No computer needed.

<a id="id-01"></a>
## `ID-01` Checkers by Postcard
<!-- The Idea | A scene | How one card finds its board among 300 -->
Ansgar keeps a lighthouse and plays checkers by postcard with half the world. On his shelves stand 300 boards, each with a game that isn't finished. Players write to him at desk 443, that's the address for checkers. His helper Jorid takes the mail from the boat and looks after the shelves. Ansgar only thinks about the moves.

![Old photo of a man with a dark cap and a white beard. He stands at a high wooden stand in front of a white lighthouse and a long low house](./figures/lighthouse-1902.jpg)
*Figure 1: The lighthouse keeper M. J. Rooksby at Bustard Head in Queensland, 1902. Everything from outside has to come by post. Photo: unknown author, [public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Lighthouse_keeper,_M._J._Rooksby_at_Bustard_Head,_Queensland,_1902.jpg).*

A card arrives: "From the club in Turin, our game 12. To Ansgar, desk 443. I move from 22 to 18." On which board does Jorid make this move?

At first the labels on the boards had only three parts: who plays, against whom, at which desk. That went well until Miriam in Cork started a second game.

![Three pictures. Miriam starts game 4 and Jorid writes a label with Miriam, Cork and desk 443. Miriam starts game 5, and a second board gets the same label. A card says Cork, 22 to 18, and Jorid doesn't know which board is meant](./figures/three-parts.svg)
*Figure 2: With three parts on the label, two games with the same person can't be told apart.*

So every player now numbers their games, and the label has four parts: **the player's place, the player's game number, Ansgar's place, the desk**. Miriam plays games 4, 5 and 6 with him at the same time. The desk is 443 on all three labels, and that's no problem at all. The labels only have to differ somewhere.

Boards are heavy, so Ansgar doesn't go to the shelves. Jorid gives him a numbered ticket for each thing that she looks after. Ticket 3 is the desk itself, 4, 5 and 6 are Miriam's games, 7 is the game with Turin. "Anything new on 7?" is all he has to ask.

![Three pictures. A move from Turin, game 12, finds its label and ticket 7. A card from Bergen asks for a new game and gets a new label and ticket 8. A move for Turin's game 99 finds no label, and Jorid replies that there is no such game](./figures/three-cards.svg)
*Figure 3: Jorid can do three things with a card: put it on its board, set up a new board, or send back "no such game".*

A card that asks "shall we play?" goes to the desk. Jorid sets up a board, writes its label, and the desk is free again for the next one. How many games can Ansgar play at desk 443? As many as fit on his shelves.

<a id="id-02"></a>
## `ID-02` Miriam's Numbers
<!-- The Idea |  | Why Miriam can't write any more while Ansgar has plenty of room -->
Miriam runs the checkers club in Cork, and all members send their cards through her. For the number of a game she has 30 stamps, from 1 to 30. While a game is running, its stamp is taken.

When a game is over, she doesn't use its number again at once. Mail can be slow. If an old card from the last game 7 turned up in a new game 7, somebody would make a move that nobody wanted. So whoever ends a game lets its number rest for 60 days, and that's nearly always Miriam.

This winter her members discover puzzles: one card with a question, one card with the answer, and the game is over on the same day. They want one new puzzle every day, all from Ansgar's desk 443.

![Three pictures. On day 1 Miriam has 30 free numbers. On day 30 she takes the last one, and 29 are resting. On day 31 all 30 rest and she can't write to Ansgar, whose shelves are nearly empty](./figures/numbers.svg)
*Figure 4: No game is running, Ansgar has nothing to do, and still no new game can start.*

30 numbers and 60 days of rest allow 30 new games in 60 days, one every two days. Her members want twice as many. From day 31 to day 60 she has to say no, and Ansgar never hears about it.

There are two good ways out, and neither needs new stamps. First: Ansgar opens a second desk, 444, for puzzles. Number 7 can then be in use once toward 443 and once toward 444, because the labels differ. Second: Miriam doesn't end the game. She keeps game 7 and sends each new puzzle as another round of it.

![Two pictures. Number 7 is busy with Ansgar's desk 443, but Miriam can use it for desk 444 or for Turin. Or she keeps game 7 open and asks for another round, so one number is enough for 60 days](./figures/numbers-cure.svg)
*Figure 5: A number is taken only toward one desk. And a game that isn't ended needs no rest.*

<a id="id-03"></a>
## `ID-03` Socket & Port
<!-- The Idea |  | The same labels inside every phone, laptop and server -->
A computer on the internet has the same problem. A phone has a dozen apps that wait for answers, a server talks to thousands of phones, and all data arrives through one cable or one antenna. So the operating system does what Jorid does: it keeps a board for each conversation, with a label of four parts, and puts every message that arrives onto the right one.

![Drawing. Three messages arrive at a server. The move for Turin's game goes to Turin's record, the question from Bergen to the desk for new ones, the move for no game is sent back. The website's program on the right holds tickets for the record and the desk](./figures/computer.svg)
*Figure 6: The same three cards as in the last picture with Jorid. The program only hears of what has a ticket.*

| Word | At the lighthouse | What it means |
|---|---|---|
| Connection | a game | a conversation between two programs, in which everything arrives in order |
| IP address | the place: Turin, Cork | the number of a computer in the network |
| Port | the desk, or the number of a game | a number from 0 to 65,535 that each side of a connection has |
| Socket | a board with its label | the record that a computer keeps for one conversation: the label and what has arrived |
| Listening socket | the desk that takes "shall we play?" | a socket that carries no conversation, it only starts new ones |
| Kernel | Jorid | the core of the operating system, which handles the messages for all programs |
| Descriptor | a ticket | the small number with which a program names one of its sockets |
| Ephemeral port | one of Miriam's 30 numbers | a port that the kernel lends to the side that starts a connection |
| Rest time | the 60 days after a game | the pause after the end, in which the same label isn't used again |

Ansgar is the program, for example the one that runs a website. A postcard is one small message on the network, the shelves are the computer's memory, and Miriam is a computer that starts conversations.

**Where the picture stops being true.** Jorid needs a minute for a card, a kernel finds the right one of a million sockets in less than a millionth of a second. The rest is 60 seconds on a Linux server, not 60 days. Miriam picks her numbers herself, but a program usually leaves that to its kernel, which has many thousands of them and not 30. And before the first move, two computers exchange three short messages, so that each knows that the other can hear it.

**Where you've met it.** You open the same website in two tabs, and each tab gets its own pages: same server, same port 443, two different numbers on your side. Programmers often type an address that ends in a number, such as 3000: that's the desk they chose for their program. And if an app says that a "port is already in use", somebody else sits at that desk.

**In one breath.** A computer finds the right conversation by four things together: both addresses and both port numbers. That's why one port on a server is enough for a million visitors, as long as there's memory for their records. The side that starts the conversations has to lend each one a number of its own, and these can run out while everybody is idle.

How does a program get such a socket, who chooses the numbers, and how do you see them?

# Level 2: How it works
The lighthouse becomes a web server with a million visitors, and Ansgar becomes the program on it. The desk is still 443. Miriam comes back later as a machine that passes requests on.

A few words that this level needs:

- **Server and client**: the server waits for connections, the client starts them. Both words mean the program, and often its computer too.
- **TCP** is the set of rules for a connection. It numbers all data, repeats what gets lost and delivers in order. **UDP** sends single messages without a connection.
- **Segment**: one packet of TCP. Its first four bytes are the two ports, and the addresses stand in the wrapping around it.
- **SYN**: the segment that asks for a new connection, "shall we play?". An **ACK** says "I got that", so the answer to a SYN is the SYN-ACK. **RST**, reset, means "no such game".
- **TIME_WAIT**: the name of the rest time. It lasts 60 s on Linux.
- **Four-tuple**: source address, source port, destination address, destination port. The label.
- **Descriptor**: a program starts with 0, 1 and 2 (input, output, errors), so its first socket is usually 3.
- **Loopback**: the address 127.0.0.1, with which a computer talks to itself.
- **Core and thread**: a core is the part of the processor that runs programs, one at a time. A thread is one line of work inside a program.
- **Hash**: a number computed from some data that looks random, but is always the same for the same data. It says where in a table to look, so that nobody has to read all entries.
- **Root**: the user of a Unix system who may do everything.
- **Proxy**: a program that accepts requests and passes them on to another server, the **backend**. It's a server on one side and a client on the other.
- **µs**: a microsecond, a millionth of a second.

![Drawing. Other computers send segments to the network card. Data goes to the connection sockets and a SYN to the listening socket, both inside the kernel. The web server program on the right holds tickets 3 to 7 for them](./figures/parts.svg)
*Figure 7: The program never sees a segment. It has tickets, and the kernel has the sockets.*

One visitor goes this way:

1. The server program asks for a socket, binds it to port 443 and says "listen". It has descriptor 3.
2. Turin's computer sends a SYN from 192.0.2.10, port 51000, to 198.51.100.80, port 443.
3. The server's kernel finds the listening socket, and the two kernels finish the greeting among themselves.
4. The kernel creates a second socket with the full label. The program calls `accept` and gets descriptor 7 for it.
5. From now on every segment with these four numbers lands in the queue of this socket, and `read(7)` fetches the data.
6. When both sides have closed, the side that closed first keeps the label for 60 more seconds.

## Reference server
| Parameter | Value | Origin |
|---|---|---|
| Server | 198.51.100.80, listens on port 443 of all its addresses | set |
| Turin, game 12 | 192.0.2.10, port 51000, descriptor 7 | set |
| Miriam, games 4 to 6 | 192.0.2.33, ports 40004 to 40006, descriptors 4 to 6 | set |
| Connections | 1,000,000 from 50,000 client addresses, 20 per address | set |
| Machine | Linux 6.18 with default settings, 256 GiB of memory | set |
| Ports for outgoing connections | 32768 to 60999 = 28,232 toward each destination | [[4]](#r4), calc |
| TIME_WAIT | 60 s | a constant in Linux [[3]](#r3) |
| Proxy | 10.30.0.5, forwards 1,000 requests a second to a backend at 10.30.0.17, port 8080, which works 5 ms on each | set |
| Measurements | Apple M1 Max with macOS 27.3, loopback | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="so-04"></a>
## `SO-04` socket, bind, listen & accept
<!-- Socket Calls | Four calls for a server | What a server gets for each connection, and what stays shared -->
A server needs one socket for the desk and one more for every visitor. Four calls make them, and the client needs only two.

```mermaid
sequenceDiagram
    participant C as Client program
    participant CK as Client's kernel
    participant SK as Server's kernel
    participant S as Server program
    S->>SK: socket, bind 443, listen
    SK-->>S: descriptor 3
    C->>CK: socket, connect
    CK->>SK: SYN from port 51000
    SK->>CK: SYN-ACK
    CK->>SK: ACK
    CK-->>C: connected
    S->>SK: accept(3)
    SK-->>S: descriptor 7
```
*Figure 8: The client is connected before the server program has called accept. The kernels do the greeting alone.*

| Call | What it does | At the lighthouse |
|---|---|---|
| `socket` | makes an empty socket and returns its descriptor | an empty board |
| `bind` | gives it an address and a port of this computer | "this is desk 443" |
| `listen` | turns it into a listening socket with a queue | "new players, please come here" |
| `accept` | takes a finished connection from the queue and returns a **new** descriptor | the ticket for a new board |
| `connect` | sends the SYN and waits for the answer | "shall we play?" |

A listening socket never carries data. The new socket has the same local address and port, and the listener itself doesn't change [[23]](#r23). A client can be connected to a program that's asleep, because the queue is the kernel's. How long this queue may grow is told in [Three-Way Handshake](../three-way-handshake/README.md).

- **A trap**: the number of descriptors per program is limited. If none is left, `accept` fails with the error `EMFILE`, "too many open files", and the connection stays in the queue. A program that waits for "somebody is at the desk" is then woken at once, fails again, is woken again, and keeps a whole core busy with nothing.
- **Many sockets, one thread**: a program doesn't need a thread per visitor. How one thread serves thousands of descriptors is told in [Event Loop](../../../low-level-design/execution-models/event-loop/README.md).

<a id="so-05"></a>
## `SO-05` bind & SO_REUSEADDR
<!-- Socket Calls |  | When an address is refused, and why a restart fails -->
Two desks with the same number in the same house can't work: who would get the card? So `bind` refuses with `EADDRINUSE`, "address already in use", if another socket could claim the same segments.

A computer can have several addresses. 127.0.0.1 is reachable only from the computer itself. The special address 0.0.0.0, the **wildcard**, means "all addresses of this computer". A test server on 0.0.0.0 can be reached by everybody in the same café, so bind it to 127.0.0.1.

| Already there | New `bind` | Result on Linux |
|---|---|---|
| listener on 0.0.0.0:443 | 198.51.100.80:443 | refused |
| listener on 198.51.100.80:443 | 203.0.113.5:443, another address of the same machine | allowed |
| old connections of port 443 in TIME_WAIT, no listener | 0.0.0.0:443 | refused, unless the old server and the new one both set `SO_REUSEADDR` |
| free ports are left | any address, port 0 | the kernel chooses one of them |
| every port of the range is taken | any address, port 0 | refused, more in [PC-16](#pc-16) |

The third row is the classic failed restart. The program is gone, but its closed connections still rest for up to 60 s. The option `SO_REUSEADDR` allows the new `bind` unless a socket is actively listening there [[13]](#r13). On Linux the old server must have set it too, because its connections inherit it and the kernel looks at both sides [[10]](#r10). If you add the option only now, it helps from the next restart on. macOS is content with the new one. Every server should set it before `bind`. It's safe, because the resting labels are complete, and a new desk doesn't touch them.

- **Two listeners on the same address and port** are refused on both systems, also with `SO_REUSEADDR`. That needs [`SO_REUSEPORT`](#po-10) on each of them.
- **UDP has no listeners**, so the protection is gone: on Linux two programs may bind the same UDP address and port if both set `SO_REUSEADDR` [[39]](#r39). macOS refuses that and wants `SO_REUSEPORT` (tried on the machine of this page).
- **On a Mac the first row is different.** With `SO_REUSEADDR` a second server may bind 127.0.0.1:3000 while another one listens on 0.0.0.0:3000. The browser then talks to the more exact one, and you edit the wrong program for an hour. Exercise 5 of [BY-25](#by-25) shows it.

<a id="so-06"></a>
## `SO-06` UDP Sockets
<!-- Socket Calls |  | One socket for all peers, and what connect does without a connection -->
UDP is a letter box and not a game: there's no board per player. A server needs one socket for all its clients. The kernel finds it by destination address and port, and the program reads the sender's address with each message.

| | TCP server | UDP server | UDP socket after `connect` |
|---|---|---|---|
| Sockets for 1,000,000 peers | 1,000,001 | 1 | 1 per peer |
| Found by | four numbers | destination address and port | four numbers |
| Packets sent by `connect` | SYN | none | none |

`connect` on a UDP socket only stores the peer. From then on the socket receives messages from this address alone [[24]](#r24), and a later call can report the error that an earlier packet caused [[25]](#r25). [UDP](../../udp-quic/udp/README.md) shows what that error means.

TCP port 443 and UDP port 443 are two different desks, because each protocol has its own table. That's how one server offers the older versions of HTTP over TCP and HTTP/3 over UDP on the same number.

<a id="po-07"></a>
## `PO-07` Port Ranges
<!-- Ports | Who chooses the number | Which numbers are agreed on, and why 443 needs a right that 8443 doesn't -->
The client has to know the server's port before it can say a word. So the well-known numbers are written down in a public list, and the rest is free to use.

| Range | Name | Ports | Examples |
|---|---|---:|---|
| 0 to 1023 | system ports | 1,024 | 22 remote login (SSH), 53 names (DNS), 80 HTTP, 443 HTTPS |
| 1024 to 49151 | user ports | 48,128 | 5432 PostgreSQL, 6379 Redis, 8080 often used for a second web server |
| 49152 to 65535 | dynamic ports, never assigned | 16,384 | whatever a client is lent |

The ranges come from RFC 6335 [[11]](#r11), a public rule book of the internet, and the numbers from the list of IANA, the office that hands them out [[37]](#r37). An assigned port is an agreement and no check: nothing stops a program from speaking SSH on 443.

**Ports below 1024 need a right.** On the shared Unix computers of old, no student should be able to pose as the mail server. Linux still has the rule, and there are several ways to listen on 443 without running as root:

| Way | What it does |
|---|---|
| start as root, `bind`, then give up the rights | the way of classic web servers |
| `CAP_NET_BIND_SERVICE` | Linux cuts the power of root into single rights. This one allows low ports, for one program |
| `net.ipv4.ip_unprivileged_port_start = 443` | moves the border, for one network namespace (a separate set of addresses and ports, such as a container has). It must not overlap the range of ephemeral ports [[8]](#r8) |
| a parent opens the socket and passes the descriptor on | the service itself never needs the right |
| listen on 8443 and let a load balancer own 443 | the usual way in a cluster |

macOS 27.3 lets an ordinary user bind 0.0.0.0:443 but refuses 127.0.0.1:443, tried on the machine of this page.

<a id="po-08"></a>
## `PO-08` Ephemeral Ports
<!-- Ports |  | Which number the client gets, and when it's free again -->
Miriam's 30 numbers are the ephemeral ports. A client that calls `connect` doesn't care about its own port, so the kernel lends it one for the life of the connection.

| System | Range | Ports | Rest after the end | Ports / rest (**calc**) |
|---|---|---:|---:|---:|
| Linux 6.18 | 32768 to 60999 [[4]](#r4) | 28,232 | 60 s [[3]](#r3) | 470 a second |
| macOS 27.3 | 49152 to 65535 | 16,384 | 30 s | 546 a second |

The Linux row comes from the source code. The range of the Mac was read from the machine, and its rest is twice the setting `net.inet.tcp.msl`, which says 15,000 ms. Tried once with a server that closed first: its port could be bound again after 31 s. The last column is the most new connections a second toward one destination, if each one ends at once and the client closes first.

- **The stock counts per destination.** Port 40004 can be in use toward one server and still be lent for a connection to another one. Only the whole four-tuple has to be new.
- **The port should be hard to guess.** An attacker who can't see the traffic must know all four numbers to disturb it [[12]](#r12), and three of them are often public. So the kernel starts its search at a secret point in the range.
- **After the end it rests.** The side that closes first keeps the four-tuple in TIME_WAIT. The other side is free at once. Why that rest exists, and what can go wrong with it, is told in [Connection States & TIME_WAIT](../connection-states-time-wait/README.md).

A small calculation says whether you'll ever have a problem: `new connections a second to one destination × (life + 60 s)` has to stay below the stock. With 100 a second that live 1 s, it's 100 × 61 = 6,100 of 28,232. With 1,000 a second it's 61,000, and that doesn't fit.

<a id="po-09"></a>
## `PO-09` 65,535-Connection Myth
<!-- Ports |  | Why a server's port isn't used up by its connections -->
"A port has 16 bits, so a server can hold 65,535 connections." Many engineers believe it, and it's wrong. Accepting a connection uses no new port on the server. All million sockets of the reference server have the local port 443, as all of Miriam's boards have the same desk.

The belief fits an older machine. There every line really ends in a hole, and a cord in the hole blocks it for everybody else.

![A black telephone switchboard with rows of small holes and lamps. Six red cords lead from the desk into some of the holes. A telephone receiver lies on the desk](./figures/switchboard.jpg)
*Figure 9: A manual telephone switchboard, Western Electric 551-A. Look at the red cords: each one occupies its hole for the whole call. A port isn't such a hole. It's one of four numbers on a label. Photo: Chris Woodrich, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Western_Electric_551-A_manual_telephone_switchboard,_EMS_Museum,_Heritage_Village,_Kingsville,_Ontario,_2026-10-04.jpg). Scaled down.*

| What's fixed | What can vary | Largest number of labels (**calc**) |
|---|---|---:|
| server address and port | client address and port | 2³² × 65,535 = 2.8 × 10¹⁴ |
| both addresses, server port | client port | 65,535 |
| the same, Linux client with default ports | client port from 32768 to 60999 | 28,232 |

So the number is a real limit, but of **one client address toward one server address and port**. The program [`tuples.py`](tuples.py) shows it with real connections. It gives the client 1,000 ports, 20000 to 20999, and dials until something refuses. Client and server live in one process, so each connection takes two descriptors.

```text
$ python3 tuples.py
listener A, 256 descriptors         125 new   125 open  EMFILE
listener A, 8192 descriptors       1000 new  1000 open  all 1000 ports used
listener A, port 20000 again          0 new  1000 open  EADDRINUSE
listener B, another port           1000 new  2000 open  all 1000 ports used
listener C, another address ::1    1000 new  3000 open  all 1000 ports used
```

1. **Descriptors ended first.** The limit was 256. Three were standard input, output and errors, three were listeners, and the other 250 made 125 connections.
2. **Then the ports ended.** With more descriptors, 1,000 ports gave exactly 1,000 connections to listener A. Port 20000 a second time was refused, because that label exists.
3. **Another listener gave 1,000 more**, with the same client ports. The destination port differs, so all labels are new.
4. **Another address did it again.** At the end each client port is in use three times.

- **Where the limit does bite**: many clients behind one public address. A mobile network puts thousands of phones behind one address, and they share its ports toward your server. The box that rewrites their addresses is explained in [Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md).
- **And in a load test**: one test machine with one address stops at 28,232 open connections to one target. It has measured itself.

<a id="po-10"></a>
## `PO-10` SO_REUSEPORT
<!-- Ports |  | How several processes listen on one port, and what gets worse -->
One listener has one queue, and all worker processes take from it. Since Linux 3.9 several sockets can bind the same address and port, if each sets `SO_REUSEPORT` before `bind` and all belong to the same user [[13]](#r13). Each has its own queue, and the kernel chooses by a hash of the four-tuple.

| | One shared listener | One listener per worker |
|---|---|---|
| Who gets the next connection | a worker that's awake | fixed by the hash |
| Load in Cloudflare's test of the web server NGINX | one worker takes most | busiest 13.2 % of a core, least busy 9.3 % [[20]](#r20) |
| One worker is stuck for 100 ms | the others take over | its new connections wait up to 100 ms |
| A worker ends | the queue stays | connections in its queue are aborted, unless `tcp_migrate_req` is on [[8]](#r8) |

It's one line for all cashiers against one line per cashier. With one per cashier you can stand behind the customer who counts coins. Take `SO_REUSEPORT` if a single queue has become the bottleneck, and keep the shared listener if some requests are slow.

The names are easy to mix up. `SO_REUSEADDR` is for a restart: one server after the other. `SO_REUSEPORT` is for sharing: several at the same time. And on macOS sharing doesn't balance, as step 5 of [BY-24](#by-24) shows.

<a id="di-11"></a>
## `DI-11` ss & netstat
<!-- Diagnosis | See the table | How to read the kernel's list of sockets -->
You can look at Jorid's shelves. On Linux the command is `ss`, on macOS `netstat`. `lsof` runs on both, but it lists descriptors, so it never shows a resting connection. The Linux commands on this page come from the manuals and weren't run here. For the reference server `ss -tan` (TCP, all states, numbers instead of names) has lines of this form. It's written with the values of this page and not copied from a machine:

```text
State      Recv-Q  Send-Q     Local Address:Port      Peer Address:Port
LISTEN     0       4096             0.0.0.0:443            0.0.0.0:*          the desk
ESTAB      0       0          198.51.100.80:443         192.0.2.33:40004      Miriam, game 4
ESTAB      0       0          198.51.100.80:443         192.0.2.33:40005      Miriam, game 5
ESTAB      0       0          198.51.100.80:443         192.0.2.33:40006      Miriam, game 6
ESTAB      8       0          198.51.100.80:443         192.0.2.10:51000      Turin, game 12
```

| Column | In a connection | In the line of a listener [[30]](#r30) |
|---|---|---|
| `Recv-Q` | bytes that have arrived and that the program hasn't read | finished connections that wait for `accept` |
| `Send-Q` | bytes that the other side hasn't confirmed yet | the most that may wait |
| `Local`, `Peer` | the four numbers | address and port of the desk, no peer |

Turin's 8 bytes are the text `22 to 18`. A `Recv-Q` that stays above zero says that the program is slow, and the network isn't. A `Send-Q` that stays high points to the network or to the other side.

The real thing, on the Mac of this page. [`table.py`](build/table.py) opens three connections to itself, accepts only two of them, and sends 8 bytes that nobody reads. Then it asks `lsof`, which lists the descriptors of a program, for its own sockets:

```text
$ python3 table.py
descriptor  3  127.0.0.1:60299                    LISTEN       0 bytes unread
descriptor  4  127.0.0.1:60300->127.0.0.1:60299   ESTABLISHED  0 bytes unread
descriptor  5  127.0.0.1:60301->127.0.0.1:60299   ESTABLISHED  0 bytes unread
descriptor  6  127.0.0.1:60302->127.0.0.1:60299   ESTABLISHED  0 bytes unread
descriptor  7  127.0.0.1:60299->127.0.0.1:60300   ESTABLISHED  8 bytes unread
descriptor  8  127.0.0.1:60299->127.0.0.1:60301   ESTABLISHED  0 bytes unread
```

Descriptor 3 is the desk, 4 to 6 are the three players, 7 and 8 the two boards. Here both sides of each game live in one program, so most labels appear twice, once from each end. The 8 bytes wait at 7. The player at 6 has a connection too, but its other end is missing: the kernel has finished the greeting, and the program never called `accept`, so there's a board without a ticket. (The ports are other ones each time.)

- **Who owns a port?** `ss -ltnp` on Linux (as root, to see the programs of others), `lsof -nP -iTCP:3000 -sTCP:LISTEN` on macOS.
- **How many rest?** `ss -Htan state time-wait | wc -l` on Linux (`-H` leaves out the title line), `netstat -anp tcp | grep -c TIME_WAIT` on macOS.

<a id="di-12"></a>
## `DI-12` EADDRINUSE & EADDRNOTAVAIL
<!-- Diagnosis |  | Two messages that sound the same, and which side each one blames -->
"Address already in use" and "Cannot assign requested address" sound like the same trouble, and they send people to the wrong machine for hours. The first question is which call failed.

```mermaid
flowchart TB
    A["Which call<br/>failed?"] --> B["bind"]
    A --> C["connect"]
    B --> D["Address already in use,<br/>with a port like 443"]
    B --> G["Address already in use,<br/>with port 0"]
    B --> E["Cannot assign<br/>requested address"]
    C --> F["Cannot assign<br/>requested address"]
    D --> D1["A listener has it, or<br/>old connections rest:<br/>ss -ltnp, then<br/>SO_REUSEADDR"]
    E --> E1["The address isn't one of<br/>this computer: ip addr"]
    F --> F1["No free port to this<br/>destination: count<br/>TIME-WAIT. Or: you<br/>chose the port, and<br/>the label exists"]
    G --> G1["No port is free for<br/>all destinations:<br/>IP_BIND_ADDRESS_<br/>NO_PORT"]
```
*Figure 10: The same message means something else in another call. This is Linux. On macOS a `connect` for a label that exists says "address already in use".*

- **A client can also fail in `bind`**, if it reserves its port before it calls `connect`. Then the stock that has run out shows up as "address already in use", in a program that is acting as a client. Two of the three real cases on this page looked like that ([PC-16](#pc-16)).
- **It can hit any program on the machine.** A colleague at Cloudflare was logged in to a server over SSH, typed `ssh 127.0.0.1` there, and got "Cannot assign requested address" [[16]](#r16).
- **It's local.** With all of them, no packet has left the computer. The other side's log is empty, and a look at the backend's processor explains nothing.

That's how it works from outside. What does the kernel do in the microsecond in which it finds one socket among a million, and what exactly happens when the numbers run out?

# Level 3: Under the hood
Jorid's shelves as a data structure, Miriam's numbers as an algorithm, and three companies that ran out of something.

| Machine or setting | Value | Origin |
|---|---|---|
| Established table | 524,288 slots, a list of sockets in each | calc in [LO-14](#lo-14) |
| Read from memory that no cache holds | 100 ns = 0.1 µs | typ |
| Hash of the four numbers | 0.02 µs | set |
| Work of TCP on one segment, wake-up of a sleeping program, `read` | 0.7, 4 and 0.5 µs | set |
| Second new player | Bergen, 192.0.2.77, port 40112 | set |
| The proxy's address and its backend | 10.30.0.5 to 10.30.0.17:8080, the proxy closes first | set |

<a id="lo-13"></a>
## `LO-13` Segment Lookup
<!-- Lookup | From four numbers to a program | Three segments, three ways through the table, step by step -->
Jorid's three cards again: a move for Turin's game 12, a new player from Bergen, a move for a game 99 that nobody knows. Now they're segments, and the times are millionths of a second. Turin's game 12 is port 51000, and the unknown game 99 is port 51999.

![Animation in twelve steps. A segment from port 51000 is hashed to a slot, the second socket in the slot fits, the data goes into its queue and read returns it. A SYN finds an empty slot, then the listener for all addresses. A segment from port 51999 finds the same listener and is answered with a reset](./figures/walk.svg)
*Figure 11: Watch which table is asked. Only the first segment ends at a connection. Times from the model `walk.py`.*

The costs in this model are set or typical values from the table above, added up. Nothing here was measured.

```text
$ python3 walk.py
model with set costs in us, nothing measured: hash 0.02, memory 0.1, TCP 0.7, wake 4.0, read 0.5
data from 192.0.2.10:51000
   0.02 us  four numbers hashed
   0.12 us  slot 202,229 read
   0.22 us  first socket: other hash
   0.32 us  second socket: all four fit
   1.02 us  data in its queue
   5.02 us  sleeping program runs
   5.52 us  read(7) returns
SYN from 192.0.2.77:40112
   0.02 us  four numbers hashed
   0.12 us  its slot read, empty
   0.24 us  listeners of 198.51.100.80:443: none
   0.46 us  listeners of 0.0.0.0:443: found
   1.16 us  request noted, SYN-ACK sent
data from 192.0.2.10:51999
   0.02 us  four numbers hashed
   0.12 us  its slot read, empty
   0.24 us  listeners of 198.51.100.80:443: none
   0.46 us  listeners of 0.0.0.0:443: found
   1.16 us  no SYN: reset sent
```

By hand for the first segment: 0.02 for the hash, and three reads from memory of 0.1 each for the slot and two sockets make 0.32 µs.

| # | Time | What the kernel does | At the lighthouse |
|---:|---:|---|---|
| 1 | 0.02 µs | hashes the four numbers | computes the shelf from the label |
| 2 | 0.12 µs | reads the slot | goes to the shelf |
| 3 | 0.32 µs | compares hash, then all four numbers, with each socket in the list | reads the labels on this shelf |
| 4 | 1.02 µs | puts the data into the socket's queue, marks the program as ready | card on board 7, "Ansgar, there's something on 7" |
| 5 | 5.52 µs | the program runs, `read(7)` copies the data | Ansgar looks at the board |
| 6 | 0.24 µs, SYN | not in the established table, no listener for exactly 198.51.100.80:443 | no label, nobody at a private desk |
| 7 | 0.46 µs | listener for 0.0.0.0:443 found, SYN-ACK sent by 1.16 µs | a new board |
| 8 | 0.46 µs, stranger | the same listener found, but data isn't a SYN | "shall we play?" isn't on the card |
| 9 | 1.16 µs | reset | "no such game" |

The order is in the kernel's source: established sockets first, then listeners with the exact address, then listeners with the wildcard [[1]](#r1). Without any listener the answer is a reset too [[28]](#r28). A listener refuses a segment that already carries an ACK, as data always does [[29]](#r29).

- **A SYN leaves a small record, not a full socket.** This request socket holds the four numbers and stands in the established table at once. So the client's ACK, the third message of the greeting, finds it there and doesn't end at the listener. Only then does the kernel make the real socket and queue it for `accept` [[28]](#r28). The one ACK that a listener does take belongs to a [SYN cookie](../three-way-handshake/README.md#sf-16).
- **A listener never sees the data of an accepted connection**, and one that binds the exact address wins against the wildcard, if both are allowed to exist.
- **Finding is the cheap part.** Waking the program takes more than ten times as long in this model. That's why busy servers try to handle many segments per wake-up.
- **Resting sockets are in the same table.** A late segment finds the label in TIME_WAIT, and the kernel deals with it without any program.

<a id="lo-14"></a>
## `LO-14` Established Hash Table
<!-- Lookup |  | The bytes, the hash, the slot, and what a million sockets cost -->
Jorid can't read 1,000,000 labels for each card. She computes the shelf from the label, so that she only has to look at two. For the kernel the label is 32 + 16 + 32 + 16 = 96 bits. [`entry.py`](entry.py) does with them what Linux 6.18 does:

```text
$ python3 entry.py
192.0.2.10:51000  header c7 38 01 bb  hash cdf315f5  slot 202,229
192.0.2.33:40004  header 9c 44 01 bb  hash 5e3f0469  slot 459,881
192.0.2.33:40005  header 9c 45 01 bb  hash 0a4c1465  slot 267,365
192.0.2.33:40006  header 9c 46 01 bb  hash f9ed6765  slot 354,149
/proc/net/tcp: 506433C6:01BB 0A0200C0:C738 01
```

- **Header**: the first four bytes of the segment. `c7 38` is 0xC738 = 199 × 256 + 56 = 51000, and `01 bb` is 1 × 256 + 187 = 443. The addresses come from the IP header ([Header Byte Offsets](../../network-models/packet-encapsulation/README.md#pa-11)).
- **Hash**: `jhash`, the kernel's recipe for mixing numbers, takes the two addresses and the far port, with a secret that's drawn when the computer starts [[27]](#r27), and then the local port is added [[1]](#r1). Without the secret, somebody could choose ports that all fall into the same slot and turn the table into one long list. The secret in the program is set, so your server has other slots.
- **Slot**: the last 19 bits of the hash, because 2¹⁹ = 524,288. Miriam's three games differ by 1 in the port and land far apart.
- **`/proc/net/tcp`** is the file in which Linux shows the table. Each address stands there as a number in the byte order of the processor, so on x86 and Arm it looks backwards: `506433C6` is 0x50, 0x64, 0x33, 0xC6 = 80, 100, 51, 198. The port is the right way round, and the last field is the state: `01` established, `06` TIME_WAIT, `0A` listening [[31]](#r31)[[32]](#r32).

**How long are the lists?** Linux plans one slot per 128 KB of memory, but at most 524,288 unless the boot option `thash_entries` says otherwise [[2]](#r2). With 256 GiB the plan would be 2,097,152, so the cap applies. The program hashes a million labels, 50,000 addresses with 20 ports each:

```text
$ python3 entry.py million
0 sockets in the slot   77,942 slots   14.9%
1 sockets in the slot  148,136 slots   28.3%
2 sockets in the slot  141,816 slots   27.0%
3 sockets in the slot   89,981 slots   17.2%
4 sockets in the slot   43,064 slots    8.2%
5 sockets in the slot   16,330 slots    3.1%
6 sockets in the slot    5,239 slots    1.0%
7 sockets in the slot    1,384 slots    0.3%
longest list 11, sockets read until the right one: 1.95 on average
```

By hand: 1,000,000 / 524,288 = 1.91 sockets per slot. The right one is always read, and on average half of the others stand in front of it: 1 + 1.91 / 2 = 1.95. The hash spreads them as evenly as chance would, and a list of 11 is as bad as it gets here.

| Connections | Sockets per slot | Sockets read until the right one (**calc**) | Reads from memory, with the slot |
|---:|---:|---:|---:|
| 10,000 | 0.02 | 1.01 | 0.2 µs |
| 100,000 | 0.19 | 1.10 | 0.2 µs |
| 1,000,000 | 1.91 | 1.95 | 0.3 µs |
| 10,000,000 | 19.07 | 10.54 | 1.2 µs |

At ten million the lists cost more than a microsecond per segment. The cure is a larger table at boot, not a faster processor.

<a id="pc-15"></a>
## `PC-15` connect Port Search
<!-- Port Stock | How the numbers run out | How connect picks a free port, and why the second half is slow -->
Miriam takes the next stamp that isn't resting. A kernel with 28,232 numbers has to search too, and for half of the stock it searches badly. `__inet_hash_connect` in Linux 6.18 works like this [[1]](#r1)[[21]](#r21):

1. Hash source address, destination address and destination port with a secret key. Together with a table of random offsets the result gives a starting point in the range.
2. Make the offset even. 32768 is even, so the first candidates are the even ports, such as Turin's 51000.
3. Skip ports that are reserved in `ip_local_reserved_ports`. If nobody uses the port, take it.
4. If other connections use it, check the whole label. A different destination makes it free for this one.
5. Otherwise add 2 and try again, through 14,116 ports.
6. Then the same with the odd ports. If they're taken too, `connect` fails with `EADDRNOTAVAIL`.
7. After a success, move the starting point behind the port that was taken, and at least a small random distance further than before.

`bind` with port 0 begins with the odd ports, so that the two don't get in each other's way [[10]](#r10).

![Graph with a logarithmic axis. Up to 40 percent of the range in use, a connect tries one to three ports. At 50 percent the curve jumps to about 14,000 and stays there](./figures/search.svg)
*Figure 12: The first half is nearly free. From the first odd port on, each connect walks past all even ones. Computed by `search.py`, averages over 2 % of the range.*

```text
$ python3 search.py
  1 % in use         1.0 tries on average        1 at most
 21 % in use         1.3 tries on average        4 at most
 41 % in use         2.8 tries on average       21 at most
 47 % in use         6.7 tries on average       44 at most
 49 % in use        26.9 tries on average      261 at most
 51 % in use    13,739.9 tries on average   14,117 at most
 71 % in use    14,117.3 tries on average   14,120 at most
 97 % in use    14,123.1 tries on average   14,194 at most
 99 % in use    14,141.2 tries on average   14,353 at most
after 14,116 connections: port 34473 is odd, 14,117 tries
```

By hand: when the even ports are gone, the first odd one is try number 14,116 + 1 = 14,117. At 100 ns per try that would be 1.4 ms per `connect`. That's an order of magnitude and no bound: a try on a used port looks up the bind bucket and then the established table, several reads of which some are in a cache. It isn't measured here.

- **Production shows the same picture.** Cloudflare measured two separate groups of `connect` times, and the slow one had the odd ports [[17]](#r17).
- **It got cheaper in 2025.** A patch took the lock out of this walk. In its author's extreme test, 200 threads with 30,000 connections to one target, the mean time fell from 1.55 s to 0.51 s, and the number of transactions rose from 484,453 to 1,350,742, 2.8 times as many [[18]](#r18). The walk itself is still there in 6.18.
- **On the Mac of this page nothing of it can be seen**, because the program stops at 4,000 of 16,384 ports. More would take them from the browser and everything else. At a quarter of the stock no cliff is expected:

```text
$ python3 connects.py
    0 to 1,000 held  median  31.0 us  p90  98.2 us
1,000 to 2,000 held  median  30.8 us  p90  35.7 us
2,000 to 3,000 held  median  34.8 us  p90  43.5 us
3,000 to 4,000 held  median  39.4 us  p90  48.0 us
```

Up to a quarter of the stock the median stays between 30 and 40 µs. Its small rise isn't explained here. macOS has its own search, and its cliff, if it has one, isn't tested here.

- **`IP_LOCAL_PORT_RANGE`**, since Linux 6.3, gives one socket a narrower range than the system's [[22]](#r22), so that several programs can divide the ports of one address. Such a socket walks in steps of 1, not 2 [[1]](#r1).

<a id="pc-16"></a>
## `PC-16` Bind Before Connect
<!-- Port Stock |  | How one early call turns a limit per destination into one for all -->
Suppose Miriam stamps a number on an empty card and only later decides who gets it. Until then the number is taken for everybody. Programs do the same when they call `bind(address, 0)` before `connect`, for example because the machine has several addresses and they want to choose one.

![Two rows. With bind first, port 40003 is taken for all destinations before connect runs. With connect alone, port 40002 is taken only toward 10.11.12.13 port 80 and stays free toward all others](./figures/early-late.svg)
*Figure 13: At the moment of bind the kernel doesn't know the destination, so it has to be careful.*

28,232 connections toward each destination become 28,232 for the whole address. And the error changes its name: now `bind` fails, with `EADDRINUSE` [[16]](#r16).

The kernel keeps a small record for each local port that is in use, the bind bucket. One number in it, `fastreuse`, notes how the port was taken, and `connect` looks only at that [[33]](#r33):

| `fastreuse` | The port was taken by | May `connect` share it for another destination? |
|---:|---|---|
| -1 | `connect` without `bind` | yes |
| 0 | `bind` without `SO_REUSEADDR` | no |
| 1 | `bind` with `SO_REUSEADDR` | not by an automatic choice, but by another `bind` with the option |

**What to do.** Set `IP_BIND_ADDRESS_NO_PORT`, since Linux 4.2, before `bind`. The address is fixed at once, and the port is chosen in `connect`, when the full label is known [[14]](#r14)[[16]](#r16). Every proxy that sets its source address needs it. It's no help if the program wants one specific port.

- **Don't mix both kinds** on one machine if you can avoid it. A port that one program has reserved early is lost for the automatic choice of all others. Up to Linux 6.17 it stayed lost as long as any socket used the port. In 6.18 the kernel sets `fastreuse` back to -1 when only sockets are left that got the port in `connect` [[1]](#r1).

<a id="pc-17"></a>
## `PC-17` Port Exhaustion
<!-- Port Stock |  | Why a proxy fails at 470 connections a second, and which cure is enough -->
Miriam is now a proxy with the address 10.30.0.5. Her members want 1,000 puzzles a second from one desk, 10.30.0.17:8080, and she ends each game herself. Three of the four numbers are fixed, 28,232 source ports are left, and each rests for 60 s.

```text
28,232 ports / 60 s = 470.5, so about 470 new connections a second, from one address to one backend port
```

![Graph over 180 seconds. For 28 seconds 1,000 connections a second are opened, then all are refused until second 60, then the ports come back for 28 seconds, and so on](./figures/stock.svg)
*Figure 14: Not half of the requests all the time, but everything for 28 s and nothing for 32 s. Computed by `stock.py`.*

```text
$ python3 stock.py
t =   0 s   1,000 ports taken  1,000 opened      0 refused         1 tries each
t =  13 s  14,000 ports taken  1,000 opened      0 refused        15 tries each
t =  14 s  15,000 ports taken  1,000 opened      0 refused    12,496 tries each
t =  15 s  16,000 ports taken  1,000 opened      0 refused    14,117 tries each
t =  27 s  28,000 ports taken  1,000 opened      0 refused    14,127 tries each
t =  28 s  28,232 ports taken    232 opened    768 refused    24,973 tries each
t =  29 s  28,232 ports taken      0 opened  1,000 refused    28,232 tries each
t =  59 s  28,232 ports taken      0 opened  1,000 refused    28,232 tries each
t =  60 s  28,232 ports taken  1,000 opened      0 refused        39 tries each
t =  61 s  28,232 ports taken  1,000 opened      0 refused        31 tries each
t =  88 s  28,232 ports taken    232 opened    768 refused    24,983 tries each
t =  89 s  28,232 ports taken      0 opened  1,000 refused    28,232 tries each
t = 119 s  28,232 ports taken      0 opened  1,000 refused    28,232 tries each
t = 120 s  28,232 ports taken  1,000 opened      0 refused        34 tries each
first 120 s: 56,464 opened, 63,536 refused
```

Read it like Miriam's winter, with seconds for days. In second 14 the even ports are gone and each `connect` walks past 14,116 of them. In second 28 the stock is empty. In second 60 the first ports come back, in the order in which they were taken, so the search finds them quickly. Then it all begins again. In 120 s 56,464 = 2 × 28,232 connections are opened and 63,536 refused, 53 %. The backend is nearly idle all the time.

This is the regular pattern of a model with a constant load. In reality refused requests are often tried again, and that makes the load larger just when the stock is empty.

| Cure | Limit | Enough for 1,000/s? | When it fails |
|---|---|---|---|
| keep connections open and use them again | 1,000/s × 5 ms = 5 busy at the same time | yes, by far | if the pool closes connections after a peak, as in [RC-21](#rc-21). And the backend may close an idle one just when it's used ([HTTP/1.1](../../../networking/http-versions/http-1-1/README.md)) |
| `tcp_tw_reuse = 1` | 28,232/s, a port is free again after 1 s | yes | without TCP timestamps on the connection it does nothing [[28]](#r28). The manual advises against changing it without experts [[8]](#r8) |
| five source addresses, or five backend ports | 2,352/s | yes | without `IP_BIND_ADDRESS_NO_PORT` the port is reserved for all destinations again |
| three of them | 1,411/s | yes, but slowly | each stock is 71 % full, so many a `connect` walks past all even ports ([PC-15](#pc-15)) |
| two source addresses | 941/s | no | |
| range 10000 to 65535 | 925/s | no | your own listeners lie in it: put them into `ip_local_reserved_ports` |

```text
$ python3 stock.py cures
as it is                 28,232 ports / 60 s =    470.5/s  213% full  too few
range 10000 to 65535     55,536 ports / 60 s =    925.6/s  108% full  too few
two source addresses     56,464 ports / 60 s =    941.1/s  106% full  too few
three source addresses   84,696 ports / 60 s =  1,411.6/s   71% full  enough, but slow
five source addresses   141,160 ports / 60 s =  2,352.7/s   43% full  enough
tcp_tw_reuse = 1         28,232 ports /  1 s = 28,232.0/s    4% full  enough
connections kept open   1,000 a second x 0.005 s of work = 5 busy at the same time
```

Below 50 % a stock stays on the cheap side of the cliff, and that takes five: 200 a second × 60 s = 12,000 of 28,232, 43 %.

The value 2, the default of `tcp_tw_reuse`, means "only on loopback" [[8]](#r8). That's why a test on one machine passes and production fails: on loopback the kernel lends the ports again after a second, between two machines it doesn't.

- **A shorter `tcp_fin_timeout` doesn't help.** It belongs to another state, FIN_WAIT_2. The 60 s of TIME_WAIT are a constant in the source [[3]](#r3).
- **See it early**: `ss -Htan state time-wait dst 10.30.0.17 | wc -l`. Set the alarm at 14,000, when the slow half begins.
- **The backend can't see it.** The refused connections never leave the proxy.

<a id="ca-18"></a>
## `CA-18` Connection Limits & Memory
<!-- Capacity | What ends first | Which limit refuses the next connection, and what a million connections cost -->
How many boards fit on the shelves? A server on default settings doesn't stop at 65,535. It stops at about 1,000, for a reason that has nothing to do with the network: the tickets run out. Each connection is an open [file descriptor](../../../operating-systems-virtualization/input-output/file-descriptors/README.md), and their number is limited per process.

| Order | Limit | Default | Connections it allows | How it fails |
|---:|---|---:|---|---|
| 1 | soft limit of the process, the one that acts | 1,024 [[5]](#r5)[[15]](#r15) | about 1,000 | `EMFILE` |
| 2 | hard limit, under systemd | 524,288 [[15]](#r15) | 524,000, or 262,000 through a proxy | `EMFILE` |
| 3 | `fs.nr_open` | 1,048,576 in the kernel [[6]](#r6), often raised at boot | one million, 48,576 spare | the hard limit can't be raised above it |
| 4 | `fs.file-max`, whole machine | in the kernel 10 % of memory at 1 KB per file [[7]](#r7), often raised at boot | 26.8 million here | `ENFILE` |
| 5 | `tcp_mem`, all TCP buffers | 9.37 % of memory [[2]](#r2) = 24 GiB here | 1,000,000 with 25.8 kB each | buffers shrink, then connections are dropped |

The soft limit acts now, and a program may raise it itself up to the hard limit. It's still 1,024 because the old call `select` can't handle a higher descriptor ([File Descriptors](../../../operating-systems-virtualization/input-output/file-descriptors/README.md#dl-09)). systemd is the program that starts all others on most Linux systems. Since version 240 it sets rows 3 and 4 to the highest possible value at boot [[15]](#r15), but Debian keeps the kernel's `fs.nr_open` [[26]](#r26). So read `/proc/sys/fs/nr_open` on your machine before you plan with it. The reference server needs `LimitNOFILE=1048576` in its service file, because a million is above systemd's 524,288. A proxy needs two descriptors per visitor, so a million visitors need 2,000,000. And `cat /proc/PID/limits` shows what the running process really has: a limit in your shell says nothing about a service that systemd started.

**Memory of an idle connection**

| Part | Bytes | Origin |
|---|---:|---|
| `tcp_sock`, the record with the label and TCP's counters | 3,200 | printed from the kernel tree of September 2025 [[9]](#r9) |
| file, inode and directory entry, what the descriptor points to | about 1,024 | "very roughly 1K" in the source [[7]](#r7) |
| Sum | 4,224 | **calc** |
| × 1,000,000 | 4.2 GB, 1.5 % of 256 GiB | **calc** |

Idle connections are cheap, and buffers decide. 256 GiB × 0.09375 = 24 GiB for all TCP buffers, divided by a million that's 25.8 kB for each. One receive buffer may grow to 32 MiB [[2]](#r2), so 24 GiB / 32 MiB = 768 connections at their maximum could use all of it.

The program usually costs more than the kernel. WhatsApp showed 2,277,845 open sockets on one FreeBSD server with 103,062,118,400 bytes of memory in January 2012 [[19]](#r19). That's 45 kB per socket at most, with the kernel and the whole state of the users inside. The rest of that story is in [Design a Chat App](../../../system-design/medium-system-problems/design-a-chat-app/README.md).

<a id="rc-19"></a>
## `RC-19` Lichess: 64,512 Connections
<!-- Real Cases | What broke | How a chess site used up the ports between its own machines -->
Lichess is a free site for chess, and it met Miriam's limit when more people played than ever.

- **What people saw**: "around 60,000 players on right now", writes a user in the forum, and the server is overloaded [[35]](#r35). Tournaments were about to start.
- **What happened inside**: every player's browser held a connection to a front server, the "socket server", and this one opened connections to a backend. For the outside that costs nothing, all players may use the same port. For the inside it was a client with one address toward one destination.
- **The cause**: a developer explains it in the same thread. The connections still waiting to be made (the backlog) and the active ones together passed 64,512, and there are only 65,535 - 1,023 = 64,512 ports that need no special right [[38]](#r38). Linux lends 28,232 of them by default, so the range must have been widened before. That's our conclusion, the post doesn't say it.
- **What was changed**: a second front server with an address of its own, which was already being prepared. "We expected to hit the limit soon, but not that soon."

![Drawing. Players are spread over two front servers. Each has the ports 1024 to 65535 toward the same backend, so each allows 64,512 connections](./figures/front.svg)
*Figure 15: The second machine isn't there for its processor. It brings a second address, and with it 64,512 new labels.*

2 × 64,512 = 129,024, the "128k" of the post. The posts show no date in the form that we could open, but users in the thread joke about the coronavirus and quarantine, so it was probably 2020. The outage and its length aren't described further.

At the lighthouse: Miriam didn't need more stamps or a stronger arm. A second club, with an address of its own, could start again at 1.

<a id="rc-20"></a>
## `RC-20` Heroku: The Call That Nobody Wrote (2016)
<!-- Real Cases |  | Why a client got "address already in use" far below every limit -->
Heroku runs other companies' web apps. On 11 August 2016 its routers in Europe became slow [[34]](#r34).

- **What people saw**: higher latency everywhere in the region. Processor, memory, packets and request rate looked fine, better than on the machines in the US.
- **What happened inside**: the routers got `EADDRINUSE` when they opened connections to the apps' machines, called dynos. That's the message for a second desk with the same number, and these weren't desks, they were clients. No dyno was anywhere near 65,536 connections.
- **The cause**: the routers are written in Erlang. A trace of the [system calls](../../../operating-systems-virtualization/processes-scheduling/system-calls/README.md), the requests of a program to the kernel, showed that Erlang's runtime called `bind` with 0.0.0.0 and port 0 before each `connect`, without being asked. So the port was reserved before the kernel knew the destination ([PC-16](#pc-16)), and one stock of ports had to serve all destinations of a router together.

```text
socket(PF_INET, SOCK_STREAM, IPPROTO_TCP) = 3
bind(3,    port 0,  address 0.0.0.0)      = 0       <- nobody had written this call
connect(3, port 80, address 10.11.12.13)  = 0
```

*The three calls from the report, shortened.*

- **What was changed**: `SO_REUSEADDR` before the `bind`, in Erlang the option `{reuseaddr, true}`. They tested it first with a small C program that opened tens of thousands of connections to several destinations. With this option on all of them, `bind` with port 0 may hand out a port that another such socket already uses. The price: the kernel learns the destination only in `connect`, and if that label exists, `connect` fails with `EADDRNOTAVAIL` and the program has to try again. Cloudflare worked that way too, until `IP_BIND_ADDRESS_NO_PORT` came in 2015 and made it unnecessary [[16]](#r16).

All the usual graphs were green, and the write-up names none for the stock of ports. The team adds that this limit had been there for a very long time without their knowing.

At the lighthouse: somebody in the club had begun to stamp all cards in the morning, before the members had said to whom they wanted to write.

<a id="rc-21"></a>
## `RC-21` Bluesky: The Spiral of Resting Ports (2026)
<!-- Real Cases |  | How a few large requests a second took half of the users offline -->
On Monday, 6 April 2026, the social network Bluesky was down again and again for about half of its users, over about 8 hours. An engineer of the company published the report four days later [[36]](#r36).

![Six boxes in a ring. Up to 20,000 lookups at once open and close connections, the ports rest in TIME_WAIT, each error is logged and the program grows to 1,500 threads, it runs out of memory and restarts, and the ports are still resting](./figures/spiral.svg)
*Figure 16: The restart, which usually helps, led back into the spiral, because the ports rest in the kernel and not in the program.*

| When | What happened |
|---|---|
| the week before | A new internal service goes live. It sends fewer than three requests a second, but some of them ask for 15,000 to 20,000 posts at once |
| Saturday, 4 April | An alarm. The engineer suspects the network at first. The log shows `dial tcp 127.32.0.1:0->127.0.0.1:11211: bind: address already in use`. Port 11211 is the cache |
| Monday, 6 April | "Something tripped", and the spiral begins. An emergency fix ends the outage on the same day, with the cause still unknown |
| Wednesday, 8 April | The cause is found and repaired |

- **What happened inside**: the program looked up all posts of a request at the same time, each with a connection to memcached, a cache on the same machine. It kept at most 1,000 idle connections and closed the others. The closed ones rested in TIME_WAIT until no port was left.
- **Why it became a spiral**: each error was written to the log, by a program that does a couple of million cache requests a second. Writing blocks a thread, so there were about 1,500 threads instead of 150. The memory cleaner made long pauses, the program ran out of memory and was restarted. Then it needed new connections at once, and the old ones were still resting.
- **The cause**: one missing line. All other request handlers limited how much they do at once, this one didn't.
- **What was changed**: on Monday each new connection got a random source address from 127.0.0.0/8. That's Miriam's second club, millions of times. On Wednesday the missing limit was found and repaired, and the random addresses were taken out again.

**One detail that the report doesn't discuss.** On loopback Linux lends resting ports again after a second (`tcp_tw_reuse` 2), so why didn't that help? The log line suggests the answer. It names a source address, 127.32.0.1 with port 0, and the call that failed is `bind`. So the program chose its source address first, and then the port must be free for all destinations before `connect` can reuse anything. That's our reading of [PC-16](#pc-16), not a statement of the company.

At the lighthouse: a member sent 20,000 puzzles in one morning, and closing the club for a day didn't bring one number back.

# Build your own
The kernel's table in 60 lines, then Miriam's numbers, then the real sockets of your computer. You need Python 3.9 or later and no root.

<a id="by-22"></a>
## `BY-22` A Socket Table
<!-- Build Your Own | Python, five steps | Boards, desks, tickets, and what happens with three numbers -->
Save each program under the name in its second line, `step1.py`, `step2.py` and so on, all in one folder: some of them use the ones before.

**Step 1: three ways for a card.** A dictionary from labels to boards, one for the desks, one for the tickets. The greeting of TCP is left out: a new game is there with its first card.

```python
# Step 1: a socket table. Boards with four-part labels, desks that wait for new players.
# Run: python3 step1.py
class Table:
    def __init__(self):
        self.boards = {}                  # label -> list of what arrived on this connection
        self.desks = {}                   # (place, desk) -> new boards that nobody has fetched yet
        self.tickets = {}                 # number -> label, or the desk itself: the descriptors

    def label(self, src, sport, dst, dport):
        return (src, sport, dst, dport)

    def ticket(self, thing):
        n = 3                             # 0, 1 and 2 are taken: input, output, errors
        while n in self.tickets: n += 1   # the lowest free number, as in Unix
        self.tickets[n] = thing
        return n

    def listen(self, place, desk):
        if (place, desk) in self.desks: raise OSError("EADDRINUSE")
        self.desks[place, desk] = []
        return self.ticket((place, desk))

    def arrive(self, src, sport, dst, dport, words, new=False):
        label = self.label(src, sport, dst, dport)
        if label in self.boards:                          # 1. a board with this label
            self.boards[label].append(words)
            return "on a board"
        if new and (dst, dport) in self.desks:            # 2. a desk, only for a new game
            self.boards[label] = [words]
            self.desks[dst, dport].append(label)
            return "new board"
        return "no such game (RST)"                       # 3. nobody

    def accept(self, ticket):
        desk = self.tickets.get(ticket)
        if desk not in self.desks: raise OSError("EINVAL")      # not the ticket of a desk
        if not self.desks[desk]: raise OSError("EAGAIN")        # nobody waits
        return self.ticket(self.desks[desk].pop(0))

    def close(self, ticket):
        thing = self.tickets.pop(ticket)
        for label in [thing] + self.desks.pop(thing, []):       # a desk takes its unfetched boards along
            self.boards.pop(label, None)

def opened(table):                        # one desk, three games of Miriam, one of Turin
    desk = table.listen("Ansgar", 443)
    for place, game in ("Cork", 4), ("Cork", 5), ("Cork", 6), ("Turin", 12):
        table.arrive(place, game, "Ansgar", 443, "shall we play?", new=True)
    while table.desks["Ansgar", 443]: table.accept(desk)
    return table

if __name__ == "__main__":
    t = opened(Table())
    print("card from Turin, game 12:", t.arrive("Turin", 12, "Ansgar", 443, "22 to 18"))
    print("Bergen asks for a game:  ", t.arrive("Bergen", 1, "Ansgar", 443, "shall we play?", new=True))
    print("ticket for that board:   ", t.accept(3))
    print("card from Turin, game 99:", t.arrive("Turin", 99, "Ansgar", 443, "9 to 14"))
    print("a new game at desk 80:   ", t.arrive("Bergen", 2, "Ansgar", 80, "shall we play?", new=True))
    for n, thing in sorted(t.tickets.items()):
        print(f"  ticket {n}  {thing}  {t.boards.get(thing, 'the desk itself')}")
```

```text
$ python3 step1.py
card from Turin, game 12: on a board
Bergen asks for a game:   new board
ticket for that board:    8
card from Turin, game 99: no such game (RST)
a new game at desk 80:    no such game (RST)
  ticket 3  ('Ansgar', 443)  the desk itself
  ticket 4  ('Cork', 4, 'Ansgar', 443)  ['shall we play?']
  ticket 5  ('Cork', 5, 'Ansgar', 443)  ['shall we play?']
  ticket 6  ('Cork', 6, 'Ansgar', 443)  ['shall we play?']
  ticket 7  ('Turin', 12, 'Ansgar', 443)  ['shall we play?', '22 to 18']
  ticket 8  ('Bergen', 1, 'Ansgar', 443)  ['shall we play?']
```

Ticket 7 is Turin again, and Bergen gets 8. The card for game 99 and the one for desk 80 get the same answer for different reasons: there the board is missing, here the desk. The dictionary of Python is itself a hash table, so `label in self.boards` is steps 1 to 3 of [LO-13](#lo-13).

**Step 2: break it.** The same table, but the label has only three parts, as in Ansgar's first year.

```python
# Step 2: break it. The same table, but a label without the sender's number.
# Run: python3 step2.py four, or python3 step2.py three
import sys
from step1 import Table

class ThreePartTable(Table):
    def label(self, src, sport, dst, dport):
        return (src, dst, dport)

t = Table() if sys.argv[1:] != ["three"] else ThreePartTable()
t.listen("Ansgar", 443)
for game in 4, 5, 6:
    print(f"Cork asks for game {game}:", t.arrive("Cork", game, "Ansgar", 443, f"game {game}: shall we play?", new=True))
t.arrive("Cork", 4, "Ansgar", 443, "game 4: 22 to 18")
t.arrive("Cork", 5, "Ansgar", 443, "game 5: 24 to 20")
for label, cards in t.boards.items(): print(label, cards)
```

```text
$ python3 step2.py four
Cork asks for game 4: new board
Cork asks for game 5: new board
Cork asks for game 6: new board
('Cork', 4, 'Ansgar', 443) ['game 4: shall we play?', 'game 4: 22 to 18']
('Cork', 5, 'Ansgar', 443) ['game 5: shall we play?', 'game 5: 24 to 20']
('Cork', 6, 'Ansgar', 443) ['game 6: shall we play?']
```

```text
$ python3 step2.py three
Cork asks for game 4: new board
Cork asks for game 5: on a board
Cork asks for game 6: on a board
('Cork', 'Ansgar', 443) ['game 4: shall we play?', 'game 5: shall we play?', 'game 6: shall we play?', 'game 4: 22 to 18', 'game 5: 24 to 20']
```

With three numbers Miriam's games 5 and 6 never get a board of their own. Their cards land on the board of game 4, and no error is reported anywhere. That's why a wrong key in a table is worse than a missing entry.

<a id="by-23"></a>
## `BY-23` Numbers with a Rest
<!-- Build Your Own |  | Run out of ports in 30 seconds, without waiting for them -->
**Step 3: the client's side.** 30 numbers, 60 s of rest, one new game a second. Time is only a variable here, so nobody has to wait. The search takes every second number first, as Linux does.

```python
# Step 3: the other side. Miriam has the numbers 1 to 30, and each one rests for 60 s after its game.
# Run: python3 step3.py, or python3 step3.py half, or python3 step3.py second
import sys

class Numbers:
    def __init__(self, low=1, high=30, rest=60):
        self.low, self.high, self.rest = low, high, rest
        self.busy = {}                                     # (number, place, desk) -> free again at
        self.start = 0

    def connect(self, now, place, desk):
        size = self.high - self.low + 1
        for tries in range(1, size + 1):                   # first every second number, then the others
            i = tries - 1
            half = (size + 1) // 2
            step = 2 * ((self.start + i) % half) if i < half else 2 * (i - half) + 1
            number = self.low + step
            if self.busy.get((number, place, desk), 0) <= now:
                self.busy[number, place, desk] = float("inf")
                self.start = step // 2 + 1
                return number, tries
        raise OSError("EADDRNOTAVAIL")

    def close(self, now, number, place, desk):             # who ends the game lets its number rest
        self.busy[number, place, desk] = now + self.rest

def play(every, places, seconds=120):
    miriam, opened, refused, shown = Numbers(), 0, 0, None
    for now in range(0, seconds, every):
        place = places[(now // every) % len(places)]
        try:
            number, tries = miriam.connect(now, *place)
            miriam.close(now, number, *place)
            opened += 1; state = "a number at every try"
        except OSError as e:
            refused += 1; state = str(e)
        if now in (0, 14, 15, 29) and state != "EADDRNOTAVAIL" and every == 1 and len(places) == 1:
            print(f"t = {now:>2} s  number {number:>2} after {tries:>2} tries")
        elif state != shown: print(f"t = {now:>2} s  {state}")
        shown = state
    return opened, refused

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    desks = [("Ansgar", 443), ("Ansgar", 444)] if mode == "second" else [("Ansgar", 443)]
    opened, refused = play(2 if mode == "half" else 1, desks)
    print(f"in 120 s: {opened} games, {refused} refused")
    assert opened == {"": 60, "half": 60, "second": 120}[mode]
```

```text
$ python3 step3.py
t =  0 s  number  1 after  1 tries
t = 14 s  number 29 after  1 tries
t = 15 s  number  2 after 16 tries
t = 29 s  number 30 after 30 tries
t = 30 s  EADDRNOTAVAIL
t = 60 s  a number at every try
t = 90 s  EADDRNOTAVAIL
in 120 s: 60 games, 60 refused
```

It's Miriam's winter with seconds for days, and the proxy of [PC-17](#pc-17) with 30 ports instead of 28,232: the second half costs more tries, second 30 is the first refusal, second 60 the first number back. Now the two ways out, half the pace or a second desk:

```text
$ python3 step3.py half
t =  0 s  a number at every try
in 120 s: 60 games, 0 refused
```

```text
$ python3 step3.py second
t =  0 s  a number at every try
in 120 s: 120 games, 0 refused
```

<a id="by-24"></a>
## `BY-24` Real Sockets
<!-- Build Your Own |  | Ask your own kernel, and let two programs share a port -->
**Step 4: the same questions to your computer.** Everything stays on 127.0.0.1.

```python
# Step 4: the same questions to the real table of your computer. Only 127.0.0.1, no root needed.
# Run: python3 step4.py
import errno, socket

def listener(address, port=0, *options):
    s = socket.socket()
    for o in options: s.setsockopt(socket.SOL_SOCKET, o, 1)
    try: s.bind((address, port)); s.listen(8)
    except OSError: s.close(); raise
    return s

def ask(question, call):
    try: call().close(); answer = "yes"
    except OSError as e: answer = f"{errno.errorcode[e.errno]}, {e.strerror}"
    print(f"{question:<46}{answer}")

desk = listener("127.0.0.1", 0, socket.SO_REUSEADDR)      # its connections inherit the option
port = desk.getsockname()[1]
games = [socket.create_connection(("127.0.0.1", port)) for _ in range(3)]
boards = [desk.accept()[0] for _ in games]
print("local port of all three boards is the desk's:", {b.getsockname()[1] for b in boards} == {port})
print("different numbers on the players' side:      ", len({b.getpeername()[1] for b in boards}))
ask("a second desk with the same number?", lambda: listener("127.0.0.1", port))

desk.close()                                    # the server ends: it closes first, so its side rests
for b in boards: b.close()
for g in games: g.recv(1); g.close()            # recv returns nothing: the other side has ended
ask("restart at once?", lambda: listener("127.0.0.1", port))
ask("restart at once with SO_REUSEADDR?", lambda: listener("127.0.0.1", port, socket.SO_REUSEADDR))
ask("a desk in somebody else's house (192.0.2.1)?", lambda: listener("192.0.2.1"))
```

```text
$ python3 step4.py
local port of all three boards is the desk's: True
different numbers on the players' side:       3
a second desk with the same number?           EADDRINUSE, Address already in use
restart at once?                              EADDRINUSE, Address already in use
restart at once with SO_REUSEADDR?            yes
a desk in somebody else's house (192.0.2.1)?  EADDRNOTAVAIL, Can't assign requested address
```

The fifth answer is the reason for `SO_REUSEADDR`. The first desk has set it as well, as Linux demands. The last one is the other error of [DI-12](#di-12). Linux words it "Cannot assign requested address".

**Step 5: two programs on one port.** Both set `SO_REUSEPORT`. The parent only reserves the port and never listens.

```python
# Step 5: two programs listen on one port with SO_REUSEPORT. Who gets the connections?
# Run: python3 step5.py
import socket, subprocess, sys

CHILD = """
import socket, sys
s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
s.bind(("127.0.0.1", int(sys.argv[2]))); s.listen(64)
print("ready", flush=True)
while True:
    c, _ = s.accept(); c.sendall(sys.argv[1].encode()); c.close()
"""
hold = socket.socket(); hold.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
hold.bind(("127.0.0.1", 0)); port = hold.getsockname()[1]          # bound, but it never listens
workers = []
try:
    for name in "AB":
        w = subprocess.Popen([sys.executable, "-c", CHILD, name, str(port)], stdout=subprocess.PIPE, text=True)
        workers.append(w); w.stdout.readline()                     # wait until it listens
    got = {"A": 0, "B": 0}
    for _ in range(200):
        with socket.create_connection(("127.0.0.1", port), 5) as c: got[c.recv(1).decode()] += 1
    print("200 connections:", got)
    workers[1].kill(); workers[1].wait()
    with socket.create_connection(("127.0.0.1", port), 5) as c: print("after the end of B:", c.recv(1).decode())
finally:
    for w in workers: w.kill(); w.wait(); w.stdout.close()
    hold.close()
```

```text
$ python3 step5.py
200 connections: {'A': 0, 'B': 200}
after the end of B: A
```

On macOS all 200 connections go to the program that came last, and the other one only takes over when it ends. On Linux the kernel spreads them by hash, so you should see about 100 for each. That half wasn't run here. Whoever tests on a Mac and runs on Linux tests something else.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Five questions, from arithmetic to a surprise on the Mac -->
1. A load test should hold 100,000 connections open to one port of your server. How many addresses does the Linux client need with default settings? And with two server ports? And for 1,000,000 connections to one port?
2. `/proc/net/tcp` shows the line `506433C6:01BB 210200C0:9C45 06`. Which connection is it, and in which state?
3. Give the table of step 1 a wildcard desk that takes new games for every place. A desk for the exact place has to win.
4. In step 3 a game was over at once. How many games a second can Miriam start if a game takes 10 s, or 60 s? Test your formula with the class `Numbers`.
5. A server listens on 0.0.0.0. Can a second one bind 127.0.0.1 with the same port, if both set `SO_REUSEADDR`? Who gets a connection to 127.0.0.1?

<details><summary>Answers</summary>

All answers are in one program:

```python
# The answers to the exercises, computed. Run: python3 answers.py 1 (to 5)
import errno, ipaddress, math, socket, struct, sys
from step1 import Table
from step3 import Numbers

def one():
    for goal, targets in (100_000, 1), (100_000, 2), (1_000_000, 1):
        print(f"{goal:>9,} open connections to {targets} port(s): {math.ceil(goal / (28_232 * targets))} client address(es)")

def two(line="506433C6:01BB 210200C0:9C45 06"):
    states = {1: "ESTABLISHED", 2: "SYN_SENT", 3: "SYN_RECV", 4: "FIN_WAIT1", 5: "FIN_WAIT2", 6: "TIME_WAIT", 7: "CLOSE",
              8: "CLOSE_WAIT", 9: "LAST_ACK", 10: "LISTEN", 11: "CLOSING"}
    def end(text):
        address, port = text.split(":")
        return f"{ipaddress.ip_address(struct.pack('<I', int(address, 16)))}:{int(port, 16)}"
    local, far, state = line.split()
    print(f"{line}  =  {end(local)} <- {end(far)}  {states[int(state, 16)]}")

class HouseTable(Table):                                  # "any" is the wildcard address
    def arrive(self, src, sport, dst, dport, words, new=False):
        label = self.label(src, sport, dst, dport)
        if new and label not in self.boards and (dst, dport) not in self.desks and ("any", dport) in self.desks:
            self.boards[label] = [words]
            self.desks["any", dport].append(label)        # the label holds the real address, not "any"
            return "new board at the wildcard desk"
        return super().arrive(src, sport, dst, dport, words, new)

def three():
    t = HouseTable(); t.listen("any", 443); t.listen("Ansgar", 443)
    print("to Ansgar: ", t.arrive("Turin", 1, "Ansgar", 443, "shall we play?", new=True))
    print("to Birgit: ", t.arrive("Turin", 1, "Birgit", 443, "shall we play?", new=True))
    print("no new game:", t.arrive("Turin", 2, "Birgit", 443, "22 to 18"))

def four():
    for life in 0, 10, 60:
        pace = 30 / (life + 60)
        gap = math.ceil(1 / pace)
        n, events, refused = Numbers(), [], 0
        for now in range(0, 1200, gap):
            for end, number in [e for e in events if e[0] <= now]: n.close(end, number, "Ansgar", 443)
            events = [e for e in events if e[0] > now]
            try: events.append((now + life, n.connect(now, "Ansgar", 443)[0]))
            except OSError: refused += 1
        print(f"a game of {life:>2} s: 30 / ({life} + 60) = {pace:.2f} a second, one every {gap} s: {refused} refused in 20 minutes")
        assert refused == 0

def five():
    def desk(address, port=0):
        s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((address, port)); s.listen(8); s.settimeout(1); return s
    wide = desk("0.0.0.0"); port = wide.getsockname()[1]
    try: exact = desk("127.0.0.1", port)
    except OSError as e: return print("second server:", errno.errorcode[e.errno])
    print("second server on the same port: allowed")
    with socket.create_connection(("127.0.0.1", port), 5): print("127.0.0.1 leads to:", exact.accept()[1][0] and "the second one")

if __name__ == "__main__":
    {"1": one, "2": two, "3": three, "4": four, "5": five}[sys.argv[1] if len(sys.argv) > 1 else "1"]()
```

**1.** One address reaches 28,232, so the number is divided by it and rounded up. A second server port halves the need.

```text
$ python3 answers.py 1
  100,000 open connections to 1 port(s): 4 client address(es)
  100,000 open connections to 2 port(s): 2 client address(es)
1,000,000 open connections to 1 port(s): 36 client address(es)
```

**2.** Each address is read backwards, byte by byte: C6 = 198, 33 = 51, 64 = 100, 50 = 80. It's Miriam's game 5, which has ended and rests on the server's side.

```text
$ python3 answers.py 2
506433C6:01BB 210200C0:9C45 06  =  198.51.100.80:443 <- 192.0.2.33:40005  TIME_WAIT
```

**3.** Ask for the exact desk first and for "any" second. The label holds the real address, otherwise the next card wouldn't find the board. The third card has no game and still gets a "no".

```text
$ python3 answers.py 3
to Ansgar:  new board
to Birgit:  new board at the wildcard desk
no new game: no such game (RST)
```

**4.** A number is away for the game and its rest: 30 / (life + 60) games a second. The test uses whole seconds, so it rounds the gap up.

```text
$ python3 answers.py 4
a game of  0 s: 30 / (0 + 60) = 0.50 a second, one every 2 s: 0 refused in 20 minutes
a game of 10 s: 30 / (10 + 60) = 0.43 a second, one every 3 s: 0 refused in 20 minutes
a game of 60 s: 30 / (60 + 60) = 0.25 a second, one every 4 s: 0 refused in 20 minutes
```

**5.** On macOS yes, and the more exact one gets the connection. On Linux the second `bind` is refused, because a listener holds the port, and the program prints `EADDRINUSE`.

```text
$ python3 answers.py 5
second server on the same port: allowed
127.0.0.1 leads to: the second one
```

</details>

The programs [`tuples.py`](tuples.py), [`walk.py`](walk.py), [`entry.py`](entry.py), [`search.py`](search.py), [`stock.py`](stock.py), [`table.py`](build/table.py) and [`connects.py`](connects.py) print the tables of Levels 2 and 3.

# Reference
Corrections, error codes, words and sources.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | Look it up | Seven beliefs, and what's true -->
- **"A server can hold 65,535 connections per port."** It can hold as many as it has descriptors and memory for. 65,535 is the most that one client address can open to one server address and port.
- **"The port leads to the process."** Alone it leads only to a listener. A connection is found by all four numbers.
- **"`accept` moves the connection to a new port."** The new socket has the same local port as the listener. Firewalls would hardly work otherwise.
- **"Address already in use means that a server is still running."** Often only resting connections are left, and `SO_REUSEADDR` is missing. On a client it can mean that its ports have run out.
- **"No free port means 28,232 open connections."** Usually hardly any are open. They're over, and their numbers rest.
- **"A restart clears it."** TIME_WAIT lives in the kernel. A restarted program finds the same empty stock.
- **"A port is a door that you open."** A closed port isn't a locked door, there's simply no socket for it. The kernel answers, and says no.

<a id="rf-27"></a>
## `RF-27` Socket Errors & Glossary
<!-- Reference |  | What each refusal says about the limit behind it, and the words in one line each -->
| Error | Call | What happened | First look |
|---|---|---|---|
| `EMFILE` | `socket`, `accept` | this process has no descriptor left | `/proc/PID/limits` |
| `ENFILE` | `socket`, `accept` | the whole machine has none | `/proc/sys/fs/file-nr` |
| `EADDRINUSE` | `bind` with a port | a listener or resting connections hold it | `ss -ltnp`, then `SO_REUSEADDR` |
| `EADDRINUSE` | `bind` with port 0 | no port is free for all destinations | `IP_BIND_ADDRESS_NO_PORT` |
| `EADDRINUSE` | `connect` after `bind` | this label exists already, as in `tuples.py` on macOS. Linux says `EADDRNOTAVAIL` [[16]](#r16) | the port you chose |
| `EADDRNOTAVAIL` | `connect` | no free port toward this destination | `ss -tan state time-wait` |
| `EADDRNOTAVAIL` | `bind` | the address doesn't belong to this machine | `ip addr` |
| `EACCES` | `bind` | port below 1024 without the right | `CAP_NET_BIND_SERVICE` |
| `ECONNREFUSED` | `connect` | the machine answered, nobody listens | port and address of the listener |

| Formula | With the values of this page |
|---|---|
| new connections a second = ports / (life + 60 s) | 28,232 / 60 = 470.5 |
| busy connections in a pool = requests a second × time of one | 1,000 × 0.005 = 5 |
| sockets read = 1 + sockets per slot / 2 | 1 + 1.91 / 2 = 1.95 |
| client addresses for a load test = connections / 28,232, rounded up | 100,000 / 28,232, so 4 |

- **Bind bucket**: the kernel's record for one local port, with the sockets that use it.
- **Descriptor**: the integer through which a process uses an open file or socket.
- **Ephemeral port**: a port that the kernel lends to a client for one connection.
- **Established table**: the hash table of all sockets that have a complete label, also of those that are still greeting or resting.
- **Four-tuple**: source address, source port, destination address, destination port.
- **Listener**: a socket that only creates others, after `listen`.
- **Soft and hard limit**: the value that acts now, and the value up to which a process may raise it.
- **TIME_WAIT**: the 60 s in which a closed connection keeps its four-tuple.
- **Wildcard**: 0.0.0.0 or ::, every address of the machine.

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Linux 6.18, `net/ipv4/inet_hashtables.c`: lookup and port choice [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/inet_hashtables.c) | `read` |
| <a id="r2"></a>2 | Linux 6.18, `net/ipv4/tcp.c`: size of the tables, `tcp_mem`, buffers [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp.c) | `read` |
| <a id="r3"></a>3 | Linux 6.18, `include/net/tcp.h`: `TCP_TIMEWAIT_LEN` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/tcp.h) | `read` |
| <a id="r4"></a>4 | Linux 6.18, `net/ipv4/af_inet.c`: default range of ports [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/af_inet.c) | `read` |
| <a id="r5"></a>5 | Linux 6.18, `include/uapi/linux/fs.h`: `INR_OPEN_CUR` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/uapi/linux/fs.h) | `read` |
| <a id="r6"></a>6 | Linux 6.18, `fs/file.c`: `sysctl_nr_open` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/fs/file.c) | `read` |
| <a id="r7"></a>7 | Linux 6.18, `fs/file_table.c`: `files_maxfiles_init` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/fs/file_table.c) | `read` |
| <a id="r8"></a>8 | Linux 6.18, `Documentation/networking/ip-sysctl.rst` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/ip-sysctl.rst) | `read` |
| <a id="r9"></a>9 | netdev mailing list, patch with the layout of `tcp_sock`, 11 September 2025 [link](https://lists.openwall.net/netdev/2025/09/11/166) | `read` |
| <a id="r10"></a>10 | Linux 6.18, `net/ipv4/inet_connection_sock.c`: `inet_csk_find_open_port` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/inet_connection_sock.c) | `read` |
| <a id="r11"></a>11 | RFC 6335, IANA procedures for service names and ports, 2011 [link](https://www.rfc-editor.org/rfc/rfc6335.txt) | `read` |
| <a id="r12"></a>12 | RFC 6056, Recommendations for Transport-Protocol Port Randomization, January 2011 [link](https://www.rfc-editor.org/rfc/rfc6056.txt) | `read` |
| <a id="r13"></a>13 | Linux manual, `socket(7)` [link](https://man7.org/linux/man-pages/man7/socket.7.html) | `read` |
| <a id="r14"></a>14 | Linux manual, `IP_BIND_ADDRESS_NO_PORT(2const)` [link](https://man7.org/linux/man-pages/man2/IP_BIND_ADDRESS_NO_PORT.2const.html) | `read` |
| <a id="r15"></a>15 | systemd, NEWS at v258: limits for descriptors [link](https://raw.githubusercontent.com/systemd/systemd/v258/NEWS) | `read` |
| <a id="r16"></a>16 | Cloudflare, "How to stop running out of ephemeral ports and start to love long-lived connections" [link](https://blog.cloudflare.com/how-to-stop-running-out-of-ephemeral-ports-and-start-to-love-long-lived-connections/) | `read` |
| <a id="r17"></a>17 | Cloudflare, on the performance of port selection in Linux [link](https://blog.cloudflare.com/linux-transport-protocol-port-selection-performance/) | `read` |
| <a id="r18"></a>18 | Eric Dumazet, "tcp: use RCU lookup in __inet_hash_connect()", 2 March 2025 [link](https://github.com/torvalds/linux/commit/86c2bc293b8130aec9fa504e953531a84a6eb9a6.patch) | `read` |
| <a id="r19"></a>19 | WhatsApp, "1 million is so 2011", January 2012 [link](https://blog.whatsapp.com/1-million-is-so-2011) | `read` |
| <a id="r20"></a>20 | Cloudflare, on balancing connections between processes in Linux [link](https://blog.cloudflare.com/the-sad-state-of-linux-socket-balancing/) | `read` |
| <a id="r21"></a>21 | Linux 6.18, `net/core/secure_seq.c`: `secure_ipv4_port_ephemeral` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/core/secure_seq.c) | `read` |
| <a id="r22"></a>22 | Linux manual, `IP_LOCAL_PORT_RANGE(2const)` [link](https://man7.org/linux/man-pages/man2/IP_LOCAL_PORT_RANGE.2const.html) | `read` |
| <a id="r23"></a>23 | Linux manual, `accept(2)` [link](https://man7.org/linux/man-pages/man2/accept.2.html) | `read` |
| <a id="r24"></a>24 | Linux manual, `connect(2)` [link](https://man7.org/linux/man-pages/man2/connect.2.html) | `read` |
| <a id="r25"></a>25 | Linux manual, `udp(7)` [link](https://man7.org/linux/man-pages/man7/udp.7.html) | `read` |
| <a id="r26"></a>26 | containerd, pull request 8924, "Remove `LimitNOFILE` from `containerd.service`", 2023: values of `fs.nr_open` with systemd, and Debian's exception [link](https://github.com/containerd/containerd/pull/8924) | `read` |
| <a id="r27"></a>27 | Linux 6.18, `include/linux/jhash.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/jhash.h) | `read` |
| <a id="r28"></a>28 | Linux 6.18, `net/ipv4/tcp_ipv4.c`: reset without a socket, reuse of TIME_WAIT [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_ipv4.c) | `read` |
| <a id="r29"></a>29 | Linux 6.18, `net/ipv4/tcp_input.c`: a listener refuses an ACK [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_input.c) | `read` |
| <a id="r30"></a>30 | Linux 6.18, `net/ipv4/tcp_diag.c`: the two queues of a listener [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_diag.c) | `read` |
| <a id="r31"></a>31 | Linux 6.18, `Documentation/networking/proc_net_tcp.rst` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/proc_net_tcp.rst) | `read` |
| <a id="r32"></a>32 | Linux 6.18, `include/net/tcp_states.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/tcp_states.h) | `read` |
| <a id="r33"></a>33 | Cloudflare, "The quantum state of a TCP port", 20 March 2023 [link](https://blog.cloudflare.com/the-quantum-state-of-a-tcp-port/) | `read` |
| <a id="r34"></a>34 | Heroku, "Latency Incident Report: Socket Bind Before Connect", updated 30 March 2017 [link](https://www.heroku.com/blog/sockets-in-a-bind/) | `read` |
| <a id="r35"></a>35 | Lichess forum, "Peak Online Players!", page 1 [link](https://lichess.org/forum/general-chess-discussion/peak-online-players?page=1) | `read` |
| <a id="r36"></a>36 | Jim Calabro (Bluesky), "April 2026 Outage Post-Mortem", 10 April 2026 [link](https://pckt.blog/b/jcalabro/april-2026-outage-post-mortem-219ebg2) | `read` |
| <a id="r37"></a>37 | IANA, Service Name and Transport Protocol Port Number Registry [link](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) | `read` |
| <a id="r38"></a>38 | Lichess forum, "Peak Online Players!", page 2, posts of the developer revoof [link](https://lichess.org/forum/redirect/post/s0KCU4GE) | `read` |
| <a id="r39"></a>39 | Linux 6.18, `net/ipv4/udp.c`: when two sockets may share a port [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/udp.c) | `read` |
