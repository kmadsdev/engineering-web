<!-- NW-11.64 | deep | S -->
# Forward vs Reverse Proxy
`NW-11.64` [Networking](../../README.md) › Traffic Delivery › Proxies & CDNs · about 51 minutes

A proxy is a computer in the middle: it takes a request, makes a new one out of it, and brings back the answer. A forward proxy works for those who ask, a reverse proxy for those who answer. Many company networks have one kind, and a large part of all websites stands behind the other. After this page you can say for any machine in the middle whom it serves, what it can read, and whether to believe what it says about the client.

**Needs**: [HTTP/1.1](../../http-versions/http-1-1/README.md). **Leads to**: [Proxy Servers (NGINX, Envoy, HAProxy)](../proxy-servers/README.md), [Layer 4 vs Layer 7 Balancing](../../load-balancing/layer-4-vs-layer-7-balancing/README.md), [TLS Inspection](../../../security/network-security/tls-inspection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Housekeeper & Market Counter</a></td><td>Why two helpers who do the same work serve opposite sides</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Proxy</a></td><td>The same two helpers between your browser and a website</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Proxy Roles -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Proxy Roles</h3>
    <h8>Who chose it, and what follows from that</h8></td>
    <td nowrap><code>PR-03</code></td><td><a href="#pr-03">Forward Proxy</a></td><td>What an office gets from sending everybody through one machine</td></tr>
    <tr><td nowrap><code>PR-04</code></td><td><a href="#pr-04">Reverse Proxy</a></td><td>What a shop gains if customers can reach only one address</td></tr>
    <tr><td nowrap><code>PR-05</code></td><td><a href="#pr-05">Proxy Settings & Interception</a></td><td>How a program learns of its proxy, and what changes if nobody tells it</td></tr>
    <tr><td nowrap><code>PR-06</code></td><td><a href="#pr-06">TLS Through a Proxy</a></td><td>Where the encryption ends, and so what the proxy can read and change</td></tr>
    <tr><td nowrap><code>PR-07</code></td><td><a href="#pr-07">Proxy Type Comparison</a></td><td>Forward, reverse, gateway, VPN, NAT: which one is standing in front of you</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 17 minutes</td></tr>
    <!-- Wire Bytes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Wire Bytes</h3>
    <h8>The same order, read on each stretch</h8></td>
    <td nowrap><code>WB-08</code></td><td><a href="#wb-08">One Request on Three Wires</a></td><td>What each proxy adds, drops and rewrites</td></tr>
    <tr><td nowrap><code>WB-09</code></td><td><a href="#wb-09">CONNECT Tunnels</a></td><td>How a proxy carries what it can't read, and what it still learns</td></tr>
    <tr><td nowrap><code>WB-10</code></td><td><a href="#wb-10">Client Address Across Proxies</a></td><td>Who can still say who is asking, and on whose word it rests</td></tr>
    <tr><td nowrap><code>WB-11</code></td><td><a href="#wb-11">Open Proxies</a></td><td>How a missing rule turns your proxy into everybody's</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>When a proxy was believed, or overlooked</h8></td>
    <td nowrap><code>RC-12</code></td><td><a href="#rc-12">Wikipedia & the British Filter (2008)</a></td><td>How a filter for two pages barred a country's editors without an account</td></tr>
    <tr><td nowrap><code>RC-13</code></td><td><a href="#rc-13">httpoxy (2016)</a></td><td>How a stranger could choose the proxy of somebody else's server</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Two proxies, a tunnel and a list</h8></td>
    <td nowrap><code>BY-14</code></td><td><a href="#by-14">Forward & Reverse Proxy</a></td><td>Two proxies in a row, and what each one writes</td></tr>
    <tr><td nowrap><code>BY-15</code></td><td><a href="#by-15">CONNECT & Trusted Slips</a></td><td>A tunnel that carries blindly, and three rules for barring somebody</td></tr>
    <tr><td nowrap><code>BY-16</code></td><td><a href="#by-16">Exercises</a></td><td>Three extensions, from easy to hard, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Looking things up</h8></td>
    <td nowrap><code>RF-17</code></td><td><a href="#rf-17">Misconceptions & Glossary</a></td><td>What people get wrong, and the words of the page</td></tr>
    <tr><td nowrap><code>RF-18</code></td><td><a href="#rf-18">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A house with three families and a market hall with one counter. No computer needed.

<a id="id-01"></a>
## `ID-01` Housekeeper & Market Counter
<!-- The Idea | A scene | Why two helpers who do the same work serve opposite sides -->
Three families live at 5 Mill Lane: the Lunds, the Brandts and the Okafors. None of them ever goes to the market. They share a housekeeper, Dina. They give her a list, and she goes.

Dina does more than walk. The families have agreed on rules with her, and she keeps them before she leaves the house. And if three families want the same thing, one walk is enough.

![Three pictures. The Lunds give Dina a list with apples and chocolate. Dina says no to the chocolate. She goes once and has apples for three families in her basket](./figures/dina.svg)
*Figure 1: Dina works for those who ask. She refuses, she saves walks, and the market sees only her.*

**The market hall** in the same town has forty stalls, but nobody may walk around in it. At the entrance is a counter, and behind it stands Cem. The traders pay him. He takes every order, fetches the things and hands over one basket. Today the Lunds want apples. Stall 17 sells them, and so does stall 31.

![A covered market from above: rows of stalls with striped roofs under a high arched roof of iron and glass](./figures/market-hall.jpg)
*Figure 2: A market hall in Derby, with a trader in each stall. In the hall of our story customers stay at the entrance, and somebody else finds the right stall for them. Photo: Paul the Archivist, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Market_Hall_interior,_Derby_1.jpg). Scaled down.*

![Three pictures. Dina orders apples at the counter. Cem sees that stall 17 is closed and goes to stall 31. He hands Dina two kilos of apples](./figures/cem.svg)
*Figure 3: Cem works for those who sell. A stall can close, move or be replaced, and no customer has to know.*

Dina and Cem do the same work: take an order, write a new one, bring back what comes. What differs is **whom they work for**. The families chose Dina, so she keeps their rules. The traders chose Cem, so he keeps theirs. And each hides the side that they work for: the market sees Dina and not the families, a customer sees Cem and not the stalls. The families know that they have a Dina, because they send her. A customer needn't know what stands behind Cem. When the two meet at the counter, one wish passes through three pairs of hands:

![Four people in a row: Lund, Dina, Cem and the trader of stall 31. Three orders pass between them. The Lunds know Dina, Dina knows Cem, Cem knows Dina and his stalls, the trader knows only Cem](./figures/chain.svg)
*Figure 4: One wish has become three orders. The Lunds don't know who sold the apples, and the trader doesn't know who eats them.*

**Hiding the families goes wrong on the day of the false coin.** The Brandts have put it into Dina's purse. Cem notices it and wants to bar the customer. But which customer? He has only ever seen one.

![Three pictures. Cem finds a false coin and writes Dina on his list. The next morning he refuses her order for the Lunds. At 5 Mill Lane all three baskets are empty](./figures/barred.svg)
*Figure 5: Cem's rule was sensible for a counter where everybody comes in person. Behind one Dina there are three families.*

**The cure** is a slip of paper. From now on Dina writes on each order for whom it is: "for: Brandt". Cem bars the Brandts, and the others go on buying. It has one weak point, and Rollo finds it within a day. He's a stranger who shops for himself. He writes "for: Lund" on a slip and pays with a false coin. Cem doesn't know him, so the slip counts for nothing, and he bars Rollo.

![Three pictures. Dina's slip says for Brandt, and Cem bars only the Brandts. Rollo comes with a slip that says for Lund and a false coin. Cem doesn't believe the slip and bars Rollo, not the Lunds](./figures/slip.svg)
*Figure 6: Anybody can write a slip. Cem believes only those that a helper he knows has brought.*

One last thing. Sometimes the Lunds give Dina a **sealed letter** for the jeweler. She takes it there and brings back a sealed answer. She knows to whom she went, when, and how thick the letters were. She doesn't know what's in them, so none of her rules about chocolate can help here. All she can do is refuse to go to that address.

<a id="id-02"></a>
## `ID-02` Proxy
<!-- The Idea |  | The same two helpers between your browser and a website -->
When you open a web page, your computer sends a request to another computer, and that one sends back the page. Often there are helpers in between. The word for them is **proxy**, somebody who acts in place of another.

