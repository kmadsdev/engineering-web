<!-- NW-11.18 | deep | L -->
# BGP & Autonomous Systems
`NW-11.18` [Networking](../../README.md) › Network Foundations › Routing · about 82 minutes

The internet has no center, no map and nobody in charge. It's made of about 80,000 networks that belong to different companies, and they tell each other which addresses they can reach. The language for it is called BGP. After this page you can say why a packet takes a longer way although a shorter one exists, read an announcement byte by byte, follow a change around the world second by second, and explain how a steel company in Pennsylvania came to stand in the way of Cloudflare and Amazon.

**Needs**: [Routing Tables](../routing-tables/README.md), [Subnetting & CIDR](../../ip-addressing/subnetting-cidr/README.md). **Leads to**: [Peering & Transit](../peering-transit/README.md), [Route Hijacks & RPKI](../../edge-networks/route-hijacks-rpki/README.md), [Interior Routing (OSPF)](../interior-routing/README.md), [Unicast, Multicast & Anycast](../../ip-addressing/unicast-multicast-anycast/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Villages Without a Map</a></td><td>How a village finds the way to a harbor that nobody there has ever seen</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Who Pays for the Mules</a></td><td>Why Dunmore takes the longer way, and why Elder keeps a way to itself</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Old Rumors</a></td><td>Why bad news is slower than good news</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Elder Says Too Much</a></td><td>How one wrong sentence pulls in the letters of 38 villages</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">Networks on the Internet</a></td><td>The same villages behind every website</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 22 minutes</td></tr>
    <!-- Networks and Money -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Networks and Money</h3>
    <h8>Who is who</h8></td>
    <td nowrap><code>AS-06</code></td><td><a href="#as-06">Autonomous Systems & Their Numbers</a></td><td>What gets a number, and how many there are</td></tr>
    <tr><td nowrap><code>AS-07</code></td><td><a href="#as-07">Customers, Peers & Providers</a></td><td>The two rules of money that shape nearly every path</td></tr>
    <!-- Announcements -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Announcements</h3>
    <h8>What is said, and to whom</h8></td>
    <td nowrap><code>AN-08</code></td><td><a href="#an-08">Path Vector: A Rumor Instead of a Map</a></td><td>Why names in the message replace a map</td></tr>
    <tr><td nowrap><code>AN-09</code></td><td><a href="#an-09">Import & Export Policy</a></td><td>The filters on both sides of the decision</td></tr>
    <!-- Choosing a Way -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Choosing a Way</h3>
    <h8>Several offers, one winner</h8></td>
    <td nowrap><code>CH-10</code></td><td><a href="#ch-10">Order of Decisions</a></td><td>Which question a router asks first, and which one last</td></tr>
    <tr><td nowrap><code>CH-11</code></td><td><a href="#ch-11">Local Preference: The Way Out</a></td><td>The one number with which a network decides for itself</td></tr>
    <tr><td nowrap><code>CH-12</code></td><td><a href="#ch-12">Ways to Ask for the Way In</a></td><td>Five tools against a decision that others make</td></tr>
    <!-- One Network, Many Routers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>One Network, Many Routers</h3>
    <h8>Inside the village</h8></td>
    <td nowrap><code>ON-13</code></td><td><a href="#on-13">Internal & External Sessions</a></td><td>Why the routers of one company also need BGP, and what they may not repeat</td></tr>
    <tr><td nowrap><code>ON-14</code></td><td><a href="#on-14">Taking Part: Numbers, Addresses & Costs</a></td><td>What a company needs before it can say "that's us"</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 35 minutes</td></tr>
    <!-- Messages and Bytes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Messages and Bytes</h3>
    <h8>What goes over the line</h8></td>
    <td nowrap><code>MS-15</code></td><td><a href="#ms-15">Four Messages & the Session</a></td><td>How two routers meet, and what "Active" really means</td></tr>
    <tr><td nowrap><code>MS-16</code></td><td><a href="#ms-16">UPDATE, Byte by Byte</a></td><td>"Corrie, Brook, Arden" in 58 bytes</td></tr>
    <tr><td nowrap><code>MS-17</code></td><td><a href="#ms-17">Unknown & Broken Attributes</a></td><td>How one odd announcement can end sessions on another continent</td></tr>
    <!-- Time -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Time</h3>
    <h8>When silence means something</h8></td>
    <td nowrap><code>TI-18</code></td><td><a href="#ti-18">Hold Time, BFD & a Dead Neighbor</a></td><td>How long a router goes on sending packets to a neighbor that's gone</td></tr>
    <tr><td nowrap><code>TI-19</code></td><td><a href="#ti-19">An Announcement & Its Withdrawal in Slow Motion</a></td><td>Why the truth reaches Elder after 30 seconds and the rumor after one</td></tr>
    <tr><td nowrap><code>TI-20</code></td><td><a href="#ti-20">Convergence, Measured</a></td><td>Good news reaches half in 2 seconds, bad news takes more than 3 minutes</td></tr>
    <tr><td nowrap><code>TI-21</code></td><td><a href="#ti-21">Churn & Flap Damping</a></td><td>A cure against noisy neighbors that punished the innocent</td></tr>
    <!-- Inside a Network -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Inside a Network</h3>
    <h8>From the path to the cable</h8></td>
    <td nowrap><code>IN-22</code></td><td><a href="#in-22">Next Hop & the Nearest Door</a></td><td>Why a route can be known, valid and still unusable</td></tr>
    <tr><td nowrap><code>IN-23</code></td><td><a href="#in-23">BGP Inside a Data Center</a></td><td>Why a hall full of switches uses the language of the internet</td></tr>
    <!-- Wrong Sentences -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Wrong Sentences</h3>
    <h8>A true way, told to the wrong one</h8></td>
    <td nowrap><code>SE-24</code></td><td><a href="#se-24">Route Leaks</a></td><td>How a small customer becomes the bridge between two giants</td></tr>
    <tr><td nowrap><code>SE-25</code></td><td><a href="#se-25">Hijacks & Origin Checks</a></td><td>Where a liar has to sit, and how many have to check</td></tr>
    <tr><td nowrap><code>SE-26</code></td><td><a href="#se-26">Looking Glasses: What Others See</a></td><td>How to ask a router in Tokyo for the way to your prefix</td></tr>
    <tr><td nowrap><code>SE-27</code></td><td><a href="#se-27">The Session Stands & Nothing Comes Back</a></td><td>A fault that takes hours, because every light is green</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three days on which one network misled the others</h8></td>
    <td nowrap><code>RC-28</code></td><td><a href="#rc-28">AS7007, April 25, 1997</a></td><td>How one router claimed a large part of the internet, and why pulling the plug didn't help</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">YouTube & Pakistan Telecom, February 24, 2008</a></td><td>A block for one country that took a site from the world for two hours</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">The Leak Through a Steel Company, June 24, 2019</a></td><td>How routes that were made for one network's own use went around the world</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From a sentence to forty networks</h8></td>
    <td nowrap><code>BY-31</code></td><td><a href="#by-31">A Rumor With Names</a></td><td>The smallest thing that finds a way without a map</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Money</a></td><td>Preference, export rule and withdrawal in one class</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">The Real Bytes</a></td><td>A reader for UPDATE that refuses what's broken</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">A Clock</a></td><td>Way, work and the pause, and with them the old rumors</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Forty Villages & One Liar</a></td><td>Who believes Elder, with and without the register</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Exercises</a></td><td>Five questions, from reading to building</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-37</code></td><td><a href="#rf-37">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Commands & Attributes</a></td><td>What to type, and the numbers behind the names</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Forty villages in the mountains, and no map. No computer needed.

<a id="id-01"></a>
## `ID-01` Villages Without a Map
<!-- The Idea | A scene | How a village finds the way to a harbor that nobody there has ever seen -->
Forty villages lie in the mountains. Nobody has ever drawn a map. Each village knows only its neighbors, the ones at the end of its own roads. Still, letters arrive everywhere. They ride on mules, from one village to the next.

![Five mules with high loads on their backs walk along a gravel road in front of green mountains](./figures/mule-train.jpg)
*Figure 1: Mules carry goods along a mountain road. Look at the road: from here you see as far as the next bend, and that's all a mule driver needs. Photo: Allen Drebert, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Mule_Train.jpg). Scaled down.*

How does a letter find the harbor of Salt Bay, when most villages have never heard of it? It starts with a sentence. Baltasar lives in Arden, and Salt Bay belongs to Arden. So he tells his neighbors, the people of Brook and of Fenn: "Salt Bay? That's us."

Brook passes it on, and puts its own name in front: "We bring letters to Salt Bay. Brook, then Arden." Corrie hears it and tells its neighbors: "Corrie, Brook, Arden."

![A map of six villages. Arden is at the bottom right, with Salt Bay. Beside each village stands what it says: Arden says Arden, Brook says Brook, Arden, Corrie says Corrie, Brook, Arden, and Fenn says Fenn, Arden](./figures/rumor.svg)
*Figure 2: It's a rumor with names in it. Each village repeats what a neighbor said, and puts its own name in front.*

Nobody has seen the whole way, and nobody needs to. Corrie only has to know: letters for Salt Bay go to Brook.

The names have a second use. Suppose Dunmore tells its way back to Corrie one day: "Salt Bay? Sure. Dunmore, **Corrie**, Brook, Arden." Corrie finds its own name in it. If it followed this way, the letter would come back to Corrie. So the rule is simple: **if you hear your own name, forget it.** No letter goes in circles because of an old story, and still nobody needs a map.

<a id="id-02"></a>
## `ID-02` Who Pays for the Mules
<!-- The Idea |  | Why Dunmore takes the longer way, and why Elder keeps a way to itself -->
Dunmore lies high up in the mountains and hears two ways to Salt Bay:

- from Fenn: "Fenn, Arden". Two names.
- from Corrie: "Corrie, Brook, Arden". Three names.

Dunmore takes the longer one. It's about money. Between most villages one pays the other for each letter that goes over their road, in either direction. Corrie pays Dunmore. Dunmore pays Fenn. So every letter that Dunmore sends down to Corrie brings in a coin, and every letter up to Fenn costs one.

![Three pictures. Dunmore hears Fenn, Arden from Fenn, whom it has to pay. Then it hears Corrie, Brook, Arden from Corrie, who pays Dunmore. Then it gives the letter to the mule for Corrie, although this way has one name more](./figures/choice.svg)
*Figure 3: Dunmore doesn't ask first which way is shorter. It asks which way pays.*

Everybody in the mountains has the same order: first a way over a village that **pays me**. Then one over a village with which I **share**, where nobody pays. And only when nothing else is left, one over a village that **I have to pay**. Only between two ways of the same kind does the number of names count.

Money also decides **who hears what**. Take the small village of Elder. It pays two larger ones, Dunmore and Fenn. So it could say to Dunmore: "Letters for Fenn? Give them to us, we have a road there." But then Dunmore's letters would run through Elder, and Elder would pay twice for letters of other people. So it says nothing. **A way over somebody who doesn't pay me is only told to those who pay me.**

![Two pictures. Elder stands between Dunmore and Fenn and pays both, so it says nothing about its road. Beside it, Corrie tells its way to Salt Bay to everybody, because Brook, over whom it leads, pays Corrie](./figures/quiet.svg)
*Figure 4: Nobody carries letters for free between two villages that both want money for them.*

<a id="id-03"></a>
## `ID-03` Old Rumors
<!-- The Idea |  | Why bad news is slower than good news -->
Good news travels in a day. Bad news is different. One morning the harbor closes. Baltasar sends word to Brook and Fenn: "No letters for Salt Bay over us any more." Brook has no other way and says the same to Corrie. But Fenn remembers something. Dunmore had told them: "Dunmore, Corrie, Brook, Arden." Isn't that a way? It was one. It ends in Arden too. But Baltasar only said that it isn't possible **over the road to Fenn**. Perhaps just that road is blocked. So Fenn takes the old story, and sends a runner to Elder with it.

A few hours later the truth has reached Dunmore, and Dunmore tells Fenn. Now Fenn knows that there's no way. But there's a custom: to save the runners' legs, nobody sends one to the same neighbor twice in a week. The runner for Elder has just been there.

![Three pictures. Baltasar tells Fenn that the way is closed, but Fenn remembers an old way through Dunmore. Then a runner brings this old way to Elder, and Elder believes it. Then Fenn knows the truth the same evening, but the runner to Elder goes only once a week](./figures/ghost.svg)
*Figure 5: The old way sounds perfectly fine. It has all its names, and it's dead.*

For a week Elder sends its letters for Salt Bay up to Fenn, and not one of them arrives. Then the runner comes: "No way." An old story dies in the end, because everybody who told it takes it back.

Could it be faster? Yes, if Fenn sent its runner whenever there's news. Then Elder would know the same evening. The price: a road that opens and closes ten times a day would keep the runners of all forty villages busy.

![Two pictures. Fenn sends the runner again on the same evening, and Elder knows the truth. Then a road that opens and closes all day keeps the runners of every village on their feet](./figures/ghost-cure.svg)
*Figure 6: Without the pause the truth arrives sooner. Every wobble of every road does too.*

<a id="id-04"></a>
## `ID-04` Elder Says Too Much
<!-- The Idea |  | How one wrong sentence pulls in the letters of 38 villages -->
One day somebody in Elder makes a mistake while writing the notice board. Now it says: "Salt Bay, **harbor street**? That's us."

Elder's neighbors hear it. They know a way to Salt Bay, but nobody has ever said anything about the harbor street. It's more exact. A more exact name must come from somebody who knows the place, so it always wins, however long the way is. They pass it on.

![Three pictures. The notice board in Elder says that harbor street belongs to Elder. Then a letter for harbor street in Dunmore fits both names, and the more exact one wins. Then a mountain of letters lies in Elder, in front of one mule](./figures/elder.svg)
*Figure 7: Nobody lied on purpose, and everybody followed the rule. The rule trusts whoever is more exact.*

By evening the letters of 38 villages for the harbor street are on their way to Elder. Elder has one mule. The letters lie in the yard, and in Salt Bay people wonder why it's so quiet. Baltasar did nothing wrong, and he can't stop it alone.

What helps? In the district town there's a land register. It says who owns which street. If Elder's neighbors look into it **before** they repeat something, the sentence never leaves Elder. It isn't enough if a single village far away is careful. It keeps the right way in its head, hands its letter to the next village as always, and there they believe Elder.

![Two pictures. Dunmore looks into the land register, where harbor street belongs to Arden, and doesn't repeat what Elder said. Then a careful village far away gives its letter to a neighbor who doesn't check, and the letter still goes to Elder](./figures/elder-cure.svg)
*Figure 8: Checking helps most next to the mistake. Far away from it, a careful village depends on everybody in between.*

<a id="id-05"></a>
## `ID-05` Networks on the Internet
<!-- The Idea |  | The same villages behind every website -->
The internet is this mountain range. A village is a **network** under one management: an internet provider, a university, a bank, a cloud company. Each has a number, so that no two have the same name. There are about 80,000 of them. A letter is a packet of data. Salt Bay is a block of addresses, for example 256 of them, behind which a company's servers stand.

And the sentence is the same. The company's network says to its providers: "These addresses? That's us." They pass it on with their number in front, and a second or two later large parts of the world know it. The machines that talk to each other are the **routers** at the borders of the networks.

![The same six villages as networks with their numbers. Arden is the company with number 64500 and its addresses. Brook and Fenn are its two providers. Arrows show who pays whom](./figures/networks.svg)
*Figure 9: The same six, with numbers instead of names. An arrow leads from the one who pays to the one who is paid.*

| Word | In the mountains | In plain words |
|---|---|---|
| Autonomous system (AS) | a village | a network with one management and its own number |
| Prefix | Salt Bay, or its harbor street | a block of addresses. The longer the prefix, the more exact |
| Announcement | "Salt Bay? That's us." | a message: I can bring packets to these addresses |
| AS path | "Corrie, Brook, Arden" | the numbers of the networks on the way |
| Withdrawal | "No letters over us any more" | the message that takes an announcement back |
| Provider, customer, peer | who is paid, who pays, who shares | the three kinds of neighbors |
| Leak | Elder tells Dunmore about the road to Fenn | a true way, told to somebody who shouldn't get it |
| Hijack | Elder claims the harbor street | a claim to addresses that belong to others, by mistake or on purpose |
| BGP | the custom of repeating with names | the language in which the networks tell each other all this |

**Where the picture stops being true.** Villages lie in one place. A large network has routers in a hundred cities and meets the same neighbor in many of them. Networks don't pay per letter, but usually for the size of the line or for what flows through it at busy times. The pause of a week is half a minute or less. And the mountains have one register that everybody could look into. The internet's register is only a few years old in wide use, not every address is in it, and not every network looks.

**Where you've met it.** Every page that you open and every call you make crosses networks that found each other in this way, one after the other. When a large company vanishes for hours although its servers are running, a wrong or missing sentence of this kind is one of the possible reasons ([three wrong ones](#rc-28), [a missing one](#se-27)).

**In one breath.** The internet has no map: each network tells its neighbors which addresses it can reach, and puts its own number in front. Each picks the way that's best for its own wallet, and passes on only what it wants to carry. That holds 80,000 strangers together, and it means that one wrong sentence can lead traffic from everywhere to the wrong place.

What does such a sentence look like, and who decides what a router believes? That's Level 2.

# Level 2: How it works
Arden becomes a company. It has 256 addresses, two providers and one router at its border, and it wants to be reachable even when one of the two fails.

The words of this level:

- **Bit** and **prefix**: an address has 32 bits, zeros and ones. Eight bits are a **byte**. 203.0.113.0/24 means "all addresses whose first 24 bits are those of 203.0.113.0", and that's 256. A larger number after the slash is a more exact name ([Subnetting & CIDR](../../ip-addressing/subnetting-cidr/README.md)).
- **Longest match**: of all prefixes that fit an address, a router takes the longest, whatever else speaks for the others ([Routing Tables](../routing-tables/README.md#rt-05)). BGP works on each prefix separately. It never compares a /24 with a /25.
- **Forwarding table**: the list in a router that says for each prefix which cable leads on. Every packet is compared with it.
- **Default route**: the line in it for everything that no other line fits. A **blackhole** route is a line that throws packets away.
- **Route**: a prefix with everything that was said about it, above all the AS path.
- **TCP connection**: a line between two programs on which nothing gets lost and the order is kept ([Three-Way Handshake](../../tcp/three-way-handshake/README.md)). BGP runs over one. The number that tells the receiving machine which program is meant, the **port**, is 179.
- **Session**: such a connection between two routers that speak BGP. The other side is called the **neighbor**, whether it's in another network or the same one.
- **Origin**: the network at the end of the path, to which the prefix belongs. Here 64500.
- **Registry**: one of five organizations that give out numbers and addresses, each for a part of the world, such as APNIC for Asia and the Pacific. **RFC**: a numbered document of internet standards.
- **Policy**: the rules of a network about what it accepts, prefers and passes on.

![The company's network 64500 with router A at its border and three more routers inside. Two sessions lead outside, to provider 64501 and to provider 64505. Inside, the routers have sessions among each other. The table of router A holds offers from both providers](./figures/parts.svg)
*Figure 10: Router A speaks BGP with both providers. The sessions to the outside carry the news of the world, and the ones inside spread it among the company's own routers.*

This is how the company's addresses become known:

1. A person configures router A: our number is 64500, our prefix is 203.0.113.0/24, our neighbors are 64501 and 64505.
2. Router A opens a TCP connection to each neighbor. Both sides introduce themselves with their numbers.
3. Router A announces 203.0.113.0/24 with the path `64500`.
4. The provider's router checks the announcement against its rules for this customer, and stores it.
5. If it has several offers for this prefix, it picks one: first by who pays, then by the number of names ([Order of Decisions](#ch-10)). That one goes into its forwarding table.
6. It tells the neighbors that should know. To them the path is now `64501 64500`.
7. The same happens at each further network, until nobody hears anything new.
8. In the other direction, both providers tell router A about all prefixes of the internet: more than a million offers from each.

After that there's silence. A session only carries changes, and a sign of life every now and then.

## Reference network
| Parameter | Value | Origin |
|---|---|---|
| The company, Arden | AS 64500 with 203.0.113.0/24, Salt Bay | set |
| Harbor street | 203.0.113.128/25, half of it | set |
| Router A | Frankfurt, 192.0.2.2 on the line to Brook and 192.0.2.6 on the line to Fenn | set |
| Brook | AS 64501, paid by Arden, 192.0.2.1 | set |
| Corrie | AS 64502, paid by Brook, shares with Elder | set |
| Dunmore | AS 64503 with a router in Tokyo, paid by Corrie and Elder, pays Fenn | set |
| Elder | AS 64504, a small company, pays Dunmore and Fenn | set |
| Fenn | AS 64505, paid by Arden, Dunmore and Elder, 192.0.2.5 | set |
| Preference: a number that a network gives each offer, and the largest wins | customer 200, peer 100, provider 80 | set |
| Pause between two messages about one prefix to the same neighbor | 30 s, the proposal of the standard [[1]](#r1) | set |
| Networks in the internet's table | 80,135 on December 30, 2026 [[2]](#r2) | measured by APNIC |
| Prefixes in it | 1,091,315 (IPv4) on the same day [[2]](#r2) | measured by APNIC |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The numbers 64496 to 64511 and the addresses are reserved for examples [[3]](#r3), so nobody can copy a real network by accident.

<a id="as-06"></a>
## `AS-06` Autonomous Systems & Their Numbers
<!-- Networks and Money | Who is who | What gets a number, and how many there are -->
A village gets a name when it has neighbors to choose from. An **autonomous system** is a set of prefixes under one management with one policy toward the outside. How many buildings, routers or countries it covers doesn't matter. A large company can have several numbers, and thousands of small companies have none: they use addresses of their provider and appear in the provider's number.

You need a number of your own if you want to be connected to two or more networks **with your own addresses**. With one provider, a [default route](../routing-tables/README.md#rt-07) does the job.

| Numbers | For |
|---|---|
| 1 to 64495, 65552 to 4199999999 | the public ones, given out by five regional registries. Some are held back |
| 64496 to 64511, 65536 to 65551 | examples in documents [[3]](#r3) |
| 64512 to 65534, 4200000000 to 4294967294 | private: free inside one network, not to be seen on the internet [[4]](#r4) |
| 23456 | a stand-in for larger numbers in messages to very old routers [[5]](#r5) |

The numbers had 16 bits at first, enough for 65,536. Since 2007 they have 32. Of the 80,135 networks in the table of December 30, 2026, more than half, 42,727, have a number that wouldn't have fit before. [[2]](#r2)

![A curve from 1997 to the end of 2026. The number of networks grows from about 1,900 to 80,281. It rises by about 2,900 to 3,800 a year between 2008 and 2021, and by 1,100 to 2,400 a year after that](./figures/as-count.svg)
*Figure 11: The number of networks in the internet's table, at the start of each year and on December 31, 2026. It crossed 80,000 in November 2026. Counted by Geoff Huston from one router's view, so the last value, 80,281, differs a little from APNIC's 80,135. Source: [[6]](#r6), values in as-count.txt.*

What do they do? On the same day 68,786 of the 80,135 only announced prefixes of their own. The other 11,349 also stood in the middle of paths and carried traffic for others. And 28,133 announced one single prefix. Most villages are the end of a road. Seen route by route, a path has 4.7 names on average. [[2]](#r2) That says little about your own traffic: much of it goes to a few large companies that are only two or three names away.

Sources: [[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)

<a id="as-07"></a>
## `AS-07` Customers, Peers & Providers
<!-- Networks and Money |  | The two rules of money that shape nearly every path -->
Two networks that lay a cable between them first settle who pays. Two answers are common:

- **Customer and provider**: the customer pays. For that the provider brings it to the whole internet, and tells the whole internet about it. This is called **transit**.
- **Peers**: nobody pays. Each brings the other only to its own addresses and those of its own customers. That's worth it when much traffic flows between them, and much of it does at an **internet exchange**, a building where hundreds of networks meet on one switch.

Two rules follow from it. The first standard doesn't know them, but most networks follow them, because they follow the money. Since 2022 two routers can agree on the second one ([Route Leaks](#se-24)):

| A route that I learned from | I prefer it | I pass it on to customers | to peers | to providers |
|---|---|---|---|---|
| a customer | most | yes | yes | yes |
| a peer | second | yes | no | no |
| a provider | least | yes | no | no |

![The six networks with arrows from the payer to the paid. The path from Arden over Brook and Corrie to Dunmore only climbs. Below it stands the rule: a path climbs over providers, crosses at most one line between peers, and then only goes down. A path that goes down from Fenn to Elder and up again to Dunmore is a valley and crossed out](./figures/valley.svg)
*Figure 12: Seen from the origin, an announcement climbs from customer to provider, crosses at most one peering, and then only descends to customers. A path with a valley in it means that somebody carries for free.*

Lixin Gao and Jennifer Rexford proved in 2001 that this is more than good business. Two conditions: every network prefers its customers' routes and passes on by this table, and nobody pays itself in a circle (A pays B, B pays C, C pays A). Then after every change all networks come to rest at one way each, although no one knows the rules of the others. [[7]](#r7) With other preferences they may not. Three networks that each prefer the way over the next one can change their minds forever.

Run step 2 of [Build your own](#by-32) to see it: Dunmore takes three names over Corrie instead of two over Fenn. And Elder, which shares with Corrie, takes that way too, because the shorter one over Fenn costs money.

Sources: [[7]](#r7)[[8]](#r8)

<a id="an-08"></a>
## `AN-08` Path Vector: A Rumor Instead of a Map
<!-- Announcements | What is said, and to whom | Why names in the message replace a map -->
There are three ways to find paths in a network, and BGP takes the third:

| Kind | Each router knows | It fails between companies because |
|---|---|---|
| Link state, as in [OSPF](../interior-routing/README.md), a common protocol inside companies | the whole map, with a cost for each cable | nobody would publish its map and its prices, and all must compute with the same costs |
| Distance vector | "7 steps, over that neighbor" | a bare number doesn't show whether I'm part of the way. When a line breaks, two routers each believe the other still has a way: 8 steps, 9, 10 ... |
| **Path vector**, BGP | the names of all networks on the way, per prefix | |

The list of names does three jobs. It stops loops: whoever finds their own number in it throws the route away. It's a rough length. And it lets a network judge: "never over that one" is a rule that only works with names.

What it doesn't say matters as much. The path counts networks, not routers, kilometers or milliseconds. One name can stand for a building or for a trip around the world. And it's hearsay. The path says what each network told the next one. Nothing in the message proves it, and packets may in fact take another way, because each router on it decides again.

A network that takes a prefix from a customer adds its number once, and only when it passes the route to **another** network. Inside, the path stays as it is.

Sources: [[1]](#r1)

<a id="an-09"></a>
## `AN-09` Import & Export Policy
<!-- Announcements |  | The filters on both sides of the decision -->
Elder's mistake got so far because nobody had a rule against it. In a router the rules stand in two places: at the door in, and at the door out.

```mermaid
flowchart LR
    N1["from Brook:<br/>all it told me"] --> I1["import rules:<br/>drop, mark, prefer"]
    N2["from Fenn:<br/>all it told me"] --> I2["import rules:<br/>drop, mark, prefer"]
    I1 --> D["order of decisions:<br/>one best per prefix"]
    I2 --> D
    D --> T["forwarding table"]
    D --> E1["export rules<br/>for Brook"] --> O1["to Brook"]
    D --> E2["export rules<br/>for Fenn"] --> O2["to Fenn"]
```
*Figure 13: Only the best route per prefix is passed on, and only through the export rules of that neighbor.*

This is a start for router A in the language of FRRouting, a free program that turns a Linux computer into a router. First come two lists of prefixes, `OURS` and `WORLD`, then two rules that use them, then the neighbors with their rules for `in` and `out`:

```
ip route 203.0.113.0/24 blackhole
ip prefix-list OURS seq 5 permit 203.0.113.0/24
ip prefix-list WORLD seq 5 deny 203.0.113.0/24 le 32
ip prefix-list WORLD seq 10 permit 0.0.0.0/0 ge 8 le 24
route-map FROM-BROOK permit 10
 match ip address prefix-list WORLD
 set local-preference 80
route-map FROM-FENN permit 10
 match ip address prefix-list WORLD
 set local-preference 90
router bgp 64500
 bgp router-id 203.0.113.244
 neighbor 192.0.2.1 remote-as 64501
 neighbor 192.0.2.5 remote-as 64505
 address-family ipv4 unicast
  network 203.0.113.0/24
  neighbor 192.0.2.1 route-map FROM-BROOK in
  neighbor 192.0.2.1 prefix-list OURS out
  neighbor 192.0.2.5 route-map FROM-FENN in
  neighbor 192.0.2.5 prefix-list OURS out
```

It was compared with the manual, but not run for this page. Line by line:

- **A `prefix-list`** is a list with `permit` (let through) and `deny` (refuse), read from the top. What no line names is refused. **A `route-map`** uses such a list, and changes something on what comes through, here the preference.
- **`OURS out` is the most important line.** If it's missing, FRRouting since version 7.4 tells Brook nothing at all, not even your own prefix, and `show bgp summary` says `(Policy)`. The danger is the quick repair: a rule that permits everything. Then Fenn's million routes go on to Brook, and the company is in the place of the steel company of [2019](#rc-30).
- **`WORLD in`** refuses the company's own prefix from outside, and everything longer than /24. `ge 8 le 24` means "between 8 and 24 bits", so a default route is refused too. If your provider sends only a default route, this list drops it.
- **`network`** announces the prefix only if the router has a route for exactly this block itself: `bgp network import-check`, on by default. [[9]](#r9)[[10]](#r10) The company's cables use smaller pieces of it, so the first line adds the whole block as a [blackhole](../routing-tables/README.md#en-10). Every piece in use needs a longer route of its own, or its packets fall into the hole.
- **What isn't set**: a check of the origin ([Hijacks](#se-25)), a list of address blocks that never belong on the internet, a limit on the number of prefixes, protection of the session, and everything about IPv6.

And if somebody forgets the rules? In the old standard the router then accepted and passed on everything. RFC 8212 turned that around in 2017: without a rule, nothing goes in or out of an external session. [[11]](#r11) FRRouting does so since version 7.4, except in its profile for data centers. [[10]](#r10) For other systems, look it up before you rely on it.

Sources: [[1]](#r1)[[9]](#r9)[[10]](#r10)[[11]](#r11)

<a id="ch-10"></a>
## `CH-10` Order of Decisions
<!-- Choosing a Way | Several offers, one winner | Which question a router asks first, and which one last -->
Dunmore has several offers for Salt Bay. A router compares them question by question. Only offers whose [next hop](#in-22) it can reach take part. The first question with a clear answer ends the matter, and all later ones don't count, however large the difference is there. This is the order in Cisco's manual: [[12]](#r12)

| Step | The better one has | What it means |
|---:|---|---|
| 1 | the highest weight | a number that an operator sets for this one router. The standard doesn't have it, and Juniper's order doesn't either |
| 2 | the highest **local preference** | what our company wants. 100 if nobody says anything |
| 3 | its origin on this router | it's ours |
| 4 | the shortest **AS path** | the number of names |
| 5 | the lowest origin code | IGP before EGP before incomplete. Nearly always equal |
| 6 | the lowest **MED**, a number that a neighbor sends along | which of its cables the neighbor would like. Only between offers of the same neighbor |
| 7 | come from outside, not from a router of ours | get rid of it here |
| 8 | the shortest way inside to the exit | the nearest door |
| 9 | | here the router checks whether it may use several at once |
| 10 | been there longest, if both came from outside | don't change without a reason |
| 11 to 13 | the lowest router ID, the fewest [reflectors](#on-13) on the way, the lowest neighbor address | anything, as long as it's clear |

**Other makers.** FRRouting asks in the same order. [[9]](#r9) The standard has neither the weight nor the age: it goes from the distance inside straight to the router ID. [[1]](#r1) Juniper leaves out the weight, and compares origin and MED as here. [[45]](#r45) Up to the path length all of them agree: first what the operator wants, then the number of names.

An example at Dunmore with four offers: one from Fenn, two from Corrie over two cables, and a third from Corrie that came in at another router of Dunmore. These are the offers, and `decide.py` works it out. Nobody has set a weight, and no offer is Dunmore's own, so it begins with step 2:

| Offer | Preference | Names in the path | MED | Came in |
|---|---:|---:|---:|---|
| Fenn 1 | 80 | 2 | 10 | from outside, here |
| Corrie 1 | 200 | 3 | 50 | from outside, here |
| Corrie 2 | 200 | 3 | 20 | from outside, here |
| Corrie 3 | 200 | 3 | 20 | at another router of Dunmore |

```text
$ python3 decide.py
highest local preference  leaves Corrie 1, Corrie 2, Corrie 3
shortest AS path          leaves Corrie 1, Corrie 2, Corrie 3
lowest origin             leaves Corrie 1, Corrie 2, Corrie 3
lowest MED                leaves Corrie 2, Corrie 3
external before internal  leaves Corrie 2
```

![A funnel in five steps. Four offers go in. Local preference removes the one from Fenn. Path length and origin change nothing. MED removes Corrie 1. External before internal removes Corrie 3. Corrie 2 is left](./figures/funnel.svg)
*Figure 14: Fenn's offer has the shortest path of all, but it's out before anybody counts. Computed by decide.py.*

Leave out the question about money (`python3 decide.py nomoney`), and Fenn 1 wins at once, by its length. The program is in [`decide.py`](./build/decide.py). It refuses to compare the MED of different neighbors, where a real router compares within each neighbor's group.

Sources: [[1]](#r1)[[9]](#r9)[[12]](#r12)[[45]](#r45)

<a id="ch-11"></a>
## `CH-11` Local Preference: The Way Out
<!-- Choosing a Way |  | The one number with which a network decides for itself -->
Which mule leaves the village is the village's own decision. **Local preference** is a number that a router writes on a route when it comes in. All routers of the network see it, no other network does, and the largest wins.

Most networks use a few steps: 200 for customers, 100 for peers, 80 for providers. The company in our example has only providers. It gives Fenn 90 and Brook 80, and with that **all** its traffic leaves over Fenn, for every prefix that both offer. When the session to Fenn ends, its routes disappear, and those of Brook with 80 are the best that's left. That's the whole switchover.

If both lines should be used, set the preference by prefix or by path: 90 for the networks that Fenn reaches directly, 70 for the rest. You can measure what helps, because outgoing traffic is yours.

**The accident**: a preference beats the length completely. Whoever sets 200 for one neighbor "for a test" pulls everything there, including the paths with nine names.

Sources: [[1]](#r1)[[12]](#r12)

<a id="ch-12"></a>
## `CH-12` Ways to Ask for the Way In
<!-- Choosing a Way |  | Five tools against a decision that others make -->
Outgoing traffic you decide. Incoming traffic is decided by everybody else, each for their own wallet. You can only ask, and these are the ways, the strongest first:

| Tool | What you do | Works when | Loses when |
|---|---|---|---|
| Stop announcing | tell only Fenn | always, if Fenn's way reaches everybody | Fenn fails too: then nobody finds you |
| More exact prefix | announce two halves to Fenn, the whole to both | the halves are /24 or shorter. Then longest match forces everybody | yours is a /24, as here. And everybody on earth has to store two more lines |
| Community | send Brook a note: "don't pass this on to Corrie" | Brook offers it, in its own list | the note only binds Brook, not the networks behind it |
| Prepending | say your name several times: `64500 64500 64500` | others compare lengths at all | a preference decides before it |
| MED | tell one neighbor which of **two cables to it** you'd like | you have two lines to the same neighbor, and it listens | the lines go to different neighbors |

Prepending is the best known and the most overrated. The fifth exercise tries it in our network:

```text
$ python3 answer5.py
toward Brook, 8 times: nobody moves
toward Fenn, 5 times: Fenn now goes by Dunmore
```

Arden can write its name eight times toward Brook, and not one village changes its way. Dunmore and Corrie prefer their customers before they count anything. Toward Fenn it works from five on, because Fenn hears two offers that both come from customers, and only then does the length decide.

**A note for "low preference" can fail too.** Brook would use Arden's cable only if nothing else is left. But Brook hears nothing else: Corrie prefers its customer Brook, and so never offers it a way over Dunmore. Everything stays as it was. If Brook hears the noted route **after** Corrie's other way has reached it, the same note works. Two states, both at rest, and the order of events decides: RFC 4264 calls that a wedgie. [[46]](#r46)

A **community** is a number attached to a route, written as `64501:80`. The first half is usually the network that gives it a meaning, and the second half is the meaning. A few are fixed for all: `NO_EXPORT` says "don't pass this on to another network" [[13]](#r13), and `65535:666` asks to throw all packets for this address away, against an attack that would otherwise fill the line [[14]](#r14). Networks with 32-bit numbers use the larger form with three parts of 4 bytes each [[15]](#r15).

Sources: [[13]](#r13)[[14]](#r14)[[15]](#r15)[[46]](#r46)

<a id="on-13"></a>
## `ON-13` Internal & External Sessions
<!-- One Network, Many Routers | Inside the village | Why the routers of one company also need BGP, and what they may not repeat -->
Dunmore has more than one gate. What the guard at the east gate hears has to reach the one in the west. That's why routers of the same network speak BGP with each other too. It's the same language with other customs:

| | External (eBGP) | Internal (iBGP) |
|---|---|---|
| Between | two networks | routers with the same number |
| Own number added to the path | yes | no |
| Next hop | set to the sending router | stays as it is |
| Local preference | not sent | sent |
| Repeated to | everybody that the rules allow | **never** to another internal neighbor |
| If two protocols know a way to the same prefix, FRRouting compares this number | 20 | 200. The smaller number wins, and OSPF has 110 ([why](../routing-tables/README.md#en-09)) |

The fifth line has a reason. Inside, no number is added, so the path can't show a loop. BGP solves it with a ban: what I heard from an internal neighbor I don't tell another one. [[1]](#r1) So each router has to hear everything first hand, from the one at the border. That takes a session between each pair:

n × (n − 1) ÷ 2, for 100 routers: 100 × 99 ÷ 2 = 4,950 sessions

![On the left six routers with a line between every pair, fifteen in all. On the right two route reflectors in the middle, and each of the other four has a line to both, nine in all](./figures/reflector.svg)
*Figure 15: Everybody with everybody, or everybody with two. For 6 routers that's 15 sessions against 9. For 100 it's 4,950 against 197.*

The way out is a **route reflector**: a router that is allowed to repeat. The others are its clients and only talk to it. With two of them, so that one may fail, 100 routers need 98 × 2 + 1 = 197 sessions. Two extra marks on each reflected route, the originator and a list of the reflectors it passed, take over the job of the path and stop loops. [[16]](#r16)

It costs knowledge. The reflector passes on **its** best route, seen from where it stands. A client in Tokyo may be told the exit in Frankfurt, because that's the nearest one to the reflector. The common answers are reflectors in each region, or sending several routes per prefix.

BGP doesn't replace the protocol inside. How to reach the other gate, a cable or a router, is told by [OSPF](../interior-routing/README.md) or a relative. BGP carries the million prefixes of the world on top.

Sources: [[1]](#r1)[[16]](#r16)

<a id="on-14"></a>
## `ON-14` Taking Part: Numbers, Addresses & Costs
<!-- One Network, Many Routers |  | What a company needs before it can say "that's us" -->
What does Arden need to be a village of its own?

| You need | From whom | Good to know |
|---|---|---|
| An AS number | the registry of your region: ARIN, RIPE NCC, APNIC, LACNIC, AFRINIC | since December 2026 RIPE NCC gives holders of their own addresses the first number without asking why. Everybody else needs two providers and a policy of their own [[17]](#r17) |
| A prefix of /24 or shorter | the registry, or bought from somebody. In North America ARIN has a waiting list | longer ones are generally neither announced nor accepted. For IPv6 it's /48 [[18]](#r18) |
| Two providers that speak BGP with you | contracts | "internet access" for an office usually doesn't include it |
| A router | | it can store the whole table, or take a default route plus what the providers call their own |
| Entries in the registers | the registry: who may announce this prefix (**ROA**) | without it an [origin check](#se-25) says "not found", for you and for Elder alike |

ARIN's fee for the smallest class, up to a /24 and three numbers, is $275 a year. [[19]](#r19) That isn't the expensive part. The two lines, the router and somebody who gets up at night are.

**When not to do it.** With one provider you gain nothing. If your service runs in a cloud or behind a [content delivery network](../../proxies-cdns/content-delivery-networks/README.md), that company does it for you with thousands of sessions. A mistake in BGP is one that others can see, and it can take down strangers. That's a job, not a setting.

Sources: [[17]](#r17)[[18]](#r18)[[19]](#r19)

Now it's clear who says what to whom, and why. What do the bytes look like, how long does a change take around the world, and what happens when somebody says the wrong thing? That's Level 3.

# Level 3: Under the hood
The same six networks, now with a clock and with every byte. Then the real internet, measured.

| Parameter | Value | Origin |
|---|---|---|
| Smallest and largest message | 19 and 4,096 bytes. 65,535 if both sides agree | standard [[1]](#r1)[[20]](#r20) |
| Hold time, proposed by the standard | 90 s, a sign of life every 30 s | standard [[1]](#r1) |
| Hold time in FRRouting 10.5 | 180 s and 60 s. In the data center profile 9 s and 3 s | source code [[10]](#r10) |
| Pause between two messages about one prefix | 30 s to other networks, 5 s inside. FRRouting: 0 | standard [[1]](#r1), manual [[9]](#r9) |
| Way of a message: Arden to Brook or Fenn, Brook to Corrie | 5 ms, 10 ms | set |
| From Europe to Tokyo and back up: Corrie to Dunmore and Elder, Fenn to both | 120 ms, 110 ms | set |
| Dunmore to Elder | 5 ms | set |
| Work per message in a router | 50 ms | set |

<a id="ms-15"></a>
## `MS-15` Four Messages & the Session
<!-- Messages and Bytes | What goes over the line | How two routers meet, and what "Active" really means -->
Two neighbors who want to exchange news first shake hands. The whole language has four kinds of message, and one more that asks for a repetition. Each begins with the same 19 bytes: 16 bytes of ones, 2 for the length, 1 for the kind.

| Type | Name | Says | Size |
|---:|---|---|---|
| 1 | OPEN | "I'm 64500, my hold time is 90 s, and this is what I can do" | 29 bytes and the abilities |
| 2 | UPDATE | "this way exists" or "this one doesn't any more" | 23 to 4,096 |
| 3 | NOTIFICATION | "this is wrong", and the connection ends | 21 and more |
| 4 | KEEPALIVE | "I'm still here" | 19 |
| 5 | ROUTE-REFRESH | "tell me everything again, my rules have changed" | 23 |

The 16 bytes of ones are a leftover. They were meant for a signature. Today they help to notice when the reader has lost its place in the stream. [[1]](#r1)

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Idle
    Idle --> Connect: start
    Connect --> OpenSent: TCP stands,<br/>I send OPEN
    Connect --> Active: TCP fails
    Active --> Connect: retry timer
    Active --> OpenSent: the other one<br/>calls me
    OpenSent --> OpenConfirm: their OPEN<br/>is fine
    OpenConfirm --> Established: KEEPALIVE
    OpenSent --> Idle: refused, such as<br/>a wrong number
    Established --> Idle: error or<br/>hold time over
```
*Figure 16: The states of a session. Routes only travel in the last one.*

- **"Active" sounds good and is bad.** It means: there's no connection, and I'm waiting for the other side to call or for my next try. If a session stays there, look at the cable, the address, a firewall before port 179.
- **OpenSent and back to Idle**: they talk, but don't agree. Usually somebody typed the wrong number after `remote-as`. The NOTIFICATION says it: code 2, subcode 2.
- **Established, then dead after exactly the hold time, again and again**: the small messages get through and the large ones don't. A cable or tunnel on the way takes only smaller packets than both ends believe, and nobody tells them. The first big UPDATE is sent again and again, and every sign of life waits behind it, because TCP keeps the order. So the other side hears nothing until the time is over.

**Abilities.** OPEN carries a list of what each side can do, and only what both have is used. The registry gives each a number: [[21]](#r21) 1 for other address kinds such as IPv6, 2 for ROUTE-REFRESH, 65 for 32-bit numbers. Such a number doesn't fit into the old field of 16 bits in OPEN. A network with a large number writes the stand-in 23456 there, and its real one behind ability 65. [[5]](#r5)

**Who may talk to me?** The session is a plain TCP connection, and a stranger who can end it can cut a network off. By itself, BGP doesn't check much. **TTL security** has to be switched on at both ends: then neighbors on one cable send with a TTL of 255 and refuse anything lower. Every router on the way lowers it by one, so a packet from further away can't have 255. [[18]](#r18) A password or key on the connection comes on top.

Sources: [[1]](#r1)[[5]](#r5)[[18]](#r18)[[21]](#r21)

<a id="ms-16"></a>
## `MS-16` UPDATE, Byte by Byte
<!-- Messages and Bytes |  | "Corrie, Brook, Arden" in 58 bytes -->
Brook tells Corrie about Salt Bay: "Brook, then Arden." These are all the bytes of the sentence, built and read by the program in [Build your own](#by-33). They're written in **hex**: two characters per byte, from `00` for 0 to `ff` for 255.

```text
$ python3 step3.py
58 bytes
   0  ff ff ff ff ff ff ff ff ff ff ff ff ff ff ff ff
  16  00 3a 02 00 00 00 1f 40 01 01 00 40 02 0a 02 02
  32  00 00 fb f5 00 00 fb f4 40 03 04 c0 00 02 11 c0
  48  08 04 fb f5 00 64 18 cb 00 71
withdrawn []
ORIGIN       IGP
AS_PATH      [64501, 64500]
NEXT_HOP     192.0.2.17
COMMUNITIES  ['64501:100']
announced ['203.0.113.0/24']
```

![The 58 bytes in rows. Marker 16 bytes, length 58, type 2, no withdrawn routes, 31 bytes of attributes: origin 4 bytes, path 13, next hop 7, community 7. At the end the prefix in 4 bytes](./figures/update.svg)
*Figure 17: 19 bytes of header, 4 bytes of lengths, 31 bytes about the way, 4 bytes for the prefix itself.*

| Byte | Hex | Means |
|---:|---|---|
| 0 | `ff` × 16 | marker |
| 16 | `00 3a` | the whole message has 58 bytes |
| 18 | `02` | UPDATE |
| 19 | `00 00` | 0 bytes of withdrawn prefixes |
| 21 | `00 1f` | 31 bytes of attributes follow |
| 23 | `40 01 01 00` | ORIGIN, 1 byte: IGP |
| 27 | `40 02 0a` | AS_PATH, 10 bytes |
| 30 | `02 02` | an ordered list of 2 numbers |
| 32 | `00 00 fb f5`, `00 00 fb f4` | 64501, 64500: Brook, Arden |
| 40 | `40 03 04 c0 00 02 11` | NEXT_HOP: 192.0.2.17, Brook's end of the cable to Corrie |
| 47 | `c0 08 04 fb f5 00 64` | COMMUNITIES: 64501:100. Set here to mean "from a customer of Brook" |
| 54 | `18` | the prefix has 24 bits |
| 55 | `cb 00 71` | 203.0.113. The last byte isn't sent, because 24 bits end here |

- **The path doesn't say how wide its numbers are.** They take 4 bytes here because both sides offered ability 65 in OPEN. If one of them hadn't, each would take 2, and the message would have 54 bytes. [[5]](#r5)
- **Several prefixes with the same attributes share one message.** After the first come only their own 1 to 5 bytes each. A withdrawal needs no attributes at all, only the prefix: 27 bytes in our case ([exercise 2](#by-36)).
- **IPv6 lives in an attribute.** The place at the end is made for IPv4. Prefixes and next hops of every other kind are packed into attributes 14 and 15. [[22]](#r22)

Sources: [[1]](#r1)[[5]](#r5)[[22]](#r22)

<a id="ms-17"></a>
## `MS-17` Unknown & Broken Attributes
<!-- Messages and Bytes |  | How one odd announcement can end sessions on another continent -->
What should Corrie do with a word that it doesn't know? Swallow it, repeat it, or hang up? BGP decides it with two bits in front of every attribute:

| Flags | Kind | A router that doesn't know it |
|---|---|---|
| `40` | well-known | must know it. Otherwise it's an error |
| `c0` | optional, transitive | **passes it on** and marks it as not understood |
| `80` | optional, not transitive | drops it |

The second line made it possible to add new things to the internet without asking 80,000 networks to update first: 32-bit numbers, communities and the mark against leaks came in this way. It's also a danger. A broken attribute travels unseen through all routers that don't know it, until it meets the first one that does.

The first standard says what that one has to do with an error: send NOTIFICATION and end the session. That punishes the wrong side. The neighbor only passed something on, and with the session all its other routes are gone. When it comes back, the same announcement arrives again. RFC 7606 changed it in 2015. In most cases the router now treats only the prefixes in this message as withdrawn, and the session stays. [[23]](#r23)

**June 2, 2023.** A small network in Brazil announced a route with a broken attribute, for a feature that hadn't finished standardization. Most routers passed it on. Juniper's understood it, and in their default configuration they ended the session. The network of COLT was hit hard, among others. Ben Cox, who runs a network himself, then sent random attributes to several makers' routers in a lab. More of them ended the session, FRRouting for one kind of attribute among them, which has been repaired since. A reader of his report added that the attribute may not have been broken at all, only unfinished. [[24]](#r24)

Sources: [[1]](#r1)[[23]](#r23)[[24]](#r24)

<a id="ti-18"></a>
## `TI-18` Hold Time, BFD & a Dead Neighbor
<!-- Time | When silence means something | How long a router goes on sending packets to a neighbor that's gone -->
How long do you wait for the mule before you say that something happened? If the cable is cut and the router's own light goes out, it knows at once. The trouble is a cut **further on**, behind a switch or in a provider's network. The light stays on, and the packets vanish.

Then only silence speaks. Each side sends a KEEPALIVE, usually every third of the hold time. Both take the smaller of the two proposed hold times. If nothing at all comes for that long, the session is over and all its routes are gone.

```text
$ python3 timers.py
detected by                            at the earliest   at the latest   packets lost at the latest
hold time 180 s (FRR)                          120.0 s         180.0 s                   14,629,389
hold time 90 s (RFC 4271)                       60.0 s          90.0 s                    7,314,694
hold time 9 s (FRR in data centers)              6.0 s           9.0 s                      731,469
BFD, 3 x 300 ms                                  0.6 s           0.9 s                       73,147
```

By hand: a full line of 1 Gbit/s carries 81,274 packets a second ([Routing Tables](../routing-tables/README.md)). 180 s × 81,274 = 14.6 million packets into nothing. "At the earliest" is less, because the last sign of life may already have been one interval old.

- **BFD** is a tiny protocol for this one question. Both sides send small packets, for example every 300 ms, and after three missing ones BGP is told. FRRouting proposes these values. [[25]](#r25)[[26]](#r26) The router's chip can do it, while a busy processor can't promise a KEEPALIVE every second.
- **Shorter isn't always better.** With 900 ms, a short stutter on a long line ends the session, and up to a million routes are withdrawn, announced and computed again. On a shaky line, a hold time of 90 s is the calmer choice.
- **The other half was open for decades.** A neighbor that still sends KEEPALIVE but no longer reads leaves its partner with messages that can't be delivered. Old routes stay in the world. Since November 2024 a standard ends such a session from the sender's side. [[27]](#r27)

Sources: [[1]](#r1)[[10]](#r10)[[25]](#r25)[[26]](#r26)[[27]](#r27)

<a id="ti-19"></a>
## `TI-19` An Announcement & Its Withdrawal in Slow Motion
<!-- Time |  | Why the truth reaches Elder after 30 seconds and the rumor after one -->
This is the story of the closed harbor, with milliseconds. Arden announces 203.0.113.0/24, and an hour later takes it back. The program in [Build your own](#by-34) plays it with the times from the table above.

![Slow motion with eleven steps. An announcement runs from Arden to Brook and Fenn, then to Corrie, Dunmore and Elder. An hour later the withdrawal follows the same way, while Fenn falls back on the old way over Dunmore and tells Elder. After 30.2 seconds Elder hears the truth](./figures/slowmo.svg)
*Figure 18: First the good news, then the bad. Watch Fenn and Elder after the withdrawal. Computed by step4.py.*

| Time | Who | Has now | Because |
|---:|---|---|---|
| 0 s | Arden | its own | it announces to Brook and Fenn |
| 0.055 s | Brook, Fenn | "Brook, Arden" and "Fenn, Arden" | 5 ms of way, 50 ms of work |
| 0.115 s | Corrie | "Corrie, Brook, Arden" | Brook told it |
| 0.215 s | Dunmore, Elder | over Fenn | Fenn's message is the first to arrive |
| 0.285 s | Dunmore, Elder | over Corrie | a customer beats a provider, and so does a peer. Dunmore tells Fenn |
| **an hour later: 0 s** | Arden | nothing | it withdraws on both sessions |
| 0.055 s | Brook | nothing | it had no second offer |
| 0.055 s | **Fenn** | **"Fenn, Dunmore, Corrie, Brook, Arden"** | Dunmore's old offer is still there, and from a customer. Fenn tells Elder |
| 0.115 s | Corrie | nothing | Brook withdrew, and there was no other offer |
| 0.285 s | Dunmore | nothing | Corrie withdrew. Fenn had taken its offer back at 0.215 s, because its own way now leads over Dunmore |
| 0.285 s, 0.340 s | Elder | first over Dunmore, then over Fenn | one old offer after the other |
| 0.445 s | Fenn | nothing | Dunmore withdrew. But Fenn wrote to Elder 0.39 s ago |
| **30.215 s** | Elder | nothing | the pause is over at 30.055 s, then 110 ms of way and 50 ms of work |

This is called **path hunting**. After a withdrawal, a router doesn't know why the way is gone. So it tries what else it has heard, and each of those ways may already be dead. Every try is told to others, and every telling can wait for the pause.

What happens to the packets? For 30 s Elder sends them to Fenn, and Fenn has no route and throws them away. Between 0.055 s and 0.285 s Fenn sends them down to Dunmore, from there to Corrie, and there they end. Nothing goes in circles here, but in larger networks short loops do happen while the rumors don't agree.

Without the pause it would all be over after 0.605 s (`python3 step4.py 0`). FRRouting's default is no pause. [[9]](#r9) The standard proposes 30 s, because it bundles many tries into one message. [[1]](#r1)

Sources: [[1]](#r1)[[9]](#r9)

<a id="ti-20"></a>
## `TI-20` Convergence, Measured
<!-- Time |  | Good news reaches half in 2 seconds, bad news takes more than 3 minutes -->
Is it like that in the real mountains? The RIPE NCC, the registry for Europe, runs listening posts around the world: routers that only collect what others tell them. It also keeps test prefixes that come and go by the clock. 84.205.67.0/24 is announced in Amsterdam every four hours and withdrawn two hours later. [[28]](#r28) On December 30, 2026 it was withdrawn at 14:00 and announced at 16:00 (UTC). This is what the listeners heard: [[29]](#r29)

![Two curves over six minutes. After the announcement, the number of routers that know the prefix jumps to 202 within 2 seconds and reaches 297 after 30 seconds. After the withdrawal it stays above 300 for two and a half minutes, and then falls: 197 seconds until half are gone](./figures/beacon.svg)
*Figure 19: The same prefix on the same day. Good news is there at once. Bad news lets everybody try old ways for minutes first. Computed by beacon.py from RIPE NCC's data.*

```text
$ python3 beacon.py
announced: 316 routers have the way in the end
   50% of them after   2 s
   90% of them after  25 s
   99% of them after 123 s
withdrawn: 317 routers had a way before
  352 at the most, while old ways are passed around
  at most 50% of 317 left after 197 s
  at most 10% of 317 left after 268 s
  at most  1% of 317 left after 528 s
  after the end of the prefix a router sent (medians) 8 announcements, 7 with something new, with 6 different paths
  names in the way: 3.4 before, 6.4 in the longest one after it (means)
the router in Tokyo: 11 s: 4, 41 s: 4, 71 s: 5, 101 s: 5, 191 s: 5, 220 s: 5, 251 s: none
```

Before this prefix was gone, a typical listener had sent eight more announcements about it. Six different paths were among them, all of them dead. The ways got longer, 3.4 names before and 6.4 in the longest one afterwards, because the short ones die first. One thing stays open: in the first seconds after the withdrawal, 352 listeners have a way, 35 more than before it. The data shows that, but not why.

![The number of names in the way that a router in Tokyo held after the withdrawal, as steps. Changes at 11, 41, 71, 101, 191, 220 and 251 seconds, nearly all of them multiples of 30 seconds apart](./figures/tokyo.svg)
*Figure 20: One router in Tokyo after the withdrawal. It speaks at 11, 41, 71 and 101 seconds: the pause of 30 s, seen from outside. The dots at 101, 191 and 220 s are the same names with other notes attached. Computed by beacon.py.*

In a study of the year 2000, forty percent of withdrawals took more than three minutes. [[30]](#r30) A quarter of a century later the picture for this prefix is the same. That isn't true for the average change: Geoff Huston measures 20 to 50 s until a changed prefix is stable. [[31]](#r31) Most changes aren't the end of a prefix but a switch from one living way to another, and then nobody has to run out of rumors first.

**What to take from it**: a new prefix can be used after seconds. A prefix that you withdraw goes on attracting packets for minutes. If you want to move traffic without loss, announce the new way **first**, wait, and only then take the old one away.

Sources: [[28]](#r28)[[29]](#r29)[[30]](#r30)[[31]](#r31)

<a id="ti-21"></a>
## `TI-21` Churn & Flap Damping
<!-- Time |  | A cure against noisy neighbors that punished the innocent -->
What do you do with a village whose road opens and closes all day? You stop listening for a while. That's **flap damping**. Each change of a prefix adds penalty points. Above a limit the route is ignored, and the points fall by half every 15 minutes until it may come back.

The defaults of the large makers were strict: 1,000 points for a withdrawal, 500 for a change of the path, ignored from 2,000 at Cisco and 3,000 at Juniper, back at 750. [[32]](#r32) Hold that against the measurement above. One single withdrawal made a typical listener send seven announcements with something new in them, and then the end:

7 × 500 + 1,000 = 4,500 points, if we ignore that they fade a little during these minutes

So a neighbor with the defaults of either maker would have ignored the prefix, although nothing had flapped at all. It would have come back when 4,500 had fallen to 750: 15 min × log₂(4,500 ÷ 750) = 39 minutes. RFC 7196 therefore recommends a limit of at least 6,000. Then normal hunting mostly passes, and in the study behind it, the number of messages still fell by 19 %. [[32]](#r32)

Noise is unequal anyway. In December 2025, less than 5 % of the unstable prefixes caused half of all messages. [[31]](#r31)

Sources: [[31]](#r31)[[32]](#r32)

<a id="in-22"></a>
## `IN-22` Next Hop & the Nearest Door
<!-- Inside a Network | From the path to the cable | Why a route can be known, valid and still unusable -->
"Letters for Salt Bay go to Corrie" only helps if you know where Corrie's gate is. That's the job of NEXT_HOP, and it breaks most first configurations.

Dunmore's router in Tokyo learns the route from Corrie with a next hop on the cable between the two. It passes it to Dunmore's router in Osaka over an internal session, and by the rules it **leaves the next hop as it is**. [[1]](#r1) But Osaka doesn't know that cable. It has the route in its table, marked as not reachable, and doesn't use it.

![Router Tokyo has a cable to Corrie. It tells router Osaka the route with the next hop on this cable. Osaka has no way to this address and can't use the route. Below, Tokyo names itself as next hop, and Osaka knows the way to Tokyo](./figures/nexthop.svg)
*Figure 21: The same route twice. Above it names an address that Osaka has never heard of, below it names Tokyo itself.*

Two cures: the border router names itself (`neighbor ... next-hop-self`), or the addresses of the outer cables are told inside too. The first is more common, because then a neighbor's cable never appears in your own network.

**Hot potato.** Suppose Corrie meets Dunmore in Tokyo and in Osaka, and both offers are equal up to step 6. The border router in Osaka keeps its own offer, because it came from outside (step 7). A router further inside has heard both from colleagues, and takes the exit with the shortest way **inside** (step 8). So a packet that comes in near Osaka leaves at Osaka, and one near Tokyo leaves at Tokyo. [[47]](#r47) Each network gets rid of the packet as early as it can, and the other one carries it the long way. The answer does the same in the other direction. That's why the way there and the way back are often different, and why a measurement of one says little about the other.

Sources: [[1]](#r1)[[9]](#r9)[[12]](#r12)[[47]](#r47)

<a id="in-23"></a>
## `IN-23` BGP Inside a Data Center
<!-- Inside a Network |  | Why a hall full of switches uses the language of the internet -->
A hall with a thousand switches belongs to one company, and still many of them speak BGP. RFC 7938 describes it from the experience of large operators. Each switch in a rack gets its own private number, and so each cable is a border between two "networks". [[33]](#r33)

What's gained: one simple protocol instead of two, the path stops loops without extra rules, and a failure stays local. Whoever loses a cable tells its neighbors, and nobody computes a new map of the whole hall. All equally short ways are used at once ([Equal-Cost Multipath](../equal-cost-multipath/README.md)).

What has to change: the timers of the internet. No pause between messages, hold time 9 s instead of 180, and mostly the light of the cable itself as a signal. FRRouting has a profile for it that sets the timers and switches off the rule "nothing without a policy". [[10]](#r10) **The accident**: the same profile on a router toward the internet is an open door.

The private numbers run out quickly, there are only 1,023 short ones. [[4]](#r4) So they're used again in every group of racks. Then a switch hears its own number from another group and throws the route away, unless it's told to allow it. [[33]](#r33)

Sources: [[4]](#r4)[[10]](#r10)[[33]](#r33)

<a id="se-24"></a>
## `SE-24` Route Leaks
<!-- Wrong Sentences | A true way, told to the wrong one | How a small customer becomes the bridge between two giants -->
Elder knows a true way to Fenn, and one day forgets the rule and tells Dunmore. That's a **leak**: an announcement that travels further than somebody on its way intended. [[8]](#r8) Dunmore has the direct cable to Fenn. But Fenn is its provider, and Elder a customer. The program shows what follows:

```text
$ python3 step2.py leak
...
The way to Fenn, Elder tells everything to everybody
  Arden    Arden, Fenn                          provider
  Brook    Brook, Corrie, Elder, Fenn           provider
  Corrie   Corrie, Elder, Fenn                  peer
  Dunmore  Dunmore, Elder, Fenn                 customer
  Elder    Elder, Fenn                          provider
  Fenn     Fenn                                 its own
```

![Elder between Dunmore and Fenn. The path of a letter from Dunmore to Fenn goes down to Elder and up again. The direct cable between Dunmore and Fenn is empty](./figures/leak.svg)
*Figure 22: Dunmore follows its own rule, "customers first", and sends its traffic for Fenn through a small company. Corrie and Brook follow.*

The leak wins **because** everybody follows the money. That's why it doesn't need a more exact prefix, and why a small customer is enough.

| Protection | Who sets it | Catches | Doesn't catch |
|---|---|---|---|
| Export list, as in [router A](#an-09) | the customer | its own mistake | the day the list is lost |
| Prefix list per customer | the provider | everything that doesn't belong to the customer | what's missing or too wide in the register it's made from |
| Limit on the number of prefixes | the provider | a full table: a customer with 5 prefixes sends 50,000 | a leak of three. And it ends the whole session, so FRRouting's manual prefers the list [[9]](#r9) |
| "Only to customers" mark, RFC 9234 of May 2022 | both, agreed in OPEN | every leak behind the first marked session | networks that don't support it yet |

The last one is the neatest. Whoever passes a route down or sideways marks it with its number, attribute 35. From then on it may only go down. If it comes **up** from a customer with the mark on it, somebody has leaked it. [[34]](#r34) The customer doesn't have to notice anything. [Exercise 4](#by-36) builds it.

Sources: [[8]](#r8)[[9]](#r9)[[34]](#r34)

<a id="se-25"></a>
## `SE-25` Hijacks & Origin Checks
<!-- Wrong Sentences |  | Where a liar has to sit, and how many have to check -->
Now Elder claims what isn't theirs at all. Two cases are very different:

- **The same prefix.** Two origins compete for 203.0.113.0/24, and every network decides by its own order. Each gets a part of the world.
- **A more exact prefix.** Nothing competes. Longest match comes before every rule of BGP, and whoever hears it follows it.

The program enlarges the mountains to forty networks. If Elder claims "Salt Bay", the same name, 10 of the 38 others send their letters there. If it claims the harbor street, all 38 do.

![Dots for 39 places. To the right the number of customers, upward the number of villages that believe the wrong claim. Places without customers reach 0 to 10, Fenn with 16 customers 23, Brook with 9 customers 18](./figures/places.svg)
*Figure 23: The same name, claimed from 39 places. A place at the edge can win nobody or ten others. It depends on who its providers are, more than on its own size. Computed by sweeps.py, a model with 40 networks.*

On the real internet our example would go better for Arden. The harbor street is a /25, and most networks accept nothing longer than /24. [[18]](#r18) Whoever has only a /24 can't be hit by a more exact prefix that travels far. Whoever has a /20 can, and can't prevent it by the length alone.

**The land register** is called RPKI. The holder of a prefix signs a small record, a **ROA**: "203.0.113.0/24 may be announced by 64500, and nothing longer than /24". A router that checks gives each route one of three marks: **valid**, **invalid** if there's a record for the block but none that fits, **not found** if there's none. [[35]](#r35) Whoever checks should drop only the invalid ones. On December 30, 2026, APNIC counted 778,821 prefixes with a valid record, 1,706 invalid ones, and 310,788 without any. [[2]](#r2) That's 71 % covered. The signature leads back to the registry that gave out the block. A separate program checks all signatures and hands the router only the finished list. [[9]](#r9)

Who has to check? The program lets a growing number do it and takes the mean over all 39 places of the liar. If the three largest check, the loss falls from 38 villages to 4.2. If instead the 21 smallest check, nothing changes at all.

![Two curves. If the largest networks check first, three are enough to push the loss from 38 to 4.2 villages. If the smallest check first, nothing happens until 21 check, and at 36 still 17.6 are lost](./figures/checkers.svg)
*Figure 24: Three large ones do more than thirty small ones. Computed by sweeps.py. The model leaves out that real networks have many more peers.*

```text
$ python3 step5.py register
Elder says 'Salt Bay, harbor street'. Letters lost, of 38
  nobody checks:                  38
  Elder's three neighbors check:  0
  only V11 checks:               38, its own letters too
```

V11 checks, and loses its letters all the same. It keeps the right way, "Salt Bay over my provider", and its provider sends them to Elder. The 1.3 at the right end of the figure, where everybody checks, aren't believers. Their true way leads through the liar's network anyway, and no register helps against that.

**If it happens to you.** Say the same thing just as exactly. Then it's the first case again: two claims compete, and in the model 10 villages are lost instead of 38. Or say it more exactly, if the wrong claim is shorter than /24. But first look at your own ROA: if it doesn't allow the longer prefix, your answer is **invalid**, and those who check throw it away. At the same time call the liar's providers, because only they can end it. With a single /24 the phone is your main tool.

**What an origin check can't see**: a liar who writes `64504 64500`, with the right origin at the end. And a leak, because there the origin is right too. In FRRouting, switching the check on doesn't change any decision by itself. Invalid routes stay in the choice until a rule drops them. [[9]](#r9)

Sources: [[2]](#r2)[[9]](#r9)[[18]](#r18)[[35]](#r35)

<a id="se-26"></a>
## `SE-26` Looking Glasses: What Others See
<!-- Wrong Sentences |  | How to ask a router in Tokyo for the way to your prefix -->
Baltasar can't see from Arden what they say about Salt Bay in Dunmore. He'd have to ask there. On the internet that's possible: a **looking glass** is a page on which a network lets strangers ask its routers. And the collectors of the RIPE NCC answer for hundreds of routers at once.

![Open racks in an internet exchange in Amsterdam. Dozens of thin yellow fiber cables run in bundles from panels, hang in loops, and disappear behind a half-open door](./figures/exchange.jpg)
*Figure 25: Here the villages touch: core equipment of the AMS-IX internet exchange at euNetworks in Amsterdam, 2008. The yellow cables are glass fibers. Photo: Fabienne Serriere, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:AMS-IX_core_cage_eun.jpg). Scaled down.*

This address asks for the RIPE NCC's own prefix. It can be opened in any browser:

```
https://stat.ripe.net/data/looking-glass/data.json?resource=193.0.0.0/21
```

One of the 338 answers of December 31, 2026, 02:40 UTC, shortened to its main fields: [[36]](#r36)

```json
{"asn_origin": "3333", "as_path": "25152 6939 3333", "prefix": "193.0.0.0/21", "peer": "202.249.2.185",
 "origin": "IGP", "community": "6939:7533 6939:8528 6939:9002", "last_updated": "2026-12-13T13:08:51.000000"}
```

Read it from the right: 3333 is the RIPE NCC, 6939 passed it on, and 25152 has the router in Tokyo that was asked. It's the same router whose steps you saw in [Convergence, Measured](#ti-20). The route hasn't changed since December 13. More answers from the same second:

| Asked in | Path |
|---|---|
| Tokyo | `4777 2516 1273 3333` |
| Palo Alto | `6762 3333` |
| São Paulo | `263237 6939 3333` |
| São Paulo | `24482 20562 1103 1103 3333` |

In the last line 1103 stands there twice: somebody prepended. And two routers in the same city take different ways, because they belong to different networks with different neighbors.

**Three questions for your own prefix**: Is the origin always mine? Do I see the providers that I pay? How many of the listeners have it at all? Let a program ask them every few minutes. Your own router can't answer them, because it never hears what others say about you.

Sources: [[36]](#r36)

<a id="se-27"></a>
## `SE-27` The Session Stands & Nothing Comes Back
<!-- Wrong Sentences |  | A fault that takes hours, because every light is green -->
The most expensive hours in this trade aren't those of a session that's down. Everybody sees that. They're the ones in which everything looks fine.

Arden prefers Fenn, so everything that it sends leaves over Fenn. What others send **to** Arden comes as they choose: from Dunmore over Corrie and Brook. Inside Brook's network four parallel lines share the work, and each connection always takes the same one. One morning one of the four begins to lose everything. What does Arden see?

![A loop with two halves. What Arden sends goes over Fenn to Dunmore and is fine. What is sent to Arden comes over Corrie and Brook, and inside Brook one of four lines loses everything. Both BGP sessions of Arden still stand](./figures/oneway.svg)
*Figure 26: The two directions lie in different networks. The session with Brook only tests the last cable, not the lines behind it.*

- Both sessions are established. The one with Brook runs over the cable between the two, and that one is healthy.
- Router A's counters toward Fenn look normal.
- Visitors from Fenn's own network see no problem. Of those behind Dunmore, about one connection in four never opens. They reload, and often it works.
- A ping from Dunmore works, or it always fails: it takes one line of the four, each time the same.
- `traceroute` from Arden shows the way **out**, and so points at the innocent Fenn.

How to find it, in this order:

1. **Split by who, not by what.** Which networks complain? Look up their numbers. If they share a neighbor on the way to you, that's the suspect.
2. **Ask for the way to you**: a looking glass near the visitors, or a trace from there. It shows `64503 64502 64501 64500`: over Brook.
3. **Test with many connections** in that direction, each from another port, and count the failures. A single ping proves nothing here.
4. **Take the suspect out of the way**: withdraw the prefix from Brook. Arden can do that alone, without calling anybody. Fenn already has the announcement, so a way remains, but expect seconds of loss while the others change their minds. [Exercise 1](#by-36) shows who moves.
5. Only then open a ticket with Brook.

Do step 4 as a routine for planned work too, minutes before the cable is pulled. And watch the other line: Fenn now brings in what two lines brought before. If it can't, this cure turns one fault into another. Test it before the day you need it.

**The missing sentence.** On October 4, 2021 a network took back its own routes. A command during maintenance cut Facebook's data centers off from each other. Its name servers were built to withdraw their own prefixes when they can't reach a data center. So they did, and although they were still running, nobody could find them. The engineers' own remote access was gone as well, and people had to go to the data centers. [[44]](#r44) The rule from it: keep one way in that doesn't depend on your own routes.

Sources: [[1]](#r1)[[44]](#r44)

<a id="rc-28"></a>
## `RC-28` AS7007, April 25, 1997
<!-- Real Cases | Three days on which one network misled the others | How one router claimed a large part of the internet, and why pulling the plug didn't help -->
A provider says "that's all ours", and the world believes it. This is the first famous case, told by Vincent Bono of the company behind number 7007, one day later. The times are his. [[37]](#r37)

**What people saw.** Providers all over the world called to say that 7007 announced **their** addresses, more exactly than they did, and with the best path.

**What happened.** At 11:30 a customer sent router 7007 a full view of the internet, 23,000 routes. There was no filter against it. Then the router did something that he calls unexplained: it cut the routes into smaller pieces, more than 73,000 in the end, **and removed the paths**. So everything looked as if it belonged to 7007. The network next to it, Sprint, passed it on.

**The strange part.** At 11:45 they ended the session with Sprint. At 12:15 they pulled out all plugs. But at 12:25 Sprint still saw the routes, although the router had no power. A technician there said that they "just keep appearing again". Over one large backbone, some lingered until about 19:00.

**The cause** has two halves, a missing filter and a router that lost the paths. Why it did that was open when he wrote. So was the reason why the routes didn't die.

**What was changed**: full lists for everything that the company accepts from a neighbor.

**What would have prevented it**: such a list, at the first door or at Sprint's ([Import & Export](#an-09)). And it shows that pulling your own plug isn't a withdrawal that everybody hears.

In the mountains: one village claimed every street of every town, more exactly than the owners. When its people had gone home, the others were still telling the story.

Sources: [[37]](#r37)

<a id="rc-29"></a>
## `RC-29` YouTube & Pakistan Telecom, February 24, 2008
<!-- Real Cases |  | A block for one country that took a site from the world for two hours -->
Pakistan's government had ordered YouTube to be blocked. [[48]](#r48) Pakistan Telecom announced a route for a part of its addresses, and the route didn't stay in the country. The RIPE NCC played the day again from the records of its collectors. [[38]](#r38)

**What people saw.** Traffic for YouTube from all over the world was redirected to Pakistan.

![A timeline from 18:47 to 21:01 UTC. 18:47 the wrong /24 appears. 18:49 it has reached its widest spread. 20:07 YouTube announces the same /24. 20:18 YouTube announces two /25. 20:51 the wrong path becomes one name longer. 21:01 PCCW withdraws it](./figures/youtube.svg)
*Figure 27: Two minutes until the world believed it, 80 minutes until YouTube answered, 134 minutes until it was over. Times of the RIPE NCC.*

| UTC | What happened | Which rule decided |
|---|---|---|
| before | YouTube (36561) announces 208.65.152.0/22 | |
| 18:47 | Pakistan Telecom (17557) announces 208.65.153.0/24. Its provider PCCW (3491) passes it on | longest match: /24 beats /22 |
| 20:07 | YouTube announces the same /24 | now two origins compete. Partly a success: some traffic still goes to Pakistan, for example where that path is shorter |
| 20:18 | YouTube adds two /25 | longest match again, for all who accept a /25 |
| 20:51 | the wrong path carries 17557 twice | path length: more routers change to YouTube |
| 21:01 | PCCW withdraws everything that 17557 originated | the wrong claim is gone |

**The cause.** The route left the country, and PCCW passed on what its customer said. Whether Pakistan Telecom meant to tell it to the world isn't known: "by accident or design", CNET wrote. [[48]](#r48) Either way it went through both doors of [Import & Export](#an-09).

What was changed afterwards isn't in the study.

**The lesson in the numbers.** When the RIPE NCC looked at its collectors for the study, 112 neighbors saw the /22, 105 the /24, and only 21 the /25. The more exact answer is the strongest weapon and reaches the fewest, because most networks don't accept it.

In the mountains: Elder was told to keep its own people away from the harbor street. Its note ended up on the board that everybody reads.

Sources: [[38]](#r38)[[48]](#r48)

<a id="rc-30"></a>
## `RC-30` The Leak Through a Steel Company, June 24, 2019
<!-- Real Cases |  | How routes that were made for one network's own use went around the world -->
For about two hours, a part of the traffic for Cloudflare, Amazon and others ran through a metal company in Pennsylvania. Cloudflare wrote it down on the same day and analyzed the collectors' data two days later. [[39]](#r39)[[40]](#r40)

**What people saw.** Websites couldn't be reached. At the worst moment Cloudflare missed about 15 % of its traffic worldwide.

![Three networks. DQE, a provider, splits a /20 into two /21 for its own use and tells its customer Allegheny. Allegheny tells its other provider Verizon. Verizon tells the world. Below, the three places at which a filter was missing](./figures/leak2019.svg)
*Figure 28: The same shape as Elder between Fenn and Dunmore. The more exact prefixes made it worse: whoever heard them had no choice.*

**What happened inside.**

1. DQE (33154), a provider in Pennsylvania, used a program that improves its own paths. It splits prefixes: Cloudflare's 104.20.0.0/20 became 104.20.0.0/21 and 104.20.8.0/21. Cloudflare describes it as a way to steer traffic inside one's own network.
2. DQE sent them to its customer Allegheny Technologies (396531).
3. Allegheny passed them on to its second provider, Verizon (701). A route from one provider, told to another: exactly the "no" in the last line of the [table of who hears what](#as-07).
4. Verizon accepted them and told the world.

In the collectors' data the leak begins at 10:34:25 UTC and ends at 12:38:54, 2 hours and 4 minutes. At least 101 of Cloudflare's prefixes appear with the path `701 396531`. Others counted more than 20,000 prefixes in all. [[41]](#r41)

**The cause, told by three sides.** Cloudflare blames Verizon most: no limit on the number, no list, no check of the origin. The maker of the program, Noction, confirms that it created the more exact prefixes, and says that the filters of **all three** networks were inadequate. [[42]](#r42) DQE says that another provider passed on routes of a shared customer, and that it changed its own policy at once. Verizon only spoke of an "intermittent disruption" for some of its own customers. [[41]](#r41)

**What would have prevented it**: any single one of three doors. The mark `NO_EXPORT` on the split routes comes up in the discussion too. Noction calls it no replacement for filters, because it gets lost on the way between routers. An origin check would have caught the pieces of Cloudflare, because its record allowed nothing longer than /20.

In the mountains: Fenn wrote itself a private list of shortcuts, Elder read it out in Dunmore, and Dunmore put it on the big board.

Sources: [[39]](#r39)[[40]](#r40)[[41]](#r41)[[42]](#r42)

# Build your own
The mountains as a program, in five steps: a rumor, money, the real bytes, a clock, and forty villages with one liar. You need Python 3.9 or newer and nothing else. Save each one under the name in its line `Run:`, all in one folder, because the later ones use step 2.

<a id="by-31"></a>
## `BY-31` A Rumor With Names
<!-- Build Your Own | From a sentence to forty networks | The smallest thing that finds a way without a map -->
Each village knows only its own roads. News goes from neighbor to neighbor until nobody hears anything better.

```python
# Step 1: a rumor with names in it. Nobody has a map, everybody repeats the shortest way they heard.
# Run: python3 step1.py
from collections import deque

ROADS = {"Arden": ["Brook", "Fenn"], "Brook": ["Arden", "Corrie"], "Corrie": ["Brook", "Dunmore", "Elder"],
         "Dunmore": ["Corrie", "Elder", "Fenn"], "Elder": ["Corrie", "Dunmore", "Fenn"],
         "Fenn": ["Arden", "Dunmore", "Elder"]}
way = {"Arden": ["Arden"]}                  # who -> the names on their way to Salt Bay
news, circles = deque(["Arden"]), 0
while news:
    teller = news.popleft()
    for village in ROADS[teller]:
        if village in way[teller]:          # my own name is in it: I would walk in a circle
            circles += 1
        elif village not in way or len(way[teller]) + 1 < len(way[village]):
            way[village] = [village] + way[teller]
            news.append(village)            # it's news, so they will tell it too

for village in sorted(way):
    print(f"{village:8} {', '.join(way[village])}")
print(f"{circles} times somebody heard their own name and ignored the way")
```

```text
$ python3 step1.py
Arden    Arden
Brook    Brook, Arden
Corrie   Corrie, Brook, Arden
Dunmore  Dunmore, Fenn, Arden
Elder    Elder, Fenn, Arden
Fenn     Fenn, Arden
5 times somebody heard their own name and ignored the way
```

No line of this program knows the whole network, and still everybody has a way. The check for the own name (`village in way[teller]`) is the whole protection against circles. But Dunmore goes over Fenn here, because this version only counts names.

<a id="by-32"></a>
## `BY-32` Money
<!-- Build Your Own |  | Preference, export rule and withdrawal in one class -->
Now each neighbor has a role. `best` puts the role before the length. `may_tell` is the table of [Customers, Peers & Providers](#as-07) in two lines. `receive` with `None` is a withdrawal.

```python
# Step 2: money. A way over a village that pays you beats a shorter one, and nobody carries letters for free.
# Run: python3 step2.py, or python3 step2.py leak
import sys
from collections import deque

NUMBER = {"Arden": 64500, "Brook": 64501, "Corrie": 64502, "Dunmore": 64503, "Elder": 64504, "Fenn": 64505}
PAYS = [("Arden", "Brook"), ("Arden", "Fenn"), ("Brook", "Corrie"), ("Corrie", "Dunmore"), ("Dunmore", "Fenn"),
        ("Elder", "Dunmore"), ("Elder", "Fenn")]        # (who pays, who is paid)
SHARES = [("Corrie", "Elder")]
RANK = {"customer": 2, "peer": 1, "provider": 0}

class Net:
    def __init__(self, pays=PAYS, shares=SHARES, leaker=None, register=None, checkers=()):
        self.role = {}                                  # role[me, other]: what the other one is for me
        for customer, provider in pays:
            self.role[provider, customer], self.role[customer, provider] = "customer", "provider"
        for a, b in shares:
            self.role[a, b] = self.role[b, a] = "peer"
        self.names = sorted({a for a, _ in self.role})
        self.near = {v: [b for a, b in sorted(self.role) if a == v] for v in self.names}
        self.heard = {v: {} for v in self.names}        # heard[me][neighbor] = the way they told me
        self.told, self.owners, self.mail = {}, set(), deque()
        self.leaker, self.register, self.checkers = leaker, register, checkers

    def best(self, me):                                 # (neighbor, way), or None
        if me in self.owners:
            return None, ()
        order = lambda offer: (-RANK[self.role[me, offer[0]]], len(offer[1]), offer[0])
        return min(self.heard[me].items(), key=order, default=None)

    def may_tell(self, me, learned_from, to):           # one of the two has to pay me
        return (learned_from is None or self.role[me, learned_from] == "customer"
                or self.role[me, to] == "customer" or me == self.leaker)

    def tell(self, me):                                 # whoever has to know hears what's new
        choice = self.best(me)
        for to in self.near[me]:
            say = choice is not None and to != choice[0] and self.may_tell(me, choice[0], to)
            way = (me,) + choice[1] if say else None
            if way != self.told.get((me, to)):
                self.told[me, to] = way
                self.send(me, to, way)

    def send(self, me, to, way):
        self.mail.append((me, to, way))

    def receive(self, me, to, way):                     # way None: it doesn't exist any more
        false = way and to in self.checkers and way[-1] not in self.register
        before = self.best(to)
        if way is None or to in way or false:
            self.heard[to].pop(me, None)
        else:
            self.heard[to][me] = way
        if self.best(to) != before:
            self.tell(to)

    def claim(self, owner):
        self.owners.add(owner)
        self.tell(owner)
        while self.mail:
            self.receive(*self.mail.popleft())
        return self

def show(net, title):
    print(title)
    for me in net.names:
        neighbor, way = net.best(me)
        print(f"  {me:8} {', '.join((me,) + way):36} {net.role.get((me, neighbor), 'its own')}")

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["leak"]):
        sys.exit("Say nothing, or: leak")
    if sys.argv[1:]:
        show(Net().claim("Fenn"), "The way to Fenn, everybody keeps the rule")
        show(Net(leaker="Elder").claim("Fenn"), "The way to Fenn, Elder tells everything to everybody")
    else:
        net = Net().claim("Arden")
        show(net, "The way to Salt Bay (Arden)")
        print("Dunmore had heard:")
        for neighbor, way in net.heard["Dunmore"].items():
            print(f"  from {neighbor}, {net.role['Dunmore', neighbor]}: {', '.join(way)}")
```

```text
$ python3 step2.py
The way to Salt Bay (Arden)
  Arden    Arden                                its own
  Brook    Brook, Arden                         customer
  Corrie   Corrie, Brook, Arden                 customer
  Dunmore  Dunmore, Corrie, Brook, Arden        customer
  Elder    Elder, Corrie, Brook, Arden          peer
  Fenn     Fenn, Arden                          customer
Dunmore had heard:
  from Fenn, provider: Fenn, Arden
  from Corrie, customer: Corrie, Brook, Arden
```

Dunmore has heard the shorter way and doesn't take it. `python3 step2.py leak` is the leak of Level 3, with one name in `leaker`.

<a id="by-33"></a>
## `BY-33` The Real Bytes
<!-- Build Your Own |  | A reader for UPDATE that refuses what's broken -->
What comes over a line can be cut, forged or odd. The `Reader` never reads past its end, and everything that doesn't fit raises `Broken`.

```python
# Step 3: the real bytes. Build an UPDATE, take it apart, and refuse what's broken.
# Run: python3 step3.py, or with your own bytes: python3 step3.py ffff...
import struct, sys

NAMES = {1: "ORIGIN", 2: "AS_PATH", 3: "NEXT_HOP", 4: "MED", 5: "LOCAL_PREF", 8: "COMMUNITIES"}
FLAGS = {1: 0x40, 2: 0x40, 3: 0x40, 4: 0x80, 5: 0x40, 8: 0xC0}  # 0x80 optional, 0x40 passed on
SIZE = {1: 1, 3: 4, 4: 4, 5: 4}

def dotted(raw):
    return ".".join(map(str, raw))

def pack_prefix(prefix):                                    # 203.0.113.0/24 -> 18 cb 00 71
    address, length = prefix.split("/")
    return bytes([int(length)]) + bytes(map(int, address.split(".")))[:(int(length) + 7) // 8]

def attribute(kind, value):
    return bytes([FLAGS[kind], kind, len(value)]) + value

def build(prefix, path, next_hop, community):
    attributes = (attribute(1, b"\0")
                  + attribute(2, struct.pack(f">BB{len(path)}I", 2, len(path), *path))
                  + attribute(3, bytes(map(int, next_hop.split("."))))
                  + attribute(8, struct.pack(">HH", *community)))
    body = struct.pack(">HH", 0, len(attributes)) + attributes + pack_prefix(prefix)
    return b"\xff" * 16 + struct.pack(">HB", 19 + len(body), 2) + body

class Broken(Exception):
    pass

class Reader:                                               # never reads past its end
    def __init__(self, raw):
        self.raw = raw
    def take(self, n):
        if n > len(self.raw):
            raise Broken(f"{n} bytes announced, {len(self.raw)} left")
        part, self.raw = self.raw[:n], self.raw[n:]
        return part
    def number(self, n):
        return int.from_bytes(self.take(n), "big")

def prefixes(raw):
    reader, found = Reader(raw), []
    while reader.raw:
        length = reader.number(1)
        if length > 32:
            raise Broken(f"a prefix of {length} bits")
        address = reader.take((length + 7) // 8).ljust(4, b"\0")
        found.append(f"{dotted(address)}/{length}")
    return found

def value_of(kind, raw):
    if kind in SIZE and len(raw) != SIZE[kind]:
        raise Broken(f"{NAMES[kind]} with {len(raw)} bytes")
    if kind == 1 and raw[0] > 2:
        raise Broken(f"origin {raw[0]}")
    if kind == 1:
        return ("IGP", "EGP", "INCOMPLETE")[raw[0]]
    if kind == 2:
        reader, path = Reader(raw), []
        while reader.raw:
            segment, count = reader.number(1), reader.number(1)
            if segment != 2 or count == 0:
                raise Broken(f"path segment of type {segment} with {count} names")
            path += [reader.number(4) for _ in range(count)]
        return path
    if kind == 3:
        return dotted(raw)
    if kind in (4, 5):
        return int.from_bytes(raw, "big")
    if len(raw) % 4 or not raw:
        raise Broken(f"COMMUNITIES with {len(raw)} bytes")
    return ["%d:%d" % struct.unpack(">HH", raw[i:i + 4]) for i in range(0, len(raw), 4)]

def parse(message):
    reader = Reader(message)
    if reader.take(16) != b"\xff" * 16:
        raise Broken("no marker")
    length, kind = reader.number(2), reader.number(1)
    if not 19 <= length <= 4096:
        raise Broken(f"length {length}, allowed are 19 to 4096")
    if length != len(message):
        raise Broken(f"length says {length}, there are {len(message)}")
    if kind != 2:
        raise Broken(f"type {kind} isn't UPDATE")
    withdrawn = prefixes(reader.take(reader.number(2)))
    block, attributes = Reader(reader.take(reader.number(2))), {}
    while block.raw:
        flags, code = block.number(1), block.number(1)
        raw = block.take(block.number(2 if flags & 0x10 else 1))
        name = NAMES.get(code, f"attribute {code}")
        if name in attributes:
            raise Broken(f"{name} twice")
        if code in NAMES and flags & 0xC0 != FLAGS[code]:
            raise Broken(f"{name} with the flags {flags:02x}")
        if code in NAMES:
            attributes[name] = value_of(code, raw)
        elif flags & 0x80:                                  # optional: I don't have to know it
            attributes[name] = raw.hex() + (", passed on" if flags & 0x40 else ", dropped here")
        else:
            raise Broken(f"unknown {name} that everybody has to know")
    announced = prefixes(reader.raw)
    if announced and not {"ORIGIN", "AS_PATH", "NEXT_HOP"} <= set(attributes):
        raise Broken("an announcement without origin, path or next hop")
    return withdrawn, attributes, announced

if __name__ == "__main__":
    try:
        message = (bytes.fromhex("".join(sys.argv[1:])) if sys.argv[1:] else
                   build("203.0.113.0/24", [64501, 64500], "192.0.2.17", (64501, 100)))
        withdrawn, attributes, announced = parse(message)
    except Broken as why:
        print(f"broken: {why}")
        sys.exit()
    except ValueError:
        sys.exit("Give me hexadecimal digits, two per byte")
    print(len(message), "bytes")
    for i in range(0, len(message), 16):
        print(f"  {i:2}  {message[i:i + 16].hex(' ')}")
    print("withdrawn", withdrawn)
    for name, value in attributes.items():
        print(f"{name:12} {value}")
    print("announced", announced)
```

```text
$ python3 step3.py ffffffffffffffffffffffffffffffff0012020000
broken: length 18, allowed are 19 to 4096
```

Without bytes of your own it builds and reads the 58 bytes of [UPDATE, Byte by Byte](#ms-16). This one claims to be 18 bytes long, and no message is shorter than 19.

**Break it.** A prefix of 33 bits, and an unknown attribute that everybody would have to know:

```text
$ python3 step3.py ffffffffffffffffffffffffffffffff001c02000521cb0071000000
broken: a prefix of 33 bits
```

```text
$ python3 step3.py ffffffffffffffffffffffffffffffff001b020000000440630101
broken: unknown attribute 99 that everybody has to know
```

Change the `40` to `c0`, which means optional, and the program says `attribute 99 01, passed on`.

A real router wouldn't end the session for all of these. For most errors within the attributes it would treat the prefixes as withdrawn ([Unknown & Broken Attributes](#ms-17)). This program reads IPv4 prefixes and 32-bit numbers only, and refuses unordered sets in the path. A standard of 2025 forbids them. [[43]](#r43)

<a id="by-34"></a>
## `BY-34` A Clock
<!-- Build Your Own |  | Way, work and the pause, and with them the old rumors -->
The same class, but a message now needs time, and two messages to the same neighbor keep a distance. Only the newest news leaves when the pause is over.

```python
# Step 4: a clock. Messages take time, and a village tells the same neighbor something new at most every 30 s.
# Run: python3 step4.py, or with another pause: python3 step4.py 0
import sys
from heapq import heappop, heappush
from step2 import Net

WAY = {("Arden", "Brook"): 5, ("Arden", "Fenn"): 5, ("Brook", "Corrie"): 10, ("Corrie", "Dunmore"): 120,
       ("Corrie", "Elder"): 120, ("Dunmore", "Elder"): 5, ("Dunmore", "Fenn"): 110, ("Elder", "Fenn"): 110}   # ms
WORK = 50                                               # ms until a router has compared and written

class Timed(Net):
    def __init__(self, pause=30_000, **more):
        super().__init__(**more)
        self.now, self.pause, self.events, self.ready, self.waiting = 0, pause, [], {}, {}
        self.log, self.count = [], 0

    def at(self, when, what, *args):
        self.count += 1
        heappush(self.events, (when, self.count, what, args))

    def send(self, me, to, way):
        if (me, to) not in self.waiting:                # nothing waits yet: now, or when the pause is over
            when = max(self.now, self.ready.get((me, to), 0))
            self.at(when, self.leave, me, to)
        self.waiting[me, to] = way                      # only the newest news will travel

    def leave(self, me, to):
        way = self.waiting.pop((me, to))
        self.ready[me, to] = self.now + self.pause
        self.at(self.now + WAY[tuple(sorted((me, to)))] + WORK, self.receive, me, to, way)

    def tell(self, me):
        choice = self.best(me)
        self.log.append((self.now, me, choice and (me,) + choice[1]))
        super().tell(me)

    def play(self, start, change):
        self.now, first = start, len(self.log)
        change()
        while self.events:
            self.now, _, what, args = heappop(self.events)
            what(*args)
        return [(t - start, me, way) for t, me, way in self.log[first:]]

def run(pause):
    net = Timed(pause)
    good = net.play(0, lambda: (net.owners.add("Arden"), net.tell("Arden")))
    bad = net.play(3_600_000, lambda: (net.owners.remove("Arden"), net.tell("Arden")))
    return good, bad

if __name__ == "__main__":
    if len(sys.argv) > 2 or sys.argv[1:] and not (sys.argv[1].isascii() and sys.argv[1].isdigit()):
        sys.exit("Give me the pause in whole seconds, such as 30")
    pause = int(sys.argv[1]) if sys.argv[1:] else 30
    for title, log in zip(("Arden announces Salt Bay", "An hour later Arden takes it back"), run(pause * 1000)):
        print(title)
        for t, me, way in log:
            print(f"  {t / 1000:7.3f} s  {me:8} {', '.join(way) if way else 'no way'}")
```

```text
$ python3 step4.py
...
    0.340 s  Elder    Elder, Fenn, Dunmore, Corrie, Brook, Arden
    0.445 s  Fenn     no way
   30.215 s  Elder    no way
```

These are the last three of 17 lines. The rest stands as a table in [Slow Motion](#ti-19). Fenn knows the truth after 0.445 s, and Elder after 30.215 s.

<a id="by-35"></a>
## `BY-35` Forty Villages & One Liar
<!-- Build Your Own |  | Who believes Elder, with and without the register -->
34 more villages join. Each picks one or two providers, and who has many customers gets more. Then the program follows a letter from every village, and at each stop the more exact name wins.

```python
# Step 5: forty villages. Elder claims what isn't theirs. Who believes it, and what does a register change?
# Run: python3 step5.py, or python3 step5.py register
import random, sys
from step2 import PAYS, SHARES, Net

def mountains(size=40, seed=18):                        # the six, three more big ones, and small ones that join
    dice, pays, shares = random.Random(seed), list(PAYS), list(SHARES)
    big = ["Fenn", "V07", "V08", "V09"]
    shares += [(a, b) for i, a in enumerate(big) for b in big[i + 1:]]
    open_to = big + ["Dunmore", "Corrie", "Brook"]
    for n in range(10, size + 1):
        me = f"V{n:02}"
        for _ in range(1 + (dice.random() < 0.5)):      # one provider or two, and who has many gets more
            wish = [v for v in open_to for _ in range(1 + sum(p == v for _, p in pays)) if (me, v) not in pays]
            pays.append((me, wish[int(dice.random() * len(wish))]))
        open_to.append(me)
    return pays, shares

PAY, SHARE = mountains()
VILLAGES = Net(PAY, SHARE).names

def lost(liar, checkers=(), exact=False):               # whose letters for Salt Bay end at the liar
    true = Net(PAY, SHARE).claim("Arden")
    false = Net(PAY, SHARE, register={"Arden"}, checkers=checkers)
    if not exact:
        false.claim("Arden")                            # the same name twice: two claims compete
    false.claim(liar)
    victims = []
    for start in VILLAGES:
        at = start
        while at not in (liar, "Arden"):                # follow the letter from village to village
            at = (false.best(at) or true.best(at))[0]   # the more exact name first, then the normal one
        if at == liar != start:
            victims.append(start)
    return victims

if __name__ == "__main__":
    if sys.argv[1:] == []:
        print("Villages, besides Arden and Elder, whose letters end at Elder, of 38")
        print("  Elder says 'Salt Bay':               ", len(lost("Elder")))
        print("  Elder says 'Salt Bay, harbor street':", len(lost("Elder", exact=True)))
    elif sys.argv[1:] == ["register"]:
        print("Elder says 'Salt Bay, harbor street'. Letters lost, of 38")
        print("  nobody checks:                 ", len(lost("Elder", exact=True)))
        print("  Elder's three neighbors check: ", len(lost("Elder", ["Corrie", "Dunmore", "Fenn"], True)))
        victims = lost("Elder", ["V11"], True)
        print(f"  only V11 checks:               {len(victims)}, its own letters {'too' if 'V11' in victims else 'are safe'}")
    else:
        sys.exit("Say nothing, or: register")
```

**Break it**, Elder lies:

```text
$ python3 step5.py
Villages, besides Arden and Elder, whose letters end at Elder, of 38
  Elder says 'Salt Bay':                10
  Elder says 'Salt Bay, harbor street': 38
```

**Repair it**: `python3 step5.py register`. Its output stands in [Hijacks & Origin Checks](#se-25), with what it means. The checking happens in `receive` of step 2, in the line that begins with `false =`.

<a id="by-36"></a>
## `BY-36` Exercises
<!-- Build Your Own |  | Five questions, from reading to building -->
1. Arden announces Salt Bay to Fenn only, because the line to Brook gets repaired. Write down the way of each village before you run it.
2. Build the message with which Brook takes Salt Bay back from Corrie. How many bytes does it have?
3. Only two of Elder's three neighbors check the register. How many villages lose their letters for the harbor street?
4. Add the mark "only to customers", so that Elder's leak stops at its neighbors.
5. Arden wants letters to come in over Fenn, and writes its name several times toward Brook. How often does it have to?

<details><summary>Answer 1: a repair</summary>

```python
# Exercise 1: Arden tells only Fenn, because the line to Brook gets repaired. Run: python3 answer1.py
from step2 import PAYS, Net, show

show(Net(pays=[p for p in PAYS if p != ("Arden", "Brook")]).claim("Arden"), "Salt Bay, told to Fenn only")
```

```text
$ python3 answer1.py
Salt Bay, told to Fenn only
  Arden    Arden                                its own
  Brook    Brook, Corrie, Dunmore, Fenn, Arden  provider
  Corrie   Corrie, Dunmore, Fenn, Arden         provider
  Dunmore  Dunmore, Fenn, Arden                 provider
  Elder    Elder, Fenn, Arden                   provider
  Fenn     Fenn, Arden                          customer
```

Everybody still has a way, but Brook's goes around all the others: 5 names instead of 2. Corrie, Dunmore and Elder now pay for this traffic, where they earned with it or shared before.

</details>

<details><summary>Answer 2: a withdrawal</summary>

16 bytes of marker, 2 of length, 1 of type, 2 for the length of the withdrawn part, 4 for the prefix, 2 for "no attributes": 27, or `1b` in hex.

```text
$ python3 step3.py ffffffffffffffffffffffffffffffff001b02000418cb00710000
27 bytes
   0  ff ff ff ff ff ff ff ff ff ff ff ff ff ff ff ff
  16  00 1b 02 00 04 18 cb 00 71 00 00
withdrawn ['203.0.113.0/24']
announced []
```

</details>

<details><summary>Answer 3: one door open</summary>

```python
# Exercise 3: only two of Elder's three neighbors look into the register. Run: python3 answer3.py
from step5 import lost

THREE = ["Corrie", "Dunmore", "Fenn"]
for careless in THREE:
    careful = [v for v in THREE if v != careless]
    victims = lost("Elder", careful, True)
    print(f"{careless} doesn't check: {len(victims)} of 38 lost, {' and '.join(v for v in careful if v in victims) or 'neither careful one'} among them")
```

```text
$ python3 answer3.py
Corrie doesn't check: 18 of 38 lost, Dunmore among them
Dunmore doesn't check: 15 of 38 lost, neither careful one among them
Fenn doesn't check: 27 of 38 lost, neither careful one among them
```

One open door is enough for 15 to 27 villages. If it's Corrie's, even Dunmore loses its own letters, although it checked: it sends them to Corrie as always.

</details>

<details><summary>Answer 4: the mark</summary>

`Marked` is step 2 with a mark on each route. [answer4.py](./build/answer4.py) has 27 lines. `send` sets the mark on everything that goes down to a customer or sideways to a peer. `receive` refuses a marked route from a customer, and one from a peer if the mark isn't the peer's own.

```text
$ python3 answer4.py
Corrie refuses 'Elder, Fenn' from its peer Elder, the mark says Fenn
Dunmore refuses 'Elder, Fenn' from its customer Elder, the mark says Fenn
The way to Fenn
  Arden    Arden, Fenn                          provider
  Brook    Brook, Corrie, Dunmore, Fenn         provider
  Corrie   Corrie, Dunmore, Fenn                provider
  Dunmore  Dunmore, Fenn                        provider
  Elder    Elder, Fenn                          provider
  Fenn     Fenn                                 its own
```

Elder still leaks. Its neighbors notice it, because the mark that Fenn set is still on the route.

</details>

<details><summary>Answer 5: the own name, repeated</summary>

No number of times is enough. The program tries it up to eight and prints `toward Brook, 8 times: nobody moves`.

The program is [answer5.py](./build/answer5.py).

Corrie and Dunmore get the route from customers, and Elder from a peer. For all three the only other offer comes from a provider, and the preference decides before the length. Arden has to stop announcing to Brook, or ask with a community that Brook doesn't tell Corrie. Toward Fenn, five names move Fenn itself, because both of its offers come from customers. There the length decides.

</details>

The other programs of this page: `python3 timers.py` prints the table of the hold times, `python3 sweeps.py places` and `python3 sweeps.py few` the values of the two figures about the forty networks, `python3 decide.py` the order of decisions, and `python3 beacon.py` reads the measured data of December 30, 2026 from `beacon.txt`.

# Reference
For looking things up.

<a id="rf-37"></a>
## `RF-37` What People Get Wrong
<!-- Reference | Look it up | Seven sentences that sound right -->
| People say | What's true |
|---|---|
| BGP takes the shortest path | it takes the path with the highest preference. Length is the fourth question |
| BGP finds the fastest way | it knows nothing about speed, load or loss. Two names can be a trip around the world |
| My router decides how traffic reaches me | it decides how traffic leaves. The way in is chosen by the others |
| Prepending moves the traffic | only where offers have the same preference. In our network eight repetitions toward Brook moved nobody |
| The session is up, so the way works | it shows that small packets cross one cable |
| When I withdraw a prefix, it's gone | for minutes others still try old ways. Half of the listeners in the measurement needed more than three minutes |
| With RPKI hijacks are over | it checks the origin only. Not the path, and not leaks with the right origin. And 28 % of the prefixes have no record |

<a id="rf-38"></a>
## `RF-38` Commands & Attributes
<!-- Reference |  | What to type, and the numbers behind the names -->
| Question | FRRouting |
|---|---|
| Which sessions stand, and since when? | `show bgp summary` |
| All offers for a prefix, and why one won | `show bgp ipv4 unicast 203.0.113.0/24` |
| What do I tell Brook? | `show bgp ipv4 unicast neighbors 192.0.2.1 advertised-routes` |
| Ask for everything again after a new rule, without ending the session | `clear bgp ipv4 unicast 192.0.2.1 soft in` |

| Code | Attribute | Flags | Goes to |
|---:|---|---|---|
| 1 | ORIGIN | `40` | everybody |
| 2 | AS_PATH | `40` | everybody. Each network adds itself |
| 3 | NEXT_HOP | `40` | everybody. Changed at each border |
| 4 | MED | `80` | the neighboring network, not further |
| 5 | LOCAL_PREF | `40` | only inside the network |
| 8 | COMMUNITIES | `c0` | everybody, but many networks remove or add some |
| 9, 10 | ORIGINATOR_ID, CLUSTER_LIST | `80` | inside, set by reflectors |
| 14, 15 | MP_REACH_NLRI, MP_UNREACH_NLRI | `80` | IPv6 and others |
| 32 | LARGE_COMMUNITY | `c0` | as 8, with three parts of 4 bytes |
| 35 | Only to Customer | `c0` | everybody. The mark against leaks |

<a id="rf-39"></a>
## `RF-39` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 4271, "A Border Gateway Protocol 4 (BGP-4)", January 2006 [link](https://www.rfc-editor.org/rfc/rfc4271.txt) | `read` |
| <a id="r2"></a>2 | APNIC, "Analysis Summary" of the routing table, December 30, 2026 [link](https://thyme.apnic.net/current/data-summary) | `read` |
| <a id="r3"></a>3 | RFC 5398, "Autonomous System (AS) Number Reservation for Documentation Use", December 2008 [link](https://www.rfc-editor.org/rfc/rfc5398.txt) | `read` |
| <a id="r4"></a>4 | RFC 6996, "Autonomous System (AS) Reservation for Private Use", July 2013 [link](https://www.rfc-editor.org/rfc/rfc6996.txt) | `read` |
| <a id="r5"></a>5 | RFC 6793, "BGP Support for Four-Octet Autonomous System (AS) Number Space", December 2012 [link](https://www.rfc-editor.org/rfc/rfc6793.txt) | `read` |
| <a id="r6"></a>6 | Geoff Huston, number of AS numbers in the table, 1996 to December 31, 2026 [link](https://bgp.potaroo.net/as2.0/bgp-as-count.txt) | `read` |
| <a id="r7"></a>7 | Gao, Rexford, "Stable Internet Routing Without Global Coordination", IEEE/ACM Transactions on Networking, December 2001 [link](https://www.cs.princeton.edu/~jrex/papers/sigmetrics00.long.pdf) | `read` |
| <a id="r8"></a>8 | RFC 7908, "Problem Definition and Classification of BGP Route Leaks", June 2016 [link](https://www.rfc-editor.org/rfc/rfc7908.txt) | `read` |
| <a id="r9"></a>9 | FRRouting, "BGP", documentation of December 2026 [link](https://docs.frrouting.org/en/latest/bgp.html) | `read` |
| <a id="r10"></a>10 | FRRouting 10.5.0, default values in `bgpd/bgp_vty.h` [link](https://raw.githubusercontent.com/FRRouting/frr/frr-10.5.0/bgpd/bgp_vty.h), `bgpd/bgpd.h` and `bgpd/bgp_vty.c` [link](https://raw.githubusercontent.com/FRRouting/frr/frr-10.5.0/bgpd/bgp_vty.c) | `read` |
| <a id="r11"></a>11 | RFC 8212, "Default External BGP (EBGP) Route Propagation Behavior without Policies", July 2017 [link](https://www.rfc-editor.org/rfc/rfc8212.txt) | `read` |
| <a id="r12"></a>12 | Cisco, "Select BGP Best-path Algorithm", document 13753 [link](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/13753-25.pdf) | `read` |
| <a id="r13"></a>13 | RFC 1997, "BGP Communities Attribute", August 1996 [link](https://www.rfc-editor.org/rfc/rfc1997.txt) | `read` |
| <a id="r14"></a>14 | RFC 7999, "BLACKHOLE Community", October 2016 [link](https://www.rfc-editor.org/rfc/rfc7999.txt) | `read` |
| <a id="r15"></a>15 | RFC 8092, "BGP Large Communities Attribute", February 2017 [link](https://www.rfc-editor.org/rfc/rfc8092.txt) | `read` |
| <a id="r16"></a>16 | RFC 4456, "BGP Route Reflection", April 2006 [link](https://www.rfc-editor.org/rfc/rfc4456.txt) | `read` |
| <a id="r17"></a>17 | RIPE-869, "Autonomous System (AS) Number Assignment Policies", December 15, 2026 [link](https://www.ripe.net/publications/docs/ripe-869/) | `read` |
| <a id="r18"></a>18 | RFC 7454, "BGP Operations and Security", February 2015 [link](https://www.rfc-editor.org/rfc/rfc7454.txt) | `read` |
| <a id="r19"></a>19 | ARIN, "Fee Schedule", opened December 30, 2026 [link](https://www.arin.net/resources/fees/fee_schedule/) and "Number Resource Policy Manual" [link](https://www.arin.net/participate/policy/nrpm/) | `read` |
| <a id="r20"></a>20 | RFC 8654, "Extended Message Support for BGP", October 2019 [link](https://www.rfc-editor.org/rfc/rfc8654.txt) | `read` |
| <a id="r21"></a>21 | IANA, "Capability Codes" [link](https://www.iana.org/assignments/capability-codes/capability-codes.xhtml) | `read` |
| <a id="r22"></a>22 | IANA, "Border Gateway Protocol (BGP) Parameters" [link](https://www.iana.org/assignments/bgp-parameters/bgp-parameters.xhtml) | `read` |
| <a id="r23"></a>23 | RFC 7606, "Revised Error Handling for BGP UPDATE Messages", August 2015 [link](https://www.rfc-editor.org/rfc/rfc7606.txt) | `read` |
| <a id="r24"></a>24 | Ben Cox, "Grave flaws in BGP Error handling", August 2023 [link](https://blog.benjojo.co.uk/post/bgp-path-attributes-grave-error-handling) | `read` |
| <a id="r25"></a>25 | RFC 5880, "Bidirectional Forwarding Detection (BFD)", June 2010 [link](https://www.rfc-editor.org/rfc/rfc5880.txt) | `read` |
| <a id="r26"></a>26 | FRRouting, "BFD", documentation of December 2026 [link](https://docs.frrouting.org/en/latest/bfd.html) | `read` |
| <a id="r27"></a>27 | RFC 9687, "Border Gateway Protocol 4 (BGP-4) Send Hold Timer", November 2024 [link](https://www.rfc-editor.org/rfc/rfc9687.txt) | `read` |
| <a id="r28"></a>28 | RIPE NCC, "Routing Beacons" [link](https://ris.ripe.net/docs/routing-beacons/) | `read` |
| <a id="r29"></a>29 | RIPE NCC, RIPEstat, BGPlay data for 84.205.67.0/24, December 30, 2026, 13:58 to 14:20 UTC [link](https://stat.ripe.net/data/bgplay/data.json?resource=84.205.67.0/24&starttime=2026-12-30T13:58&endtime=2026-12-30T14:20&unix_timestamps=TRUE), and 15:58 to 16:20 UTC [link](https://stat.ripe.net/data/bgplay/data.json?resource=84.205.67.0/24&starttime=2026-12-30T15:58&endtime=2026-12-30T16:20&unix_timestamps=TRUE) | `read` |
| <a id="r30"></a>30 | Labovitz, Ahuja, Bose, Jahanian, "Delayed Internet Routing Convergence", SIGCOMM 2000 [link](https://conferences.sigcomm.org/sigcomm/2000/conf/paper/sigcomm2000-5-2.pdf) | `read` |
| <a id="r31"></a>31 | Geoff Huston, "BGP Updates in 2025", January 2026 [link](https://www.potaroo.net/ispcol/2026-01/bgpupd2025.html) | `read` |
| <a id="r32"></a>32 | RFC 7196, "Making Route Flap Damping Usable", May 2014 [link](https://www.rfc-editor.org/rfc/rfc7196.txt) | `read` |
| <a id="r33"></a>33 | RFC 7938, "Use of BGP for Routing in Large-Scale Data Centers", August 2016 [link](https://www.rfc-editor.org/rfc/rfc7938.txt) | `read` |
| <a id="r34"></a>34 | RFC 9234, "Route Leak Prevention and Detection Using Roles in UPDATE and OPEN Messages", May 2022 [link](https://www.rfc-editor.org/rfc/rfc9234.txt) | `read` |
| <a id="r35"></a>35 | RFC 6811, "BGP Prefix Origin Validation", January 2013 [link](https://www.rfc-editor.org/rfc/rfc6811.txt) | `read` |
| <a id="r36"></a>36 | RIPE NCC, RIPEstat, looking glass data for 193.0.0.0/21, December 31, 2026, 02:40 UTC [link](https://stat.ripe.net/data/looking-glass/data.json?resource=193.0.0.0/21) | `read` |
| <a id="r37"></a>37 | Vincent J. Bono, "7007 Explanation and Apology", NANOG mailing list, April 26, 1997 [link](https://archive.nanog.org/mailinglist/mailarchives/old_archive/1997-04/msg00444.html) | `read` |
| <a id="r38"></a>38 | RIPE NCC, "YouTube Hijacking: A RIPE NCC RIS case study", March 17, 2008 [link](https://www.ripe.net/publications/news/youtube-hijacking-a-ripe-ncc-ris-case-study/) | `read` |
| <a id="r39"></a>39 | Cloudflare, "How Verizon and a BGP Optimizer Knocked Large Parts of the Internet Offline Today", June 24, 2019 [link](https://blog.cloudflare.com/how-verizon-and-a-bgp-optimizer-knocked-large-parts-of-the-internet-offline-today/) | `read` |
| <a id="r40"></a>40 | Cloudflare, "The deep-dive into how Verizon and a BGP Optimizer Knocked Large Parts of the Internet Offline Monday", June 26, 2019 [link](https://blog.cloudflare.com/the-deep-dive-into-how-verizon-and-a-bgp-optimizer-knocked-large-parts-of-the-internet-offline-monday/) | `read` |
| <a id="r41"></a>41 | The Register, "BGP super-blunder", June 24, 2019, with the statements of Verizon and DQE [link](https://www.theregister.com/2019/06/24/verizon_bgp_misconfiguration_cloudflare/) | `read` |
| <a id="r42"></a>42 | Noction, "Incident response", June 26, 2019 [link](https://www.noction.com/news/incident-response) | `read` |
| <a id="r43"></a>43 | RFC 9774, "Deprecation of AS_SET and AS_CONFED_SET in BGP", May 2025 [link](https://www.rfc-editor.org/rfc/rfc9774.txt) | `read` |
| <a id="r44"></a>44 | Meta, "More details about the October 4 outage", October 5, 2021 [link](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/) | `read` |
| <a id="r45"></a>45 | Juniper, "Understanding BGP Path Selection", Junos OS documentation, opened December 31, 2026 [link](https://www.juniper.net/documentation/us/en/software/junos/vpn-l2/bgp/topics/concept/routing-protocols-address-representation.html) | `read` |
| <a id="r46"></a>46 | RFC 4264, "BGP Wedgies", November 2005 [link](https://www.rfc-editor.org/rfc/rfc4264.txt) | `read` |
| <a id="r47"></a>47 | Teixeira, Shaikh, Griffin, Rexford, "Dynamics of Hot-Potato Routing in IP Networks", SIGMETRICS 2004 [link](https://www.cs.princeton.edu/~jrex/papers/sigmetrics04.pdf) | `read` |
| <a id="r48"></a>48 | CNET, "How Pakistan knocked YouTube offline", February 2008 [link](https://www.cnet.com/culture/how-pakistan-knocked-youtube-offline-and-how-to-make-sure-it-never-happens-again/) | `read` |
