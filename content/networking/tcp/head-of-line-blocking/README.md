<!-- NW-11.40 | deep | S -->
# Head-of-Line Blocking
`NW-11.40` [Networking](../../README.md) › Transport › TCP · about 45 minutes

Things that have nothing to do with each other stand in one line, the first one gets stuck, and all the others wait. That's head-of-line blocking. It's why one lost packet can freeze six pictures, and one reason why HTTP/3 left TCP behind. After this page you can find such a line in a protocol, a switch or a queue, compute what a loss costs in it, and say when more lines help and when they don't.

**Needs**: [Retransmission](../retransmission/README.md). **Leads to**: [HTTP/2](../../http-versions/http-2/README.md), [HTTP/3](../../http-versions/http-3/README.md), [QUIC](../../udp-quic/quic/README.md), [Message Ordering](../../../distributed-systems/delivery-guarantees/message-ordering/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The Driver of Car 4</a></td><td>Why 38 drivers with running engines can't leave an empty ramp</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Six Lanes, or No Lanes</a></td><td>Two other ferries, the same soup, and only six cars that wait</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Head-of-Line Blocking</a></td><td>The same lane inside your phone, 200 thousandths of a second long</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 10 minutes</td></tr>
    <!-- The Line -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Line</h3>
    <h8>Where it is, and how to divide it</h8></td>
    <td nowrap><code>OL-04</code></td><td><a href="#ol-04">One Ordered Byte Stream</a></td><td>What TCP promises, and what the promise costs when packet 40 is lost</td></tr>
    <tr><td nowrap><code>OL-05</code></td><td><a href="#ol-05">Blocking at Other Layers</a></td><td>Requests, sealed records, header tables, switches and logs: the same lane seven times</td></tr>
    <tr><td nowrap><code>OL-06</code></td><td><a href="#ol-06">Six Connections</a></td><td>What browsers did for many years, and what each extra lane costs</td></tr>
    <tr><td nowrap><code>OL-07</code></td><td><a href="#ol-07">Streams & Required Order</a></td><td>One connection, many orders: how HTTP/2 and QUIC divide it, and which data needs one line</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 19 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Packet 40 of 420</h8></td>
    <td nowrap><code>SM-08</code></td><td><a href="#sm-08">One Loss, Three Designs</a></td><td>What the browser has at each moment, with one connection, six, and streams</td></tr>
    <tr><td nowrap><code>KB-09</code></td><td><a href="#kb-09">Who Can See a Stream</a></td><td>The kernel's two queues, and the four bytes that TCP can't read</td></tr>
    <!-- What It Costs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>What It Costs</h3>
    <h8>Simulated</h8></td>
    <td nowrap><code>LR-10</code></td><td><a href="#lr-10">Loss Rate & Delay</a></td><td>One line against six and streams, from 1 loss in 10,000 to 2 in 100</td></tr>
    <tr><td nowrap><code>LR-11</code></td><td><a href="#lr-11">Order of Sending & Loss Bursts</a></td><td>When ten packets are lost in a row, streams can save nothing</td></tr>
    <!-- Other Lanes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Other Lanes</h3>
    <h8>The same thing in hardware and in a table</h8></td>
    <td nowrap><code>SW-12</code></td><td><a href="#sw-12">Switch Input Queues</a></td><td>Why a switch with free exits stops at 58.6 % of its speed</td></tr>
    <tr><td nowrap><code>HT-13</code></td><td><a href="#ht-13">Header Compression Tables</a></td><td>How a table that saves bytes ties independent streams together again</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What the reports say</h8></td>
    <td nowrap><code>RC-14</code></td><td><a href="#rc-14">QUIC at Google (2017)</a></td><td>How much faster it got, and which part of that was the blocking</td></tr>
    <tr><td nowrap><code>RC-15</code></td><td><a href="#rc-15">One Broken Network Card (Microsoft, 2016)</a></td><td>How one server took down half of a customer's servers, in a network that never drops</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no installation</h8></td>
    <td nowrap><code>BY-16</code></td><td><a href="#by-16">Three Ferries in Four Steps</a></td><td>From one max() to streams, dice, and a table that spoils them</td></tr>
    <tr><td nowrap><code>BY-17</code></td><td><a href="#by-17">Exercises</a></td><td>A late loss, a faster line, and a program without any order</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 1 minute</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-18</code></td><td><a href="#rf-18">What People Get Wrong</a></td><td>Six sentences that sound right, and what's wrong with them</td></tr>
    <tr><td nowrap><code>RF-19</code></td><td><a href="#rf-19">Formulas</a></td><td>Every formula of the page in one place</td></tr>
    <tr><td nowrap><code>RF-20</code></td><td><a href="#rf-20">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A ferry, 42 cars and a bowl of soup. No computer needed.

<a id="id-01"></a>
## `ID-01` The Driver of Car 4
<!-- The Idea | A scene | Why 38 drivers with running engines can't leave an empty ramp -->
A car ferry has reached the harbor. Below deck stand 42 cars, one behind the other in a single long lane. The ramp goes down, and eight cars a minute can drive off. In a little over five minutes everybody could be gone.

![A wide road with white lane lines leads to a white ferry whose front stands open. Cars wait in a row on the left, a truck and a yellow van stand in the middle](./figures/ferry-lanes.jpg)
*Figure 1: Cars in front of a ferry. White lines decide who stands behind whom, before anybody knows who will be late. Photo: Philip Halling, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Vehicles_boarding_ferry_-_geograph.org.uk_-_4055506.jpg). Cropped.*

Cars 1, 2 and 3 leave. Car 4 doesn't move. Its driver isn't there.

Behind it, in car 5, sits Pavla. She takes a choir to a train that leaves in ten minutes, and the station is eight minutes away. In car 6 sits Omar with an ice cream cake for a birthday. Both have their keys in the lock and their engines running. The ramp is free. None of that helps them, because there's no way around car 4.

![Three pictures. Pavla in car 5 asks why nobody moves. Lorens eats soup in the restaurant and has the key to car 4. Sverre calls the driver of car 4 over the loudspeaker](./figures/soup.svg)
*Figure 2: One driver is missing, and 38 others are stuck who did nothing wrong.*

Lorens, the driver of car 4, is upstairs in the restaurant and finishes his soup. Sverre, the deckhand, calls him over the loudspeaker. Five minutes pass before Lorens is back at his car.

![A lane in the shape of a U, seen from above. Car 4 stands first and is empty. Behind it stand cars 5 to 42 in six colors. The ramp is free](./figures/one-lane.svg)
*Figure 3: The colors are groups that travel together. The lane doesn't know them. It only knows who's in front.*

Then all of them drive off, and the choir's train has left. Pavla's car had no problem at any time. **It stood behind one.**

<a id="id-02"></a>
## `ID-02` Six Lanes, or No Lanes
<!-- The Idea |  | Two other ferries, the same soup, and only six cars that wait -->
The 42 cars belong to six groups of seven. Pavla's choir is one, Omar's birthday another. Car 4 leads a wedding: cars 4, 10, 16, 22, 28, 34 and 40 want to arrive one after the other, with Lorens in front. When the cars came on board, each group sent one car in turn, so they stand mixed.

**The second ferry** has six lanes, one for each group, and each lane has a ramp of its own. Lorens is at his soup again. In five lanes nobody notices. The 35 cars of the other groups leave, and only the six wedding cars behind him wait.

**The third ferry** has one wide deck without lanes, and one ramp. Whoever is ready drives off. Again 35 cars leave. The six wedding cars could leave too, but they don't want to: they've agreed to arrive in their order.

![Left a deck with six lanes, five are empty and in the fourth stand the seven wedding cars. Right a wide deck without lanes, on which only the seven wedding cars are left](./figures/two-ferries.svg)
*Figure 4: Five minutes later. Both ferries have kept the soup inside the wedding. The left one pays for it with six ramps and six crews.*

