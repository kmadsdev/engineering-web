<!-- NW-11.13 | deep | S -->
# Subnetting & CIDR
`NW-11.13` [Networking](../../README.md) › Network Foundations › IP Addressing · about 51 minutes

Every address in a network is a number, and a second, much smaller number says who belongs together: the 26 in 10.20.6.192/26. From it follow the size of a group, its borders, and whether a message can be handed over directly or has to go through the exit. After this page you can cut a range of addresses for a whole company, check in your head who is a neighbor, and see why two networks that both chose 10.0.0.0/16 can't simply be joined.

**Needs**: [IPv4 & IPv6](../ipv4-ipv6/README.md). **Leads to**: [Routing Tables](../../routing/routing-tables/README.md), [Private Addresses & NAT](../private-addresses-nat/README.md), [Virtual Private Cloud (VPC)](../../../cloud/cloud-networking/virtual-private-cloud/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Numbered Beach Chairs</a></td><td>Why a hotel with 40 guests gets 64 chairs</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Ours or the Gate</a></td><td>How Salome knows at a glance whether a chair belongs to her hotel</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">One Sign for Two, Two Chairs with One Number</a></td><td>When two pieces become one, and what happens when two beaches do</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Subnet</a></td><td>The same beach inside your Wi-Fi</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Prefixes -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Prefixes</h3>
    <h8>The number behind the slash</h8></td>
    <td nowrap><code>PL-05</code></td><td><a href="#pl-05">Prefix Length & Subnet Masks</a></td><td>What /26 says about size, borders and who may sit there</td></tr>
    <!-- Address Planning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Address Planning</h3>
    <h8>A plan for ten years</h8></td>
    <td nowrap><code>AP-06</code></td><td><a href="#ap-06">Variable-Length Subnet Masks</a></td><td>Three sites with twelve subnets each, and what happens when some leave</td></tr>
    <tr><td nowrap><code>AP-07</code></td><td><a href="#ap-07">Route Summarization</a></td><td>How twelve routes become one, and what a hole in the block does</td></tr>
    <tr><td nowrap><code>AP-08</code></td><td><a href="#ap-08">Overlapping Ranges</a></td><td>The merger, the VPN and the container network that all use the same numbers</td></tr>
    <tr><td nowrap><code>AP-09</code></td><td><a href="#ap-09">IPv6 Subnets</a></td><td>Why saving addresses is the wrong instinct with IPv6</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 16 minutes</td></tr>
    <!-- Masks -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Masks</h3>
    <h8>The check in slow motion</h8></td>
    <td nowrap><code>MA-10</code></td><td><a href="#ma-10">Prefix Match & the /0 Trap</a></td><td>Is 10.20.6.200 in 10.20.6.192/26, and which masks break the check?</td></tr>
    <tr><td nowrap><code>MA-11</code></td><td><a href="#ma-11">Subnet Mask Mismatch</a></td><td>The machine that reaches everybody except the room next door</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two reports from engineers</h8></td>
    <td nowrap><code>RC-12</code></td><td><a href="#rc-12">Docker on the Train</a></td><td>Why developers couldn't use the Wi-Fi of a German high-speed train</td></tr>
    <tr><td nowrap><code>RC-13</code></td><td><a href="#rc-13">A Cluster That Stopped at 256 Nodes</a></td><td>65,536 addresses, a few thousand pods, and still "IP space is exhausted"</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one check to a plan</h8></td>
    <td nowrap><code>BY-14</code></td><td><a href="#by-14">Subnet Planner in Four Steps</a></td><td>Match, describe, merge and plan with 32-bit numbers</td></tr>
    <tr><td nowrap><code>BY-15</code></td><td><a href="#by-15">Exercises</a></td><td>Four tasks from one glance to 128 bits</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-16</code></td><td><a href="#rf-16">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-17</code></td><td><a href="#rf-17">Prefix Table & Formulas</a></td><td>/8 to /32 with mask and size, and the sums behind them</td></tr>
    <tr><td nowrap><code>RF-18</code></td><td><a href="#rf-18">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A long beach and a man who only ever cuts in the middle. No computer needed.

<a id="id-01"></a>
## `ID-01` Numbered Beach Chairs
<!-- The Idea | A scene | Why a hotel with 40 guests gets 64 chairs -->
On Vito's beach 1,024 chairs stand in one long row. Each has its number painted on it. Vito counts from 0, as a ruler does, so the last chair has number 1,023.

![A beach seen from above. Dozens of white wicker chairs stand on the sand, each with a number painted on its base](./figures/beach.jpg)
*Figure 1: The beach at Sellin on the island of Rügen. Look at the lower edge of the chairs: each one has its own number. Photo: Dietmar Rabich, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:R%C3%BCgen,_Beach_at_Sellin_--_2009_--_1173.jpg). Scaled down.*

Vito gives pieces of the beach to hotels. The Hotel Miramar has 40 guests, and its manager wants exactly 40 chairs. The first time, Vito did just that.

![Three pictures. The manager of the Miramar wants exactly 40 chairs and gets 680 to 719. At the gate Nando has a board with two borders for each of 25 hotels, 50 numbers in all. A year later the hotel has 50 guests, and the next hotel begins at 720](./figures/forty.svg)
*Figure 2: Nothing is wasted, but Nando at the gate needs 50 numbers to say whose chair 712 is, and nobody has room to grow.*

Since then Vito has one single rule: **he only cuts in the middle.** The whole beach gives two halves of 512 chairs. Half of that is 256, then 128, then 64. The next cut would give 32, too few for 40 guests. So the Miramar gets 64.

![A row of 1,024 beach chairs is cut in the middle four times. First the right half stays, 512 to 1,023, then the left part of it, 512 to 767, then right, 640 to 767, and right again: chairs 704 to 767, a piece of 64](./figures/cuts.svg)
*Figure 3: Four cuts lead to the Miramar. Whoever knows the four turns knows both borders.*

Some of the 64 stay empty. In return the whole piece has a name of four words: right, left, right, right. That's what Vito paints on the hotel's sign, as arrows: → ← → →.

Three chairs of each piece aren't for guests. On the first one stands the sign. The one beside it is kept for the gate: what has to leave the piece is put down there. On the last one hangs a bell, and whoever rings it calls everybody in this piece at once. So 61 are left, still plenty for 40.

<a id="id-02"></a>
## `ID-02` Ours or the Gate
<!-- The Idea |  | How Salome knows at a glance whether a chair belongs to her hotel -->
Salome works for the Miramar and carries drinks and towels. For each errand she has to know one thing: is this chair ours? If so, she walks along her own row. If not, she takes it to the gate. There sits Nando, who knows the way to all other pieces.

She doesn't compare borders. Below its number each chair has ten little arrows, the way to it if you go on cutting until one chair is left. Ten cuts, because 1,024 halved ten times is 1. She covers the last six with her hand and looks at **the first four**, for her sign has four.