![A laptop and a phone on the left lead to a forward proxy. Over the internet it reaches a reverse proxy, which passes the request on to server 31. Server 17 is closed](./figures/computer.svg)
*Figure 7: Dina stands on the side of the people who ask, Cem on the side of the shop. The internet lies between them.*

Computers recognize each other by their **address**, a number, much as telephones do. A website that gets a request from a proxy sees the proxy's address and no other. So the false coin happens here as well: if the website bars that address because of one troublemaker, everybody behind the proxy is shut out. And the cure is the same slip, a note in the request that says who has asked.

![Two laptops, a proxy and a website, twice. Above there's no note, and the website bars the proxy, so both laptops are out. Below the proxy adds a note, and only the Brandts' laptop is barred](./figures/note.svg)
*Figure 8: Without a note, two laptops look like one. The note helps only if the website has a reason to believe this proxy.*

| Word | In the scene | What it means |
|---|---|---|
| Client | the Lunds | the computer or program that asks |
| Server | a stall | the computer that answers |
| Proxy | Dina, Cem | a computer that takes a request, makes a new one, and brings back the answer |
| Forward proxy | Dina | a proxy that the client's side has chosen |
| Reverse proxy | Cem | a proxy that the server's side has chosen |
| Address | Dina's face at the counter | the number that a computer is reached at, and recognized by |
| Cache | one basket for three families | keeping an answer and giving it to the next one who asks the same |
| Note about the client | the slip "for: Brandt" | a line in the request in which a proxy writes who has asked it |
| Tunnel | the sealed letter | a proxy carries a message without being able to read it |

**Where the picture stops being true.** Dina walks once at a time and takes an hour. A proxy serves thousands of clients at the same moment, and passing something on takes it a tiny part of a second. Cem knows Dina's face. A computer only sees an address, and that address can belong to one person or to a whole country. A paper letter can be opened over steam. A message that computers have locked can't. There's one exception: a company can set up its laptops so that its own proxy may open each message, read it and lock it again. The laptop doesn't complain. And the families know that there's a Dina. Some proxies stand in the way without anybody having been asked.

