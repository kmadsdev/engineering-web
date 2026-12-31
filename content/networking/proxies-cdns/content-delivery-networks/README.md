<!-- NW-11.66 | deep | L -->
# Content Delivery Networks (CDNs)
`NW-11.66` [Networking](../../README.md) › Traffic Delivery › Proxies & CDNs · about 83 minutes

A photo lies on a server in Frankfurt, and somebody in São Paulo wants to see it. A content delivery network, CDN for short, keeps copies in a hundred cities, so that the photo comes from around the corner instead of across the ocean. After this page you can say what each copy saves and costs, read from an answer where it came from, keep private pages out of shared copies, plan for the day on which the network itself fails, and build a small one yourself.

**Needs**: [HTTP Caching (ETag, Cache-Control)](../../../apis-backend/http-messages/http-caching/README.md), [DNS Resolution](../../dns/dns-resolution/README.md), [Forward vs Reverse Proxy](../forward-vs-reverse-proxy/README.md). **Leads to**: [Edge Cache Keys & Purging](../edge-cache-keys-purging/README.md), [Origin Shielding](../origin-shielding/README.md), [Points of Presence](../../edge-networks/points-of-presence/README.md), [Edge Functions (Cloudflare Workers, Lambda@Edge)](../../../cloud/compute/edge-functions/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Copy Shop in São Paulo</a></td><td>Why the first choir waits three weeks and the second five minutes</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Drawer with Six Places</a></td><td>Why a shop that keeps everything never has the right thing</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Greeting to Joaquim</a></td><td>How a sheet that was meant for one person reaches a whole choir</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Forty Letters to Vienna</a></td><td>What the origin feels when a shop disappears</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">Content Delivery Network</a></td><td>The same shops around every photo, song and program on your phone</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 24 minutes</td></tr>
    <!-- Finding the Edge -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Finding the Edge</h3>
    <h8>Which shop is mine</h8></td>
    <td nowrap><code>FN-06</code></td><td><a href="#fn-06">DNS Mapping & Anycast</a></td><td>Two ways to send a visitor to a near city, and what each can't see</td></tr>
    <tr><td nowrap><code>FN-07</code></td><td><a href="#fn-07">Distance to the Edge</a></td><td>What "near" means, and how often visitors land in the wrong city</td></tr>
    <!-- Tiers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tiers</h3>
    <h8>Caches behind caches</h8></td>
    <td nowrap><code>TR-08</code></td><td><a href="#tr-08">Shields & Cache Tiers</a></td><td>Why a hundred good caches still ask the origin a hundred times</td></tr>
    <tr><td nowrap><code>TR-09</code></td><td><a href="#tr-09">Dynamic Content Acceleration</a></td><td>Why an answer that can never be a copy still gets faster through an edge</td></tr>
    <!-- Hit Ratio -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Hit Ratio</h3>
    <h8>The number that decides</h8></td>
    <td nowrap><code>HR-10</code></td><td><a href="#hr-10">Origin Offload</a></td><td>Why the origin feels two points of hit ratio as 40 % more work</td></tr>
    <tr><td nowrap><code>HR-11</code></td><td><a href="#hr-11">Byte Hit Ratio</a></td><td>How the same hour can be 89 % and 73 % at once</td></tr>
    <!-- Fresh & Private -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Fresh & Private</h3>
    <h8>Is it still true, and for whom</h8></td>
    <td nowrap><code>FR-12</code></td><td><a href="#fr-12">Versioned Names, Purging & Expiry</a></td><td>Three ways to replace a copy, and which one can't go wrong</td></tr>
    <tr><td nowrap><code>FR-13</code></td><td><a href="#fr-13">Private Responses at the Edge</a></td><td>What may never lie in a shared cache, and how private files still use one</td></tr>
    <!-- Cost & Setup -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Cost & Setup</h3>
    <h8>What it costs</h8></td>
    <td nowrap><code>CO-14</code></td><td><a href="#co-14">CDN Prices per Gigabyte</a></td><td>100 TB a month at four list prices, and why distance costs extra</td></tr>
    <tr><td nowrap><code>CO-15</code></td><td><a href="#co-15">Edge Configuration</a></td><td>An edge in one block of NGINX, and the questions for every CDN</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 32 minutes</td></tr>
    <!-- One Photo -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>One Photo</h3>
    <h8>Rosa, Tomé and Uli in milliseconds</h8></td>
    <td nowrap><code>SM-16</code></td><td><a href="#sm-16">Cache Miss in Slow Motion</a></td><td>Where 230 ms go, and why "still valid" is no faster than a new photo</td></tr>
    <tr><td nowrap><code>SM-17</code></td><td><a href="#sm-17">Cache Status on the Wire</a></td><td>What two real websites say about their copies, field by field</td></tr>
    <!-- The Drawer -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Drawer</h3>
    <h8>What fits, what stays</h8></td>
    <td nowrap><code>CS-18</code></td><td><a href="#cs-18">Zipf Popularity & Cache Size</a></td><td>How much a ten times larger cache really brings</td></tr>
    <tr><td nowrap><code>CS-19</code></td><td><a href="#cs-19">Cache Admission</a></td><td>Why the first request for a file shouldn't store it, and when that rule loses</td></tr>
    <tr><td nowrap><code>CS-20</code></td><td><a href="#cs-20">Cache Index & Flash Wear</a></td><td>10 bytes per file decide how much memory a server needs</td></tr>
    <tr><td nowrap><code>CS-21</code></td><td><a href="#cs-21">Range Requests & Slicing</a></td><td>How one minute from the middle of a film is stored without the film</td></tr>
    <tr><td nowrap><code>CS-22</code></td><td><a href="#cs-22">Request Collapsing</a></td><td>One letter for a hundred at the door, and the page that turns it into a trap</td></tr>
    <!-- Old Copies -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Old Copies</h3>
    <h8>How yesterday survives a purge</h8></td>
    <td nowrap><code>PU-23</code></td><td><a href="#pu-23">Purge Races</a></td><td>Two orders of events in which a purged copy comes back</td></tr>
    <tr><td nowrap><code>PU-24</code></td><td><a href="#pu-24">Right in One City, Wrong in Another</a></td><td>A fault that takes hours, because everybody who looks sees something else</td></tr>
    <!-- The Origin -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Origin</h3>
    <h8>What the edge can't hide</h8></td>
    <td nowrap><code>OR-25</code></td><td><a href="#or-25">Exposed Origins</a></td><td>How somebody walks around the CDN, and which door lock really holds</td></tr>
    <tr><td nowrap><code>OR-26</code></td><td><a href="#or-26">CDN Outages & Origin Capacity</a></td><td>What reaches the origin when the network in front of it is gone</td></tr>
    <tr><td nowrap><code>OR-27</code></td><td><a href="#or-27">DDoS Absorption</a></td><td>Why a flood from everywhere drowns one server and not a hundred cities</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-28</code></td><td><a href="#rc-28">Fastly, June 8, 2021</a></td><td>A valid setting, a sleeping bug, and errors from 85 % of a network</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">Railway, March 30, 2026</a></td><td>52 minutes in which other people's pages lay in a shared cache</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Cloudflare & 7.3 Tbit/s, May 2025</a></td><td>37.4 TB in 45 seconds, split among 293 cities</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Netflix Open Connect</a></td><td>A company that builds its own drawers, gives them away, and fills them at night</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 13 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-32</code></td><td><a href="#by-32">Edge with a Drawer</a></td><td>One origin, one edge, and copies that end after 60 seconds</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">One Letter & Six Places</a></td><td>A hundred visitors at once, a limit, and the rule of the second time</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Private Pages, a Shield & a Fire</a></td><td>Who may share a copy, what a shield saves, and in which order to purge</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Exercises</a></td><td>Five tasks from a sum to a race, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-36</code></td><td><a href="#rf-36">What People Get Wrong</a></td><td>Eleven sentences about CDNs that aren't true</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Formulas & Glossary</a></td><td>The sums of the page with one example each, and the words of Level 3</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A music publisher in Vienna and a copy shop in São Paulo. No computer needed.

<a id="id-01"></a>
## `ID-01` Copy Shop in São Paulo
<!-- The Idea | A scene | Why the first choir waits three weeks and the second five minutes -->
Cosima runs a music publisher in Vienna. Choirs all over the world sing from her sheets. In São Paulo, Nayra has a small shop with a copying machine and one drawer, and she may copy Cosima's music for the choirs of her city.

In January Rosa comes in. Her choir wants to sing a cantata. Nayra doesn't have it, so she writes to Vienna. Three weeks later a clean sheet arrives, the **master**. Nayra copies it for Rosa's choir, which takes five minutes, and puts the master into her drawer.

The next day Tomé asks for the same cantata. He has his copies after five minutes. So has everybody who comes after him, and Vienna never hears of it.

![Four pictures. Rosa asks for the cantata, the drawer is empty, and she waits three weeks. The next day Tomé asks, the master is in the drawer, and he waits five minutes. In Vienna Cosima has one letter from São Paulo on her desk. In July Uli waits three weeks for a postcard](./figures/choirs.svg)
*Figure 1: The first choir pays for the way to Vienna. The others live off it, until the date on the master has passed.*

Look at what cost the time. Cosima needed a minute to find the sheet, Nayra five to copy it. The three weeks were the mail. No faster machine and no second clerk in Vienna would have helped Rosa. **The distance costs, not the work**, and only something that already lies near you saves the distance.

![A dark brown metal plate with raised mirror writing, Volunteer Brigade Quickstep, above a picture of a large building with a tower. A black and white measuring strip lies beside it](./figures/plate.jpg)
*Figure 2: A master of the older kind: a printing plate for the cover of a piece of sheet music. The writing is reversed, because the plate itself is never read. It's there to make copies. Photo: St. Louis Type Foundry, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Printing_Plate_for_Cover_of_Volunteer_Brigade_Quickstep.jpg).*

There are shops like Nayra's in a hundred cities. Cosima didn't build a second publishing house in any of them. She only allowed the copies.

**A copy gets old.** Cosima sometimes corrects a wrong note. So she writes a date on each master: "Good until June 30. After that, ask again." In July Uli wants the cantata. Nayra looks at the date and writes to Vienna: "Is it still valid?" Nothing has changed, and a postcard is enough: "Yes, until December 31."

The postcard is cheaper than a new master. But it takes just as long: Uli waits three weeks for a "yes".

<a id="id-02"></a>
## `ID-02` Drawer with Six Places
<!-- The Idea |  | Why a shop that keeps everything never has the right thing -->
Nayra's drawer has room for six masters. At first she keeps every sheet that comes. When the drawer is full, the one goes that nobody has used for the longest time.

It sounds sensible, and it fails. Every month the choirs want the same three famous pieces, in this order: the cantata, the requiem, the carols. In between, four strangers want four rare pieces that nobody will ever ask for again. After the cantata come the requiem, the carols and four rare ones. That's six other sheets, and the sixth pushes the cantata out. When somebody wants the cantata next month, it has just gone. For the requiem and the carols it's the same.

![Three pictures. First: the drawer holds requiem, carols and four rare pieces, the cantata has just been pushed out. Second: Tomé asks for the cantata, and it has to come from Vienna again. Third: the notebook lists names only, and the drawer holds cantata, requiem and carols](./figures/drawer.svg)
*Figure 3: The rare pieces are asked for once and still take the places. With the notebook they no longer get in.*

Now Nayra changes one thing. When an unknown piece comes, she makes the copies, writes the title into a notebook, and doesn't keep the master. Only a piece that's asked for **a second time** gets a place in the drawer. The famous three have to travel twice, and then they stay. The rare ones never get in.

In 20 months of seven wishes each, 140 in all, the shop that kept everything served nobody from its drawer. With the notebook it's 54: the famous three, from the third month on.

<a id="id-03"></a>
## `ID-03` Greeting to Joaquim
<!-- The Idea |  | How a sheet that was meant for one person reaches a whole choir -->
In November Joaquim orders "the Christmas piece". Cosima has known him for years. She arranges it for his choir, and in the second verse she adds a greeting: "Get well soon, dear Joaquim."

Nayra copies the sheet, and because somebody has asked for "the Christmas piece" before, she puts it into the drawer like everything else. A week later Nina asks for the Christmas piece. She gets it in five minutes. On Sunday sixty people sing "Get well soon, dear Joaquim".

![Three pictures. Cosima writes a greeting to Joaquim into the Christmas piece. Nayra puts the sheet into the drawer under the title Christmas piece. Nina's choir gets the same sheet with the greeting](./figures/greeting.svg)
*Figure 4: The drawer knows titles, not people. The title was the same, so for the drawer it was the same sheet.*

Nobody was careless in an unusual way. Cosima thought of a letter, Nayra of a master. Nothing on the sheet said which of the two it was.

The cure has two halves. Cosima writes "only for Joaquim" on whatever is meant for one person. And Nayra turns her rule around: a sheet without a note about copying doesn't go into the drawer.

One thing is still missing. If the ordinary Christmas piece already lies in the drawer, Joaquim gets that one, and never sees his greeting. What's meant for one person needs a title of its own.

![Two pictures. Cosima writes only for Joaquim on the sheet with the greeting. Nayra copies it for him and keeps nothing for the drawer](./figures/greeting-cure.svg)
*Figure 5: One line on the sheet, and one rule at the drawer. Either of them would have been enough.*

<a id="id-04"></a>
## `ID-04` Forty Letters to Vienna
<!-- The Idea |  | What the origin feels when a shop disappears -->
On December 1 Nayra's shop burns down. Nobody is hurt, but the drawer is gone. Forty choirs still need their Christmas music. The publisher's address stands on every old sheet, so on the same day forty choirs write to Vienna.

For years Cosima has answered three letters a week. That was enough, because the shops did the rest. Forty letters are the work of more than 13 weeks. The last choir gets its Christmas music in March.

![On the left the closed shop in São Paulo, on the right Cosima at her desk in Vienna behind a pile of forty letters. She says three a week](./figures/fire.svg)
*Figure 6: The better the shops work, the smaller Vienna becomes, and the harder it's hit when one of them is missing.*

**The cure is one more drawer, close to Vienna.** Two streets from Cosima, Leni opens a depot with room for every master there is. From now on the shops write to Leni and not to Cosima, and Cosima takes letters only from Leni. When a shop burns down, its choirs go to the shop in the next city, say Buenos Aires. That one lacks many pieces and asks Leni. The mail still takes three weeks. But Leni has the masters, and Cosima doesn't get a single letter for a piece that Leni already has, as long as its date holds.

![On the left the shop in Buenos Aires, in the middle Leni's depot with tall shelves, on the right Cosima with an almost empty desk. Many letters go to Leni, one goes on to Cosima](./figures/depot.svg)
*Figure 7: Leni doesn't make the way shorter. She keeps the crowd away from Cosima.*

<a id="id-05"></a>
## `ID-05` Content Delivery Network
<!-- The Idea |  | The same shops around every photo, song and program on your phone -->
A website works the same way. The photo lies on a server in Frankfurt. A question from São Paulo and its answer need about 200 milliseconds (ms, thousandths of a second) for the way there and back, and a photo needs several such round trips. A CDN is a company with servers in many cities. The one in your city keeps a copy, and the round trip to it takes 5 ms. Nayra's shop is called the **edge** there, Cosima's server the **origin**, and Leni's depot the **shield**.

![Rosa and Tomé in São Paulo are 5 milliseconds away from the edge there. The edge, Nayra, is 200 milliseconds away from the shield, Leni, and the origin, Cosima, in Frankfurt. Tomé's photo comes from the edge, Rosa's had to come from Frankfurt](./figures/computer.svg)
*Figure 8: One long way for the first visitor, short ways for all after them.*

Without a CDN the photo is complete after 1,200 ms, more than a second. The second visitor through the CDN has it after 30 ms. Even the first one usually waits only 230 ms: all the small talk before the question happens around the corner, and the question crosses the ocean once, on a line that the edge already holds open. If that line has to be opened first, the first visitor is a little slower than without a CDN. Level 3 counts each step.

| Word | In the scene | What it means |
|---|---|---|
| Origin | Cosima in Vienna | the server that has the original |
| Edge | Nayra's shop | a CDN's servers in a city near the visitor |
| Cache | the drawer | a store for copies, always smaller than everything there is |
| Hit and miss | in the drawer or not | the copy was there, or the edge had to ask further inside |
| Hit ratio | choirs served from the drawer | the share of all requests that are hits |
| Lifetime | "good until June 30" | how long a copy may be used without asking |
| Revalidation | the postcard | asking the origin whether an old copy is still right |
| Shield | Leni's depot | one more cache right in front of the origin, asked by all edges |

**Where the picture stops being true.** Three weeks against five minutes is a factor of 6,048. In the network it's 200 against 5 ms, a factor of 40. Rosa gains nothing from Nayra's shop, while the first visitor of a website usually does. Nayra's choirs are few, while an edge answers thousands of requests in the same second. A master leaves Vienna once and is gone for three weeks, but a server sends the same photo to a thousand edges at once. And Nayra can read what lies in her drawer: so can a CDN. To keep copies it has to see the pages unencrypted, so you choose it like somebody to whom you give your keys.

**Where you've met it.** Many of the films, app updates and news photos on your phone come from such an edge. Have you ever seen many well-known websites fail in the same hour? Then it may have been one CDN that they all share.

**In one breath.** It's the distance that makes a faraway website slow, so a CDN keeps copies in many cities near the people who want them. The first visitor pays for the long way, everybody after them gets the copy, and the original hardly has any work. What goes wrong is nearly always a question about the copy: is it the right one, is it still true, and whom was it meant for?

One question is left, and Level 2 answers it: a hundred shops, but how does a choir find the nearest one, and what does Cosima have to set up so that all this works?

# Level 2: How it works
Cosima's shop window is now a website: `photos.example`, with its server in Frankfurt and visitors everywhere. It has rented a CDN with servers in 100 cities.

These words come up all the time:

- A **request** is a question to a server, such as `GET /photo-42.jpg` ("get me this file"). The **response** is the answer. In front of the content it carries **headers**, lines such as `Cache-Control: max-age=60`: this copy may live for 60 seconds.
- An **address** is the number of a computer on the internet, such as `203.0.113.11`. It has four parts of 8 bits each. The first three together name a group of 256 neighbors.
- **TCP** and **TLS** are the two greetings before the first question. TCP makes sure that both sides hear each other, TLS agrees on the encryption. Each costs a round trip.
- A **cookie** is a small note that a website gives your browser with `Set-Cookie`, and that the browser shows at each further request. That's how a shop knows that it's still you.
- A **reverse proxy** is a server that stands in front of others and takes all requests for them, like a counter clerk.
- A **city** of a CDN is often called a *PoP*, a point of presence. They're usually named after airports: GRU1 is in São Paulo, EZE1 in Buenos Aires.
- The **round trip** is the time for the way to a server and back.
- The **cache key** is what the edge files a copy under, the title on the request. Usually it's the address: `https`, `photos.example`, `/photo-42.jpg`.
- To **purge** is to throw copies away before their lifetime ends.
- **Egress** is data that leaves a data center. Clouds charge for it per gigabyte (GB, a billion bytes here).
- **KB, MB, TB** are a thousand, a million, a trillion bytes. A byte has 8 bits, and lines are measured in bits: 1 Gbit/s is 125 MB a second.

```mermaid
flowchart LR
    V["Rosa's browser<br/>São Paulo"] -->|"1 where is<br/>photos.example?"| D["DNS"]
    V -->|"2 GET /photo-42.jpg<br/>5 ms"| E["Edge GRU1<br/>cache"]
    E -->|"3 only if missing<br/>or too old"| S["Shield<br/>Frankfurt<br/>cache"]
    S -->|"4 only if missing<br/>or too old"| O["Origin<br/>Frankfurt"]
```

*Figure 9: Each station asks the next one only if it can't answer alone. On the way back each keeps a copy.*

The way of one request:

1. The browser asks for the address of `photos.example` and gets one that leads to the nearest edge.
2. It opens an encrypted connection to the edge. The edge has the certificate, the proof that it may speak for `photos.example`.
3. The edge computes the cache key and looks. A copy within its lifetime is a **hit**: the answer goes out at once.
4. If there's none, it's a **miss**. The edge asks the shield, and the shield, if it has to, the origin. For a copy that's too old they only ask whether it's still right.
5. The answer comes back through both. Each passes it on while it's still arriving, and keeps a copy if the headers allow it.

An edge is a [reverse proxy](../forward-vs-reverse-proxy/README.md) with a drawer, standing in a hundred places. How the headers rule that memory is told in [HTTP Caching](../../../apis-backend/http-messages/http-caching/README.md).

## Reference CDN
| Parameter | Value | Origin |
|---|---|---|
| The photo | `photo-42.jpg`, 200,000 bytes | set |
| São Paulo to Frankfurt | 200 ms round trip | set |
| Visitor to edge GRU1 | 5 ms round trip | set |
| Shield | Frankfurt, 1 ms round trip from the origin | set |
| The CDN | 100 cities, 2 Tbit/s at the peak for all its customers = 20 Gbit/s per city | set, calc |
| Lines of each city | 40 Gbit/s, twice the peak | set |
| `photos.example` | 100 TB a month, 1 Gbit/s at its peak | set |
| the same in photos | 500 million a month, 625 a second at the peak | calc |
| From the edges | 95 % of the bytes | set |
| From the shield | 80 % of what the edges miss | set |
| A busy video server (Level 3) | 16 drives of 7.68 TB, sends 100 Gbit/s on average, misses 20 % of the bytes | set |
| Origin's line | 200 Mbit/s | set |
| Lifetime in the toy programs | 60 s | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

The two sums: 100 TB / 200 KB = 500 million photos. And 1 Gbit/s / 8 = 125 MB/s, divided by 200 KB that's 625 a second.

<a id="fn-06"></a>
## `FN-06` DNS Mapping & Anycast
<!-- Finding the Edge | Which shop is mine | Two ways to send a visitor to a near city, and what each can't see -->
Cosima could print one phone number on every sheet: whoever calls is asked for their city and told the nearest shop. Or every shop hangs out the same sign, and at each crossroads somebody points to the closest one. CDNs use both ways.

![Two pictures. On the left the visitor asks the DNS server of the CDN and gets the address of GRU1 as the answer. On the right all cities have the same address, and the network itself leads the visitor's packets to the nearest one](./figures/finding.svg)
*Figure 10: On the left the CDN decides, before the first packet. On the right the routers of the internet decide, packet by packet.*

- **By DNS.** Each city has its own address. When somebody asks for `photos.example`, the CDN's name server answers with that of a good city, for a short time only, so that it can change its mind.
- **By the same address everywhere**, called *anycast*. All cities announce one address, and every router on the way passes the packet on in the direction that it considers shortest. Nobody has to look anything up.

| | DNS | Same address (anycast) |
|---|---|---|
| Who chooses | the CDN, from measurements and load | the routes between networks, which know no milliseconds |
| What it sees | the visitor's resolver (the server that looks up names for them), sometimes a part of the visitor's own address | nothing. The packets just arrive |
| Typical mistake | a visitor in São Paulo uses a resolver in Miami, and gets Miami | a network sends its packets to another city, because that path is cheaper for it |
| Moving visitors away | new answers. Old ones live on in caches until their lifetime ends | stop announcing the address there. All leave at once, and their open connections break |
| A flood from everywhere | hits the city that the DNS names, or the addresses that the attacker picks | is split among the cities by itself |

**The resolver problem has a cure with a price.** A resolver can send a part of the visitor's address along, an extension called *client subnet*. It's supposed to cut off the last of the four parts, so that a group of 256 addresses is visible and not the person [[1]](#r1). The price is that the resolver has to keep one answer per group instead of one for all.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="fn-07"></a>
## `FN-07` Distance to the Edge
<!-- Finding the Edge |  | What "near" means, and how often visitors land in the wrong city -->
"Near" is measured in milliseconds and not on a map. Two networks in the same city may only meet in another country. Then the edge across the street is far away. So CDNs measure round trips, and they place servers where many networks meet.

Two studies with real visitors show how much the choice matters:

| What was measured | Result |
|---|---|
| Akamai, 2014: its DNS starts to look at the visitor's own network instead of the resolver, for users of public resolvers in countries where those were far away | average distance to the edge from over 2,000 miles to about 250. Three quarters of the round trips were below 220 ms before and below 137 ms after [[3]](#r3) |
| Microsoft's Bing, 2015: anycast against the best of three nearby cities | for 20 % of the requests anycast was at least 25 ms slower, for just under 10 % at least 100 ms [[2]](#r2) |

Both numbers belong to their network and year. What stays true: **neither way is always right**, so you measure with your own visitors. The browser tells you the time to the first byte of each file. Sorted by country and network, the badly mapped groups stand out: high times, although the edge says "hit".

**More cities help less and less.** From 200 ms to 20 is a different website. From 20 to 5 saves 15 ms per round trip, and each additional city splits the visitors, so that each cache sees fewer of them and misses more often. That's the reason for the next topic.

Sources: [[2]](#r2)[[3]](#r3)

<a id="tr-08"></a>
## `TR-08` Shields & Cache Tiers
<!-- Tiers | Caches behind caches | Why a hundred good caches still ask the origin a hundred times -->
A hundred shops know nothing of each other. When a new photo appears, each of them writes its own letter. So one popular photo costs the origin 100 requests, although every single cache works perfectly.

A **shield** is one cache that all edges ask before anybody asks the origin. Then the origin sees one request for the photo and not 100. Cloudflare calls it Tiered Cache, Amazon's CloudFront Origin Shield, Fastly shielding [[4]](#r4)[[5]](#r5)[[6]](#r6). Akamai described its "parent" clusters in 2010 [[7]](#r7).

| Station | Gets | Answers itself | Passes on |
|---|---:|---:|---:|
| 100 edges | 1,000 Mbit/s | 95 % | 50 Mbit/s |
| Shield | 50 Mbit/s | 80 % | 10 Mbit/s |
| Origin | 10 Mbit/s | | |

(**calc**: 1,000 × 0.05 = 50, 50 × 0.20 = 10)

- **Place it near the origin**, not near the visitors. A miss crosses the ocean in any case. From a shield in Frankfurt the last piece takes 1 ms, and one city holds the connections to the origin.
- **What it costs**: one more station on every miss, often a fee per request, and one place on which everything depends. Ask what the edges do when the shield is gone. CloudFront goes to a second shield by itself [[5]](#r5).
- **When it isn't worth it**: if nearly all visitors are in one region, one or two edges see everything, and the shield would hold the same copies again. For answers that are never cached it only makes the way longer.
- **What Leni can't do**: a brand-new piece still comes from Vienna. The shield protects against many asking for the same, not against many asking for different things.

Sources: [[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)

<a id="tr-09"></a>
## `TR-09` Dynamic Content Acceleration
<!-- Tiers |  | Why an answer that can never be a copy still gets faster through an edge -->
Rosa's order history is made for her alone. No drawer helps. It still arrives sooner through the edge, because most of the waiting isn't the question itself but the greeting before it.

A new encrypted connection takes [one round trip for TCP](../../tcp/three-way-handshake/README.md) and one more for the encryption (TLS 1.3), and then the question needs a third. To Frankfurt that's 3 × 200 = 600 ms. Through the edge the two greetings take 5 ms each. The question then travels to Frankfurt on a connection that the edge has kept open for hours:

| | Greetings | Question and answer | First byte |
|---|---:|---:|---:|
| Straight to Frankfurt | 2 × 200 ms | 200 ms | 600 ms |
| Through GRU1 | 2 × 5 ms | 5 + 200 ms | 215 ms |

(**calc** by walk.py, without the server's own work)

- **It saves the greetings, not the distance.** A second call on the same connection takes 200 ms directly and 205 through the edge. For an app that keeps its connection open, the edge gains nothing here.
- **It needs open connections to the origin.** Set the origin to keep idle connections for longer than the edge does. Otherwise the edge sends a request into a connection that the origin is just closing, and the visitor gets an error.
- **The rest needs a program at the edge** that can answer without the origin: check a login, choose a language, put a page together from pieces.

<a id="hr-10"></a>
## `HR-10` Origin Offload
<!-- Hit Ratio | The number that decides | Why the origin feels two points of hit ratio as 40 % more work -->
From 95 to 93 % sounds like nothing. Whoever stands behind the edges sees it differently: they get the rest, and the rest grows from 5 to 7. That's 40 % more. If a shield still catches 80 % of it, the origin's part grows by the same 40 %.

![A straight line that falls from 1,000 megabits per second at 0 percent to zero at 100 percent, and beside it the part from 90 to 100 percent enlarged: 50 at 95 percent, 70 at 93 percent](./figures/offload.svg)
*Figure 11: The line is straight, but near its end every step is a large part of what's left. Computed by bill.py.*

**One point more is worth more the higher you are.** From 90 to 91 % the origin saves a tenth of its load, from 98 to 99 % half. So don't report the hit ratio to the team that runs the origin. Report the misses per second.

**What lowers it, sorted by what usually costs most to leave alone:**

1. **The same thing under many keys.** Links with `?utm_source=...`, two spellings, a session number in the address. Each is a new title for the same sheet. Let only parameters into the key that change the answer.
2. **`Vary` on something with a thousand values.** With `Vary` the origin names a line of the request on which the answer depends, and the edge keeps a copy for each value. `Vary: User-Agent` means one per browser version. ([Vary & the Cache Key](../../../apis-backend/http-messages/http-caching/README.md#ch-11))
3. **Lifetimes that are too short** for files that never change.
4. **Too many cities for too few visitors**, without a shield.
5. **"Purge everything" with each release.** For the next minutes the origin gets what it would get without a CDN.

<a id="hr-11"></a>
## `HR-11` Byte Hit Ratio
<!-- Hit Ratio |  | How the same hour can be 89 % and 73 % at once -->
Nayra counts choirs, the mail counts kilos. If she sends for one heavy opera score, it weighs more than a hundred songs from the drawer. A cache has two hit ratios as well: by requests and by bytes.

Take 1,000 requests of a website:

| | Requests | Size | Hits | Bytes in all | Bytes from the edge |
|---|---:|---:|---:|---:|---:|
| Photos | 900 | 200 KB | 98 % = 882 | 180 MB | 176.4 MB |
| Answers of a program | 90 | 5 KB | 0 | 0.45 MB | 0 |
| Large downloads | 10 | 20 MB | 50 % = 5 | 200 MB | 100 MB |
| **Together** | **1,000** | | **887 = 88.7 %** | **380.45 MB** | **276.4 MB = 72.7 %** |

![Two bars from the same 1,000 requests. By requests the edge answers 88.7 percent, by bytes 72.7 percent. Of the origin's bytes nearly all belong to five downloads](./figures/two-ratios.svg)
*Figure 12: Five downloads make 96 % of the bytes that the origin sends, and less than 5 % of its requests.*

The origin gets 113 requests, and 90 of them are the small program answers. It sends 104.05 MB, and 100 MB of them are five downloads. (**calc**)

- **The bill and the lines follow the bytes.** So do most price lists.
- **The origin's processors follow the requests**, above all those that need a database.
- **The visitor feels neither.** They feel whether *this* file was a hit. A page of 40 files at 98 % is without any miss only in 0.98⁴⁰ = 45 % of the visits, if the misses come independently. (**calc**)

Ask for both numbers, and ask what counts as a hit. Whether an answer that was only revalidated is one differs between dashboards.

<a id="fr-12"></a>
## `FR-12` Versioned Names, Purging & Expiry
<!-- Fresh & Private | Is it still true, and for whom | Three ways to replace a copy, and which one can't go wrong -->
Cosima corrects a wrong note. A hundred drawers hold the old sheet. She has three ways:

| Way | In the scene | How fast | What can go wrong |
|---|---|---|---|
| **New name**: `photo-42.7c1f.jpg` | "Cantata, second edition" | at once, for everybody who sees the new link | the page with the link must itself be fresh |
| **Purge** | she calls all hundred shops | seconds or less | a shop that doesn't pick up, or that gets the old one again from the depot |
| **Lifetime** | she waits for the date | up to the whole lifetime | nothing, except that it's late |

**Use new names wherever a program writes the links.** The name contains a fingerprint of the content, a short number computed from all its bytes: another picture, another number, another name. The file lives for a year, and nobody ever has to throw it away. Old and new exist side by side, so a page that was opened a minute ago still finds its old files. [Content Hashes](../../../apis-backend/http-messages/http-caching/README.md#ch-10) shows the headers.

**Purge what has a fixed name**: the page itself, a price, an image that a customer has replaced. By address, or by a tag that you attached to the answer (`product-42`). No purge reaches the visitors' own browsers. So give the browser a short lifetime and the edge a long one: `Cache-Control: max-age=60, s-maxage=86400`, and the edge's copy goes with the next purge. This line has a trap. If the edge passes on the age of its copy, a browser gets one that's already older than 60 seconds and has to ask each time. How that adds up, and a header for the edge alone, is in [s-maxage & CDN-Cache-Control](../../../apis-backend/http-messages/http-caching/README.md#cc-08).

**Uli needn't wait for the postcard.** With `stale-while-revalidate=30` the edge may hand out a copy that has been too old for up to 30 seconds, and ask the origin behind the visitor's back. The price: that visitor sees the old one. And if nobody comes within the 30 seconds, the next visitor waits all the same. Don't write it beside `s-maxage` without a look into your CDN's manual: by the standard, `s-maxage` forbids a shared cache to hand out anything too old ([why](../../../apis-backend/http-messages/http-caching/README.md#cc-09)).

**New files first, then the page that links them.** An edge may store a "not found" as well, Cloudflare for 3 minutes if the origin says nothing [[8]](#r8). A file that was asked for too early then stays missing after it has arrived. And **never delete a file in the same moment as its links.** Copies of the page with the old links are still out there, in edges and in open browser tabs. Keep old files for longer than the longest lifetime of any page that names them.

<a id="fr-13"></a>
## `FR-13` Private Responses at the Edge
<!-- Fresh & Private |  | What may never lie in a shared cache, and how private files still use one -->
A shared cache asks one thing: same key? Then same answer. So an answer that depends on anything outside the key must not be stored.

| Answer | Why it's dangerous | What the origin sends |
|---|---|---|
| "My orders", a basket, a page with a name | the key is the address, and that's the same for all | `Cache-Control: private`, or `no-store` |
| A price that's special for one customer, on the same address as the general one | `private` stops the storing, not the reading: if the general answer already lies there, the customer gets that | an address of its own, or an edge that skips the cache for everybody who shows a login |
| Anything with `Set-Cookie` | the next visitor gets the first one's session, and is logged in as them | `no-store`, and no cookies on files for everybody |
| The page that shows a login's one-time token | the token works once, or belongs to somebody else | `no-store` |
| An answer that differs by language or country | not private, but wrong for the next one | the language in the address, or a `Vary` that the edge obeys |

**Say it on every answer, not only on the private ones.** What an edge does with an answer without `Cache-Control` depends on its settings, and settings change. Cloudflare by default decides by the ending of the file name: it doesn't store HTML or JSON, but it does store a `.jpg`, a `.pdf` or a `.csv`, even if the origin sends no `Cache-Control` at all [[8]](#r8). A monthly statement under `/statement.pdf` without a header is a greeting to Joaquim. [Railway's case](#rc-29) shows the other way in: a setting that somebody else changed.

**Two attacks use the same gap.** A stranger lures a customer to `/my-orders/x.jpg`, the program ignores the ending, and the edge keeps the page because of it. Or a stranger sends a header that changes the page and isn't in the key, and the edge hands the changed page to everybody. [Cache Deception & Poisoning](../../../apis-backend/http-messages/http-caching/README.md#st-26) shows both, with their cures.

**Private files can still come from the edge.** A film that only customers may see is the same film for all of them. So the edge stores one copy, and the address carries a permission: until when it's valid, and a signature. That's a number computed from the address, the time and a secret of your server. Change one letter of the address, and the number no longer fits. You store the key for the check at the edge once, so it can do that without asking anybody [[9]](#r9). Three things to know:

- The signature mustn't be part of the cache key, otherwise each customer has a copy of their own. But leave it out only if the *edge* checks it at every request, before it looks into the drawer. If only your origin checks, a hit never gets that far, and the file is open to everybody.
- Whoever has the address has the file until it expires. Use minutes for a document. A film is fetched in many pieces, and CloudFront refuses each request for a piece after the end [[9]](#r9). So its permission has to last for the whole evening, pauses included, or be a signed cookie that your site renews.
- The origin has to refuse everybody but the CDN. Otherwise the same file lies open next door ([Exposed Origins](#or-25)).

Sources: [[8]](#r8)[[9]](#r9)

<a id="co-14"></a>
## `CO-14` CDN Prices per Gigabyte
<!-- Cost & Setup | What it costs | 100 TB a month at four list prices, and why distance costs extra -->
You'd expect the copies to be cheaper than the original. Whether they are depends on whom you buy from and where the visitors live. What you buy in any case is the short way.

![Bars for 100 terabytes a month. For visitors in Europe the server costs 7,819 dollars, CloudFront 7,675, Google 6,250, bunny.net 1,450. For visitors in South America 7,819, 10,919, 6,906 and 4,950](./figures/prices.svg)
*Figure 13: The same photos, once for visitors in Europe and once in South America. Computed by bill.py from the price lists of December 30, 2026.*

| List price per GB, first and later steps | Europe | South America | Also |
|---|---|---|---|
| Straight from a server at AWS in Frankfurt | $0.09, 0.085, 0.07 | the same | the [price steps are explained here](../../../cloud/finops/data-transfer-costs/README.md#tb-07) |
| Amazon CloudFront [[10]](#r10) | $0.085, 0.08, 0.06 | $0.11, 0.105, 0.09 | $1.20 or $2.20 per million requests. Data from AWS to the edge is free |
| Google Cloud CDN [[11]](#r11), per GiB (2³⁰ bytes) | $0.08, 0.055 | $0.09, 0.06 | $0.75 per million requests, and $0.01 or $0.04 per GiB to fill the cache |
| bunny.net, standard network [[12]](#r12) | $0.01 | $0.045 | |

**One sum by hand**, CloudFront in Europe: 10,240 GB × 0.085 + 40,960 × 0.08 + 48,800 × 0.06 = 870.40 + 3,276.80 + 2,928.00 = $7,075.20. Add 500 million requests at $1.20 per million, $600, and it's $7,675. The rows of Google and bunny.net contain $450 more, because the 5 % that the cache misses leave the server at AWS for the normal price: 5,000 GB × $0.09. Google counts in GiB, so 100 TB are only 93,132 units there. The free first terabyte and the free requests of CloudFront are left out.

- **CloudFront makes this traffic 2 % cheaper in Europe and 40 % more expensive in South America** than sending everything from Frankfurt. Google's list saves 20 % and 12 %, bunny.net's 81 % and 37 %. (**calc**) With all of them the origin gets smaller too, and that isn't in these sums.
- **Small files turn it around.** Per million requests of 5 KB, only 5 GB flow. At $0.085 that's $0.43, but $1.20 for the requests.
- **The cheap price is a real price, and a different product**: ask for its cities, its protection against floods, its limits, and who answers at night. The page measured none of them.
- **These are list prices.** CloudFront itself offers discounts from about 10 TB a month on, for a promise of volume [[10]](#r10). What large customers pay isn't public.

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="co-15"></a>
## `CO-15` Edge Configuration
<!-- Cost & Setup |  | An edge in one block of NGINX, and the questions for every CDN -->
A reverse proxy with a cache is a small edge of your own. This is a shop like Nayra's for NGINX, a widely used web server. If you've never set one up, skip the block and read the table below it: each line there is a rule that you know from the scene. The block hasn't been run for this page, only held against the manual [[13]](#r13).

```nginx
proxy_cache_path /var/cache/edge levels=1:2 keys_zone=edge:100m
                 max_size=500g inactive=7d use_temp_path=off;

upstream origin {
    server origin.photos.example:443;
    keepalive 32;
}

server {
    listen 443 ssl;
    server_name photos.example;
    ssl_certificate     /etc/nginx/photos.crt;
    ssl_certificate_key /etc/nginx/photos.key;

    location / {
        proxy_pass https://origin;
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        proxy_set_header Host photos.example;
        proxy_ssl_server_name on;
        proxy_ssl_name photos.example;
        proxy_ssl_verify on;
        proxy_ssl_verify_depth 3;
        proxy_ssl_trusted_certificate /etc/ssl/certs/ca-certificates.crt;

        proxy_cache edge;
        proxy_cache_key $scheme$host$request_uri;
        proxy_cache_min_uses 2;
        proxy_cache_lock on;
        proxy_cache_revalidate on;
        proxy_cache_background_update on;
        proxy_cache_use_stale error timeout http_500 http_502 http_503 http_504;
        add_header X-Cache-Status $upstream_cache_status always;
    }
}
```

| Line | In the scene | What happens without it |
|---|---|---|
| `max_size`, `inactive` | the size of the drawer, and when an unused sheet goes | without `max_size` the disk fills up |
| `keys_zone=edge:100m` | the list of what's in it | too small, and copies are thrown out early. 1 MB holds about 8,000 names, so this is enough for 800,000 |
| `proxy_cache_min_uses 2` | the notebook | every rare file is written to disk |
| `proxy_cache_lock on` | one letter for all at the door | off by default. A hundred visitors are a hundred requests |
| `proxy_cache_revalidate on` | the postcard | the whole file comes again |
| `proxy_cache_use_stale` | the old copy instead of none | an error page when the origin is down |
| `proxy_cache_background_update on` | Uli gets the old one, the postcard is written behind his back | even with `stale-while-revalidate` in the origin's header, one visitor has to wait |
| `proxy_ssl_verify_depth 3` | how many people may vouch for each other until it's one that Nayra knows | the default allows one certificate between the origin's and a known root. Let's Encrypt's default chains have more [[36]](#r36), and then every miss ends in an error 502 |
| `keepalive 32` and the two lines on HTTP 1.1 and `Connection` | an open line to Vienna | a new connection per request, depending on the version |

**What it doesn't say.** There's no purge: `proxy_cache_purge` belongs to the paid version. With this block, replace files by new names, and give fixed names a short lifetime. There's also no `proxy_cache_valid`, so an answer without `Cache-Control` or `Expires` isn't stored. That's the careful choice, keep it. An answer with `Set-Cookie` isn't stored either. `proxy_cache_lock` waits 5 seconds by default. Then the visitor's request goes to the origin after all. If the origin needs longer than that for an answer, the crowd is back. The key holds every query parameter, so `?x=1` and `?x=2` are two misses. Many recipes add `updating` to `proxy_cache_use_stale`. Then the visitor after the date gets the old copy *however old it is*, a price from last week too. The header `stale-while-revalidate=30` does the same with a limit. When the origin is down, the block above does hand out copies of any age: `inactive=7d` only removes what nobody has asked for in 7 days. If you want a limit, take the errors out of `proxy_cache_use_stale` and let the origin send `stale-if-error=86400`. And NGINX doesn't look at `Authorization`, the header in which programs send their key, when it stores, so an API behind it has to send `private` ([why](../../../apis-backend/http-messages/http-caching/README.md#st-25)).

**Seven questions for any CDN**, before the first visitor comes:

1. What's in the cache key, and which query parameters?
2. What happens to an answer without `Cache-Control`?
3. Does a setting overrule the origin's headers? For which paths?
4. Do a hundred visitors at once make one request? Per server, per city, or in all?
5. What does the visitor get when the origin is down?
6. How do I purge, how fast, and how do I see that it's done everywhere?
7. How do I get off it within minutes, if its control panel is down too?

Level 2 has shown what to set. Level 3 opens the edge: where do the milliseconds go, what lies on the disk, and what happens when several of these rules meet in the same second?

Sources: [[13]](#r13)[[36]](#r36)

# Level 3: Under the hood
The photo again, now with every millisecond, and the edge from the inside. The people keep their roles: Rosa comes first, Tomé right after her, Uli after the date.

What was computed here comes from `walk.py`, `drawer.py`, `bill.py` and the programs in `build/`. The CDNs weren't tested. What the page says about them stands in their manuals and reports, as they read in December 2026.

![A frame in a data center with rows of blue sockets. About a hundred thin yellow glass fiber cables with small number tags run into it in thick bundles](./figures/patch-panel.jpg)
*Figure 14: A panel of the internet exchange AMS-IX in Amsterdam, 2008, where networks connect their glass fibers with each other. Places like this one are where an edge gets "near": one short cable to each of many networks. Photo: Fabienne Serriere, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:AMS-IX_optical_patch_panel.jpg). Scaled down.*

<a id="sm-16"></a>
## `SM-16` Cache Miss in Slow Motion
<!-- One Photo | Rosa, Tomé and Uli in milliseconds | Where 230 ms go, and why "still valid" is no faster than a new photo -->
Three visitors in São Paulo want `photo-42.jpg`, and each opens a new connection to GRU1. Rosa finds nothing there, Tomé finds the copy, and Uli finds one that's past its date.

![Slow motion in ten steps. Rosa's request finds nothing at GRU1 and travels to Frankfurt, the photo comes back after 212.5 milliseconds and is complete at 230. Tomé's comes from GRU1 and is complete at 30.1. For Uli Frankfurt only says still valid, and he has it at 230.1](./figures/slowmotion.svg)
*Figure 15: Whoever waits long, waits for the arrow across the ocean. Each visitor's clock starts at 0. Times from walk.py.*

| Visitor | Time | What happens | In the scene |
|---|---:|---|---|
| Rosa | 0 ms | greets GRU1: TCP, then TLS 1.3 | she enters the shop |
| | 10 | both round trips of 5 ms are over, the request leaves | |
| | 12.5 | GRU1 has the request and no copy. It asks Frankfurt on a connection that's already open | the letter to Vienna |
| | 112.5 | Frankfurt has the request, and sends the photo | |
| | 212.5 | the photo reaches GRU1. It's stored and passed on at the same time | the master arrives |
| | 230 | Rosa has all 200,000 bytes | |
| Tomé | 12.5 | GRU1 has the request, and the copy. Reading it takes 0.1 ms (set) | the drawer |
| | 30.1 | Tomé has all bytes | five minutes |
| Uli | 12.5 | the copy is past its date. GRU1 asks: "still this version?" | "is it still valid?" |
| | 212.5 | Frankfurt says `304 Not Modified`, some hundred bytes | the postcard |
| | 230.1 | Uli has all bytes, from the copy in GRU1 | |

**Why the last piece takes 17.5 ms.** A new TCP connection may first send only 10 packets, 14,480 bytes, and doubles with each round trip: 14,480 + 28,960 + 57,920 + 115,840 = 217,200. So 200,000 bytes need four rounds. The first arrives after half a round trip, 2.5 ms, the others take 5 ms each: 2.5 + 3 × 5 = 17.5. (**calc**) "Frankfurt" is Leni's shield here. If the photo isn't there either, she asks the origin, and Rosa's times grow by 1 ms.

```text
$ python3 walk.py
round trips for 200,000 bytes on a new connection: 4
                                  first byte  complete
without a CDN                       600.0 ms 1200.0 ms
first visitor, no connection yet    615.0 ms 1215.0 ms
first visitor, connection open      215.0 ms  230.0 ms
second visitor, from the disk        15.1 ms   30.1 ms
after the date: still valid?        215.1 ms  230.1 ms
API call without a CDN              600.0 ms  600.0 ms
API call through the edge           215.0 ms  215.0 ms
```

- **Row 1 against row 3**: without a CDN the four rounds take 200 ms each, and the two greetings as well. The edge replaces six long round trips by one long and some short ones.
- **Row 2 is the surprise**: if GRU1 has no connection to Frankfurt yet, the first visitor waits 15 ms *longer* than without a CDN. The edge has to do the same six long round trips, and its own way comes on top. That's why edges keep connections open, and why a test with a single visitor shows a CDN at its worst.
- **Row 5 against row 3**: "still valid" saves 200 KB on the ocean and no time at all. For the visitor a revalidation is a miss.
- The connection to Frankfurt has to be warmed up too: open, and used enough that it may send 200 KB at once. Linux by default takes a connection's speed back after a pause. The side that *sends* across the ocean has to turn that off (`tcp_slow_start_after_idle = 0`), so the shield or the origin. Otherwise the photo needs its four long rounds again, and Rosa has it after 12.5 + 4 × 200 + 2.5 = 815 ms instead of 230. (**calc**)

<a id="sm-17"></a>
## `SM-17` Cache Status on the Wire
<!-- One Photo |  | What two real websites say about their copies, field by field -->
You don't have to guess where an answer came from. Most edges write it into the headers. These two are real, from December 31, 2026, 02:35 UTC. Fields that say nothing about caching are left out.

```http
GET / HTTP/1.1
Host: www.netlify.com

HTTP/1.1 200 OK
Age: 5120
Cache-Control: public,max-age=0,must-revalidate
Cache-Status: "Netlify Edge"; hit; ttl=31530880
Date: Thu, 31 Dec 2026 02:35:49 GMT
Etag: "872965eee3f178e97d81428503b178a4-ssl"
Vary: Accept-Encoding
```

- **`Age: 5120`**: the copy left the origin 5,120 seconds ago, 85 minutes.
- **`ttl=31530880`**: for so many more seconds it's good at the edge. 31,530,880 + 5,120 = 31,536,000, exactly 365 days.
- **`max-age=0, must-revalidate`** is for the browser: ask each time. So the edge keeps the page for a year, the browser not at all, and the edge can do that because a new release purges it.
- **`Cache-Status`** is a standard (RFC 9211) [[14]](#r14). Each cache on the way adds its name and `hit`, or `fwd=` with the reason why it had to ask: `uri-miss` (never seen), `vary-miss` (seen, but for another variant), `stale` (too old), `bypass` (told not to look). `collapsed` means that the request traveled together with another one.

The second one is Fastly's own homepage, with Fastly's own fields:

```http
X-Served-By: cache-sjc10058-SJC, cache-sjc10075-SJC, cache-xxx-xxxx0000000-XXX
X-Cache: MISS, HIT, HIT
X-Cache-Hits: 0, 44, 77
```

Three caches stood in the way. Read from left to right it goes from the origin's side to yours: two in SJC (San Jose), and the edge near the visitor, whose name is hidden here. The first one says `MISS`, but that was when the copy was fetched. **The last entry counts for this request**: a hit, the 77th at that server. Whoever searches the line for the word `MISS` counts this answer wrong.

To see how it's done for your page: `curl -sI https://www.example.com/` prints the headers. Ask twice, because the first question may be the one that fills the cache.

Sources: [[14]](#r14)[[15]](#r15)[[16]](#r16)[[17]](#r17)

<a id="cs-18"></a>
## `CS-18` Zipf Popularity & Cache Size
<!-- The Drawer | What fits, what stays | How much a ten times larger cache really brings -->
A few pieces are famous and thousands are nearly unknown. Files behave the same way, and a simple rule describes it well: the file of rank 10 is asked for about a tenth as often as the first, the one of rank 100 about a hundredth. That's *Zipf's law*. Real websites are a little flatter, so this simulation uses the power 0.9: rank 10 gets 1/8.

`drawer.py` plays 800,000 requests for 400,000 files of very different sizes, and counts the second half:

```text
$ python3 drawer.py
400,000 files, 68 GB, middle one 40 KB, mean 170 KB
800,000 requests for 191,908 files, 56 % of them asked for once
                  keep everything           only the second time
drawer      requests   bytes  written    requests   bytes  written
  0.1 %       20.3    12.7    87.3        21.9    14.0    67.0
  0.3 %       27.9    19.8    80.2        29.8    21.7    59.3
    1 %       37.8    30.3    69.7        40.3    33.0    48.0
    3 %       48.5    42.0    58.0        51.9    45.9    35.1
   10 %       62.6    57.5    42.5        67.0    62.4    18.6
   30 %       78.5    75.4    24.6        72.9    68.9    12.1
drawer 1 %, nothing above 1 MB:  requests 42.0  bytes 25.1  written 37.3
```

![Two curves over the size of the drawer on a logarithmic axis. By requests from 20 percent at a tenth of a percent to 78 percent at 30 percent of all bytes, by bytes always a few points lower](./figures/zipf.svg)
*Figure 16: Each time the drawer gets ten times larger, the ratio by requests gains 17 to 30 points. The axis has unequal steps. Computed by drawer.py.*

- **The first bytes are worth the most.** With room for 1 % of all bytes, more than a third of the requests are hits. With ten times as much it isn't ten times as many, but 62.6 %. That's why a small edge near the visitors makes sense at all.
- **By bytes it's lower in each row**, because one large file pushes out many small ones and is then rarely asked for again.
- **Refusing files above 1 MB** (last line) lifts the requests at 1 % from 37.8 to 42.0 % and lowers the bytes from 30.3 to 25.1 %. Good for the origin's processors, bad for its line. You have to know which of the two you want to protect.
- **These hit ratios are low** because nothing here is as concentrated as a real website, where the logo and the style sheet are part of every page. The shape is what carries over, not the values.

<a id="cs-19"></a>
## `CS-19` Cache Admission
<!-- The Drawer |  | Why the first request for a file shouldn't store it, and when that rule loses -->
Nayra's notebook exists in real CDNs. In 2015 two people from Akamai published what a group of servers saw in two days: of roughly 400 million files, 74 % were asked for only once [[18]](#r18). Storing them is work for nobody.

Their notebook is a [Bloom filter](../../../data-structures-algorithms/probabilistic-structures/bloom-filters/README.md), a list of names that needs only a few bits per name because it stores no names, just marks. It sometimes claims to know a stranger, and never forgets a name that it has. With the rule "store at the second request", on 47 servers with live traffic [[18]](#r18):

| | Everything stored | Second request only |
|---|---:|---:|
| Bytes from the cache | about 74 % | 83 % |
| Writes to the disks, per second | 10,209 | 5,738 |
| Mean time to read from a disk | 15.6 ms | 11.9 ms |

(The two values of 74 % have nothing to do with each other.)

![Three pairs of bars for a drawer of 1, 10 and 30 percent of all bytes. The rule of the second time wins at 1 and 10 percent and loses at 30 percent](./figures/admission.svg)
*Figure 17: The rule helps as long as places are scarce. In the largest drawer it only makes each file travel twice. Computed by drawer.py.*

**The rule can lose.** In the simulation it's better up to a drawer of 10 %. At 30 % it's worse, 72.9 instead of 78.5 % of the requests: nearly everything would fit, and the notebook makes each file travel twice before it may stay. It also hurts after a purge, on the day of a release, and in small cities where even good files are asked for twice a day. So real caches combine it: a new file goes into memory for a short time, and onto the disk only when somebody comes back. Cloudflare described that in 2020, after a test in which the rule had cut the disk writes roughly in half [[19]](#r19).

Sources: [[18]](#r18)[[19]](#r19)

<a id="cs-20"></a>
## `CS-20` Cache Index & Flash Wear
<!-- The Drawer |  | 10 bytes per file decide how much memory a server needs -->
A drawer is only fast if Nayra knows without opening it whether the piece is in there. An edge has the same problem with hundreds of millions of files. If it had to read the disk to learn that a file is *missing*, each miss would cost disk time.

So the list of contents lies in memory. Apache Traffic Server (its name stands in the `server` header of Wikipedia's pictures) uses 10 bytes per entry [[20]](#r20): the place on the disk, a rough size, a short piece of the key's fingerprint. The address itself isn't in there. It lies on the disk, in front of the content, and is compared after reading.

```text
$ python3 bill.py disk
photos of 200 KB          614 million entries x 10 bytes =   6.1 GB of memory
setting for 8,000 B    15,360 million entries x 10 bytes = 153.6 GB of memory
keep everything        216 TB written a day = 1.76 times the whole drive
second time            121 TB written a day = 0.98 times the whole drive
```

That's the busy video server of the reference table, with 16 × 7.68 = 122.88 TB. It isn't one of the reference CDN's, whose cities send only 20 Gbit/s each.

- **Memory**: the size of the list is fixed at the start from an expected mean size. The default is 8,000 bytes per file [[20]](#r20), and that would reserve 153.6 GB for this server. For photos of 200 KB, 6.1 GB are enough. Set wrongly in the other direction, the list is full while the disk is half empty.
- **Wear**: flash can be written only so often. A drive made for reading, such as Kioxia's CD8-R with 7.68 TB, is rated for one full write per day [[35]](#r35). Storing every miss writes 100 / 8 × 0.2 = 2.5 GB a second, 216 TB a day. That's 1.76 full writes, more than the rating. With 44 % fewer, as Akamai measured, it's 0.98, just within it.
- **What goes out first**: Traffic Server writes the disk in a circle and overwrites what has been *stored* for longest [[20]](#r20). It's not a list of what was used last. That costs hits, and it saves writes, because hardly anything is moved.
- **A city is one drawer, not twenty.** Each file has its home on one of the servers, found by [consistent hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md). Only the few hottest files lie on all of them, because one server's network card couldn't send a famous photo alone.

Sources: [[18]](#r18)[[20]](#r20)[[35]](#r35)

<a id="cs-21"></a>
## `CS-21` Range Requests & Slicing
<!-- The Drawer |  | How one minute from the middle of a film is stored without the film -->
A choir wants page 40 of an opera score. Nayra doesn't order the whole score. She orders pages 40 to 49, and files them as a piece of their own.

A video player jumps to a scene and asks for a range of bytes. Without slices, the edge has two bad choices: fetch the whole gigabyte before anything is stored, or not store it. So it cuts each large file into slices of the same size and treats every slice as a file with its own key.

![A strip with five slices of one mebibyte. The range that the player wants begins in slice 1 and ends in slice 2. Both are fetched whole, and only the marked part goes to the player](./figures/slices.svg)
*Figure 18: The player gets the marked part, the drawer gets two whole slices.*

The player asks, and gets its million bytes:

```http
GET /concert.mp4 HTTP/1.1
Host: photos.example
Range: bytes=1500000-2499999

HTTP/1.1 206 Partial Content
Content-Range: bytes 1500000-2499999/1000000000
Content-Length: 1000000
```

The edge has slices of 1 MiB, 1,048,576 bytes. 1,500,000 / 1,048,576 = 1.43 and 2,499,999 / 1,048,576 = 2.38, so it needs slices 1 and 2 (they count from 0). It asks the origin for `bytes=1048576-2097151` and `bytes=2097152-3145727`, 2,097,152 bytes for a wish of 1,000,000. The whole gigabyte has 954 slices. (**calc**)

- **The slice belongs in the key.** In NGINX that's `$slice_range`. Forget it, and all slices have the same title: every one is answered with the first [[21]](#r21).
- **Two versions in one film.** If the origin replaces the file while its slices are being fetched, the first half is old and the second new. NGINX compares the `ETag` of each slice with that of the first, writes `etag mismatch in slice response` and breaks off [[22]](#r22). The visitor's download stops in the middle. Files with new names don't have the problem.
- **Origins without ranges** send the whole file with status 200. CloudFront then passes on and stores all of it [[23]](#r23).
- **There are limits.** Cloudflare stores files up to 512 MB on its smaller plans [[8]](#r8). Larger ones go to the origin each time, and nobody notices until the bill comes.

Sources: [[8]](#r8)[[21]](#r21)[[22]](#r22)[[23]](#r23)

<a id="cs-22"></a>
## `CS-22` Request Collapsing
<!-- The Drawer |  | One letter for a hundred at the door, and the page that turns it into a trap -->
Rosa's cantata is three weeks away. In the meantime Tomé and 98 others ask for it. Nayra writes one letter, not a hundred. An edge does the same: the first request for a missing file goes out, the others wait for its answer. [Cache Stampede](../../../system-design/cache-operations/cache-stampede/README.md) explains locks and early renewal.

At an edge two things are special.

**"One" means one per what?** Per server, per city, or in all. With one per city, a file that suddenly everybody wants is still 100 requests, one from each city. Behind a shield it's one. Cloudflare promises one at a time per file "from a single location" [[8]](#r8).

**A private answer turns the queue into a trap.** A hundred people ask for `/my-orders`. The edge doesn't know yet that the answer is private, so 99 wait. The answer comes: `private`. It's for the first one only. If the edge now lets the next one go and makes the rest wait again, the last one waits 100 × 200 ms = 20 seconds. (**calc**) So a good edge remembers "this address isn't shared" and lets everybody pass at once. If yours doesn't, exclude such addresses from the cache by a rule of their own. The sign for it: pages behind the login are fast with one user, and slow in proportion to how many come at once.

Sources: [[8]](#r8)

<a id="pu-23"></a>
## `PU-23` Purge Races
<!-- Old Copies | How yesterday survives a purge | Two orders of events in which a purged copy comes back -->
Cosima calls all shops: "Throw the old cantata away!" All do it. The next day the old one is back in Nayra's drawer. Nobody made a mistake. There are two ways.

**The letter that was already on its way.** GRU1 asked before the change, and the answer arrives after the purge.

![A time axis with two lanes. GRU1 asks at 0, the origin reads version 1 at 100. At 120 the content changes, at 130 the purge reaches GRU1 and finds nothing. At 200 version 1 arrives and is stored](./figures/purge-race.svg)
*Figure 19: At 130 ms there's nothing to throw away. The old version comes 70 ms later and stays for a whole lifetime. The times of change and purge are set.*

**The wrong order.** The edge is purged first and the shield second. Somebody asks between the two. GRU1 has nothing, asks the shield, and gets the old version again. Then the shield is purged. Its copy is gone, the one in GRU1 stays. `step5.py` plays both orders with a lifetime of 60 seconds:

```text
$ python3 step5.py purge
purged edge, shield: version at second 11, 59, 60: 1 1 2
purged shield, edge: version at second 11, 59, 60: 2 2 2
```

Purged in the wrong order, version 1 is still served at second 59. It ends only with its lifetime. With a lifetime of a day that would be a day.

**What helps**

- Purge from the inside out: first the shield, then the edges. A CDN does that for its own tiers, or should. If you put two CDNs or your own NGINX behind each other, it's your job.
- An edge that counts purges, and doesn't store an answer whose request left before the last one. Exercise 3 builds it.
- Without control over the edge: **purge a second time**, after longer than the slowest answer of your origin. It costs a few more misses, and it doesn't help if a request can hang for longer than that.
- New names don't have the problem at all. The old copy comes back under the old name, and nobody asks for that any more.

<a id="pu-24"></a>
## `PU-24` Right in One City, Wrong in Another
<!-- Old Copies |  | A fault that takes hours, because everybody who looks sees something else -->
"The price is wrong." You look: it's right. The customer sends a picture: it's wrong. You purge, look again: right. The customer: still wrong. Each of you asks another drawer.

**Look at the copies, not at the page.** For each place, write down four headers of the same address: the city (`X-Served-By`, or the letters at the end of `CF-Ray`), `Age`, `ETag`, and the cache status.

| What you see | What it is | What to do |
|---|---|---|
| One city has another `ETag` and a large `Age` | the purge didn't get there, or came too early | purge again. Then find out which of the two orders above it was |
| One city, two answers in turn | two servers in it, or two origins with different versions | ask the origin ten times directly, with its own address |
| The same city, right for you and wrong for them | another key: language, device, `Accept-Encoding`, a cookie | send exactly the customer's headers |
| All cities right, one customer wrong | the browser's own copy, or a company proxy | a private window. If that helps, only a new name will |
| `Age` is small, the content old | the edge asked a moment ago, and got the old one | look one tier further in: shield, origin, database |

**The last row is the one that takes hours**, because a fresh `Age` looks like proof. It only says when the copy left the origin, not that the origin was right. If the origin reads from a [cache of its own](../../../system-design/caching-strategies/cache-aside/README.md) or from a database copy that lags behind, a purge fetches the old value with a new date.

**You can't choose the city from your desk.** With one address for all cities, the network picks yours. You need somebody there, a measuring service with computers in many countries, or the logs of the CDN: status, city and `ETag` in each line. Turn them on before you need them.

<a id="or-25"></a>
## `OR-25` Exposed Origins
<!-- The Origin | What the edge can't hide | How somebody walks around the CDN, and which door lock really holds -->
Cosima's private address isn't in the phone book any more. But it stands on every old sheet. Whoever finds it can write to her directly, forty thousand letters if they like, and Leni never sees one.

![On the left a visitor goes through the edge to the origin. Below an attacker goes around the edge, straight to the origin's own address. A third one goes through the same CDN with an account of their own](./figures/exposed.svg)
*Figure 20: The CDN protects a name. The origin still has an address. The third way looks like the CDN, because it is the CDN.*

**How the address gets out**: old DNS records, which others collect and keep; another name on the same machine, such as `mail.` or `dev.`; an email that the server itself sends [[24]](#r24); an error page that prints its host name. So change the address after moving behind a CDN. And don't count on it staying secret.

| Lock on the origin | Stops a stranger who knows the address | Stops a stranger with an account at the same CDN | Price |
|---|---|---|---|
| Nothing, "nobody knows it" | no | no | none |
| Only the CDN's addresses may connect | yes. A flood only if the list is checked in the network *in front of* your line, such as the cloud's firewall | **no** | keep the list up to date. AWS maintains one for CloudFront [[25]](#r25) |
| A secret header that the edge adds | the request yes, the flood no: it already fills the line | yes, as long as it stays secret | send it only encrypted, change it from time to time |
| A certificate that only *your* edge configuration has | yes, but each attempt costs the origin a handshake | yes | your own certificate, and its renewal |
| A tunnel: the origin calls the CDN and accepts nobody | yes, there's no open door | yes | one more program that has to run |

The third column is the one that's forgotten. Any customer of the same CDN can enter your origin's address as theirs, and their requests then come from the permitted addresses, past all your rules at the edge. Cloudflare says it about its shared certificate: it only guarantees that a request comes from Cloudflare's network [[26]](#r26). Combine two: the list of addresses, in front of your line, against the flood, and a secret or a certificate against the neighbor.

**Before you lock the door, list who else knocks.** The list is for IPv4 and IPv6, or the second one stays open. The health check of your load balancer and your own monitoring don't come through the CDN and don't know the secret: give them a rule of their own, or they report a healthy origin as dead. And if the origin gets its certificate by having the issuer fetch a file from it, that visitor comes from outside too. Weeks later the renewal fails. Prove the name by a DNS record instead, which needs no open door [[37]](#r37).

Sources: [[24]](#r24)[[25]](#r25)[[26]](#r26)[[37]](#r37)

<a id="or-26"></a>
## `OR-26` CDN Outages & Origin Capacity
<!-- The Origin |  | What reaches the origin when the network in front of it is gone -->
The shop burns down, and forty choirs write to Vienna. In numbers: `photos.example` sends 1,000 Mbit/s to its visitors at the peak, and its origin sees 50 of them, or 10 behind the shield. Without the CDN it would be all 1,000, 20 times what the edges pass on and 100 times what the shield does. The origin's line takes 200. Of what arrives, 80 % is refused: 1 − 200 / 1,000. (**calc**)

So "we just switch the CDN off" is a plan only if somebody has done this sum. What there is instead:

| Plan | Helps when | Doesn't help when |
|---|---|---|
| The edge serves old copies (`stale-if-error`) | the *origin* is down | the CDN is down |
| An origin that can carry everything | the CDN is down | you'd pay for 100 times the load behind the shield, all year |
| A second CDN, always with a part of the visitors | one CDN is down, and the switch is in your hand | both depend on the same thing: the same DNS, the same faulty rule of yours |
| A second CDN, only for emergencies | the same, but it starts empty: its misses all go to your origin | the origin can't take the first minutes |
| A small emergency page elsewhere | you'd rather say something than nothing | |

**A second CDN isn't free.** Each cache sees fewer visitors and misses more. You promise less volume to each and pay a higher price. Purges, rules and certificates have to be right twice. And you can use only what both can do. It's worth it when an hour without the website costs more than that in a year.

**The switch has to work without the CDN.** On November 18, 2025, Cloudflare's network failed to deliver much of its traffic from 11:20 UTC, and it flowed largely as normal again by 14:30. From 11:30 to 13:10, and with a backlog again from 14:40 to 15:30, customers without an open session had trouble logging in to the control panel: the login page itself used a service that was down [[27]](#r27). Whoever had their DNS in the same hands, and no open session, had no button left to press. (**our reading**: the report doesn't say how many) So keep the DNS, or at least a tested access key for it, somewhere else, and give the record a lifetime of a minute and not a day.

**Coming back is the second blow.** An empty edge asks for everything at once. Let the visitors back in steps, one country after the other, and watch the origin's misses per second, not the errors at the edge.

Sources: [[27]](#r27)

<a id="or-27"></a>
## `OR-27` DDoS Absorption
<!-- The Origin |  | Why a flood from everywhere drowns one server and not a hundred cities -->
Pranksters in all countries send Cosima empty envelopes. If they all go to Vienna, the mail truck can't get through her street any more. If each ends up in the shop of its own city, every shop throws away a small heap.

A *DDoS attack* is a flood from many computers at once, meant to fill a line or tire out a server. With one address in all cities, the flood is split where it starts, and each city drops its part before it crosses the ocean. That works because of three conditions:

1. **The city's lines must hold it.** Each city of the reference CDN sends 20 Gbit/s at its usual peak and has lines for 40. The flood of [Cloudflare's case](#rc-30) would bring 7,300 / 100 = 73 Gbit/s to each of them. (**calc**) Our CDN would drown. Size is the protection.
2. **The edge must recognize it cheaply.** Packets that no real visitor sends are dropped within the kernel, before a connection exists.
3. **It must end at the edge.** A flood of *correct* requests for things that aren't cached goes straight through. `/search?q=1`, `/search?q=2` and so on are all misses. So is `/photo-42.jpg?x=1`, `?x=2`, if the key contains every parameter. Against that the cache is no protection at all. What helps: a key with known parameters only (exercise 4), a limit per visitor at the edge, and a limit on how many requests the edges may have open to the origin.

<a id="rc-28"></a>
## `RC-28` Fastly, June 8, 2021
<!-- Real Cases | What really happened | A valid setting, a sleeping bug, and errors from 85 % of a network -->
**What people saw.** Errors, all over the world, on websites of companies that share nothing but their CDN. It was 09:47 UTC, a Tuesday morning in Europe.

![A time axis from 09:47 to 12:44 UTC. Errors begin at 09:47, the monitoring reports at 09:48, the setting is found at 10:27, recovery begins at 10:36, most services are back at 11:00, the incident is over at 12:35](./figures/fastly.svg)
*Figure 21: One minute to notice, 39 more until the setting is found, 9 more until the first services recover. Times from Fastly's report.*

**What happened inside**, as Fastly tells it [[28]](#r28):

| UTC | |
|---|---|
| May 12 | a new version of the software goes out. It contains a bug that only a certain customer setting, under certain circumstances, can wake |
| June 8, early | a customer changes a setting. It's valid. It wakes the bug, and 85 % of the network returns errors |
| 09:47 | begin of the disruption |
| 09:48 | Fastly's monitoring sees it |
| 10:27 | the engineers have found the setting |
| 10:36 | the first services recover, after 49 minutes |
| 11:00 | most services are back |
| 12:35 | the incident is mitigated |
| 17:25 | the repaired software starts to go out |

**The cause** is neither the customer nor the setting. It's software that let one customer's input stop servers that work for all the others, and a new version that ran for 27 days before anybody noticed. What the setting was, and what the bug did, isn't in the report.

**One thing doesn't fit together.** The 49 minutes run from 09:47 to 10:36. The report's summary says that 95 % of the network worked normally again *within* them. Its table says that at 10:36 services only *began* to recover, and that most were back at 11:00. When the 95 % were really reached, the report doesn't settle.

**What changed.** The setting was disabled, and from 17:25 on the same day the repaired software went out. Fastly announced a complete investigation, and wanted to find out why its tests hadn't seen the bug. What came of that isn't in this report.

**What to take from it.** A CDN sells you a hundred cities, and they look independent. But they run the same software and get the same settings, often within seconds. **A hundred copies of one mistake aren't a hundred safeguards.** All shops use the same model of copying machine, and one unusual sheet jams it.

Sources: [[28]](#r28)

<a id="rc-29"></a>
## `RC-29` Railway, March 30, 2026
<!-- Real Cases |  | 52 minutes in which other people's pages lay in a shared cache -->
**What people saw.** Railway runs other companies' programs and puts a CDN in front of them, for those who want it. For 52 minutes, answers were stored and handed out from the shared cache, and visitors of some programs may have seen pages that were meant for somebody else, even without being logged in [[29]](#r29). How many did isn't in the report.

**What happened inside.** At 10:42 UTC an engineer changed the configuration at Railway's CDN provider. The aim was to switch on *surrogate keys*, labels on stored answers, so that files could be cached per domain. The side effect: caching was also switched on for domains that had it switched off, about 0.05 % of the domains at Railway. At 11:14 came the first signs, from inside and from users. At 11:34 the change was reverted and everything in the cache was purged, worldwide.

**Which line decided whom it hit.** The edge obeyed `Cache-Control` where a program sent it, and `Set-Cookie` headers "were not cached", as the report puts it. But most GET answers *without* a caching header were stored. So a program that said "private" was safe. One that said nothing, because it had never stood behind a cache, was not.

**What changed.** Railway reports more tests for caching before a change goes live, and CDN changes that are spread over hours instead of minutes.

**What to take from it.** The programs hadn't changed. The world around them had. `Cache-Control: private` on each page with a name in it is one line, and it holds on the day on which somebody else puts a drawer in front of you. The program below plays it: `careless` is the edge that stores what has no rule.

```text
$ python3 step4.py careless
Joaquim  gets: Orders of Joaquim  (GRU1; fwd=uri-miss)
Nina     gets: Orders of Joaquim  (GRU1; hit)
```

```text
$ python3 step4.py careless private
Joaquim  gets: Orders of Joaquim  (GRU1; fwd=uri-miss)
Nina     gets: Orders of Nina     (GRU1; fwd=uri-miss)
```

Nina gets Joaquim's orders, and with the one header she gets her own. Another such day, with another cause, is [Steam's Christmas of 2015](../../../apis-backend/http-messages/http-caching/README.md#rc-30).

Sources: [[29]](#r29)

<a id="rc-30"></a>
## `RC-30` Cloudflare & 7.3 Tbit/s, May 2025
<!-- Real Cases |  | 37.4 TB in 45 seconds, split among 293 cities -->
**What people saw.** Nothing, and that's the point. A hosting company that uses Cloudflare to protect its network was attacked in the middle of May 2025. In 45 seconds 37.4 TB arrived, at the highest moment 7.3 Tbit/s [[30]](#r30).

**What happened inside.** The packets came from 122,145 addresses in 161 countries, about a quarter each from Brazil and Vietnam. They all went to one address. But that address was announced from all of Cloudflare's cities. So the flood was taken apart by the routes of the internet, and dropped in 477 data centers at 293 places.

![Bars in gigabits per second. Split among 100 cities the flood is 73 for each, a city's lines hold 40. Split among 293 it's 25. The usual peak of a city is 20, the origin's line takes 0.2](./figures/flood.svg)
*Figure 22: With 100 cities the flood is more than each of them can take in. With 293 it's 25, which the lines hold at night but not on top of the usual peak: 25 + 20 = 45. Computed from Cloudflare's report [[30]](#r30) and the reference table, the sums stand below.*

The sums: 37.4 TB × 8 / 45 s = 6.6 Tbit/s on average, which fits a peak of 7.3. 7,300 / 293 = 25 Gbit/s per city. And the report counts 26,855 addresses sending in an average second: 6.6 Tbit/s / 26,855 = 250 Mbit/s for each. (**calc**) The mean hides something, though: if a quarter came from Brazil, the cities there got far more than 25.

**What decided.** In each city a program takes samples of the packets, looks for a common pattern, and loads a rule into the kernel that drops what matches. No person was involved, and the servers tell each other about patterns.

**What to take from it.** 45 seconds are over before anybody has read the alarm. **Whatever needs a person comes too late**, so the protection has to be on before the attack. Records don't last: in its report on the fourth quarter of 2025, Cloudflare names 31.4 Tbit/s [[31]](#r31).

Sources: [[30]](#r30)[[31]](#r31)

<a id="rc-31"></a>
## `RC-31` Netflix Open Connect
<!-- Real Cases |  | A company that builds its own drawers, gives them away, and fills them at night -->
**The problem.** Films are large, and everybody watches in the evening. A CDN bills by the gigabyte, and the lines of the internet providers are full at the same hours.

**What Netflix did.** It builds its own servers, and gives them to internet providers for free. The provider supplies the place, the power and the line [[32]](#r32). The servers stand in two kinds of places: at internet exchanges, where providers connect to them, and inside the networks of providers that qualify. In the second case the film doesn't even come from a building nearby, but from the viewer's own network, and the provider saves the traffic from outside.

**What decided: it knows tomorrow.** Netflix can predict well what will be watched, and when. So these boxes don't wait for the first viewer. They're filled ahead, in the quiet hours, by default from 2 AM to 2 PM local time [[33]](#r33). There's no Rosa who waits three weeks.

| A storage server, as listed in December 2026 | | Source |
|---|---|---|
| Room | up to 120 TB | [[34]](#r34) |
| Sends | about 200 Gbit/s | [[34]](#r34) |
| Power at the peak | about 400 W | [[34]](#r34) |
| Fill per night | at most 1.2 Gbit/s for 12 hours, up to 6.5 TB | [[33]](#r33) |

1.2 Gbit/s / 8 × 43,200 s = 6.48 TB, so the numbers fit together. And at 200 Gbit/s the box sends as much in 260 seconds as it receives in a whole night. Six evening hours at that rate are 540 TB, 83 times the night's delivery. (**calc**) That's the entire idea of a CDN in one line: in once, out many times.

**When is that right for you?** Hardly ever. Netflix has few titles, a huge volume, no secrets between viewers and a good forecast. A shop has the opposite: many small answers, half of them personal. The way there leads over price first: once a tenth of a cent per gigabyte is worth a team, compare again.

Sources: [[32]](#r32)[[33]](#r33)[[34]](#r34)

# Build your own
An edge and its origin on your own computer, from the empty drawer to the shop that burns down. You need Python 3.9 or later and nothing else. All servers listen only on your computer itself. The clock is a number that the programs set, so nobody has to wait 60 seconds. Save the programs in one folder as `step1.py` to `step5.py`: each one builds on those before it.

<a id="by-32"></a>
## `BY-32` Edge with a Drawer
<!-- Build Your Own | Five steps | One origin, one edge, and copies that end after 60 seconds -->
`Origin` is Vienna and counts its letters, `Edge` is Nayra. Both are real web servers.

```python
# Step 1: a copy shop. An edge in front of an origin keeps each answer until its date.
# Run: python3 step1.py
import http.client
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

NOW = [0]                                     # the clock of this small world, in seconds


class Copy:
    def __init__(self, status, headers, body):
        self.status, self.headers, self.body = status, headers, body
        self.born = NOW[0] - int(headers.get("Age", 0))      # it may have been in another drawer before
        found = re.search(r"max-age=(\d{1,9})", headers.get("Cache-Control", ""))
        self.life = int(found[1]) if found else 0

    def fresh(self):
        return NOW[0] - self.born < self.life


def start(answer):
    """A web server on a free port of this computer. answer(path, cookie) returns a Copy."""
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if re.fullmatch(r"/[A-Za-z0-9._-]{0,100}", self.path):
                copy = answer(self.path, self.headers.get("Cookie", ""))
            else:
                copy = Copy(400, {}, b"no such address\n")
            self.send_response(copy.status)
            for name, value in copy.headers.items():
                self.send_header(name, value)
            self.send_header("Content-Length", str(len(copy.body)))
            self.end_headers()
            self.wfile.write(copy.body)

        def log_message(self, *words):
            pass

    class Server(ThreadingHTTPServer):
        daemon_threads, request_queue_size = True, 128

    server = Server(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port


def ask(port, path, cookie=""):
    """What a visitor does, and an edge that has to ask further inside."""
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:
        line.request("GET", path, headers={"Cookie": cookie} if re.fullmatch(r"[\w=; .-]+", cookie, re.A) else {})
        reply = line.getresponse()
        kept = ("Age", "Cache-Control", "Cache-Status", "Set-Cookie", "Vary")
        return Copy(reply.status, {k: reply.headers[k] for k in kept if k in reply.headers}, reply.read())
    except (OSError, http.client.HTTPException):
        return Copy(502, {}, b"nobody answers\n")
    finally:
        line.close()


class Origin:
    """Vienna: has everything, and counts the letters."""
    def __init__(self):
        self.letters, self.version = 0, 1
        self.port = start(self.answer)

    def answer(self, path, cookie):
        self.letters += 1
        return Copy(200, {"Cache-Control": "max-age=60"}, b"%s, version %d\n" % (path.encode(), self.version))


class Edge:
    """The shop: looks into the drawer first."""
    def __init__(self, name, inside):
        self.name, self.inside, self.drawer = name, inside, {}
        self.port = start(self.answer)

    def answer(self, path, cookie):
        copy = self.drawer.get(path)
        word = "hit" if copy and copy.fresh() else "fwd=stale" if copy else "fwd=uri-miss"
        if word != "hit":
            copy = self.fill(path, cookie)
        headers = {**copy.headers, "Age": str(NOW[0] - copy.born), "Cache-Status": f"{self.name}; {word}"}
        return Copy(copy.status, headers, copy.body)

    def fill(self, path, cookie):
        copy = ask(self.inside, path, cookie)
        if copy.status == 200 and self.for_all(copy):
            self.keep(path, copy)
        return copy

    def for_all(self, copy):
        return copy.life > 0                  # step 4 will be more careful

    def keep(self, path, copy):
        self.drawer[path] = copy


if __name__ == "__main__":
    vienna = Origin()
    shop = Edge("GRU1", vienna.port)
    for second in (0, 5, 59, 60):
        NOW[0] = second
        copy = ask(shop.port, "/photo-42.jpg")
        print(f"second {second:2}  {copy.headers['Cache-Status']:20} age {NOW[0] - copy.born:2}   letters to the origin: {vienna.letters}")
    assert vienna.letters == 2
```

```text
$ python3 step1.py
second  0  GRU1; fwd=uri-miss   age  0   letters to the origin: 1
second  5  GRU1; hit            age  5   letters to the origin: 1
second 59  GRU1; hit            age 59   letters to the origin: 1
second 60  GRU1; fwd=stale      age  0   letters to the origin: 2
```

At second 59 the copy is still good, at 60 it isn't: the lifetime must be *greater* than the age. `Copy` remembers when the content left the origin, not when it arrived here. That's what `Age` is for, and step 5 needs it.

The edge answers only addresses made of letters, digits and `._-`. Everything else gets a 400. A small server that passes on whatever a stranger types is an open door.

<a id="by-33"></a>
## `BY-33` One Letter & Six Places
<!-- Build Your Own |  | A hundred visitors at once, a limit, and the rule of the second time -->
Step 2 lets visitors wait for a letter that's already on its way. A server answers each visitor in a *thread*, a line of work of its own. The `lock` lets only one of them look into the drawer at a time, and an `Event` is the bell that wakes all who wait. The difficult part is the end: whoever waits has to be woken even if the origin doesn't answer (`finally`), and must check whether the answer is for them. If it isn't, each asks alone. An error of the origin (500 and above) goes to all, or a hundred would knock again at a server that's already down. A "not found" goes to all only if the origin gives it a lifetime, such as `max-age=5`.

```python
# Step 2: a hundred people at the door, and one letter.
# Run: python3 step2.py, or python3 step2.py alone
import sys
import threading
import step1
from step1 import ask


class Edge(step1.Edge):
    together = True

    def __init__(self, name, inside):
        self.lock, self.trips, self.waiting = threading.RLock(), {}, 0
        super().__init__(name, inside)

    def fill(self, path, cookie):
        if not self.together:
            return super().fill(path, cookie)
        with self.lock:
            copy = self.drawer.get(path)
            if copy and copy.fresh():         # it came while this visitor was walking to the counter
                return copy
            trip = self.trips.get(path)
            first = trip is None
            if first:
                trip = self.trips[path] = {"back": threading.Event(), "copy": None}
            else:
                self.waiting += 1
        if first:
            try:
                trip["copy"] = super().fill(path, cookie)
            finally:
                with self.lock:
                    del self.trips[path]
                trip["back"].set()
            return trip["copy"]
        trip["back"].wait(15)
        with self.lock:
            self.waiting -= 1
        if trip["copy"] and (trip["copy"].status >= 500 or self.for_all(trip["copy"])):
            return trip["copy"]
        return super().fill(path, cookie)     # not meant for everybody: ask for this one alone


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["alone"]):
        sys.exit("say nothing, or: alone")
    Edge.together = sys.argv[1:] != ["alone"]
    door = threading.Event()

    class SlowOrigin(step1.Origin):
        def answer(self, path, cookie):
            copy = super().answer(path, cookie)
            door.wait(15)                     # Vienna is far away
            return copy

    vienna = SlowOrigin()
    shop = Edge("GRU1", vienna.port)
    people = [threading.Thread(target=ask, args=(shop.port, "/photo-42.jpg")) for _ in range(100)]
    for person in people:
        person.start()
    tick = threading.Event()
    while vienna.letters + shop.waiting < 100:     # until all hundred stand there or have a letter on its way
        tick.wait(.005)
    door.set()
    for person in people:
        person.join()
    print(f"100 visitors at once, letters to the origin: {vienna.letters}")
    assert vienna.letters == (1 if Edge.together else 100)
```

```text
$ python3 step2.py
100 visitors at once, letters to the origin: 1
```

```text
$ python3 step2.py alone
100 visitors at once, letters to the origin: 100
```

Step 3 gives the drawer six places and Nayra her notebook. The wishes are those of Level 1: 20 months, each with three famous pieces and four rare ones.

```python
# Step 3: a drawer with six places, and the rule of the second time.
# Run: python3 step3.py, or python3 step3.py all
import sys
from collections import OrderedDict
import step1
import step2
from step1 import ask


class Edge(step2.Edge):
    places, second_time = 6, True

    def __init__(self, name, inside):
        self.seen = OrderedDict()             # names only, for the last 1,000 strangers
        super().__init__(name, inside)
        self.drawer = OrderedDict()

    def answer(self, path, cookie):
        copy = super().answer(path, cookie)
        with self.lock:
            if path in self.drawer:
                self.drawer.move_to_end(path)          # just used: to the front of the drawer
        return copy

    def keep(self, path, copy):
        with self.lock:
            if path in self.seen or not self.second_time:
                super().keep(path, copy)
            self.seen[path] = True                     # the first time only the name is written down
            while len(self.seen) > 1000:
                self.seen.popitem(last=False)
            while len(self.drawer) > self.places:
                self.drawer.popitem(last=False)        # the one that nobody has used for longest


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["all"]):
        sys.exit("say nothing, or: all")
    Edge.second_time = sys.argv[1:] != ["all"]
    vienna = step1.Origin()
    shop = Edge("GRU1", vienna.port)
    wishes = []
    for month in range(20):
        wishes += ["/cantata", "/requiem", "/carols"] + [f"/rarity-{month}-{i}" for i in range(4)]
    hits = sum("hit" in ask(shop.port, wish).headers["Cache-Status"] for wish in wishes)
    print(f"{len(wishes)} wishes, from the drawer: {hits}, letters to the origin: {vienna.letters}")
    assert hits == (54 if Edge.second_time else 0) and hits + vienna.letters == 140
```

```text
$ python3 step3.py
140 wishes, from the drawer: 54, letters to the origin: 86
```

```text
$ python3 step3.py all
140 wishes, from the drawer: 0, letters to the origin: 140
```

The same drawer, the same wishes. Without the notebook it's never right. With it, 54 = 3 pieces × 18 months.

<a id="by-34"></a>
## `BY-34` Private Pages, a Shield & a Fire
<!-- Build Your Own |  | Who may share a copy, what a shield saves, and in which order to purge -->
Step 4 asks whom an answer is for. `careless` breaks it: that's an edge that stores whatever has no rule, like the one in [Railway's case](#rc-29).

```python
# Step 4: whom is this page for? What isn't clearly for everybody never goes into the drawer.
# Run: python3 step4.py, or python3 step4.py careless
import re
import sys
import step1
import step3
from step1 import Copy, ask


class Origin(step1.Origin):
    page_headers = {}                         # what the programmer forgot: no Cache-Control

    def answer(self, path, cookie):
        copy = super().answer(path, cookie)
        if path == "/my-orders":
            who = re.fullmatch(r"name=(\w{1,20})", cookie, re.A)
            copy = Copy(200, dict(self.page_headers), b"Orders of %s\n" % (who[1] if who else "nobody").encode())
        return copy


class Edge(step3.Edge):
    careless = False                          # True: whatever has no rule is kept for 60 seconds

    def for_all(self, copy):
        rule = copy.headers.get("Cache-Control", "").lower()
        if self.careless and not rule:
            copy.life = 60
        if "Set-Cookie" in copy.headers or "Vary" in copy.headers or re.search("private|no-store|no-cache", rule):
            return False
        return copy.life > 0


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["careless"], ["careless", "private"]):
        sys.exit("say nothing, or: careless, or: careless private")
    Edge.careless = "careless" in sys.argv
    if "private" in sys.argv:
        Origin.page_headers = {"Cache-Control": "private"}
    shop = Edge("GRU1", Origin().port)
    shop.second_time = False
    for name in ("Joaquim", "Nina"):
        copy = ask(shop.port, "/my-orders", f"name={name}")
        print(f"{name:8} gets: {copy.body.decode().strip():18} ({copy.headers['Cache-Status']})")
```

```text
$ python3 step4.py
Joaquim  gets: Orders of Joaquim  (GRU1; fwd=uri-miss)
Nina     gets: Orders of Nina     (GRU1; fwd=uri-miss)
```

Run it with `careless`, and Nina reads Joaquim's orders. With `careless private` the origin sends the missing header, and even the careless edge does the right thing. Both outputs stand in the case above.

Step 5 puts a shield in front of the origin. It's the same class with a larger drawer: a shield is an edge that only edges visit.

```python
# Step 5: a depot between the shops and the origin, a shop that burns down, and a new version.
# Run: python3 step5.py fire, or python3 step5.py purge
import sys
from step1 import NOW, ask
from step4 import Edge, Origin


def world(depot):
    """Vienna, perhaps a depot two streets from it, and two shops in South America."""
    vienna = Origin()
    inside = vienna.port
    store = None
    if depot:
        store = Edge("shield", vienna.port)
        store.places, store.second_time, inside = 1000, False, store.port
    return vienna, store, Edge("GRU1", inside), Edge("EZE1", inside)


def fire():
    for depot in (False, True):
        vienna, store, sao_paulo, buenos_aires = world(depot)
        sao_paulo.places, sao_paulo.second_time = 1000, False
        buenos_aires.places, buenos_aires.second_time = 1000, False
        for shop in (sao_paulo, buenos_aires):         # GRU1 burns down, its visitors go to EZE1
            before = vienna.letters
            for i in range(50):
                ask(shop.port, f"/photo-{i}.jpg")
            print(f"{'with' if depot else 'without':7} a shield: 50 photos through {shop.name}, letters to the origin: {vienna.letters - before}")


def purge():
    for order in ("edge, shield", "shield, edge"):
        vienna, store, shop, _ = world(True)
        shop.second_time = False
        NOW[0] = 0
        ask(shop.port, "/price")
        vienna.version = 2
        NOW[0] = 10
        for name in order.split(", "):
            (shop if name == "edge" else store).drawer.clear()
            ask(shop.port, "/price")                   # somebody asks between the two steps, and after them
        seen = []
        for NOW[0] in (11, 59, 60):
            seen.append(ask(shop.port, "/price").body.decode().split()[-1])
        print(f"purged {order}: version at second 11, 59, 60: {' '.join(seen)}")
        assert seen == (["1", "1", "2"] if order == "edge, shield" else ["2", "2", "2"])


if __name__ == "__main__":
    if sys.argv[1:] not in (["fire"], ["purge"]):
        sys.exit("say: fire, or: purge")
    {"fire": fire, "purge": purge}[sys.argv[1]]()
```

```text
$ python3 step5.py fire
without a shield: 50 photos through GRU1, letters to the origin: 50
without a shield: 50 photos through EZE1, letters to the origin: 50
with    a shield: 50 photos through GRU1, letters to the origin: 50
with    a shield: 50 photos through EZE1, letters to the origin: 0
```

When GRU1 burns down, its visitors go to EZE1, and that drawer is empty. Without a shield all 50 photos are fetched from the origin again, with one none. The first visitors of all cost the origin 50 letters in both cases: a shield doesn't help against new things.

The output of `python3 step5.py purge` stands in [Purge Races](#pu-23).

<a id="by-35"></a>
## `BY-35` Exercises
<!-- Build Your Own |  | Five tasks from a sum to a race, with answers that run -->
1. *Easy.* An origin gets 3 % of 40,000 requests a second. A release lowers the hit ratio to 91 % for ten minutes. How many more requests does it get in this time?
2. *Medium.* The origin is down. Change the edge so that it hands out a copy that's too old instead of an error. For which addresses doesn't that help?
3. *Hard.* Build an edge that doesn't fall for the letter that left before the purge.
4. *Medium.* A stranger asks for `/photo-42.jpg?x=1`, `?x=2` and so on, a thousand of them. Write a cache key that isn't impressed, but keeps `width=400`, `800` and `1600` apart.
5. *Thinking.* Your team wants to put `/api/prices` behind the CDN with `max-age=5`. It's asked for 300 times a second, by visitors in 100 cities, and a tenth of the visitors have prices of their own. What do you check, and what does it bring?

The programs of answers 2 to 4 stand in one file, `answers.py`, in the same folder as the steps. Its last five lines, which start them, are at the end of answer 4.

<details><summary>Answer 1</summary>

Before: 3 % of 40,000 = 1,200 a second. During: 9 % = 3,600 a second, three times as many. So 2,400 more a second, and in 600 seconds 1,440,000 more requests. The hit ratio fell by six points, and the origin has three times the work.
</details>

<details><summary>Answer 2</summary>

```python
# The answers to the exercises that need a program. Run: python3 answers.py 2 (or 3, 4)
import sys
import threading
import step1
from step1 import Copy, ask
from step4 import Edge, Origin
from step5 import world


def two():
    """The origin is off. An expired copy is better than an error."""
    class Patient(Edge):
        second_time, spare = False, None

        def fill(self, path, cookie):
            old = self.drawer.get(path)                # before the letter goes out
            copy = super().fill(path, cookie)
            if copy.status >= 500 and old and self.for_all(old):
                return old
            return copy

    vienna = Origin()
    shop = Patient("GRU1", vienna.port)
    ask(shop.port, "/photo-42.jpg")
    shop.inside = 9                                    # nobody listens there
    step1.NOW[0] = 500
    for path in ("/photo-42.jpg", "/photo-43.jpg"):
        copy = ask(shop.port, path)
        print(path, copy.status, copy.headers["Cache-Status"], "age", step1.NOW[0] - copy.born)
```

```text
$ python3 answers.py 2
/photo-42.jpg 200 GRU1; fwd=stale age 500
/photo-43.jpg 502 GRU1; fwd=uri-miss age 0
```

The second address was never asked for before, so there's no old copy: an edge can't invent. Private pages have none either, by design. A real edge also needs a limit for how old is too old. `Cache-Control: stale-if-error=86400` says a day.
</details>

<details><summary>Answer 3</summary>

```python
def three():
    """A letter that left before the purge comes back after it."""
    class Careful(Edge):
        second_time, purges, check, mine = False, 0, True, threading.local()

        def purge(self):
            with self.lock:
                self.purges += 1
                self.drawer.clear()

        def fill(self, path, cookie):
            self.mine.before = self.purges             # each visitor has a thread of their own
            return super().fill(path, cookie)

        def keep(self, path, copy):
            with self.lock:
                if self.mine.before == self.purges or not self.check:
                    super().keep(path, copy)           # else: good for this visitor, not for the next

    for check in (False, True):
        gone, back = threading.Event(), threading.Event()

        class Slow(Origin):
            def answer(self, path, cookie):
                copy = super().answer(path, cookie)
                gone.set()
                back.wait(15)
                return copy

        vienna = Slow()
        shop = Careful("GRU1", vienna.port)
        shop.check = check
        visitor = threading.Thread(target=ask, args=(shop.port, "/price"))
        visitor.start()
        gone.wait(15)                                  # version 1 is on its way
        vienna.version = 2
        shop.purge()
        back.set()
        visitor.join()
        print(f"with the check: {check!s:5}  the next visitor sees:", ask(shop.port, "/price").body.decode().strip())
```

```text
$ python3 answers.py 3
with the check: False  the next visitor sees: /price, version 1
with the check: True   the next visitor sees: /price, version 2
```

The edge counts its purges. A request notes the number when it leaves, and its answer is stored only if the number is still the same. The visitor who had asked still gets version 1, and so does everybody who waits for the same letter. But the next one doesn't.
</details>

<details><summary>Answer 4</summary>

```python
def four():
    """A stranger adds ?x=1, ?x=2 ... to get past the drawer. Only known parameters stay in the key."""
    from urllib.parse import parse_qsl, urlencode
    KNOWN = {"width": {"400", "800", "1600"}}

    def key(address):
        path, _, query = address.partition("?")
        pairs = [(k, v) for k, v in parse_qsl(query) if v in KNOWN.get(k, ())]
        return path + ("?" + urlencode(sorted(dict(pairs).items())) if pairs else "")

    asked = [f"/photo-42.jpg?x={i}" for i in range(1000)] + [f"/photo-42.jpg?width={i}" for i in range(1000)] + ["/photo-42.jpg?width=800&x=7"]
    print(len(set(asked)), "addresses,", len({key(a) for a in asked}), "keys:", *sorted({key(a) for a in asked}))
    assert key("/photo-42.jpg?width=800&width=400") == "/photo-42.jpg?width=400"

```

```text
$ python3 answers.py 4
2001 addresses, 3 keys: /photo-42.jpg /photo-42.jpg?width=400 /photo-42.jpg?width=800
```

The key keeps only what the origin knows, name *and* value. If it kept every `width`, the stranger would count that one up instead. The origin must be asked with the key too, not with the stranger's address. Otherwise the copy depends on something that isn't in its title.

The last lines of `answers.py`:

```python
if __name__ == "__main__":
    choice = {"2": two, "3": three, "4": four}
    if len(sys.argv) != 2 or sys.argv[1] not in choice:
        sys.exit("say 2, 3 or 4")
    choice[sys.argv[1]]()
```
</details>

<details><summary>Answer 5</summary>

First the tenth with their own prices. The address is the same for all, so one of them would fill the drawer for everybody. `private` on their answers isn't enough: it keeps them out of the drawer, but if the general price lies there, they get that one. They need an address of their own, or an edge that skips the cache for everybody who shows a login.

Then the sum: 270 requests a second in 100 cities are 2.7 per city. In 5 seconds one miss is followed by about 2.7 × 5 = 13.5 hits, a ratio of 13.5 / 14.5 = 93 %. The origin gets 270 × 0.07 = 19 a second instead of 270, plus the 30 personal ones. With a shield, nearly all of the 19 fall away: one request in about 5 seconds is left.

And the question for the business: may a price be 5 seconds old, and up to 10 if the shield loses the `Age`? If the checkout reads the price again from the database, yes.
</details>

All programs of the page: `walk.py` counts the round trips, `walk.py steps` prints the slow motion, `drawer.py` plays the popularity, `bill.py load`, `bill.py price` and `bill.py disk` add up the rest.

# Reference
Short answers for the day on which you need one of them again.

<a id="rf-36"></a>
## `RF-36` What People Get Wrong
<!-- Reference | To look up | Eleven sentences about CDNs that aren't true -->
| People say | What's true |
|---|---|
| "A CDN makes the server faster" | it makes the way shorter. A slow answer that isn't cached stays slow |
| "Everything is faster through the edge" | the first visitor over a cold connection waits 15 ms longer than without a CDN. And an answer that isn't cached takes 205 instead of 200 ms on a connection that's already open |
| "A revalidation is nearly a hit" | for the origin's line, yes. The visitor waits as long as for a miss |
| "93 instead of 95 % hardly matters" | the origin gets 40 % more |
| "The hit ratio is 89 %" | of what? By bytes the same hour may have 73 % |
| "The nearest city serves me" | often, not always. In a study of 2015, 20 % of the requests could have been 25 ms faster elsewhere |
| "Our pages aren't cached, we never switched that on" | an answer without `Cache-Control` leaves it to a setting that somebody else can change |
| "We purged it, so it's gone" | a request that was on its way, or a shield that was purged last, brings it back |
| "Our origin is hidden behind the CDN" | its name is. Its address still answers whoever knows it |
| "If the CDN fails, we switch it off" | then the origin gets 20 times its usual load, and 100 times if a shield stood in front of it |
| "A CDN saves egress costs" | it depends on the list. In South America CloudFront's is 40 % above the server's in Frankfurt, bunny.net's 37 % below |

<a id="rf-37"></a>
## `RF-37` Formulas & Glossary
<!-- Reference |  | The sums of the page with one example each, and the words of Level 3 -->
| Sum | Formula | Example |
|---|---|---|
| Origin's load | peak × (1 − ratio) | 1,000 × 0.05 = 50 Mbit/s |
| Growth when the ratio falls | (1 − new) / (1 − old) | 7 / 5 = 1.4 |
| Behind a shield | peak × (1 − edge) × (1 − shield) | 1,000 × 0.05 × 0.2 = 10 Mbit/s |
| Refused in an outage | 1 − line / peak | 1 − 200 / 1,000 = 80 % |
| First byte, new connection | 3 round trips | 600 ms, or 15 at the edge |
| Slices | last byte / size − first byte / size + 1, each rounded down | 2 − 1 + 1 = 2 |
| Writes per day | rate / 8 × missed share × 86,400 s | 216 TB |

| Word | Meaning |
|---|---|
| Admission | the decision whether a file gets into the cache at all |
| Anycast | one address, announced from many places |
| Client subnet | the part of the visitor's address that a resolver passes on |
| Collapsing | many equal requests travel as one |
| Fill | the request with which an edge fetches what's missing |
| Shield | the cache in front of the origin that all edges ask |
| Slice | a piece of fixed size of a large file, with its own key |

<a id="rf-38"></a>
## `RF-38` Sources
<!-- Reference |  | Where every number comes from -->
All opened in December 2026.

| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Contavalli and others, RFC 7871, "Client Subnet in DNS Queries", May 2016 [link](https://www.rfc-editor.org/rfc/rfc7871.txt) | `read` |
| <a id="r2"></a>2 | Calder and others, "Analyzing the Performance of an Anycast CDN", IMC 2015 [link](https://conferences2.sigcomm.org/imc/2015/papers/p531.pdf) | `read` |
| <a id="r3"></a>3 | Chen, Sitaraman, Torres, "End-User Mapping: Next Generation Request Routing for Content Delivery", SIGCOMM 2015 [link](https://conferences.sigcomm.org/sigcomm/2015/pdf/papers/p167.pdf) | `read` |
| <a id="r4"></a>4 | Cloudflare, "Tiered Cache" [link](https://developers.cloudflare.com/cache/how-to/tiered-cache/) | `read` |
| <a id="r5"></a>5 | AWS, "Use Amazon CloudFront Origin Shield" [link](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/origin-shield.html) | `read` |
| <a id="r6"></a>6 | Fastly, "Shielding" [link](https://docs.fastly.com/en/guides/shielding) | `read` |
| <a id="r7"></a>7 | Nygren, Sitaraman, Sun, "The Akamai Network: A Platform for High-Performance Internet Applications", 2010 [link](https://groups.cs.umass.edu/ramesh/wp-content/uploads/sites/3/2019/12/The-akamai-network-a-platform-for-high-performance-internet-applications.pdf) | `read` |
| <a id="r8"></a>8 | Cloudflare, "Default cache behavior" [link](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/) | `read` |
| <a id="r9"></a>9 | AWS, "Use signed URLs" [link](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-signed-urls.html) | `read` |
| <a id="r10"></a>10 | AWS, CloudFront prices [link](https://aws.amazon.com/cloudfront/pricing/pay-as-you-go/) | `read` |
| <a id="r11"></a>11 | Google, Cloud CDN prices [link](https://cloud.google.com/cdn/pricing) | `read` |
| <a id="r12"></a>12 | bunny.net, prices [link](https://bunny.net/pricing/) | `read` |
| <a id="r13"></a>13 | NGINX, `ngx_http_proxy_module` [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r14"></a>14 | Nottingham, RFC 9211, "The Cache-Status HTTP Response Header Field", June 2022 [link](https://www.rfc-editor.org/rfc/rfc9211.txt) | `read` |
| <a id="r15"></a>15 | Netlify, answer of the homepage, December 31, 2026 [link](https://www.netlify.com/) | `read` |
| <a id="r16"></a>16 | Fastly, answer of the homepage, December 31, 2026 [link](https://www.fastly.com/) | `read` |
| <a id="r17"></a>17 | Fastly, "X-Cache" [link](https://www.fastly.com/documentation/reference/http/http-headers/X-Cache/) | `read` |
| <a id="r18"></a>18 | Maggs, Sitaraman, "Algorithmic Nuggets in Content Delivery", 2015 [link](https://people.cs.umass.edu/~ramesh/Site/HOME_files/CCRpaper_1.pdf) | `read` |
| <a id="r19"></a>19 | Cloudflare, "Why We Started Putting Unpopular Assets in Memory", 2020 [link](https://blog.cloudflare.com/why-we-started-putting-unpopular-assets-in-memory/) | `read` |
| <a id="r20"></a>20 | Apache Traffic Server 9.2, "Cache Architecture" [link](https://docs.trafficserver.apache.org/en/9.2.x/developer-guide/cache-architecture/architecture.en.html) | `read` |
| <a id="r21"></a>21 | NGINX, `ngx_http_slice_module` [link](https://nginx.org/en/docs/http/ngx_http_slice_module.html) | `read` |
| <a id="r22"></a>22 | NGINX 1.29.4, `ngx_http_slice_filter_module.c` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.29.4/src/http/modules/ngx_http_slice_filter_module.c) | `read` |
| <a id="r23"></a>23 | AWS, "How CloudFront processes partial requests for an object" [link](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/RangeGETs.html) | `read` |
| <a id="r24"></a>24 | Cloudflare, "Protect your origin server" [link](https://developers.cloudflare.com/fundamentals/security/protect-your-origin-server/) | `read` |
| <a id="r25"></a>25 | AWS, "Locations and IP address ranges of CloudFront edge servers" [link](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/LocationsOfEdgeServers.html) | `read` |
| <a id="r26"></a>26 | Cloudflare, "Authenticated Origin Pulls" [link](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/) | `read` |
| <a id="r27"></a>27 | Cloudflare, "Cloudflare outage on November 18, 2025" [link](https://blog.cloudflare.com/18-november-2025-outage/) | `read` |
| <a id="r28"></a>28 | Fastly, "Summary of June 8 outage", June 8, 2021 [link](https://www.fastly.com/blog/summary-of-june-8-outage) | `read` |
| <a id="r29"></a>29 | Railway, "Incident Report: March 30th, 2026" [link](https://blog.railway.com/p/incident-report-march-30-2026-accidental-cdn-caching) | `read` |
| <a id="r30"></a>30 | Cloudflare, "Defending the Internet: how Cloudflare blocked a monumental 7.3 Tbps DDoS attack", June 2025 [link](https://blog.cloudflare.com/defending-the-internet-how-cloudflare-blocked-a-monumental-7-3-tbps-ddos/) | `read` |
| <a id="r31"></a>31 | Cloudflare, "2025 Q4 DDoS threat report", February 5, 2026 [link](https://blog.cloudflare.com/ddos-threat-report-2025-q4/) | `read` |
| <a id="r32"></a>32 | Netflix, "Open Connect Overview" [link](https://openconnect.netflix.com/Open-Connect-Overview.pdf) | `read` |
| <a id="r33"></a>33 | Netflix, "Fill patterns" [link](https://openconnect.zendesk.com/hc/en-us/articles/360035618071) | `read` |
| <a id="r34"></a>34 | Netflix, "Open Connect Appliances" [link](https://openconnect.netflix.com/en/appliances/) | `read` |
| <a id="r35"></a>35 | Kioxia, "CD8-R Series", 2.5-inch data center SSD, December 2026 [link](https://americas.kioxia.com/en-us/business/ssd/data-center-ssd/cd8-r.html) | `read` |
| <a id="r36"></a>36 | Let's Encrypt, "Chains of Trust", December 2026 [link](https://letsencrypt.org/certificates/) | `read` |
| <a id="r37"></a>37 | Let's Encrypt, "Challenge Types", December 2026 [link](https://letsencrypt.org/docs/challenge-types/) | `read` |