So there are two kinds of waiting. The wedding waits for Lorens because it wants its order. The choir waited for Lorens on the first ferry only because somebody had painted one lane. The first kind belongs to the matter. **The second kind is made by the line, and can be taken away.**

<a id="id-03"></a>
## `ID-03` Head-of-Line Blocking
<!-- The Idea |  | The same lane inside your phone, 200 thousandths of a second long -->
Your phone opens a page with six pictures. The server that keeps them cuts them into small pieces and sends the pieces off, one of each picture in turn. They travel over one connection, and they carry the numbers 1, 2, 3 and so on.

Piece 4 gets lost on the way. Piece 4 belongs to picture 4, as Lorens belongs to the wedding. Pieces 5 and 6 arrive, and they belong to pictures 5 and 6, Pavla's choir and Omar's birthday. But the system that runs your phone has promised to hand over everything in the order of the numbers. It keeps 5, 6 and everything after them back until piece 4 has been sent once more. For that time all six pictures stand still.

![A server sends pieces to a phone. In the phone the pieces 5 to 9 lie in a row behind the note piece 4 is missing. The program that shows six pictures doesn't get them yet](./figures/phone.svg)
*Figure 5: The pieces of five healthy pictures are already in your phone. The program that needs them isn't told.*

The other two ferries exist as well. Six lanes are **six connections**, one for each picture. The wide deck is one connection on which every piece says which picture it belongs to. Such a group with an order of its own is called a **stream**.

![Left six connections, each a line of its own that leads to one picture. Right one connection with mixed pieces that are sorted into six streams. In both only picture 4 waits](./figures/cure.svg)
*Figure 6: Piece 4 is still missing. Five pictures don't notice, on either side.*

| Word | On the ferry | What it means |
|---|---|---|
| Packet | a car | a small numbered piece of the data that travels on its own |
| Connection | the ferry with its single lane | an agreed link between two computers that keeps everything in order |
| Lost packet | the car whose driver is missing | a piece that never arrives |
| Retransmission | the loudspeaker, five minutes | the server sends the missing piece once more |
| Kernel | Sverre, who watches over the lane | the core of the system that runs your phone. It receives the pieces, and hands them to programs |
| Stream | a group of cars with its own order | a line of its own inside a shared connection |
| Head-of-line blocking | 38 cars behind a bowl of soup | everything behind the first in a line waits, needed or not |

**Where the picture stops being true.** Pavla is still on board. The pieces behind the lost one have already crossed the sea: they lie in your phone's memory, and all that's missing is the permission to use them. That's why they don't leave one by one afterwards, as cars do. As soon as the missing piece is there, the kernel hands over all of them at once. And car 4 is there without its driver, while a lost packet is gone completely.

**Where you've met it.** At the supermarket, behind the customer whose card doesn't work. In a lane for turning left, when you want to go straight on. And on a web page over a weak mobile network, where everything stops for a moment and then several pictures appear in one go.

**In one breath.** If things that don't need each other share one line, the first one that gets stuck stops them all. What's behind it is complete and still has to wait. More lines help, as long as each line holds only what really needs its order.

Where exactly does a computer paint this lane, and what does it cost to paint six?

# Level 2: How it works
The ferry becomes a connection between a **server**, a computer in Frankfurt that answers requests, and a phone in São Paulo. The rules for numbering, confirming and repeating are called **TCP** (Transmission Control Protocol), and the **kernel** on both sides follows them. A **packet** carries up to 1,448 **bytes** of a picture here, and a byte is about one letter of text. The **program** on the phone is a web browser. Programs ask servers in the language **HTTP**: "GET this picture", and the picture comes back as the answer. A **round trip** is the time from a question to its answer, and a **millisecond** (ms) is a thousandth of a second.

![Left the server: its program cuts six pictures, its kernel numbers all bytes in one row. Right the phone: packets 1 to 39 go into the receive queue and on to the program, packets 41, 42 and later into the out-of-order queue](./figures/parts.svg)
*Figure 7: Packet 40 is missing. What came before it may be read. What came after it is complete, and lies one queue too low.*

1. The server's program writes pieces of six pictures into one connection.
2. Its kernel numbers the bytes in one row, no matter which picture they belong to, and sends them in packets.
3. A packet reaches the phone. If it's the next one in the row, its bytes go into the **receive queue**, where the browser can read them.
4. If an earlier one is missing, they go into the **out-of-order queue**. The browser sees nothing of it.
5. The phone's kernel confirms every packet with a short note, an **acknowledgment**. From these notes the server learns about the hole, and sends the missing packet again.
6. The hole is closed, and everything behind it moves into the receive queue at once.

How the server finds the hole is the subject of [Retransmission](../retransmission/README.md). This page is about what stands behind it meanwhile.

## Reference page
| Parameter | Value | Origin |
|---|---|---|
| Round trip | 200 ms, 100 ms each way, as on the pages next door | set |
| The page | six pictures of 70 packets each = 420 packets. One picture is 70 × 1,448 = 101,360 bytes | set, calc |
| Order of sending | one packet of each picture in turn, so packet 40 belongs to picture 4. That shows the effect best. What browsers ask for stands in [LR-11](#lr-11) | set |
| Pace | one packet every 0.5 ms. With addresses and gaps a packet occupies 1,538 bytes, so that's 1,538 × 8 / 0.5 ms = 24.6 million bits a second. The path of the neighbor pages could carry 1 Gbit/s | set, calc |
| State of the connection | open and in use for a while, so that it may have the whole page on the way. In one round trip 200 / 0.5 = 400 packets leave | set |
| Random loss | 0.1 %, one packet of 1,000 | set |
| After a loss | the server keeps its pace. A real one slows down ([OL-06](#ol-06)), and every time on this page leaves that out | set |
| When a loss is noticed | when three later packets of the same connection have been confirmed. If fewer follow: after the first one and 50 ms more. If none follows: 400 ms after the last confirmation. Three is also the number in QUIC's rules [[4]](#r4) | set |
| Scale of the scene | a car is ten packets, a minute is 40 ms. 38 waiting cars become 380 packets, and the loudspeaker needs 5 × 40 = 200 ms. That's for counting only: the pictures take turns packet by packet, not car by car | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ol-04"></a>
## `OL-04` One Ordered Byte Stream
<!-- The Line | Where it is, and how to divide it | What TCP promises, and what the promise costs when packet 40 is lost -->
TCP is the first ferry. It promises a program one row of bytes, complete and in order [[1]](#r1). That's convenient: a program can write a file on one side and read it on the other without a thought about packets. But the promise covers the whole connection. The kernel doesn't know that there are pictures in it, so it can't know that packet 41 has nothing to do with packet 40.

Packet 40 leaves the server at 40 × 0.5 = 20 ms and should arrive at 120 ms. It gets lost, and its copy arrives at 321.5 ms. (**calc**, step by step in [SM-08](#sm-08))

| Packet | Picture | Arrives | Browser gets it | Waits for nothing |
|---|---|---:|---:|---:|
| 39 | 3 | 119.5 ms | 119.5 ms | 0 |
| 41 | 5, Pavla's | 120.5 ms | 321.5 ms | 201 ms |
| 42 | 6, Omar's | 121 ms | 321.5 ms | 200.5 ms |
| 420 | 6 | 310 ms | 321.5 ms | 11.5 ms |

380 packets wait, as 38 cars did. **The price of one loss is a round trip and a little more, and everybody in the line pays it.** Whether the end of the page suffers depends on the place of the loss. Here the server needs until 310 ms for the rest anyway, so the page is complete only 11.5 ms late. If packet 400 is lost, it's 191.5 ms.

How often does that happen? At 0.1 % loss a picture of 70 packets comes through whole with a probability of 0.999^70 = 93.2 %, so 6.8 % of the pictures have a hole of their own. The whole connection stays without a loss with 0.999^420 = 65.7 %, so 34.3 % of the pages have a hole, and nearly always all six pictures stand behind it (**calc**).

<a id="ol-05"></a>
## `OL-05` Blocking at Other Layers
<!-- The Line |  | Requests, sealed records, header tables, switches and logs: the same lane seven times -->
TCP isn't the only place with one lane. Programs, encryption and hardware paint their own, one above the other, and a cure at one level leaves the lines at the others. The words for the table:

- **TLS** is the encryption between browser and server. It seals the data in portions, called records, and a record can only be opened when it's complete.
- A **header** is a short line in front of an answer, such as `server: photos`. Both sides can keep a table of headers that they've already used, and then send only the number of an entry.
- A **switch** is a box with many cable sockets that passes packets from one cable to another.
- A **log** is a list of messages that programs read from front to back. It's often cut into several such lists, its **partitions**.

| Where | Who stands in line | What gets stuck | How the line is divided |
|---|---|---|---|
| Requests in HTTP/1.1 | the answers on one connection | a slow answer. Finished ones wait behind it ([HTTP Pipelining](../../http-versions/http-1-1/README.md#wb-15), which Chrome removed for this and other reasons [[15]](#r15)) | HTTP/2 marks every piece with the number of its answer |
| Send buffer of the server | what's been written but not sent yet | megabytes of an unimportant answer. An urgent one that's written later waits behind them, without any loss | keep little unsent data there, see [KB-09](#kb-09) |
| Encryption (TLS) | up to 16,384 bytes, sealed together in one record [[6]](#r6) | one missing packet of about 12: the record can't be opened | smaller records |
| **TCP** | all bytes of a connection | a lost packet | several connections, or streams |
| Header tables | answers that point to an earlier entry | the packet with that entry | write the header out, see [HT-13](#ht-13) |
| Switch | packets at one input | a packet whose exit is busy | one queue for each exit, see [SW-12](#sw-12) |
| Log of messages | messages of one partition, a row that's read in order | a message that crashes its reader | more partitions, one key per customer ([Message Ordering](../../../distributed-systems/delivery-guarantees/message-ordering/README.md), [Consumer Groups](../../../distributed-systems/messaging-models/consumer-groups/README.md)) |

The test is the same everywhere. Look at the thing in second place and ask: **does it need the first one, or does it only stand behind it?**

<a id="ol-06"></a>
## `OL-06` Six Connections
<!-- The Line |  | What browsers did for many years, and what each extra lane costs -->
The second ferry was the usual answer for a long time. A browser opens up to six connections to a server, one for each picture. A loss on the fourth stops picture 4 only.

It has a second advantage, which is often mistaken for the first. A sender that sees a loss also slows down, because it takes the loss for a sign of a crowded network ([Congestion Control](../congestion-control/README.md)). With one connection everything slows down. With six it's one of six.

Six ramps have their price:

| | One connection | Six connections |
|---|---|---|
| Opening | one round trip for TCP, one for encryption (TLS 1.3) | the same six times, side by side. Each one also starts slowly, with 10 packets |
| Loss noticed | after 3 more packets of the connection = 1.5 ms | after 3 more packets **of picture 4** = 18 packets = 9 ms |
| Packets without three followers | the last 3 | the last 3 of each connection = 18 |
| The seventh picture | gets its place among the others | waits until one of the six is finished: the line is back, one level higher |

(**calc** for the reference page) Six connections also take six shares of a crowded line from people who use one.

<a id="ol-07"></a>
## `OL-07` Streams & Required Order
<!-- The Line |  | One connection, many orders: how HTTP/2 and QUIC divide it, and which data needs one line -->
The third ferry keeps one ramp and gives up the lanes. For that, each piece has to say which group it belongs to. This mark is called a **stream**: a line of its own inside a shared connection. HTTP/1.1, HTTP/2 and HTTP/3 are three generations of the language between browser and server, and the two newer ones use streams:

- **[HTTP/2](../../http-versions/http-2/README.md)** cuts all answers into pieces, marks each with the number of its stream and mixes them on one TCP connection, so a slow answer no longer holds up a fast one, but TCP below still has one lane: "TCP head-of-line blocking is not addressed by this protocol" [[2]](#r2).
- **[QUIC](../../udp-quic/quic/README.md)**, the base of HTTP/3, takes the place of TCP. It has streams of its own and promises order only within each one, so a lost packet stops only the streams that had bytes in it [[3]](#r3).

Streams don't remove all waiting. The 63 later packets of picture 4 still wait for packet 40. If a packet holds bytes of three streams, its loss stops three, which is why QUIC's standard advises to put as few streams as necessary into one packet [[3]](#r3). And after a loss the whole connection slows down, because the streams share one road.

How many lines are right? As many as there are orders that somebody needs.

```mermaid
flowchart TB
  A["Can B be used<br/>without A?"] -->|"yes"| B["Is a late A<br/>still useful?"]
  A -->|"no"| C["Same line:<br/>B has to wait"]
  B -->|"yes"| D["Own lines:<br/>one stream each"]
  B -->|"no"| E["No line: send,<br/>and forget the loss"]
```
*Figure 8: Two questions decide it. Neither of them asks which protocol is newer.*

| Data | Lines |
|---|---|
| Six pictures of a page | one each |
| The bytes of one file | one. Splitting it only moves the wait into the program, which then has to sort the pieces ([BY-17](#by-17)) |
| Changes to bank accounts | one per account. Within an account "+100, −80" can't turn around |
| Messages of a chat | one per conversation |
| Positions in a game | none. The next one replaces the lost one. [UDP](../../udp-quic/udp/README.md) sends packets without order and without repeats |

In all this, nothing has been said about how much the lines save on a real path, and when they save nothing at all. What happens to packet 40, millisecond by millisecond?

# Level 3: Under the hood
One loss in slow motion, the bytes that decide who can see a stream, and the cases in which streams don't help. Statements about a kernel mean Linux 6.18.

<a id="sm-08"></a>
## `SM-08` One Loss, Three Designs
<!-- Slow Motion | Packet 40 of 420 | What the browser has at each moment, with one connection, six, and streams -->
The same loss hits all three ferries. Packets 41 and 42 belong to Pavla's picture 5 and Omar's picture 6.

![Three rows, each with a server, a queue in the phone's kernel and the browser. Packet 40 disappears. Packets 41 and 42 stop in the queue of the first row and go on to the browser in the other two. At 310 ms the first row holds 380 packets back and has no picture done, the others 63 and five](./figures/slow.svg)
*Figure 9: At 310 ms all packets except one are in the phone. With six connections or with streams five pictures are ready, with one connection none.*

| Time | What happens |
|---:|---|
| 20 ms | packet 40 leaves the server and gets lost |
| 120.5 ms | packet 41 arrives. One connection keeps it, the other two designs hand it out |
| 121.5 ms | packet 43 arrives, the third after the hole. Its acknowledgment leaves |
| 129 ms | with six connections only now three later packets of picture 4 are there: 46, 52 and 58 |
| 221.5 ms | the server has the third acknowledgment and sends 40 again. The fourth of the six connections does so at 229 ms |
| 310 ms | packet 420 arrives, the last one |
| 321.5 ms | the copy of 40 arrives, with six connections at 329 ms |

```text
$ python3 slowrun.py
            one connection           six connections          streams
            held   given  pictures   held   given  pictures   held   given  pictures
 119.5 ms       0      39       0        0      39       0        0      39       0
 120.0 ms       0      39       0        0      39       0        0      39       0
 121.5 ms       3      39       0        0      42       0        0      42       0
 129.0 ms      18      39       0        3      54       0        3      54       0
 221.5 ms     203      39       0       33     209       0       33     209       0
 310.0 ms     380      39       0       63     356       5       63     356       5
 321.5 ms       0     420       6       63     356       5        0     420       6
 329.0 ms       0     420       6        0     420       6        0     420       6
```

"Held" are complete packets that the browser can't have yet, "given" are those it has. The most that one connection holds back is 380 × 1,448 = 550,240 bytes. Streams hold back 63 × 1,448 = 91,224, all of them bytes of picture 4.

![Packets handed out over time. With streams the line rises evenly to 356. With one connection it stays at 39 from 119.5 to 321.5 ms and then jumps to 420](./figures/course.svg)
*Figure 10: Nothing for 202 ms, then 381 packets at once. That's the page that stops and then appears in one go. The curves of six connections and streams lie on each other until 321.5 ms. Computed by step2.py.*

**Streams aren't faster here. They're earlier.** Both designs have the last byte at 321.5 ms. The difference is what could be shown in between.

<a id="kb-09"></a>
## `KB-09` Who Can See a Stream
<!-- Slow Motion |  | The kernel's two queues, and the four bytes that TCP can't read -->
Sverre doesn't hold the cars back out of spite. He can't see groups. In the kernel this is one comparison for each packet: is its first byte the next one that I expect (`rcv_nxt`)? If so, it goes into the receive queue, if not, into the out-of-order queue, a tree sorted by byte number. When a hole is closed, `tcp_ofo_queue()` walks through the tree and moves everything that now fits [[7]](#r7).

Shortened from `tcp_data_queue()`:

```c
if (TCP_SKB_CB(skb)->seq == tp->rcv_nxt) {            /* the expected one */
        eaten = tcp_queue_rcv(sk, skb, &fragstolen);  /* the program may read it */
        if (!RB_EMPTY_ROOT(&tp->out_of_order_queue))
                tcp_ofo_queue(sk);                    /* and all that waited behind it */
}
```

So could the kernel hand out picture 5 early? Here's packet 40, once with HTTP/2 over TCP, once with QUIC. Encryption and the headers of the answer are left out, and each packet carries exactly one piece. The mark in front of it takes 9 of the 1,448 bytes, so 1,439 are picture.

```text
$ python3 wire.py
TCP segment    bytes 56,473 to 57,920 of the connection. That's all the kernel knows
  its content  00 05 9f 00 00 00 00 00 07 + 1,439 bytes of picture
QUIC frame     0e 0c 61 ba 45 9f + 1,439 bytes of picture
  read as      STREAM, stream 12, offset 8,634, length 1,439
  whole packet 28 (IP, UDP) + 11 (QUIC header) + 6 + 1,439 + 16 (seal) = 1,500 bytes
```

| Bytes | Meaning in HTTP/2 [[2]](#r2) | Bytes | Meaning in QUIC [[3]](#r3) |
|---|---|---|---|
| `00 05 9f` | length 1,439 | `0e` | a STREAM frame that has an offset and a length |
| `00` `00` | type DATA, no flags | `0c` | stream 12, the fourth that the browser opened (0, 4, 8, 12) |
| `00 00 00 07` | stream 7, the fourth that the browser opened (1, 3, 5, 7) | `61 ba` | offset 8,634 = 6 pieces × 1,439. The first two bits, `01`, say "two bytes long" |
| | | `45 9f` | length 1,439, written the same way |

Both name the stream. The difference is **who reads it and what it says about order**. In TCP the number 7 is content, and the kernel never looks at content. It would be encrypted, too. HTTP/2 also has no offset. Its pieces are placed by the order in which TCP delivers them, and where one piece ends the next header begins. If a stretch is missing, the browser can't even be sure where the next header starts. A QUIC frame carries its place within its stream, so it can be sorted without its neighbors.

**The same line on the server's side** needs no loss. What a program has written, the kernel sends in that order. If megabytes of a large picture lie unsent in the send buffer, an urgent answer written a moment later goes out behind them, whatever its stream says. The option `TCP_NOTSENT_LOWAT` limits the unsent bytes, and by default there's no such limit [[18]](#r18). With a small one the program decides late which piece comes next.

**Seeing it on a machine**: Linux counts packets that went into the out-of-order queue as `TcpExtTCPOFOQueue`, and those it had to throw away for lack of memory as `TcpExtTCPOFODrop` [[8]](#r8). `nstat -az TcpExtTCPOFOQueue` prints the first one (it needs Linux, and its output isn't shown here). A rising count means holes or packets that overtook each other. Whether somebody waited for nothing, only the program can tell.

<a id="lr-10"></a>
## `LR-10` Loss Rate & Delay
<!-- What It Costs | Simulated | One line against six and streams, from 1 loss in 10,000 to 2 in 100 -->
At 0.1 % nothing is lost on most pages, and on some a lot. The program throws dice for every packet and compares when each picture is complete with the time without loss.

```text
$ python3 compare.py rates
one lost packet, mean of all 420 places and all six pictures (ms later):
  one connection    97.2
  six connections   18.7
  streams           16.5
loss      pages with     a picture is late by (ms)
rate      a loss         one connection   six connections   streams
0.01 %      4.1%                4.2               0.8       0.7
0.03 %     11.8%               11.7               2.3       2.1
 0.1 %     34.3%               35.5               7.7       6.8
 0.3 %     71.7%               86.1              22.3      19.8
   1 %     98.5%              166.2              65.4      58.0
   2 %    100.0%              234.2             118.0     105.0
```

![Three curves over the loss rate. At 0.1 percent one connection is about 36 ms late, six connections and streams about 7. At 2 percent it is about 234 against 118 and 105](./figures/loss.svg)
*Figure 11: By waiting alone, one connection is the worst at each of these loss rates. Its distance to streams shrinks from six times to a little over two. The slowing down after a loss isn't in here. Computed by compare.py.*

**By hand, at 0.1 %.** A page loses 420 × 0.001 = 0.42 packets on average. The first lines of the output say what one loss costs, as the mean over all places that it can have. One connection: 0.42 × 97.2 = 40.8 ms. The dice give 35.5, because two losses on one page overlap: who waits already doesn't wait twice. Streams: a loss hits one picture of six, by 16.5 ms in the mean of all six, and 0.42 × 16.5 = 6.9 ms. The dice give 6.8. Hardly anything overlaps here, because two losses seldom hit the same picture.

**Read the curves with three things in mind:**

- **The gain has a ceiling, the number of streams.** At rare losses it's nearly six times. At 2 % each picture has about 70 × 0.02 = 1.4 losses of its own, and being separate saves less.
- **Six connections come out a little behind streams**, by the rule of the reference page. They notice a loss later, and each has its own end at which no three packets follow.
- **The model leaves out the slowing down after a loss.** So the curves say what the waiting costs, and not which design is faster on a real path with 1 or 2 % loss. There the slowing down can weigh more. A study of SPDY, the forerunner of HTTP/2, found that one connection helps with small files and little loss, and hurts with large files and much loss. As the reason it names the window: a loss makes the single connection reduce it, while with six only one of them does [[12]](#r12). QUIC has one connection too, so streams alone don't cure that part.

How large is loss in practice? One estimate is 0.01 % on fast cables and rarely more than 2 % on the worst mobile networks [[16]](#r16). At 0.01 % the whole matter costs 4.2 ms per picture on this page. That's why most people never notice which protocol they use.

<a id="lr-11"></a>
## `LR-11` Order of Sending & Loss Bursts
<!-- What It Costs |  | When ten packets are lost in a row, streams can save nothing -->
Networks often lose several packets in a row, because a full buffer throws away whatever arrives in that moment. Then it matters in which order the server mixes the pictures.

![Two rows of packets. In turn: ten lost packets hold pieces of all six pictures. One after another: they hold pieces of pictures 1 and 2](./figures/order.svg)
*Figure 12: The same ten places are lost. Sent in turn, the loss hits every stream, and there's nobody left who could go on.*

The program tries every place at which one packet, or ten in a row, can be lost:

```text
$ python3 compare.py order
                                    one connection             streams
the packets of      lost            pictures  each later       pictures  each later   complete at
six in turn          1 in a row        5.8       97 ms            1.0       17 ms       325 ms
six in turn         10 in a row        5.9      101 ms            5.9      101 ms       410 ms
one after another    1 in a row        3.5       74 ms            1.0       31 ms       253 ms
one after another   10 in a row        3.5       77 ms            1.1       35 ms       257 ms
```

- **Sent in turn, a burst makes streams useless**: 5.9 of 6 pictures are late, exactly as on one connection.
- **Sent one after another**, the burst hits 1.1 pictures, and the streams help again.
- **One after another is also better on average without any loss.** The first picture is complete at 135 ms and the last at 310, in the mean at 222.5. In turn all of them are complete at the very end, at 308.75 in the mean.

It has a price too: picture 6 shows nothing at all until 275.5 ms. For pictures that can be shown half finished, or for a slow answer that would block the row, mixing is better. A study in a test network found the same tension. With single random losses, mixing reduced the blocking between streams, without always making the page faster. With losses in bursts, mixing packet by packet did harm [[13]](#r13).

**Who decides?** The browser states a wish, and the server chooses. In the scheme of 2022 the wish has two parts: how urgent an answer is, and whether it's useful in pieces (`incremental`). If it isn't, which is the default, one after another is called the best strategy [[17]](#r17). The study above, of 2022, describes Chrome as a browser that asks for one after another. The source code of its version 143 marks pictures as useful in pieces, and scripts, fonts and style sheets as not [[19]](#r19). The mark is sent with HTTP/3. How far a server follows it is its own choice. If it still sends one after another, there's often only one stream on the way that could be blocked, or saved.

<a id="sw-12"></a>
## `SW-12` Switch Input Queues
<!-- Other Lanes | The same thing in hardware and in a table | Why a switch with free exits stops at 58.6 % of its speed -->
The best known calculation of this effect is about a box and not about a protocol. A **switch** connects many cables. In each time slot a grid of contacts, the **crossbar**, can bring one packet from each input to a different exit. If each input has one queue, only its first packet can leave.

![Two switches with three inputs. Left, input 2 has the packets A, B and C in one queue: A waits for its busy exit, and exit B is idle. Right, input 2 has a queue for each exit, and B leaves](./figures/switch.svg)
*Figure 13: B's exit is free, and B is there. It only stands behind A.*

**Two inputs, by hand.** Both always have packets, and each packet wants exit 1 or 2 by chance. With a probability of 1/2 the two first packets want different exits, and both leave. Otherwise only one does. On average (2 + 1) / 2 = 1.5 of 2 exits are busy = 75 %. With more inputs it gets worse, for two reasons. More first packets collide: if all of them were drawn anew in each slot, an exit would stay idle with the probability (1 − 1/N)^N, and for many inputs 63.2 % would be busy. But the losers aren't drawn anew. They stay in front with the same wish, pile up at the same exits, and collide again. Karol, Hluchyj and Morgan computed the limit in 1987: 2 − √2 = 58.6 % [[9]](#r9).

```text
$ python3 switch.py full
  2 inputs: 75.0% of the exits busy   (paper: 75.00%)
  4 inputs: 65.4% of the exits busy   (paper: 65.53%)
  8 inputs: 61.7% of the exits busy   (paper: 61.84%)
 16 inputs: 60.1% of the exits busy
 64 inputs: 59.0% of the exits busy
no limit:   58.6% = 2 - root of 2
```

The cure is the second ferry: each input gets a queue for every exit (**virtual output queues**). In 1999 it was proven that with these queues and a suitable rule for who goes next, a switch can reach 100 %, also if some exits are wanted more than others, as long as no input or exit gets more than it can carry [[10]](#r10). A simulation with a simpler rule, in which the inputs choose in a random order, comes close:

![Busy exits over the load. With one queue per input the curve bends at about 60 percent and stays there. With one queue per input and exit it follows the load to 99 percent](./figures/switch-load.svg)
*Figure 14: Up to 55 % load nobody notices the design. Then the queues grow without end, although 40 % of the exits are idle. Computed by switch.py.*

At 60 % load the bad switch has 479 packets left over after 6,000 slots, and at 70 % 9,374. The good one has 19 at 70 %. A line like this doesn't get slower step by step. It has a cliff. The price of the cure: 16 inputs need 16 × 16 = 256 queues instead of 16, and something has to choose for each slot who may go.

<a id="ht-13"></a>
## `HT-13` Header Compression Tables
<!-- Other Lanes |  | How a table that saves bytes ties independent streams together again -->
A shared line can also sneak back in. Every answer carries **headers**, short lines such as `server: photos`, and they repeat. So both sides keep a table. The server says once "entry 62 is `server: photos`", and later answers only say "62". That saves bytes, and it makes every later answer depend on the packet with the entry.

```mermaid
sequenceDiagram
  participant S as Server
  participant P as Phone
  S--xP: packet 1: picture 1,<br/>and the table's stream:<br/>62 = server: photos
  S->>P: packet 2: picture 2, 62
  Note over P: 62? Unknown.<br/>Picture 2 must wait
  S->>P: packet 1 again
  Note over P: 62 is known.<br/>1 to 6 can go on
```
*Figure 15: Picture 2 has its own stream and all its bytes. It lacks a word that was in the packet of picture 1.*

HTTP/2's compression, HPACK, relies on one order for everything, which TCP gives it. (62 is the first free number there, because 61 common headers are fixed in the standard [[20]](#r20). QPACK counts its own entries from 0.) In HTTP/3 the same scheme would bring the blocking back, so it got a new one, **QPACK** [[5]](#r5). New entries travel on a stream of their own, the encoder stream, and may share a packet with other data. Each block of headers says how many entries must have arrived before it can be read (Required Insert Count). If they haven't, its stream is blocked. The receiver confirms entries on a second stream, and it says how many streams may be blocked by the table at most (`SETTINGS_QPACK_BLOCKED_STREAMS`). **The default is 0**, and so is the size of the table. Whoever allows a table and leaves this at 0 is safe from the blocking: the sender may then point only to entries whose arrival has been confirmed, and writes everything else out. A higher value saves bytes and risks waiting. Step 4 of the program below shows the difference: 302 ms against about 101.

<a id="rc-14"></a>
## `RC-14` QUIC at Google (2017)
<!-- Real Cases | What the reports say | How much faster it got, and which part of that was the blocking -->
**What people saw.** Google had moved a large part of its own traffic from TCP to QUIC, and compared both in its services. The answers of Google Search came 8.0 % faster on desktop computers and 3.6 % on phones. The share of the time in which YouTube videos stood still to reload fell by 18.0 % on desktops and 15.3 % on phones [[11]](#r11).

**What happened inside.** The paper names the end of head-of-line blocking between streams as a goal of the design. But for Search it attributes most of the gain to something else: about 88 % of the desktop connections could send their request without waiting for a handshake. For video it points to the better repair of losses. The player had used two TCP connections, and losses on one can't be found with the help of the other. The chapter with the results doesn't mention head-of-line blocking, and gives no number for its share.

| Country | Mean shortest round trip | Packets sent again by TCP | Search faster: desktop, phone | Less time standing still: desktop, phone |
|---|---:|---:|---:|---:|
| South Korea | 38 ms | 1 % | 1.3 %, 1.1 % | 0.0 %, 10.1 % |
| USA | 50 ms | 2 % | 3.4 %, 2.0 % | 4.1 %, 12.9 % |
| India | 188 ms | 8 % | 13.2 %, 5.5 % | 22.1 %, 20.2 % |

**What to take from it.** The gain grows with distance and loss. That would fit the waiting of this page, and a saved handshake just as well, so it proves neither. On a short, clean path a desktop has little to win. And "QUIC is faster because it has no head-of-line blocking" is more than its builders claimed. A new ferry came with a wide deck, a faster ramp and a better loudspeaker. By the report the ramp did most for Search, and the loudspeaker helped the videos. How much the wide deck added, it doesn't say.

<a id="rc-15"></a>
## `RC-15` One Broken Network Card (Microsoft, 2016)
<!-- Real Cases |  | How one server took down half of a customer's servers, in a network that never drops -->
**What people saw.** A customer in one of Microsoft's data centers had an outage: half of their servers were affected and no longer counted as healthy. The paper of 2016 tells it as one of the few cases of its kind, without a date [[14]](#r14).

**What happened inside.** This network ran a kind of traffic that must not lose packets. So a switch whose buffer fills up sends a **pause frame** to the device before it: stop sending. That device fills up too, and pauses the one before it. A pause doesn't say "stop the packets for server 17". It stops a whole class of traffic on the cable.

![Three senders on the left, two switches, and three servers on the right. In the second switch packets for the broken server fill the buffer. In the first switch packets for two healthy servers stand behind one for the broken server, on a paused cable](./figures/pause.svg)
*Figure 16: The green and the pink packet have a free way to healthy servers. They stand on a cable that's been told to be quiet. Three servers stand here for many.*

**The cause.** An error in a network card stopped the part that receives packets. The card's buffer was full for good, and it sent more than 2,000 pause frames a second, without end. After the server was switched off and on again, the pauses were gone.

**What was changed.** Microsoft worked with the maker on the error, and built two guards. The card stops sending pauses if its receiving part has stood still for a while, by default 100 ms. The switch turns the lossless mode off for a port that can't get rid of its packets and still gets pauses. After that the authors saw no more such storms. They had been rare, a single-digit number among hundreds of thousands of servers. Pauses have eight classes, to keep the blocking apart, and here only two of them could be used for this traffic.

In the language of the ferry: car 4 broke down for good, and because nobody was allowed to leave the road, the jam reached back through the town to people who weren't going to the harbor. **A network that never drops a packet turns a stuck receiver into a stuck line.** Dropping is what keeps an ordinary network from it.

# Build your own
You build the three ferries: 420 packets, one loss, and three ways to form lines. Time is simulated, so the programs end quickly and print the same numbers every time. You need Python 3.9 or later. Save the files under the names shown in one folder, open a terminal there, and type what stands behind the `$`. Each file imports the ones before it. Take [`typed.py`](./build/typed.py) along too: it reads the packet numbers that you type, and refuses everything else.

<a id="by-16"></a>
## `BY-16` Three Ferries in Four Steps
<!-- Build Your Own | Python, no installation | From one max() to streams, dice, and a table that spoils them -->
**Step 1: one line.** The whole effect is one `max()`: nobody gets out before the latest of those ahead in the same line.

```python
# Step 1: one line. Six pictures travel in turn, packet 40 comes late, and nothing may pass it.
# Run: python3 step1.py
TOTAL, PICTURES, PACE, ONE_WAY = 420, 6, 0.5, 100     # packets, pictures, ms from one packet to the next, ms of travel


def picture(n):
    return (n - 1) % PICTURES + 1                     # packets 1 2 3 4 5 6 7 hold pictures 1 2 3 4 5 6 1


def hand_out(arrived, line):
    """When does the program get each packet? Never before those ahead of it in the same line."""
    handed, latest = {}, {}
    for n in sorted(arrived):
        place = line(n)
        latest[place] = handed[n] = max(latest.get(place, 0), arrived[n])
    return handed


if __name__ == "__main__":
    arrived = {n: n * PACE + ONE_WAY for n in range(1, TOTAL + 1)}
    arrived[40] = 321.5                               # lost, and sent once more
    handed = hand_out(arrived, lambda n: "the only line")
    for n in (39, 40, 41, 42, 420):
        print(f"packet {n:3}, picture {picture(n)}: arrives at {arrived[n]:5.1f} ms, is handed out at {handed[n]:5.1f} ms,"
              f" waits {handed[n] - arrived[n]:5.1f}")
    print("complete, and waiting for packet 40:", sum(handed[n] > arrived[n] for n in arrived), "packets")
```

```text
$ python3 step1.py
packet  39, picture 3: arrives at 119.5 ms, is handed out at 119.5 ms, waits   0.0
packet  40, picture 4: arrives at 321.5 ms, is handed out at 321.5 ms, waits   0.0
packet  41, picture 5: arrives at 120.5 ms, is handed out at 321.5 ms, waits 201.0
packet  42, picture 6: arrives at 121.0 ms, is handed out at 321.5 ms, waits 200.5
packet 420, picture 6: arrives at 310.0 ms, is handed out at 321.5 ms, waits  11.5
complete, and waiting for packet 40: 380 packets
```

**Step 2: three designs.** `lambda n: 0` is a function without a name: it takes n and returns 0, so all packets get the same line. The program now finds out by itself when the copy arrives. A design is two answers: which connection carries packet n, and in which line does it wait? Six connections and streams differ in the first answer only.

```python
# Step 2: find the loss, repair it, and compare three ways to form lines.
# Run: python3 step2.py 40        python3 step2.py 40-49        python3 step2.py 40 200
import sys
from step1 import ONE_WAY, PACE, PICTURES, TOTAL, hand_out, picture
from typed import numbers

RTT = 2 * ONE_WAY
# name: (which connection carries packet n, in which line it waits)
DESIGNS = {"one connection": (lambda n: 0, lambda n: 0),
           "six connections": (picture, picture),
           "streams": (lambda n: 0, picture)}


def arrivals(lost, connection, pace=PACE, again=None):
    """When each packet reaches the phone. A lost one is repaired by its own connection. again[n]: lost repairs."""
    first = {n: n * pace + ONE_WAY for n in range(1, TOTAL + 1)}
    arrived = dict(first)
    for n in lost:
        later = [m for m in range(n + 1, min(TOTAL, n + 200) + 1) if connection(m) == connection(n) and m not in lost][:3]
        if len(later) == 3:                           # three later ones have overtaken it
            noticed = first[later[2]] + ONE_WAY
        elif later:                                   # fewer: a quarter of a round trip of patience
            noticed = first[later[0]] + ONE_WAY + RTT / 4
        else:                                         # none: silence, and a probe after two round trips
            before = [m for m in range(1, n) if connection(m) == connection(n) and m not in lost]
            noticed = (first[before[-1]] if before else ONE_WAY) + ONE_WAY + 2 * RTT
        arrived[n] = noticed + ONE_WAY + 2 * RTT * (again or {}).get(n, 0)
    return arrived


def done(handed, content=picture):
    """When is each picture complete?"""
    times = {}
    for n, t in handed.items():
        p = content(n)
        times[p] = max(times.get(p, 0), t)
    return [times[p] for p in range(1, PICTURES + 1)]


if __name__ == "__main__":
    lost = numbers(sys.argv[1:] or ["40"])
    print("                   picture complete at (ms)                      packets that")
    print("                      1      2      3      4      5      6       had to wait")
    for name, (connection, line) in [("nothing lost", DESIGNS["streams"])] + list(DESIGNS.items()):
        arrived = arrivals(set() if name == "nothing lost" else lost, connection)
        handed = hand_out(arrived, line)
        waiting = sum(handed[n] > arrived[n] for n in arrived)
        print(f"{name:16}", *(f"{t:6.1f}" for t in done(handed)), f"{waiting:12}")
```

```text
$ python3 step2.py 40
                   picture complete at (ms)                      packets that
                      1      2      3      4      5      6       had to wait
nothing lost      307.5  308.0  308.5  309.0  309.5  310.0            0
one connection    321.5  321.5  321.5  321.5  321.5  321.5          380
six connections   307.5  308.0  308.5  329.0  309.5  310.0           63
streams           307.5  308.0  308.5  321.5  309.5  310.0           63
```

One loss makes six pictures late, or one. Now ten in a row, the case of [LR-11](#lr-11):

```text
$ python3 step2.py 40-49
                   picture complete at (ms)                      packets that
                      1      2      3      4      5      6       had to wait
nothing lost      307.5  308.0  308.5  309.0  309.5  310.0            0
one connection    326.0  326.0  326.0  326.0  326.0  326.0          371
six connections   333.5  331.0  331.5  332.0  332.5  333.0          371
streams           326.0  326.0  326.0  326.0  326.0  326.0          371
```

Every design has the same 371 packets waiting. With six connections it's even later, since each has to find its own holes.

**Step 3: dice.** Every packet can be lost, and every copy too. The program rolls for one page which packets get lost, and gives the same losses to all three designs. `zip` walks through two lists side by side, here the times with and without loss. `dict.fromkeys(DESIGNS, 0)` makes a table with a 0 for each design.

```python
# Step 3: roll dice. How much later is a picture complete, if every packet can get lost?
# Run: python3 step3.py 0.1        (percent of packets lost)
import math
import random
import sys
from step1 import TOTAL, hand_out
from step2 import DESIGNS, arrivals, done
from typed import percent

CLEAN = done(arrivals((), DESIGNS["streams"][0]))      # when the pictures are complete without a loss


def roll(rate, dice):
    """The packets that get lost on one page, and how often each repair is lost too."""
    lost, n = {}, 0
    while True:
        n += 1 + int(math.log(1 - dice.random()) / math.log(1 - rate))    # packets until the next loss
        if n > TOTAL:
            return lost
        lost[n] = 0
        while dice.random() < rate:
            lost[n] += 1


def later(lost, design, again=None):
    """By how many ms is each of the six pictures late?"""
    connection, line = DESIGNS[design]
    return [a - b for a, b in zip(done(hand_out(arrivals(lost, connection, again=again), line)), CLEAN)]


def average(rate, pages=4000, seed=1):
    dice, total = random.Random(seed), dict.fromkeys(DESIGNS, 0)
    for _ in range(pages):
        lost = roll(rate, dice)
        if lost:                                      # the same losses for all three
            for design in DESIGNS:
                total[design] += sum(later(lost, design, lost)) / 6
    return {design: t / pages for design, t in total.items()}


if __name__ == "__main__":
    rate = percent(sys.argv[1:])
    print(f"{rate} % of the packets lost, 4000 pages of six pictures. A picture is late by")
    for design, ms in average(rate / 100).items():
        print(f"  {design:16} {ms:6.1f} ms on average")
```

```text
$ python3 step3.py 0.1
0.1 % of the packets lost, 4000 pages of six pictures. A picture is late by
  one connection     35.2 ms on average
  six connections     7.7 ms on average
  streams             6.8 ms on average
```

`compare.py` in [LR-10](#lr-10) takes 10,000 pages, so its numbers differ a little.

**Step 4: break it.** The streams stay as they are, but their headers share a table. Lose packet 1, the one with the new entry.

```python
# Step 4, break it: the streams share a table for their headers, and the shared line is back.
# Run: python3 step4.py 1          python3 step4.py 1 plain
import sys
from step1 import PICTURES, hand_out, picture
from step2 import DESIGNS, arrivals, done
from typed import numbers

# Packet 1 also carries a piece of the encoder stream, a new entry of the table: "62 = server: photos". The headers of pictures 2 to 6
# say only "62". They stand at the start of each picture, so without the entry none of it can be used.
connection, line = DESIGNS["streams"]


def with_table(lost):
    arrived = arrivals(lost, connection)
    handed = hand_out(arrived, line)
    return {n: max(t, arrived[1]) for n, t in handed.items()}


if __name__ == "__main__":
    plain = sys.argv[-1] == "plain"                   # plain: every header is written out in full
    lost = numbers(sys.argv[1:len(sys.argv) - plain] or ["1"])
    handed = hand_out(arrivals(lost, connection), line) if plain else with_table(lost)
    print("headers written out" if plain else "headers point into the table")
    for p in range(1, PICTURES + 1):
        first = next(n for n in sorted(handed) if picture(n) == p)
        print(f"  picture {p}: first bytes usable at {handed[first]:5.1f} ms, complete at {done(handed)[p - 1]:5.1f} ms")
```

```text
$ python3 step4.py 1
headers point into the table
  picture 1: first bytes usable at 302.0 ms, complete at 307.5 ms
  picture 2: first bytes usable at 302.0 ms, complete at 308.0 ms
  picture 3: first bytes usable at 302.0 ms, complete at 308.5 ms
  picture 4: first bytes usable at 302.0 ms, complete at 309.0 ms
  picture 5: first bytes usable at 302.0 ms, complete at 309.5 ms
  picture 6: first bytes usable at 302.0 ms, complete at 310.0 ms
```

```text
$ python3 step4.py 1 plain
headers written out
  picture 1: first bytes usable at 302.0 ms, complete at 307.5 ms
  picture 2: first bytes usable at 101.0 ms, complete at 308.0 ms
  picture 3: first bytes usable at 101.5 ms, complete at 308.5 ms
  picture 4: first bytes usable at 102.0 ms, complete at 309.0 ms
  picture 5: first bytes usable at 102.5 ms, complete at 309.5 ms
  picture 6: first bytes usable at 103.0 ms, complete at 310.0 ms
```

The data of pictures 2 to 6 arrived at the same time in both runs. In the first one nobody could read it for 200 ms. All pictures are complete at the usual time, because the loss came so early. A short answer, one that fits into a packet, would have been late by the whole 200 ms.

<a id="by-17"></a>
## `BY-17` Exercises
<!-- Build Your Own |  | A late loss, a faster line, and a program without any order -->
**1.** Packet 400 is lost instead of packet 40. How many packets wait, and when is each picture complete, with one connection and with streams?

**2.** The line gets ten times as fast: a packet every 0.05 ms, and the whole page may still be on the way at once. Is head-of-line blocking less of a problem then?

**3.** Somebody proposes to give up order altogether: every packet is handed out when it arrives. What does picture 4 gain?

<details><summary>Answers</summary>

All three are in [`answers.py`](./build/answers.py), next to the steps. It calls the functions of steps 1 and 2 with other packets, another pace, and a line for each packet.

**1.**

```text
$ python3 answers.py 1
one connection  packet 400 arrives at 501.5 ms, 20 packets wait, complete at 501.5 501.5 501.5 501.5 501.5 501.5
streams         packet 400 arrives at 501.5 ms, 3 packets wait, complete at 307.5 308.0 308.5 501.5 309.5 310.0
```

Only 20 packets wait instead of 380, and still it's much worse for the reader. Nothing else is on the way that would hide the wait, so five healthy pictures are 191.5 to 194 ms late. The number of packets that wait isn't the damage.

**2.**

```text
$ python3 answers.py 2
a packet every   0.5 ms: picture 6 complete at 310.00 ms, with the loss at 321.50 ms,  11.50 later
a packet every  0.05 ms: picture 6 complete at 121.00 ms, with the loss at 302.15 ms, 181.15 later
a packet every 0.005 ms: picture 6 complete at 102.10 ms, with the loss at 300.22 ms, 198.12 later
0.05 ms, but only 400 on the way: complete at 301.00 ms, with the loss at 302.15 ms
```

No, it's more of a problem. The transfer shrinks from 310 to 121 ms, but the repair still takes a round trip. With a slow line the wait hides behind the rest of the transfer. With a fast one it's nearly the whole time. More speed doesn't help against distance.

The last line shows the condition. If only 400 packets may be on the way, the sender has to wait a round trip for permission to send the other 20, loss or not. The repair hides behind that wait, and the loss costs 1.15 ms.

**3.**

```text
$ python3 answers.py 3
packets that wait below: 0
packets of picture 4 that the program gets before packet 40: 63 = 91,224 bytes
picture 4 complete at 321.5 ms
```

Nothing below waits, and picture 4 is complete at the same moment as before. The browser now has 63 pieces behind a hole and has to keep and sort them itself. The queue has moved from the kernel into the program. That pays only if the program can use pieces out of order, as a video call or a download in parts can.

</details>

The other programs of the page are `slowrun.py`, `compare.py` (with `rates` or `order`), `switch.py` (with `full` or `load`) and `wire.py`. They print the tables of Level 3 and expect the steps in a folder `build` next to them.

# Reference
For looking up: wrong sentences with their correction, the formulas and the sources.

<a id="rf-18"></a>
## `RF-18` What People Get Wrong
<!-- Reference | To look things up | Six sentences that sound right, and what's wrong with them -->
| What people say | What's true |
|---|---|
| "The lost packet is what makes the page slow" | The packets behind it do. They're there, and may not be used ([OL-04](#ol-04)) |
| "HTTP/2 solved head-of-line blocking" | For requests. On TCP the lane below it stayed, and with one connection instead of six more stands in it ([OL-07](#ol-07)) |
| "HTTP/3 has no head-of-line blocking" | None between streams with separate packets. Within a stream it stays, and if a burst hits all streams, all wait ([LR-11](#lr-11)) |
| "More bandwidth fixes it" | The wait is a round trip. A faster line makes it stand out more, as long as the sender may use it ([BY-17](#by-17)) |
| "QUIC is faster because of its streams" | Google's report gives the handshake and the repair of losses as reasons, and no number for the streams ([RC-14](#rc-14)) |
| "Every kind of order is a mistake" | Without order somebody else has to sort. The mistake is one order for things that don't need each other ([OL-07](#ol-07)) |

<a id="rf-19"></a>
## `RF-19` Formulas
<!-- Reference |  | Every formula of the page in one place -->
| Quantity | Formula |
|---|---|
| Wait behind a loss | round trip + time until three later packets of the connection have followed |
| Arrival of the copy, packet n, one connection | 0.5 n + 1.5 + 300 ms, for n up to 417 |
| Most data held back | speed × wait, if the transfer lasts that long and that much may be on the way |
| Chance that n packets come through whole | (1 − loss rate)^n |
| Late on average, rare losses | packets × loss rate × mean delay of one loss. With s streams in turn: about divided by s |
| Limit of a switch with one queue per input | 2 − √2 = 58.6 % for many inputs, 75 % for two |

<a id="rf-20"></a>
## `RF-20` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9293, "Transmission Control Protocol (TCP)", 2022, section 2.2 [link](https://www.rfc-editor.org/rfc/rfc9293.txt) | `read` |
| <a id="r2"></a>2 | RFC 9113, "HTTP/2", 2022, sections 1 and 4.1 [link](https://www.rfc-editor.org/rfc/rfc9113.txt) | `read` |
| <a id="r3"></a>3 | RFC 9000, "QUIC: A UDP-Based Multiplexed and Secure Transport", 2021, sections 2, 13, 16 and 19.8 [link](https://www.rfc-editor.org/rfc/rfc9000.txt) | `read` |
| <a id="r4"></a>4 | RFC 9002, "QUIC Loss Detection and Congestion Control", 2021, section 6.1.1 [link](https://www.rfc-editor.org/rfc/rfc9002.txt) | `read` |
| <a id="r5"></a>5 | RFC 9204, "QPACK: Field Compression for HTTP/3", 2022, sections 1, 2.1.2 and 5 [link](https://www.rfc-editor.org/rfc/rfc9204.txt) | `read` |
| <a id="r6"></a>6 | RFC 8446, "The Transport Layer Security (TLS) Protocol Version 1.3", 2018, section 5.1 [link](https://www.rfc-editor.org/rfc/rfc8446.txt) | `read` |
| <a id="r7"></a>7 | Linux 6.18, `net/ipv4/tcp_input.c`, functions `tcp_data_queue` and `tcp_ofo_queue` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_input.c) | `read` |
| <a id="r8"></a>8 | Linux kernel documentation, "SNMP counter", part "TCP out of order" [link](https://docs.kernel.org/networking/snmp_counter.html) | `read` |
| <a id="r9"></a>9 | Karol, Hluchyj, Morgan, "Input Versus Output Queueing on a Space-Division Packet Switch", IEEE Transactions on Communications, December 1987 [link](https://web.stanford.edu/class/cs244/papers/InputvsOutput.pdf) | `read` |
| <a id="r10"></a>10 | McKeown, Mekkittikul, Anantharam, Walrand, "Achieving 100% Throughput in an Input-Queued Switch", IEEE Transactions on Communications, August 1999 [link](https://web.stanford.edu/class/cs244/papers/mckeown02.pdf) | `read` |
| <a id="r11"></a>11 | Langley and others, "The QUIC Transport Protocol: Design and Internet-Scale Deployment", SIGCOMM 2017 [link](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/46403.pdf) | `read` |
| <a id="r12"></a>12 | Wang and others, "How Speedy is SPDY?", NSDI 2014 [link](https://www.usenix.org/system/files/conference/nsdi14/nsdi14-paper-wang_xiao_sophia.pdf) | `read` `exp` |
| <a id="r13"></a>13 | Sander and others, "Analyzing the Influence of Resource Prioritization on HTTP/3 HOL Blocking and Performance", TMA 2022 [link](https://www.comsys.rwth-aachen.de/fileadmin/papers/2022/2022-sander-h3-prio-hol.pdf) | `read` `exp` |
| <a id="r14"></a>14 | Guo and others, "RDMA over Commodity Ethernet at Scale", SIGCOMM 2016, sections 4.3 and 6.2 [link](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/rdma_sigcomm2016.pdf) | `read` |
| <a id="r15"></a>15 | The Chromium Projects, "HTTP Pipelining" [link](https://www.chromium.org/developers/design-documents/network-stack/http-pipelining/) | `read` |
| <a id="r16"></a>16 | Marx, "Head-of-Line Blocking in QUIC and HTTP/3: The Details", Web Performance Calendar, 2020 [link](https://calendar.perfplanet.com/2020/head-of-line-blocking-in-quic-and-http-3-the-details/) | `read` |
| <a id="r17"></a>17 | RFC 9218, "Extensible Prioritization Scheme for HTTP", 2022, section 4 [link](https://www.rfc-editor.org/rfc/rfc9218.txt) | `read` |
| <a id="r18"></a>18 | Linux kernel documentation, "IP Sysctl", entry `tcp_notsent_lowat` [link](https://docs.kernel.org/networking/ip-sysctl.html) | `read` |
| <a id="r19"></a>19 | Chromium 143.0.7499.40, `resource_request_utils.cc`, function `ShouldLoadIncremental` [link](https://raw.githubusercontent.com/chromium/chromium/143.0.7499.40/third_party/blink/renderer/platform/loader/fetch/resource_request_utils.cc), and the comment on `priority_incremental` in `http_request_info.h` [link](https://raw.githubusercontent.com/chromium/chromium/143.0.7499.40/net/http/http_request_info.h) | `read` |
| <a id="r20"></a>20 | RFC 7541, "HPACK: Header Compression for HTTP/2", 2015, appendix A [link](https://www.rfc-editor.org/rfc/rfc7541.txt) | `read` |