![Salome compares arrows. The sign of the Miramar shows right, left, right, right. Chair 712 begins with the same four arrows, so it's hers. Chair 968 begins with right, right: the second arrow differs, so she gives the towel to Nando at the gate](./figures/errand.svg)
*Figure 4: The green arrows agree with the sign, the red one doesn't. The six gray ones only say where in the piece the chair stands.*

A piece twice as large has one arrow less on its sign. **Fewer arrows, more chairs.** That feels upside down at first, and it's the thing about this subject that people mix up most.

<a id="id-03"></a>
## `ID-03` One Sign for Two, Two Chairs with One Number
<!-- The Idea |  | When two pieces become one, and what happens when two beaches do -->
On Nando's board stands one line for each sign. To the left of the Miramar is the Aurora, with → ← → ←. The first three arrows are the same, because the two were one piece until the last cut. For somebody who comes from far away one line is enough for both: → ← →.

To the right is the Stella. It's just as close, but an older cut runs between them.

![Half of the beach, chairs 512 to 1,023. Aurora has 640 to 703, Miramar 704 to 767, Stella 768 to 831. Aurora and Miramar come from one cut and get one common sign with three arrows. Miramar and Stella lie side by side, but on two sides of an older cut, so no sign fits both alone](./figures/signs.svg)
*Figure 5: Standing side by side isn't enough. Two pieces become one again only if they came from the same cut.*

Then the beach next door is joined to Vito's. Its warden Gino has numbered his chairs too, also from 0 to 1,023.

![Three pictures. Vito's and Gino's beaches become one, both have chairs 0 to 1,023. Salome gets an order for chair 712 from a guest of Gino's and takes it to her own 712. Gino's guest waits](./figures/beaches.svg)
*Figure 6: Nobody made a mistake. The number 712 just doesn't say any more which chair is meant.*

No sign helps against that, because the arrows are the same as well. The clean cure is new numbers for one of the two. Both beaches together have 2,048 chairs, one cut more. So every chair gets one more arrow **in front**: ← for Vito's, → for Gino's. The Miramar's sign is now ← → ← → →, and an order for Gino's chair goes to the gate.

![Gino paints his chairs anew. 712 becomes 1,736, 1,024 more. Vito's 712 now has eleven arrows and begins with left. Gino's 1,736 begins with right, and the other ten arrows are the same](./figures/repaint.svg)
*Figure 7: The new first arrow is all that tells the two chairs apart. It's simple and a lot of work: 1,024 of Gino's chairs get a new number, and so does every list on which an old one stands.*

The other way is somebody at the border who translates every order: "your 712 is called 1,736 here". That's quicker to start, and they have to stay there forever.

<a id="id-04"></a>
## `ID-04` Subnet
<!-- The Idea |  | The same beach inside your Wi-Fi -->
Computers in a network have numbers too, called addresses. They're cut in exactly this way. A computer that wants to send something asks Salome's question each time: do the first arrows of that address agree with mine? If they do, it hands the message over directly. If not, the message goes to the box that leads out of the network.

Only the arrows are called differently: → is a 1 and ← is a 0. An address of the most common kind has 32 of them. And instead of painting the sign's arrows, people write how many there are, behind a slash.

| Word | On the beach | In plain words |
|---|---|---|
| Address | the number of a chair | the number of one device in a network |
| Bit | one arrow | a 0 or a 1, the smallest piece of a number in a computer |
| Prefix | the arrows on the sign | the first bits, which all addresses of a group share |
| Prefix length | how many arrows are on the sign | the number behind the slash, such as /26. A larger number means a smaller group |
| Subnet | the piece of one hotel | a group of addresses with the same prefix |
| Router | the gate with Nando | the device that passes messages on from one subnet to others |
| Broadcast address | the chair with the bell | the last address of a subnet: a message to it goes to everybody in it |
| Summarization | one sign for two hotels | one shorter prefix that stands for several longer ones |
| Overlap | two chairs with number 712 | two networks that use the same addresses |

**Where the picture stops being true.** Salome sees the chairs, and a computer never sees who is really there. If its own sign is painted wrong, it looks for strangers in its own row and waits in vain. A real address has 32 arrows, not ten. For Vito's beach is itself a small piece of something much larger, and 22 cuts were made before it was his. And there's a newer kind of address with 128, where nobody counts chairs any more.

**Where you've met it.** Open the details of your Wi-Fi on a phone or laptop. Next to your address you often find a "subnet mask", in many homes 255.255.255.0. That's the length of your home's sign, written in an old-fashioned way. Each 255 stands for eight arrows that count, and the 0 for eight that don't: 8 + 8 + 8 = 24. Next to it stands the router, your Nando.

**In one breath.** A range of addresses is only ever cut in the middle, and the number behind the slash counts the cuts. So a computer sees from the first bits alone whether an address is a neighbor or has to go through the router. Two halves of one cut can be written as one again, but two networks that gave out the same numbers can't simply be joined: one of them gets new ones, or somebody at the border has to translate every time.

How do you write that down for a real network, how large should the pieces be, and what do you do with a whole company?

# Level 2: How it works
Vito's beach is now a part of a company's network, the hotels are departments, and Salome is a program in each computer. The company has 65,536 addresses, 64 beaches like this one.

The words of this level:

- **Host**: anything with an address, such as a laptop, a printer or a server.
- **IPv4 address**: 32 bits, written as four numbers from 0 to 255, one for each 8 bits. 10.20.6.200 is 00001010 00010100 00000110 11001000. How to get there and what else is in a packet is in [IPv4 & IPv6](../ipv4-ipv6/README.md).
- **Packet**: one piece of a message, with the address of its sender and of its target written in front.
- **Binary**: the places are worth 128, 64, 32, 16, 8, 4, 2, 1. 200 is 128 + 64 + 8, so it's written 11001000.
- **Block** or **range**: all addresses with the same prefix. It's written as its first address and the length: 10.20.6.192/26. This way of writing is called **CIDR**, Classless Inter-Domain Routing.
- **Gateway**: the router's address inside the subnet. A host has to know it to send anything out.
- **Route**: a line in a machine's list that says "for this prefix, go there". The **default route** says where everything goes that no other line fits, usually to the gateway.
- **Mask**: 32 bits with a 1 for each bit that counts and a 0 for each that doesn't. **AND** lays it over an address: where the mask has a 1 the address stays, everywhere else comes a 0. That's Salome's hand over the last six arrows of a chair.
- **Broadcast**: a message to everybody in the subnet. A router doesn't pass it on.
- **ARP**: the question "who has this address?", sent as a broadcast. The answer is the number of the network card ([ARP](../../local-networks/arp/README.md)).

The beach begins at 10.20.4.0. Chair 712 is 712 addresses further. 712 = 2 × 256 + 200, so it's 10.20.**6.200**.

![A laptop and a printer in the subnet 10.20.6.192/26 and a file server in the subnet 10.20.7.192/26. The router stands between them and has an address in each: 10.20.6.193 and 10.20.7.193. The laptop reaches the printer directly and everything else through the router](./figures/rooms.svg)
*Figure 8: The router belongs to both subnets and has an address in each. The laptop needs only three things: its address, its prefix length and the gateway.*

A packet from the laptop goes this way:

1. A program wants to send something to 10.20.6.200, the printer.
2. The laptop compares the first 26 bits of that address with the first 26 of its own. They're the same.
3. So it asks in its own subnet: "who has 10.20.6.200?" The printer answers, and the packet goes there directly.
4. The next packet is for 10.20.7.200, the file server. Its first 26 bits are different.
5. So the laptop hands the packet to the gateway 10.20.6.193. What happens there is in [Routing Tables](../../routing/routing-tables/README.md).

This decision is prescribed for every host on the internet. [[2]](#r2)

## Reference network
| Parameter | Value | Origin |
|---|---|---|
| Company | 10.20.0.0/16 = 65,536 addresses | set |
| Sites | São Paulo 10.20.0.0/20, Porto 10.20.64.0/20, Oslo 10.20.128.0/20 | set |
| Per site | 12 subnets for 900, 450, 230, 200, 120, 120, 60 and five times 40 hosts. These are the hosts expected in ten years, not today's | set |
| The beach | 10.20.4.0/22 = 1,024 addresses, chairs 0 to 1,023 | set |
| The Miramar's subnet | 10.20.6.192/26 = 64 addresses, chairs 704 to 767 | set |
| Laptop, printer, gateway | 10.20.6.194, 10.20.6.200 (chair 712), 10.20.6.193 | set |
| File server | 10.20.7.200 (chair 968) in 10.20.7.192/26 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="pl-05"></a>
## `PL-05` Prefix Length & Subnet Masks
<!-- Prefixes | The number behind the slash | What /26 says about size, borders and who may sit there -->
The number behind the slash counts the bits that are fixed. The others are free, and each free bit doubles the block: a /26 has 32 - 26 = 6 free bits, so 2⁶ = 64 addresses.

![Dots on a falling line. A /8 has 16.8 million addresses, a /16 has 65,536, a /22 has 1,024, a /26 has 64 and a /32 has one](./figures/sizes.svg)
*Figure 9: One more behind the slash means half as many addresses. Between /16 and /26 lie ten cuts, so a factor of 1,024. Computed by tables.py.*

**The same block is written in five ways**, and you'll meet all of them:

| Spelling | The Miramar | Where |
|---|---|---|
| prefix | 10.20.6.192/26 | routers, clouds, Linux, firewalls |
| subnet mask: a 1 for every fixed bit | 255.255.255.192 | Wi-Fi settings, Windows, printers |
| the same mask in hexadecimal: one character from 0 to f for every 4 bits, so f is 1111 and c is 1100 | 0xffffffc0 | `ifconfig` on a Mac |
| wildcard mask: a 1 for every free bit | 0.0.0.63 | access lists on Cisco's routers [[28]](#r28) |
| range | 10.20.6.192 to 10.20.6.255 | tickets, spreadsheets |

The wildcard mask is the subnet mask turned around: 255 - 192 = 63. Whoever types one where the other belongs gets a rule for quite different addresses, and usually no error.

**By hand, without binary**: look at the number in which the length ends. For /26 that's the fourth one. The step is 256 - 192 = 64. So blocks begin at 0, 64, 128 and 192, and nowhere else. 200 lies between 192 and 255: it belongs to 10.20.6.192/26.

**Not every address can be given to a host.** The first is the name of the network, the last is the broadcast address. The rest follows from where the subnet is:

| Subnet | Addresses | For your hosts | Why |
|---|---:|---:|---|
| /26 in an office | 64 | 61 | without network, broadcast and gateway |
| /24 in an office | 256 | 253 | the same three. The often quoted 254 counts the gateway as a host |
| /24 on AWS | 256 | 251 | without five: network, router, name server, one kept for the future, and the last [[5]](#r5) |
| /24 on Azure | 256 | 251 | without five: network, gateway, two for the name service, and the last [[6]](#r6) |
| /24 on Google Cloud | 256 | 252 | without four: network, gateway, one kept for the future, and the last. This counts for a subnet's main range only [[7]](#r7) |
| /31 between two routers | 2 | 2 | a cable with two ends needs no broadcast, so both may be used [[4]](#r4) |
| /32 | 1 | 1 | one single host, in routes and firewall rules |

Sources: [[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)[[28]](#r28)

<a id="ap-06"></a>
## `AP-06` Variable-Length Subnet Masks
<!-- Address Planning | A plan for ten years | Three sites with twelve subnets each, and what happens when some leave -->
Vito gives the large hotel 512 chairs and the small one 64. Networks do the same: each subnet of a company may have its own length. That's called VLSM, variable-length subnet masks.

**The size of one subnet.** Take the hosts you expect at the end, add three (network, broadcast, gateway), and go up to the next power of two. 230 + 3 = 233 becomes 256, a /24. 40 + 3 = 43 becomes 64, a /26.

**The place.** A block of 256 can only begin at a multiple of 256. If you place **the largest first, one behind the other**, that comes out by itself, without gaps. Here is Porto, where nothing existed before, planned by the program of [Build your own](#by-14):

```text
$ python3 step4.py 10.20.64.0/20
10.20.64.0/22    to 10.20.67.255  900 hosts in  1024
10.20.68.0/23    to 10.20.69.255  450 hosts in   512
10.20.70.0/24    to 10.20.70.255  230 hosts in   256
10.20.71.0/24    to 10.20.71.255  200 hosts in   256
10.20.72.0/25    to 10.20.72.127  120 hosts in   128
10.20.72.128/25  to 10.20.72.255  120 hosts in   128
10.20.73.0/26    to 10.20.73.63    60 hosts in    64
10.20.73.64/26   to 10.20.73.127   40 hosts in    64
10.20.73.128/26  to 10.20.73.191   40 hosts in    64
10.20.73.192/26  to 10.20.73.255   40 hosts in    64
10.20.74.0/26    to 10.20.74.63    40 hosts in    64
10.20.74.64/26   to 10.20.74.127   40 hosts in    64
used 2,688 of 4,096 addresses = 66%
```

The sum by hand: 1,024 + 512 + 2 × 256 + 2 × 128 + 6 × 64 = 2,688. That's more than 2,048, so a /21 is too small and it takes a /20.

**Most sites have a past.** In São Paulo four subnets existed before anybody made a plan, and they stay where they are. The program puts the others around them:

![Above, the company's 65,536 addresses in four quarters. São Paulo, Porto and Oslo each use the first fourth of a quarter, the fourth quarter is free. Below, São Paulo's 4,096 addresses with 12 blocks from 64 to 1,024, four of which existed before, and the gaps between them](./figures/plan.svg)
*Figure 10: The block for 900 hosts had to move to .8.0, because each of the first two places for 1,024 was already touched. Computed by step4.py.*

**Room to grow lies beside a block, not in it.** The three sites could stand one behind the other: .0.0, .16.0, .32.0. They stand 64 apart instead. If São Paulo gets full, its /20 becomes a /19 and later a /18 by moving the border, and no host changes its address. RFC 3531 describes this way of handing out blocks: use the bits from the left, so that the space in the middle stays free as long as possible [[8]](#r8).

- **It costs nothing here**, because the addresses are private. With public ones, which cost money, you'd pack them tightly.
- **The exact fit is expensive later.** In the subnet for 120 hosts 128 - 123 = 5 addresses are left. If 120 isn't the number for the end but for today, take the next size.
- **Too large has a price as well**: every broadcast reaches all hosts of the subnet. The question "who has this address?" of one laptop is heard by 900 machines.

**With a pencil the order counts, for a program it doesn't.** The program below makes 5,000 plans that need all 1,024 addresses exactly, and tries three ways:

```text
$ python3 tables.py order
5,000 plans that need all 1,024 addresses. How many fit?
largest first, end to end          100%
any order, end to end               14%
any order, first hole that fits    100%
```

If each new block takes **the first hole that fits**, everything fits, in any order. Take 64, then 512, then 256: the 64 stands at 0, the 512 at 512, the 256 at 256. What stays free is a 64 and a 128. That's no accident: a block that takes the first hole from the left leaves holes of 64, 128, 256 and so on, never two of the same size. If none of them is large enough for the next block, then all of them together aren't either. "Largest first" is for people who write one line below the other and never look back.

**Holes come from giving back.** Let the beach consist of 16 pieces of 64, and eight hotels leave. Half of the beach is free. The program tries all 12,870 ways in which that can happen:

```text
$ python3 tables.py holes
room for one block of  64: 12,870 of 12,870 = 100.000%
room for one block of 128: 12,614 of 12,870 =  98.011%
room for one block of 256:  1,974 of 12,870 =  15.338%
room for one block of 512:      2 of 12,870 =   0.016%
```

For 512 chairs in one piece it has to be exactly the left or exactly the right half: 2 of 12,870. A block of 256, half of what's free, is there in 15 of 100 cases.

- **So "2,000 addresses free" says nothing** about whether a /24 can be had. Ask for the largest free block.
- **Clouds feel it too.** AWS can give a machine blocks of 16 addresses, and a subnet full of single holes has none left ([Virtual Private Cloud](../../../cloud/cloud-networking/virtual-private-cloud/README.md#ni-27)).
- **What helps**: short-lived things in a range of their own, blocks of one size for each purpose, and moving a hotel before the large one is at the door. A [memory allocator](../../../languages-compilers/runtime-memory/memory-allocators/README.md) that hands out blocks of a power of two has the same holes.

**Some machines need a whole block.** In a **cluster**, a group of machines on which another program decides what runs where, each machine often gets 256 addresses in advance, one for each program that it may start later. There you count blocks, not hosts: a /16 is enough for 2^(24-16) = 256 machines. How that surprised a company is in [the second case](#rc-13).

Sources: [[1]](#r1)[[8]](#r8)

<a id="ap-07"></a>
## `AP-07` Route Summarization
<!-- Address Planning |  | How twelve routes become one, and what a hole in the block does -->
Nando's board needs one line for Aurora and Miramar together. In the same way Oslo needs one route for all of São Paulo: 10.20.0.0/20 instead of twelve. That's called summarization, or aggregation.

Two blocks become one without adding anything only if they're the two halves of one cut. The program of step 3 tries it:

```text
$ python3 step3.py 10.20.6.128/26 10.20.6.192/26
merged            10.20.6.128/25
one block for all 10.20.6.128/25 with 0 addresses that weren't in the list

$ python3 step3.py 10.20.6.192/26 10.20.7.0/26
merged            10.20.6.192/26, 10.20.7.0/26
one block for all 10.20.6.0/23 with 384 addresses that weren't in the list
```

The second pair, Miramar and Stella, is as close as the first. But the smallest block around both has 512 addresses, and 384 of them belong to neither.

A route for a whole site is allowed more than that. São Paulo's twelve blocks have five different sizes and gaps between them, and still one /20 stands for all. That's fine if two things hold: whatever lives elsewhere has a longer route there, and the router that announces the sum throws away what it can't deliver.

**A sign with a hole.** Of São Paulo's /20 only 2,688 of 4,096 addresses are in use. A packet for one of the others comes too, because the sign says so. São Paulo's router has no route for it. But it has a default route, and that leads back to where the packet came from. So the packet goes back and forth. Each router lowers a counter in it by 1, and at 0 it's thrown away. That's why the router that announces the sum also gets a route that says "throw it away" for the whole /20. It catches whatever has no better one [[1]](#r1). Linux calls it `blackhole` [[29]](#r29), others `Null0`. This line wasn't run for this page, it needs Linux and a router's rights:

```text
ip route add blackhole 10.20.0.0/20
```

The real subnets keep working next to it, because **of all prefixes that fit, a router takes the longest** ([Routing Tables](../../routing/routing-tables/README.md)). The other side of this rule: if one subnet of São Paulo moves to Oslo and keeps its addresses, Oslo announces the longer prefix, and the sum may stay. Each such exception is one more line for everybody.

**The internet depends on it.** The CIDR standard exists because the routers' lists grew faster than the routers [[1]](#r1). Today a prefix longer than /24 is generally neither announced nor accepted there [[13]](#r13). So a /24 is the smallest block with which a company can move from one provider to another.

Sources: [[1]](#r1)[[13]](#r13)[[29]](#r29)

<a id="ap-08"></a>
## `AP-08` Overlapping Ranges
<!-- Address Planning |  | The merger, the VPN and the container network that all use the same numbers -->
Gino's 712 and Vito's 712 have relatives in many companies, because all of them take their private addresses from the same three ranges, 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16. Nobody hands them out, so nobody notices that two have the same.

You meet it in three places: two companies merge, a laptop at home is connected to the office through the internet (a **VPN**, a protected connection that makes it a part of the office network) and both sides use 192.168.1.0/24, or a program takes a range by itself that the network outside already uses. Docker does that: it runs programs in closed boxes, **containers**, and gives them a small network inside the laptop ([the train](#rc-12)).

**How likely is it?** Say each company takes one random /16 from 10.0.0.0/8, which has 256 of them:

```text
$ python3 tables.py odds
 2 companies:   0.4% that two have the same
10 companies:  16.3% that two have the same
19 companies:  49.6% that two have the same
20 companies:  53.3% that two have the same
40 companies:  96.0% that two have the same
```

For two, chance is on your side: 1 in 256. That's why RFC 1918, the document that set these ranges aside, strongly recommends choosing at random [[9]](#r9). People don't. They take 10.0.0.0/16 from the example, and then two companies are enough.

- **Prevention is a list.** One table for the whole company, with a line for every office, cloud network, cluster and VPN. A new range is taken from the list, never from an example. The program behind such a list is called IPAM, IP address management.
- **The check is two comparisons.** Two blocks overlap exactly if one of them contains the first address of the other. Blocks that are only cut in the middle never overlap by a part: they're apart, or one lies inside the other.
- **Once it has happened**, one side gets new addresses, or a translator stands between them. The ways out, sorted by effort, are in [Virtual Private Cloud](../../../cloud/cloud-networking/virtual-private-cloud/README.md#ia-11), the translator itself in [Private Addresses & NAT](../private-addresses-nat/README.md).

Sources: [[9]](#r9)

<a id="ap-09"></a>
## `AP-09` IPv6 Subnets
<!-- Address Planning |  | Why saving addresses is the wrong instinct with IPv6 -->
On an endless beach nobody counts chairs. An IPv6 address has 128 bits, and nearly every subnet is a /64, whether it holds two machines or two thousand. That leaves 2⁶⁴ addresses in each. The question isn't "how many hosts?" any more but "how many subnets?"

| Block | Holds | Given to |
|---|---:|---|
| /48 | 65,536 subnets | a site or a company |
| /56 | 256 subnets | a home or a small site |
| /64 | one subnet | a room, a VLAN, a Wi-Fi |
| /127 | 2 addresses | a cable between two routers, the documented exception |

- **Don't make subnets longer than /64.** With IPv6 a host can make up the second half of its address by itself (this is called SLAAC). For that it needs 64 free bits, and anything else is outside the current specifications [[11]](#r11).
- **There's no single right size for a site.** /48 was the general advice until 2011. Since then a home may get less, but it should always get more than one /64 [[12]](#r12).
- **The merger gets easy.** Private IPv6 blocks (fd00::/8) contain 40 random bits. If two companies really draw them, the chance that they're the same is 1 in 2⁴⁰, about 1 in 1,100 billion [[10]](#r10).
- **The arithmetic stays the same.** Cut at multiples of 4 bits, then each border falls between two characters of the address.

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12)

Now you can plan. What does a computer do with the 26 in the billionths of a second that it has for each packet, and why does one wrongly typed length only break some connections?

# Level 3: Under the hood
Salome's glance at four arrows is three instructions in a processor. Around them lie the mistakes that cost people whole afternoons: a mask that nobody checks, one machine that sees a neighbor where none is, and two programs that chose the same range.

Four more words: **XOR** compares two bits and gives 1 if they're different. **AND** gives 1 if both are 1 ([Bit Manipulation](../../../data-structures-algorithms/math-bits/bit-manipulation/README.md)). A **cycle** is one tick of the processor's clock, here 0.41 ns, and a **nanosecond** (ns) is a billionth of a second.

<a id="ma-10"></a>
## `MA-10` Prefix Match & the /0 Trap
<!-- Masks | The check in slow motion | Is 10.20.6.200 in 10.20.6.192/26, and which masks break the check? -->
The rule for hosts says: take the bits that the mask selects from both addresses and compare them [[2]](#r2). Linux has this rule as a function of one line. `ifa` is the entry of one of the machine's own addresses [[14]](#r14):

```c
static inline bool inet_ifa_match(__be32 addr, const struct in_ifaddr *ifa)
{
	return !((addr^ifa->ifa_address)&ifa->ifa_mask);
}
```

It doesn't cut both addresses and compare the results. First XOR marks every place where the two differ, then AND keeps only the places that count. If nothing is left, it's a neighbor. That's the same answer with one AND less.

![Slow motion in nine steps. The ten last bits of the laptop's address and of the target are compared. For the printer two bits differ, both behind the first four, and the mask erases them: direct. For the file server the second bit differs too, the mask keeps it: to the router](./figures/match.svg)
*Figure 11: The rule, step by step. The ten bits are the ten arrows of a chair. For the printer nothing is left behind the mask, for the file server one bit is.*

| Time | What happens | The last ten bits |
|---|---|---|
| 0 ns | the laptop is chair 706, the target is the printer, chair 712 | 1011000010 and 1011001000 |
| 0.41 ns | XOR: two places differ | 0000001010 |
| 0.82 ns | AND with the mask 1111000000 | 0000000000 |
| 1.23 ns | nothing left: ours. Next comes the question "who has 10.20.6.200?" | 0 = direct |
| next packet | the target is the file server, chair 968 | 1111001000 |
| + 0.41 ns | XOR: three places differ | 0100001010 |
| + 0.82 ns | AND: the second place is among the first four and stays | 0100000000 |
| + 1.23 ns | something left: to the gateway 10.20.6.193 | not 0 = router |

The same function, translated by the compiler:

```text
$ python3 match.py code
arm64:
    eor w8, w1, w0
    tst w8, w2
    cset w0, eq
    ret
x86_64:
    pushq %rbp
    movq %rsp, %rbp
    xorl %esi, %edi
    xorl %eax, %eax
    testl %edx, %edi
    sete %al
    popq %rbp
    retq
```

`eor` and `xorl %esi, %edi` are the XOR, `tst` and `testl` the AND, `cset` and `sete` make a 1 out of "nothing left". `xorl %eax, %eax` clears the place for the result first, because `sete` writes only its lowest byte. `pushq`, `movq` and `popq` are the frame around every function.

Is that really a nanosecond? The program lets 200 million checks run, each waiting for the one before:

```text
$ python3 match.py time
check and one addition: 1.27 ns = 3.1 cycles at 2.44 GHz
```

Measured on an Apple M1 Max in its low-power mode, best of five runs. It fits the expected three cycles: XOR, AND, and an instruction that joins the answer with the addition, one cycle each.

**This is the rule, not the whole way of a packet.** Linux uses the function for questions about its own addresses, such as which of them fits a target as the sender [[14]](#r14)[[26]](#r26). When it sends, it gets the same answer from its list of routes: the own subnet stands there as a route without a gateway, next to all others, and the longest match wins. A connection remembers the result, so not every packet asks again. How the search works is in [Routing Tables](../../routing/routing-tables/README.md).

**The check trusts its mask.** A sign has its arrows at the front, without a gap. A mask is just a number, and nothing stops somebody from typing 255.255.0.255.

In 1985 that was even allowed: the bits "need not be adjacent" [[3]](#r3). CIDR ended it, a mask has to be contiguous, all ones in front and all zeros behind [[1]](#r1). Only then is it a number of cuts, and only then can it be written with a slash.

**A good mask is recognized with two operations.** Turn the mask around: a good one now has only ones at the end, such as 00111111. Add 1, and all of them flip: 01000000. The two have no bit in common, so their AND is 0. Linux's `bad_mask` does exactly that [[14]](#r14).

| Mask | Turned around | plus 1 | AND | |
|---|---|---|---|---|
| 255.255.255.192 | 0x0000003f | 0x00000040 | 0 | good |
| 255.255.0.255 | 0x0000ff00 | 0x0000ff01 | 0x0000ff00 | refused |

**Making a mask has a trap.** The usual way: take a 1, push it 32 - 26 = 6 places to the left, subtract 1, turn it around. For /0, the default route, that means 32 places. In C pushing a 32-bit number by 32 isn't defined, and on this processor nothing moves at all:

```text
$ python3 match.py shift
/26  careless ffffffc0   as in Linux ffffffc0
/1   careless 80000000   as in Linux 80000000
/0   careless ffffffff   as in Linux 00000000
```

The careless version turns /0 into a mask of 32 ones. "Everything" becomes "only the address 0.0.0.0", and nobody gets out of the network. Linux asks for 0 first [[14]](#r14). The compiler finds the mistake if you let it (`-fsanitize=undefined`):

```text
$ python3 match.py ubsan
7:72: runtime error: shift exponent 32 is too large for 32-bit type 'unsigned int'
```

In Python, numbers have no fixed width, so `FULL << 32 & FULL` in step 1 is correct. Whoever carries the line over to C, Java or Go has to look at /0 again. In Java the push by 32 does nothing either, because only the last five bits of the 32 count, and they are 0 [[30]](#r30). In Java 26 `~((1 << 32) - 1)` is 0xffffffff too, tried with a variable for the 32. In Go there's no upper limit: a push by 32 leaves 0, and the formula is right. That's what its specification says [[31]](#r31), it wasn't run here.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[14]](#r14)[[26]](#r26)[[30]](#r30)[[31]](#r31)

<a id="ma-11"></a>
## `MA-11` Subnet Mask Mismatch
<!-- Masks | A fault that takes hours | The machine that reaches everybody except the room next door -->
Somebody repaints Salome's sign, and now it has only two arrows. She thinks a quarter of the beach is hers. For her own chairs nothing changes. But for a guest of the Aurora she no longer goes to the gate. She walks up and down her own row and looks for a chair that isn't there.

The printer 10.20.6.200 is set up by hand, and instead of 255.255.255.192 somebody types what they always type, 255.255.255.0. In the subnet next door, where the Aurora is, stands a scanner with the address 10.20.6.140. Now the printer thinks that the scanner is in its own room:

![The printer with the wrong length asks in its own subnet who has the address ending in 140. The laptop and the router hear it, but it isn't their address, and the router doesn't pass the broadcast on. The scanner in the next subnet never hears it](./figures/wrong.svg)
*Figure 12: The question goes to the wrong room. The scanner is fine, the router is fine, and no message says what's wrong.*

What works and what doesn't, computed with the program of the first step. The columns are two neighbors in the same room, the scanner next door, the file server, and a machine on the internet:

```text
$ python3 tables.py wrong
machine       typed  10.20.6.210    10.20.6.240    10.20.6.140    10.20.7.200    198.51.100.80
10.20.6.200   /26    direct         direct         gate           gate           gate
10.20.6.200   /24    direct         direct         LOST: direct   gate           gate
10.20.6.200   /16    direct         direct         LOST: direct   LOST: direct   gate
10.20.6.200   /27    direct         gate           gate           gate           gate
10.20.6.230   /27    LOST: no gate  direct         LOST: no gate  LOST: no gate  LOST: no gate
```

- **Too short (/24, /16): some targets are lost.** The machine reaches its room and the whole internet. Only the subnets that lie inside its wrong idea of "ours" are gone. The connection fails in both directions: the scanner's packet does arrive, but the printer's answer to it doesn't.
- **Too long (/27): it depends.** The printer at .200 still has the gateway .193 in its half, and everything works. Only its neighbor .240, in the other half of the same room, is now reached by a detour through the router. The machine at .230 sits in the other half. Its gateway isn't in its own subnet any more, so it has no way out. Linux refuses such a gateway with "Nexthop has invalid gateway" [[15]](#r15).
- **It hides behind helpful routers.** With **proxy ARP** a router answers such questions in place of the machine next door, and everything works [[19]](#r19). On the day that somebody replaces the router, a mistake that's years old breaks.

**How to find it in two minutes instead of two hours**, on the machine that can't be reached (the Linux commands weren't run for this page):

1. Look at address and length: `ip addr` on Linux, `ifconfig` on a Mac, `ipconfig` on Windows. Compare them with a neighbor that works.
2. Ask which way it would take: `ip route get 10.20.6.140`. If the answer has no `via`, it wants to go there directly.
3. Look for a question without an answer: `ip neigh` shows the target as `INCOMPLETE` (no answer yet) or `FAILED` (it stopped asking) [[32]](#r32).

And the cure that lasts: nobody types masks. [DHCP](../../local-networks/dhcp/README.md) hands out address, length and gateway together.

Sources: [[15]](#r15)[[19]](#r19)[[32]](#r32)

<a id="rc-12"></a>
## `RC-12` Docker on the Train
<!-- Real Cases | Two reports from engineers | Why developers couldn't use the Wi-Fi of a German high-speed train -->
**What people saw.** In December 2019 Nico Schottelius reports from a train on the blog of the company ungleich. The laptop is connected to the Wi-Fi, but the train's name server doesn't answer. Switching the firewall off changes nothing [[21]](#r21). Another developer in an ICE, the fast train of Deutsche Bahn, doesn't even get the page on which passengers log in [[22]](#r22).

![The front of a white high-speed train with a red stripe and the letters ICE, standing at a platform in a station hall](./figures/ice.jpg)
*Figure 13: An ICE 4 in Munich's main station. A device that joins the Wi-Fi gets its address from a network inside the train. Photo: Wilfredo Rodríguez (Wilfredor), [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:ICE_4_trainset_9015_at_Munchen_Hauptbahnhof_01.jpg). Cropped and scaled down.*

**What happened inside.** Schottelius prints his routing table. These are its lines [[21]](#r21):

```text
default via 172.18.0.1 dev wlp0s20f3 proto dhcp src 172.18.111.45 metric 302 mtu 1440
172.17.0.0/16 dev docker0 proto kernel scope link src 172.17.0.1
172.18.0.0/16 dev br-afd64455b4a2 proto kernel scope link src 172.18.0.1
172.18.0.0/16 dev wlp0s20f3 proto dhcp scope link src 172.18.111.45 metric 302 mtu 1440
```

`wlp0s20f3` is the Wi-Fi, `br-afd64455b4a2` a network that exists only inside the laptop. Both say: 172.18.0.0/16 is mine. The prefixes are equally long, so the length decides nothing. Then the smaller `metric` wins, and the internal line shows none. Linux leaves the metric out of its answer exactly when it's 0 [[15]](#r15). So packets for the train's network go into the laptop's own empty one.

The train's gateway and name server, 172.18.0.1, is a special case: the laptop itself has this address in its internal network (`src 172.18.0.1` in the third line). Linux looks at its own addresses before any route [[27]](#r27), so a question to the name server doesn't get out either. By this rule a ping to 172.18.0.1 should be answered by the laptop itself. The report says that it got no answer, and doesn't explain it. This page doesn't know why either. The cause doesn't hang on it: the table shows the range twice, Schottelius names this overlap as the reason, and the second report found the same one, with packets for the train going into Docker's network [[22]](#r22).

![Three pictures. At home Docker gives a new network the range 172.18.0.0/16. On the train the Wi-Fi uses the same range, and the routing table has it twice, with the numbers 0 and 302. A packet for the train's gate, 172.18.0.1, never leaves the laptop, because the laptop has the same address itself](./figures/train.svg)
*Figure 14: Docker chose first, and at that time the range was free. The two reports in one story: the addresses are from the first, the missing login page from the second.*

**The cause** is two programs that choose without knowing of each other. Docker takes its ranges from a built-in list: 172.17.0.0/16 for its standard network, and 172.18.0.0/16 for the first one that you create [[20]](#r20)[[22]](#r22). It does avoid ranges that the machine already uses [[23]](#r23), but it can only see the networks of that moment, not the train of next week.

**What was changed.** Docker can be given another range. In September 2024 a third user published the way for the same train [[24]](#r24): stop the containers, remove the old networks with `docker network prune` (it deletes every network that no container uses), add this to `/etc/docker/daemon.json`, and restart Docker.

```json
{ "default-address-pools": [ { "base": "172.19.0.0/16", "size": 24 } ] }
```

- **The order matters.** With old networks still in place, Docker may refuse to start: "all predefined address pools have been fully subnetted" [[24]](#r24). Settings that are already in the file have to stay there. These steps are the author's, they weren't run for this page.
- **`size` is the real improvement.** The built-in list gives each network a /16, 65,536 addresses for a handful of containers. It ends after 31 networks: 15 of a /16, from 172.17 to 172.31, and 16 of a /20 from 192.168.0.0/16 (calc from [[20]](#r20)). Cut into /24, a single /16 is enough for 256.
- **It's a better guess, not a cure.** Schottelius asks which range would be safe: 10.0.0.0/8 meets the next company, 192.168.0.0/16 the next home. No private IPv4 range is reserved for "only inside my own machine".

A search for a statement by Deutsche Bahn about its range found none. Why the train uses it stays open here, and whether it still does.

In the language of the beach: Gino's beach was inside Salome's own hotel, and she took every order for 712 to a row of empty chairs.

Sources: [[15]](#r15)[[20]](#r20)[[21]](#r21)[[22]](#r22)[[23]](#r23)[[24]](#r24)[[27]](#r27)

<a id="rc-13"></a>
## `RC-13` A Cluster That Stopped at 256 Nodes
<!-- Real Cases |  | 65,536 addresses, a few thousand pods, and still "IP space is exhausted" -->
Imagine that every waiter gets 256 chairs, so that nobody ever has to ask Vito again. Many clusters work like that. The best known program for them is **Kubernetes**. It calls each machine a **node** and each running copy of a program a **pod**, and each pod has an address of its own. **GKE** is Kubernetes rented from Google.

**What people saw.** Dmitri Lerko describes it in February 2020 [[25]](#r25). A colleague reports that a deployment takes very long. Normally it's done in minutes, now it has been hanging for about an hour. Half of the new pods run and serve users, the other half waits.

![A square of 16 times 16 small boxes, all taken. Each is a block of 256 addresses for one node, with only its lower part colored. Beside it stands node 257 without a block, and pods that wait](./figures/grid.svg)
*Figure 15: The moment it stopped. All 256 blocks are given out, and in each most addresses are unused. The colored part is the most that a node could use, 110 of 256. How full they were isn't in the report.*

**What happened inside.** There were too few machines for the new pods, and the program that adds machines failed. Two lines held the solution, shortened here:

```text
0/256 nodes are available: ... 173 Insufficient memory, 214 node(s) didn't match node selector ...
Instance 'INSTANCE' creation failed: IP space of '.../subnetworks/SUBNETWORK' is exhausted.
```

The number 256 made them suspicious: too round for chance. But the pods had a /16, 65,536 addresses, and only thousands of pods were running.

**The cause.** They knew that a node carries at most 110 pods, but not that the addresses are taken in advance. So their first new estimate was 65,536 / 110 = 595 nodes. That didn't fit either. Kubernetes gives each node a whole block, by default a /24 [[16]](#r16), so that it can start pods without asking anybody. GKE computes the block from the largest number of pods that a node may carry: at least two addresses for each, so that an address isn't used again the moment a pod has died [[17]](#r17). 110 pods need 220, and the next power of two is 256. And 65,536 / 256 = 256 nodes, exactly the number in the message.

![A falling staircase. With up to 32 pods per node a /16 holds 1,024 nodes, with up to 64 it holds 512, with 65 to 128 it holds 256, above that 128](./figures/nodes.svg)
*Figure 16: The 65th pod per node halves the cluster. Whether the pods exist doesn't matter, only how many are allowed. Computed by tables.py with GKE's rule. Values below 17 are left out.*

So a cluster has two limits, and people count only the second one: blocks for nodes, and addresses for pods. With the default the pods can use at most 256 × 110 = 28,160 of the 65,536 addresses, 43 %.

**What was changed.** Groups of nodes that never carry many pods got a lower limit. That reduced the use of addresses by about 30 %. How many pods ran at that moment and what it cost the company isn't in the report.

**The lesson**: compute the number of blocks before the number of addresses, and do it at the start. The range of a cluster is hard to change later, while the limit per node can be set for each new group of nodes [[17]](#r17). Others count differently: Calico, another network for clusters, hands out blocks of 64 addresses and gives a node more of them when it needs them [[18]](#r18). On AWS's own one, pods take single addresses from the subnet of the machine ([how large that has to be](../../../cloud/cloud-networking/virtual-private-cloud/README.md#ia-10)). Neon ran into the same wall from the other side, with single addresses in subnets that were too small ([Virtual Private Cloud](../../../cloud/cloud-networking/virtual-private-cloud/README.md#rc-32)).

In the language of the beach: every hotel had 256 chairs and room for 110 guests at most. There were empty chairs everywhere, and not one piece left for the next hotel.

Sources: [[16]](#r16)[[17]](#r17)[[18]](#r18)[[25]](#r25)

# Build your own
A small address planner in four steps, in plain Python. Put the four files into one folder, under the names in their second lines, and run them in a terminal in that folder. Each one imports the ones before.

<a id="by-14"></a>
## `BY-14` Subnet Planner in Four Steps
<!-- Build Your Own | From one check to a plan | Match, describe, merge and plan with 32-bit numbers -->
**Step 1: ours or the gate?** An address is one number with 32 bits. The mask is 32 ones, pushed to the left. Then one AND and one comparison:

```python
# Step 1: ours or the gate? One AND and one comparison.
# Run: python3 step1.py 10.20.6.192/26 10.20.6.200 10.20.7.200
import sys

FULL = 0xFFFFFFFF                                    # 32 ones


def number(text):
    """'10.20.6.200' -> 169084616. Four numbers from 0 to 255, or a ValueError."""
    parts = text.split(".")
    if len(parts) != 4 or not all(p in map(str, range(256)) for p in parts):
        raise ValueError(f"not an address: {text!r}")
    a, b, c, d = map(int, parts)
    return a << 24 | b << 16 | c << 8 | d


def text(n):
    return ".".join(str(n >> s & 255) for s in (24, 16, 8, 0))


def bits(n):
    return " ".join(f"{n >> s & 255:08b}" for s in (24, 16, 8, 0))


def mask(length):
    return FULL << (32 - length) & FULL              # length ones, then zeros


def prefix(words):
    """'10.20.6.192/26' -> (169084608, 26)"""
    address, slash, length = words.partition("/")
    if length not in map(str, range(33)):
        raise ValueError(f"a prefix ends in /0 to /32: {words!r}")
    base, length = number(address), int(length)
    if base & ~mask(length):
        raise ValueError(f"{words} isn't the start of a block, {text(base & mask(length))}/{length} is")
    return base, length


def contains(net, address):
    base, length = net
    return address & mask(length) == base


if __name__ == "__main__":
    net = prefix(sys.argv[1])
    print("mask    ", bits(mask(net[1])), "", text(mask(net[1])))
    print("network ", bits(net[0]), "", text(net[0]))
    for a in map(number, sys.argv[2:]):
        print("\naddress ", bits(a), "", text(a))
        print("AND mask", bits(a & mask(net[1])), "", text(a & mask(net[1])), "-> ours" if contains(net, a) else "-> to the gate")
```

```text
$ python3 step1.py 10.20.6.192/26 10.20.6.200 10.20.7.200
mask     11111111 11111111 11111111 11000000  255.255.255.192
network  00001010 00010100 00000110 11000000  10.20.6.192

address  00001010 00010100 00000110 11001000  10.20.6.200
AND mask 00001010 00010100 00000110 11000000  10.20.6.192 -> ours

address  00001010 00010100 00000111 11001000  10.20.7.200
AND mask 00001010 00010100 00000111 11000000  10.20.7.192 -> to the gate
```

Read the binary lines from top to bottom: the 1 in the third group is what sends chair 968 to the gate. The program refuses `10.20.6.200/26` with an error. Many tools accept it and silently use 10.20.6.192, and some mean "this host, in this subnet". For a rule that you write into a firewall, a refusal is better than a guess.

**Step 2: everything that follows from the length.** Size, last address, the other spellings, and one cut:

```python
# Step 2: everything that follows from the number behind the slash.
# Run: python3 step2.py 10.20.6.192/26
import sys
from step1 import FULL, mask, number, prefix, text


def show(net):
    return f"{text(net[0])}/{net[1]}"


def size(length):
    return 1 << (32 - length)


def last(net):
    return net[0] + size(net[1]) - 1


def usable(length):
    """Without network and broadcast address. /31 and /32 have neither."""
    return size(length) - 2 if length < 31 else size(length)


def halves(net):
    base, length = net
    if length == 32:
        raise ValueError("one address can't be cut")
    return (base, length + 1), (base + size(length + 1), length + 1)


if __name__ == "__main__":
    net = prefix(sys.argv[1])
    print("prefix        ", show(net))
    print("range         ", text(net[0]), "to", text(last(net)))
    print("subnet mask   ", text(mask(net[1])), f"= 0x{mask(net[1]):08x}")
    print("wildcard mask ", text(mask(net[1]) ^ FULL))
    print("addresses     ", f"{size(net[1]):,}, usable {usable(net[1]):,}")
    if net[1] < 32:
        print("cut once      ", " and ".join(map(show, halves(net))))
```

```text
$ python3 step2.py 10.20.6.192/26
prefix         10.20.6.192/26
range          10.20.6.192 to 10.20.6.255
subnet mask    255.255.255.192 = 0xffffffc0
wildcard mask  0.0.0.63
addresses      64, usable 62
cut once       10.20.6.192/27 and 10.20.6.224/27
```

**Step 3: one sign for two.** `merge` puts two halves of one cut back together, again and again. Their first addresses show whether they are halves: they differ in exactly one bit, the one of the last cut. XOR (`^` in Python) leaves a 1 exactly there. `pieces` does the opposite and writes any range as prefixes.

```python
# Step 3: one sign for two. Merge prefixes, and write any range as prefixes.
# Run: python3 step3.py 10.20.6.128/26 10.20.6.192/26     or: python3 step3.py test
import ipaddress
import random
import sys
from step1 import mask, prefix
from step2 import last, show, size


def merge(nets):
    """The shortest list that covers exactly the same addresses."""
    out = []
    for net in sorted(set(nets)):
        if out and net[0] <= last(out[-1]):
            continue                                 # lies inside the one before
        out.append(net)
        while len(out) > 1 and out[-1][1] == out[-2][1] and out[-2][0] ^ out[-1][0] == size(out[-1][1]):
            out.pop()                                # two halves of one cut
            out[-1] = (out[-1][0], out[-1][1] - 1)
    return out


def around(nets):
    """The smallest single block that holds all of them."""
    low, high = min(n[0] for n in nets), max(map(last, nets))
    length = next(k for k in range(32, -1, -1) if low & mask(k) == high & mask(k))
    return low & mask(length), length


def pieces(first, end):
    """The range from first to end, both included, as few prefixes as possible."""
    out = []
    while first <= end:
        length = next(k for k in range(33) if first & ~mask(k) == 0 and first + size(k) - 1 <= end)
        out.append((first, length))
        first += size(length)
    return out


def test(rounds=3000):
    rng = random.Random(4)
    std = lambda n: ipaddress.ip_network((n[0], n[1]))
    for _ in range(rounds):
        nets = [(rng.randrange(64) << 4 & mask(k), k) for k in (rng.randint(24, 28) for _ in range(rng.randint(1, 9)))]
        assert [std(n) for n in merge(nets)] == list(ipaddress.collapse_addresses(map(std, nets)))
        low, high = sorted(rng.randrange(1 << 32) for _ in "ab")
        assert [std(n) for n in pieces(low, high)] == list(ipaddress.summarize_address_range(
            ipaddress.ip_address(low), ipaddress.ip_address(high)))
    print(f"{rounds:,} random lists and {rounds:,} random ranges: the same as Python's ipaddress")


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        test()
    elif len(sys.argv) < 2:
        sys.exit("give me at least one prefix")
    else:
        nets = [prefix(a) for a in sys.argv[1:]]
        one = around(nets)
        given = sum(size(n[1]) for n in merge(nets))
        print("merged           ", ", ".join(map(show, merge(nets))))
        print("one block for all", show(one), f"with {size(one[1]) - given:,} addresses that weren't in the list")
```

```text
$ python3 step3.py test
3,000 random lists and 3,000 random ranges: the same as Python's ipaddress
```

Python has all this built in, in its module `ipaddress`. That's good for the test: two programs that were written separately agree on 6,000 random cases.

**Step 4: the plan.** The largest first, each on a border of its own size, and around whatever exists already:

```python
# Step 4: a plan for one site: 12 subnets, the largest first, each on a border of its own size.
# Run: python3 step4.py 10.20.0.0/20 with     (with = four subnets exist already)
#      python3 step4.py 10.20.64.0/20         python3 step4.py forty
import sys
from step1 import prefix, text
from step2 import last, show, size
from step3 import pieces

HOSTS = [900, 450, 230, 200, 120, 120, 60, 40, 40, 40, 40, 40]
EXIST = {"10.20.0.0/24": 200, "10.20.6.128/26": 40, "10.20.6.192/26": 40, "10.20.7.192/26": 40}


def length_for(hosts):
    """Room for the hosts, the router, the network and the broadcast address."""
    return next(k for k in range(30, -1, -1) if size(k) >= hosts + 3)


def plan(block, needs, taken=()):
    """[(net, hosts)] in the order of the addresses. taken stays where it is."""
    done = [(prefix(p), h) for p, h in dict(taken).items()]
    for hosts in sorted(needs, reverse=True):
        length = length_for(hosts)
        for base in range(block[0], last(block) + 1, size(length)):      # only borders of its own size
            end = base + size(length) - 1
            if end <= last(block) and all(end < n[0] or base > last(n) for n, _ in done):
                done.append(((base, length), hosts))
                break
        else:
            raise ValueError(f"no room for {hosts} hosts in {show(block)}")
    return sorted(done)


def forty(block=prefix("10.20.4.0/22"), step=40):
    """What if every hotel gets exactly 40?"""
    total = 0
    for i in range(size(block[1]) // step):
        first = block[0] + i * step
        nets = pieces(first, first + step - 1)
        total += len(nets)
        if i in (0, 1, 17):
            print(f"chairs {i * step:3} to {i * step + step - 1}:", ", ".join(map(show, nets)))
    print(f"{size(block[1]) // step} pieces of {step} need {total} prefixes, {size(block[1]) // 64} pieces of 64 need {size(block[1]) // 64}")


if __name__ == "__main__":
    if sys.argv[1:] == ["forty"]:
        sys.exit(forty())
    if len(sys.argv) < 2:
        sys.exit("give me a block, such as 10.20.64.0/20")
    block, taken = prefix(sys.argv[1]), EXIST if "with" in sys.argv else {}
    needs = list(HOSTS)
    for hosts in taken.values():
        needs.remove(hosts)
    try:
        rows = plan(block, needs, taken)
    except ValueError as problem:
        sys.exit(print(problem))
    for net, hosts in rows:
        print(f"{show(net):16} to {text(last(net)):12} {hosts:4} hosts in {size(net[1]):5}", "exists" if show(net) in taken else "")
    used = sum(size(net[1]) for net, _ in rows)
    print(f"used {used:,} of {size(block[1]):,} addresses = {used / size(block[1]):.0%}")
```

```text
$ python3 step4.py 10.20.0.0/20 with
10.20.0.0/24     to 10.20.0.255   200 hosts in   256 exists
10.20.1.0/24     to 10.20.1.255   230 hosts in   256
10.20.2.0/23     to 10.20.3.255   450 hosts in   512
10.20.4.0/25     to 10.20.4.127   120 hosts in   128
10.20.4.128/25   to 10.20.4.255   120 hosts in   128
10.20.5.0/26     to 10.20.5.63     60 hosts in    64
10.20.5.64/26    to 10.20.5.127    40 hosts in    64
10.20.5.128/26   to 10.20.5.191    40 hosts in    64
10.20.6.128/26   to 10.20.6.191    40 hosts in    64 exists
10.20.6.192/26   to 10.20.6.255    40 hosts in    64 exists
10.20.7.192/26   to 10.20.7.255    40 hosts in    64 exists
10.20.8.0/22     to 10.20.11.255  900 hosts in  1024
used 2,688 of 4,096 addresses = 66%
```

**Break it.** Give the program half the space, and it tells you before anybody has bought a router:

```text
$ python3 step4.py 10.20.64.0/21
no room for 120 hosts in 10.20.64.0/21
```

Then the manager's wish from the first day: pieces of exactly 40.

```text
$ python3 step4.py forty
chairs   0 to 39: 10.20.4.0/27, 10.20.4.32/29
chairs  40 to 79: 10.20.4.40/29, 10.20.4.48/28, 10.20.4.64/28
chairs 680 to 719: 10.20.6.168/29, 10.20.6.176/28, 10.20.6.192/28
25 pieces of 40 need 62 prefixes, 16 pieces of 64 need 16
```

A block of 40 isn't one cut, it's two or three. 40 = 32 + 8. The exact pieces have an advantage: they seat 25 hotels, blocks of 64 only 16. The price is 62 lines in every router, firewall and cloud, two or three for each hotel instead of one, and no room to grow. The short sign costs 24 more chairs per hotel. With private addresses that's cheap.

The other programs of this page print its tables: `python3 tables.py sizes`, or `odds`, `nodes`, `order`, `holes`, `wrong`. And `python3 match.py code`, or `shift`, `ubsan`, `time`, if you have a C compiler.

<a id="by-15"></a>
## `BY-15` Exercises
<!-- Build Your Own |  | Four tasks from one glance to 128 bits -->
Try each one before you open its answer. The programs of all four are in one file:

<details><summary>answers.py, put it next to the four steps</summary>

```python
# The answers. Run: python3 answers.py 1, or 2, 3, 4
import ipaddress
import sys
from step1 import contains, number, prefix
from step2 import last, show, size, usable
from step3 import around, merge
from step1 import text
from step4 import plan


def one():
    net = prefix("10.20.7.0/25")
    print(show(net), "ends at", text(last(net)), "and holds", usable(net[1]), "hosts")
    for a in ("10.20.7.126", "10.20.7.130"):
        print(a, "is ours" if contains(net, number(a)) else "goes to the gate")


def two():
    for net, hosts in plan(prefix("10.20.4.0/22"), [500, 200, 100, 50]):
        print(f"{hosts:3} hosts: {show(net):16} usable {usable(net[1])}")


def three():
    nets = [prefix(f"10.20.{i}.0/24") for i in range(8, 16) if i != 13]
    print("exact:", ", ".join(map(show, merge(nets))))
    print("one sign:", show(around(nets)), "also covers 10.20.13.0/24:", contains(around(nets), number("10.20.13.0")))


def four():
    def six(address, length):                        # the same AND, with 128 bits
        return int(ipaddress.IPv6Address(address)) >> (128 - length) << (128 - length)
    site = six("2001:db8:20::", 48)
    for a in ("2001:db8:20:6::200", "2001:db8:21::1"):
        print(a, "is ours" if six(a, 48) == site else "goes to the gate")
    print(f"a /48 holds {2 ** (64 - 48):,} networks of /64, each with {2 ** 64:,} addresses")


if __name__ == "__main__":
    [one, two, three, four][int(sys.argv[1]) - 1]()
```

</details>

**1.** Without a computer: where does 10.20.7.0/25 end, how many hosts can it hold, and do 10.20.7.126 and 10.20.7.130 belong to it?

<details><summary>Answer</summary>

/25 leaves 7 free bits, 128 addresses: 0 to 127. Minus network and broadcast address that's 126, one of which is the gateway. 126 is inside, 130 is behind the border.

```text
$ python3 answers.py 1
10.20.7.0/25 ends at 10.20.7.127 and holds 126 hosts
10.20.7.126 is ours
10.20.7.130 goes to the gate
```

</details>

**2.** Cut 10.20.4.0/22 for four departments with 500, 200, 100 and 50 hosts. What's left?

<details><summary>Answer</summary>

500 + 3 needs 512, 200 + 3 needs 256, 100 + 3 needs 128, 50 + 3 needs 64. That's 960 of 1,024. Free is the last /26, 10.20.7.192/26. Usable means without network and broadcast address.

```text
$ python3 answers.py 2
500 hosts: 10.20.4.0/23     usable 510
200 hosts: 10.20.6.0/24     usable 254
100 hosts: 10.20.7.0/25     usable 126
 50 hosts: 10.20.7.128/26   usable 62
```

</details>

**3.** A site uses 10.20.8.0/24 to 10.20.15.0/24, but 10.20.13.0/24 has moved to another site. How many routes describe exactly what's left? And when may you still announce the single 10.20.8.0/21?

<details><summary>Answer</summary>

Three routes. The single one is allowed if the other site announces 10.20.13.0/24 itself: that prefix is longer and wins. If that line disappears, packets for 10.20.13.x come to the old site, and there the route that throws away has to be waiting.

```text
$ python3 answers.py 3
exact: 10.20.8.0/22, 10.20.12.0/24, 10.20.14.0/23
one sign: 10.20.8.0/21 also covers 10.20.13.0/24: True
```

</details>

**4.** Do the check of step 1 for IPv6: is 2001:db8:20:6::200 in 2001:db8:20::/48? And how many subnets does this site have?

<details><summary>Answer</summary>

Only the width changes, from 32 to 128 bits. Pushing to the right and back to the left erases the free bits, as the AND does.

```text
$ python3 answers.py 4
2001:db8:20:6::200 is ours
2001:db8:21::1 goes to the gate
a /48 holds 65,536 networks of /64, each with 18,446,744,073,709,551,616 addresses
```

</details>

# Reference
Tables to come back to: wrong sentences with their correction, every prefix length, and the sources.

<a id="rf-16"></a>
## `RF-16` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right -->
| People say | But |
|---|---|
| "A /28 is larger than a /24." | It has 16 addresses instead of 256. The number counts the fixed bits, so more means smaller |
| "A subnet that ends in .0 is a /24." | 10.20.4.0 is the start of a /22 here, and could be one of a /25. Without the length an address says nothing about its subnet |
| "An address that ends in .0 or .255 can't belong to a host." | In 10.20.4.0/22 the address 10.20.5.0 is a host like any other. Only the first and the last of the block are special |
| "Two subnets side by side can be summarized." | Only two halves of the same cut. 10.20.6.192/26 and 10.20.7.0/26 can't |
| "If the wrong mask were set, nothing would work." | With one that's too short everything works, except the subnets next door |
| "You have to place the largest block first." | Only if you never look back. The first hole that fits is always enough, until something is given back |
| "65,536 addresses are enough for 65,536 pods." | With blocks of 256 per node and 110 pods each, for 28,160 |
| "A separate subnet is a protection." | A router connects subnets, that's its job. What protects is a rule on the way ([Security Groups & Network ACLs](../../../cloud/cloud-networking/security-groups-network-acls/README.md)) |
| "Classes A, B and C still count." | The standard replaced them in 1993. A /24 in 10.0.0.0/8 is normal. The history is in [IPv4 & IPv6](../ipv4-ipv6/README.md) |

<a id="rf-17"></a>
## `RF-17` Prefix Table & Formulas
<!-- Reference |  | /8 to /32 with mask and size, and the sums behind them -->
| Prefix | Subnet mask | Addresses | Typical use |
|---|---|---:|---|
| /8 | 255.0.0.0 | 16,777,216 | 10.0.0.0/8, the largest private range |
| /12 | 255.240.0.0 | 1,048,576 | 172.16.0.0/12, the second one |
| /16 | 255.255.0.0 | 65,536 | a company, a cloud network, the pods of a cluster |
| /20 | 255.255.240.0 | 4,096 | a site, a large cloud subnet |
| /22 | 255.255.252.0 | 1,024 | a large office Wi-Fi |
| /24 | 255.255.255.0 | 256 | a home, an office floor, one Kubernetes node |
| /26 | 255.255.255.192 | 64 | a small department, one block in Calico |
| /28 | 255.255.255.240 | 16 | the smallest subnet on AWS [[5]](#r5) |
| /29 | 255.255.255.248 | 8 | the smallest subnet on Azure [[6]](#r6) |
| /31 | 255.255.255.254 | 2 | a cable between two routers |
| /32 | 255.255.255.255 | 1 | one host |

- **Addresses** in a /n = 2^(32-n). Hosts in an office = 2^(32-n) - 3 with the gateway.
- **Blocks** of /m in a /n = 2^(m-n). For example /24 in a /20: 2⁴ = 16.
- **Step** between two blocks = 256 minus the last number of the mask that isn't 0. For /22 that's 256 - 252 = 4, in the third place: .0.0, .4.0, .8.0.
- **Same subnet?** (a XOR b) AND mask = 0.
- **Same cut?** Two blocks of the same size whose first addresses differ in exactly one bit, the last bit of the prefix.
- **CIDR**: the way of writing and handing out blocks with a length behind a slash. **VLSM**: subnets of different length in one network. **IPAM**: the list of who has which block.

<a id="rf-18"></a>
## `RF-18` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 4632, "Classless Inter-domain Routing (CIDR)", August 2006 [link](https://www.rfc-editor.org/rfc/rfc4632.txt) | `read` |
| <a id="r2"></a>2 | RFC 1122, "Requirements for Internet Hosts", section 3.3.1.1, October 1989 [link](https://www.rfc-editor.org/rfc/rfc1122.txt) | `read` |
| <a id="r3"></a>3 | RFC 950, "Internet Standard Subnetting Procedure", August 1985 [link](https://www.rfc-editor.org/rfc/rfc950.txt) | `read` |
| <a id="r4"></a>4 | RFC 3021, "Using 31-Bit Prefixes on IPv4 Point-to-Point Links", December 2000 [link](https://www.rfc-editor.org/rfc/rfc3021.txt) | `read` |
| <a id="r5"></a>5 | AWS, "Subnet CIDR blocks", opened December 30, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html) | `read` |
| <a id="r6"></a>6 | Microsoft, "Azure Virtual Network FAQ", opened December 30, 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-faq) | `read` |
| <a id="r7"></a>7 | Google Cloud, "Subnets", opened December 30, 2026 [link](https://cloud.google.com/vpc/docs/subnets) | `read` |
| <a id="r8"></a>8 | RFC 3531, "A Flexible Method for Managing the Assignment of Bits of an IPv6 Address Block", April 2003 [link](https://www.rfc-editor.org/rfc/rfc3531.txt) | `read` |
| <a id="r9"></a>9 | RFC 1918, "Address Allocation for Private Internets", February 1996 [link](https://www.rfc-editor.org/rfc/rfc1918.txt) | `read` |
| <a id="r10"></a>10 | RFC 4193, "Unique Local IPv6 Unicast Addresses", October 2005 [link](https://www.rfc-editor.org/rfc/rfc4193.txt) | `read` |
| <a id="r11"></a>11 | RFC 7421, "Analysis of the 64-bit Boundary in IPv6 Addressing", January 2015 [link](https://www.rfc-editor.org/rfc/rfc7421.txt) | `read` |
| <a id="r12"></a>12 | RFC 6177, "IPv6 Address Assignment to End Sites", March 2011 [link](https://www.rfc-editor.org/rfc/rfc6177.txt) | `read` |
| <a id="r13"></a>13 | RFC 7454, "BGP Operations and Security", section 6.1.3, February 2015 [link](https://www.rfc-editor.org/rfc/rfc7454.txt) | `read` |
| <a id="r14"></a>14 | Linux 6.18, `include/linux/inetdevice.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/inetdevice.h) | `read` |
| <a id="r15"></a>15 | Linux 6.18, `net/ipv4/fib_semantics.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/fib_semantics.c) | `read` |
| <a id="r16"></a>16 | Kubernetes, "kube-controller-manager", opened December 30, 2026 [link](https://kubernetes.io/docs/reference/command-line-tools-reference/kube-controller-manager/) | `read` |
| <a id="r17"></a>17 | Google Cloud, "Configure maximum Pods per node", opened December 30, 2026 [link](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/flexible-pod-cidr) | `read` |
| <a id="r18"></a>18 | Calico 3.33, "Get started with IP address management" [link](https://docs.tigera.io/calico/latest/networking/ipam/get-started-ip-addresses), "Change IP pool block size" [link](https://docs.tigera.io/calico/latest/networking/ipam/change-block-size) | `read` |
| <a id="r19"></a>19 | RFC 1027, "Using ARP to Implement Transparent Subnet Gateways", October 1987 [link](https://www.rfc-editor.org/rfc/rfc1027.txt) | `read` |
| <a id="r20"></a>20 | Moby (Docker) 29.10.2, `daemon/libnetwork/ipamutils/utils.go` [link](https://raw.githubusercontent.com/moby/moby/docker-v29.10.2/daemon/libnetwork/ipamutils/utils.go) | `read` |
| <a id="r21"></a>21 | Nico Schottelius, "How IPv4 stops me from working in the train", ungleich, December 24, 2019 [link](https://www.ungleich.ch/u/blog/how-ipv4-stops-me-from-working-in-the-train/) | `read` |
| <a id="r22"></a>22 | schaerfo, "WiFi Not Working On The Train? Docker Might Be To Blame", DEV Community [link](https://dev.to/schaerfo/wifi-not-working-on-the-train-docker-might-be-to-blame-2k8l) | `read` |
| <a id="r23"></a>23 | Docker, "Networking overview", opened December 30, 2026 [link](https://docs.docker.com/engine/network/) | `read` |
| <a id="r24"></a>24 | Daniel Bovender, "Reconcile Docker With Deutsche Bahn", September 2024 [link](https://www.bovender.de/posts/2024/09/reconcile-docker-with-deutsche-bahn/) | `read` |
| <a id="r25"></a>25 | Dmitri Lerko, "When GKE ran out of IP addresses", February 3, 2020 [link](https://deploy-live.pages.dev/blog/when-gke-ran-out-of-ip-addresses) | `read` |
| <a id="r26"></a>26 | Linux 6.18, `net/ipv4/devinet.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/devinet.c) | `read` |
| <a id="r27"></a>27 | Linux manual, ip-rule(8) [link](https://man7.org/linux/man-pages/man8/ip-rule.8.html) | `read` |
| <a id="r28"></a>28 | Cisco, "Configure IP Access Lists", document 23602, section "Masks", copy in the Wayback Machine [link](https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html) | `read` |
| <a id="r29"></a>29 | Linux manual, ip-route(8) [link](https://man7.org/linux/man-pages/man8/ip-route.8.html) | `read` |
| <a id="r30"></a>30 | Oracle, "The Java Language Specification, Java SE 26", section 15.19 [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-15.html) | `read` |
| <a id="r31"></a>31 | "The Go Programming Language Specification", section "Arithmetic operators", Go 1.26 [link](https://raw.githubusercontent.com/golang/go/go1.26.0/doc/go_spec.html) | `read` |
| <a id="r32"></a>32 | Linux manual, ip-neighbour(8) [link](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html) | `read` |
