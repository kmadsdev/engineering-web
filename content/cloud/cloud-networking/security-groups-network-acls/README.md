<!-- NW-13.21 | deep | M -->
# Security Groups & Network ACLs
`NW-13.21` [Cloud](../../README.md) › Cloud Services › Cloud Networking · about 61 minutes

Two filters decide who may talk to a computer in a cloud. One stands at the computer itself and remembers whom it let in. The other stands at the border of the neighborhood and remembers nothing. Most connections that fail in a cloud without any error message fail at one of the two. After this page you can say at which one, you can compute when the memory of the first is full, and you have built both.

**Needs**: nothing for Level 1. For Level 2, [Virtual Private Cloud (VPC)](../virtual-private-cloud/README.md) and [Three-Way Handshake](../../../networking/tcp/three-way-handshake/README.md) help. **Leads to**: [Public & Private Subnets](../public-private-subnets/README.md), [Network Segmentation](../../../security/hardening/network-segmentation/README.md), [Flow Logs](../../../networking/network-troubleshooting/flow-logs/README.md), [Network Policies](../../../devops-platform/cluster-networking-storage/network-policies/README.md), [Private Endpoints (PrivateLink)](../private-endpoints/README.md), [Connection Pooling](../../../data-storage/query-performance/connection-pooling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Guest List & Notebook</a></td><td>Why Greta may come back without being asked again</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Board at the Gate</a></td><td>Why guests stand at the gate with their coats on</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Full Notebook</a></td><td>Why the band is turned away although it's on the list</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Garden to a Cloud</a></td><td>What door, gate, list and notebook are in a data center</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Security Groups -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Security Groups</h3>
    <h8>The list at the door</h8></td>
    <td nowrap><code>SG-05</code></td><td><a href="#sg-05">Security Group Rules</a></td><td>What a rule says, and how you add one</td></tr>
    <tr><td nowrap><code>SG-06</code></td><td><a href="#sg-06">Security Group References</a></td><td>How a group can be the source of a rule, and across which networks</td></tr>
    <!-- Network ACLs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Network ACLs</h3>
    <h8>The board at the gate</h8></td>
    <td nowrap><code>NA-07</code></td><td><a href="#na-07">Network ACL Rule Order</a></td><td>What the numbers in front of the rules do</td></tr>
    <tr><td nowrap><code>NA-08</code></td><td><a href="#na-08">Ephemeral Ports</a></td><td>Which ports the answers need, and who picks from which range</td></tr>
    <!-- Use and Choice -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Use and Choice</h3>
    <h8>Which tool, how much of it</h8></td>
    <td nowrap><code>RM-09</code></td><td><a href="#rm-09">Security Group Quotas</a></td><td>How many rules and groups one interface can have</td></tr>
    <tr><td nowrap><code>RM-10</code></td><td><a href="#rm-10">Filter Choice & Other Clouds</a></td><td>Which of the two for which task, and what Azure and Google do</td></tr>
    <tr><td nowrap><code>RM-11</code></td><td><a href="#rm-11">Connection Failure Symptoms</a></td><td>What the caller sees, and which filter or program is behind it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Packet Walk -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Packet Walk</h3>
    <h8>One question, one answer, two filters</h8></td>
    <td nowrap><code>PW-12</code></td><td><a href="#pw-12">Six Packets in Slow Motion</a></td><td>Which rule or which line lets each of the six packets pass</td></tr>
    <tr><td nowrap><code>PW-13</code></td><td><a href="#pw-13">Missing Return Rule</a></td><td>How it looks when nobody wrote the line for the way out, and what the log shows</td></tr>
    <tr><td nowrap><code>PW-14</code></td><td><a href="#pw-14">Five-Tuple & Table Entry</a></td><td>Which 13 bytes name a connection, and what one line of the table looks like</td></tr>
    <tr><td nowrap><code>PW-15</code></td><td><a href="#pw-15">Filter Location</a></td><td>On which piece of hardware the door is, and why the machine's owner can't open it</td></tr>
    <!-- Connection Tracking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Connection Tracking</h3>
    <h8>A memory with an end</h8></td>
    <td nowrap><code>CT-16</code></td><td><a href="#ct-16">Tracked Connections per Instance</a></td><td>How fast the table fills, and what happens when it's full</td></tr>
    <tr><td nowrap><code>CT-17</code></td><td><a href="#ct-17">Tracked Connection Idle Timeout</a></td><td>Why a pool that worked for years is dead one morning, and which setting repairs it</td></tr>
    <tr><td nowrap><code>CT-18</code></td><td><a href="#ct-18">Untracked Flows & Rule Removal</a></td><td>Who stays connected after you delete the rule that let them in</td></tr>
    <!-- Rules over the Years -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Rules over the Years</h3>
    <h8>The list that only grows</h8></td>
    <td nowrap><code>RL-19</code></td><td><a href="#rl-19">Open & Unused Rules</a></td><td>How fast an open port is found, and how to delete a rule that nobody may need</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Datadog, September 2021</a></td><td>How clients that ask too often filled the table of machines they no longer needed</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Microsoft, December 2019</a></td><td>How one changed rule opened a database, and who noticed</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Four steps, five exercises</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Packet Filter in Four Steps</a></td><td>How to build the list, the notebook, the board, and the last page</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Five tasks, from a wrong port range to a table that makes room</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Errors, formulas, terms, sources</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Ten sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Limits & Formulas</a></td><td>The sums of this page in one place</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A summer party in a walled garden, a man with a notebook and a board that can't remember. No computer needed.

<a id="id-01"></a>
## `ID-01` Guest List & Notebook
<!-- The Idea | A scene | Why Greta may come back without being asked again -->
A company gives a summer party. 700 people are invited, and the garden has a high wall around it. The party starts at 17:00.

![An open iron gate in a high brick wall. Behind it a path leads into a garden](./figures/garden-gate.jpg)
*Figure 1: A walled garden in Britain. Look at the wall more than at the gate: because there's no other way in, one person at this spot can decide about everybody. Photo: Jeff Gogarty, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Garden_gate_with_church_-_geograph.org.uk_-_7345001.jpg). Scaled down.*

At the garden door stands Mr. Okafor. He has two things in his hands. One is the **guest list**. It's short: all staff, and the band. The other is a **notebook** with 500 lines, still empty.

Greta from the sales department has parked on the street, on spot 418. She chose the spot herself, it was free. Now she's at the door.

![Four pictures. Greta arrives, the list says all staff. Mr. Okafor writes Greta, spot 418 into the notebook. She goes out to the car, he finds the line. She comes back with the cake, he finds the line again and doesn't read the list](./figures/greta.svg)
*Figure 2: The list is read once. After that, the line in the notebook speaks for Greta, in both directions.*

Look at the third picture. Nowhere is it written that staff may *leave*. Mr. Okafor doesn't need such a rule. Whoever goes out is somebody he let in, and he can look that up.

A stranger isn't on the list. Mr. Okafor looks past him and says nothing at all. That's the custom of this house: whoever isn't let in gets no answer. The stranger doesn't know if he was refused or just not heard.

<a id="id-02"></a>
## `ID-02` The Board at the Gate
<!-- The Idea |  | Why guests stand at the gate with their coats on -->
Ten meters in front of the garden door, a gate leads to the street. For the first hour it simply stands open. At 18:00 the owner of the house gets worried about people from the street and hangs a board on it.

![The party from the side. On the left Greta next to her car on spot 418. Then the gate with a board: line 10, in, staff and band, and a last line, nobody else. Ten meters further the garden door with Mr. Okafor, his list and his notebook. On the right guests in the garden](./figures/garden.svg)
*Figure 3: Two controls, one behind the other. At the door stands somebody with a notebook. At the gate hangs a board.*

The board has numbered lines. Everybody who passes the gate reads it from the top. The first line that fits decides. The last line, with a star, always fits, and it says: nobody else.

![Three pictures. Paul arrives at 18:10, line 10 lets him in. At 18:20 he wants to go out, and no line speaks of leaving. At 19:30 Greta and Paul stand at the gate and can't get out](./figures/coats.svg)
*Figure 4: The owner thought of everybody who comes in, and of nobody who goes out. A board can't know that Paul came in ten minutes ago.*

The owner did nothing silly. With Mr. Okafor, "staff may come in" was enough, because he remembers. A board doesn't. For it, coming in and going out are two different things, and each needs its own line.

<a id="id-03"></a>
## `ID-03` The Full Notebook
<!-- The Idea |  | Why the band is turned away although it's on the list -->
Every hour 125 guests arrive. Each gets a line in the notebook. A guest who says goodbye is crossed out. But hardly anybody does. They walk out with a wave, and Mr. Okafor can't know if they're going to the car or going home. So he leaves the line.

At 21:00 he has written for four hours: 4 x 125 = 500 lines. The notebook is full. And now the band arrives.

![Three pictures. At 21:00 the band says good evening, they're on the list, but the notebook has 500 of 500 lines. Mr. Okafor doesn't answer. Inside, among about 200 guests, Greta asks where the band is](./figures/band.svg)
*Figure 5: The garden isn't full, and the band is on the list. What's full is the memory of the man at the door.*

A guest stays 1.6 hours on average, so only about 125 x 1.6 = 200 people are in the garden. 300 of the 500 lines belong to people who went home long ago. Whoever is already in the notebook goes in and out as before and notices nothing. Only new guests are ignored. That's what makes this failure so hard to find: ask anybody inside, and all is well.

The guests at the gate could leave at 19:35, because the owner had written a second line on the board by then. The notebook took longer: only at 21:10 does Mr. Okafor understand why the band is still outside.

![Three pictures. At 19:35 the board has a new line 20, out, spots 328 to 609, and Greta with 418 may leave. At 21:10 the notebook has a new rule, 2 hours without a sign and the line is crossed out, and the band comes in. Paul, who sat on the lawn for three hours, says it's me again, and nobody answers](./figures/cures.svg)
*Figure 6: Two cures and the price of the second one.*

1. **19:35: the board gets a line for the way out.** It can't say "whoever came in". But guests go back to their cars, and the spots where staff parks are known: 328 to 609. So the line says: out to these spots, yes.
2. **21:10: old lines are crossed out.** Whoever hasn't passed the door for two hours loses their line. Most guests pass him once and then stay inside, so about 125 x 2 = 250 lines are in use, half of the notebook.
3. **That has a price.** Paul went to his car once, came back at 19:40 and sat quietly on the lawn for three hours. At 22:40 he wants to pass and says "it's me again". There's no line for him anymore, so he gets no answer. He has to introduce himself like a new guest, and nobody tells him so.

<a id="id-04"></a>
## `ID-04` From the Garden to a Cloud
<!-- The Idea |  | What door, gate, list and notebook are in a data center -->
A web shop consists of many computers. One takes the orders, another one keeps them. The one that keeps them, the database, should answer to the first and to nobody else in the world. So it needs a door with somebody at it.

A cloud gives you both controls of the party. The **security group** is Mr. Okafor. He stands directly at one computer, and he remembers. The **network ACL** is the board. (ACL is short for access control list, a list of who may pass.) It hangs at the border of a whole neighborhood of computers, and it doesn't.

![Four things in a row. Checkout is Greta. The network ACL is the board at the gate, at the border of a subnet. The security group is Mr. Okafor at the door, on the way into one machine. The orders database is the garden](./figures/cloud.svg)
*Figure 7: The same order as at the party: first the border of the neighborhood, then the door of the one machine.*

| Word | At the party | In plain words |
|---|---|---|
| **Security group** | Mr. Okafor with his list | rules at one computer that say who may talk to it |
| **Network ACL** | the board at the gate | numbered rules at the border of a group of computers, for each direction |
| **Connection** | Greta's visit | a conversation between two programs, with many messages in both directions |
| **Port** | the parking spot, the garden door | a number that names one end of a conversation on a computer |
| **Connection tracking** | the notebook | the table of all conversations that were let through |
| **Stateful, stateless** | remembers, doesn't remember | with such a table, or without one |
| **Timeout** | crossed out after two hours | how long a silent conversation is remembered |
| **Drop** | no word | a message is thrown away and nobody is told |

**Where the picture stops being true.** Greta walks to and fro herself. In a connection, messages go out from both ends, and the ones going out are the answers of the garden. A guest also needs a minute for the way, a message less than a thousandth of a second. And at a party there's one Mr. Okafor. In a cloud every computer has its own, Greta's as well: at home somebody already checked if she may go to parties at all.

**Where you've met it.** Your router at home is a Mr. Okafor. It lets you out to any website, writes that down, and lets the answers in. A call from outside that belongs to no line is dropped. If a game or a remote session has "connection lost" after a long break, a crossed-out line is a frequent reason. And almost every online shop, bank or game that runs in a cloud has such a door in front of each of its machines.

**In one breath**: a filter that remembers judges only the first message of a conversation and lets all the others through because it knows them. A filter that doesn't remember judges every message in both directions, so the way back needs a rule of its own. And a memory has an end: when it's full, newcomers are ignored without a word, although every rule allows them.

How do you write such a list, what does the board look like in a real network, and how do you find out which of the two said nothing?

# Level 2: How it works
The party is now Marola, a shop that sells tickets on the internet. Greta is a connection from **checkout**, the program that takes orders. The garden is the **orders database**. Spot 418 becomes port 41822, and the spots 328 to 609 become the ports 32768 to 60999.

These words are needed from here on:

- **Address**: four numbers from 0 to 255 that name a machine, such as 10.40.96.15. A computer stores it as 32 zeros and ones, called bits. **Range**: 10.40.0.0/19 means that the first 19 of these 32 are fixed. The other 13 are free, so it's 2 x 2 x ... x 2 (13 times) = 8,192 addresses, from 10.40.0.0 to 10.40.31.255. **0.0.0.0/0** fixes nothing, so it means every address in the world.
- **Packet**: a message of up to a few thousand bytes with sender and receiver in front. **TCP** makes a connection out of packets. It begins with **SYN** ("may I?"), **SYN-ACK** ("yes, and may I?") and **ACK** ("yes"). **FIN** is the goodbye, and **RST**, a reset, means "there's no such connection".
- **Client, server**: the client begins the conversation, the server waits for it. The database listens on port **5432**. The client's port is picked by its operating system for each connection. Such a port is called **ephemeral**.
- **Instance**: a rented machine in a cloud. **Interface**: its virtual network card. A security group hangs on an interface.
- **VPC**: a private network of your own inside the cloud. **Subnet**: a part of such a network with its own range of addresses. **Zone**: one or more data centers that are meant to fail alone. A **Region** has several of them.
- **Query**: a question to a database. **Pool**: connections that a program keeps open so that it doesn't have to start anew for each query.
- **Load balancer**: a machine in front of several equal ones, which spreads the visitors among them. Customers reach checkout through it, on port 443, the usual one for encrypted web pages.
- **Inbound, outbound**: into the machine or subnet, or out of it. AWS also writes **ingress** and **egress**.
- **Round trip**: the time for a packet there and one back, between these two machines about 0.6 ms.

![Four filters in a row between checkout and the orders database: the group of checkout, the ACL of its subnet, the ACL of the data subnet, the group of the database. The question passes check 1 to 4 by rules. The answer passes check 5 by memory, 6 and 7 by rule 100, 8 by memory](./figures/eight.svg)
*Figure 8: Between two subnets a connection needs a yes at eight places. Six of them come from rules and two from memory.*

One question and its answer take this way:

1. Checkout sends to port 5432. Its own security group lets it out and writes a line.
2. The ACL of checkout's subnet has a rule for the way out.
3. The ACL of the database's subnet has a rule for the way in.
4. The database's security group finds the rule "5432 from checkout" and writes a line.
5. The answer goes to port 41822. No rule of the database speaks about that, but the line does.
6. The ACL of the database's subnet needs a rule for the way out to port 41822.
7. The ACL of checkout's subnet needs one for the way in.
8. Checkout's group finds its own line.

Inside one subnet only 1, 4, 5 and 8 remain, because an ACL judges what crosses the border. So a service can work in one zone and fail in the next with identical security groups.

## Reference rules
| Thing | Value | Origin |
|---|---|---|
| Checkout | 10.40.12.7, group `sg-checkout`, subnet 10.40.0.0/19 in zone A | set |
| Orders database | 10.40.96.15, group `sg-orders-db`, subnet 10.40.96.0/20 in zone B | set |
| `sg-checkout` | out: everything. In: 443 from the load balancer | set |
| `sg-orders-db` | in: 5432 from `sg-checkout`, 5432 from `sg-boxoffice`. Out: no rule | set |
| ACL of the data subnet | in: rule 100, 5432 from 10.40.0.0/19. Out: rule 100, ports 32768 to 60999 to 10.40.0.0/19 | set |
| ACL of the application subnet | toward the data subnet the mirror image: out 5432, in 32768 to 60999. Its lines for the load balancer (443 in, the answer ports out) are left out here | set |
| Requests of checkout | 220 per second, time limit for connecting 2 s | set |
| Box office | 12 instances x 20 connections = 240, quiet from 22:00 to 08:00 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The rules for the other zones look the same and are left out. Limits and defaults are those of Amazon's cloud AWS, read on December 22 and 23, 2026, unless another cloud is named.

<a id="sg-05"></a>
## `SG-05` Security Group Rules
<!-- Security Groups | The list at the door | What a rule says, and how you add one -->
Mr. Okafor's list only says who may come in. A security group is the same: it holds **allow** rules and nothing else. Each names a protocol, a range of ports, and a source (or a target, for the way out). What no rule allows is dropped.

- **Order doesn't matter**, because there's no "but not you". If one rule allows a packet, it passes.
- **Several groups add up.** An interface with two groups has the rules of both.
- **You can't block one address.** "Everyone but 203.0.113.9" can't be said here. That's a task for the network ACL.
- **Default**: a new group has no rule for the way in and one that allows everything out [[9]](#r9).
- **It costs nothing extra** [[35]](#r35).

This command, typed in a terminal with AWS's own tool `aws`, adds the rule that lets checkout in. The first line says what to do, the others are the group that gets the rule, the protocol, the port and the source:

```bash
aws ec2 authorize-security-group-ingress \
    --group-id sg-0db5432aa10960015 --protocol tcp --port 5432 \
    --source-group sg-0c4e41822aa100012
```

```json
{ "Return": true,
  "SecurityGroupRules": [ {
      "SecurityGroupRuleId": "sgr-01afa97ef3e1bedfc",
      "GroupId": "sg-0db5432aa10960015",
      "IsEgress": false,
      "IpProtocol": "tcp", "FromPort": 5432, "ToPort": 5432,
      "ReferencedGroupInfo": { "GroupId": "sg-0c4e41822aa100012" } } ] }
```

The form is that of AWS's command line reference [[31]](#r31), the group numbers are invented, and two fields with the number of the customer's account are left out. `IsEgress: false` means "for the way in". `FromPort` and `ToPort` are the first and last port of a range, not client and server. That's a frequent misreading.

AWS says that a change is propagated "as quickly as possible", with a small delay [[30]](#r30), and names no time. A program that adds a rule and connects in the same second needs a second try.

Sources: [[1]](#r1)[[9]](#r9)[[11]](#r11)[[30]](#r30)[[31]](#r31)[[35]](#r35)

<a id="sg-06"></a>
## `SG-06` Security Group References
<!-- Security Groups |  | How a group can be the source of a rule, and across which networks -->
The list at the door says "all staff", not 40 names. When somebody new is hired, the list stays right. A rule can do that too: its source is another group. "5432 from `sg-checkout`" means the private addresses of all interfaces that carry this group right now. Checkout's machines may change with every new version of the program, and nobody touches the rule.

| Between | Group as source, way in | Group as target, way out |
|---|---|---|
| the same network (VPC) | yes | yes |
| two networks joined directly (called peering), in the same Region | yes | yes |
| the same, but in two Regions | no, use address ranges | no |
| two networks at the same transit gateway (a central router) | yes, if the option is on | **no** |
| two transit gateways that are joined | no | no |
| a private endpoint (PrivateLink: a service of another network that appears as an interface in yours), reached through a transit gateway | no, use address ranges | no |

- **It lends nothing.** The database doesn't get the rules of `sg-checkout`. The name only stands for a set of addresses.
- **Private addresses only.** If checkout reaches the database by a public address, the reference doesn't match.

Sources: [[9]](#r9)[[10]](#r10)[[11]](#r11)[[39]](#r39)

<a id="na-07"></a>
## `NA-07` Network ACL Rule Order
<!-- Network ACLs | The board at the gate | What the numbers in front of the rules do -->
The board is read from the top, and the first line that fits decides. A network ACL works exactly so: the lowest number first, and after a match nothing more is read. That's why it can also **deny**. Here is the way out of the data subnet, with one range blocked:

| Rule | Ports | Target | Verdict |
|---:|---|---|---|
| 90 | all | 10.40.31.0/24, a part of the application subnet | deny |
| 100 | 32768 to 60999 | 10.40.0.0/19 | allow |
| * | all | everything | deny |

An answer to 10.40.31.8 port 41822 fits rule 90 and rule 100. 90 is read first, so it's dropped. If the deny had the number 110, it would never be reached for these ports. Leave gaps between the numbers for the rule that you'll need one night.

- **One ACL per subnet.** An ACL can serve several subnets, but a subnet has exactly one.
- **The default ACL allows everything**, in both directions, and many teams leave it so. Then the security groups do all the work.
- **Some traffic passes by both filters**: questions to the network's own name server, which turns names into addresses, and to the metadata service, the address where a machine asks who it is and which keys it may use. The clock service and a few others are on the same list [[2]](#r2)[[35]](#r35).

Sources: [[2]](#r2)[[12]](#r12)[[35]](#r35)

<a id="na-08"></a>
## `NA-08` Ephemeral Ports
<!-- Network ACLs |  | Which ports the answers need, and who picks from which range -->
Greta chose spot 418 herself, so the line for the way out had to cover every spot that staff could have chosen. For a real answer it's the same: it goes to the port that the client's operating system picked a moment ago. Different systems pick from different ranges.

![Port numbers from 0 to 65535 as a line. The rule covers 32768 to 60999. Linux lies fully inside, Windows sticks out on the right, a NAT gateway on both sides. Port 41822 is marked](./figures/ports.svg)
*Figure 9: The rule was written for Linux. Whoever picks a port outside the green field gets no answer. Computed by limits.py.*

```text
$ python3 limits.py ports
Linux            0 of 28,232 = 0.0% dropped
Windows      4,536 of 16,384 = 27.7% dropped
NAT gateway 36,280 of 64,512 = 56.2% dropped
```

**One row by hand**: a NAT gateway (many machines share its public address, see [Internet & NAT Gateways](../internet-nat-gateways/README.md)) picks from 1024 to 65535, that's 65,535 - 1,024 + 1 = 64,512 ports. The rule covers 60,999 - 32,768 + 1 = 28,232 of them, and 64,512 - 28,232 = 36,280 are left without an answer: 56.2 %. This assumes that all ports are picked equally often.

The symptom is nasty: **about every second connection works.** People look for a broken server, and it's a board with a line that's too short.

- **The usual rule is 1024 to 65535.** AWS's documentation names it as the range that covers all kinds of clients [[2]](#r2).
- **A wide line for answers is also a wide door.** "In, 1024 to 65535" on a subnet includes port 5432 for *new* connections, because the board can't see who began. Behind it only the security group protects the database.

Sources: [[2]](#r2)[[4]](#r4)

<a id="rm-09"></a>
## `RM-09` Security Group Quotas
<!-- Use and Choice | Which tool, how much of it | How many rules and groups one interface can have -->
Mr. Okafor compares every newcomer with his whole list. So does the filter at an interface, and AWS limits how long that list can get, as a product of two numbers.

| Quota | Default | Can grow to |
|---|---:|---|
| Rules per group, for each direction. Rules for the longer, newer addresses (IPv6) are counted apart | 60 | 1,000 / groups per interface |
| Groups per interface | 5 | 16, if the product allows it |
| **Product** | 60 x 5 = 300 | **1,000** |
| Groups per Region | 2,500 | more on request |
| Network ACL rules, for each direction | 20 | 40, and AWS warns of slower packets |

- **You choose one**: with 5 groups per interface, 200 rules each. With 200 rules per group a sixth group isn't possible.
- **What a rule costs**: another group as source counts as 1, however many members it has. Many address ranges can be stored under one name (a *prefix list*) and used as one source. Your own list counts with its **maximum** size: with 3 entries and room for 50 it uses 50 of the 60 rules. A list that AWS manages counts with a fixed weight that AWS publishes for it.
- **The way out is almost always a reference.** One rule for `sg-checkout` replaces one address per machine.

Sources: [[9]](#r9)[[12]](#r12)

<a id="rm-10"></a>
## `RM-10` Filter Choice & Other Clouds
<!-- Use and Choice |  | Which of the two for which task, and what Azure and Google do -->
Mr. Okafor for daily life, the board for the few things that nobody at the door may change. That's also how most networks are built.

| You want to | Tool | Why |
|---|---|---|
| let checkout reach the database | security group | follows the machines, remembers answers |
| block one range | network ACL, a deny with a low number | groups have no deny |
| cut running connections at once | network ACL | doesn't respect lines in the notebook |
| make sure that no team opens the data subnet to the internet | network ACL that only the network team can change | teams change their groups, not the border |
| block 50,000 attacking addresses | neither. A web firewall, which reads requests in front of the shop, or protection in front of the network | an ACL ends at 40 rules per direction |

A deny list is first aid, not a defense. In a study of 2021, 85 % of the attacking addresses were seen on a single day only [[13]](#r13).

Other clouds have **one** filter where AWS has two. In Azure and in [Google Cloud](../../providers/google-cloud/README.md) it remembers *and* has numbers:

| | AWS security group | AWS network ACL | Azure network security group | Google Cloud firewall rule |
|---|---|---|---|---|
| Remembers | yes | no | yes | yes |
| Can deny | no | yes | yes | yes |
| Order | none | by number | by priority | by priority |
| Hangs on | interface | subnet | interface, subnet or both | the network, for all or marked machines |
| Silent connection forgotten after | 350 s or 5 days | nothing to forget | a flow timeout that can be set | 10 minutes |

Sources: [[1]](#r1)[[2]](#r2)[[13]](#r13)[[22]](#r22)[[23]](#r23)

<a id="rm-11"></a>
## `RM-11` Connection Failure Symptoms
<!-- Use and Choice |  | What the caller sees, and which filter or program is behind it -->
Mr. Okafor gives no reasons. But *how* a connection fails tells you a lot, above all the time that passes until the error.

| What the caller sees | After | Who does that |
|---|---|---|
| "connection refused" | one round trip, here 612 µs | **no filter.** The packet arrived, and no program listens on the port |
| "connection timed out" | 131 s on a current Linux, or the program's own limit | a missing rule for the way in, a missing rule for the **answer**, a full table, a wrong route, or a dead machine |
| about every second connection times out | the same | an ACL that covers only a part of the answer ports, or only one of two subnets |
| works in one zone, not in the other | the same | an ACL. Inside one subnet it isn't asked |
| old connections work, new ones time out | the same | the rule was taken away, and running connections survive that ([CT-18](#ct-18)). Or the table is full |
| connected long ago, the next query hangs | 15 minutes or more with the defaults of Linux, less if the program has its own limit | the line was crossed out during a silence |
| connected long ago, the next query gets a reset | one round trip | a load balancer or NAT gateway forgot the connection. Those two do send a reset [[32]](#r32)[[33]](#r33) |
| small answers arrive, large ones hang | until the program gives up | somewhere on the way packets may only be smaller. The message that says so comes in ICMP, a protocol of its own for error messages, and an ACL without a rule for it drops it [[34]](#r34). See Jumbo Frames & MTU in [Virtual Private Cloud](../virtual-private-cloud/README.md) |

```mermaid
flowchart TB
  A["It doesn't connect"] --> B{"How long until<br/>the error?"}
  B -->|"at once: refused"| C["Network is fine.<br/>Look at the program"]
  B -->|"seconds to minutes"| D{"Does it work from<br/>the same subnet?"}
  D -->|"yes"| E["ACL or route.<br/>Rule for the answers?"]
  D -->|"no"| F{"Do old connections<br/>still work?"}
  F -->|"yes, only new ones fail"| G["Group rule removed?<br/>If not: table full,<br/>read the counters"]
  F -->|"no"| H["Group of the target,<br/>group of the caller"]
```
*Figure 10: Three questions lead to the suspect. None of them needs access to the rules. The counters are two numbers that the machine itself can print, see [CT-16](#ct-16).*

Whoever gets no answer asks again, and waits longer each time so as not to flood a busy network. The 131 s are the sum of the waits between these [repeated SYNs](../../../networking/tcp/three-way-handshake/README.md): 4 times one second, then 1 + 2 + 4 + 8 + 16 + 32 = 63 s, and a last wait of 64 s [[4]](#r4). A service with 220 requests per second and a time limit of 2 s holds 440 requests that wait for nothing. So set the time limit for connecting yourself.

Sources: [[2]](#r2)[[4]](#r4)[[32]](#r32)[[33]](#r33)[[34]](#r34)

You know the rules now. But what exactly does the notebook hold, where does it lie, and how fast does it fill?

# Level 3: Under the hood
Greta's visit on a clock, the bytes that are compared, the size of the notebook, and two real cases.

| Parameter | Value | Origin |
|---|---|---|
| Way from checkout to the database | first packet 604 µs, every later one 306 µs | [First Packet in Slow Motion](../virtual-private-cloud/README.md), calc |
| Checkout sends its query after the ACK | 10 µs later | set |
| The database thinks | 2,000 µs | set |
| Free lines in the table | 136,812 | the sample output in AWS's documentation [[8]](#r8), **not** a limit of any type of machine |
| Idle time, TCP | 432,000 s = 5 days. On machines of the generation Nitro v6 it's 350 s | [[1]](#r1) |
| Idle time of a SYN without an answer | 60 s | from Datadog's report [[16]](#r16). An article by AWS says 120 s [[14]](#r14), and the user guide names no value |

AWS doesn't publish how its filter is built. What the documentation says is marked with a source. Where bytes or structures are shown, they're those of the open standards and of Linux, which solves the same task with a table called **conntrack**.

<a id="pw-12"></a>
## `PW-12` Six Packets in Slow Motion
<!-- Packet Walk | One question, one answer, two filters | Which rule or which line lets each of the six packets pass -->
Greta arrives, goes out to the car, and comes back. Here is the same on a clock, seen from the database's side, checks 3 to 6 of the eight. Three packets open the connection, one brings the query, one the answer, and one says "got it".

![Slow motion in eight steps. The SYN passes the gate by line 100 and the door by the list, and a line is written. The SYN-ACK passes the door by the notebook and the gate by line 100 of the way out. ACK, query, answer and the last ACK pass the door by the notebook and the gate by line 100](./figures/six-packets.svg)
*Figure 11: The list is read for one packet of six, the board for all six. The times come from step3.py.*

```text
$ python3 step3.py
      604 µs  SYN     in   gate: line 100 | door: list, new line | 1 in notebook
      604 µs  SYN-ACK out  door: notebook | gate: line 100 | 1 in notebook
    1,216 µs  ACK     in   gate: line 100 | door: notebook | 1 in notebook
    1,226 µs  query   in   gate: line 100 | door: notebook | 1 in notebook
    3,226 µs  answer  out  door: notebook | gate: line 100 | 1 in notebook
    3,838 µs  ACK     in   gate: line 100 | door: notebook | 1 in notebook
```

| µs | Packet | Gate: network ACL | Door: security group | At the party |
|---:|---|---|---|---|
| 604 | SYN, in | rule 100, port 5432 | the **list** allows it, a line is written | "Greta, from sales!" |
| 604 | SYN-ACK, out | rule 100 of the way out, port 41822 | the line | out to the car |
| 1,216 | ACK, in | rule 100 | the line | back with the cake |
| 1,226 | query, in | rule 100 | the line | |
| 3,226 | answer, out | rule 100 of the way out | the line | |
| 3,838 | ACK, in | rule 100 | the line, seen again | |

By hand: 604 + 306 + 306 = 1,216. The query follows 10 µs later. 1,226 + 2,000 = 3,226, and a way there and back later, 3,226 + 612 = 3,838.

- **Twelve checks for six packets**, on this side alone. Checkout's side has twelve more. Of all 24, twelve are rules of an ACL, two are rules of a security group, and ten are lines in a notebook.
- **What's left out**: PostgreSQL first checks the password, which takes several more packets. For the filters they're all like the query.
- **The line belongs to the connection, not to the machine.** A second connection from checkout has another port, so it's a newcomer: the list is read again, and a second line is written.

Sources: [[1]](#r1)[[2]](#r2)

<a id="pw-13"></a>
## `PW-13` Missing Return Rule
<!-- Packet Walk |  | How it looks when nobody wrote the line for the way out, and what the log shows -->
Now the guests stand at the gate with their coats on. The data subnet's ACL has no rule for the way out. Everything else is right.

```text
$ python3 step3.py noexit
      604 µs  SYN     in   gate: line 100 | door: list, new line | 1 in notebook
      604 µs  SYN-ACK out  door: notebook | gate: DROP | 1 in notebook
1,000,604 µs  SYN     in   gate: line 100 | door: notebook | 1 in notebook
1,000,604 µs  SYN-ACK out  door: notebook | gate: DROP | 1 in notebook
2,000,604 µs  SYN     in   gate: line 100 | door: notebook | 1 in notebook
2,000,604 µs  SYN-ACK out  door: notebook | gate: DROP | 1 in notebook
```

The database got the question three times, and each time it answered. Its own security group let the answers pass. Then they were dropped at the border. Checkout's operating system hears nothing and repeats the SYN after one second, and once more after another. Then checkout's own limit of 2 s ends the attempt. The filter at the door finds the line of the first one, so there's still only one line. The program shows only the answers to these three SYNs. A real Linux also repeats an unanswered SYN-ACK by itself, five times in about half a minute [[4]](#r4).

That's why two people who look at this problem contradict each other. Somebody at checkout sees SYNs without an answer and says "the database is dead". Somebody at the database sees question and answer and says "the network is fine". Both are right about what they see.

**The proof is in the flow log.** That's a list that the cloud can write of all connections at an interface. Here are the two lines for the database's interface in AWS's default format:

```text
2 123456789010 eni-0db5432aa10960015 10.40.12.7 10.40.96.15 41822 5432 6 3 180 1798012800 1798012860 ACCEPT OK
2 123456789010 eni-0db5432aa10960015 10.40.96.15 10.40.12.7 5432 41822 6 8 480 1798012800 1798012860 REJECT OK
```

| Field | First line | Means |
|---|---|---|
| version, account, interface | `2 123456789010 eni-0db5...` | where it was seen |
| from, to | `10.40.12.7 10.40.96.15` | the two addresses |
| from port, to port | `41822 5432` | in the second line it's the other way round |
| protocol | `6` | TCP |
| packets, bytes | `3 180` | three SYNs of 60 bytes. In the second line 8 SYN-ACKs, 480 bytes: 3 answers and 5 repeats, if Linux does both. Not measured |
| start, end | `1798012800 1798012860` | seconds since January 1, 1970 |
| verdict | `ACCEPT` or `REJECT` | what the filters decided |
| status of the log | `OK` | nothing is missing |

The format and this pattern are documented [[20]](#r20)[[21]](#r21), the values are ours. **ACCEPT for the question and REJECT for the answer** can only be the ACL, because a security group lets the answers of a known connection pass. A single REJECT for the question can be either of them: the log doesn't say which filter it was, nor which rule.

A line sums up at most one minute on newer machines, and it arrives in the log about 5 minutes later. So it's a tool for the search, not an alarm [[21]](#r21).

Sources: [[2]](#r2)[[4]](#r4)[[20]](#r20)[[21]](#r21)

<a id="pw-14"></a>
## `PW-14` Five-Tuple & Table Entry
<!-- Packet Walk |  | Which 13 bytes name a connection, and what one line of the table looks like -->
"Greta, spot 418, garden door" is enough for Mr. Okafor. A filter needs five numbers: protocol, two addresses, two ports. Together they're called the **five-tuple**. They stand at fixed places in every packet, here in the SYN:

![The first 40 bytes of the SYN in rows of 4 bytes. Marked with 1 to 5: protocol 06, source address 10.40.12.7, target address 10.40.96.15, source port 41822, target port 5432](./figures/syn-bytes.svg)
*Figure 12: Five fields out of nineteen name the connection. The first 20 bytes are the IP header, the next 20 the TCP header. The 20 bytes of options are left out. Computed by packet.py.*

```text
$ python3 packet.py
0000  45 00 00 3c 1c 46 40 00 40 06 9e 10 0a 28 0c 07
0010  0a 28 60 0f a3 5e 15 38 00 00 03 e8 00 00 00 00
0020  a0 02 fa f0 cd db 00 00 02 04 05 b4 04 02 08 0a
0030  00 0f 42 40 00 00 00 00 01 03 03 07
60 bytes
byte  9  protocol       06          6
byte 12  source address 0a 28 0c 07 10.40.12.7
byte 16  target address 0a 28 60 0f 10.40.96.15
byte 20  source port    a3 5e       41822
byte 22  target port    15 38       5432
byte 33  flags          02          2
```

Read the third row of the figure: byte 9 is `06`, so it's TCP. Bytes 20 and 21 are `a3 5e`. As a number that's 163 x 256 + 94 = 41,822. All five together have 1 + 4 + 4 + 2 + 2 = **13 bytes**. The filter doesn't look at the query, the user or the password.

Byte 33, `02`, is the SYN flag. It's not a part of the five, but it says whether somebody begins or continues.

**One line of a table.** On a Linux machine you can see the notebook. For our connection it would look so:

```text
ipv4     2 tcp      6 431999 ESTABLISHED src=10.40.12.7 dst=10.40.96.15 sport=41822 dport=5432 src=10.40.96.15 dst=10.40.12.7 sport=5432 dport=41822 [ASSURED] mark=0 use=1
```

- `6` is the protocol. `431999` are the **seconds that the line still has**. Each packet sets the clock back to 432,000.
- `ESTABLISHED` is the state. After the SYN alone it's `SYN_SENT`, and the line lives for only 120 s [[25]](#r25).
- **The five numbers stand there twice**, once for each direction. So the answer is found just as fast as the question, without turning anything around.
- `[ASSURED]` means that the handshake was completed, all three packets of it. If the table is full, Linux sacrifices lines *without* this mark first.

The layout comes from the kernel's source [[36]](#r36), the values are ours. In memory the five numbers of one direction have a structure of 40 bytes: 16 + 2 + 2 for the source (an address field that's large enough for IPv6, the port, the kind of address) and 16 + 2 + 1 + 1 for the target (address, port, protocol, direction) [[27]](#r27). Both directions together take 80 bytes, before state, clock and pointers.

**Lookup** doesn't read the table from the top. The five numbers are mixed into one number (a hash), and that says in which of the up to 262,144 buckets the line lies [[25]](#r25). So a table with a million lines is hardly slower than one with a thousand: each line stands there twice, and 2,000,000 / 262,144 makes about 8 per bucket. What it needs is memory, and that's its limit.

Sources: [[25]](#r25)[[26]](#r26)[[27]](#r27)[[36]](#r36)[[37]](#r37)[[38]](#r38)

<a id="pw-15"></a>
## `PW-15` Filter Location
<!-- Packet Walk |  | On which piece of hardware the door is, and why the machine's owner can't open it -->
Mr. Okafor doesn't stand in the garden. He stands *in front of* the door, and no guest inside can send him home. A security group is outside of the rented machine as well: whoever breaks into the database and becomes its administrator can switch off every firewall inside the machine, but not this one.

![A green circuit board as long as a hand, with a metal bracket, a socket for a network cable, and one large black chip](./figures/network-card.jpg)
*Figure 13: A simple network card for a PC. The cable goes in on one side, the contacts at the edge lead to the computer. Look at how little is in between: one chip that only passes data on. The cards of a cloud have the same place between cable and computer, but carry processors, memory and programs of their own. Photo: Harke, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:GB_Network_PCI_Card.jpg). Scaled down.*

- **At AWS** the network of a machine runs on separate **Nitro cards**, "physically separate" from the main board with the customers' machines [[29]](#r29). AWS doesn't say in detail how the table is laid out there.
- **At Azure** the way is described in a paper: software decides about the first packet of a connection. Then the finished decision is stored in a chip on the network card under the exact five numbers, and all later packets are handled there [[28]](#r28). It's Mr. Okafor with a fast assistant who only knows the notebook.
- **The table has two owners.** The datacenter's filter has one table for each rented machine. If the machine runs Linux with its own firewall or Kubernetes, there's a second one inside. The case of [Datadog](#rc-20) turns on this: one was full, the other wasn't.
- **The network ACL** belongs to the subnet, and AWS doesn't say on which device it's checked. For the walk that makes no difference.

Sources: [[16]](#r16)[[28]](#r28)[[29]](#r29)

<a id="ct-16"></a>
## `CT-16` Tracked Connections per Instance
<!-- Connection Tracking | A memory with an end | How fast the table fills, and what happens when it's full -->
The notebook had 500 lines, and at 125 guests an hour it was full after four hours. The rule behind it has two factors: **lines = new connections per second x seconds that a line stays.** A connection that ends with a goodbye (FIN) or a reset gives its line back soon. One whose other side just vanishes stays until the idle time is over: a machine that was switched off, a laptop that was closed.

![Lines in the table against connections per second, both axes logarithmic, for 60 s, 350 s and 5 days. A dashed line marks 136,812 free lines. The line of 350 s crosses it at 391 per second, the line of 5 days is above it from the start](./figures/lines.svg)
*Figure 14: The same traffic needs 1,200 lines or 8.6 million, depending only on how long a silent one is kept. Both axes are logarithmic: each step is ten times as much. Computed by limits.py.*

```text
$ python3 limits.py table
per second      60 s     350 s   5 days
         1        60       350   full after 38.0 h
        20     1,200     7,000   full after 1.9 h
       391    23,460   136,850   full after 5.8 min
     1,000    60,000   350,000   full after 2.3 min
     2,280   136,800   798,000   full after 1.0 min
```

- **By hand**: 20 per second x 350 s = 7,000 lines, and it stays at that. With 5 days it would be 20 x 432,000 = 8,640,000, so the 136,812 free lines are gone after 136,812 / 20 = 6,841 s = 1.9 hours.
- **The break-even** for 350 s is 136,812 / 350 = 391 per second. With 391 the table is just full, which the output shows as 136,850. A SYN that nobody answers stays only 60 s, so it takes 2,280 per second. If it's 120 s, as AWS's article says, half of that.

**What happens at the limit** is different in each system, and each choice hurts somebody else:

| System | When the table is full | Who suffers |
|---|---|---|
| AWS | packets of new connections are dropped [[1]](#r1) | the newcomer, silently |
| Linux | lines that aren't assured, or are closing already, are removed first. If there are none nearby, the packet is dropped and the kernel log says `nf_conntrack: table full, dropping packet` [[26]](#r26) | the newcomer, with a line in the log |
| Google Cloud | tracking stops for the connections that were silent longest [[22]](#r22) | the quietest old one |

**Full isn't closed.** Lines end all the time, and each one makes room for a newcomer:

```text
$ python3 limits.py refused
lines that end per second: 136,812 / 350 = 391
   500 arrive, 22% refused
 1,000 arrive, 61% refused
 2,000 arrive, 80% refused
```

With 1,000 per second and 350 s, 391 of 1,000 get in. So the service looks slow and unreliable, not dead. A health check that keeps its connection open stays green all the time.

**How large is the table?** AWS doesn't publish it and says that it depends on the type of machine. Two others do:

![Connections against the number of processors. Google allows 130,000 per processor and stops at 1,040,000 from 8 processors on. Azure recommends steps from 100,000 for 2 processors to 1,000,000 from 64 on](./figures/clouds.svg)
*Figure 15: A small machine has a small notebook. Google's line is a limit, Azure's a recommendation, so compare the shapes and not the heights. Source: documentation of Google Cloud [[22]](#r22) and Azure [[24]](#r24), read December 23, 2026.*

At AWS two counters on the machine say how it stands:

```text
$ ethtool -S eth0 | grep conntrack          (values from AWS's documentation)
     conntrack_allowance_exceeded: 0        packets dropped because the table was full
     conntrack_allowance_available: 136812  lines that are still free
```

**Set the alarm on the free lines, not on the drops.** At the first drop the customers know already.

Sources: [[1]](#r1)[[8]](#r8)[[16]](#r16)[[22]](#r22)[[24]](#r24)[[26]](#r26)

<a id="ct-17"></a>
## `CT-17` Tracked Connection Idle Timeout
<!-- Connection Tracking |  | Why a pool that worked for years is dead one morning, and which setting repairs it -->
Paul sat on the lawn for three hours, and nobody knew him anymore. In a cloud, Paul is a connection of a pool at night. For years AWS kept silent TCP connections for 5 days, and hardly any pool noticed the limit. On machines of the generation **Nitro v6** (M8i, C8i, R8i and others) it's 350 s, not even six minutes.

![Two bars from 21:00 to 09:00. With 350 seconds the line ends at 22:05:50, and the first query at 08:00 is dropped. With 5 days the line stays the whole night](./figures/night.svg)
*Figure 16: The last customer comes at 22:00. Nothing breaks at 22:05:50, and nobody is told. It breaks at 08:00.*

1. **22:05:50.** 350 s without a packet. The line is deleted. Neither side gets a FIN or a reset, so both computers still show the connection as established.
2. **08:00.** The first clerk opens the box office. The pool hands out a connection that looks healthy.
3. **The query is dropped.** It isn't a SYN, and no line knows it. This step is an assumption, see below.
4. **Linux repeats it** for at least 924.6 s with its defaults [[4]](#r4). The clerk waits over 15 minutes, unless the program has a shorter limit.
5. **The pool offers the next one.** There are 240 connections, and all of them are dead.

```text
$ python3 limits.py quiet
quiet for                         350 s      5 days
between two customers      600 s  dead       alive
night                   36,000 s  dead       alive
weekend                208,800 s  dead       alive
Friday to Thursday     468,000 s  dead       dead
```

The last row is a long holiday: 130 hours are more than 5 days, so there the old limit bites too.

**How sure is step 3?** AWS documents that the line is removed, and warns that pools can lose their connections that way. It doesn't document whether a packet from the middle of a conversation could write a new line where a rule would allow it, as it would here for port 5432. Linux does exactly that by default: the setting `nf_conntrack_tcp_loose` "picks up" connections that are already running [[25]](#r25). This page assumes that AWS doesn't. Test it with your own type of machine: connect, be silent for 400 s, ask.

**One case needs no assumption**: a query that works for more than 350 s, such as a report of 10 minutes. No packet passes in that time, so the line is gone when the answer is ready. The answer goes to port 41822, and no rule of `sg-orders-db` speaks of that port. By the documented rules it's dropped, and the keepalive that comes next prevents it.

**The repair is a sign of life before the limit**, a *keepalive*: an empty packet that the other side confirms. Linux sends its first one after 7,200 s, and only if the program asks for it. That's 20 times too late.

| Setting | First sign | Dead partner noticed after | Survives 350 s? |
|---|---:|---:|---|
| Linux defaults: 7,200 s, then 9 tries, 75 s apart | 7,200 s | 7,200 + 9 x 75 = 7,875 s | no |
| AWS's proposal: 240 s, then 3 tries, 60 s apart | 240 s | 240 + 3 x 60 = 420 s | yes |
| Idle time of the interface set to 432,000 s | not needed | not noticed | yes, but the table fills ([CT-16](#ct-16)) |

- **It costs nearly nothing**: 240 connections, one packet and one confirmation each 240 s, that's 240 x 2 / 240 = 2 packets per second.
- **In PostgreSQL**: `tcp_keepalives_idle = 240`, `tcp_keepalives_interval = 60`, `tcp_keepalives_count = 3`. The default 0 means the 7,200 s of the operating system [[6]](#r6).
- **In the pool**: HikariCP 6.3 tests silent connections every 2 minutes by default, early enough [[7]](#r7). Look up the setting of yours before you change the type of machine.
- **The generation isn't in the name.** M8g is v5 and keeps 5 days, M8gn is v6 and forgets after 350 s. The table of generations tells you [[5]](#r5). AWS names one exception, P6e-GB200, which keeps 5 days [[1]](#r1).
- **The shortest clock on the way counts.** A Network Load Balancer has 350 s by default, a NAT gateway too [[32]](#r32)[[33]](#r33).

Other limits: a UDP question with one answer is kept 30 s, a longer UDP exchange 180 s, other protocols 600 s [[1]](#r1).

Sources: [[1]](#r1)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)[[14]](#r14)[[25]](#r25)[[32]](#r32)[[33]](#r33)

<a id="ct-18"></a>
## `CT-18` Untracked Flows & Rule Removal
<!-- Connection Tracking |  | Who stays connected after you delete the rule that let them in -->
The company strikes the sales department off the list at 20:00. Greta is in the garden. Nothing happens to her: she's in the notebook, and the list isn't read for her. If you take a rule away, new connections stop. Running ones continue, with one exception.

If one TCP or UDP rule lets the traffic in from every address (0.0.0.0/0), and a rule for the other direction lets every answer out, to every address and all ports, AWS writes no line at all. Such a connection is **untracked**. Both rules must be that wide. It works the other way round too, for connections that the machine opens itself. Ping and the other messages of ICMP are always tracked.

| Rules of the interface | Line? | The connection when the rule is removed |
|---|---|---|
| in: 5432 from `sg-checkout`. Out: everything | yes | **continues** until it ends or is silent for too long |
| in: 80 from 0.0.0.0/0. Out: all ports to 0.0.0.0/0 | no | **stops at once** |
| in: 80 from 0.0.0.0/0. Out: nothing, or less than all | yes | continues |
| any, but the way leads through a NAT gateway, a Network Load Balancer, PrivateLink, a function (Lambda) in the network, or one of four others on AWS's list | always | continues |

- **After a break-in this decides.** An attacker with an open session keeps it when you tighten the group. AWS's own advice for an immediate stop is the network ACL, because it has no memory to respect [[1]](#r1).
- **Untracked isn't unfiltered.** Each packet is compared with the rules, in both directions. It's the board at the gate again.
- **It's also a tool.** A web server that's open to the world anyway needs no lines if its way out is open too. Then its table can't fill, unless one of the ways in the last row is used.

Sources: [[1]](#r1)

<a id="rl-19"></a>
## `RL-19` Open & Unused Rules
<!-- Rules over the Years | The list that only grows | How fast an open port is found, and how to delete a rule that nobody may need -->
A list gets longer every year, and nobody dares to cross out a name. Two kinds of lines are dangerous: the one that says "everybody", and the one that nobody remembers.

**"Everybody, only for the test."** The rule 5432 from 0.0.0.0/0 is seen within minutes, not weeks. One computer with a fast line asked every address of the internet for one port in under 45 minutes, and that was in 2013 [[15]](#r15). On July 11, 2022, the Shadowserver Foundation found 820,090 PostgreSQL servers that answered from the open internet [[19]](#r19). In 2021 researchers put 320 machines with weak passwords online as bait: 80 %, that's 256, were taken over within 24 hours, and all of them within a week [[13]](#r13).

- **It takes two mistakes.** An open rule only counts if the machine can also be reached from outside, with a public address and a route. A private subnet is the second lock ([Public & Private Subnets](../public-private-subnets/README.md)).
- **Forbid it before it exists**: a check in the pipeline that builds the network refuses 0.0.0.0/0 for database ports. And check the running rules too, because the hurried change is made by hand.

**The line that nobody remembers.** A rule doesn't count how often it's used. The flow log helps:

1. **List the groups that hang on no interface.** They filter nothing. Before you delete one, look for rules in other groups that name it as their source.
2. **Collect flow records** for longer than your rarest task, at Marola 13 months because of the yearly closing. Source, target port and verdict once a day are enough.
3. **Match each accepted connection to the rules.** A rule without a match is a candidate, and so is one whose matches another rule allows as well. [Exercise 3](#by-23) does it.
4. **Remove it at a quiet hour**, and remember [CT-18](#ct-18): running connections continue. The removal is proven only when they've ended.
5. **Watch for refusals** on that port for one full cycle, with the old rule ready to be put back.

```mermaid
flowchart LR
  A["Rule"] --> B{"Matched in<br/>13 months?"}
  B -->|"no"| C["Candidate. Ask:<br/>yearly job?"]
  B -->|"yes"| D{"Allowed by<br/>another rule too?"}
  D -->|"yes"| C
  D -->|"no"| E["Keep it"]
  C --> F["Remove it, watch for<br/>refusals for one cycle"]
```
*Figure 17: Two questions, and the second one is usually forgotten.*

Sources: [[13]](#r13)[[15]](#r15)[[19]](#r19)

<a id="rc-20"></a>
## `RC-20` Datadog, September 2021
<!-- Real Cases | What really happened | How clients that ask too often filled the table of machines they no longer needed -->
**What people saw.** From September 2021 on, each new version of one service at Datadog, a monitoring company, brought a wave of DNS errors: names of other machines couldn't be looked up. It looked like a DNS problem. More memory for the DNS helpers stopped their crashes, but the errors stayed [[16]](#r16).

![9,000 clients send up to 30,000 SYNs per second to all hosts, about 1,000 of them to one old address. The table of the security group writes a line for each, for 60 seconds. Linux behind it drops them because the address is gone. Other pods and DNS on the same host find no free line](./figures/datadog.svg)
*Figure 18: The packets never reached a program. Each one still took a line, and the neighbors on the same machine paid for it.*

**What happened inside.**

1. A new version replaces the old **pods**, small packed programs that share a machine. Their addresses are gone, but the clients still know them.
2. The clients ask again and again: "may I?" to an address where nobody lives.
3. The cloud's network still sends these packets to the old machine. Its security group allows them and writes a line for each.
4. With the pod, its route on that machine was deleted too. An answer would leave through another network interface than the one on which the packet came. Linux takes such a packet for a forged one and drops it (**reverse path filtering**). It sends no reset. With a reset the line could have been closed at once. Without one it stays for 60 s.
5. The table outside of the machine is full. Now new connections of *all* programs on it fail, and the DNS helper is one of them.

**The cause** was one line in the clients' settings: try again after about 300 ms. It was old, and at first it had no noticeable effect. With the earlier rule for choosing a server (`pick_first`), a client that lost its connection waited until the program needed it again. In August 2021 the clients got another rule, `round_robin`. With it they reconnect by themselves whenever a connection is lost. Now the old line did damage.

The engineers first suspected another difference: `round_robin` connects to all servers, `pick_first` to one. But this program kept a channel of its own for each server anyway, so the number of connections was the same with both.

```text
$ python3 limits.py datadog
9,000 clients / 0.3 s = 30,000 SYNs per second at most
x 60 s that an unanswered SYN stays = 1,800,000 lines on all hosts together
one old address: 90,000 / 90 s x 60 s = 60,000 lines on one host
```

The last row is what one machine got: the flow log showed about 90,000 attempts within 90 s to a single old address. That's 1,000 a second, and with 60 s each it's 60,000 lines for an address where nobody lives. If AWS's 120 s are right, it's twice as many.

The report says "~900 clients", from "about 600 pods, each with 15 containers". 600 x 15 is 9,000, and only that fits its 30,000 SYNs per second, so we take 9,000. The report doesn't give the size of the full table.

**Why it took so long**: it looked like DNS, and then like a network that was too busy for moments. The counter of the outer table, `conntrack_allowance_exceeded`, wasn't collected until then. When it was, it rose with the next version, and the engineers were surprised: the table that they could see, the one inside Linux, peaked below 60,000 lines, and they had seen machines with hundreds of thousands. The flow log then showed the SYNs without an answer.

**What was changed**: the special setting was removed, and the default with its growing pauses came back. The next version went out without errors. Later the engineers also contributed a change to Cilium, the program that manages the addresses of their pods: a request to a deleted address now gets a clear "unreachable" instead of silence. Larger machines had helped too in a test, but that means paying for a thicker notebook.

*At the party: a crowd asks every few seconds for a guest who left. Mr. Okafor writes a line for each question, and the band can't get in.*

Sources: [[16]](#r16)

<a id="rc-21"></a>
## `RC-21` Microsoft, December 2019
<!-- Real Cases |  | How one changed rule opened a database, and who noticed -->
**What people saw.** At first nothing. On December 29, 2019, the researcher Bob Diachenko found five servers on the open internet, each with what looked like the same set of about 250 million records of Microsoft's customer support, from 2005 to 2019. No password was needed [[18]](#r18).

![A bar from December 5 to December 31, 2019. The rule was changed on the 5th. A search engine listed the servers on the 28th, the researcher found them on the 29th, they were closed by the 31st](./figures/microsoft.svg)
*Figure 19: Finding and closing took three days. Before that, the wrong rule had been in place for 23 days.*

**What happened inside.** Microsoft's statement names the cause in one sentence: a change to the database's network security group on December 5 "contained misconfigured security rules that enabled exposure of the data" [[17]](#r17). A network security group is Azure's filter of the [table in Level 2](#rm-10). The servers themselves asked for no password. So once the filter let the world in, nothing else stood in the way.

**The cause** was therefore two missing locks: the rule, and a database that trusted everybody who could reach it. Which rule it was, and whether a person or a program changed it, isn't in the statement.

**How long was it open?** The two reports differ. Microsoft dates the wrong rules to December 5, that's 26 days until the correction. Diachenko's partner Comparitech writes of about two days, counted from the day the search engine listed the servers. Neither says when the servers first answered from outside. So the 23 days before the 28th are an upper limit.

**What was changed.** The rules were corrected on December 31. Microsoft announced that it would audit the rules of its internal networks, detect more kinds of wrong rules, warn the teams when one is found, and black out more personal data automatically. It wrote that it found no malicious use, and that most records had been cleaned of personal data before [[17]](#r17).

*At the party: somebody wrote "everybody" on the list, and the garden had no second door. Mr. Okafor did his job perfectly.*

Sources: [[17]](#r17)[[18]](#r18)

# Build your own
Both filters in Python, in four steps. You need Python 3.9 or later and nothing else. Nothing is sent over a real network: a packet is a small tuple, so you can see each decision. Put all files into one folder, because each step imports the ones before it, and start them in a terminal from that folder.

<a id="by-22"></a>
## `BY-22` Packet Filter in Four Steps
<!-- Build Your Own | Four steps, five exercises | How to build the list, the notebook, the board, and the last page -->
**Step 1: a list.** The smallest thing that works. A rule is a range of addresses and a range of ports. Save it as `step1.py`. `ip_network` is Python's way of asking whether an address lies in a range.

```python
# Step 1: a list of rules, and nobody who remembers anything.
from collections import namedtuple
from ipaddress import ip_address, ip_network

Packet = namedtuple("Packet", "proto src sport dst dport flag")   # five numbers and a flag
CHECKOUT, ORDERS, APPS = "10.40.12.7", "10.40.96.15", "10.40.0.0/19"

def allowed(rules, other, port):              # one rule: a range of addresses, first and last port
    return any(ip_address(other) in ip_network(net) and low <= port <= high
               for net, low, high in rules)

IN = [(APPS, 5432, 5432)]                     # who may call the database
OUT = []                                      # the database calls nobody

syn = Packet("tcp", CHECKOUT, 41822, ORDERS, 5432, "SYN")
reply = Packet("tcp", ORDERS, 5432, CHECKOUT, 41822, "SYN-ACK")

if __name__ == "__main__":
    print("SYN     in: ", allowed(IN, syn.src, syn.dport))
    print("SYN-ACK out:", allowed(OUT, reply.dst, reply.dport))
```

```text
$ python3 step1.py
SYN     in:  True
SYN-ACK out: False
```

The question may come in. The answer may not go out, because the list for the way out is empty. That's the evening at the gate.

**Step 2: the notebook** (`step2.py`). The five numbers become the key of a dictionary. A packet is looked up in both directions first, and only a SYN that isn't known goes to the list. This is a security group.

```python
# Step 2: the same rules with a notebook. This is a security group.
from step1 import CHECKOUT, IN, ORDERS, OUT, Packet, allowed, reply, syn

class SecurityGroup:
    def __init__(self, into, out):
        self.rules, self.notebook = {"in": into, "out": out}, {}

    def judge(self, way, p, now=0):
        flow = p[:5]                                      # the five numbers
        back = (p.proto, p.dst, p.dport, p.src, p.sport)  # the same flow, seen from the other end
        for line in (flow, back):
            if line in self.notebook:
                self.notebook[line] = now                 # seen again
                return "notebook"
        other = p.src if way == "in" else p.dst
        if p.flag == "SYN" and allowed(self.rules[way], other, p.dport):
            self.notebook[flow] = now
            return "list, new line"
        return None                                       # dropped, and nobody is told

if __name__ == "__main__":
    door = SecurityGroup(IN, OUT)
    print("SYN     in: ", door.judge("in", syn))
    print("SYN-ACK out:", door.judge("out", reply))
    stranger = Packet("tcp", ORDERS, 5432, CHECKOUT, 41823, "SYN-ACK")
    print("a reply that nobody asked for:", door.judge("out", stranger))
    print("notebook:", list(door.notebook))
```

```text
$ python3 step2.py
SYN     in:  list, new line
SYN-ACK out: notebook
a reply that nobody asked for: None
notebook: [('tcp', '10.40.12.7', 41822, '10.40.96.15', 5432)]
```

The answer goes out without a rule. The same answer to port 41823 is dropped: nobody asked from there. One parking spot further is another guest.

**Step 3: the gate** (`step3.py`). Now the board with numbers, and the six packets of the [slow motion](#pw-12) past both. `passes` knows the order: inward it asks the gate first, outward the door. If the first one says no, the second one isn't asked. At the end it prints one line for the packet.

```python
# Step 3: the gate, a numbered board without memory. Then six packets go past both.
# python3 step3.py          everything right
# python3 step3.py noexit   nobody wrote the line for the way out
import sys
from ipaddress import ip_address, ip_network
from step1 import APPS, CHECKOUT, IN, ORDERS, OUT, Packet
from step2 import SecurityGroup

class NetworkAcl:
    def __init__(self, into, out):
        self.board = {"in": sorted(into), "out": sorted(out)}

    def judge(self, way, p):
        other = p.src if way == "in" else p.dst
        for number, net, low, high, verdict in self.board[way]:     # from the top
            if ip_address(other) in ip_network(net) and low <= p.dport <= high:
                return f"line {number}" if verdict == "allow" else None
        return None                                                 # the last line, *, denies

INTO = [(100, APPS, 5432, 5432, "allow")]
EXIT = [(100, APPS, 32768, 60999, "allow")]

def passes(gate, door, way, p, now):        # inward the gate comes first, outward the door
    order = [("gate", gate.judge(way, p)), ("door", None)] if way == "in" else []
    if way == "out" or order[0][1]:
        order = order[:1] + [("door", door.judge(way, p, now))]
    if way == "out" and order[0][1]:
        order += [("gate", gate.judge(way, p))]
    ok = all(why for _, why in order)
    print(f"{now:>9,} µs  {p.flag:<8}{way:<4}", " | ".join(f"{w}: {why or 'DROP'}" for w, why in order),
          f"| {len(door.notebook)} in notebook")
    return ok

def to_db(flag): return "in", Packet("tcp", CHECKOUT, 41822, ORDERS, 5432, flag)
def to_app(flag): return "out", Packet("tcp", ORDERS, 5432, CHECKOUT, 41822, flag)

if __name__ == "__main__":
    door = SecurityGroup(IN, OUT)
    if "noexit" in sys.argv:
        gate = NetworkAcl(INTO, [])
        for start in (0, 1_000_000, 2_000_000):         # checkout hears nothing and asks again
            for way, p in (to_db("SYN"), to_app("SYN-ACK")):
                passes(gate, door, way, p, start + 604)
    else:
        gate = NetworkAcl(INTO, EXIT)
        for now, (way, p) in [(604, to_db("SYN")), (604, to_app("SYN-ACK")), (1216, to_db("ACK")),
                              (1226, to_db("query")), (3226, to_app("answer")), (3838, to_db("ACK"))]:
            passes(gate, door, way, p, now)
```

You saw its output in Level 3. Run it, and then again with `noexit`.

**Step 4: the last page** (`step4.py`). The notebook gets a limit and an idle time. Then the whole evening: 501 guests, one every 3,600 / 125 = 28.8 seconds. Number 501 is the band.

```python
# Step 4: the notebook gets a last page, and a rule for crossing out. An evening of 501 guests.
from step1 import APPS, ORDERS, OUT, Packet
from step2 import SecurityGroup

class Door(SecurityGroup):
    def __init__(self, into, out, pages, idle):
        super().__init__(into, out)
        self.pages, self.idle, self.turned_away = pages, idle, 0

    def judge(self, way, p, now=0):
        for line in [l for l, seen in self.notebook.items() if now - seen >= self.idle]:
            del self.notebook[line]                       # too long without a sign
        known = p[:5] in self.notebook or (p.proto, p.dst, p.dport, p.src, p.sport) in self.notebook
        if not known and len(self.notebook) >= self.pages:
            self.turned_away += 1                         # full: the list isn't even read
            return None
        return super().judge(way, p, now)

def guest(n, flag="SYN"):                     # guest n has a parking spot of their own
    return Packet("tcp", "10.40.12.7", 32768 + n, ORDERS, 5432, flag)

def clock(s): return f"{(17 + s // 3600) % 24:02}:{s % 3600 // 60:02}"

def evening(idle, words):
    door = Door([(APPS, 5432, 5432)], OUT, pages=500, idle=idle)
    print(words)
    for n in range(1, 502):                   # 125 guests an hour, one every 28.8 s
        now = int((n - 1) * 28.8)
        verdict = door.judge("in", guest(n), now)
        if n in (1, 125, 250, 500, 501):
            print(f"  {clock(now)}  guest {n:<4}{verdict or 'NOTHING, no word':<17}{len(door.notebook):>4} lines")
    return door

if __name__ == "__main__":
    evening(5 * 24 * 3600, "Nobody is crossed out for 5 days")
    door = evening(2 * 3600, "Crossed out after 2 hours without a sign")
    late = 4 * 3600 + 60
    print("  21:01  guest 1 says 'me again':", door.judge("in", guest(1, "query"), late) or "NOTHING, no word")
    print("  21:01  guest 1 starts anew:    ", door.judge("in", guest(1), late))
    assert 125 * 4 == 500 and 125 * 2 == 250
```

```text
$ python3 step4.py
Nobody is crossed out for 5 days
  17:00  guest 1   list, new line      1 lines
  17:59  guest 125 list, new line    125 lines
  18:59  guest 250 list, new line    250 lines
  20:59  guest 500 list, new line    500 lines
  21:00  guest 501 NOTHING, no word  500 lines
Crossed out after 2 hours without a sign
  17:00  guest 1   list, new line      1 lines
  17:59  guest 125 list, new line    125 lines
  18:59  guest 250 list, new line    250 lines
  20:59  guest 500 list, new line    250 lines
  21:00  guest 501 list, new line    250 lines
  21:01  guest 1 says 'me again': NOTHING, no word
  21:01  guest 1 starts anew:     list, new line
```

**You've just broken it, and repaired it.** In the first half, guest 501 is refused although the rule allows it. In the second half there are never more than 125 x 2 = 250 lines. There the rule holds from the start, not only from 21:10. In the last two rows guest 1 plays Paul's part: "me again" gets no answer, and starting anew works.

**Measure it**: change `idle` to 4 hours. Is guest 501 let in? (Yes, just so: guest 1's line is crossed out in the same second.)

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Five tasks, from a wrong port range to a table that makes room -->
**1. Who gets an answer?** (easy) A Linux client uses port 41822, two Windows clients 50111 and 61000, a NAT gateway 2048. Which answers pass the rule 32768 to 60999, and which pass 1024 to 65535? Think first, then let the board decide.

<details><summary>Answer</summary>

```python
# Exercise 1: three clients with a port of their own choice at the same board.
from step1 import APPS, CHECKOUT, ORDERS, Packet
from step3 import EXIT, INTO, NetworkAcl

WIDE = [(100, APPS, 1024, 65535, "allow")]
for name, port in (("Linux", 41822), ("Windows", 50111), ("Windows", 61000), ("NAT gateway", 2048)):
    p = Packet("tcp", ORDERS, 5432, CHECKOUT, port, "answer")
    print(f"{name:<12}{port:>6}  32768-60999: {NetworkAcl(INTO, EXIT).judge('out', p) or 'DROP':<9}"
          f" 1024-65535: {NetworkAcl(INTO, WIDE).judge('out', p) or 'DROP'}")
```

```text
$ python3 ex1.py
Linux        41822  32768-60999: line 100  1024-65535: line 100
Windows      50111  32768-60999: line 100  1024-65535: line 100
Windows      61000  32768-60999: DROP      1024-65535: line 100
NAT gateway   2048  32768-60999: DROP      1024-65535: line 100
```

Two Windows clients on the same evening, one works and one doesn't. That's why "it works on my machine" proves nothing here.

</details>

**2. Say goodbye.** (easy) Let a FIN cross out the line. If nobody is ever crossed out for silence, how long does it last if every second guest says goodbye? And which share keeps it from ever filling?

<details><summary>Answer</summary>

```python
# Exercise 2: a goodbye (FIN) or a reset (RST) crosses the line out.
from step1 import APPS, OUT
from step4 import Door, clock, guest

class PoliteDoor(Door):
    def judge(self, way, p, now=0):
        verdict = super().judge(way, p, now)
        if verdict and p.flag in ("FIN", "RST"):     # a real table keeps the line a little longer
            del self.notebook[p[:5]]
        return verdict

for share in (0, 2, 1):                              # of every 2 guests, how many say goodbye
    door, refused = PoliteDoor([(APPS, 5432, 5432)], OUT, 500, 5 * 24 * 3600), None
    for n in range(1, 1001):
        now = int((n - 1) * 28.8)
        if door.judge("in", guest(n), now) is None and refused is None:
            refused = f"full at {clock(now)}, guest {n}"
        if n > 200 and (n - 200) % 2 < share:        # guests stay for 200 arrivals = 1.6 hours
            door.judge("in", guest(n - 200, "FIN"), now)
    print(f"{share} of 2 say goodbye: {len(door.notebook):>3} lines at {clock(now)}, {refused or 'never full'}")
```

```text
$ python3 ex2.py
0 of 2 say goodbye: 500 lines at 00:59, full at 21:00, guest 501
2 of 2 say goodbye: 200 lines at 00:59, never full
1 of 2 say goodbye: 500 lines at 00:59, full at 23:23, guest 800
```

With every second guest the notebook lasts until 23:23 instead of 21:00, so the band gets in, but the problem only comes later. Only if all say goodbye does it never fill. By hand: 200 lines after 1.6 hours, then 62.5 more each hour, and (500 - 200) / 62.5 = 4.8 hours later it's full. 1.6 + 4.8 = 6.4 hours after 17:00 is 23:24. Only an idle time ends the growth. Real programs crash, so some always leave without a goodbye.

</details>

**3. The rule that nobody needs.** (medium) Four rules, and a flow log with three kinds of connections. Which rules can go?

<details><summary>Answer</summary>

```python
# Exercise 3: which rule does nobody need? Count the first packets that each rule let in.
from ipaddress import ip_address, ip_network

RULES = {"checkout": ("10.40.0.0/19", 5432), "box office": ("10.40.64.0/24", 5432),
         "old report": ("10.40.80.9/32", 5432), "one laptop": ("10.40.12.0/24", 5432)}
FLOWS = [("10.40.12.7", 5432, 9000), ("10.40.13.9", 5432, 8700), ("10.40.64.21", 5432, 240)]

for name, (net, port) in RULES.items():
    mine = [f for f in FLOWS if ip_address(f[0]) in ip_network(net) and f[1] == port]
    alone = [f for f in mine if sum(ip_address(f[0]) in ip_network(n) and f[1] == q
                                    for n, q in RULES.values()) == 1]
    total, only = sum(f[2] for f in mine), sum(f[2] for f in alone)
    print(f"{name:<11}{total:>7,} connections, {only:>6,} that no other rule allows"
          f"{'' if only else '   <- candidate'}")
```

```text
$ python3 ex3.py
checkout    17,700 connections,  8,700 that no other rule allows
box office     240 connections,    240 that no other rule allows
old report       0 connections,      0 that no other rule allows   <- candidate
one laptop   9,000 connections,      0 that no other rule allows   <- candidate
```

"old report" matched nothing. "one laptop" matched 9,000 connections and still isn't needed, because the rule for checkout allows them all. Counting matches alone would have kept it. But read step 2 of [Open & Unused Rules](#rl-19) before you delete the first: the report may run once a year.

</details>

**4. Make room.** (medium) Google Cloud doesn't refuse the newcomer, it forgets the connection that was silent longest. Build that. Who suffers now?

<details><summary>Answer</summary>

```python
# Exercise 4: when the notebook is full, the line that was silent longest makes room.
from step1 import APPS, OUT
from step4 import Door, clock, guest

class MakesRoom(Door):
    crossed = None
    def judge(self, way, p, now=0):
        new = p.flag == "SYN" and p[:5] not in self.notebook
        if new and len(self.notebook) >= self.pages:
            self.crossed = min(self.notebook, key=self.notebook.get)
            del self.notebook[self.crossed]
        return super().judge(way, p, now)

door = MakesRoom([(APPS, 5432, 5432)], OUT, 500, 5 * 24 * 3600)
for n in range(1, 502):
    verdict = door.judge("in", guest(n), int((n - 1) * 28.8))
print(f"21:00  guest 501: {verdict}, {len(door.notebook)} lines")
print(f"       crossed out: guest {door.crossed[2] - 32768}")
print("21:01  guest 1 says 'me again':", door.judge("in", guest(1, "query"), 14460) or "NOTHING, no word")
```

```text
$ python3 ex4.py
21:00  guest 501: list, new line, 500 lines
       crossed out: guest 1
21:01  guest 1 says 'me again': NOTHING, no word
```

The band plays. Guest 1, who has been quiet since 17:00, is forgotten. With a pool that's the connection that you need in the morning. No choice is free, but this one usually hits somebody who's gone.

</details>

**5. Size it.** (hard) Your machine has 136,812 free lines. A service opens 220 connections per second, and 10 % of them end without a goodbye. The others are open for 2 s. How many lines are in use with 350 s and with 5 days? What do you set?

<details><summary>Answer</summary>

Open at any moment: 220 x 0.9 x 2 = 396. Vanished: 22 per second. With 350 s that's 22 x 350 = 7,700 lines, together about 8,100, 6 % of the table. With 5 days the table is full after (136,812 - 396) / 22 = 6,201 s, that's 1.7 hours. So choose a short idle time, and give the pools that are quiet at night a keepalive, a sign of life every 240 s. If one interface must keep silent connections for longer, set the time for that interface alone.

</details>

The page's other programs: `python3 limits.py` prints all its tables, and `python3 packet.py` the bytes of the SYN.

# Reference
For looking things up.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | Errors, formulas, terms, sources | Ten sentences that sound right -->
| People say | In truth |
|---|---|
| "The rule is right, so it's not the filter" | A full table drops what every rule allows ([CT-16](#ct-16)) |
| "Security group changes apply at once" | To new connections, after a small delay. Tracked ones continue ([CT-18](#ct-18)) |
| "The database needs a rule for its answers" | Not in its security group. In a network ACL, yes ([PW-12](#pw-12)) |
| "I'll block this attacker in the security group" | It can only allow. Use an ACL, or a filter in front of the network |
| "Rule 110 denies it" | Not if rule 100 allows it first ([NA-07](#na-07)) |
| "Refused means that the firewall blocked it" | These two filters never answer. A refusal comes from a machine that was reached |
| "An established connection is safe" | Only while its line lives. After 350 s of silence it may be dead, and both ends don't know ([CT-17](#ct-17)) |
| "`FromPort` is the client's port" | It's the first port of the allowed range, on the server's side |
| "A group as source gives its rights to the other" | It only stands for the addresses of its members |
| "conntrack in Linux shows few entries, so tracking isn't the problem" | The cloud has a second table outside of the machine ([RC-20](#rc-20)) |

<a id="rf-25"></a>
## `RF-25` Limits & Formulas
<!-- Reference |  | The sums of this page in one place -->
| What | Formula or value |
|---|---|
| Lines in the table | new connections per second x seconds that a line stays |
| Time until it's full | free lines / (new per second - ended per second) |
| Highest rate that never fills it | free lines / idle time, here 136,812 / 350 = 391 per second |
| Share refused when full | 1 - ended per second / new per second |
| Checks for one round trip between two subnets | 8, inside one subnet 4 |
| Keepalive | shorter than the shortest idle time on the way. For 350 s: 240 s |
| Answer ports | Linux 32768 to 60999, Windows 49152 to 65535, NAT gateway, load balancer and Lambda 1024 to 65535 |
| Idle times at AWS | TCP 350 s (Nitro v6) or 432,000 s, can be set from 60 s to 432,000 s. UDP 30 s, longer UDP exchange 180 s |
| Rules | 60 per group and direction, 5 groups per interface (at most 16), product at most 1,000. ACL 20, at most 40 |

Sources: [[1]](#r1)[[2]](#r2)[[4]](#r4)[[12]](#r12)

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | Terms with an everyday image -->
| Term | Meaning | Image |
|---|---|---|
| Security group | allow rules at an interface, with memory | Mr. Okafor with list and notebook |
| Network ACL | numbered allow and deny rules at the subnet's border, without memory | the board at the gate |
| Five-tuple | protocol, two addresses, two ports | who came, from which spot, to which door |
| Tracking entry | one known connection and its clock | a line in the notebook |
| Untracked | a connection without an entry, because both directions are wide open | a door that nobody needs to watch |
| Ephemeral port | the port that a client picks for one connection | the parking spot that Greta chose |
| Group reference | a rule whose source is another group | "all staff" instead of 40 names |
| Idle timeout | silence after which an entry is deleted | two hours without a sign |
| Keepalive | an empty packet that proves that the partner still exists | a wave to the man at the door |
| Silent drop | a packet is thrown away without an answer | no word |
| Flow log | a list of accepted and rejected connections at an interface | somebody who counts at the door |
| Nitro v6 | a generation of AWS's network and storage cards | the same man with a shorter memory |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS, "Amazon EC2 security group connection tracking", *EC2 User Guide*, read December 22, 2026 [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html) | `read` |
| <a id="r2"></a>2 | AWS, "Control subnet traffic with network access control lists", *VPC User Guide*, read December 22, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html), and "Custom network ACLs", with the port ranges of clients [link](https://docs.aws.amazon.com/vpc/latest/userguide/custom-network-acl.html) | `read` |
| <a id="r3"></a>3 | AWS, "Best practices for TCP connection management on EC2", *Networking & Content Delivery Blog* [link](https://aws.amazon.com/blogs/networking-and-content-delivery/best-practices-for-tcp-connection-management-on-ec2/) | `read` |
| <a id="r4"></a>4 | Linux kernel documentation, "IP Sysctl": keepalive, SYN retries, `tcp_retries2`, local port range, read December 22, 2026 [link](https://docs.kernel.org/networking/ip-sysctl.html) | `read` |
| <a id="r5"></a>5 | AWS, "Instances built on the AWS Nitro System", *EC2 instance types*, read December 22, 2026 [link](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17 documentation, "Connections and Authentication", 19.3.2 [link](https://www.postgresql.org/docs/17/runtime-config-connection.html) | `read` |
| <a id="r7"></a>7 | HikariCP 6.3.0, README: `keepaliveTime`, `maxLifetime` [link](https://raw.githubusercontent.com/brettwooldridge/HikariCP/HikariCP-6.3.0/README.md) | `read` |
| <a id="r8"></a>8 | AWS, "Monitor network performance for ENA settings on your EC2 instance", *EC2 User Guide* [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-network-performance-ena.html) | `read` |
| <a id="r9"></a>9 | AWS, "Security group rules", *VPC User Guide*, read December 22, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html) | `read` |
| <a id="r10"></a>10 | AWS, "Associate security groups with multiple VPCs", *VPC User Guide* [link](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-assoc.html) | `read` |
| <a id="r11"></a>11 | AWS, "Amazon VPC attachments in AWS Transit Gateway", security group referencing [link](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html), and "Amazon EC2 security groups" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html) | `read` |
| <a id="r12"></a>12 | AWS, "Amazon VPC quotas", read December 22, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html) | `read` |
| <a id="r13"></a>13 | Unit 42, Palo Alto Networks, study of 320 honeypots in public clouds, 2021 [link](https://unit42.paloaltonetworks.com/exposed-services-public-clouds/) | `read` |
| <a id="r14"></a>14 | AWS, "Introducing configurable idle timeout for connection tracking", *Networking & Content Delivery Blog* [link](https://aws.amazon.com/blogs/networking-and-content-delivery/introducing-configurable-idle-timeout-for-connection-tracking/) | `read` |
| <a id="r15"></a>15 | Durumeric, Wustrow, Halderman, "ZMap: Fast Internet-Wide Scanning and Its Security Applications", *USENIX Security* 2013 [link](https://www.usenix.org/conference/usenixsecurity13/technical-sessions/paper/durumeric) | `read` |
| <a id="r16"></a>16 | Datadog, "It's always DNS . . . except when it's not: A deep dive through gRPC, Kubernetes, and AWS networking" [link](https://www.datadoghq.com/blog/engineering/grpc-dns-and-load-balancing-incident/) | `read` |
| <a id="r17"></a>17 | Microsoft Security Response Center, "Access Misconfiguration for Customer Support Database", January 22, 2020 [link](https://msrc-blog.microsoft.com/2020/01/22/access-misconfiguration-for-customer-support-database/) | `read` |
| <a id="r18"></a>18 | Comparitech, "Report: 250 million Microsoft customer service and support records exposed on the web", with the dates of the discovery [link](https://www.comparitech.com/blog/information-security/microsoft-customer-service-data-leak/) | `read` |
| <a id="r19"></a>19 | The Shadowserver Foundation, "Accessible PostgreSQL Server Report", count of July 11, 2022 [link](https://www.shadowserver.org/what-we-do/network-reporting/accessible-postgresql-server-report/) | `read` |
| <a id="r20"></a>20 | AWS, "Flow log record examples", *VPC User Guide*, read December 23, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-records-examples.html) | `read` |
| <a id="r21"></a>21 | AWS, "Flow log records", *VPC User Guide*, read December 23, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/flow-log-records.html) | `read` |
| <a id="r22"></a>22 | Google Cloud, "VPC firewall rules", read December 23, 2026 [link](https://docs.cloud.google.com/firewall/docs/firewalls) | `read` |
| <a id="r23"></a>23 | Microsoft, "Azure network security groups overview", read December 23, 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview) | `read` |
| <a id="r24"></a>24 | Microsoft, "Azure Virtual Machine Network Throughput and Bandwidth", recommended connection limits of "other VM sizes", read December 23, 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-machine-network-throughput) | `read` |
| <a id="r25"></a>25 | Linux kernel documentation, "Netfilter Conntrack Sysfs variables", read December 23, 2026 [link](https://docs.kernel.org/networking/nf_conntrack-sysctl.html) | `read` |
| <a id="r26"></a>26 | Linux 6.12, `nf_conntrack_core.c`, functions `early_drop` and `__nf_conntrack_alloc` [link](https://raw.githubusercontent.com/torvalds/linux/v6.12/net/netfilter/nf_conntrack_core.c), and `tcp_can_early_drop` in `nf_conntrack_proto_tcp.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.12/net/netfilter/nf_conntrack_proto_tcp.c) | `read` |
| <a id="r27"></a>27 | Linux 6.12, `nf_conntrack_tuple.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.12/include/net/netfilter/nf_conntrack_tuple.h) | `read` |
| <a id="r28"></a>28 | Firestone and others, "Azure Accelerated Networking: SmartNICs in the Public Cloud", *USENIX NSDI* 2018 [link](https://www.usenix.org/system/files/conference/nsdi18/nsdi18-firestone.pdf) | `read` |
| <a id="r29"></a>29 | AWS, "The components of the Nitro System", *The Security Design of the AWS Nitro System* [link](https://docs.aws.amazon.com/whitepapers/latest/security-design-of-aws-nitro-system/the-components-of-the-nitro-system.html) | `read` |
| <a id="r30"></a>30 | AWS, "AuthorizeSecurityGroupIngress", *EC2 API Reference* [link](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_AuthorizeSecurityGroupIngress.html) | `read` |
| <a id="r31"></a>31 | AWS, "authorize-security-group-ingress", *CLI Command Reference* [link](https://docs.aws.amazon.com/cli/latest/reference/ec2/authorize-security-group-ingress.html) | `read` |
| <a id="r32"></a>32 | AWS, "Network Load Balancers", connection idle timeout [link](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/network-load-balancers.html) | `read` |
| <a id="r33"></a>33 | AWS, "Troubleshoot NAT gateways" [link](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-troubleshooting.html) | `read` |
| <a id="r34"></a>34 | AWS, "Network maximum transmission unit (MTU) for your EC2 instance" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/network_mtu.html) | `read` |
| <a id="r35"></a>35 | AWS, "Control traffic to your AWS resources using security groups", *VPC User Guide* [link](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) | `read` |
| <a id="r36"></a>36 | Linux 6.12, `nf_conntrack_standalone.c`, function `ct_seq_show` [link](https://raw.githubusercontent.com/torvalds/linux/v6.12/net/netfilter/nf_conntrack_standalone.c) | `read` |
| <a id="r37"></a>37 | RFC 791, "Internet Protocol", 1981 [link](https://www.rfc-editor.org/rfc/rfc791.txt) | `read` |
| <a id="r39"></a>39 | AWS, "Update your security groups to reference peer security groups", *VPC Peering Guide*, read December 23, 2026 [link](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-security-groups.html) | `read` |
| <a id="r38"></a>38 | RFC 9293, "Transmission Control Protocol (TCP)", 2022 [link](https://www.rfc-editor.org/rfc/rfc9293.txt) | `read` |