**Where you've met it.** At a school or a company where some sites don't open: that was a Dina. A page that says "502 Bad Gateway": a helper in the middle got no usable answer from the next one. Mostly that's a Cem who reaches no stall, but a Dina who can't reach the shop says it too. A company called W3Techs looks at which such services websites use. In December 2026 about 36 of 100 websites stood behind one of the big rented ones [[1]](#r1), and shops with a Cem of their own aren't even counted.

**In one breath.** A proxy takes your request and makes a new one in its own name. A forward proxy was chosen by those who ask and keeps their rules, a reverse proxy was chosen by those who answer and keeps theirs. Each side then sees only the helper, so whoever wants to know who is really asking has to rely on a note, and a note is worth as much as the one who brings it.

What exactly does each helper write into the new request, and what can they see when the letter is sealed?

# Level 2: How it works
The house becomes an office, and the market hall becomes a web shop, `www.market.example`. Dina and Cem are now two programs, each on a computer of its own. Some words first:

- **Address** and **port**: `10.20.0.8:3128` means the computer 10.20.0.8 and on it the door 3128. Addresses that begin with `10.` are private: they work only inside one network, and other networks use the same ones ([IPv4 & IPv6](../../ip-addressing/ipv4-ipv6/README.md)).
- **Connection**: an open line between two programs. A request with one proxy on its way needs two of them.
- **HTTP** is the language of requests and answers. **`GET /apples`** asks for something, and the **header fields** below it add details, one per line, such as `Host: www.market.example`. `Host` says which site is meant, because one computer may serve many.
- **TLS** is the encryption under every address that begins with `https://`. It also proves who the other side is, with a **certificate**: a digital identity card for a name such as `www.market.example`. It's signed by an **authority**, a company whose signature your browser accepts. The browser checks it.
- **`CONNECT`** is the sealed letter: the request "connect me with that address, and then only carry". If Cem does the same for a stall, it's called **passthrough**.
- **Round trip**: the time for a message there and an answer back.
- **DNS** turns a name such as `www.market.example` into an address. Data travels in **packets**, small pieces that each carry the addresses of sender and receiver.

![The office network with the laptop 10.20.0.10 and Dina 10.20.0.8:3128. The shop's network with Cem 10.30.0.5 and the stalls 10.30.0.17 and 10.30.0.31, both on port 8080. Connection 1 runs inside the office, 2 between the proxies, 3 inside the shop](./figures/parts.svg)
*Figure 9: Three connections, numbered. To the internet, Dina shows the address 203.0.113.7 and Cem 198.51.100.80.*

1. The Lunds' laptop connects to Dina and sends the order with the full address of the shop.
2. Dina checks her rules, looks up the shop's address, connects to it and sends an order of her own.
3. Cem reads the path `/apples`, tries stall 17, then stall 31, and sends a third order there.
   Dina and Cem each write the address that they have seen into the header field **`X-Forwarded-For`**. That's the slip.
4. The answer comes back over the same three connections, in the other direction.

## Reference chain
| Parameter | Value | Origin |
|---|---|---|
| Laptops of Lund, Brandt, Okafor | 10.20.0.10, .11, .12 | set |
| Dina, forward proxy | 10.20.0.8:3128 inside, 203.0.113.7 outside | set |
| Cem, reverse proxy | 198.51.100.80 outside, 10.30.0.5 inside | set |
| Stalls, the servers for apples | 10.30.0.17:8080 (closed) and 10.30.0.31:8080 | set |
| Rollo | 192.0.2.66, without a proxy | set |
| Round trip laptop to Dina | 1 ms | set |
| Round trip from the office to Cem | 20 ms | set |
| Round trip Cem to a stall | 0.5 ms | set |
| Work of a stall on one order | 5 ms | set |
| Users who do damage on a given day | 1 in 100,000 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="pr-03"></a>
## `PR-03` Forward Proxy
<!-- Proxy Roles | Who chose it, and what follows from that | What an office gets from sending everybody through one machine -->
Dina stands at the only door of the office. Whoever runs the office uses her for four things:

| Job | What the office gets | Needs to read the content? |
|---|---|---|
| Rules for what goes out | with an **allow list**, machines reach only the names that they need. A program that was broken into can't send its loot to an address of its choice | no, if the rule is about sites. Yes, if it's about single pages |
| One log | who went where, and when | no |
| One address | all requests come from 203.0.113.7. A partner who admits only known addresses has to know one | no |
| Copies | 500 test machines load the same package of 80 MB: 40 GB over the office line without her, 80 MB with her cache (**calc**), if the answer may be kept ([HTTP Caching](../../../apis-backend/http-messages/http-caching/README.md)) | yes |

The last word is the catch. Dina reads and keeps only what isn't encrypted. For `https://` she just carries, and has names, times and sizes left ([PR-06](#pr-06)). A way around it is a cache with a name of its own, which the test machines ask on purpose. Verdaccio, a package server for JavaScript, works like this: it fetches from the big public one and keeps what it has fetched [[25]](#r25).

What it costs: she's a machine that everybody depends on. If she stops, the whole office is offline, so there are at least two of her. And her rules hold only if the firewall, the filter that decides which connections may pass, lets nobody else out: a laptop that can also connect directly just walks past.

Sources: [[25]](#r25)

<a id="pr-04"></a>
## `PR-04` Reverse Proxy
<!-- Proxy Roles |  | What a shop gains if customers can reach only one address -->
Customers know one name and one address, Cem's. Everything behind it can change while the shop is open:

- **Choice of the server**: by path, by load, or simply the next one if one is closed. Spreading load has its own page, [Layer 4 vs Layer 7 Balancing](../../load-balancing/layer-4-vs-layer-7-balancing/README.md).
- **One place for encryption.** The certificate and its key lie with Cem and not on forty machines.
- **One place for limits, logins and copies**, before a request costs a server any work.
- **Slow customers** hold a connection to Cem, not to a server that could be doing something better.

This is Cem in NGINX, a program that many sites use as their reverse proxy. The first block lists the stalls, the second says at which door Cem stands, shows his certificate, and lists what he writes into each new order. It wasn't run for this page, it's held against the manual [[2]](#r2):

```nginx
upstream apples {                       # upstream = the servers behind Cem. By default the next one is tried on an error or a timeout
    server 10.30.0.17:8080;
    server 10.30.0.31:8080;
}
server {
    listen 443 ssl;
    ssl_certificate     /etc/nginx/market.crt;
    ssl_certificate_key /etc/nginx/market.key;
    location / {
        proxy_pass http://apples;
        proxy_connect_timeout 1s;                                         # the default is 60 s
        proxy_set_header Host              www.market.example;            # without this line: "apples"
        proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;    # the slip, with the address Cem saw
        proxy_set_header X-Forwarded-Proto https;                         # the stall gets plain HTTP. This says how the customer came
        proxy_set_header Proxy             "";                            # drops a field that has done harm, see RC-13
    }
}
```

Three accidents come with it. A closed stall refuses at once, but a dead one says nothing, and by default Cem waits 60 seconds for a connection before he tries the next. Without the `Host` line the stall gets the name `apples`, and builds links to a site that doesn't exist. And if the stalls can be reached from the internet as well, everybody who finds 10.30.0.31's outer address goes around the counter, with all its limits and logins. **A stall accepts connections from Cem and from nobody else.** The firewall does that, not a header.

What it costs: a second connection for each request, with ports and memory ([Sockets & Ports](../../tcp/sockets-ports/README.md) counts them), and one more machine that can answer with an error. 502 means that Cem got no usable answer, 504 that he waited too long ([5xx Server Errors](../../../apis-backend/http-status-codes/5xx-server-errors/README.md)).

Sources: [[2]](#r2)

<a id="pr-05"></a>
## `PR-05` Proxy Settings & Interception
<!-- Proxy Roles |  | How a program learns of its proxy, and what changes if nobody tells it -->
Nobody has to tell customers about Cem: his address is simply what the shop's name leads to. The laptop, though, has to know Dina. There are three ways to tell it.

**Variables**, for command-line programs and many libraries:

```bash
export http_proxy=http://10.20.0.8:3128
export https_proxy=http://10.20.0.8:3128
export no_proxy=localhost,127.0.0.1,.mill-lane.example
```

The first part of the name says which addresses are meant, the value says how to reach Dina. So `https_proxy=http://...` is no mistake. It means: for `https://` pages, talk to Dina in plain HTTP and ask her for a tunnel. How `no_proxy` is read differs from program to program. In curl, a command that fetches addresses, a name with a dot in front stands for the whole domain, and networks such as `10.0.0.0/8` work only since version 7.86.0 [[3]](#r3).

**A PAC file**, a small JavaScript function that the browser asks for every address [[4]](#r4):

```js
function FindProxyForURL(url, host) {
  if (dnsDomainIs(host, ".mill-lane.example")) return "DIRECT";
  return "PROXY 10.20.0.8:3128; DIRECT";
}
```

`PROXY` means "through this one", `DIRECT` means "without a proxy". The last word decides what happens when Dina is ill. With `; DIRECT` the browser goes by itself, and her rules are gone with her. Without it, nothing works until she's back. For convenience you want the first, for a rule that must hold the second.

**Automatic search**: the browser asks the network whether there's a PAC file. That lets the network choose the proxy, and in a café the network belongs to a stranger.

**Who looks up the name?** Dina does, because the laptop connects only to her and hands her the name. With an HTTP proxy, Chrome leaves the lookup to the proxy [[5]](#r5). So a page can open through Dina although `dig`, a command that looks up names, finds nothing on the same laptop, and the other way round. Chrome also never sends `localhost` and `169.254.x.x` to a proxy, unless told to.

**And if nobody asked for it?** Imagine a man who stands in front of 5 Mill Lane, wears Dina's coat and takes the list out of everybody's hand. An **interception proxy**, also called a transparent proxy, sits in the network and picks up connections that were meant for somebody else. On public networks, such as a hotel's, it's a common way to demand a login before anything else opens [[6]](#r6). It's also a way to put a cache in front of people without setting up each browser [[24]](#r24), and providers have filtered with it ([RC-12](#rc-12)).

![Above, a browser that is set to use Dina sends her GET with the full address. Below, a browser that knows of nobody sends an ordinary GET to a website, and an interceptor takes the connection](./figures/interceptor.svg)
*Figure 10: The request tells the difference. A browser that knows of its proxy sends the full address, a browser that doesn't sends only the path.*

- The client doesn't know, so it can neither log in to the proxy nor avoid it, and it blames the website for errors.
- Neither side has agreed to it. RFC 9110, the standard of HTTP, puts it bluntly: at the level of the protocol, such a machine can't be told from an attacker on the way, because an attacker does exactly the same [[6]](#r6).
- With `https://` it can only carry or refuse. It can't show a certificate for the website, so the browser stops with a warning, unless a certificate of the interceptor was installed on the device beforehand.

Whether it's "good" isn't a property of the technology. Ask who chose it, and who was told.

Sources: [[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[24]](#r24)

<a id="pr-06"></a>
## `PR-06` TLS Through a Proxy
<!-- Proxy Roles |  | Where the encryption ends, and so what the proxy can read and change -->
What a proxy may see isn't decided by its kind. It's decided by the place where the encryption ends.

![Six ways through a proxy, drawn as lines from client over proxy to server. In plain HTTP both halves are readable. In a CONNECT tunnel and in passthrough one encrypted line runs through. In the other three the proxy ends the encryption and can read everything](./figures/where-it-ends.svg)
*Figure 11: Where the line goes through the ring, the proxy only carries. Where it ends in a full dot, the proxy reads, and may change what it likes.*

| Way | Whose certificate does the client see? | What the proxy can still do |
|---|---|---|
| Plain HTTP, through either | none, there is no certificate | read, keep and change everything |
| CONNECT through Dina | the website's | allow or refuse a name and port, cut the line, count bytes |
| Dina opens it | one that Dina made, accepted because the company installed her as an authority | filter, scan, log, change |
| Cem ends it | the shop's, which Cem holds | all of a reverse proxy's work |
| Cem passes it through | the shop's, which the stall holds | choose a stall by the name of the site, which the client's first message says in the open ([WB-09](#wb-09)) |

**Dina with a seal of her own**: the company has told its laptops to accept Dina as an authority. So she opens each letter, reads it, and seals it again with a certificate that she has made herself. This is called [TLS Inspection](../../../security/network-security/tls-inspection/README.md). It's common enough to be measured. A study of 2017 found that 4.0 % of connections for Firefox updates, 6.2 % of those to some shops and 10.9 % of those from the US to Cloudflare had been opened on the way, many of them by virus scanners and office devices [[7]](#r7). The browser then trusts whatever Dina trusts: if she checks certificates badly, nobody does.

**Behind Cem** the last stretch is often plain HTTP. Whoever can listen inside the shop's network reads everything there. Sealing it anew helps, with one trap in the defaults: NGINX encrypts to `https://` servers, but doesn't check their certificate, because `proxy_ssl_verify` is `off` [[2]](#r2).

Sources: [[2]](#r2)[[7]](#r7)

<a id="pr-07"></a>
## `PR-07` Proxy Type Comparison
<!-- Proxy Roles |  | Forward, reverse, gateway, VPN, NAT: which one is standing in front of you -->
Ask two questions of any box in the middle: who chose it, and does it make a new request or only pass packets on?

| Kind | Chosen by | What it does with a request | The other side sees |
|---|---|---|---|
| Forward proxy | the client's side | ends it and writes a new one, or carries a tunnel | the proxy's address |
| Reverse proxy | the server's side | ends it and writes a new one | the proxy's address |
| Interception proxy | whoever runs the network | picks it up on the way | its own address, or a copied one |
| [API gateway](../../../apis-backend/api-gateway/gateway-routing/README.md) | the server's side | a reverse proxy that knows the program's calls, logins and limits | the gateway's address |
| [CDN](../content-delivery-networks/README.md), content delivery network | the server's side | a reverse proxy in many cities, with copies | the CDN's address |
| [VPN](../../other-protocols/vpns/README.md), an encrypted line into another network | the client's side | passes all packets on, not only web requests | the VPN's address |
| [NAT](../../ip-addressing/private-addresses-nat/README.md), address translation in a home router | the network | rewrites addresses in packets and never reads the request | the router's address |

**When to take which.** To control what leaves, take a forward proxy with an allow list. To publish a service, take a reverse proxy, also in front of a single server: a second one can then be added without anybody noticing. To protect people from being known, take neither alone.

**Two proxies in a row** hide who from where to. One Dina hides you from the shop, but she herself knows both. So you put a sealed letter into a sealed letter: the first helper opens the outer one and finds only "take this to the second", who is employed by somebody else.

![You, relay 1, relay 2 and a website in a row. Relay 1 sees who, not where to. Relay 2 sees where to, not who. The website sees relay 2](./figures/relay.svg)
*Figure 12: The knowledge is cut in two. Only if both relays put their notes together does the whole picture come back.*

Apple's iCloud Private Relay is built like this. The first relay is run by Apple and sees the user's address, but the name of the website reaches it encrypted. The second is run by another company. It decrypts the name, assigns a new address and connects to the site [[16]](#r16). Both work for the client's side, like Dina, and a website sees the same as with her: many people behind one address, and no slip.

**What it costs in time**, computed by `flow.py` from the reference chain:

| Order of apples, first contact | Time |
|---|---:|
| plain HTTP, Dina has a copy | 2.0 ms |
| plain HTTP through Dina | 48.5 ms |
| `https://` without Dina | 66.5 ms |
| `https://` through her tunnel | 70.5 ms |

Through a tunnel there are no copies: each order goes the whole way. The tunnel itself costs 4 ms. By hand: the laptop goes to her four times, to connect, to ask for the tunnel, to agree on the encryption and to order, and each time is a round trip of 1 ms. That's the whole price only because Dina is as far from the shop as the laptop is. In general the last three trips change as well:

**extra time = 4 × (laptop to Dina) + 3 × (Dina to shop) − 3 × (laptop to shop)**, all of them round trips.

If Dina is 100 ms away from everybody and the shop is 20 ms from the laptop, that's 400 + 300 − 60 = 640 ms. A proxy next door costs little, one far off the way is felt on every page.

Sources: [[16]](#r16)

Now to the bytes: what exactly stands on each of the three wires, and which lines did the helpers add?

# Level 3: Under the hood
The same order for apples, now as bytes and in milliseconds. Then the places where a machine in the middle is believed too much.

<a id="wb-08"></a>
## `WB-08` One Request on Three Wires
<!-- Wire Bytes | The same order, read on each stretch | What each proxy adds, drops and rewrites -->
The Lunds' order becomes three requests. Two small proxies from [Build your own](#by-14) sent these:

```text
$ python3 step2.py
Cem: stall 17 doesn't open, I try the next one

Wire 1: Lund -> Dina, 88 bytes
GET http://www.market.example/apples HTTP/1.1
Host: www.market.example
Accept: */*

Wire 2: Dina -> market, 126 bytes
GET /apples HTTP/1.1
Host: www.market.example
Accept: */*
Via: 1.1 dina
X-Forwarded-For: 10.20.0.10
Connection: close

Wire 3: Cem -> stall 31, 148 bytes
GET /apples HTTP/1.1
Host: www.market.example
Accept: */*
Via: 1.1 dina, 1.1 cem
X-Forwarded-For: 10.20.0.10, 203.0.113.7
Connection: close

The Lunds get: 2 kilos of apples
```

- **The first line.** A client that knows of its proxy sends the full address, called *absolute-form*. To a server it sends only the path, *origin-form* [[8]](#r8). That's how Dina knows where to go. If the address and `Host` disagree, she has to go by the address and write a new `Host` [[8]](#r8). A program that checks one and connects to the other can be fooled.
- **`Via`** names each proxy on the way. A proxy that finds its own name there has found a loop. NGINX adds none by itself: with the block in [PR-04](#pr-04), wire 3 would carry only `1.1 dina`.
- **`X-Forwarded-For`** is the slip. Dina writes the laptop's address, Cem adds the address that he saw, which is Dina's. The connection of wire 3 comes from 10.30.0.5, and that's all the stall can see for itself.
- **`Connection`** is about one stretch only, so each proxy writes its own. [Headers](../../../apis-backend/http-messages/headers/README.md) shows which other fields end at each machine.
- **Everything else passes.** A proxy must hand on fields that it doesn't know, unless it's set up to block them [[6]](#r6).

![Slow motion in eleven steps. Wire 1 goes from the laptop to Dina, wire 2 from Dina to Cem, stall 17 refuses, wire 3 goes from Cem to stall 31, and the apples come back over all three](./figures/three-wires.svg)
*Figure 13: Three requests, one after the other. No byte of the laptop's connection ever reaches the shop. Times from flow.py.*

```text
$ python3 flow.py
 1.00 ms  the laptop is connected to Dina and sends wire 1
 1.50 ms  Dina has it, checks her rules, looks up the hall
21.50 ms  Dina is connected to Cem and sends wire 2
31.50 ms  Cem has it and tries stall 17
32.00 ms  stall 17 refuses, Cem tries stall 31
32.50 ms  Cem is connected to stall 31 and sends wire 3
32.75 ms  stall 31 has it and works
37.75 ms  stall 31 answers
38.00 ms  Cem has the answer and passes it on
48.00 ms  Dina has it, and may keep a copy
48.50 ms  the laptop has the apples
...
```

By hand: two round trips of 1 ms (connect, order), two of 20 ms, three of 0.5 ms (17 refuses, connect to 31, order) and 5 ms of work make 2 + 40 + 1.5 + 5 = 48.5 ms. Left out are Dina's lookup of the name and the programs' own work. In practice both proxies keep their connections open, and the second order needs no new ones ([HTTP/1.1](../../http-versions/http-1-1/README.md)). There, a request also has to end at the same byte for both proxies, or a stranger can hide a second one in it.

Sources: [[6]](#r6)[[8]](#r8)

<a id="wb-09"></a>
## `WB-09` CONNECT Tunnels
<!-- Wire Bytes |  | How a proxy carries what it can't read, and what it still learns -->
For the sealed letter the laptop asks for something else: not "bring me this", but "connect me with that door".

```text
CONNECT www.jeweler.example:443 HTTP/1.1
Host: www.jeweler.example:443

HTTP/1.1 200 Connection established

16 03 01 ...                              from here on: bytes of the laptop and the jeweler, not HTTP for Dina
```

Up to here Dina takes part: she reads the line, compares the name with her list, opens a connection to the jeweler and answers `200`. After it, the standard restricts her to "blind forwarding of data, in both directions" [[6]](#r6). Before computers, this was a job:

![An old office switchboard: a black desk with two fields of sockets, red cords plugged in between them, a dial and a handset](./figures/switchboard.jpg)
*Figure 14: A telephone switchboard for operators. A cord joins two lines. The operator knows who is connected with whom and for how long. Photo: Chris Woodrich, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Western_Electric_551-A_manual_telephone_switchboard,_EMS_Museum,_Heritage_Village,_Kingsville,_Ontario,_2026-10-04.jpg). Scaled down.*

An operator could listen in. With TLS, Dina hears only noise, apart from the opening. The client's opening, the **ClientHello**, is sent before any key exists, and it says which site is meant, because one address may hold many [[9]](#r9):

```text
$ python3 hello.py
16 03 01 06 0f   record: handshake, then its length
01 00 06 0b      message: ClientHello, then its length
...
00 00 00 18   extension 0, server name, 24 bytes
00 16 00 00 13   a list of 22 bytes, a host name, 19 bytes
77 77 77 2e 6a 65 77 65 6c 65 72 2e 65 78 61 6d 70 6c 65   www.jeweler.example
```

The length of the whole message depends on the version of the TLS library: 208 bytes with the Python that comes with macOS, 1,556 with a newer one that offers more kinds of keys. The 28 bytes of the name part are the same. The server's first answer, the ServerHello, is readable too. In TLS 1.3 everything after it is encrypted [[10]](#r10).

| Dina learns | From where | Can it be hidden? |
|---|---|---|
| name and port | the CONNECT line | no, she has to connect to it |
| the name once more | the ClientHello | yes, with **Encrypted Client Hello**, a standard since March 2026 [[11]](#r11). A name for show stands in its place |
| the server's certificate, with the names in it | the answer to the ClientHello | readable up to TLS 1.2, encrypted in TLS 1.3 |
| when, how long, how many bytes each way | counting | only by sending more than needed |
| the path, the fields, the content, passwords | | hidden by TLS |

**A limit of allow lists follows from this.** Dina compares the name in the CONNECT line. Which `Host` stands inside the tunnel she can't see. If the name on her list leads to a big rented Cem that serves millions of sites, a client may ask him for another one of them. Cem can refuse a request whose `Host` doesn't fit the connection, and there's an answer for it, 421 [[6]](#r6). If the ClientHello names another site than the CONNECT line, Dina can refuse without opening anything, because she sees both. A `Host` that differs inside the encryption stays hidden from her: there she has to rely on Cem, or open the letter.

Sources: [[6]](#r6)[[9]](#r9)[[10]](#r10)[[11]](#r11)

<a id="wb-10"></a>
## `WB-10` Client Address Across Proxies
<!-- Wire Bytes |  | Who can still say who is asking, and on whose word it rests -->
Each new connection replaces the client's address by the proxy's. What the client's side doesn't write down is lost for good. There are three ways to write it down:

| Way | Where it stands | Works if the proxy can't read the content? |
|---|---|---|
| `X-Forwarded-For` | a field in each request | no |
| `Forwarded` | the same in a standard form | no |
| PROXY protocol | a short head before the first byte of the connection | yes |

**The third** is for a Cem who passes sealed letters through. He can't write into the request, so he writes in front of it. To a stall this would arrive, for a visit from Dina's port 40017:

```text
PROXY TCP4 203.0.113.7 198.51.100.80 40017 443\r\n        48 bytes: who, to which address, from port, to port
16 03 01 ...                                              then the client's own bytes, untouched
```

This is version 1, a line of text. Version 2 says the same in binary, so sender and receiver have to agree on one [[12]](#r12).

The receiver has to be set up for it. It must not guess whether the line is there: whoever could connect directly would write a line of their own and be anybody [[12]](#r12). And the line is about a whole connection, so a proxy that sends requests of many clients over one connection must not use it [[12]](#r12).

**All three are claims.** The rule is the same as at the counter: believe an entry only if a machine that you trust has added it. Suppose the laptop makes up a first entry, and Dina adds hers behind it. Then stall 31 gets:

```text
X-Forwarded-For: 192.0.2.1, 10.20.0.10, 203.0.113.7
                 made up    Dina saw    Cem saw            the connection itself comes from 10.30.0.5, Cem
```

The stall reads from the right. The last entry was written by Cem, who is the shop's own, so it's true: the order came from 203.0.113.7. The one before it was written by whoever has that address. It counts only if the shop trusts Dina. What stands left of it was there before Dina saw the request, and it's worth nothing. So with n proxies of your own in a row, and no way around them, the nth entry from the right is the address that asked you. A list of trusted addresses does the same and survives a new proxy: [Headers](../../../apis-backend/http-messages/headers/README.md) has the function for it. [Step 4](#by-15) shows what the two wrong rules do. Two things are easy to miss:

- **Dina decides whether there's a slip.** Squid, a forward proxy in wide use, by default appends the client's address to the list (documented up to version 7), and one line of its settings makes it say `unknown` or nothing [[13]](#r13). An office may have good reasons not to tell the world its inner addresses.
- **10.20.0.10 isn't a person.** Thousands of offices have a laptop with that address. Whoever limits or bars by it needs the pair of helper and address ([exercise 2](#by-16)).

**How bad is a shared address?** Suppose one user in 100,000 does damage on a given day, and each time the address is barred for that day. With N users behind it, this happens on a share of 1 − (1 − 1/100,000)^N of all days. For N = 100,000 that's 1 − 1/e = 63.2 %. How large providers really treat shared addresses was measured in [Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md).

![A curve over the number of users behind one address. Up to 1,000 users it stays below 1 percent, at 69,314 it reaches 50 percent, at a million nearly 100](./figures/shared.svg)
*Figure 15: A bar by address is harmless for a household and hits a whole country nearly every day. Computed by ban.py from a set value, 1 user in 100,000 a day, not from a measurement. The horizontal axis multiplies by ten with each step.*

Sources: [[12]](#r12)[[13]](#r13)

<a id="wb-11"></a>
## `WB-11` Open Proxies
<!-- Wire Bytes |  | How a missing rule turns your proxy into everybody's -->
Dina goes wherever she's told to. If a stranger can give her orders, they shop in your name: their requests come from your address, and she stands inside your network, where doors are open that nobody outside can reach.

A proxy that serves anybody is called an **open proxy**. It has two locks, and it needs both:

1. **Who may ask?** Only the office network, or somebody with a login. For that the proxy answers 407 with a field `Proxy-Authenticate`, and the client asks again with `Proxy-Authorization`. It isn't the website's 401: the login is for this proxy and ends there [[6]](#r6). With the simplest method, Basic, and a proxy that's reached over plain HTTP, the password can be read by whoever listens in the office.
2. **Where may they go?** Only to ports for the web, and never back inside. The standard names port 25 as its example: through a tunnel to it, a stranger could send spam in your name [[6]](#r6).

Squid's own default admits only its own computer. With an allow list for the office it looks like this. It wasn't run for this page, it's held against the file of version 7.3 [[14]](#r14):

```text
http_port 10.20.0.8:3128                  # only the inner address. With the port alone, she listens on all of them

acl office     src 10.20.0.0/24
acl shops      dstdomain -n .market.example .jeweler.example
acl inside     dst 10.0.0.0/8 172.16.0.0/12 192.168.0.0/16 fc00::/7
acl SSL_ports  port 443
acl Safe_ports port 80 443

http_access deny  !Safe_ports
http_access deny  CONNECT !SSL_ports
http_access deny  to_localhost            # 127.0.0.0/8 and relatives, a list that Squid brings along
http_access deny  to_linklocal            # 169.254.0.0/16, where clouds hand out keys to their servers
http_access deny  inside
http_access allow office shops
http_access deny  all
```

The rules are read from top to bottom, and the first that fits decides. The `-n` matters too: without it Squid asks for the name of a bare address, and whoever owns the address decides what that name is. The classic accident is an `allow office` above the `deny` lines, and they never get a turn. The last line is needed as well. Without it, the default is the opposite of the last rule that stands there [[15]](#r15).

**Check the address, not the name.** Anybody can let a name that they own point to 10.30.0.17. So the test comes after the lookup, on the address that the proxy then really connects to ([exercise 3](#by-16)). The same holds for each program that fetches addresses for its users, such as a preview of links. It's a forward proxy that nobody calls by that name, and the attack on it is [Server-Side Request Forgery](../../../security/web-vulnerabilities/server-side-request-forgery/README.md).

Sources: [[6]](#r6)[[14]](#r14)[[15]](#r15)

<a id="rc-12"></a>
## `RC-12` Wikipedia & the British Filter (2008)
<!-- Real Cases | When a proxy was believed, or overlooked | How a filter for two pages barred a country's editors without an account -->
**What people saw.** On Friday, 5 December 2008, readers in the United Kingdom found one Wikipedia page missing, about a record album of 1976. Depending on their provider they got an error 404, a notice or an empty page [[17]](#r17). But something else had broken that had nothing to do with this page. People with these providers who edited without an account could no longer edit anything.

**What happened inside.** The Internet Watch Foundation, which keeps a list of addresses with images of child abuse for British providers, had put two addresses on it: the page and the page of its picture, the album's cover [[18]](#r18). The Register counted six providers that now sent all traffic for Wikipedia through a few proxies [[19]](#r19). Their filters worked in two stages:

1. The network picks out all traffic to the IP address of any site on the list.
2. This traffic goes through a proxy, which compares the full address and blocks only what's on the list [[18]](#r18).

![Before the filter, two readers and a vandal reach Wikipedia with three different addresses. With the filter all three go through the provider's proxy, and Wikipedia sees a single address, which it bars](./figures/wikipedia.svg)
*Figure 16: The filter was exact about pages and blind about people. The first stage sent every request for Wikipedia through the proxy.*

So all of a provider's customers now came to Wikipedia from a handful of addresses. Its volunteers bar vandals without an account by address. Vandals came as on any day, the shared addresses were barred, and with them everybody else behind them. Editors with an account weren't affected [[18]](#r18)[[19]](#r19).

**The line that was missing.** Several of these proxies didn't add `X-Forwarded-For`. The volunteers' own summary names three groups of providers and adds a bitter detail: one of them had run over 200 interception proxies for about seven years before, all with the field, and that had given Wikipedia no trouble for much of the time [[20]](#r20). The field alone wasn't enough either. Because anybody can write it, Wikimedia believes only proxies on a list of its own, and getting onto it takes time [[20]](#r20).

| When | What |
|---|---|
| 5 December | the two addresses go on the list. By 15:13, a little over 3 hours after the start, the volunteers have identified the two addresses [[18]](#r18) |
| 7 December | the Wikimedia Foundation speaks of "tens of thousands" of editors who are shut out [[21]](#r21) |
| 8 December, 14:50 UTC | Wikimedia has put the providers whose proxies add the field on its list of trusted proxies, where possible. Their customers get their own addresses back [[20]](#r20) |
| 9 December | the Internet Watch Foundation takes the page off its list, because of how long the picture had existed and how widely it could be found. Its aim is to make such pictures harder to get, and here, it says, its efforts had "the opposite effect" [[19]](#r19) |
| after a few days of talks | some providers add `X-Forwarded-For` [[17]](#r17) |

**What to take from it.** A bar by address assumes that an address is a person, and somebody else can end that assumption overnight, without a message. Offer another handle, and make sure that people can still get it from behind a barred address. Accounts helped those who already had one. The others couldn't register at first, because the bar covered that too [[18]](#r18). Then administrators were asked to leave registration open and bar only editing without an account [[20]](#r20). Watch how many users come from one address before you bar it. In the language of the house: somebody put a Dina in front of every door in the country, didn't tell the families, and forgot to give her slips.

<a id="rc-13"></a>
## `RC-13` httpoxy (2016)
<!-- Real Cases |  | How a stranger could choose the proxy of somebody else's server -->
**What people saw.** The report tells of no outage. In July 2016 an engineer at Vend, a company for shop software, found a program that could be made to send its own calls through a stranger's machine [[22]](#r22).

**What happened inside.** Two old customs share one name:

- CGI, an early way to start a program for each web request, hands over the header fields as variables. The name is written in capitals with `HTTP_` in front [[23]](#r23). A field `Accept` becomes `HTTP_ACCEPT`.
- Many programs read their forward proxy from the variable `HTTP_PROXY`.

So a field called `Proxy`, which no browser ever sends, becomes the setting for the forward proxy:

![A stranger sends a request with the field Proxy: 192.0.2.66. In the website's program it becomes HTTP_PROXY. The program's own call goes to the stranger's machine instead of the payment service](./figures/httpoxy.svg)
*Figure 17: The visitor chooses the server's Dina. Everything that the program then asks for over plain HTTP passes the stranger's desk.*

**The cause** wasn't one wrong line but two sensible rules that nobody had held against each other. The confirmed cases were PHP in its usual set-ups (php-fpm, mod_php), and Python and Go only where they ran as CGI. In each, a library had to believe the variable, and the program had to make calls over `http://` during a request [[22]](#r22). Some had noticed early: the Perl library libwww-perl in March 2001, curl a month later [[22]](#r22). That's why curl takes `http_proxy` only in small letters to this day, while all its other proxy variables may be written in capitals [[3]](#r3).

**What was changed.** The report advised every site to drop the field `Proxy` at the entrance, which costs nothing because the field has no honest use. In NGINX that's `fastcgi_param HTTP_PROXY "";` in front of PHP, and `proxy_set_header Proxy "";` where it passes requests on over HTTP. The Cem of [step 2](#by-14) drops it too. Python (from 2.7.13 and 3.4.6 on) and Go (from 1.7 on) stopped believing the variable under CGI [[22]](#r22). Calls over `https://` weren't affected, because programs take their proxy from another variable for them [[22]](#r22).

**What to take from it.** "Who chose this proxy?" is a question for your own servers as well. In the language of the house: a customer at the counter handed in a slip that said "from now on, Rollo does your shopping", and the stall obeyed.

# Build your own
Dina, Cem and two stalls in Python 3.9 or later, with nothing but its standard library. The four steps stand here whole. What all of them share, 100 lines for connections, a stall and a jeweler, is in [house.py](./build/house.py): download it first. They all live on 127.0.0.1, your own computer. So a small phone book, `PLAYS`, remembers which port belongs to whom, and `ADDRESS` gives each of them the address from the reference chain. Both are in `house.py`. Save all files in one folder as `step1.py` to `step4.py`: each step uses the ones before.

<a id="by-14"></a>
## `BY-14` Forward & Reverse Proxy
<!-- Build Your Own | Two proxies, a tunnel and a list | Two proxies in a row, and what each one writes -->
**Step 1** is Dina in front of one stall. `Machine`, `listen`, `ask` and `Stall` come from `house.py`. Look at `next_request`: that's the moment in which one request ends and another begins.

```python
# Step 1: Dina, a forward proxy, between a family and a stall. Run: python3 step1.py
from house import *

class Proxy(Machine):
    def next_request(self, me, path, host, slip):   # the new order that a proxy writes
        ends_here = {"connection", "keep-alive", "te", "upgrade", "proxy-connection", "proxy-authorization", "proxy"}
        ends_here |= {n.strip().lower() for n in self.listed("Connection").split(",")}
        ours = {"host", "via", "x-forwarded-for"}
        kept = [f"{n}: {v}" for n, v in self.headers.items() if n.lower() not in ends_here | ours]
        via = ", ".join(filter(None, [self.listed("Via"), f"1.1 {me.lower()}"]))
        return "\r\n".join([f"GET {path} HTTP/1.1", f"Host: {host}", *kept, f"Via: {via}",
                            f"X-Forwarded-For: {slip}", "Connection: close", "", ""]).encode()

class Dina(Proxy):                                  # the forward proxy
    def do_GET(self):
        if self.odd():
            return
        found = re.fullmatch(r"http://([A-Za-z0-9.-]+)(/.*)", self.path)
        if not found:
            return self.say(400, "Dina: which shop? I need the full address")
        host, path = found[1].lower(), found[2]
        if "chocolate" in unquote(path).lower():
            return self.say(403, "Dina: no chocolate before dinner")
        if host + ":80" not in INTERNET:
            return self.say(502, "Dina: I can't find that shop")
        try:                                        # her slip says who asked her, not what they claim
            reply = ask("Dina", "market", INTERNET[host + ":80"], self.next_request("Dina", path, host, self.address()))
        except OSError:
            return self.say(502, "Dina: the shop doesn't answer")
        self.close_connection = True
        self.wfile.write(reply.replace(b"\r\n", b"\r\nVia: 1.1 dina\r\n", 1))

if __name__ == "__main__":
    INTERNET["www.market.example:80"] = listen(Stall)
    dina = listen(Dina)
    for path in ("/apples", "/chocolate"):
        reply = order("Lund", path, dina).splitlines()
        print(f"Lund asks for {path}: {reply[0]} | {reply[-1]}")
    print(f"requests that left the house: {sum(me == 'Dina' for me, _, _ in WIRES)}")
```

```text
$ python3 step1.py
Lund asks for /apples: HTTP/1.1 200 OK | 2 kilos of apples
Lund asks for /chocolate: HTTP/1.1 403 Forbidden | Dina: no chocolate before dinner
requests that left the house: 1
```

The chocolate never left the house. The rule is a toy, though: it looks for a word in the address, and a shop that calls its chocolate `/item/7` gets it past her. Serious rules name what's allowed, not what's forbidden.

`odd`, also from `house.py`, refuses what a proxy can't read safely: two `Host` lines, a request with a body, a sign that isn't plain text. A real proxy handles bodies, and that's where most of its work lies.

**Step 2** adds Cem. He knows which stall sells what, and goes on to the next one if the first doesn't open.

```python
# Step 2: Cem, a reverse proxy in front of the stalls. Stall 17 is closed. Run: python3 step2.py
from step1 import *

SELLS = {"/apples": ["stall 17", "stall 31"]}       # nobody outside ever sees this list
PORT = {"stall 17": 1}                              # port 1 of this computer: nobody listens there

class Cem(Proxy):
    def do_GET(self):
        if self.odd():
            return
        if self.headers["Host"].lower() != "www.market.example" or not self.path.startswith("/"):
            return self.say(404, "Cem: that isn't this hall")
        slip = ", ".join(filter(None, [self.listed("X-Forwarded-For"), self.address()]))
        for name in SELLS.get(self.path.split("?")[0], []):
            try:                                    # he chooses the stall, the customer doesn't
                reply = ask("Cem", name, PORT[name], self.next_request("Cem", self.path, "www.market.example", slip))
            except OSError:
                print(f"Cem: {name} doesn't open, I try the next one")
                continue
            self.close_connection = True
            return self.wfile.write(reply)
        self.say(502, "Cem: no stall can serve that")

if __name__ == "__main__":
    PORT["stall 31"] = listen(Stall)
    INTERNET["www.market.example:80"] = listen(Cem)
    reply = order("Lund", "/apples", listen(Dina))
    for number, (me, to, request) in enumerate(WIRES, 1):
        print(f"\nWire {number}: {me} -> {to}, {len(request)} bytes\n{request.decode().strip()}")
    print(f"\nThe Lunds get: {reply.splitlines()[-1]}")
```

`python3 step2.py` prints the three wires that stand in [WB-08](#wb-08). New is the third one, and in it the second address on the slip.

<a id="by-15"></a>
## `BY-15` CONNECT & Trusted Slips
<!-- Build Your Own |  | A tunnel that carries blindly, and three rules for barring somebody -->
**Step 3** is the sealed letter. `tunnel` and `jeweler` in `house.py` play the two ends. Two copies run at the same time, one for each direction, because either side may speak first.

```python
# Step 3: CONNECT. Dina carries a sealed letter, but only to addresses on her list. Run: python3 step3.py
from step1 import *

ALLOWED = {"www.jeweler.example:443"}               # name and port. Everything else is refused
LOG = []

class Carrier(Machine):
    def do_CONNECT(self):
        if self.path not in ALLOWED or self.path not in INTERNET:
            LOG.append(f"{self.address()} CONNECT {self.path[:60]!r} refused")
            return self.say(403, "Dina: not on my list")
        try:
            far = connect("Dina", INTERNET[self.path])
        except OSError:
            return self.say(502, "Dina: nobody opens")
        self.close_connection = True
        with far:
            self.wfile.write(b"HTTP/1.1 200 Connection established\r\n\r\n")
            carried = {}
            def carry(take, near, to, way):         # from here on she reads nothing
                carried[way] = 0
                try:
                    while part := take(4096):
                        carried[way] += len(part)
                        to.sendall(part)
                    to.shutdown(socket.SHUT_WR)     # one side has finished, the other may go on
                except OSError:
                    pass
            back = threading.Thread(target=carry, args=(far.recv, far, self.connection, "back"))
            back.start()
            carry(self.rfile.read1, self.connection, far, "there")
            back.join()
        LOG.append(f"{self.address()} CONNECT {self.path!r} carried {carried['there']} bytes there, {carried['back']} back")

if __name__ == "__main__":
    shop = socket.create_server(("127.0.0.1", 0))
    INTERNET["www.jeweler.example:443"] = shop.getsockname()[1]
    threading.Thread(target=jeweler, args=(shop,), daemon=True).start()
    dina = listen(Carrier)
    letter = client_hello("www.jeweler.example")
    for number, port in enumerate((443, 25), 1):
        tunnel("Lund", f"www.jeweler.example:{port}", letter, dina)
        while len(LOG) < number:                    # she writes her line after the tunnel has closed
            threading.Event().wait(0.01)
    print("\nDina's log:", *LOG, sep="\n  ")
```

```text
$ python3 step3.py
Lund: CONNECT www.jeweler.example:443 -> HTTP/1.1 200 Connection established
jeweler: a letter from 203.0.113.7, it begins with 16 03 01
Lund: CONNECT www.jeweler.example:25 -> HTTP/1.1 403 Forbidden

Dina's log:
  10.20.0.10 CONNECT 'www.jeweler.example:443' carried 208 bytes there, 7 back
  10.20.0.10 CONNECT 'www.jeweler.example:25' refused
```

The jeweler has no certificate here, so he answers with the 7 bytes that mean "no agreement". For Dina that makes no difference. Her log is all she'll ever know, and port 25 never got as far as a connection. Your number may be 1,556 instead of 208: it depends on the TLS library ([WB-09](#wb-09)).

**Step 4: break it.** The false coin comes back, and Cem tries three rules. The Brandts pay with it through Dina. Then Rollo pays with it at the counter himself, with the Lunds' address on his slip.

```python
# Step 4: whom does Cem bar? Run: python3 step4.py                 one rule alone: python3 step4.py slip
import sys
import step2
from step1 import *

TRUSTED = {"203.0.113.7"}                           # helpers that Cem knows. Dina is one

RULES = {   # peer = the address that Cem sees himself, slip = the addresses written in X-Forwarded-For
    "peer":  lambda peer, slip: peer,                                       # whoever stands in front of me
    "slip":  lambda peer, slip: slip[0] or peer,                            # what the slip says, whoever brings it
    "trust": lambda peer, slip: (slip[-1] or "no slip") if peer in TRUSTED else peer,
}

def market(rule):
    barred = set()
    class Strict(step2.Cem):
        def do_GET(self):
            customer = rule(self.address(), [a.strip() for a in self.listed("X-Forwarded-For").split(",")])
            if customer in barred:
                return self.say(403, "Cem: not you again")
            if self.path.endswith("coin=false"):
                barred.add(customer)
                return self.say(403, "Cem: this coin is false")
            super().do_GET()
    return listen(Strict)

def rollo(door, path, slip=""):                     # he goes to the hall himself, and may bring a slip
    return ask("Rollo", "Cem", door, f"GET {path} HTTP/1.1\r\nHost: www.market.example\r\n{slip}\r\n".encode()).decode()

def try_out(rule, who):
    door = INTERNET["www.market.example:80"] = market(RULES[rule])
    dina = listen(Dina)
    if who == "Brandt":
        order("Brandt", "/apples?coin=false", dina)
    else:                                           # the Lunds' address on Rollo's own slip
        rollo(door, "/apples?coin=false", f"X-Forwarded-For: {ADDRESS['Lund']}\r\n")
    served = {f: " 200 " in order(f, "/apples", dina) for f in ("Lund", "Brandt", "Okafor")}
    return {**served, "Rollo": " 200 " in rollo(door, "/apples")}

if __name__ == "__main__":
    step2.SELLS["/apples"], step2.PORT["stall 31"] = ["stall 31"], listen(Stall)
    print(f"{'rule':5}  {'false coin from':15}  " + "  ".join(f"{n:6}" for n in ("Lund", "Brandt", "Okafor", "Rollo")).rstrip())
    for rule in sys.argv[1:] or RULES:
        if rule not in RULES:
            sys.exit("rules: " + ", ".join(RULES))
        for who in ("Brandt", "Rollo"):
            served = try_out(rule, who)
            print(f"{rule:5}  {who:15}  " + "  ".join("apples" if ok else "BARRED" for ok in served.values()))
            if rule == "trust":
                assert [n for n, ok in served.items() if not ok] == [who]
```

```text
$ python3 step4.py
rule   false coin from  Lund    Brandt  Okafor  Rollo
peer   Brandt           BARRED  BARRED  BARRED  apples
peer   Rollo            apples  apples  apples  BARRED
slip   Brandt           apples  BARRED  apples  apples
slip   Rollo            BARRED  apples  apples  apples
trust  Brandt           apples  BARRED  apples  apples
trust  Rollo            apples  apples  apples  BARRED
```

- **`peer`** is Figure 5: the Brandts' coin bars the whole house.
- **`slip`** looks right in the first line and is wrong in the second. Rollo has the Lunds barred and goes on shopping.
- **`trust`** is the only one that bars the right one both times. The program insists on it with an `assert`.

The rule stands or falls with `TRUSTED`. A proxy that's on the list but passes a stranger's slip on without adding its own line would open it to Rollo again. Adding a line is safe, because Cem reads only the last one. Our Dina goes further and drops what a laptop brings along, so nothing that was made up in the office leaves it.

<a id="by-16"></a>
## `BY-16` Exercises
<!-- Build Your Own |  | Three extensions, from easy to hard, with answers that run -->
**1. One walk.** Give Dina a cache, so that she goes once for three families. What must not go on the shelf?

<details><summary>Answer</summary>

Only an answer with 200 is kept, or one bad moment of the market would be repeated to everybody. The shelf here never forgets anything and doesn't ask whether an answer was meant for one family only. A real cache reads `Cache-Control` for both ([HTTP Caching](../../../apis-backend/http-messages/http-caching/README.md)).

The program is [answer1.py](./build/answer1.py). It counts one walk to the market for three families.
</details>

**2. Another house.** At 9 Hill Road, Edda shops for the Mosers, and Cem trusts her too. The Mosers' laptop has the address 10.20.0.10 as well. What does the rule `trust` do when they pay with a false coin, and how do you repair it?

<details><summary>Answer</summary>

It bars the Lunds, who have the same private address in another house. The key has to be the pair: who brought the slip, and what stands on it.

[answer2.py](./build/answer2.py) runs both rules. By the address alone, the Lunds get "not you again". By helper and address, they get their apples. The rule is one line: `pair = lambda peer, slip: (peer, slip[-1]) if peer in TRUSTED else peer`.
</details>

**3. Where may Dina go?** Write the test for her tunnel: only port 443, and no address inside a private network. It gets the address after the lookup. Which spelling of 10.30.0.17 gets past a careless version?

<details><summary>Answer</summary>

`::ffff:10.30.0.17` is the same machine, written as an IPv6 address. It has to be turned back before the comparison. And the proxy must then connect to the address that was tested, not look up the name a second time: the second answer may be another one.

[answer3.py](./build/answer3.py) tries seven addresses. Its list holds the networks that matter most, not all that are reserved.
</details>

`flow.py` prints the times, `hello.py` the opening of TLS, `ban.py` the values of Figure 15.

# Reference
For looking things up: errors in common sayings, the words, and the origin of every number.

<a id="rf-17"></a>
## `RF-17` Misconceptions & Glossary
<!-- Reference | Looking things up | What people get wrong, and the words of the page -->
| What people say | What's true |
|---|---|
| "A reverse proxy is a forward proxy that runs backwards" | Requests go the same way through both. What's reversed is who chose it, and for whom it works |
| "The proxy sees everything I do" | In a CONNECT tunnel it sees name, port, times and sizes. It sees everything if the page is plain HTTP, or if your device accepts its certificate |
| "It's `https`, so nobody in the middle can read it" | It's sealed up to the machine that holds the certificate. That's often a rented reverse proxy, not the shop's own server |
| "A proxy makes me anonymous" | It hides your address from the website, unless it writes it on a slip. The proxy itself knows it |
| "`X-Forwarded-For` holds the client's address" | It holds what each sender wrote. Only entries added by machines that you trust are worth something |
| "Behind the reverse proxy the servers are safe" | Only if they refuse every connection that doesn't come from it |
| "One address, one user" | A proxy, a mobile network or a relay puts thousands behind one |

| Word | Meaning |
|---|---|
| Absolute-form, origin-form | first line with the full address (to a forward proxy), or with the path only (to a server) |
| Allow list | names what's permitted. Everything else is refused |
| CONNECT | the request for a tunnel through a forward proxy |
| ClientHello | first message of TLS, readable, with the name of the site |
| Interception proxy | a proxy that picks up connections meant for others |
| Open proxy | one that serves strangers |
| PAC file | JavaScript that tells a browser which proxy to take |
| Passthrough | a reverse proxy that carries TLS without ending it |
| Peer | the other end of a connection, the one address that can't be made up by a line of text |
| Upstream | the server that a proxy asks |

**Formulas**: tunnel's extra time on first contact with TLS 1.3 = 4 × (client to proxy) + 3 × (proxy to server) − 3 × (client to server), all as round trips. Share of days on which a shared address is barred = 1 − (1 − p)^N, for N users who each do damage with probability p per day, independently.

<a id="rf-18"></a>
## `RF-18` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | W3Techs, "Usage statistics and market shares of reverse proxy services", 30 December 2026: 63.9 % of websites use none of the services that it watches [link](https://w3techs.com/technologies/overview/proxy) | `read` |
| <a id="r2"></a>2 | NGINX, Module ngx_http_proxy_module: `proxy_set_header`, `proxy_next_upstream`, `proxy_ssl_verify`, opened 30 December 2026 [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r3"></a>3 | D. Stenberg, "Everything curl", Proxy environment variables [link](https://everything.curl.dev/usingcurl/proxies/env.html) | `read` |
| <a id="r4"></a>4 | MDN, Proxy Auto-Configuration (PAC) file [link](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Proxy_servers_and_tunneling/Proxy_Auto-Configuration_PAC_file) | `read` |
| <a id="r5"></a>5 | Chromium 149.0.7827.238, Proxy support in Chrome [link](https://raw.githubusercontent.com/chromium/chromium/149.0.7827.238/net/docs/proxy.md) | `read` |
| <a id="r6"></a>6 | RFC 9110, HTTP Semantics, June 2022: 3.7 intermediaries, 5.1 unknown fields, 7.6.3 Via, 9.3.6 CONNECT, 11.7 login at a proxy, 15.5.8 status 407, 15.5.20 status 421 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r7"></a>7 | Durumeric and others, "The Security Impact of HTTPS Interception", NDSS 2017 [link](https://jhalderm.com/pub/papers/interception-ndss17.pdf) | `read` |
| <a id="r8"></a>8 | RFC 9112, HTTP/1.1, June 2022: 3.2 request target [link](https://www.rfc-editor.org/rfc/rfc9112.txt) | `read` |
| <a id="r9"></a>9 | RFC 6066, TLS Extensions, January 2011: 3 server name [link](https://www.rfc-editor.org/rfc/rfc6066.txt) | `read` |
| <a id="r10"></a>10 | RFC 8446, TLS 1.3, August 2018: 1.2 differences from TLS 1.2 [link](https://www.rfc-editor.org/rfc/rfc8446.txt) | `read` |
| <a id="r11"></a>11 | RFC 9849, TLS Encrypted Client Hello, March 2026 [link](https://www.rfc-editor.org/rfc/rfc9849.txt) | `read` |
| <a id="r12"></a>12 | W. Tarreau, The PROXY protocol, versions 1 and 2, HAProxy 3.2 [link](https://www.haproxy.org/download/3.2/doc/proxy-protocol.txt) | `read` |
| <a id="r13"></a>13 | Squid, `forwarded_for` [link](http://www.squid-cache.org/Doc/config/forwarded_for/) | `read` |
| <a id="r14"></a>14 | Squid 7.3, `src/cf.data.pre`, the default rules and predefined lists [link](https://raw.githubusercontent.com/squid-cache/squid/SQUID_7_3/src/cf.data.pre) | `read` |
| <a id="r15"></a>15 | Squid, `http_access` [link](http://www.squid-cache.org/Doc/config/http_access/) | `read` |
| <a id="r16"></a>16 | Apple, "iCloud Private Relay Overview", December 2021 [link](https://www.apple.com/icloud/docs/iCloud_Private_Relay_Overview_Dec2021.pdf) | `read` |
| <a id="r17"></a>17 | Wikipedia Signpost, "Virgin Killer", 3 January 2009 [link](https://en.wikipedia.org/wiki/Wikipedia:Wikipedia_Signpost/2009-01-03/Virgin_Killer) | `read` |
| <a id="r18"></a>18 | R. Clayton, "Technical aspects of the censoring of Wikipedia", Light Blue Touchpaper, University of Cambridge, 11 December 2008, archived copy [link](https://web.archive.org/web/2009/http://www.lightbluetouchpaper.org/2008/12/11/technical-aspects-of-the-censoring-of-wikipedia/) | `read` |
| <a id="r19"></a>19 | C. Metz, "IWF pulls Wikipedia from child porn blacklist", The Register, 10 December 2008, with the text of the Internet Watch Foundation's statement [link](https://www.theregister.com/2008/12/10/iwf_reverses_wikiban) | `read` |
| <a id="r20"></a>20 | Wikipedia, Administrators' noticeboard, "2008 IWF action", a summary by volunteers [link](https://en.wikipedia.org/wiki/Wikipedia:Administrators'_noticeboard/2008_IWF_action) | `read` |
| <a id="r21"></a>21 | Wikimedia Foundation, "Censorship in the United Kingdom disenfranchises tens of thousands of Wikipedia editors", 7 December 2008 [link](https://foundation.wikimedia.org/wiki/Press_releases/Censorship_of_WP_in_the_UK_Dec_2008) | `read` |
| <a id="r22"></a>22 | httpoxy.org, the disclosure of July 2016 with its history [link](https://httpoxy.org/) | `read` |
| <a id="r23"></a>23 | RFC 3875, CGI 1.1, October 2004: 4.1.18 protocol-specific variables [link](https://www.rfc-editor.org/rfc/rfc3875.txt) | `read` |
| <a id="r24"></a>24 | RFC 3040, Internet Web Replication and Caching Taxonomy, January 2001: "traffic redirection" to caching proxies [link](https://www.rfc-editor.org/rfc/rfc3040.txt) | `read` |
| <a id="r25"></a>25 | Verdaccio, README [link](https://raw.githubusercontent.com/verdaccio/verdaccio/77c62a4099c572ebc2dbe6045483e16533b1a139/README.md) | `read` |
