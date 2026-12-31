<!-- NW-11.47 | deep | L -->
# DNS Resolution
`NW-11.47` [Networking](../../README.md) › Network Protocols › DNS · about 79 minutes

People type names, computers need numbers. DNS, the Domain Name System, turns one into the other, for every page, message and app, usually before you notice. Nobody owns the whole directory, and no computer has a copy of it. After this page you can follow a name from the first question to the address, read the bytes, say why a change is seen late, tell a broken directory from a broken server, and run a small resolver of your own.

**Needs**: [UDP](../../udp-quic/udp/README.md). **Leads to**: [DNS Record Types](../dns-record-types/README.md), [DNS TTL & Propagation](../dns-ttl-propagation/README.md), [DNSSEC & Encrypted DNS](../dnssec-encrypted-dns/README.md), [DNS Lookups (dig)](../../network-troubleshooting/dns-lookups/README.md), [Global Load Balancing (GeoDNS, Anycast)](../../load-balancing/global-load-balancing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Night Porter's Telephone</a></td><td>How somebody who knows nothing finds anybody in four minutes</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Notebook</a></td><td>Why one porter can serve a full house, and why he is sometimes wrong</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Jokers & Dead Telephones</a></td><td>How one false call sends everybody astray, and how a whole town vanishes</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Domain Name System</a></td><td>The same four minutes in a quarter of a second</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Names -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Names</h3>
    <h8>Who owns which part</h8></td>
    <td nowrap><code>NA-05</code></td><td><a href="#na-05">Domain Names & Zones</a></td><td>Why photos.example has an owner and www.photos.example only a line</td></tr>
    <tr><td nowrap><code>NA-06</code></td><td><a href="#na-06">Root, TLD & Authoritative Servers</a></td><td>Who runs the offices, and how much each of them has to know</td></tr>
    <tr><td nowrap><code>NA-07</code></td><td><a href="#na-07">Record Types</a></td><td>The six kinds of lines that a resolver meets on its way</td></tr>
    <!-- Resolvers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Resolvers</h3>
    <h8>Who walks</h8></td>
    <td nowrap><code>RE-08</code></td><td><a href="#re-08">Recursive Resolvers</a></td><td>Whose Florin you ask, and what changes with another one</td></tr>
    <tr><td nowrap><code>RE-09</code></td><td><a href="#re-09">Stub Resolver</a></td><td>What your program does while it waits, and why it waits 5 seconds</td></tr>
    <tr><td nowrap><code>RE-10</code></td><td><a href="#re-10">Client-Side DNS Caches</a></td><td>Three notebooks between you and the truth, each with its own rule</td></tr>
    <!-- Caching -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Caching</h3>
    <h8>How long a line is good</h8></td>
    <td nowrap><code>CA-11</code></td><td><a href="#ca-11">TTL & Cache Hit Rate</a></td><td>How many questions a longer TTL saves, by formula and by count</td></tr>
    <tr><td nowrap><code>CA-12</code></td><td><a href="#ca-12">Negative Caching (NXDOMAIN)</a></td><td>Why a new name stays invisible for a while, and only for those who asked too early</td></tr>
    <tr><td nowrap><code>CA-13</code></td><td><a href="#ca-13">Reading an Answer with dig</a></td><td>What a real resolver says, line by line</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 31 minutes</td></tr>
    <!-- The Walk -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Walk</h3>
    <h8>From the root down</h8></td>
    <td nowrap><code>WA-14</code></td><td><a href="#wa-14">Iterative Resolution</a></td><td>The first lookup in 242 ms, step by step, and the second in 2</td></tr>
    <tr><td nowrap><code>WA-15</code></td><td><a href="#wa-15">Delegation & Glue</a></td><td>How to find a name server whose name lies inside its own zone</td></tr>
    <tr><td nowrap><code>WA-16</code></td><td><a href="#wa-16">CNAME Chains</a></td><td>What one more name costs, and why the walk starts again</td></tr>
    <tr><td nowrap><code>WA-17</code></td><td><a href="#wa-17">Name Server Selection</a></td><td>Why a second name server nearby doesn't make every answer faster</td></tr>
    <tr><td nowrap><code>WA-18</code></td><td><a href="#wa-18">Root Servers & Query Name Minimization</a></td><td>Thirteen names, two thousand machines, and how much the capital has to know</td></tr>
    <!-- Messages -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Messages</h3>
    <h8>Bytes on the wire</h8></td>
    <td nowrap><code>ME-19</code></td><td><a href="#me-19">DNS Message Format</a></td><td>The question of 36 bytes and its answer of 52, byte by byte</td></tr>
    <tr><td nowrap><code>ME-20</code></td><td><a href="#me-20">Compression Pointers</a></td><td>Two bits that save 18 bytes, and how they hung many a parser</td></tr>
    <tr><td nowrap><code>ME-21</code></td><td><a href="#me-21">Size Limits, EDNS & TCP Fallback</a></td><td>What happens when the answer doesn't fit into one packet</td></tr>
    <!-- Failures -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failures</h3>
    <h8>What goes wrong</h8></td>
    <td nowrap><code>FA-22</code></td><td><a href="#fa-22">Search Domains & ndots</a></td><td>Why one outside name costs a pod eight queries, or ten</td></tr>
    <tr><td nowrap><code>FA-23</code></td><td><a href="#fa-23">DNS Cache Poisoning</a></td><td>From one second to sixteen hours: what 16 more random bits are worth</td></tr>
    <tr><td nowrap><code>FA-24</code></td><td><a href="#fa-24">Random Subdomain Attacks</a></td><td>Questions that no notebook can answer</td></tr>
    <tr><td nowrap><code>FA-25</code></td><td><a href="#fa-25">Resolver Retry Storms</a></td><td>Why the number of questions explodes at the moment when nobody can answer</td></tr>
    <tr><td nowrap><code>FA-26</code></td><td><a href="#fa-26">Prefetch & Serve Stale</a></td><td>Two ways to answer before asking, and when an old answer is worse than none</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three days on which names led nowhere</h8></td>
    <td nowrap><code>RC-27</code></td><td><a href="#rc-27">Dyn: The Register Under Siege (2016)</a></td><td>How cameras took Twitter and Spotify off the map</td></tr>
    <tr><td nowrap><code>RC-28</code></td><td><a href="#rc-28">AWS: An Empty Answer (2025)</a></td><td>What clients do with a name that exists and has no address</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">1.1.1.1: The Order of Two Records (2026)</a></td><td>How a change that saved memory made correct answers unreadable</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 17 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps in Python</h8></td>
    <td nowrap><code>BY-30</code></td><td><a href="#by-30">One Message by Hand</a></td><td>29 lines that write the question of 36 bytes</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">A Register for One Town</a></td><td>A name server that answers, refers and says no</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">The Walk</a></td><td>Three servers, and a porter who starts with one address</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">The Notebook</a></td><td>Yes, no and failures with an end, and one call for a hundred guests</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Break It: The Joker</a></td><td>How counting numbers up gives the notebook away, and a real walk</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Exercises</a></td><td>From reading bytes to an old note that's better than none</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-36</code></td><td><a href="#rf-36">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Header Flags & Codes</a></td><td>What the second pair of bytes says, and what to do about it</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Glossary</a></td><td>The words of the trade in one line each</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A hostel late in the evening. No computer needed.

<a id="id-01"></a>
## `ID-01` A Night Porter's Telephone
<!-- The Idea | A scene | How somebody who knows nothing finds anybody in four minutes -->
It's four minutes to ten in the evening. Asta has missed her last train and stands at the desk of a hostel in a foreign city. She has one question: "Where does Zoran live, the violin maker in Oldtown, in the province of Lipa?"

Florin, the night porter, has never heard of Zoran. He doesn't know Oldtown either. But he knows one telephone number by heart: that of the capital.

![A hostel at night. Asta asks where Zoran lives, the violin maker in Oldtown, in Lipa. Florin has no idea, but knows whom to ask. On his desk lies an empty notebook, and he knows the number of the capital by heart](./figures/scene.svg)
*Figure 1: Florin has an empty notebook and a single number in his head. That's enough to find anybody in the country.*

He leaves his question, hangs up, and the office calls back:

1. **The capital**, after 10 seconds: "We don't know any Zoran. But Lipa has its own office. Its number is 2."
2. **Lipa**, after 30 seconds: "We don't know him either. But Oldtown has its own register. Its number is 53."
3. **Oldtown**, after 3 minutes and 20 seconds: "Zoran? Mill Lane 12. That's good for two hours."

![Four pictures. The capital gives Florin the number of Lipa. Lipa gives him the number of Oldtown. The register in Oldtown says Mill Lane 12, good for two hours. Florin tells Asta. His notebook has three lines now](./figures/calls.svg)
*Figure 2: Each office knows only who knows more. The last one knows the answer.*

It's ten o'clock. The three calls took four minutes, and Asta's own question and its answer two more seconds. She asked one person. He asked three.

Look at what nobody has: a book with everybody in it. The capital has a short list of provinces. Lipa has a list of its towns. Only Oldtown knows who lives in Oldtown, and only Oldtown has to write something down when somebody moves. That's why the capital can stay small, however many people the country has.

![An old telephone exchange in a museum: a wooden cabinet with rows of sockets, a shelf with two rows of plugs, and two black telephones](./figures/village-exchange.jpg)
*Figure 3: The telephone exchange in the post museum of Nagyvázsony, Hungary. Look at the rows of small sockets: a village had one person who sat here and found the right line for everybody else. Photo: TricksterWildcat, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Telephone_exchange_at_Nagyv%C3%A1zsony_post_museum_2.jpg). Scaled down.*

<a id="id-02"></a>
## `ID-02` The Notebook
<!-- The Idea |  | Why one porter can serve a full house, and why he is sometimes wrong -->
Florin writes everything down, and next to each line when it's over. Zoran's address came at ten and is good for two hours, so he writes: midnight. Ten minutes later Tobiah comes in and asks for the same Zoran. One glance, two seconds.

Then somebody asks for Vesna, the bookbinder in Oldtown. She isn't in the notebook, but the number of Oldtown is. One call instead of three. The capital hears nothing of it. Her address came at twelve past ten, so it's over at twelve past midnight: each line counts from its own call, and so does each porter in each hostel.

And somebody asks for Mirko in Oldtown. "We have no Mirko", says the register. That's an answer too, and Florin notes it: nobody of that name, over at 10:40. The next one who asks for Mirko gets a quick no.

![Three pictures. Tobiah asks for Zoran and gets the answer from the notebook. For Vesna Florin calls only Oldtown, because its number is in the notebook. For Mirko the register says that it has nobody of that name, and Florin writes that down as well](./figures/notebook.svg)
*Figure 4: Three kinds of lines: an address, the number of an office, and a "nobody".*

The notebook has a price. At eleven Zoran moves to number 30 and tells the register at once. Florin hears nothing. Until midnight he sends people to number 12, with the best intentions. It's the same with a no: had Mirko moved to Oldtown at 10:20, Florin would have denied him for twenty minutes more.

![Three pictures. At eleven Zoran tells the register that he lives at 30 now. At half past eleven Florin still says 12, because his note runs until midnight. At ten past twelve the note is over, he calls again and says 30](./figures/moved.svg)
*Figure 5: Nobody made a mistake. The old address simply lives on until the end that Oldtown itself has given it.*

The register can choose. "Good for two hours" means few calls and slow changes. "Good for a minute" means that a move is known almost at once, and that Florin is on the telephone all night.

<a id="id-03"></a>
## `ID-03` Jokers & Dead Telephones
<!-- The Idea |  | How one false call sends everybody astray, and how a whole town vanishes -->
**The joker.** Florin asks, hangs up and waits for the call. Oldtown takes more than three minutes, and somebody uses them. The telephone rings: "Oldtown here. Zoran? Number 99, good until tomorrow night!" Florin writes it down. The real call comes a minute later, and he no longer needs it.

![Three pictures. Florin waits for the register to call back. A joker calls first and says number 99, good until tomorrow. From then on Florin sends every guest to number 99](./figures/joker.svg)
*Figure 6: One false call is enough. The notebook repeats it to everybody who asks.*

The cure: with each question Florin gives a secret word, and the line on which he wants to be called. Another word and another line every time. Whoever hasn't heard the question has to guess both.

![Three pictures. Florin asks to be called on line 7 with the word heron. The joker guesses pigeon and is ignored. The register says heron and Mill Lane 12, and that goes into the notebook](./figures/joker-cure.svg)
*Figure 7: The word doesn't make the joker impossible. It makes him guess, again and again.*

**The dead telephone.** Another night the register's telephone is broken. Zoran's lamp is on and his door is open. But the notes in the city run out one by one, and then nobody finds Oldtown any more: not Zoran, not Vesna, not the fire station. Nothing is wrong with any house there.

![Three pictures. Florin gets no answer from Oldtown and his note is over. Zoran sits at home and wonders why it's so quiet. The cure: Florin gives the old address if nobody answers, and Oldtown has a second register in another town](./figures/dead.svg)
*Figure 8: A town whose register is silent has disappeared, although all its houses stand. Two things help: a second register far away, and an old note when there's nothing better.*

<a id="id-04"></a>
## `ID-04` Domain Name System
<!-- The Idea |  | The same four minutes in a quarter of a second -->
Your devices do this all day. You type `www.photos.example`. That's a name, and computers find each other by numbers, the IP addresses. So your laptop asks a computer that does nothing but find addresses for others: a **resolver**. Usually your internet provider runs it, or a company such as Google or Cloudflare.

The resolver is Florin. It knows the way to the top by heart, and reads the name from the right, from the largest part to the smallest: `example` is the province, `photos` the town, `www` the person.

![Your laptop asks the resolver one question. The resolver asks three servers, one after the other: the root, which is the capital, the servers of example, which are Lipa, and the server of photos.example, Oldtown's register](./figures/computer.svg)
*Figure 9: The laptop has one question and gets one answer. The walking is done by the resolver.*

Mill Lane 12 has a real form too: the address 198.51.100.80. Vesna is `api.photos.example`, another line in the same register. The joker's number 99 is 203.0.113.99. The secret word is a random number in each question, and the line a random one of about 64,000 doors of the resolver, called ports.

The times are those of the scene, with thousandths of a second (milliseconds, ms) instead of seconds: 10 ms, 30 ms, 200 ms, and 2 ms between laptop and resolver. Together 242 ms, a quarter of a second. The second time it's 2 ms.

| Word | In the scene | What it means |
|---|---|---|
| Domain name | Zoran, Oldtown, Lipa | a name in parts, read from the right, from the largest part to the smallest |
| IP address | Mill Lane 12 | the number by which computers find each other |
| Resolver | Florin | a computer that finds addresses for many others, and remembers them |
| Root | the capital | the computers at the top. They know who is responsible for `com`, `org` and the other endings |
| Name server | an office or a register | a computer that answers for its own part of the names |
| Record | one line of the register | a fact about a name, for example its address |
| Cache | the notebook | a place for answers that will be needed again |
| Time to live, TTL | "good for two hours" | how long an answer may be repeated without asking again |
| Cache poisoning | the joker's call | a false answer that gets into the notebook |

**Where the picture stops being true.** Oldtown takes long because somebody has to walk to a shelf. A name server finds its line in millionths of a second. What takes 200 ms is the way to another continent and back. The calls run a thousand times faster than in the scene, the notes only 24 times: the two hours are really five minutes. There isn't one Florin but a great many of them, each with a notebook of its own, so a move is noticed here now and there later. And the laptop often keeps a small notebook too.

**Where you've met it.** "Server not found" and "DNS_PROBE_FINISHED_NXDOMAIN" in a browser are Florin's "nobody of that name". When a company moves its website and says "it can take up to a day until everybody sees it", it's talking about notebooks. And when many large sites disappear in the same minute, it's worth asking whether they shared a register.

**In one breath.** Nobody has the whole directory: everybody knows who knows more, so a resolver asks its way down from the top. It keeps each answer for as long as the owner allows, which makes the next question a hundred times faster, and sometimes wrong for a while. If the owner's name servers fall silent, the notebooks carry the name a little longer, and then it's gone, although nothing is wrong with the website.

One thing to know before you try it: names ending in `.example` are reserved for explanations like this one. The real root doesn't know them, so the internet's answer for `www.photos.example` is "nobody of that name".

How does a computer say all this, who runs the offices, and what do you set if one of the names is yours?

# Level 2: How it works
The hostel's porter now serves a whole city. He doesn't telephone for every guest: he looks into his notebook first, and only asks for what isn't there. The words for it:

- A **server** is a computer, or a program on it, that waits for questions from others and answers them. The one that asks is the **client**.
- A **query** is a question to a name server or resolver, a **response** the answer. Both are small messages, usually one **packet** each, a single parcel of data on its way through the network. They're sent over [UDP](../../udp-quic/udp/README.md): the sender throws the packet into the network and has to ask again itself if nothing comes back.
- A **record** has a name, a type, a TTL in seconds and a value: `www.photos.example. 300 IN A 198.51.100.80`. The type `A` means "IPv4 address", the older and still common kind: four numbers with dots. `IN` stands for "internet" and is always the same.
- A **zone** is the part of the names that one owner administers, like Oldtown.
- **Kubernetes** is a system that runs programs on many machines at once, a **cluster**. It has a resolver of its own for them.

```mermaid
flowchart LR
    P["Program<br/>needs an address"] --> S["Stub resolver<br/>in the operating<br/>system"]
    S -->|"one query,<br/>'do it for me'"| R["Resolver<br/>with the cache"]
    R -->|"1"| A["Root"]
    R -->|"2"| B["Servers of<br/>example"]
    R -->|"3"| C["Servers of<br/>photos.example"]
```
*Figure 10: Two kinds of questions. The left one says "bring me the answer", the three on the right say "tell me what you know".*

The way of one lookup:

1. The browser calls a function of the operating system: "address of `www.photos.example`?"
2. The **stub resolver**, a few lines of code in every device, sends one query to the resolver that's set for this network. (Many browsers can also ask a resolver of their own choice, encrypted over HTTPS. Then the resolver of the network and its rules play no part. That's the subject of [DNSSEC & Encrypted DNS](../dnssec-encrypted-dns/README.md).)
3. The resolver looks into its cache. If the answer is there and still good, it goes back at once. In a busy resolver that's the normal case.
4. Otherwise it asks the root, then the servers of `example`, then those of `photos.example`. If it knows one of the lower ones already, it starts there.
5. It stores what it has learned, each piece with its own TTL, and answers the stub resolver.
6. The browser connects to 198.51.100.80. From here on DNS has no part in it.

## Reference lookup
| Parameter | Value | Origin |
|---|---|---|
| Name | `www.photos.example`, address 198.51.100.80 | set |
| Asta's laptop | 192.0.2.10, in São Paulo | set |
| Resolver (Florin) | 192.0.2.53, 2 ms from the laptop | set |
| Root (the capital) | 203.0.113.1, 10 ms from the resolver | set |
| Servers of `example` (Lipa) | 203.0.113.2, 30 ms | set |
| Server of `photos.example` (Oldtown) | 198.51.100.53, in Frankfurt, 200 ms | set |
| TTL of the address | 300 s | set |
| TTL of the entry in the root zone, and in `example` | 172,800 s (2 days), 86,400 s (1 day) | set, the first as in the real root zone [[12]](#r12) |
| TTL of a "no such name" | 60 s | set |
| First lookup | 2 + 10 + 30 + 200 = 242 ms | **calc** |
| Second lookup | 2 ms | **calc** |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. All times are there and back.

The first visit to the page then goes on: 200 ms to open the connection, 200 ms for the encryption, 200 ms for the request itself. So the name costs 242 of 842 ms, 29 % (**calc**), and after that almost nothing.

<a id="na-05"></a>
## `NA-05` Domain Names & Zones
<!-- Names | Who owns which part | Why photos.example has an owner and www.photos.example only a line -->
Asta said "Zoran in Oldtown, in Lipa": the smallest part first. Domain names do the same. The parts between the dots are called **labels**, and the tree has its root at the right end. Written in full, a name ends with a dot: `www.photos.example.` Behind that dot stands the root, whose own name is empty.

![A tree. At the top the root, below it com, example and org. Below example are photos and market, below photos are www, api and shop. The way root, example, photos, www is marked](./figures/tree.svg)
*Figure 11: Each step to the left is a step down. The marked way is the walk of the resolver.*

- A **label** has 1 to 63 bytes, a whole name at most 255, the length bytes included. Capital and small letters are the same name. [[2]](#r2)
- A **domain** is a name and everything below it. A **zone** is the part of it that's kept in one register. `example` hands `photos.example` over to somebody else, and there its zone ends. This handing over is called **delegation**.
- `www.photos.example` isn't a zone of its own. It's a line in the zone `photos.example`, and its owner can add `api` or `shop` without asking anybody.

A zone as its owner writes it:

```text
$ORIGIN photos.example.
@     86400  IN SOA   ns.photos.example. admin.photos.example. (
                      7        ; serial number, one more with each change
                      7200     ; the second server asks for news every 2 hours
                      900      ; and tries again after 15 minutes
                      604800   ; without news it gives up after 7 days
                      60 )     ; how long a "no such name" is good
@     86400  IN NS    ns.photos.example.
@     86400  IN NS    ns2.other.example.
ns    86400  IN A     198.51.100.53
www   300    IN A     198.51.100.80
api   300    IN A     198.51.100.81
shop  300    IN CNAME www.photos.example.
```

`@` stands for the zone's own name. The accident that happens most often here is a missing dot: `CNAME www.photos.example` without the last dot becomes `www.photos.example.photos.example.`

<a id="na-06"></a>
## `NA-06` Root, TLD & Authoritative Servers
<!-- Names |  | Who runs the offices, and how much each of them has to know -->
There are three kinds of offices, and they're the same kind of program with different lists.

| Office | Knows | Size |
|---|---|---|
| **Root** | who is responsible for `com`, `org`, `de` ... (and on this page for `example`) | 1,435 endings, a file of 2.2 MB [[12]](#r12) |
| **TLD**, top-level domain | who is responsible for each domain below its ending | from a few names to many millions |
| **Authoritative server** of a domain | the records themselves | often a few dozen lines |

"Authoritative" means: this server answers from its own register, not from a notebook. Root and TLD servers are authoritative too, for their own short facts.

- **Whoever owns a domain needs at least two name servers**, in different networks, best also with different companies. If all are silent, the domain is gone, as Oldtown was. [Dyn, 2016](#rc-27) shows it.
- **Most owners don't run them.** A DNS provider does. The owner edits lines on a web page, or lets a program do it, and the provider copies them to its servers.
- **The second server gets a copy.** It compares the serial number of the SOA record, and fetches the zone again if it has grown. That's why a change with an old serial number stays on one server.

<a id="na-07"></a>
## `NA-07` Record Types
<!-- Names |  | The six kinds of lines that a resolver meets on its way -->
A register can hold more than addresses. For the walk of a resolver six types matter:

| Type | Says | In the example |
|---|---|---|
| `A` | the IPv4 address | `www` is 198.51.100.80 |
| `AAAA` | the IPv6 address, the newer and longer kind | asked at the same time as A, see [IPv4 & IPv6](../../ip-addressing/ipv4-ipv6/README.md) |
| `CNAME` | "this is only another name for ..." | `shop` is really `www.photos.example` |
| `NS` | who is responsible for a zone | `photos.example` is with `ns.photos.example` |
| `SOA` | the data sheet of the zone | serial number, and how long a "no" is good |
| `OPT` | nothing about a name. It travels with a message like a note on the envelope | "my mailbox takes answers of up to 1,232 bytes" |

All records of one name and one type belong together and are always sent as a set. The other types, for mail, for services and for proofs of ownership, belong to [DNS Record Types](../dns-record-types/README.md).

<a id="re-08"></a>
## `RE-08` Recursive Resolvers
<!-- Resolvers | Who walks | Whose Florin you ask, and what changes with another one -->
Asta could have made the three calls herself. But then nobody after her would have profited. The resolver is the place where thousands of people share one notebook. It's called **recursive** because it goes on asking until it has the answer.

| Resolver | Good | Bad |
|---|---|---|
| of your internet provider (the default) | close, often 2 to 10 ms (**typ**) | some answer a name that doesn't exist with an advertising page, or block names |
| public: 1.1.1.1 (Cloudflare), 8.8.8.8 (Google), 9.9.9.9 (Quad9) | many locations, the same everywhere | one company sees which names you ask for. If it fails, everything seems to fail |
| your own, for a company or a cluster | knows internal names, one place for rules and logs | you have to run it, and it must never be open to strangers |

- **An open resolver is a weapon.** If it answers anybody, criminals let it send large answers to a victim: [UDP](../../udp-quic/udp/README.md) shows the trick. So your own only answers its own network.
- **A resolver can be the single point of failure too.** On July 14, 2025 Cloudflare withdrew the addresses of 1.1.1.1 from the internet by a configuration error, for 62 minutes. For many of its users nearly every service seemed to be gone. [[34]](#r34) Set a second resolver, of another operator. What the device does with it is the next topic.
- **A resolver far away sends you far away.** Large sites answer with an address near the asker, and what they see is the resolver. [Global Load Balancing](../../load-balancing/global-load-balancing/README.md) owns that.

<a id="re-09"></a>
## `RE-09` Stub Resolver
<!-- Resolvers |  | What your program does while it waits, and why it waits 5 seconds -->
Asta doesn't telephone. She has one question, one porter, and patience. The code that plays her part is in every device. A program calls `getaddrinfo("www.photos.example")` and stands still until it returns.

On Linux it does this:

1. Look into `/etc/hosts`, a file with fixed names. Usually it comes first.
2. Read `/etc/resolv.conf`: which resolvers, which endings to try, which options.
3. Send two queries to the first resolver, for A and AAAA.
4. No answer after 5 seconds? Ask the next one in the list. After the last one, start again, twice through the list in all. [[14]](#r14)[[15]](#r15)

```text
nameserver 192.0.2.53
nameserver 192.0.2.54
options timeout:1 attempts:2
```

- **By default the second line isn't a load balancer.** glibc, the standard library of most Linux systems, asks the first one first. (`options rotate` spreads the queries over the list. Then a dead one still costs the time limit whenever its turn comes.) If the first is dead, every lookup of every program first waits out the time limit: 5 s by default, 1 s with this file. (**calc**: two dead resolvers cost 2 rounds × 2 resolvers × 5 s = 20 s by default, then the lookup fails. [[38]](#r38))
- **At most three `nameserver` lines count.** [[14]](#r14)
- **A shorter limit has a price.** If the resolver needs 1.2 s for a rare name on a bad day, `timeout:1` gives up just before the answer comes, and asks again.
- One lost packet costs the same 5 s as a dead resolver. In Kubernetes the operating system of the asking machine lost it by itself: [UDP](../../udp-quic/udp/README.md#rc-21) tells the case.

<a id="re-10"></a>
## `RE-10` Client-Side DNS Caches
<!-- Resolvers |  | Three notebooks between you and the truth, each with its own rule -->
Florin isn't the only one who takes notes. Between a program and the name server lie up to three caches.

![A row of four boxes: the program, for example a browser with 60 seconds or Java with 30, the system, the resolver with up to one day, and the name servers, which have the truth. A brace over the first three says that each may still hold the old address](./figures/caches.svg)
*Figure 12: A change is only seen when every notebook on the way has let go of the old line.*

| Cache | Default | Remember |
|---|---|---|
| Chrome 149 | 60 s, also for shorter TTLs [[17]](#r17) | a TTL of 5 s doesn't reach a browser |
| Java 26 | 30 s for an address [[37]](#r37), 10 s for a "no" [[16]](#r16) | the TTL isn't looked at |
| macOS | the TTL [[45]](#r45) | `sudo killall -HUP mDNSResponder` empties it |
| glibc on Linux | none | each connection of a program without its own cache is a new query, unless systemd-resolved runs beside it: that one caches by default [[46]](#r46) |
| Unbound, a resolver | the TTL, at most 1 day [[18]](#r18) | longer TTLs are cut |
| CoreDNS, the resolver inside most Kubernetes clusters | the TTL, at most 30 s: the standard settings say `cache 30` [[41]](#r41) | with `cache` and no number: at most 1 hour, a "no" at most 30 minutes [[22]](#r22) |

**The longest-lived copy isn't in any cache.** A program that opened its connection yesterday goes on using yesterday's address. It asks DNS again only when it connects again. After a move the old server therefore gets visitors long after the TTL is over, and has to be kept alive until they are gone.

<a id="ca-11"></a>
## `CA-11` TTL & Cache Hit Rate
<!-- Caching | How long a line is good | How many questions a longer TTL saves, by formula and by count -->
The register decides whether Florin calls once a night or once a minute. How much does that save?

Say a name is asked `r` times a second, and an answer is good for `T` seconds. One lookup fetches it. While it's good, r × T more people ask, and all of them are served from the cache. Then it's over, and the next one causes a new lookup. So the guests come in groups: one who causes a question, and r × T who don't. Together 1 + r × T. The share that's served from the cache is called the **hit rate**:

**hit rate = r × T / (1 + r × T)**

By hand for a name that's asked once in 10 s, with T = 300 s: r × T = 0.1 × 300 = 30, and 30 / 31 = 96.8 %. A day has 8,640 such guests, in groups of 31: 279 questions.

![Three curves of the share answered from the cache against the TTL on a logarithmic axis. A name asked ten times a second is above 90 percent from a TTL of 1 second. One asked once in 10 seconds reaches 96.8 percent at 300 seconds. One asked once an hour needs a day for 96 percent. Counted dots lie on the curves](./figures/hitrate.svg)
*Figure 13: For a busy name 60 seconds are as good as a day. For a rare one even an hour saves only half. Curves from the formula, dots counted by hitrate.py with guests who come at random moments.*

| TTL | Name asked once in 10 s: questions a day from this resolver | After a change some still see the old address for up to |
|---:|---:|---|
| 5 s | 5,760 | 5 s |
| 60 s | 1,234 | 1 minute |
| 300 s | 279 | 5 minutes |
| 3,600 s | 24 | 1 hour |
| 86,400 s | 1 | 1 day |

- **300 s for addresses that may have to move in a hurry, an hour or more for those that don't.** For a busy name 60 s or 300 s makes hardly any difference to users. For the name asked once in 10 s, 300 s means that 3.2 % of the guests wait for a walk instead of 14.3 %. The price is the same for both: up to four minutes more with a wrong address after a move.
- **A TTL of 0** means: use it for this one question and don't keep it. [[2]](#r2) **A TTL of a week** is allowed too, but many resolvers cut it, Unbound to one day. [[18]](#r18)
- **A day for the names of the name servers.** They're needed for every other name of the zone.
- **Before a planned move** make the TTL short, and wait until the old one has run out everywhere. The single steps belong to [DNS TTL & Propagation](../dns-ttl-propagation/README.md).
- A study at MIT found the same in real traffic: 80 to 86 % of lookups came from a cache, and address TTLs of a few hundred seconds cost little. The delegations are what has to be kept. [[24]](#r24)

The formula has a condition: random moments, one shared cache. Two hundred servers that each have an own cache ask two hundred times as often.

<a id="ca-12"></a>
## `CA-12` Negative Caching (NXDOMAIN)
<!-- Caching |  | Why a new name stays invisible for a while, and only for those who asked too early -->
"We have no Mirko" is worth a line in the notebook. Otherwise every typing error in the world would go all the way to a register, each time.

There are two kinds of no, and they mean different things:

| Answer | Means | Example |
|---|---|---|
| **NXDOMAIN**, code 3 | the name doesn't exist, and nothing below it [[35]](#r35) | `mirko.photos.example` |
| **NODATA**, code 0 with an empty list | the name exists, but has no record of this type | `www` has no AAAA record |

How long is a no good? There's no record that could carry a TTL. So the server sends the zone's SOA record along, and the smaller of two numbers counts: the TTL of that record, and the last number in it, called MINIMUM. [[3]](#r3) In the zone file above that's `60`, with the note "how long a no such name is good". The standard calls one to three hours sensible and more than a day a problem. [[3]](#r3)

**The trap.** You set up a new name, open the page a minute too early, and get "not found". Now your resolver has written down the no. You add the record, and it still says no, while your colleague with another resolver sees the page. Nothing is broken. Wait for the SOA time, and next time create the record first and look afterwards.

<a id="ca-13"></a>
## `CA-13` Reading an Answer with dig
<!-- Caching |  | What a real resolver says, line by line -->
You can ask Florin directly. `dig` is a program that sends one query and prints the answer. This one went to 1.1.1.1 on December 30, 2026 (shortened):

```text
$ dig @1.1.1.1 www.iana.org A
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 22569
;; flags: qr rd ra ad; QUERY: 1, ANSWER: 3, AUTHORITY: 0, ADDITIONAL: 1
;; ANSWER SECTION:
www.iana.org.                     2694  IN  CNAME  www.iana.org.cdn.cloudflare.net.
www.iana.org.cdn.cloudflare.net.    74  IN  A      104.18.24.232
www.iana.org.cdn.cloudflare.net.    74  IN  A      104.18.25.232
;; Query time: 16 msec
;; MSG SIZE  rcvd: 118
```

- **status: NOERROR**: the question was answered. `NXDOMAIN` would mean "no such name", `SERVFAIL` "I couldn't find out".
- **flags**: `rd` = the client wanted the full service, `ra` = this server offers it, `ad` = the owner has sealed the records with a digital signature, and the resolver has checked the seal ([DNSSEC](../dnssec-encrypted-dns/README.md)). There's no `aa`, "from the owner", so this comes from a resolver.
- **2694**: the seconds that are left. The owner gives 3,600, as the walk in [Break It: The Joker](#by-34) shows. So this line has been in the notebook for 906 s.
- **CNAME**: the name is only a second name. The addresses belong to the real one, with a much shorter TTL.
- **Two addresses**: the client takes one, and has the other if the first doesn't answer.

How to go on from here when something is wrong is the subject of [DNS Lookups (dig)](../../network-troubleshooting/dns-lookups/README.md).

What exactly travels, how does a resolver find a server whose name it would have to look up first, and what stops the joker?

# Level 3: Under the hood
Asta's evening again, with bytes instead of words. The parts and times are those of the [reference lookup](#reference-lookup). What an engineer needs in addition:

| Setting of a resolver | Value | Origin |
|---|---|---|
| Unbound: time limit for a server it doesn't know yet | 376 ms | [[19]](#r19) |
| Unbound: servers it treats as equally fast | all within 400 ms of the fastest | [[19]](#r19) |
| Unbound: how long it remembers a server's round trip | 15 minutes | [[19]](#r19) |
| Longest CNAME chain that Unbound follows | 11 restarts | release 1.24.2 [[20]](#r20) |
| Questions Unbound sends upstream for one client query, at most | 200 | release 1.24.2 [[20]](#r20) |
| Tries per server address before it counts as silent | 3 in all, at most, over UDP, and as many over TCP | RFC 9520 [[9]](#r9) |
| A failure is remembered for | at least 1 s, at most 5 minutes | RFC 9520 [[9]](#r9) |
| Expired answers | off in Unbound by default, then for 1 day | [[18]](#r18) |

<a id="wa-14"></a>
## `WA-14` Iterative Resolution
<!-- The Walk | From the root down | The first lookup in 242 ms, step by step, and the second in 2 -->
Florin asks every office the same full question. Twice he hears "ask further down", the third time he gets the answer. The classic walk, shown here and built below, does exactly that: each server is asked for the address of `www.photos.example` and gives the best it has. Many resolvers today tell each office only as much of the name as it needs ([Query Name Minimization](#wa-18)). The referrals and the times stay the same.

![Slow motion in ten steps. The laptop asks the resolver, the resolver asks the root, the servers of example and the server of photos.example. After each answer one line is added to its book. 25 seconds later the same question is answered from the book](./figures/walk.svg)
*Figure 14: Each answer fills a line of the book, also those that aren't the final one. The times come from step 3 and 4 of the build.*

| Time | From → to | Message |
|---:|---|---|
| 0 ms | laptop → resolver | A of `www.photos.example`? Recursion desired |
| 1 ms | resolver → root | the same name, recursion not desired |
| 11 ms | root → resolver | no answer, but: `example NS ns.example`, and `ns.example A 203.0.113.2` |
| 11 ms | resolver → `ns.example` | the same question |
| 41 ms | `ns.example` → resolver | `photos.example NS ns.photos.example`, and its address 198.51.100.53 |
| 41 ms | resolver → `ns.photos.example` | the same question |
| 241 ms | `ns.photos.example` → resolver | `www.photos.example A 198.51.100.80`, TTL 300, marked "from the owner" |
| 242 ms | resolver → laptop | the address |
| + 25 s | laptop → resolver → laptop | the address again, with TTL 275, after 2 ms |

An answer that only points further down is a **referral**. Its list of answers is empty, and the pointer stands in the second list, "authority". That's how a resolver tells "ask there" from "there's nothing": a referral has NS records of a zone further down, a no has the SOA record of the zone itself.

**What the walk leaves in the book** is worth more than the answer. For the next 300 s `www` costs no question. For the next day every other name in `photos.example` costs one question instead of three. For two days no name under `example` needs the root (in Unbound for one day, since it cuts longer TTLs). So a busy resolver hardly ever starts at the top.

<a id="wa-15"></a>
## `WA-15` Delegation & Glue
<!-- The Walk |  | How to find a name server whose name lies inside its own zone -->
Lipa says "Oldtown has its own register". That's useless without the number. In DNS the pointer is a name: `photos.example` is served by `ns.photos.example`. And who knows the address of `ns.photos.example`? The server of `photos.example`. That's the one we're looking for.

![The servers of example give two records: photos.example NS ns.photos.example, which says who has the zone, and ns.photos.example A 198.51.100.53, the glue, which says where that is. Only with the second line can the server be reached](./figures/glue.svg)
*Figure 15: The parent zone breaks the circle. It keeps a copy of an address that belongs to its child.*

This copy is called **glue**. It's sent along in the third list, "additional". Two rules follow:

- **The parent isn't the owner.** NS records and glue stand in the parent and in the child, and nobody keeps them equal. If you move a name server and change only your own zone, resolvers that start at the parent still go to the old address. A name server that's named for a zone but doesn't know it is called a **lame delegation**.
- **Glue is only believed inside its own area** (the **bailiwick**). The servers of `example` may give an address for `ns.photos.example`, not for `www.bank.com`. Without this rule every server could add any address to the notebook. In October 2025 the makers of BIND, one of the most common name servers, reported that it had been "too lenient when accepting records from answers" and could take in forged ones. [[27]](#r27)

If the name server's name lies outside what the parent may speak for, for example `ns.other.net` for `photos.example`, there's no glue that could be believed. Then the resolver first has to do a second walk for that name, and that's one reason why a first lookup can take a second. A name elsewhere under the same ending, such as `ns2.other.example`, can come with an address (**sibling glue**): in the real walk of [Break It: The Joker](#by-34) the servers of `org` give the address of `ns.icann.org` for `iana.org`.

<a id="wa-16"></a>
## `WA-16` CNAME Chains
<!-- The Walk |  | What one more name costs, and why the walk starts again -->
"Zoran? He goes by Anton Weiss now. Lives in another province." A CNAME says: this is only another name, look for the real one. The resolver then begins again with the new name.

- **In the same zone it can be cheap.** A good server sends both lines at once. The toy below doesn't, and pays 482 instead of 242 ms.
- **In another zone it's a second walk.** `www.iana.org` leads to `www.iana.org.cdn.cloudflare.net`, from `org` to `net`. On December 30, 2026 that made six questions instead of three: 367 ms, and 379 ms more.
- **Each link has its own TTL**, so a chain in the cache can be half good. The resolver then keeps the good part and fetches the rest. Joining the two halves is where [1.1.1.1 stumbled in 2026](#rc-29).
- **A chain has an end.** Two names that point at each other would go round forever. Unbound gives up after 11 restarts. [[20]](#r20)
- **A name with a CNAME can have no other records**, so a zone's own name, such as `photos.example`, can't be one: it has SOA and NS. Providers have their own ways around it, a subject for [DNS Record Types](../dns-record-types/README.md).

<a id="wa-17"></a>
## `WA-17` Name Server Selection
<!-- The Walk |  | Why a second name server nearby doesn't make every answer faster -->
Oldtown has two registers, one next door, one across the sea. Which one does Florin call? The best guess is "the faster one". Real resolvers are more careful: if they always asked the fastest, they'd never notice that another has become faster, and a forger would know from where the answer must come.

Unbound picks at random among all servers whose round trip is within 400 ms of the fastest. [[19]](#r19) Give `photos.example` a second server in São Paulo, at 10 ms, beside the one in Frankfurt at 200 ms. Both are inside the band. So on average a question takes (10 + 200) / 2 = 105 ms, not 10 (**calc**).

- **The cure is one address in many places**, called [anycast](../../ip-addressing/unicast-multicast-anycast/README.md): several machines have the same address, and the network brings each packet to one that's near. That's how large DNS providers and the root do it.

![On the left resolvers in São Paulo and Berlin ask the same address, 198.51.100.53, and each reaches the machine near it, in São Paulo and Frankfurt. On the right the machine in São Paulo is gone, and the packets for the same address go to Frankfurt](./figures/anycast.svg)
*Figure 16: The resolver knows one address and doesn't notice that several machines have it. If one falls out, the network leads to the next.*

- **A silent server costs its time limit.** Unbound starts with 376 ms for a server it doesn't know. [[19]](#r19) It doubles the wait with each further loss, and soon takes another server.
- **With two servers of which one is dead**, about half of the first tries go to the dead one, until its bad mark is noted. After 15 minutes the mark is forgotten, and somebody pays again.

<a id="wa-18"></a>
## `WA-18` Root Servers & Query Name Minimization
<!-- The Walk |  | Thirteen names, two thousand machines, and how much the capital has to know -->
Florin knows one number by heart. A resolver carries a small file with thirteen: the names `a.root-servers.net` to `m.root-servers.net` and their addresses. [[13]](#r13) With the first contact it asks one of them for the current list. [[36]](#r36)

Thirteen names aren't thirteen machines. On December 30, 2026 the root consisted of 2,060 instances, run by 12 organizations. [[11]](#r11) Many machines share each address, and the network brings a packet to one nearby. A good place for one is where many networks meet.

![A black panel in a rack, seen from the side, with dozens of thin yellow cables plugged in, bundled and bent to the left](./figures/patch-panel.jpg)
*Figure 17: An optical patch panel of AMS-IX, an internet exchange in Amsterdam. Look at the yellow fibers and the small numbers on them. At an exchange many networks hand their traffic to each other in one place, so a name server there is close to all of them at once. Photo: Fabienne Serriere, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:AMS-IX_optical_patch_panel.jpg). Scaled down.*

**Why not thirty?** The list had to fit into one old answer of 512 bytes. Thirteen names and their IPv4 addresses need 12 + 5 + 31 + 12 × 15 + 13 × 16 = 436 bytes (**calc**: header, question, first NS record, twelve more with a pointer, thirteen addresses). Each further name needs 31. So 15 would still fit with 498 bytes, 16 wouldn't, and 13 leaves a little room. The official history says that moving all of them under `root-servers.net` made the names short enough for four more, J to M, in January 1997. It doesn't say why it wasn't six. [[47]](#r47) With an IPv6 address for each, 13 × 28 = 364 bytes more, it's 800 and no longer fits.

**What does the capital have to know?** Asta's full question tells it that somebody looks for Zoran, although it can only say "ask Lipa". With **query name minimization** the resolver asks the root only for `example`, and Lipa only for `photos.example`. [[8]](#r8) Unbound does this by default. [[18]](#r18) It costs no additional question in our walk, since each server can still give its referral. For a name with many parts inside one zone it would: so after at most 10 steps the full name is sent. [[8]](#r8)

<a id="me-19"></a>
## `ME-19` DNS Message Format
<!-- Messages | Bytes on the wire | The question of 36 bytes and its answer of 52, byte by byte -->
Question and answer have the same form: 12 bytes of header, the question, then three lists of records. The answer repeats the question, so that the asker can see what it belongs to.

![The 52 bytes of the answer in rows of 16. Number 1a2b, flags 8400, one question, one answer, no authority, no additional records. Then the name in three parts, kind and class. Then the answer: pointer c00c, kind A, class IN, 300 seconds, size 4, and the address c6336450](./figures/answer.svg)
*Figure 18: The first 36 bytes are the question again, with other flags. The 16 bytes after it are the news.*

The question, printed by step 1, and the answer, printed by step 2:

```text
$ python3 step1.py
  0  1a 2b 01 00 00 01 00 00 00 00 00 00 03 77 77 77  .+...........www
 16  06 70 68 6f 74 6f 73 07 65 78 61 6d 70 6c 65 00  .photos.example.
 32  00 01 00 01                                      ....
36 bytes: 12 header + 20 name + 4 kind and class
```

```text
$ python3 step2.py
  0  1a 2b 84 00 00 01 00 01 00 00 00 00 03 77 77 77  .+...........www
 16  06 70 68 6f 74 6f 73 07 65 78 61 6d 70 6c 65 00  .photos.example.
 32  00 01 00 01 c0 0c 00 01 00 01 00 00 01 2c 00 04  .............,..
 48  c6 33 64 50                                      .3dP
52 bytes: ('www.photos.example', 1, 300, '198.51.100.80')
mirko: code 3 good for 60 s
```

| Offset | Bytes | Means |
|---:|---|---|
| 0 | `1a 2b` | the number of the question. The answer has the same one |
| 2 | `01 00` → `84 00` | flags. In the question only "recursion desired" from the laptop. In the owner's answer: 8 = "I'm an answer", 4 = "from the owner" |
| 4 | `00 01` | one question |
| 6 | `00 00` → `00 01` | number of answers |
| 8, 10 | `00 00 00 00` | authority and additional: empty |
| 12 | `03 77 77 77` `06 …` `07 …` `00` | 3 letters `www`, 6 letters `photos`, 7 letters `example`, end. No dots |
| 32 | `00 01 00 01` | type A, class internet |
| 36 | `c0 0c` | the name of the record: "see offset 12" |
| 38 | `00 01 00 01` | type A, class internet |
| 42 | `00 00 01 2c` | TTL: 0x12c = 300 seconds |
| 46 | `00 04` | 4 bytes follow |
| 48 | `c6 33 64 50` | 198.51.100.80 |

The question of a laptop has the flag "recursion desired", 0x0100. Between the resolver and the name servers it's 0. (The answer above belongs to a question without it. That's why it reads 8400 and not 8500.)

<a id="me-20"></a>
## `ME-20` Compression Pointers
<!-- Messages |  | Two bits that save 18 bytes, and how they hung many a parser -->
The same name comes up again and again in one message. So a name may end with a pointer: two bytes that begin with the bits 11, and in the other 14 the place where the rest stands. `c0 0c` is 1100 0000 0000 1100: offset 12. Two bytes instead of 20.

A length byte can't be confused with it: labels have at most 63 letters, so a length begins with 00. That's the reason for the limit of 63. [[2]](#r2)

A real answer from 1.1.1.1 for `www.iana.org`, 107 bytes, December 30, 2026:

```text
  0  1a 2b 81 80 00 01 00 03 00 00 00 00 03 77 77 77
 16  04 69 61 6e 61 03 6f 72 67 00 00 01 00 01 c0 0c
 32  00 05 00 01 00 00 0d 0a 00 21 03 77 77 77 04 69
 48  61 6e 61 03 6f 72 67 03 63 64 6e 0a 63 6c 6f 75
 64  64 66 6c 61 72 65 03 6e 65 74 00 c0 2a 00 01 00
 80  01 00 00 00 26 00 04 68 12 18 e8 c0 2a 00 01 00
 96  01 00 00 00 26 00 04 68 12 19 e8
```

- At 30 `c0 0c`: the question's name. Type `00 05`, CNAME. TTL `0d 0a` = 3,338 s. Then 33 bytes with the real name, written out in full: its end, `cdn.cloudflare.net`, isn't in the message yet.
- At 75 and 91 `c0 2a`: "see offset 42", the start of that real name. Two addresses, 104.18.24.232 and 104.18.25.232, each good for `26` = 38 s.
- The same question 3 s later brought 3,318 and 18 s, 20 less instead of 3, and the two addresses in the other order. So another cache behind the same address had answered.

**The danger.** A pointer may point to a pointer. If it points to itself, a careless reader runs forever, from a single packet of a stranger. The toy only accepts pointers that go further back each time. Then the way must end.

<a id="me-21"></a>
## `ME-21` Size Limits, EDNS & TCP Fallback
<!-- Messages |  | What happens when the answer doesn't fit into one packet -->
An answer in one packet is fast, but a packet has a size. The first standard allowed 512 bytes. [[2]](#r2) That was enough for addresses, not for signatures.

- **EDNS** is the way out from 1999. The asker adds a record that isn't one, type OPT, with the size it can take. [[5]](#r5) Without options it costs 11 bytes: the answer above has 107 bytes without it, and 118 with it in [Reading an Answer](#ca-13).
- **1,232 bytes** is what 1.1.1.1 announced there. It fits through every IPv6 path without being cut into pieces, see [UDP](../../udp-quic/udp/README.md). RFC 9715 recommends at most 1,400. [[10]](#r10)
- **If it's still too long**, the server sends a shortened answer with the flag TC, "truncated". The asker repeats the question over TCP: one round trip for the connection, one for the question. With Frankfurt that's 200 + 200 + 200 = 600 instead of 200 ms (**calc**).
- **So port 53 has to be open for TCP too.** All general-purpose DNS software must support it since 2016. [[6]](#r6) A firewall that only lets UDP through works for years, until one answer grows.

<a id="fa-22"></a>
## `FA-22` Search Domains & ndots
<!-- Failures | What goes wrong | Why one outside name costs a pod eight queries, or ten -->
Imagine that Asta says only "Zoran", and Florin tries first "Zoran in this street", then "Zoran in this quarter", then "in this town". That's kind if she means a neighbor. If she means somebody abroad, it's three wasted calls.

Kubernetes sets this up for every **pod**, the smallest unit in which it runs a program. [[21]](#r21)

```text
nameserver 10.32.0.10
search shop.svc.cluster.local svc.cluster.local cluster.local
options ndots:5
```

`ndots:5` means: a name with fewer than five dots is first tried with each ending. `www.photos.example` has two. And each try asks twice, for A and AAAA:

```text
$ python3 ndots.py
1  A    www.photos.example.shop.svc.cluster.local.
2  AAAA www.photos.example.shop.svc.cluster.local.
3  A    www.photos.example.svc.cluster.local.
4  AAAA www.photos.example.svc.cluster.local.
5  A    www.photos.example.cluster.local.
6  AAAA www.photos.example.cluster.local.
7  A    www.photos.example.
8  AAAA www.photos.example.
with a fourth search domain of the machine: 10
ndots:2 or a dot at the end: 2 2
2,000 outside lookups a second without a cache in the program: 8,000 x 2 = 16,000 questions/s instead of 4,000
```

- **What people see**: outside calls are slow, the cluster's own are fine. The resolvers of the cluster are busy with answers that are nearly all NXDOMAIN. Six of eight here.
- **Why it's set like that**: so that `rates.shop.svc` finds a service of the cluster. It has two dots, and needs the endings.

| Cure | Saves | Doesn't help, or harms |
|---|---|---|
| a dot at the end: `www.photos.example.` | 6 of 8 queries | some programs and certificate checks don't like the dot |
| `ndots:2` for this pod | 6 of 8 for names with two dots or more | names such as `rates.shop.svc`: now tried outside first, 8 queries instead of 6 |
| keep connections open | nearly all, as nobody asks | the program has to notice when the address changes |
| a cache on each machine (NodeLocal DNSCache) [[23]](#r23) | the way to the resolver | the number of queries stays |

The sum in [exercise 5](#by-35) shows the second row.

<a id="fa-23"></a>
## `FA-23` DNS Cache Poisoning
<!-- Failures |  | From one second to sixteen hours: what 16 more random bits are worth -->
The joker calls before the register. In the network he doesn't even have to change his voice: with UDP the sender's address is just a field that anybody can fill in. The resolver can only check whether the answer fits the question.

![Time runs down. The joker asks the resolver for www. The resolver asks Frankfurt with the number 6699. The joker sends thousands of answers with other numbers. His guess 3,200 is 6699, it fits and is taken after 75 milliseconds. The true answer comes after 206](./figures/race.svg)
*Figure 19: Three of thousands of guesses. Number 3,200 happens to fit, and the true answer comes 131 ms too late. One race in 6.5 ends like this if only the number has to be guessed.*

What has to fit: the server's address and the question, which the joker knows, and the **number**, 16 bits, which he doesn't. The joker of this page sends 50,000 forged answers a second. During the 200 ms on the way to Frankfurt that's 10,000 shots at 65,536 numbers: 15.3 % for each race.

**The old comfort** was the TTL. If he loses, the true answer is in the cache for 300 s, and he can't try again. **In July 2008** the researcher Dan Kaminsky showed that this protects nobody. [[26]](#r26)[[39]](#r39) The joker asks for `aaa1.photos.example`, `aaa2.photos.example` and so on. Each is new, so each starts a race at once. And his forged answer doesn't give an address for `aaa1`. It gives a referral: "ask the name server for `photos.example`, at this address". That's inside the bailiwick. If one is taken, he owns the whole zone.

```text
$ python3 poison.py
50,000 answers/s of 118 bytes = 47 Mbit/s, 10,000 per race
number only:       15.3% per race, 6.5 races on average (counted), 6.6 (formula)
  one race per 300 s:   50 % after 21 minutes
  a new name each time: 50 % after 0.8 s
number and port:   1 in 422,786 per race
  one race per 300 s:   50 % after 2.8 years
  a new name each time: 50 % after 16 hours, 346 GB sent
```

![Chance of success against hours of attack on a logarithmic axis. With the number only 50 percent are reached after 0.8 seconds. With number and port after 16 hours](./figures/poison.svg)
*Figure 20: The same flood of 47 Mbit/s against two resolvers. Computed by poison.py, with a new name for each race and one question open at a time.*

**The cure of 2008** is Florin's "another line every time". The resolver sends each question from another random port. [[4]](#r4) Now 65,536 × 64,512 combinations have to be guessed, 4.2 billion.

- **Sixteen hours isn't never.** It's a flood that somebody notices: 346 GB of wrong answers. Unbound can count them and throw its cache away after 10 million, if you set `unwanted-reply-threshold`. By default it's off. [[18]](#r18)
- **Two more things to guess.** A resolver can mix capital and small letters at random, `wWw.PhoTos.eXamPle`, and only take an answer that repeats them exactly. Most name servers do. Each letter is one more bit, 16 for this name, but few for a short one such as `example`. **DNS cookies** put a random number of 64 bits into the OPT record of the question. That's far beyond guessing, but only helps if the name server sends it back. [[43]](#r43)[[44]](#r44)
- **It only holds if the numbers are really random and really there.** A NAT in front of the resolver that hands out ports in order takes the second 16 bits away. In October 2025 BIND had to repair its random numbers: an attacker could predict port and number under certain conditions. [[28]](#r28)
- **There are ways around the guessing.** If a long answer is cut into pieces on the way, only the first piece carries number and port, and a forged second piece has to guess neither. That's one more reason to keep answers small. [[10]](#r10) And in 2020 researchers found out the port first, by a side effect of the operating system, and then only had 16 bits to guess. [[42]](#r42)
- **It doesn't help against somebody who can read the traffic.** They see number and port. Against that signatures help, [DNSSEC](../dnssec-encrypted-dns/README.md).
- **With HTTPS the browser still notices**: the computer at 203.0.113.99 has no certificate, no proof that it is `www.photos.example`.

<a id="fa-24"></a>
## `FA-24` Random Subdomain Attacks
<!-- Failures |  | Questions that no notebook can answer -->
A notebook helps against a thousand guests who all want Zoran. It doesn't help against a thousand who each want somebody else who doesn't exist. Each of them costs a call to Oldtown.

That's the attack: `k3f9.photos.example`, `x07q.photos.example`, never the same name twice. 1,000 hijacked devices that ask their own resolvers 10 times a second make 10,000 questions a second (**calc**). No single device stands out, the senders are ordinary resolvers, and every question gets through to the owner's servers, with a hit rate of 0.

- **The "no" from [Negative Caching](#ca-12) is no protection.** It holds for one name.
- **A limit per zone in the resolver** protects the resolver and the owner, but honest questions for the same zone also fail (`ratelimit` in Unbound, marked as experimental). [[18]](#r18)
- **Signed zones can say "between `api` and `shop` there's nothing"** (NSEC). A resolver that uses this answers all names in the gap by itself. [[40]](#r40)
- **On the owner's side** help servers that answer a no without a database, and more capacity than the attacker has, spread over many places.

<a id="fa-25"></a>
## `FA-25` Resolver Retry Storms
<!-- Failures |  | Why the number of questions explodes at the moment when nobody can answer -->
While the register is silent, its telephone rings more than ever. Each guest whose name isn't in the book makes Florin call again, and he tries three times each.

In numbers, for one busy name in one resolver: asked 10 times a second, TTL 300 s. Normally one of 3,001 guests causes a question, 0.0033 a second. When nobody answers, nothing gets into the cache. If each guest tries for himself, three times, that's 30 a second. A good resolver lets all who come in the meantime wait for the same three tries. With the time limits of Unbound, each doubled, these last 0.376 + 0.752 + 1.504 = 2.6 s. After 0.1 s more the next guest comes, so it's 3 questions in 2.73 s, 1.1 a second.

```text
$ python3 outage.py
...
one name, asked 10 times a second, good for 300 s, 3 tries:
  while all is well:                  0.0033/s
  each guest tries for himself       30.0000/s, 9,003 times as many
  joined, failure kept 0 s            1.0981/s,   330 times as many
  joined, failure kept 1 s            0.8039/s,   241 times as many
  joined, failure kept 5 s            0.3880/s,   116 times as many
a name asked once in 10 s: 0.24/s, with the failure kept 5 s 0.17/s
```

That's for a single busy name. In a whole population many names are rare, and some notes are still good. In experiments with real resolvers and 90 % loss the load rose up to 8 times. [[25]](#r25) Dyn reported 10 to 20 times. [[29]](#r29)

- **The cache was the shield of the name servers**, and the outage takes it away. Whoever plans name servers for the normal rate has planned for the notebooks.
- **The cure sits in the resolver**: note the failure as well. Since 2023 the standard demands at least 1 s and at most 5 minutes, and at most 3 tries per server address. [[9]](#r9) In the table 5 s turn 330 into 116. For a name that's asked once in 10 s it saves little, 0.17 instead of 0.24 questions a second: most guests come when the note is already over.
- **One question for all who wait** saves the most, 330 instead of 9,003. If 100 guests want the same name at the same moment, Florin calls once. In the build this is a few lines, in general it's called [request coalescing](../../../system-design/cache-operations/cache-stampede/README.md).

<a id="fa-26"></a>
## `FA-26` Prefetch & Serve Stale
<!-- Failures |  | Two ways to answer before asking, and when an old answer is worse than none -->
"He used to live at 12. Try it." Until 2020 a resolver had to throw an expired answer away. Since then it may use it if the owner can't be reached. [[7]](#r7)

![Share of resolvers that still know a busy name against the hours since the last name server fell silent. With a TTL of a day 96 percent after one hour. With an hour 50 percent after 30 minutes and none after one hour. With 5 minutes none after five minutes](./figures/outage.svg)
*Figure 21: Without old answers the TTL decides how long a dead zone lives on. For names that are always in the cache, whose notes have any age. Computed by outage.py's formula.*

- **Serve stale**: ask the owner first. If no answer has come after 1.8 s, give the old one, with a TTL of 30 s. Keep it for 1 to 3 days at most. [[7]](#r7) Unbound has it switched off by default. [[18]](#r18)
- **Its condition**: the owner is silent. If the owner answers something wrong, for example an empty list, that's a valid answer and replaces the old one. [AWS, 2025](#rc-28) is this case.
- **Where it loses**: a service that has just moved because its old address was taken over, or closed, gets visitors there for days. And a guest who waits 1.8 s each time has a slow page.
- **Prefetch** (`prefetch: yes` in Unbound, off by default): if somebody asks for a line in the last tenth of its time, the resolver answers and renews it at once in the background. Busy names then never run out. That costs about 10 % more questions. [[18]](#r18) It hides the 242 ms, not an outage.
- **A long TTL is the strongest of all**, and nobody else has to switch it on. Its price is the slow move from [TTL & Cache Hit Rate](#ca-11). For an outage of two hours, the share of guests who are served from the notebook:

```text
$ python3 outage.py
outage of 2.00 h:  served from the notebook (formula, count)
  good for     60 s    0.4%    0.4%
  good for    300 s    2.1%    2.1%
  good for   3600 s   25.0%   25.0%
  good for  86400 s   95.8%   95.7%
one name, asked 10 times a second, good for 300 s, 3 tries:
...
```

What would have helped in the next three cases: a second DNS provider and longer TTLs (Dyn), a check that never lets the last address be deleted (AWS), a test that pins the order of records (Cloudflare).

<a id="rc-27"></a>
## `RC-27` Dyn: The Register Under Siege (2016)
<!-- Real Cases | Three days on which names led nowhere | How cameras took Twitter and Spotify off the map -->
**What people saw.** On October 21, 2016 Twitter, SoundCloud, Spotify, Reddit and many others were slow or unreachable. [[30]](#r30) What they had in common: Dyn, a company in New Hampshire, ran their name servers.

![On the left up to 100,000 devices, cameras and routers, flood Dyn's name servers. Below them resolvers everywhere, whose caches run out and who ask again, 10 to 20 times the normal volume. On the right Twitter and Spotify, which aren't the target. The dashed arrows show that nobody learns their addresses](./figures/dyn.svg)
*Figure 22: Two floods hit the same servers. The second one came from honest resolvers. The "up to 100,000" and the "10 to 20 times" are Dyn's own.*

**What happened inside.** An attack on Dyn's DNS servers began around 11:10 UTC, first on those on the east coast of the USA. [[30]](#r30) Dyn's estimate was up to 100,000 devices. A significant part of the traffic came from botnets of the Mirai type, made of hijacked cameras, recorders and routers. [[29]](#r29)[[31]](#r31) Then the notebooks ran out. A study looked up the TTLs of the affected customers: 120 to 300 s. [[25]](#r25) So a cached answer lasted five minutes at most. From then on each resolver needed a new one, from servers that answered only a part of the time, and asked again and again: "a storm of legitimate retry activity", 10 to 20 times the normal volume "across a large number of IP addresses". [[29]](#r29) At first it even looked like part of the attack, from tens of millions of addresses.

**The cause** was a flood, and a design in which one company held the only register of so many. One expert view of the time: many customers had no second DNS provider. [[31]](#r31)

**What was changed.** The sources read here don't say what Dyn changed. There were signs that some large sites put backup plans in place. [[31]](#r31) The storm of repeats is one of the reasons that RFC 9520 gives for its rule to remember failures. [[9]](#r9)

**A second provider is no free gift.** Both must have the same zone at every moment, and special functions of one, such as answers by place, often don't exist in the same form at the other.

In the language of the scene: nobody touched Zoran's house. So many people rang the register at once that no honest call got through, and the porters' notes were only good for five minutes.

<a id="rc-28"></a>
## `RC-28` AWS: An Empty Answer (2025)
<!-- Real Cases |  | What clients do with a name that exists and has no address -->
**What people saw.** On October 19, 2025, at 11:48 PM Pacific time, programs could no longer open a connection to DynamoDB, a database service of Amazon, in the region Northern Virginia. [[32]](#r32) Many other services of the same region depend on it.

![Three bars on a time axis. The zone has no address from 11:48 PM to 2:25 AM. Resolvers keep the empty answer and ask again. New connections fail. After the repair both recover until 2:40 AM](./figures/empty.svg)
*Figure 23: 2 hours and 37 minutes without an address, and up to 15 more until the last cache had forgotten that.*

**What happened inside.** The name `dynamodb.us-east-1.amazonaws.com` was still there, but its record was empty: "all IP addresses for the regional endpoint were immediately removed". [[32]](#r32) A resolver takes such an answer as a NODATA from [Negative Caching](#ca-12): the owner has spoken, there's no address. The report doesn't describe the packets, this follows from the protocol. For the client it means:

- **No fallback starts.** All name servers answer, quickly and in the owner's name. Serve stale waits for silence, and there was none.
- **Asking again doesn't help**, and asking somebody else doesn't either: it's empty everywhere.
- **Whoever had a connection open had no need to ask.** The report speaks only of new ones: customers "were unable to establish new connections". [[32]](#r32)

**The cause** was a race between two programs that write the DNS records. How it came about is told in [Leases](../../../distributed-systems/coordination-services/leases/README.md), the whole outage belongs to [AWS DynamoDB Outage (2025)](../../../reliability-performance/outage-case-studies/aws-dynamodb-outage/README.md).

**What was changed.** AWS switched off the two programs, the Planner and the Enactor, all over the world. Announced for the time before they're switched on again: a repair of the race, and protections against applying wrong DNS plans. [[32]](#r32)

**The way back** had two parts. By 2:25 AM the addresses were restored, by hand. Customers could connect again "as cached DNS records expired between 2:25 AM and 2:40 AM". [[32]](#r32) So the empty line was good for up to 15 minutes in some notebooks. That's the part of the outage that nobody could repair, only wait for.

In the language of the scene: Oldtown's register answered every call at once and politely: "Zoran? Yes, he's one of ours. We have no address for him."

<a id="rc-29"></a>
## `RC-29` 1.1.1.1: The Order of Two Records (2026)
<!-- Real Cases |  | How a change that saved memory made correct answers unreadable -->
**What people saw.** On January 8, 2026 names couldn't be resolved for some of those who use Cloudflare's resolver 1.1.1.1. Three models of Cisco network switches that were set to it restarted again and again. [[33]](#r33)

![Two rows. Before: the line www is really cdn comes first, the reader looks for cdn from then on and finds its address. After: the address of cdn comes first and is skipped because the reader is looking for www. Then comes www is really cdn, and then the answer ends](./figures/order.svg)
*Figure 24: The same two records. A reader that goes through them once finds the address only in one order.*

**What happened inside.** A chain in the cache can be half expired: the CNAME, good for an hour, is still there, the address, good for 5 minutes, has to be fetched again. The resolver joins both parts. A new version saved a copy in memory by appending the old CNAME to the new address, instead of putting it in front. Everything was in the answer, only in the other order. [[33]](#r33)

glibc's `getaddrinfo` reads the records once from front to back and remembers which name it's looking for. It saw an address for `cdn`, was looking for `www`, and skipped it. systemd-resolved, which first collects all records, had no problem. [[33]](#r33)

**The cause** was this one change: the CNAMEs were appended instead of put first. No test caught it, because nobody was sure that the order mattered. The standard of 1987 says that an answer is "possibly preface by one or more CNAME RRs". [[1]](#r1) That can be read as a description or as a rule, and the makers of some clients had built on it.

| UTC | |
|---|---|
| December 2, 2025 | the change gets into the code |
| December 10 | it runs in Cloudflare's test environment |
| January 7, 23:48 | the release starts around the world |
| January 8, 17:40 | 90 % of the servers have it |
| 18:19 | incident declared |
| 18:27 | the way back begins |
| 19:55 | the old version is everywhere |

Between start and alarm lie 18 and a half hours. The release spread slowly, and 39 minutes after it had reached 90 % of the servers the incident was declared. The report doesn't say why nobody noticed earlier.

**What was changed.** The old order is back, and Cloudflare wrote that it doesn't intend to change it again. It also proposed a text for a standard that makes the order a rule. [[33]](#r33) Whether it becomes one was open in January 2026.

In the language of the scene: "Mill Lane 12 is where Anton Weiss lives. By the way, Zoran is Anton Weiss." Some porters let the first sentence pass, since nobody had asked for Anton Weiss, and never went back to it.

# Build your own
You need Python 3.9 or later and nothing else. All servers run on your computer and really send each other datagrams. Only the distances are pretended: each answer moves a clock by 10, 30 or 200 ms. So the programs are done at once and print the same times each time. Save each block of code in one folder, under the name that stands in its second line (`step1.py` to `step5.py`): each step uses the ones before it. Open a terminal there (the window in which you type commands), and start each with the command that stands above its output. `python3 --version` tells whether Python is there; if not, it's on python.org.

<a id="by-30"></a>
## `BY-30` One Message by Hand
<!-- Build Your Own | Five steps in Python | 29 lines that write the question of 36 bytes -->
```python
# Step 1: a DNS question made by hand, and taken apart again.
# Run: python3 step1.py
import struct

def put_name(name):
    out = b""
    for label in name.rstrip(".").split(".") if name.rstrip(".") else []:
        raw = label.encode("ascii")
        if not 1 <= len(raw) <= 63:
            raise ValueError("a label has 1 to 63 characters")
        out += bytes([len(raw)]) + raw              # one length byte, then the letters
    if len(out) > 254:
        raise ValueError("a name has at most 255 bytes")
    return out + b"\0"                              # length 0: the root, the end of every name

def question(number, name, kind=1, recurse=True):
    header = struct.pack(">6H", number, 0x0100 if recurse else 0, 1, 0, 0, 0)
    return header + put_name(name) + struct.pack(">2H", kind, 1)      # kind 1 = A, class 1 = internet

def show(message):
    for at in range(0, len(message), 16):
        part = message[at:at + 16]
        print(f"{at:3}  {part.hex(' '):47}  " + "".join(chr(b) if 32 < b < 127 else "." for b in part))

if __name__ == "__main__":
    q = question(0x1a2b, "www.photos.example")
    show(q)
    assert len(q) == 12 + 20 + 4 == 36
    print(len(q), "bytes: 12 header + 20 name + 4 kind and class")
```

```text
$ python3 step1.py
  0  1a 2b 01 00 00 01 00 00 00 00 00 00 03 77 77 77  .+...........www
 16  06 70 68 6f 74 6f 73 07 65 78 61 6d 70 6c 65 00  .photos.example.
 32  00 01 00 01                                      ....
36 bytes: 12 header + 20 name + 4 kind and class
```

Six numbers of two bytes, the name with its lengths, and two more numbers. The table in [DNS Message Format](#me-19) goes through them.

<a id="by-31"></a>
## `BY-31` A Register for One Town
<!-- Build Your Own |  | A name server that answers, refers and says no -->
Now the other side: read a question, look into the zone, write the answer. The long part is reading, since a server gets its input from strangers.

```python
# Step 2: the register of one town. It reads a question and answers with bytes.
# Run: python3 step2.py
import struct
from step1 import put_name, question, show

A, NS, CNAME, SOA = 1, 2, 5, 6
NAMES = {A: "A", NS: "NS", CNAME: "CNAME", SOA: "SOA"}

def get_name(msg, at):
    """Reads a name. Two set bits mean: go on reading at this earlier place."""
    labels, after, limit = [], None, at
    while True:
        n = msg[at]
        if n >= 0xC0:                                   # a pointer: 14 bits of offset
            to = struct.unpack(">H", msg[at:at + 2])[0] & 0x3FFF
            after = after or at + 2
            if to >= limit:
                raise ValueError("a pointer must go back")      # or two could point at each other forever
            at = limit = to
        elif n > 63:
            raise ValueError("unknown label")
        elif n == 0:
            return ".".join(labels).lower(), after or at + 1
        else:
            raw = msg[at + 1:at + 1 + n]
            if b"." in raw:
                raise ValueError("a dot inside a label")    # or one label would look like two
            labels.append(raw.decode("ascii"))
            at += 1 + n
            if sum(map(len, labels)) + len(labels) > 254:
                raise ValueError("name too long")

def put_value(kind, value, places=None, at=0):
    if kind == A:
        return bytes(int(x) for x in value.split("."))
    if kind == SOA:                                     # server, mailbox, serial, 3 times, seconds for a "no"
        return put_name(value[0]) + put_name("admin." + value[0]) + struct.pack(">5I", 7, 7200, 900, 604800, value[1])
    return short(value, places, at)

def short(name, places, at):
    """Writes a name, and points back if its end stands in the message already."""
    labels, out = name.split("."), b""
    for i in range(len(labels)):
        rest = ".".join(labels[i:])
        if rest in places:
            return out + struct.pack(">H", 0xC000 | places[rest])
        places[rest] = at + len(out)
        out += put_name(labels[i])[:-1]
    return out + b"\0"

def answer(number, name, kind, flags, sections):
    """sections: three lists (answer, authority, additional) of (name, kind, seconds, value)"""
    msg = struct.pack(">6H", number, flags, 1, *map(len, sections))
    places, labels, at = {}, name.split("."), 12
    for i, label in enumerate(labels):
        places[".".join(labels[i:])] = at
        at += 1 + len(label)
    msg += put_name(name) + struct.pack(">2H", kind, 1)
    for owner, k, seconds, value in sum(sections, []):
        msg += short(owner, places, len(msg)) + struct.pack(">2HI", k, 1, seconds)
        body = put_value(k, value, places, len(msg) + 2)
        msg += struct.pack(">H", len(body)) + body
    return msg

def read(msg):
    try:
        number, flags, *counts = struct.unpack(">6H", msg[:12])
        if counts[0] != 1:
            raise ValueError("one question, please")
        name, at = get_name(msg, 12)
        kind, _ = struct.unpack(">2H", msg[at:at + 4])
        at, sections = at + 4, []
        for count in counts[1:]:
            sections.append([])
            for _ in range(count):
                owner, at = get_name(msg, at)
                k, _, seconds, size = struct.unpack(">2HIH", msg[at:at + 10])
                at += 10
                raw, value = msg[at:at + size], None
                if len(raw) < size:
                    raise ValueError("cut off")
                if k == A and size == 4:
                    value = ".".join(map(str, raw))
                elif k in (NS, CNAME):
                    value = get_name(msg, at)[0]
                elif k == SOA:
                    value = (get_name(msg, at)[0], struct.unpack(">I", raw[-4:])[0])
                sections[-1].append((owner, k, seconds, value))
                at += size
        return dict(number=number, flags=flags, code=flags & 15, name=name, kind=kind,
                    answer=sections[0], authority=sections[1], extra=sections[2])
    except (IndexError, struct.error, UnicodeDecodeError) as e:
        raise ValueError(f"not a DNS message: {e}")

class Zone:
    def __init__(self, name, records, no=60):
        self.name, self.records, self.no = name, records, no      # records: (name, kind, seconds, value)

    def find(self, name, kind):
        return [r for r in self.records if r[0] == name and r[1] == kind]

    def reply(self, msg):
        q = read(msg)
        if q["flags"] & 0x8000:
            raise ValueError("an answer, not a question")   # two servers would answer each other forever
        number, name, kind = q["number"], q["name"], q["kind"]
        if not (name == self.name or name.endswith("." + self.name) or self.name == ""):
            return answer(number, name, kind, 0x8005, [[], [], []])          # code 5: refused, not my town
        labels = name.split(".")
        for i in range(len(labels) - 1, -1, -1):                             # does a part of it have its own office?
            below = ".".join(labels[i:])
            ns = self.find(below, NS) if below != self.name else []
            if ns:
                glue = [r for n in ns for r in self.find(n[3], A)]
                return answer(number, name, kind, 0x8000, [[], ns, glue])
        soa = [(self.name, SOA, self.no, ("ns." + self.name if self.name else "ns", self.no))]
        found = self.find(name, kind) or self.find(name, CNAME)
        if found:
            return answer(number, name, kind, 0x8400, [found, [], []])       # 4 = "I'm the owner of this"
        exists = any(r[0] == name or r[0].endswith("." + name) for r in self.records)
        return answer(number, name, kind, 0x8400 if exists else 0x8403, [[], soa, []])     # code 3: no such name

OLDTOWN = Zone("photos.example", [
    ("www.photos.example", A, 300, "198.51.100.80"),
    ("api.photos.example", A, 300, "198.51.100.81"),
    ("shop.photos.example", CNAME, 300, "www.photos.example"),
])

if __name__ == "__main__":
    yes = OLDTOWN.reply(question(0x1a2b, "www.photos.example", recurse=False))
    show(yes)
    print(len(yes), "bytes:", read(yes)["answer"][0])
    assert len(yes) == 36 + 2 + 10 + 4 == 52
    no = read(OLDTOWN.reply(question(0x1a2c, "mirko.photos.example", recurse=False)))
    print("mirko: code", no["code"], "good for", no["authority"][0][3][1], "s")
```

```text
$ python3 step2.py
  0  1a 2b 84 00 00 01 00 01 00 00 00 00 03 77 77 77  .+...........www
 16  06 70 68 6f 74 6f 73 07 65 78 61 6d 70 6c 65 00  .photos.example.
 32  00 01 00 01 c0 0c 00 01 00 01 00 00 01 2c 00 04  .............,..
 48  c6 33 64 50                                      .3dP
52 bytes: ('www.photos.example', 1, 300, '198.51.100.80')
mirko: code 3 good for 60 s
```

The first 36 bytes are the question again, with other flags and one more count. New are the last 16, and the no for Mirko.

Four things to look at: `get_name` only follows pointers that go back. `reply` doesn't answer an answer, or two servers could be made to send each other packets forever. It first asks whether a part of the name has been handed over, and only then looks for the record. And a no carries the SOA record, which says how long it's good.

<a id="by-32"></a>
## `BY-32` The Walk
<!-- Build Your Own |  | Three servers, and a porter who starts with one address -->
```python
# Step 3: three offices, and a porter who asks his way from the top.
# Run: python3 step3.py, or python3 step3.py mirko.photos.example
import socket, sys, threading
from step1 import question
from step2 import A, CNAME, NAMES, NS, OLDTOWN, SOA, Zone, read

CAPITAL = Zone("", [("example", NS, 172800, "ns.example"), ("ns.example", A, 172800, "203.0.113.2")])
LIPA = Zone("example", [("photos.example", NS, 86400, "ns.photos.example"),
                        ("ns.photos.example", A, 86400, "198.51.100.53")])
PLACES = {"203.0.113.1": (CAPITAL, 10), "203.0.113.2": (LIPA, 30), "198.51.100.53": (OLDTOWN, 200)}   # zone, ms there and back

class World:
    """The servers run on this computer. Real datagrams, pretended distances: each answer moves the clock."""
    home = "127.0.0.1"

    def __init__(self, places=PLACES):
        self.ms, self.asked, self.dead, self.before, self.ports, self.far = 0.0, 0, set(), {}, {}, {}
        for address, (zone, ms) in places.items():
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.bind(("127.0.0.1", 0))
            self.ports[address], self.far[address] = s.getsockname()[1], ms
            threading.Thread(target=self.serve, args=(s, zone, address), daemon=True).start()

    def where(self, address):
        return self.home, self.ports[address]

    def serve(self, s, zone, address):
        while True:
            msg, who = s.recvfrom(4096)
            if address in self.before:
                self.before[address](msg, who, s)       # somebody is faster (step 5)
            if address not in self.dead:
                try:
                    s.sendto(zone.reply(msg), who)
                except ValueError:
                    pass                                # nonsense gets no answer

class Resolver:
    def __init__(self, world, start=("203.0.113.1",), log=print):
        self.world, self.start, self.log, self.number = world, start, log, 0
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind((world.home, 0))

    def send(self, address, name, kind):
        """One question, one answer. The numbers just count up: step 5 shows what's wrong with that."""
        self.number = (self.number + 1) & 0xFFFF
        self.sock.settimeout(0.3)
        self.sock.sendto(question(self.number, name, kind, recurse=False), self.world.where(address))
        while True:
            got = read(self.sock.recv(4096))
            if got["number"] == self.number:
                return got

    def ask(self, addresses, name, kind):
        for address in addresses:                       # the next one, if the first is silent
            self.world.asked += 1
            try:
                got = self.send(address, name, kind)
            except (socket.timeout, OSError, ValueError):
                self.world.ms += 400                    # pretended: how long it waits for a silent one
                self.log(f"{self.world.ms:7.0f} ms  {address:14} silent")
                continue
            self.world.ms += self.world.far[address]
            return address, got
        raise LookupError("SERVFAIL")

    def walk(self, name, kind, zone="", servers=None, depth=0):
        """Returns (records, soa). Starts at the root, or lower if it's told so."""
        servers = servers or list(self.start)
        for _ in range(20):
            if depth > 8:
                break
            address, got = self.ask(servers, name, kind)
            hits = [r for r in got["answer"] if r[0] == name and r[1] in (kind, CNAME)]
            below = [r for r in got["authority"] if r[1] == NS and inside(name, r[0]) and inside(r[0], zone) and r[0] != zone]
            if hits:
                self.log(f"{self.world.ms:7.0f} ms  {address:14} {name} is {hits[0][3]}, good for {hits[0][2]} s")
                self.keep(name, hits[0][1], hits)
                if hits[0][1] == kind:
                    return hits, None
                records, soa = self.look(hits[0][3], kind, depth + 1)          # another name: from the start
                return hits + records, soa
            if got["code"] == 3 or not below:
                if got["code"] not in (0, 3):
                    raise LookupError("SERVFAIL")
                soa = [r for r in got["authority"] if r[1] == SOA]
                self.log(f"{self.world.ms:7.0f} ms  {address:14} " + ("no such name" if got["code"] else "no such record"))
                return [], (soa[0] if soa else None)
            glue = [r for r in got["extra"] if r[1] == A and r[0] in [n[3] for n in below] and inside(r[0], zone)]
            zone = below[0][0]
            self.log(f"{self.world.ms:7.0f} ms  {address:14} ask {glue[0][0] if glue else below[0][3]}, it knows everything under {zone}")
            self.keep(zone, NS, below)
            for r in glue:
                self.keep(r[0], A, [r])
            servers = [r[3] for r in glue] or [r[3] for n in below[:2] for r in self.look(n[3], A, depth + 1)[0] if r[1] == A]
        raise LookupError("SERVFAIL")

    def look(self, name, kind=A, depth=0):
        return self.walk(name, kind, depth=depth)

    def keep(self, name, kind, records):
        pass                                            # no notebook yet

def inside(name, zone):
    return zone == "" or name == zone or name.endswith("." + zone)

if __name__ == "__main__":
    world = World()
    porter = Resolver(world)
    name = sys.argv[1].lower() if len(sys.argv) > 1 else "www.photos.example"
    for time in ("first", "second"):
        world.ms, world.asked = 2.0, 0                  # Asta's question and answer: 2 ms
        print(time, "lookup")
        try:
            porter.look(name)
        except (LookupError, ValueError) as e:
            print("  failed:", e)
        print(f"{world.ms:7.0f} ms, {world.asked} questions to others")
```

```text
$ python3 step3.py
first lookup
     12 ms  203.0.113.1    ask ns.example, it knows everything under example
     42 ms  203.0.113.2    ask ns.photos.example, it knows everything under photos.example
    242 ms  198.51.100.53  www.photos.example is 198.51.100.80, good for 300 s
    242 ms, 3 questions to others
second lookup
     12 ms  203.0.113.1    ask ns.example, it knows everything under example
     42 ms  203.0.113.2    ask ns.photos.example, it knows everything under photos.example
    242 ms  198.51.100.53  www.photos.example is 198.51.100.80, good for 300 s
    242 ms, 3 questions to others
```

The second lookup costs as much as the first. The porter has no notebook. Try the other names too:

```text
$ python3 step3.py shop.photos.example
first lookup
     12 ms  203.0.113.1    ask ns.example, it knows everything under example
     42 ms  203.0.113.2    ask ns.photos.example, it knows everything under photos.example
    242 ms  198.51.100.53  shop.photos.example is www.photos.example, good for 300 s
    252 ms  203.0.113.1    ask ns.example, it knows everything under example
    282 ms  203.0.113.2    ask ns.photos.example, it knows everything under photos.example
    482 ms  198.51.100.53  www.photos.example is 198.51.100.80, good for 300 s
    482 ms, 6 questions to others
...
```

A CNAME, and the walk begins again. Our small register sends only the CNAME. A better one would add the address of `www`, which it also has.

<a id="by-33"></a>
## `BY-33` The Notebook
<!-- Build Your Own |  | Yes, no and failures with an end, and one call for a hundred guests -->
```python
# Step 4: the notebook. Yes and no are kept, each with its end. Those who ask the same wait together.
# Run: python3 step4.py
import threading
from step2 import A, CNAME, NS
from step3 import Resolver, World, inside

class Cached(Resolver):
    def __init__(self, *args, **kw):
        super().__init__(*args, **kw)
        self.book, self.lock, self.busy, self.failed = {}, threading.Lock(), {}, {}

    def now(self):
        return self.world.ms / 1000

    def keep(self, name, kind, records):
        self.book[name, kind] = (self.now() + min(r[2] for r in records), records)

    def note(self, name, kind):
        end, records = self.book.get((name, kind), (0, None))
        return records if self.now() < end else None

    def look(self, name, kind=A, depth=0):
        for k in (kind, CNAME):
            records = self.note(name, k)
            if records is not None and (records or k == kind):
                if k == kind or not records:
                    return records, None
                if depth > 8:
                    raise LookupError("SERVFAIL")
                more, soa = self.look(records[0][3], kind, depth + 1)
                return records + more, soa
        zone, servers = "", None                        # the lowest office whose number is in the book
        labels = name.split(".")
        for i in range(len(labels) - 1, -1, -1):
            part = ".".join(labels[i:])
            known = [a[3] for n in self.note(part, NS) or [] for a in self.note(n[3], A) or []]
            if known:
                zone, servers = part, known
        records, soa = self.walk(name, kind, zone, servers, depth)
        if not records and soa:                         # "no" is an answer too, for as long as the zone says
            self.book[name, kind] = (self.now() + min(soa[2], soa[3][1]), [])
        return records, soa

    def lookup(self, name, kind=A):
        """The door for guests: the second one who asks for the same name waits for the first."""
        key = (name.lower().rstrip("."), kind)
        while True:
            with self.lock:
                if self.note(*key):
                    return self.note(*key)
                if self.now() < self.failed.get(key, 0):
                    raise LookupError("SERVFAIL")        # nobody there: don't try again at once
                event = self.busy.get(key)
                if event is None:
                    mine = self.busy[key] = threading.Event()
                    break
            event.wait(5)
            if getattr(event, "result", None) is not None:
                return event.result
        try:
            mine.result = self.look(*key)[0]
            return mine.result
        except LookupError:
            self.failed[key] = self.now() + 5
            raise
        finally:
            with self.lock:
                del self.busy[key]
            mine.set()

def crowd(porter, name, size=100):
    """Many guests at the same moment. Returns how many of them got nothing."""
    empty = []
    def one():
        try:
            porter.lookup(name)
        except LookupError:
            empty.append(1)
    guests = [threading.Thread(target=one) for _ in range(size)]
    for g in guests:
        g.start()
    for g in guests:
        g.join()
    return len(empty)

def quiet(*words):
    pass

if __name__ == "__main__":
    world = World()
    porter = Cached(world, log=quiet)
    def guest(at, name):
        world.ms, world.asked = at * 1000 + 2, 0
        found = porter.lookup(name)
        ms = world.ms - at * 1000
        print(f"at {at:3} s  {name:22} {found[-1][3] if found else 'no such name':15} {ms:4.0f} ms, questions: {world.asked}")
        return ms, world.asked
    assert guest(0, "www.photos.example") == (242, 3)
    assert guest(25, "www.photos.example") == (2, 0)
    assert guest(26, "api.photos.example") == (202, 1)
    assert guest(27, "mirko.photos.example") == (202, 1)
    assert guest(80, "mirko.photos.example") == (2, 0)
    assert guest(90, "mirko.photos.example") == (202, 1)
    assert guest(299, "www.photos.example") == (2, 0)
    assert guest(301, "www.photos.example") == (202, 1)
    world.ms, world.asked = 1000 * 1000, 0               # the note has expired
    print("100 guests at the same moment, without an answer:", crowd(porter, "www.photos.example"), " questions:", world.asked)
    assert world.asked == 1
    world.ms, world.asked = 2000 * 1000, 0               # expired again, and now Oldtown's telephone is dead
    world.dead.add("198.51.100.53")
    print("Oldtown is dead, 100 guests, without an answer:  ", crowd(porter, "www.photos.example"), "questions:", world.asked)
    assert world.asked == 1
```

```text
$ python3 step4.py
at   0 s  www.photos.example     198.51.100.80    242 ms, questions: 3
at  25 s  www.photos.example     198.51.100.80      2 ms, questions: 0
at  26 s  api.photos.example     198.51.100.81    202 ms, questions: 1
at  27 s  mirko.photos.example   no such name     202 ms, questions: 1
at  80 s  mirko.photos.example   no such name       2 ms, questions: 0
at  90 s  mirko.photos.example   no such name     202 ms, questions: 1
at 299 s  www.photos.example     198.51.100.80      2 ms, questions: 0
at 301 s  www.photos.example     198.51.100.80    202 ms, questions: 1
100 guests at the same moment, without an answer: 0  questions: 1
Oldtown is dead, 100 guests, without an answer:   100 questions: 1
```

- At 26 s `api` costs one question: the delegation is in the notebook.
- At 80 s the no for `mirko` is still good, at 90 s it's over (27 + 60 = 87).
- At 301 s the address has run out, the delegation hasn't: 202 ms instead of 242.
- A hundred guests at the same moment cause one question. When the register is dead they all get nothing, but after one question as well, because the failure is noted for 5 s.

What the toy leaves out: TCP, IPv6, EDNS, signatures, a limit for the size of the notebook, and the seconds that are left: it passes on the full 300 each time. Don't use it as a resolver for real.

<a id="by-34"></a>
## `BY-34` Break It: The Joker
<!-- Build Your Own |  | How counting numbers up gives the notebook away, and a real walk -->
The porter of step 3 numbers his questions 1, 2, 3, always from the same port. The joker runs a register of his own, `joker.example`. He asks for a name in it, and sees at his own server which number the porter is using. Then he asks for `www.photos.example` and sends ten answers with the next ten numbers. To make it hard for the porter, the toy even tells the joker the right port, and lets him use the true sender's address.

```python
# Step 5: somebody else answers first. Then the porter who can't be fooled so easily, and a walk through the real internet.
# Run: python3 step5.py, or python3 step5.py careful, or python3 step5.py real www.iana.org
import secrets, socket, sys, time
from collections import defaultdict
from step1 import question
from step2 import A, NS, Zone, answer, read
from step3 import LIPA, PLACES, World
from step4 import Cached, quiet

class Careful(Cached):
    refused = 0

    def send(self, address, name, kind):
        number, where = secrets.randbelow(65536), self.world.where(address)
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.bind((self.world.home, 0))                        # a new port for each question
            deadline = time.monotonic() + self.world.patience
            s.sendto(question(number, name, kind, recurse=False), where)
            while True:
                s.settimeout(max(0.001, deadline - time.monotonic()))
                msg, who = s.recvfrom(4096)
                try:
                    got = read(msg)
                except ValueError:
                    continue
                if who == where and got["flags"] & 0x8000 and (got["number"], got["name"], got["kind"]) == (number, name, kind):
                    return got                                  # sender, number, question: all of it has to fit
                self.refused += 1

class Town(World):
    patience = 0.3

class Internet:
    """The same porter with the real servers. The clock is the real one."""
    home, patience, asked = "", 2.0, 0
    far = defaultdict(int)                                      # nothing is pretended: 0 ms for every address

    def __init__(self):
        self.start = time.perf_counter()

    @property
    def ms(self):                                               # whoever reads world.ms gets the time since the start
        return (time.perf_counter() - self.start) * 1000

    @ms.setter
    def ms(self, value):                                        # and nobody can move this clock
        pass

    def where(self, address):
        return address, 53

def joker(kind_of_porter):
    lipa = Zone("example", LIPA.records + [("joker.example", NS, 86400, "ns.joker.example"),
                                           ("ns.joker.example", A, 86400, "203.0.113.66")])
    his = Zone("joker.example", [("a.joker.example", A, 0, "203.0.113.66")])
    world = Town({**PLACES, "203.0.113.2": (lipa, 30), "203.0.113.66": (his, 20)})
    porter, seen = kind_of_porter(world, log=quiet), {}

    def listen(msg, who, s):                                    # the porter asks the joker's own register
        seen["number"] = read(msg)["number"]

    def shout(msg, who, s):                                     # before Oldtown answers: ten forged answers,
        for i in range(1, 11):                                  # with Oldtown as the sender, and to the right port
            s.sendto(answer((seen["number"] + i) & 0xFFFF, "www.photos.example", A, 0x8400,
                            [[("www.photos.example", A, 86400, "203.0.113.99")], [], []]), who)

    world.before = {"203.0.113.66": listen, "198.51.100.53": shout}
    porter.lookup("a.joker.example")                            # 1. he makes the porter ask him
    first = porter.lookup("www.photos.example")[0]              # 2. he makes the porter ask Oldtown
    world.ms += 3600 * 1000
    world.before = {}
    print("now:              ", first[3], "good for", first[2], "s")
    later = porter.lookup("www.photos.example")[0][3]
    print("one hour later:   ", later)
    if kind_of_porter is Careful:
        print("forged answers that arrived and were refused:", porter.refused)
    return later

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "careless"
    if mode == "careless":
        assert joker(Cached) == "203.0.113.99"
    elif mode == "careful":
        assert joker(Careful) == "198.51.100.80"
    elif mode == "real":
        world = Internet()
        porter = Careful(world, start=("198.41.0.4", "170.247.170.2", "192.33.4.12"))      # three of the 13 root addresses
        name = sys.argv[2].lower().rstrip(".") if len(sys.argv) > 2 else "www.iana.org"
        for _ in range(2):
            before, world.asked = world.ms, 0
            try:
                found = porter.lookup(name)
                print([r[3] for r in found] or "no such name", f"{world.ms - before:.0f} ms, questions: {world.asked}")
            except (LookupError, ValueError) as e:
                print("failed:", e)
    else:
        print("careless, careful or real")
```

```text
$ python3 step5.py
now:               203.0.113.99 good for 86400 s
one hour later:    203.0.113.99
```

```text
$ python3 step5.py careful
now:               198.51.100.80 good for 300 s
one hour later:    198.51.100.80
forged answers that arrived and were refused: 10
```

One wrong packet, and the wrong address is good for a day. The careful porter really gets the ten packets, at the right port and with the right sender. The question fits too. Only the random number doesn't, and that's enough. (With ten guesses at 65,536 numbers the joker wins once in 6,554 runs. In a real network he has to guess the port as well.)

**Now the real internet.** With `real` the same careful porter starts at the real root. On December 30, 2026 `python3 step5.py real www.iana.org` printed:

```text
    210 ms  198.41.0.4     ask v0n3.pir-ns.org, it knows everything under org
    217 ms  199.19.57.1    ask ns.icann.org, it knows everything under iana.org
    367 ms  199.4.138.53   www.iana.org is www.iana.org.cdn.cloudflare.net, good for 3600 s
    586 ms  198.41.0.4     ask m.gtld-servers.net, it knows everything under net
    732 ms  192.55.83.30   ask ns1.cloudflare.net, it knows everything under cloudflare.net
    746 ms  108.162.198.250 www.iana.org.cdn.cloudflare.net is 104.18.25.232, good for 300 s
['www.iana.org.cdn.cloudflare.net', '104.18.25.232', '104.18.24.232'] 745 ms, questions: 6
['www.iana.org.cdn.cloudflare.net', '104.18.25.232', '104.18.24.232'] 0 ms, questions: 0
```

Two walks because of one CNAME. `iana.org` has several name servers. The porter took `ns.icann.org`, the one that lies inside `org`: only for that one may the servers of `org` give glue. And it's 210 ms to the first root server, since the toy always takes the first one in its list instead of the closest. Yours will show other times and perhaps other servers. Some networks don't let such questions out, then you see "silent". Use it for a few names, not in a loop: these servers belong to others.

<a id="by-35"></a>
## `BY-35` Exercises
<!-- Build Your Own |  | From reading bytes to an old note that's better than none -->
1. This answer arrives, in hex: `07 d2 84 00 00 01 00 01 00 00 00 00 03 61 70 69 06 70 68 6f 74 6f 73 07 65 78 61 6d 70 6c 65 00 00 01 00 01 c0 0c 00 01 00 01 00 00 00 3c 00 04 c6 33 64 51`. What's its number, which name does it answer, how long is it good, and what's the address?
2. The notebook is empty. One after the other, within a minute, guests ask for `api`, `www`, `mirko`, `shop` and `mirko` again, all in `photos.example`. How many questions does the porter send for each?
3. A name is asked once a minute. Which share of the guests is served from the cache with a TTL of 300, 60 and 20 s?
4. Add serve stale to step 4: if nobody answers, give the old address, at most three days after its end. It should work for `shop` too, which is only a second name. What happens to the old note when the owner answers again?
5. A pod asks for `www.photos.example` with `ndots:5`, with `ndots:2`, and with a dot at the end. And for the cluster's own names `rates.shop` and `rates.shop.svc` with `ndots:2`. How many queries each?

<details><summary>Answers</summary>

The program `answers.py` stands next to the steps:

```python
# The answers to the exercises. Run: python3 answers.py 1 (to 5)
import sys
from step2 import A, CNAME, read
from step3 import World
from step4 import Cached, quiet

def one():
    raw = bytes.fromhex("07 d2 84 00 00 01 00 01 00 00 00 00 03 61 70 69 06 70 68 6f 74 6f 73 07 65 78 61 6d 70 6c 65 00"
                        "00 01 00 01 c0 0c 00 01 00 01 00 00 00 3c 00 04 c6 33 64 51")
    got = read(raw)
    print("number", got["number"], "| name", got["name"], "| seconds", got["answer"][0][2], "| address", got["answer"][0][3])
    assert got["number"] == 2002 and got["answer"][0][2:] == (60, "198.51.100.81")

def two():
    world, total = World(), []
    porter = Cached(world, log=quiet)
    for name in ("api", "www", "mirko", "shop", "mirko"):
        world.asked = 0
        porter.lookup(name + ".photos.example")
        total.append(world.asked)
    print("questions:", total, "together", sum(total))
    assert total == [3, 1, 1, 1, 0]

def three():
    for seconds in (300, 60, 20):
        served = seconds / 60                    # one guest per minute: so many come while the note is good
        print(f"good for {seconds:3} s: {served / (1 + served):.1%} from the notebook")

class Patient(Cached):
    """An old note is better than none, if nobody answers. Three days, then it goes too."""
    def lookup(self, name, kind=A):
        key = (name.lower().rstrip("."), kind)
        try:
            return super().lookup(name, kind)
        except LookupError:
            found, at = [], key[0]
            for _ in range(8):                                        # an old note may be a second name
                for k in (kind, CNAME):
                    end, records = self.book.get((at, k), (0, None))
                    if records and self.now() < end + 3 * 86400:
                        break
                else:
                    raise
                found += [r[:2] + (30,) + r[3:] for r in records]     # good for 30 s, then ask again
                if k == kind:
                    return found
                at = records[0][3]
            raise

def four():
    for porter_kind in (Cached, Patient):
        world = World()
        porter = porter_kind(world, log=quiet)
        porter.lookup("shop.photos.example")                          # a second name for www
        world.dead.add("198.51.100.53")
        for hours in (1, 71, 74):
            world.ms = hours * 3600 * 1000
            try:
                print(f"{porter_kind.__name__:8} after {hours:2} h:", porter.lookup("shop.photos.example")[-1][3])
            except LookupError as e:
                print(f"{porter_kind.__name__:8} after {hours:2} h:", e)

def names(name, search, ndots):
    if name.endswith("."):
        return [name]
    longer = [f"{name}.{s}." for s in search]
    return [name + "."] + longer if name.count(".") >= ndots else longer + [name + "."]

def five():
    search = ["shop.svc.cluster.local", "svc.cluster.local", "cluster.local"]
    for name, ndots in (("www.photos.example", 5), ("www.photos.example", 2), ("www.photos.example.", 5), ("rates.shop", 2), ("rates.shop.svc", 2)):
        tried = names(name, search, ndots)
        real = "rates.shop.svc.cluster.local." if name.startswith("rates") else "www.photos.example."
        print(f"ndots:{ndots}  {name:20} {2 * (tried.index(real) + 1)} questions")

if __name__ == "__main__":
    [one, two, three, four, five][int(sys.argv[1]) - 1]()
```

**1.** `07 d2` is 2,002. Then three labels, `api`, `photos`, `example`. The TTL is `3c` = 60 s, the address `c6 33 64 51` = 198.51.100.81.

```text
$ python3 answers.py 1
number 2002 | name api.photos.example | seconds 60 | address 198.51.100.81
```

**2.** Six in all. The first walks from the root. After that the porter knows Oldtown and asks one question each. `shop` is a CNAME to `www`, and `www` is still in the notebook. The second `mirko` is answered by the noted no.

```text
$ python3 answers.py 2
questions: [3, 1, 1, 1, 0] together 6
```

**3.** r × T is 5, 1 and a third. So 5/6, 1/2 and 1/4.

```text
$ python3 answers.py 3
good for 300 s: 83.3% from the notebook
good for  60 s: 50.0% from the notebook
good for  20 s: 25.0% from the notebook
```

**4.** The class `Patient` in the program. It follows a CNAME from one old note to the next. The old note stays in the book after its end, and is only used if the lookup has failed. As soon as the owner answers, the new note replaces the old one, also if the answer is a no. In the run the owner is dead from the first minute:

```text
$ python3 answers.py 4
Cached   after  1 h: SERVFAIL
Cached   after 71 h: SERVFAIL
Cached   after 74 h: SERVFAIL
Patient  after  1 h: 198.51.100.80
Patient  after 71 h: 198.51.100.80
Patient  after 74 h: SERVFAIL
```

After 74 hours the note is more than three days past its end.

**5.** With `ndots:2` the outside name has enough dots and is tried first. `rates.shop` has only one dot, goes through the endings and is found with the second: 4 queries. `rates.shop.svc` has two dots, so it's tried outside first, and is found only with the last ending: 8 instead of 6.

```text
$ python3 answers.py 5
ndots:5  www.photos.example   8 questions
ndots:2  www.photos.example   2 questions
ndots:5  www.photos.example.  2 questions
ndots:2  rates.shop           4 questions
ndots:2  rates.shop.svc       8 questions
```

</details>

The page's other programs print its tables and curves: `python3 hitrate.py`, `python3 outage.py`, `python3 poison.py`, `python3 ndots.py`.

# Reference
To look things up when the walk is clear.

<a id="rf-36"></a>
## `RF-36` What People Get Wrong
<!-- Reference | To look up | Nine sentences that sound right -->
| Often said | True is |
|---|---|
| "The root servers know all addresses" | They know who is responsible for 1,435 endings. A busy resolver rarely asks them |
| "A DNS change has to spread through the internet" | Nothing spreads. Old answers expire, each cache at its own time. The TTL of the **old** record decides, not that of the new one |
| "There are 13 root servers" | 13 names and addresses, 2,060 instances in December 2026 |
| "The second resolver in the list shares the load" | On Linux with glibc it's asked when the first is silent, after 5 s by default. Only `options rotate` spreads the queries |
| "A TTL of 5 s makes failover fast" | Chrome keeps an address for 60 s, Java for 30, and open connections don't ask at all |
| "DNS is UDP, so TCP on port 53 can be closed" | Long answers need TCP. It fails on the day one of them grows |
| "NXDOMAIN and an empty answer are the same" | NXDOMAIN denies the name and everything below it. An empty answer denies one type |
| "Random numbers made poisoning impossible" | They made it long and loud. Against somebody who reads the traffic, and against tricks that get around the guessing, signatures help |
| "A public name has a public address" | The owner can enter any address, also one of your own network. That's used to attack services behind a firewall, the subject of [Server-Side Request Forgery](../../../security/web-vulnerabilities/server-side-request-forgery/README.md) |

<a id="rf-37"></a>
## `RF-37` Header Flags & Codes
<!-- Reference |  | What the second pair of bytes says, and what to do about it -->
| Bits | Name | Means |
|---|---|---|
| 0x8000 | QR | this is an answer |
| 0x7800 | opcode | 0 = an ordinary question |
| 0x0400 | AA | from the owner's register |
| 0x0200 | TC | cut, ask again over TCP |
| 0x0100 | RD | please do the whole walk |
| 0x0080 | RA | I do whole walks |
| 0x0020, 0x0010 | AD, CD | signatures: checked, don't check |
| 0x000f | code | see below |

| Code | Name | Look here first |
|---:|---|---|
| 0 | NOERROR | is the list of answers empty? Then the type is missing, or somebody has emptied the record |
| 1 | FORMERR | an old server or a broken box in between that doesn't understand EDNS |
| 2 | SERVFAIL | the resolver couldn't find out: name servers silent, or a signature is wrong |
| 3 | NXDOMAIN | typing error, search domain, missing dot in the zone, or a no from before the name was created |
| 5 | REFUSED | you asked a server that doesn't know this zone or doesn't serve you |

`81 80` in the real answer is therefore: answer, recursion desired and available, code 0.

<a id="rf-38"></a>
## `RF-38` Glossary
<!-- Reference |  | The words of the trade in one line each -->
| Word | In one line |
|---|---|
| anycast | one address, many machines, each packet goes to a near one |
| authoritative | answers from its own zone, not from a cache |
| bailiwick | the area for which a server's additional records are believed |
| delegation | NS records that hand a part of the names to other servers |
| EDNS | the extra record that announces a larger answer size and options |
| glue | the address of a name server, given by the parent zone |
| lame delegation | NS record that points to a server that doesn't know the zone |
| negative answer | NXDOMAIN or NODATA, good for as long as the SOA record says |
| recursive, iterative | "bring me the answer", "tell me what you know" |
| referral | an answer that only names the next servers |
| resolver, stub resolver | does the walk and caches, asks a resolver and waits |
| serve stale | give an expired answer while the owner is silent |
| zone | the part of the tree that's administered in one register |

<a id="rf-39"></a>
## `RF-39` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 1034, "Domain Names: Concepts and Facilities", November 1987 [link](https://www.rfc-editor.org/rfc/rfc1034.txt) | `read` |
| <a id="r2"></a>2 | RFC 1035, "Domain Names: Implementation and Specification", November 1987 [link](https://www.rfc-editor.org/rfc/rfc1035.txt) | `read` |
| <a id="r3"></a>3 | RFC 2308, "Negative Caching of DNS Queries", March 1998 [link](https://www.rfc-editor.org/rfc/rfc2308.txt) | `read` |
| <a id="r4"></a>4 | RFC 5452, "Measures for Making DNS More Resilient against Forged Answers", January 2009 [link](https://www.rfc-editor.org/rfc/rfc5452.txt) | `read` |
| <a id="r5"></a>5 | RFC 6891, "Extension Mechanisms for DNS (EDNS(0))", April 2013 [link](https://www.rfc-editor.org/rfc/rfc6891.txt) | `read` |
| <a id="r6"></a>6 | RFC 7766, "DNS Transport over TCP", March 2016 [link](https://www.rfc-editor.org/rfc/rfc7766.txt) | `read` |
| <a id="r7"></a>7 | RFC 8767, "Serving Stale Data to Improve DNS Resiliency", March 2020 [link](https://www.rfc-editor.org/rfc/rfc8767.txt) | `read` |
| <a id="r8"></a>8 | RFC 9156, "DNS Query Name Minimisation to Improve Privacy", November 2021 [link](https://www.rfc-editor.org/rfc/rfc9156.txt) | `read` |
| <a id="r9"></a>9 | RFC 9520, "Negative Caching of DNS Resolution Failures", December 2023 [link](https://www.rfc-editor.org/rfc/rfc9520.txt) | `read` |
| <a id="r10"></a>10 | RFC 9715, "IP Fragmentation Avoidance in DNS over UDP", January 2025 [link](https://www.rfc-editor.org/rfc/rfc9715.txt) | `read` |
| <a id="r11"></a>11 | Root Server Technical Operations Association, root-servers.org, opened December 30, 2026 [link](https://root-servers.org/) | `read` |
| <a id="r12"></a>12 | Root zone file, serial 2026123002, endings counted [link](https://www.internic.net/domain/root.zone) | `read` |
| <a id="r13"></a>13 | InterNIC, root hints file, December 22, 2026 [link](https://www.internic.net/domain/named.root) | `read` |
| <a id="r14"></a>14 | Linux manual, resolv.conf(5) [link](https://man7.org/linux/man-pages/man5/resolv.conf.5.html) | `read` |
| <a id="r15"></a>15 | glibc 2.42, `resolv/resolv.h` [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.42/resolv/resolv.h) | `read` |
| <a id="r16"></a>16 | Java SE 26, class InetAddress [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/net/InetAddress.html) | `read` |
| <a id="r17"></a>17 | Chromium 149.0.7827.238, `net/dns/host_resolver_manager_job.cc` [link](https://raw.githubusercontent.com/chromium/chromium/149.0.7827.238/net/dns/host_resolver_manager_job.cc) | `read` |
| <a id="r18"></a>18 | NLnet Labs, unbound.conf(5), opened December 30, 2026 [link](https://unbound.docs.nlnetlabs.nl/en/latest/manpages/unbound.conf.html) | `read` |
| <a id="r19"></a>19 | NLnet Labs, "Unbound Timeout Information" [link](https://www.nlnetlabs.nl/documentation/unbound/info-timeout/) | `read` |
| <a id="r20"></a>20 | Unbound 1.24.2, `doc/example.conf.in` [link](https://raw.githubusercontent.com/NLnetLabs/unbound/release-1.24.2/doc/example.conf.in) | `read` |
| <a id="r21"></a>21 | Kubernetes, "DNS for Services and Pods" [link](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/) | `read` |
| <a id="r22"></a>22 | CoreDNS, plugin `cache` [link](https://coredns.io/plugins/cache/) | `read` |
| <a id="r23"></a>23 | Kubernetes, "Using NodeLocal DNSCache in Kubernetes Clusters" [link](https://kubernetes.io/docs/tasks/administer-cluster/nodelocaldns/) | `read` |
| <a id="r24"></a>24 | J. Jung, E. Sit, H. Balakrishnan, R. Morris, "DNS Performance and the Effectiveness of Caching", IEEE/ACM Transactions on Networking 10(5), October 2002 [link](https://www.cs.princeton.edu/courses/archive/fall06/cos561/papers/jung02.pdf) | `read` |
| <a id="r25"></a>25 | G. Moura and others, "When the Dike Breaks: Dissecting DNS Defenses During DDoS", IMC 2018 [link](https://www.isi.edu/~johnh/PAPERS/Moura18b.pdf) | `read` |
| <a id="r26"></a>26 | CERT/CC, VU#800113, "Multiple DNS implementations vulnerable to cache poisoning", July 2008 [link](https://kb.cert.org/vuls/id/800113) | `read` |
| <a id="r27"></a>27 | ISC, CVE-2025-40778, October 22, 2025 [link](https://kb.isc.org/docs/cve-2025-40778) | `read` |
| <a id="r28"></a>28 | ISC, CVE-2025-40780, October 22, 2025 [link](https://kb.isc.org/docs/cve-2025-40780) | `read` |
| <a id="r29"></a>29 | R. Chirgwin, The Register, October 27, 2016, quotes the report of Dyn's Scott Hilton at length (the original can't be reached any more) [link](https://www.theregister.com/2016/10/27/how_many_internet_of_st_devices_knocked_out_dyn_fewer_than_you_expect/) | `read` |
| <a id="r30"></a>30 | B. Krebs, "DDoS on Dyn Impacts Twitter, Spotify, Reddit", October 21, 2016, with Dyn's statement [link](https://krebsonsecurity.com/2016/10/ddos-on-dyn-impacts-twitter-spotify-reddit/) | `read` |
| <a id="r31"></a>31 | BankInfoSecurity, "Botnet Army of 'Up to 100,000' IoT Devices Disrupted Dyn", October 2016 [link](https://www.bankinfosecurity.com/botnet-army-up-to-100000-iot-devices-disrupted-dyn-a-9486) | `read` |
| <a id="r32"></a>32 | AWS, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region", October 2025 [link](https://aws.amazon.com/message/101925/) | `read` |
| <a id="r33"></a>33 | S. Neuteboom, Cloudflare, "What came first: the CNAME or the A record?", January 14, 2026 [link](https://blog.cloudflare.com/cname-a-record-order-dns-standards/) | `read` |
| <a id="r34"></a>34 | Cloudflare, "Cloudflare 1.1.1.1 Incident on July 14, 2025" [link](https://blog.cloudflare.com/cloudflare-1-1-1-1-incident-on-july-14-2025/) | `read` |
| <a id="r35"></a>35 | RFC 8020, "NXDOMAIN: There Really Is Nothing Underneath", November 2016 [link](https://www.rfc-editor.org/rfc/rfc8020.txt) | `read` |
| <a id="r36"></a>36 | RFC 9609, "Initializing a DNS Resolver with Priming Queries", February 2025 [link](https://www.rfc-editor.org/rfc/rfc9609.txt) | `read` |
| <a id="r37"></a>37 | OpenJDK 26, `InetAddressCachePolicy.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/sun/net/InetAddressCachePolicy.java) | `read` |
| <a id="r38"></a>38 | glibc 2.42, `resolv/res_send.c` [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.42/resolv/res_send.c) | `read` |
| <a id="r39"></a>39 | D. Kaminsky, "Black Ops 2008: It's the End of the Cache As We Know It", Black Hat USA 2008 | `lit` |
| <a id="r40"></a>40 | RFC 8198, "Aggressive Use of DNSSEC-Validated Cache", July 2017 [link](https://www.rfc-editor.org/rfc/rfc8198.txt) | `read` |
| <a id="r41"></a>41 | Kubernetes, "Customizing DNS Service", with the standard settings of CoreDNS [link](https://kubernetes.io/docs/tasks/administer-cluster/dns-custom-nameservers/) | `read` |
| <a id="r42"></a>42 | K. Man and others, "DNS Cache Poisoning Attack Reloaded: Revolutions with Side Channels", ACM CCS 2020 | `lit` |
| <a id="r43"></a>43 | RFC 7873, "Domain Name System (DNS) Cookies", May 2016 [link](https://www.rfc-editor.org/rfc/rfc7873.txt) | `read` |
| <a id="r44"></a>44 | Google Public DNS, "Security Benefits", with the random case of letters and the cookies [link](https://developers.google.com/speed/public-dns/docs/security) | `read` |
| <a id="r45"></a>45 | Apple, "Reset the DNS cache in OS X", archived article of October 19, 2023 [link](https://support.apple.com/en-us/101481) | `read` |
| <a id="r46"></a>46 | systemd, resolved.conf(5), setting `Cache=` [link](https://www.freedesktop.org/software/systemd/man/latest/resolved.conf.html) | `read` |
| <a id="r47"></a>47 | ICANN RSSAC, RSSAC023, "History of the Root Server System", November 4, 2016 [link](https://www.icann.org/en/system/files/files/rssac-023-04nov16-en.pdf) | `read` |
