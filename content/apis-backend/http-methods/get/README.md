<!-- ENG-14.17 | deep | M -->
# GET (Retrieve data, safe, idempotent)
`ENG-14.17` [Backend & APIs](../../README.md) › API Contracts › HTTP Methods · about 59 minutes

GET is the request that every link, every address bar and most programs send: "show me this". It comes with a promise, that asking changes nothing. Because of the promise strangers' programs open your pages without asking you: search robots, mail filters, previews in a chat. After this page you can decide what may be a GET and what needs a button, say who will open a link before a person does, read the bytes of a request, and build a small auction house in which a robot first buys everything and then nothing.

**Needs**: [REST](../../request-response-styles/rest/README.md). **Leads to**: [HTTP Caching (ETag, Cache-Control)](../../http-messages/http-caching/README.md), [HEAD (Like GET, but no response body)](../head/README.md), [QUERY (Read data with a request body, safe, idempotent; RFC 10008, June 2026)](../query/README.md), [Pagination](../../contract-design/pagination/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Viewing Day at the Auction House</a></td><td>Why an auction house lets everybody walk in and look</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Card That Buys</a></td><td>How a man who only reads prices buys 212 pieces, and a clerk bids</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Card and Desk</a></td><td>How the house repairs its rule without keeping anybody out</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Auction House to Website</a></td><td>Which part of a website is the vase, the card, the book and the man with the list</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- The Promise -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Promise</h3>
    <h8>What the word safe allows others to do</h8></td>
    <td nowrap><code>SF-05</code></td><td><a href="#sf-05">Safety & Side Effects</a></td><td>Why a line in the log is fine and a purchase isn't</td></tr>
    <tr><td nowrap><code>SF-06</code></td><td><a href="#sf-06">Safe, Idempotent & Cacheable</a></td><td>Which method makes which promise, and what each promise permits</td></tr>
    <tr><td nowrap><code>SF-07</code></td><td><a href="#sf-07">Prefetching & Link Scanners</a></td><td>Who opens a link before the person clicks</td></tr>
    <tr><td nowrap><code>SF-08</code></td><td><a href="#sf-08">Link or Button</a></td><td>How to build the desk in HTML</td></tr>
    <!-- What to Ask, What to Answer -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>What to Ask, What to Answer</h3>
    <h8>Addresses and answers</h8></td>
    <td nowrap><code>UR-09</code></td><td><a href="#ur-09">Path, Query & Secrets</a></td><td>What an address may carry, and where it's kept afterwards</td></tr>
    <tr><td nowrap><code>UR-10</code></td><td><a href="#ur-10">404, 410 & Empty Lists</a></td><td>How to say "not here", "not any more" and "none"</td></tr>
    <tr><td nowrap><code>UR-11</code></td><td><a href="#ur-11">Sparse Fields & Expansion</a></td><td>How a client asks for less, or for more, in one go</td></tr>
    <tr><td nowrap><code>UR-12</code></td><td><a href="#ur-12">Copies & Shared Answers</a></td><td>How most looks never reach the server, and what spoils it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- One Link, Four Openings -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>One Link, Four Openings</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>SM-13</code></td><td><a href="#sm-13">Mail Link in Slow Motion</a></td><td>Who decides about Ida's bid in the 90 seconds after the mail</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>What really travels</h8></td>
    <td nowrap><code>WR-14</code></td><td><a href="#wr-14">Request Line, Byte by Byte</a></td><td>What the 66 bytes of a look consist of, and what a second look saves</td></tr>
    <!-- Asked Twice -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Asked Twice</h3>
    <h8>Repeats and delays</h8></td>
    <td nowrap><code>RP-15</code></td><td><a href="#rp-15">Automatic Retries</a></td><td>Which programs repeat a GET without telling you, and how one slow page becomes six</td></tr>
    <tr><td nowrap><code>RP-16</code></td><td><a href="#rp-16">Read-After-Write Lag</a></td><td>Why a look right after a slip at the desk can say "no such bid"</td></tr>
    <!-- Looks That Write -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Looks That Write</h3>
    <h8>The allowed side effect</h8></td>
    <td nowrap><code>ST-17</code></td><td><a href="#st-17">Counting Views</a></td><td>What it costs if every look also counts itself</td></tr>
    <!-- Limits of an Address -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits of an Address</h3>
    <h8>Where a question stops fitting</h8></td>
    <td nowrap><code>LM-18</code></td><td><a href="#lm-18">URL Length Limits</a></td><td>Which box refuses a long address first, and with which status</td></tr>
    <tr><td nowrap><code>LM-19</code></td><td><a href="#lm-19">GET with a Body</a></td><td>Why a question on extra paper gets lost or is read as a second question</td></tr>
    <tr><td nowrap><code>LM-20</code></td><td><a href="#lm-20">Scraping & Enumeration</a></td><td>What numbers that count upward tell a competitor</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What broke, and why</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">Google Web Accelerator, May 2005</a></td><td>How a program that only looked emptied people's pages</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">One-Click Unsubscribe, RFC 8058</a></td><td>Why the mail industry gave a click its own POST</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Dropbox Shared Links, May 2014</a></td><td>How a secret address told itself to the next website</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>An auction house in six steps</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">House & Porter's Book</a></td><td>A server that shows 212 lots and writes down who came</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Crawler That Buys Everything</a></td><td>How a program of eight lines comes to own 212 lots</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Mail Link With Two Faces</a></td><td>The slow motion from Level 3, on your own computer</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Retry & ETag</a></td><td>Which request may be repeated blindly, seen from both sides</td></tr>
    <tr><td nowrap><code>BY-28</code></td><td><a href="#by-28">Break It: Look That Writes</a></td><td>What happens to a counting look on a copy that's for reading only</td></tr>
    <tr><td nowrap><code>BY-29</code></td><td><a href="#by-29">Exercises</a></td><td>Four changes, from one line to a test for your own site</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-30</code></td><td><a href="#rf-30">Common Mistakes</a></td><td>Which beliefs about GET are wrong, and why</td></tr>
    <tr><td nowrap><code>RF-31</code></td><td><a href="#rf-31">Formulas</a></td><td>The sums of this page in one table</td></tr>
    <tr><td nowrap><code>RF-32</code></td><td><a href="#rf-32">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td nowrap><code>RF-33</code></td><td><a href="#rf-33">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An auction house, a few days before the auction. No computer needed.

<a id="id-01"></a>
## `ID-01` Viewing Day at the Auction House
<!-- The Idea | A scene | Why an auction house lets everybody walk in and look -->
Before an auction come the viewing days. The doors are open, and 212 pieces stand on tables and hang on walls. Each piece, a *lot*, has a number. Lot 212 is a blue vase.

![A colored print of a high room with paintings hung close together on green walls. A crowd in the clothes of around 1800 looks at them and talks, and an auctioneer stands at a raised desk](./figures/auction-room.jpg)
*Figure 1: An auction at Christie's in London, on a print from 1808. The scene of this page plays a few days earlier, when people only come to look. Photo: Rudolph Ackermann / Thomas Rowlandson / Augustus Charles Pugin / John Bluck, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Christie%27s_Auction_Rooms_MET_DP874010.jpg). Scaled down.*

Ida walks in at five past ten and looks at the vase. After lunch she comes back and looks again. The vase is still there, still blue, still for sale. She could look a hundred times. **Looking changes nothing**, and so nobody has to ask for permission, and nobody has to count.

![A viewing room. Ida stands beside a table with a blue vase, lot 212. Otis the porter stands behind a desk with a book in which her two visits are written. In the window hangs a photo of the vase](./figures/viewing.svg)
*Figure 2: Two visits, and the vase is as it was. What changed is Otis's book, and Ida never asked for that.*

Two more things in this room will matter later:

- **Otis, the porter, keeps a book.** He writes down who looked at what. Strictly speaking, something did change. But that's the house's own business: Ida didn't ask for it, and she owes nothing for it.
- **A photo of the vase hangs in the window.** Because looking changes nothing, a photo is good enough for most people. They see it from the street and never come in, and the room stays quiet. The photo has one weakness: if the vase is moved or sold, the photo still shows it for a while.

<a id="id-02"></a>
## `ID-02` Card That Buys
<!-- The Idea |  | How a man who only reads prices buys 212 pieces, and a clerk bids -->
Beside each piece lies a folded card with the price inside. A new manager, Mr. Crane, wants to save paperwork. He makes a rule: **whoever opens the card has bought the piece.** For a week it works, because the visitors who open a card are the ones who want to buy.

![Four pictures. Mr. Crane makes the rule that opening a card means buying. Mr. Lind, who lists prices, opens card 1 at nine. At twelve he has opened all 212 cards and owns 212 pieces. At five past twelve Ida finds her vase sold](./figures/noon.svg)
*Figure 3: Nobody did anything wrong at the tables. The rule had given a harmless movement of the hand a second meaning.*

Then comes Mr. Lind. His job is to list prices, in this house and in twenty others. In every house he does the same: he goes from table to table and opens each card. At nine o'clock he opens card 1. At twelve he opens card 212. That's one card about every 51 seconds, and with each one he has bought something.

He didn't break a rule that he knew. In all other houses a card is for reading. Mr. Crane had thought of buyers only, and not of **everybody else who opens cards**: the man with the price list, a child, somebody who dusts the tables.

Could a sign help, "Are you sure?" Not with Mr. Lind. He has 212 cards to open and reads no signs.

Mr. Crane has a second idea of the same kind. He writes letters: "Whoever opens this letter bids 480 for lot 212." Ida's letter goes to her office. There a clerk in the mail room opens every letter first, to see that nothing dangerous is inside.

![Two pictures. At nine a clerk in the mail room opens the letter to Ida, and the bid counts. At twenty to ten Ida holds the letter and asks herself whether she wants that, but the bid counts already](./figures/letter.svg)
*Figure 4: The clerk did what clerks do. The letter made a decision out of it.*

Ida can still think it over as long as she likes. The bid counts since nine o'clock, and it was the clerk who made it. Remember the clerk: in Level 3 it's a program, and it needs two seconds.

<a id="id-03"></a>
## `ID-03` Card and Desk
<!-- The Idea |  | How the house repairs its rule without keeping anybody out -->
The house doesn't lock Mr. Lind out. Next week somebody else would come who opens cards. It changes what a card and a letter mean.

![Two pictures. Mr. Lind opens card 212, which says price 620 and to buy go to the desk, and he owns nothing. At the desk Ida signs a slip: 480 for lot 212](./figures/desk.svg)
*Figure 5: Looking and deciding are now two different movements. Mr. Lind only ever makes the first one.*

1. **The card only tells.** It says: price 620, to buy or to leave a bid, please go to the desk. Everybody may open it, as often as they like.
2. **Deciding happens at the desk**, with a slip and a signature. Ida doesn't want to pay 620. She writes: 480 for lot 212.

3. **The letter only invites.** It says: if you want to bid 480, sign the slip and hand it in. The clerk may open it.

Nobody signs a slip by walking around, or by opening letters. That's the whole repair. Mr. Lind may stay, and the house doesn't need to know who he is.

<a id="id-04"></a>
## `ID-04` From Auction House to Website
<!-- The Idea |  | Which part of a website is the vase, the card, the book and the man with the list -->
Now the auction house opens a website. Lot 212 gets a page, and the page has an address. When Ida clicks on a link, her browser sends a short message to the computer of the house: *show me what's at this address*. The name of this message is **GET**.

![The house as a website. A link in Ida's browser sends GET to a copy nearby, which asks the web server, which reads the lots. A button sends POST to the desk. Programs that look send GET to the server as well. The server writes a line in its access log](./figures/website.svg)
*Figure 6: The same room with other names. In the orange box stand Mr. Lind and the clerk, and on the internet there are many of them. No arrow leads from them to the desk.*

| Word | In the auction house | In plain words |
|---|---|---|
| **Address** (URL) | the lot number | says which page is meant |
| **Server** | the house | the computer that has the pages and answers |
| **Link** | the card | words to click on. The browser then sends a GET |
| **GET** | looking | "show me what's at this address" |
| **Safe, idempotent** | looking changes nothing, and looking twice is like looking once | who sends a GET asks for no change, and may send it again |
| **Button, POST** | the slip at the desk | "here's something, please act on it" |
| **Access log** | Otis's book | a list of all requests that the server writes for itself |
| **Cache** | the photo in the window | a copy that answers instead of the original |
| **Robot** | Mr. Lind, the clerk | a program that opens addresses by itself |

Mr. Crane is whoever builds the website and decides what a link does.

**Where the picture stops being true**

- Mr. Lind has a face, and Otis could ask him what he's doing. A program sends the same message as a person, and can't be told apart with certainty.
- Mr. Lind needs three hours for 212 cards. A program needs seconds.
- In the room only the people in it can look. A page can be opened from anywhere, also through a link that somebody passed on.

**Where you've met it**

- You typed an address or clicked on a link. That was a GET, today probably hundreds of times, because each picture on a page is one more.
- You sent a link to a friend, and the chat showed a small picture of the page before your friend had touched it. A program had already looked.
- You clicked "unsubscribe" in a mail, and a page asked you to press one more button. That's the desk. Now you know why it's there.

**In one breath**: GET means "show me", and whoever sends it asks for no change. That's why anybody may open a link at any time, also programs that you've never heard of. So a link may show, and only a button may act.

Which messages are safe, who opens links by itself, and how do you build the desk? That's Level 2.

# Level 2: How it works
The website of the house is a success. On the evening before the auction, 1,200 people a second look at the blue vase instead of one after lunch. The people behind it need a few exact words:

- A **request** is the message to the server, a **response** is its answer. The rules for both are called HTTP, and the program that asks is the **client**.
- The **method** is the first word of a request: GET, POST and a few others. It says what kind of wish it is.
- The **URL** is the address, such as `https://auction.example/lots/212?photo=large`. `/lots/212` is the **path**, `photo=large` behind the question mark is the **query**.
- The **status** is a number at the start of the response. 200 means "here it is", 404 "nothing here", 303 "done, now look over there".
- **Headers** are lines with details, in both directions. The **content**, also called body, is what follows them, for example the page.
- The **database** is the program that keeps the lots, the bids and the people, and answers the server's questions about them.
- The house runs six copies of its server program, called **instances**. In front of them stands NGINX, a program that takes each request and hands it to one of the six. A program that passes requests on like this is a **proxy**.
- A **byte** is the space for one plain letter. A page of text has a few thousand.

This is the way of two looks at the vase:

```mermaid
sequenceDiagram
  autonumber
  participant I as Ida's browser
  participant C as Copy nearby
  participant S as Web server
  participant D as Database
  I->>C: GET /lots/212
  C->>S: GET /lots/212 (no copy yet)
  S->>D: read lot 212
  D-->>S: blue vase, 620
  Note over S: writes one line<br/>in the access log
  S-->>C: 200 and the page
  C-->>I: 200 and the page
  I->>C: GET /lots/212, again
  C-->>I: 200, from the copy
```
*Figure 7: The second look never reaches the house. The copy may answer because a look asks for no change.*

1. The browser turns the click into a request with the method GET.
2. A cache nearby has no copy yet and asks the server (messages 1 and 2).
3. The server reads the lot, notes the request in its log and answers with 200 and the page (3 to 6).
4. On the second look the cache answers (7 and 8). Whether it may do so, and for how long, stands in the response.

## Reference auction house
| Parameter | Value | Origin |
|---|---|---|
| Lots | 212, numbers 1 to 212 | set |
| Lot 212 | blue vase, price 620, Ida's bid 480 | set |
| Looks at lot 212 in the peak | 1,200/s | set |
| Way to the client and back | 80 ms | set |
| Web servers | 6 instances behind NGINX 1.30, which waits at most 10 s for each | set |
| Slowest page | "all prices of the year", 25 s of work for the database | set |
| Copy of the database for reading | 5 ms behind, 200 ms in the worst minute of a day | set |
| Mail with a link | "Confirm your bid of 480 for lot 212", the link works once | set |
| List of 100 lots as data | 14,510 bytes | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="sf-05"></a>
## `SF-05` Safety & Side Effects
<!-- The Promise | What the word safe allows others to do | Why a line in the log is fine and a purchase isn't -->
Otis writes in his book, and still looking is harmless. "Safe" doesn't mean that nothing happens on the server. The rules of HTTP stand in a public document, RFC 9110. This *standard* calls a method safe if "the client does not request, and does not expect, any state change on the origin server" [[1]](#r1). The origin server is the house itself, not a copy on the way. It's a sentence about who is responsible. If a GET changes something, the one who built the server did it, not the one who sent the request.

| What a GET does on the server | Allowed? | Why |
|---|---|---|
| Writes a line in the access log | yes | nobody asked for it, and nobody is harmed. Even a full disk is the server's problem |
| Fills a cache, counts a view | yes | a side effect that the client didn't request. What it costs is in [Counting Views](#st-17) |
| Charges an advertiser for a click on an ad | yes | the standard's own example. The one who clicked can't be held responsible |
| Marks a message as read | risky | a program that loads ahead marks it as well, and the person never saw it |
| Buys the lot | **no** | if the address itself names an action, the owner "MUST disable or disallow" it for a safe method |
| Uses up a link that works once | **no** | the second GET gets another answer, and the first one was a robot |

**A test for your own site**: copy the data to a test system in which mails and payments are switched off. Send every GET address once from a script, and compare the data before and after. If anything but logs, counters and caches changed, or a mail wanted to leave, that address has the wrong method. **Never do this on the live site**: the script does there what Mr. Lind did. The program for it is an [exercise](#by-29).

Sources: [[1]](#r1)

<a id="sf-06"></a>
## `SF-06` Safe, Idempotent & Cacheable
<!-- The Promise |  | Which method makes which promise, and what each promise permits -->
Looking makes three promises at once, and each one gives somebody a permission. Safe: a robot may open it. Idempotent: whoever got no answer may ask again. Cacheable: a copy may answer.

| Method | In the auction house | Safe | Idempotent | A copy may answer |
|---|---|---|---|---|
| GET | look | yes | yes | yes |
| HEAD | look only at the label | yes | yes | yes |
| QUERY | look, with a long question on paper | yes | yes | yes |
| PUT | replace the card by this one | no | yes | no |
| DELETE | take the lot out | no | yes | no |
| POST | a slip at the desk | no | no | hardly ever |

- **Idempotent isn't safe.** Taking lot 212 out twice has the effect of taking it out once. Still nobody should do it while looking around.
- **Equal answers aren't promised.** The price can be 620 now and 590 in a minute. The promise is about the effect of asking, not about the answer.
- **The name doesn't make it true.** A server can break each promise. The programs in between only read the method, and act as if it held.

QUERY is new, from June 2026 [[30]](#r30): a look whose question may be long, because it travels in the body and not in the address. What makes a POST repeatable is on the page about [Idempotency](../../correctness-patterns/idempotency/README.md).

Sources: [[1]](#r1)[[30]](#r30)

<a id="sf-07"></a>
## `SF-07` Prefetching & Link Scanners
<!-- The Promise |  | Who opens a link before the person clicks -->
Mr. Lind has many colleagues. A link is an invitation to software, and the method tells the software that the invitation is harmless. The standard gives exactly this as the reason why safe methods exist: automated retrieval and loading ahead should "work without fear of causing harm" [[1]](#r1).

| Who opens it | When | How you notice |
|---|---|---|
| Search robot | whenever it finds the link | its name in `User-Agent`, the header in which each program says what it is |
| Browser that loads ahead, on sites that ask for it | before the click | `Sec-Purpose: prefetch` in the request. For links marked with `rel="prefetch"` Chrome still sends the older `Purpose: prefetch` [[27]](#r27)[[36]](#r36) |
| Mail filter that tests links (the clerk). Microsoft says that its Safe Links scans addresses [[31]](#r31), and Supabase names it as a filter that opens them [[8]](#r8) | before the mail is delivered | the link is used up seconds after sending |
| Chat preview | when somebody posts the link | `User-Agent: Slackbot-LinkExpanding 1.0`, and it asks for the start of the page only [[9]](#r9) |

- **Don't guess who's a robot.** A list of names is always incomplete, and a filter that hunts for fraud has good reasons not to give its name.
- **Refuse politely if a page is expensive.** A server may turn down a request that carries one of the two headers for loading ahead. The browser then asks again when the person really clicks [[27]](#r27). That saves work. It's no protection, because most robots don't send the header.

Sources: [[1]](#r1)[[8]](#r8)[[9]](#r9)[[27]](#r27)[[31]](#r31)[[36]](#r36)

<a id="sf-08"></a>
## `SF-08` Link or Button
<!-- The Promise |  | How to build the desk in HTML -->
In a web page the card is a link and the desk is a form. The browser always fetches a link with GET. A form sends POST if you write it down, and only then:

```html
<a href='/lots/212'>Look at the blue vase</a>                          <!-- GET: may only show -->

<form method="post" action="/lots/212/buy"><button>Buy</button></form>   <!-- POST: may act -->
```

**The trap**: without `method="post"` a form sends a GET [[32]](#r32). A page with a button that looks right can still be a card that buys.

```mermaid
flowchart TB
  Q1{"Does opening it<br/>change something for<br/>somebody?"} -->|"no"| G["Link, GET"]
  Q1 -->|"yes"| Q2{"Does the person start<br/>on your page?"}
  Q2 -->|"yes"| P["Button, POST"]
  Q2 -->|"no, in a mail<br/>or a chat"| M["Link to a page, GET<br/>On it a button, POST"]
```
*Figure 8: The third answer is the one that's forgotten. A mail can only carry links, so the button has to wait on the page behind it.*

| Action | Wrong | Right |
|---|---|---|
| Log out | link to `/logout`. Chrome's guide to loading ahead names this very case [[7]](#r7) | button |
| Confirm a bid, an address or a login by mail | the link confirms | the link shows a page, its button confirms |
| Unsubscribe from a mail list | the link unsubscribes | the same, or [one-click by POST](#rc-22) |
| Start a slow report | `GET /reports/today` calculates | POST starts it, GET reads the result |

- **Don't press the button by script.** A page that submits its own form when it loads has given the promise away again, to every robot that runs JavaScript.
- **A button isn't a lock.** A foreign website can make a browser send a POST too, in the name of the person who's logged in. What stops that is on the page about [Cross-Site Request Forgery](../../../security/web-vulnerabilities/cross-site-request-forgery/README.md). Its defenses usually start at POST, because they trust that a GET changes nothing.

Sources: [[7]](#r7)[[32]](#r32)

<a id="ur-09"></a>
## `UR-09` Path, Query & Secrets
<!-- What to Ask, What to Answer | Addresses and answers | What an address may carry, and where it's kept afterwards -->
Otis writes down what each visitor asked for, word by word. So nobody should ask with a secret. The path names the thing, the query describes the view of it: filter, order, page. Both are part of the address, and addresses "are intended to be shared, not secured" [[1]](#r1). Encryption hides them on the way and nowhere else.

A client that sends its key in the query finds it a moment later in the log:

```text
198.51.100.7 - - [14/Mar/2026:09:26:53 +0000] "GET /lots?api_key=auct_live_9fK2 HTTP/1.1" 200 14510 "-" "Ida"
```

This is NGINX's ready-made format `combined`. It writes the whole first line of the request, and also the `Referer`, the address of the page from which the visitor came [[10]](#r10).

![An open guest book. The left page is empty, on the right page stands a heading in handwriting and below it a column of signatures](./figures/guest-book.jpg)
*Figure 9: Who came to a dinner in February 1969, in the guest book of the chancellor's bungalow in Bonn. The photo is from 2012: a list of visitors is still read long after the visit, by people whom no guest thought of. Photo: Sir James, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:2012-03-27_Bonn_Kanzlerbungalow_Gaestebuch_%282%29.JPG). Scaled down.*

| Where a secret in an address stays | Who can read it |
|---|---|
| History of the browser, also on the person's other devices | everyone at that computer |
| Access logs and their backups | operations, the company that stores the logs, whoever gets an excerpt |
| `Referer` of the next request | the site behind the next link, if the page allows it. Today's browsers send other sites only `https://auction.example/` unless told otherwise [[26]](#r26) |
| Statistics and error reports that contain the address | the makers of those tools |
| Links that were copied into chats, mails and screenshots | everyone who sees them |

- **Keys** go into the header `Authorization`. The standard for such keys names history and logs as the reason [[11]](#r11).
- **Personal data** too: a name as a search word is kept in the same five places. Use POST or [QUERY](../query/README.md) for such a search.
- **If a secret has to be in a link**, as in Ida's mail, make it work once, for one action, for a short time, and only after a POST.
- **It has already happened?** Deleting the line isn't enough, because you don't know the copies. Make the key invalid.

Sources: [[1]](#r1)[[10]](#r10)[[11]](#r11)[[26]](#r26)

<a id="ur-10"></a>
## `UR-10` 404, 410 & Empty Lists
<!-- What to Ask, What to Answer |  | How to say "not here", "not any more" and "none" -->
"There's no lot 213", "lot 40 was withdrawn" and "nothing in room 9 today" are three different answers. A client reads the status before anything else and decides whether to ask again.

| Request | Answer | What the client may conclude |
|---|---|---|
| `/lots/213`, which doesn't exist, or a bid of somebody else | 404 | not for you. The server doesn't say which of the two |
| `/lots/40`, withdrawn | 410 | gone, probably for good. Remove your link |
| `/lots?room=9`, no match | 200 and `{"data":[]}` | the question was right, the answer is none |
| `/lost/212` | 404 | a typo. Name the problem in the body ([Problem Details](../../http-status-codes/problem-details/README.md)) |

404 leaves open whether it's for now or for ever, and it may hide that something exists. Use it for other people's bids: a 403, "not allowed", would confirm that the bid is there. A cache may keep both 404 and 410 even if the answer says nothing about copies [[1]](#r1), so a 404 that comes a moment too early can stay ([Read-After-Write Lag](#rp-16)).

Sources: [[1]](#r1)

<a id="ur-11"></a>
## `UR-11` Sparse Fields & Expansion
<!-- What to Ask, What to Answer |  | How a client asks for less, or for more, in one go -->
A price list needs the number, the name and the price. The page of one lot needs everything, and the seller too. Programs that ask for data solve both with two words in the query: `fields` takes away, `expand` puts in.

| Request | Bytes (**calc**, [sums.py](sums.py)) | Ways of 80 ms |
|---|---:|---:|
| 100 lots, complete | 14,510 | 1 |
| 100 lots, `?fields=lot,title,price` | 6,310, 57 % less | 1 |
| one lot, then its seller | both | 2, so 160 ms |
| one lot, `?expand=seller` | the same | 1, so 80 ms |

- **`fields`**: the format JSON:API writes `fields[lots]=title,price`, and a server that supports it returns only these [[15]](#r15). Answer unknown names with 400. If a field is left out silently, it looks like an empty value.
- **`expand`**: the answer holds the seller's name and address instead of only the number 31. The payment company Stripe offers this for things inside things, at most four levels deep [[16]](#r16). Set a limit of your own. Each level is one more question to the database, and in a list it's one per row if nobody collects them.
- **The price is the copy.** With 8 fields that can be chosen freely there are 2⁸ = 256 variants of one lot, and each needs a copy of its own. For small answers behind a cache the full one is cheaper.
- **Less to send isn't less to read.** The database still loads everything about the lot, unless it keeps a separate list (an *index*) with just these three fields.

Sources: [[15]](#r15)[[16]](#r16)

<a id="ur-12"></a>
## `UR-12` Copies & Shared Answers
<!-- What to Ask, What to Answer |  | How most looks never reach the server, and what spoils it -->
The photo in the window is the biggest saving in the house. Three forms of it exist, and all rest on the promise that looking changes nothing.

| Form | What happens | What it saves |
|---|---|---|
| Copy with an end | the response says `Cache-Control: max-age=60`, and for 60 s the copy answers | the request |
| "Still the same?" | each page has a mark that changes with it, the `ETag`. The client sends the mark of its copy. If nothing has changed, the server answers 304, "your copy is still good", without content ([bytes](#wr-14)) | the content, not the way |
| Shared answer (*request coalescing*, joining equal questions) | 1,000 equal questions at the same moment: one goes to the database, 999 wait for its answer | 999 of 1,000 reads |

**The danger is the question "equal for whom?"** A page with Ida's bids mustn't be handed to Ben. For personal pages the response says `Cache-Control: private`: only the person's own browser may keep it. And a shared answer is filed under the address **and** the person, not under the address alone.

**One question, many addresses.** "Room 2, by price" and "by price, room 2" are the same question to a person. To a cache, `/lots?room=2&sort=price` and `/lots?sort=price&room=2` are two addresses, and each gets a copy of its own.

| Same question, other bytes | Effect |
|---|---|
| order of 4 words in the query | 4! = 24 addresses for one answer (**calc**) |
| `?page=1`, though 1 is the default | 2 addresses |
| `?utm_source=mail` added by a newsletter | one per newsletter |
| `/lots/` and `/lots` | 2 addresses, or a redirect |

Let your own programs sort the words and leave defaults out. What a cache files a copy under is its *key*. Leave out of the key only words of which you know that the server never reads them, such as `utm_source`. **Never leave out a word because you don't know it**: if it still reaches the server and changes the page, one visitor's `?x=...` decides what everybody else gets. That attack is called *cache poisoning*. **Never clean a signed address**: the signature covers the bytes, and a sorted address is a forged one. The [exercise](#by-29) counts the addresses before and after. [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md) owns the key.

[HTTP Caching](../../http-messages/http-caching/README.md) owns lifetimes and marks, [Request Coalescing](../../../reliability-performance/performance-practice/request-coalescing/README.md) the shared answer.

The letter to Ida is now a mail with a link. What happens in the 90 seconds between the mail and her decision? And what does a look cost, repeat and carry when 1,200 of them arrive each second? That's Level 3.

Sources: [[1]](#r1)

# Level 3: Under the hood
From here on it's about milliseconds, bytes and defaults. These programs and versions stand behind the numbers:

| What | Version | How it's used here |
|---|---|---|
| Computer of all measurements | Apple M1 Max, macOS | everything on one machine, no network between |
| PostgreSQL | 17.10, `wal_sync_method = fsync_writethrough` | [Counting Views](#st-17). With this setting each commit waits until the drive has stored it |
| Python `http.server`, Node.js | 3.14.7, 26.14.0 | [URL Length Limits](#lm-18), [GET with a Body](#lm-19) |
| NGINX, Go, Chromium | 1.30.9, 1.27.0, 159 | quoted from source code and manual, not run |

<a id="sm-13"></a>
## `SM-13` Mail Link in Slow Motion
<!-- One Link, Four Openings | In slow motion | Who decides about Ida's bid in the 90 seconds after the mail -->
This is the [letter and the clerk](#id-02) again, now as programs. The house mails Ida: "Confirm your bid of 480 for lot 212", with a link that works once. At nine o'clock the mail leaves. Ida sees it four seconds later. By then the decision may have been made for her.

![Slow motion in six steps. The mail filter opens the link after two seconds, the chat preview after 41, Ida after 70. If the link acts, the bid is confirmed by the filter. If it shows a button, the bid waits until Ida presses it after 90 seconds](./figures/mail-link.svg)
*Figure 10: The same three openings hit two versions of the page. On the left the first program decides, on the right Ida does.*

| Time | Who | The link acts | The link shows a button |
|---|---|---|---|
| 9:00:00 | the house sends the mail | bid waits | bid waits |
| 9:00:02 | **the mail filter** opens the link to test it | **bid confirmed**, link used up | page, bid waits |
| 9:00:04 | the mail arrives | | |
| 9:00:41 | Ida posts the link to her sister: "Shall I?" The **chat program** fetches a preview | 410, link already used | page, bid waits |
| 9:01:10 | **Ida** clicks | 410, link already used | page, bid waits |
| 9:01:30 | **Ida** presses the button, a POST | there's none | **bid confirmed** |

The times are set. The requests and answers are real: they come from [step 4](#by-26) of the program that you'll build.

- **The left side fails twice.** Ida sees "already used" and thinks that somebody has stolen her link. And she's bound to a bid that she was still thinking about. The error message is only the visible half.
- **Nothing in the log looks wrong**: three GETs, one 200, two 410.
- **It happens to real services.** Supabase tells its customers that such filters use up login links, and that people then read "Token has expired or is invalid". It recommends a code to type in, or a page of your own in between [[8]](#r8).
- **What the button doesn't stop**: a filter that also presses buttons. For that case the mail carries a code that Ida types into a page she opened herself. A code has its own weakness: people can be talked into reading it to a stranger.

Sources: [[8]](#r8)

<a id="wr-14"></a>
## `WR-14` Request Line, Byte by Byte
<!-- On the Wire | What really travels | What the 66 bytes of a look consist of, and what a second look saves -->
Ida's look is a short piece of text. The first line says everything that matters: what she wants, where, and in which version of the language.

![The first line of the request as a row of 24 bytes: GET takes 3, a space 1, the path 9, a space 1, the version 8, the end of the line 2](./figures/request-line.svg)
*Figure 11: 24 bytes. From the first three a proxy knows that it may ask again. Whether it may keep the answer and give it to others also depends on the headers.*

```text
$ python3 wire.py
> GET /lots/212 HTTP/1.1
> Host: auction.example
> User-Agent: Ida
>
  (66 bytes, 0 of them content)
< HTTP/1.1 200 OK
< Server: auction
< Date: Sat, 14 Mar 2026 09:00:00 GMT
< ETag: "70b45f4e"
< Content-Length: 97
<
< <h1>Lot 212: blue vase</h1><form method="post" action="/lots/212/buy"><button>Buy</button></form>
  (208 bytes, 97 of them content)
first 13 bytes: 47 45 54 20 2f 6c 6f 74 73 2f 32 31 32
> GET /lots/212 HTTP/1.1
> Host: auction.example
> User-Agent: Ida
...
```

- **The first bytes** are `47 45 54 20`, the letters G, E, T and a space. In the output of `wire.py` they stand at the end of the first answer.
- **The empty line** ends the headers. A GET normally ends there. Nothing follows, and no `Content-Length` announces anything.
- **The response** has 97 bytes of content under 111 bytes of status line and headers. For small pages the envelope is heavier than the letter.
- In HTTP/2 and HTTP/3 the same parts travel in binary form, as `:method`, `:path` and `:authority`. The meaning is the same [[1]](#r1).

**The second look.** Ida comes back after lunch. She still has the page and only wants to know whether it's still right. The first response carried a mark for this version, the `ETag`. Her browser sends it along:

```text
$ python3 wire.py
...
first 13 bytes: 47 45 54 20 2f 6c 6f 74 73 2f 32 31 32
> GET /lots/212 HTTP/1.1
> Host: auction.example
> User-Agent: Ida
> If-None-Match: "70b45f4e"
>
  (93 bytes, 0 of them content)
< HTTP/1.1 304 Not Modified
< Server: auction
< Date: Sat, 14 Mar 2026 09:00:00 GMT
< ETag: "70b45f4e"
<
  (101 bytes, 0 of them content)
```

The answer is 304, "not modified", without content. The way was the same, and 107 bytes were saved in the answer: 208 − 101. The question got 27 bytes longer, so on this tiny page the balance is 80 bytes. On a page of 100 KB it would be nearly all of it. How the mark is built and when it lies is on the page about [HTTP Caching](../../http-messages/http-caching/README.md).

This works for a GET because the comparison harms nobody either. If the mark is wrong, Ida just gets the page.

Sources: [[1]](#r1)

<a id="rp-15"></a>
## `RP-15` Automatic Retries
<!-- Asked Twice | Repeats and delays | Which programs repeat a GET without telling you, and how one slow page becomes six -->
Ida asks, and the line goes dead before the answer comes. Did the house hear her? For a look it doesn't matter: ask again. The standard allows programs to repeat idempotent methods by themselves, and says that a repeat that failed shouldn't be repeated automatically once more [[1]](#r1).

| Who | Repeats a GET by itself when | How often |
|---|---|---|
| Chromium 159 | the connection had been used before, and no answer had begun | on another connection each time, until it's a fresh one, at most 50 [[2]](#r2) |
| Go 1.27 `Transport` | the same, before the first byte of the answer | until it gets a fresh connection [[3]](#r3)[[4]](#r4) |
| NGINX 1.30 | connecting, sending or reading failed, **or the server was too slow** (`error timeout` is the default) | once per server in the group: `proxy_next_upstream_tries` is 0, no limit [[5]](#r5)[[6]](#r6) |
| Node.js 26, `http.Agent` and `fetch` | never | the caller gets an error ([measured on the page about POST](../post/README.md)) |

**One slow GET becomes six.** The expensive word is `timeout`. The page "all prices of the year" takes the database 25 s. NGINX waits 10 s, gives up on instance 1 and sends the same GET to instance 2, and so on.

![Six bars, one per instance, each starting ten seconds after the one before and lasting 25 seconds. After 60 seconds Ida gets a 504](./figures/six-copies.svg)
*Figure 12: Ida waits a minute for an error, and the database works 150 seconds for nobody. Computed by sums.py from the set values.*

- **By hand**: 6 instances × 10 s = 60 s until Ida gets a 504. 6 queries × 25 s = 150 s of database work. From second 20 on, up to three copies run at the same time.
- **Why it goes on after 10 s**: NGINX hangs up, but the query doesn't notice unless the service cancels it.
- **What operators meet first**: each timeout also counts as a failed attempt. After one of them NGINX leaves that instance out for 10 s, the defaults of `max_fails` and `fail_timeout` [[34]](#r34). A few reports at once can take out all six. Then a look at lot 212 gets a 502 with "no live upstreams" in the error log [[35]](#r35), though nothing is wrong with lot 212. Each worker process of NGINX counts for itself, unless the group has a shared `zone` [[34]](#r34).

Two switches limit the repeats. Computed by [sums.py](sums.py):

| Setting | Copies | Ida's 504 after | Database work |
|---|---:|---:|---:|
| default | 6 | 60 s | 150 s |
| `proxy_next_upstream_tries 2` | 2 | 20 s | 50 s |
| the same and `proxy_next_upstream_timeout 10s` | 1 | 10 s | 25 s |

- **Why the last row has one copy**: when the first server has used up its 10 s, the window for passing on is over too [[35]](#r35). A refused connection fails within milliseconds and still gets its second try.
- **When it loses**: a server that hangs instead of refusing gets no second try either, and Ida sees an error that another instance could have avoided.
- **The real cure** is another form for the slow page: a POST starts the report, a GET reads the result ([Long-Running Operations](../../contract-design/long-running-operations/README.md)). Until then give it a group of servers of its own, so that it can't take out those that answer the looks.
- If client, gateway and service each try 3 times, one look becomes 3 × 3 × 3 = 27. [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md) owns the budget against that.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[34]](#r34)[[35]](#r35)

<a id="rp-16"></a>
## `RP-16` Read-After-Write Lag
<!-- Asked Twice |  | Why a look right after a slip at the desk can say "no such bid" -->
Ida hands in her slip and at once looks at the board. Her bid isn't there. The slip lies on the desk, and the board is copied from it a moment later.

On the website the desk is the primary database, and the board is a copy for reading, a *replica*. In the worst minute of the day it's 200 ms behind.

![Three lanes over time. The primary saves the bid at 0 and answers. The browser has the 303 after 40 ms and sends a GET, which reaches the replica at 80 ms and gets a 404. The copy of the bid reaches the replica at 200 ms](./figures/lag.svg)
*Figure 13: The browser is faster than the copy. For 120 ms it's told that its own bid doesn't exist.*

| Time | What happens |
|---:|---|
| 0 ms | the primary has saved bid 7, the 303 leaves |
| 40 ms | the browser reads "look at `/bids/7`" and sends the GET |
| 80 ms | the GET reads the replica: **404** |
| 200 ms | the replica has the bid. From now on: 200 |

200 − 80 = 120 ms in which the answer is wrong (**calc**). On an ordinary minute with 5 ms the GET always comes late enough, so no test finds this.

- **Best**: make the look unnecessary. The answer to the POST carries the bid itself ([POST](../post/README.md)).
- **Else**: send a person's reads to the primary for a second after their own write. With every read of everybody there, the replica would be useless.
- **Don't let the 404 be copied.** With `Cache-Control: no-store` on this 404, the mistake lasts 120 ms and not as long as the cache likes. [Read-Your-Writes](../../../distributed-systems/consistency-models/read-your-writes/README.md) owns the choices.

<a id="st-17"></a>
## `ST-17` Counting Views
<!-- Looks That Write | The allowed side effect | What it costs if every look also counts itself -->
Otis's book is allowed. But suppose he had only one line per piece, "looks so far: 41,207", and had to rub out the number and write a new one for each look. With one visitor that's fine. On the last evening everybody stands in line at lot 212, not for the vase but for Otis's pencil.

Many sites do exactly this: the GET reads the page and then runs `UPDATE lot SET views = views + 1`. Measured with a real PostgreSQL:

```text
$ python3 views_lab.py
PostgreSQL 17.10 | each commit waits for the drive | looks per second
visitors at once            1        2        4        8       16
only reads             37,444   62,681   75,284  121,473  126,354
counts on lot 212         220      200      185      183      177
counts on any lot         177      180      369      755    1,528
lot 212: at best 220 looks/s = 4.5 ms each, one after the other. The peak of 1,200/s needs 5.5 times that
```

![A graph with a log scale. Only reads: tens of thousands of looks a second. Looks that count on any of 212 lots rise with the visitors to over a thousand. Looks that count on lot 212 stay near two hundred](./figures/views.svg)
*Figure 14: The lowest line doesn't rise, however many visitors come. Its peak of 1,200 looks a second is out of reach. Measured by views_lab.py on an Apple M1 Max.*

- **Why the lowest line is flat**: whoever changes a row locks it, and the lock is held until the transaction ends [[28]](#r28). The transaction ends when the drive has stored it. So the looks at one lot go through one after the other, each waiting for the drive. The small ups and downs in this line come from the drive and aren't explained further.
- **Why the middle line rises**: different rows, different locks. Several transactions that end at the same moment share one trip to the drive.
- **How sure is that?** In three more runs the lowest line stayed between 165 and 228. The middle one ended at 845, 1,663 and 1,664, so its height depends on the drive and the moment. That it rises doesn't.
- **Reading alone** isn't held up by the locks. They "do not affect data querying" [[28]](#r28).
- **The cure**: count in the memory of the web server and write the sum once a second. Then lot 212 costs one write a second per server, 6 in all instead of 1,200. If one transaction writes the sums of several lots, let all servers go through them in the same order, by number. Otherwise two of them can wait for each other (a *[deadlock](../../../low-level-design/concurrency-challenges/deadlock/README.md)*). You'll build it in [step 6](#by-28).
- **The price of the cure**: if a server crashes, the counts of its last second are gone, about 1,200 / 6 = 200 looks. For a view counter that's fine. For clicks that somebody pays for it isn't: write a new row for each click, so that no two fight over the same row, and add them up later.
- **The second price of a look that writes**: it can't be answered from a replica, because a replica refuses writes [[29]](#r29).

"Safe" says who is responsible for a side effect. It doesn't say that the effect is free.

Sources: [[28]](#r28)[[29]](#r29)

<a id="lm-18"></a>
## `LM-18` URL Length Limits
<!-- Limits of an Address | Where a question stops fitting | Which box refuses a long address first, and with which status -->
How long may a question be? The standard sets no maximum. It recommends that everybody supports first lines of at least 8,000 bytes, and has a status of its own for an address that's too long: 414 [[12]](#r12).

```text
$ python3 limits.py
Python 3.14.7 http.server  accepts 65,521 bytes, one more gives 414
Node.js v26.14.0           accepts 16,341 bytes, one more gives 431
```

| Default of | Limit | Status above it | Origin |
|---|---|---|---|
| NGINX 1.30 | the first line has to fit into one buffer of 8 KiB | 414 | [[13]](#r13) |
| Cloudflare, a network of caches | 16 KB for the address, 128 KB for all headers | not stated there | [[37]](#r37) |
| Node.js 26 | 16 KiB for the first line and all headers together | 431 | measured above |
| Python `http.server` | 65,536 bytes for the first line | 414 | measured above |
| Go 1.27 | 1 MiB + 4 KiB for line and headers | 431 | [[14]](#r14) |

The browser is hardly ever the one that refuses: Chrome allows addresses of 2 MB [[38]](#r38). The smallest limit on the way decides, and the one who asks doesn't know which boxes stand there. How many lot numbers fit into `GET /lots?ids=101,102,...` with 8,000 bytes? The line has 23 fixed bytes, each number takes 4 with its comma, and the last needs none: (8,000 − 23 + 1) / 4 = 1,994 (**calc**). Allow 100 and write it into the documentation. Then the limit is a clear 400 from you, and not a 414 from a box that the client has never heard of.

A percent sign makes it worse: `ü` in an address is `%C3%BC`, 6 bytes for one letter.

Sources: [[12]](#r12)[[13]](#r13)[[14]](#r14)[[37]](#r37)[[38]](#r38)

<a id="lm-19"></a>
## `LM-19` GET with a Body
<!-- Limits of an Address |  | Why a question on extra paper gets lost or is read as a second question -->
If the address is too short for the question, why not put it on an extra sheet? The rules of HTTP let any request carry a body. For GET it has "no generally defined semantics", and a client shouldn't send one unless this very server asked for it [[1]](#r1).

One accident is that a cache on the way ignores the sheet. It stores one answer for two different questions, and the second person gets the first one's result. A worse one is that a server answers the question and leaves the sheet lying on the counter. The connection stays open for the next request, and the next thing on the counter is the sheet:

```text
$ python3 leftover.py
server reads  the body: 1 request of 116 bytes sent, handled: ['/lots/212']
server ignores the body: 1 request of 116 bytes sent, handled: ['/lots/212', '/lots/7']
```

![The request as two parts, head and content, drawn twice. For one server both together are one request. For the other each part is a request](./figures/leftover.svg)
*Figure 15: Nobody sent a request for lot 7. It was the body of the first one.*

- **One message, two opinions.** If a proxy counts one request and the server behind it two, the second answer can go to the wrong person. This is *request smuggling*, and the standard names it as the reason why a server may refuse a GET with a body and close the connection [[1]](#r1). [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md) owns the details.
- **Clients disagree too.** The same Node.js has two ways to send a request. One refuses, the other sends:

```text
$ python3 clients.py
fetch refuses: Request with GET/HEAD method cannot have body.
http.request sends, and the server gets: GET /lots/212, body of 5 bytes
```

- **The way out** is [QUERY](../query/README.md): a look with a body, safe and idempotent by definition.

Sources: [[1]](#r1)[[30]](#r30)

<a id="lm-20"></a>
## `LM-20` Scraping & Enumeration
<!-- Limits of an Address |  | What numbers that count upward tell a competitor -->
Mr. Lind buys a postcard on Monday and gets receipt 10,417. On Friday he buys another one, receipt 10,583. Now he knows how busy the till is: 166 receipts in 4 days, 41.5 a day (**calc**). Two postcards were enough.

A GET is easy to repeat with another number. Random numbers hide the count. They don't replace the question "may this person see it?" For how far random numbers help, the auction house is too small. [Orchard](../../request-response-styles/rest/README.md), the shop service of the neighboring pages with 2 million orders a day, uses 8 random characters out of 32 for its orders:

| Orchard's order numbers | Value (**calc**, sums.py) |
|---|---:|
| 32⁸ possible numbers | 1.10 × 10¹² |
| Orders after 10 years, 2 million a day | 7.3 × 10⁹ |
| Chance that a random number is a real order | 0.66 %, 1 in 151 |
| Real orders found by one caller with 100 tries a second | 0.66 a second |

A stranger hits a real order every 1.5 seconds. Only the check "does this order belong to the caller" stops them ([Broken Access Control](../../../security/web-vulnerabilities/broken-access-control/README.md)). With 122 random bits, as in a UUID of version 4, guessing is hopeless. The check stays necessary all the same, because addresses get passed on.

<a id="rc-21"></a>
## `RC-21` Google Web Accelerator, May 2005
<!-- Real Cases | What broke, and why | How a program that only looked emptied people's pages -->
This is Mr. Lind, for real. The rule that would have prevented it is in [Link or Button](#sf-08).

**What people saw.** On 5 May 2005 a few customers of the company 37signals reported that pages in its web app Backpack were "disappearing" [[17]](#r17).

**What happened inside.** On the same day Google had released the Web Accelerator, a free addition to the browser [[21]](#r21). As 37signals describe it, it read each page that a person opened and fetched the pages behind its links ahead of time, so that the next click would be fast [[17]](#r17). In Backpack "delete" was a link. The accelerator sat in the person's own browser, so it was logged in like the person. A search robot isn't logged in and doesn't get that far.

![A timeline of 2005. 5 May: release, pages vanish. 6 May: 37signals warns, Backpack switches to POST. 7 May: Google's help page doesn't mention GET. 11 May: downloads stopped. By 18 October: the help page explains GET](./figures/may-2005.svg)
*Figure 16: Six days from release to stop. The help page got its paragraph about GET months later. Dates from the sources below.*

**The cause.** Links that act. 37signals had a question in front, "Are you sure you want to delete this?", but it was JavaScript, and the accelerator performed the link without it [[17]](#r17). It's the sign that Mr. Lind doesn't read.

**What each side said.**

- **37signals** warned other developers on 6 May. They had added code against the loading ahead, and recommended answering 403 if a request carries the header `X-moz: prefetch` [[17]](#r17). David Heinemeier Hansson, the developer of Ruby on Rails at 37signals, demanded a recall. On 7 May he also wrote that POST is the better way to change data, and that "Backpack made the switch yesterday" [[22]](#r22).
- **Google's** page for webmasters, as archived on 7 May, said that nobody needs to change their website. It named the header `X-moz: prefetch`, but neither the method GET nor side effects. It explained how a site can mark links for loading ahead, and didn't say that others are fetched too [[18]](#r18). It was still the same on 30 July [[33]](#r33). The version of 18 October says that the tool also picked links by itself, from usage statistics and the movements of the mouse. It quotes the standard, that GET is a safe method, and adds that in practice links with a "?" are left out [[19]](#r19).

**How it ended.** Google stopped the downloads on 11 May. The stated reason was "maximum capacity of users" [[20]](#r20)[[21]](#r21). The Register reported another complaint about the same tool: people saw forums as if they were logged in as somebody else [[21]](#r21).

**What's known about the damage, and what isn't.** Known: "a few people" reported vanished pages. Not in the posts of 37signals: how many pages, how many customers, and whether the pages came back. The archived pages of Google don't mention deleted data at all. Whether it played a part in the stop isn't public.

**What stayed.** Browsers that load ahead still announce it. Firefox replaced `X-moz: prefetch` by `Sec-Purpose: prefetch` in version 115. Chrome sends the new header for pages that a site asks it to load ahead by script rules, and the older `Purpose: prefetch` for links marked with `rel="prefetch"` [[36]](#r36).

In the language of the scene: the card said "yours if you open it", and one morning a man came in who opens every card.

Sources: [[17]](#r17)[[18]](#r18)[[33]](#r33)[[19]](#r19)[[20]](#r20)[[21]](#r21)[[22]](#r22)[[36]](#r36)

<a id="rc-22"></a>
## `RC-22` One-Click Unsubscribe, RFC 8058
<!-- Real Cases |  | Why the mail industry gave a click its own POST -->
Some decisions should take one movement and not two. How do you do that if robots open every link? The rule is the same: [only a POST acts](#sf-08).

**What people saw.** They dropped off mailing lists without having asked for it. A mail can name the address for unsubscribing in a header, `List-Unsubscribe`, so that the mail program can offer a button. Filters against spam fetched that address too, "without any action by the user", and that triggered it [[23]](#r23).

**What happened inside.** The sender couldn't tell a filter from a person: "there is no mechanical way" [[23]](#r23). So senders put a page with a button behind the link. Now people were safe from filters, but the mail program could no longer unsubscribe them with one click, because it would have to understand each sender's page.

**What was changed.** RFC 8058 of January 2017 adds a second header. It means: at this address a POST with exactly this content counts as the person's wish.

```text
in the mail:
List-Unsubscribe: <https://example.com/unsubscribe/opaquepart>
List-Unsubscribe-Post: List-Unsubscribe=One-Click

what the mail program sends when the person clicks:
POST /unsubscribe/opaquepart HTTP/1.1
Host: example.com
Content-Type: application/x-www-form-urlencoded
Content-Length: 26

List-Unsubscribe=One-Click
```

Example from the RFC, shortened [[23]](#r23). A GET to the same address still shows the page with the button. The mail program must not send the POST without the person's consent, and it must not send cookies along. So the sender recognizes the person only by the hard-to-guess part of the address. The sender must answer directly and not with a redirect, because many browsers turned a redirected POST into a GET. The 303 that [the small house](#by-25) sends after a purchase is wrong here. How many people were unsubscribed by accident isn't in the RFC.

**What stayed.** Since February 2024 Gmail has had rules for everybody who sends more than 5,000 mails a day to its accounts. Marketing mail must offer one-click unsubscribing with these two headers [[24]](#r24). Yahoo demands it too, enforced from June 2024, and names no number of mails [[39]](#r39). It highly recommends the POST of RFC 8058, and still accepts a mail as the way to unsubscribe [[40]](#r40).

In the language of the scene: a slip with only one line, already filled in. It still has to be handed over at the desk.

Sources: [[23]](#r23)[[24]](#r24)[[39]](#r39)[[40]](#r40)

<a id="rc-23"></a>
## `RC-23` Dropbox Shared Links, May 2014
<!-- Real Cases |  | How a secret address told itself to the next website -->
The rule that applies here is in [Path, Query & Secrets](#ur-09): an address is meant for sharing, not for keeping a secret.

**What people saw.** On 5 May 2014 links that Dropbox customers had sent to others stopped working. Dropbox had switched them off itself [[25]](#r25).

**What happened inside.** A shared link was a secret address: whoever has it can open the document. Now the document contains a link to another website, and somebody clicks it.

```mermaid
sequenceDiagram
  autonumber
  participant R as Reader's browser
  participant D as Dropbox
  participant W as Other website
  R->>D: GET the secret address
  D-->>R: document with a link
  R->>W: GET the other page<br/>Referer: the secret address
  Note over W: the secret is now<br/>in a foreign log
  W->>D: GET the secret address
  D-->>W: the document
```
*Figure 17: Message 3 gives the secret away. Messages 4 and 5 are what Dropbox feared could follow. Dropbox knew of no case in which somebody did it.*

**The cause.** The browser tells each website from which page a visitor comes, in the header `Referer`. Here the page *was* the secret. No server was broken into, and no program misbehaved.

**What was changed.** New links were protected from the same day. How, Dropbox didn't say in the post. Old links to documents that may contain links were switched off. From 8 May people could switch theirs on again, and on 29 May Dropbox had restored those that couldn't have been affected [[25]](#r25). How many links were concerned isn't in the post.

**What stayed.** Browsers became more careful. Without other instructions they now send other sites only the name of the site, not the path [[26]](#r26). That helps against this one leak. The history, the logs and the copies from [the table](#ur-09) are still there. A second report of those days was one of them: people typed shared links into a search engine, which passed them on to advertisers. Dropbox didn't regard that as a vulnerability [[25]](#r25).

In the language of the scene: Ida asks at the next house for a frame, and the note in her hand says where the back door of the first house is open.

Sources: [[25]](#r25)[[26]](#r26)

# Build your own
You build the auction house, let Mr. Lind in, and repair it. Python 3.9 or later is enough. Put all files into one folder.

<a id="by-24"></a>
## `BY-24` House & Porter's Book
<!-- Build Your Own | An auction house in six steps | A server that shows 212 lots and writes down who came -->
The smallest house has one list of lots, one book and one method, `do_GET`.

```python
# Step 1: an auction house on its viewing day. Everybody may look. Run: python3 step1.py
import http.client, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

lots = {n: {"title": f"piece {n}", "owner": None} for n in range(1, 213)}
lots[212]["title"] = "blue vase"
book = []                                              # the porter's book: who asked for what

class House(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def answer(self, status, text="", **fields):
        body = text.encode()
        self.send_response(status)
        for name, value in fields.items(): self.send_header(name.replace("_", "-"), value)
        if status != 304: self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def who(self): return self.headers.get("User-Agent", "?")   # a toy: a real site checks a login
    def card(self, n): return ""                       # what hangs beside the piece, see steps 2 and 3
    def do_GET(self):
        book.append((self.who(), self.path))           # allowed: Ida didn't ask for it, and it costs her nothing
        if self.path == "/lots":
            return self.answer(200, "".join(f"<a href='/lots/{n}'>lot {n}</a>\n" for n in lots))
        n = {f"/lots/{n}": n for n in lots}.get(self.path)     # a broken or invented address is none of these
        if n: return self.answer(200, f"<h1>Lot {n}: {lots[n]['title']}</h1>" + self.card(n))
        self.answer(404, "no such lot")
    def log_message(self, *args): pass

def open_house(kind):
    server = ThreadingHTTPServer(("127.0.0.1", 0), kind); server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port

def send(port, who, method, path, body=None, **fields):
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    line.request(method, path, body, {"User-Agent": who, **{k.replace("_", "-"): v for k, v in fields.items()}})
    reply = line.getresponse(); text = reply.read().decode(); line.close()
    return reply.status, reply.headers, text

def sold(): return sum(lot["owner"] is not None for lot in lots.values())

if __name__ == "__main__":
    port, before = open_house(House), repr(lots)
    for path in ("/lots/212", "/lots/212", "/lots/213"):
        status, _, text = send(port, "Ida", "GET", path)
        print(f"Ida  GET {path} -> {status} {text}")
    print("lots changed:", repr(lots) != before, "| lines in the porter's book:", len(book))
```

```text
$ python3 step1.py
Ida  GET /lots/212 -> 200 <h1>Lot 212: blue vase</h1>
Ida  GET /lots/212 -> 200 <h1>Lot 212: blue vase</h1>
Ida  GET /lots/213 -> 404 no such lot
lots changed: False | lines in the porter's book: 3
```

- `repr(lots)` turns all lots into one text. The text is the same before and after, so looking has changed nothing.
- The book has three lines. That's the side effect that's allowed.
- The helpers `open_house` and `send` are used by all later steps. `send` returns the status, the headers and the text.

<a id="by-25"></a>
## `BY-25` Crawler That Buys Everything
<!-- Build Your Own |  | How a program of eight lines comes to own 212 lots -->
Now Mr. Crane's rule. Each lot gets a card, a link to `/lots/212/buy`, and opening it buys. Then Mr. Lind comes in, as a small crawler: it opens a page, collects the links and opens those. It only follows links that begin with `/`, so it stays in your own house.

```python
# Step 2: the manager's idea. Who opens the card has bought the piece. Run: python3 step2.py
import re
from step1 import House, lots, open_house, send, sold

class Careless(House):
    def card(self, n): return f"<a href='/lots/{n}/buy'>card</a>"
    def do_GET(self):
        n = {f"/lots/{n}/buy": n for n in lots}.get(self.path)
        if n:                                          # a look that buys
            lot = lots[n]
            if lot["owner"]: return self.answer(409, "sold to " + lot["owner"])
            lot["owner"] = self.who()
            return self.answer(200, "sold to you")
        super().do_GET()

def crawl(port, who, start="/lots"):                   # reads each page and follows every link on it, once
    seen, todo = {start}, [start]
    while todo:
        _, _, page = send(port, who, "GET", todo.pop(0))
        for link in re.findall(r"href='(/[^']*)'", page):      # only addresses of this house
            if link not in seen: seen.add(link); todo.append(link)
    return len(seen)

if __name__ == "__main__":
    port = open_house(Careless)
    print("sold at 9:00:", sold())
    print("requests of the inventory man, all GET:", crawl(port, "inventory man"))
    print("sold at noon:", sold())
    print("Ida  GET /lots/212/buy ->", *send(port, "Ida", "GET", "/lots/212/buy")[::2])
```

```text
$ python3 step2.py
sold at 9:00: 0
requests of the inventory man, all GET: 425
sold at noon: 212
Ida  GET /lots/212/buy -> 409 sold to inventory man
```

425 requests are 1 list, 212 pages and 212 cards. The crawler contains no word about buying.

**Now the desk.** The link becomes a form, and the buying moves to `do_POST`:

```python
# Step 3: the card is for reading again, and buying gets a button. Run: python3 step3.py
import re, threading
from step1 import House, lots, open_house, send, sold
from step2 import crawl

desk = threading.Lock()                               # one slip at a time

class Honest(House):
    def card(self, n): return f'<form method="post" action="/lots/{n}/buy"><button>Buy</button></form>'
    def do_GET(self):
        if self.path.endswith("/buy"): return self.answer(405, "press the button", Allow="POST")
        super().do_GET()
    def do_POST(self):
        size = self.headers.get("Content-Length", "0")
        if not re.fullmatch(r"\d{1,4}", size, re.A): self.close_connection = True; return self.answer(400, "a form is short")
        self.rfile.read(int(size))
        lot = lots.get({f"/lots/{n}/buy": n for n in lots}.get(self.path))
        if not lot: return self.answer(404, "no such lot")
        with desk:                                     # look and decide in one go, or two people buy the same vase
            if lot["owner"] is None: lot["owner"] = self.who()
        if lot["owner"] != self.who(): return self.answer(409, "sold to " + lot["owner"])
        self.answer(303, Location=self.path[:-len("/buy")])    # "done, now look over there"

if __name__ == "__main__":
    port = open_house(Honest)
    print("requests of the inventory man:", crawl(port, "inventory man"), "| sold:", sold())
    status, fields, _ = send(port, "Ida", "POST", "/lots/212/buy")
    print("Ida  POST /lots/212/buy ->", status, fields["Location"], "| sold:", sold())
    print("Ben  POST /lots/212/buy ->", *send(port, "Ben", "POST", "/lots/212/buy")[::2])
    print("Ben  GET  /lots/212/buy ->", *send(port, "Ben", "GET", "/lots/212/buy")[::2])
    replies = []
    crowd = [threading.Thread(target=lambda who: replies.append(send(port, who, "POST", "/lots/7/buy")[0]), args=(f"guest {i}",)) for i in range(20)]
    for guest in crowd: guest.start()
    for guest in crowd: guest.join()
    print("20 guests at once for lot 7:", replies.count(303), "bought it,", replies.count(409), "were told that it's sold")
```

```text
$ python3 step3.py
requests of the inventory man: 213 | sold: 0
Ida  POST /lots/212/buy -> 303 /lots/212 | sold: 1
Ben  POST /lots/212/buy -> 409 sold to Ida
Ben  GET  /lots/212/buy -> 405 press the button
20 guests at once for lot 7: 1 bought it, 19 were told that it's sold
```

- The same crawler, unchanged, needs 213 requests and owns nothing.
- **Twenty guests at once**: without the lock `desk`, two of them could both see "no owner" and both be told that they've bought it. In a database it's one statement: `UPDATE lot SET owner = 'Ida' WHERE n = 7 AND owner IS NULL`. Whoever changed a row has won. A link that works once is used up in the same way.
- 303 sends Ida's browser to the page of the lot. If she reloads that page, it's a GET, and nothing is bought twice.
- A GET to `/buy` gets 405, "wrong method", with `Allow: POST`.
- **What a stranger sends**: `/lots/abc/buy` gets 404, and a form that claims a length of -5 bytes gets 400. Without these two checks the request would end in a stack trace on the server, and the caller would get no answer at all.

<a id="by-26"></a>
## `BY-26` Mail Link With Two Faces
<!-- Build Your Own |  | The slow motion from Level 3, on your own computer -->
This is the link in Ida's mail. `acts` decides whether the GET confirms or only shows a button.

```python
# Step 4: a link in a mail, and who opens it before Ida does. Run: python3 step4.py
import threading
from step1 import House, open_house, send

bid, desk = {}, threading.Lock()
class Link(House):
    acts = True                                        # True: the GET confirms. False: the GET shows a button
    def confirm(self):
        if self.path != "/confirm?t=k7": return self.answer(404, "no such link")
        with desk:
            first = bid["used"] is None
            if first: bid.update(used=self.who(), state="confirmed")
        self.answer(200, "bid confirmed") if first else self.answer(410, "link already used")
    def do_GET(self):
        if self.acts: return self.confirm()
        self.answer(200, '<form method="post"><button>Confirm 480 for lot 212</button></form>')
    def do_POST(self): self.answer(405, Allow="GET") if self.acts else self.confirm()

STORY = [(2, "mail filter", "GET"), (41, "chat preview", "GET"), (70, "Ida", "GET"), (90, "Ida", "POST")]

def play(acts, story=STORY):
    Link.acts = acts; bid.update(used=None, state="waiting"); port = open_house(Link)
    print("the link acts:" if acts else "the link shows a button:")
    for seconds, who, method in story:
        if acts and method == "POST": continue         # there's no button to press
        status, _, text = send(port, who, method, "/confirm?t=k7")
        shown = "page with a button" if "<button>" in text else text
        print(f"  9:{seconds // 60:02}:{seconds % 60:02}  {who:<12} {method:<4} -> {status} {shown:<18} bid: {bid['state']}")
    return bid["used"]

if __name__ == "__main__":
    assert play(True) == "mail filter"                 # confirmed before the mail was delivered
    assert play(False) == "Ida"
```

```text
$ python3 step4.py
the link acts:
  9:00:02  mail filter  GET  -> 200 bid confirmed      bid: confirmed
  9:00:41  chat preview GET  -> 410 link already used  bid: confirmed
  9:01:10  Ida          GET  -> 410 link already used  bid: confirmed
the link shows a button:
  9:00:02  mail filter  GET  -> 200 page with a button bid: waiting
  9:00:41  chat preview GET  -> 200 page with a button bid: waiting
  9:01:10  Ida          GET  -> 200 page with a button bid: waiting
  9:01:30  Ida          POST -> 200 bid confirmed      bid: confirmed
```

Compare the first line of both blocks. The filter gets 200 each time. The only difference is what the server did. Another `t` in the address gets 404, so an invented link confirms nothing.

<a id="by-27"></a>
## `BY-27` Retry & ETag
<!-- Build Your Own |  | Which request may be repeated blindly, seen from both sides -->
Now the line breaks. `Shaky` does its work and then loses the answer. The client `stubborn` repeats everything, which is right for looking and wrong for the desk.

```python
# Step 5: the line breaks. Who may ask again, and how the second look gets cheaper. Run: python3 step5.py
import hashlib, http.client
from step1 import book, open_house, send
from step3 import Honest

offer, cuts = {"212": 480}, []                         # Ida's bid. cuts: requests whose answer gets lost
class Shaky(Honest):
    def answer(self, status, text="", **fields):
        if cuts: cuts.pop(); self.close_connection = True; return      # the work is done, the answer is lost
        tag = '"' + hashlib.sha256(text.encode()).hexdigest()[:8] + '"'
        if self.command == "GET" and status == 200:
            if self.headers.get("If-None-Match") == tag: status, text = 304, ""
            fields["ETag"] = tag
        super().answer(status, text, **fields)
    def do_POST(self):
        if self.path != "/lots/212/raise": return super().do_POST()
        offer["212"] += 10; self.answer(200, f"now {offer['212']}")

def stubborn(port, who, method, path):                 # repeats everything, which is right for GET only
    for attempt in (1, 2):
        try: return attempt, send(port, who, method, path)[0]
        except http.client.RemoteDisconnected: pass
    raise TimeoutError("gave up after two attempts")

if __name__ == "__main__":
    port = open_house(Shaky)
    cuts.append(1); print("GET  /lots/212       attempts, status:", *stubborn(port, "Ida", "GET", "/lots/212"),
                          "| book:", len(book), "lines | bid:", offer["212"])
    cuts.append(1); print("POST /lots/212/raise attempts, status:", *stubborn(port, "Ida", "POST", "/lots/212/raise"),
                          "| bid:", offer["212"], "instead of 490")
    status, fields, text = send(port, "Ida", "GET", "/lots/212")
    print("first look: ", status, len(text), "bytes, ETag", fields["ETag"])
    status, _, text = send(port, "Ida", "GET", "/lots/212", If_None_Match=fields["ETag"])
    print("second look:", status, len(text), "bytes")
```

```text
$ python3 step5.py
GET  /lots/212       attempts, status: 2 200 | book: 2 lines | bid: 480
POST /lots/212/raise attempts, status: 2 200 | bid: 500 instead of 490
first look:  200 97 bytes, ETag "70b45f4e"
second look: 304 0 bytes
```

- **GET**: two lines in the book, nothing else. The repeat hurt nobody.
- **POST**: Ida wanted to raise her bid by 10 and raised it by 20. The client couldn't know that the first one had worked. What helps is an [idempotency key](../../correctness-patterns/idempotency/README.md).
- **ETag**: the second look costs the way, but no content.

<a id="by-28"></a>
## `BY-28` Break It: Look That Writes
<!-- Build Your Own |  | What happens to a counting look on a copy that's for reading only -->
Put the lots into a database, and answer the looks from a read-only copy, as large sites do. One look only reads, one also counts, and one counts in memory.

```python
# Step 6: break it. A look that writes "last seen" meets a copy that's for reading only. Run: python3 step6.py
import os, sqlite3, tempfile, threading
from step1 import House, open_house, send

folder = tempfile.TemporaryDirectory(); path = os.path.join(folder.name, "lots.db")
db = sqlite3.connect(path)
db.execute("create table lot (n integer primary key, title text, views integer)")
db.execute("insert into lot values (212, 'blue vase', 0)"); db.commit()
waiting, lock = {}, threading.Lock()                   # views that nobody has written down yet

class Copy(House):                                     # answers from a read-only copy, as a replica does
    way = "pure"
    def do_GET(self):
        copy = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        try:
            title = copy.execute("select title from lot where n = 212").fetchone()[0]
            if self.way == "writes": copy.execute("update lot set views = views + 1 where n = 212")
            if self.way == "notes":
                with lock: waiting[212] = waiting.get(212, 0) + 1
            self.answer(200, title)
        except sqlite3.OperationalError as error: self.answer(500, str(error))
        finally: copy.close()

if __name__ == "__main__":
    port = open_house(Copy)
    for Copy.way in ("pure", "writes", "notes"):
        replies = [send(port, "Ida", "GET", "/lots/212") for _ in range(50)]
        print(f"{Copy.way:<7} 50 looks -> {replies[0][0]} {replies[0][2]}")
    with lock: count = waiting.pop(212)                # once a second, in one go, on the primary
    db.execute("update lot set views = views + ? where n = 212", (count,)); db.commit()
    print("views written:", db.execute("select views from lot").fetchone()[0], "with 1 write")
    db.close(); folder.cleanup()
```

```text
$ python3 step6.py
pure    50 looks -> 200 blue vase
writes  50 looks -> 500 attempt to write a readonly database
notes   50 looks -> 200 blue vase
views written: 50 with 1 write
```

The second row is the accident: the page was there and readable, and people got a 500 because a counter couldn't be written. The third row is the cure, with 1 write for 50 looks. If the program had died before that write, the 50 would be gone. That's the price from [Counting Views](#st-17).

<a id="by-29"></a>
## `BY-29` Exercises
<!-- Build Your Own |  | Four changes, from one line to a test for your own site -->
Solve them in your own files. The answers stand together in one file, `answers.py`, which begins with these lines:

```python
import sys
from itertools import permutations
from urllib.parse import parse_qsl, urlencode
import step1, step2, step3, step4
from step1 import lots, open_house, send, sold
```

and ends with this one, which picks the answer:

```python
{"1": one, "2": two, "3": three, "4": four}[sys.argv[1] if len(sys.argv) > 1 else "1"]()
```

1. **Ida changes her mind** after posting the link in the chat, and never opens it. What's the state of her bid in both versions?
2. **A Mr. Lind who also presses buttons**: write a client that opens each page of the `Honest` house and sends the form if there's one. How many lots does he own, and what would stop him?
3. **A test for every GET**: open a few addresses of both houses and print those that changed the lots.
4. **One question, one key**: collect all orders of `room=2`, `sort=price`, `page=1`, `utm_source=mail`, and of the first two alone. Write a function that turns them all into one key.

<details>
<summary>Answer 1</summary>

```python
def one():                                             # Ida changes her mind after the preview
    for acts in (True, False):
        step4.play(acts, step4.STORY[:2]); print("  Ida never opened the link. bid:", step4.bid["state"])
```

```text
$ python3 answers.py 1
the link acts:
  9:00:02  mail filter  GET  -> 200 bid confirmed      bid: confirmed
  9:00:41  chat preview GET  -> 410 link already used  bid: confirmed
  Ida never opened the link. bid: confirmed
the link shows a button:
  9:00:02  mail filter  GET  -> 200 page with a button bid: waiting
  9:00:41  chat preview GET  -> 200 page with a button bid: waiting
  Ida never opened the link. bid: waiting
```

With the acting link she's bound, though she has never opened it. Forgetting a mail is a decision too, and only the button respects it.
</details>

<details>
<summary>Answer 2</summary>

```python
def two():                                             # an inventory man who presses buttons too
    port = open_house(step3.Honest)
    for n in lots:
        if "<button>" in send(port, "eager", "GET", f"/lots/{n}")[2]: send(port, "eager", "POST", f"/lots/{n}/buy")
    print("sold:", sold())
```

```text
$ python3 answers.py 2
sold: 212
```

All of them. POST tells honest programs what they may do. It stops nobody who wants to act. Against this one the house needs a login, a check of who may buy, and a limit per person.
</details>

<details>
<summary>Answer 3</summary>

```python
def three():                                           # does any GET change something that isn't a log?
    for house in (step2.Careless, step3.Honest):
        for lot in lots.values(): lot["owner"] = None
        port, guilty = open_house(house), []
        for path in ("/lots", "/lots/7", "/lots/7/buy", "/lots/999"):
            before = repr(lots); send(port, "test", "GET", path)
            if repr(lots) != before: guilty.append(path)
        print(f"{house.__name__:<8} GET routes that change something: {guilty}")
```

```text
$ python3 answers.py 3
Careless GET routes that change something: ['/lots/7/buy']
Honest   GET routes that change something: []
```

Each guilty address needs another method. Run such a test on a copy of the data, never on the real house, because it does what Mr. Lind did.
</details>

<details>
<summary>Answer 4</summary>

```python
def four():                                            # one question, how many keys in the cache?
    defaults, known = {"page": "1"}, {"room", "sort", "page"}
    def key(query): return urlencode(sorted((k, v) for k, v in parse_qsl(query) if k in known and defaults.get(k) != v))
    asked = ["&".join(p) for p in permutations(["room=2", "sort=price", "page=1", "utm_source=mail"])]
    asked += ["&".join(p) for p in permutations(["room=2", "sort=price"])]
    print("spellings:", len(set(asked)), "| keys after cleaning:", {key(q) for q in asked})
```

```text
$ python3 answers.py 4
spellings: 26 | keys after cleaning: {'room=2&sort=price'}
```

24 orders of four words and 2 of two words make 26 addresses. One key remains. Only drop a word from the key if it never changes the answer.
</details>

The other programs of this page: `wire.py` (bytes), `sums.py` (all sums), `limits.py` (needs Node.js), `leftover.py` (GET with a body), `clients.py` (the same from Node.js) and `views_lab.py` (needs PostgreSQL 17).

# Reference
Mistakes, sums, words and sources, for looking up.

<a id="rf-30"></a>
## `RF-30` Common Mistakes
<!-- Reference | Look it up | Which beliefs about GET are wrong, and why -->
| What people say | What's true |
|---|---|
| "Safe means nothing happens on the server" | logs, counters and caches may change. Safe means that the client asked for no change |
| "Safe means secure" | it says nothing about who may see the answer. That needs a check of its own |
| "Nobody sees this link, it's only in the mail" | the mail filter sees it before the person does |
| "The question 'Are you sure?' protects us" | it's a script on the page. Programs that only fetch the address never run it |
| "Behind a login no robot comes" | the accelerator of 2005 sat in the logged-in browser, and loading ahead still does |
| "The address is encrypted, so the key in it is safe" | on the way yes. In history, logs and copies it's readable |
| "A counter in a GET costs nothing" | on one row it held a whole page below a few hundred looks a second ([measured](#st-17)) |
| "GET has no body, HTTP forbids it" | it's allowed and has no defined meaning, and that's worse |
| "With POST we're protected" | from programs that only look. Not from forged forms and not from repeats |

<a id="rf-31"></a>
## `RF-31` Formulas
<!-- Reference |  | The sums of this page in one table -->
| Question | Formula | Here |
|---|---|---|
| Time until a slow GET fails | servers × waiting time | 6 × 10 s = 60 s |
| Work for nobody | copies × work | 6 × 25 s = 150 s |
| Repeats over several layers | tries to the power of layers | 3³ = 27 |
| Wrong 404 after a write | delay of the copy − way of the browser | 200 − 80 = 120 ms |
| Ids that fit into an address | (limit − fixed bytes + 1) / bytes per id with comma | (8,000 − 23 + 1) / 4 = 1,994 |
| Addresses for one question | (number of words)! | 4! = 24 |
| Sales from two receipts | difference / days | 166 / 4 = 41.5 |

<a id="rf-32"></a>
## `RF-32` Glossary
<!-- Reference |  | Terms with an everyday image -->
| Term | Meaning | Everyday image |
|---|---|---|
| Safe | who asks wants no change | looking at a vase |
| Idempotent | many times has the intended effect of once | pressing the button of an elevator again |
| Cacheable | a copy may answer | the photo in the window |
| Path and query | the parts of the address behind the name of the site | the address on an envelope, readable by every mail carrier |
| Prefetch | loading before the click | a waiter who brings the coffee before you order |
| Crawler | a program that opens links and the links behind them | a man who opens every card |
| Referer | the header that says from which page a visitor comes | "Who sent you?" |
| Replica | a copy of the database for reading | the board that's copied from the desk |
| Sparse fields | only the named fields come back | asking for the total, not the whole bill |
| Expansion | a linked object comes along | the bill with the menu attached |
| Enumeration | trying numbers one after the other | trying every door in a hallway |
| 414, 431 | address too long, headers too long | the envelope doesn't fit through the slot |

<a id="rf-33"></a>
## `RF-33` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9110, *HTTP Semantics*, sections 4.2.4, 9.2.1, 9.2.2, 9.3.1, 15.5.5, 15.5.11, 17.9, 2022 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r2"></a>2 | Chromium 159.0.8154.113, `net/http/http_network_transaction.cc`, `HandleIOError` and `ShouldResendRequest` [link](https://raw.githubusercontent.com/chromium/chromium/d5259508ce2741a8a95a777bc5322901f84ffbf2/net/http/http_network_transaction.cc) | `read` |
| <a id="r3"></a>3 | Go 1.27.0, `net/http/transport.go`, `shouldRetryRequest` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/transport.go) | `read` |
| <a id="r4"></a>4 | Go 1.27.0, `net/http/request.go`, `isReplayable` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/request.go) | `read` |
| <a id="r5"></a>5 | NGINX manual, `proxy_next_upstream` [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r6"></a>6 | NGINX 1.30.9, `ngx_http_proxy_module.c`, defaults of `next_upstream` and `next_upstream_tries` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/modules/ngx_http_proxy_module.c) | `read` |
| <a id="r7"></a>7 | Chrome for Developers, "Guide to implementing speculation rules for more complex sites" [link](https://developer.chrome.com/docs/web-platform/implementing-speculation-rules) | `read` |
| <a id="r8"></a>8 | Supabase Docs, "Email templates", section Email prefetching [link](https://supabase.com/docs/guides/auth/auth-email-templates) | `read` |
| <a id="r9"></a>9 | Slack, "Slack Robots" [link](https://api.slack.com/robots) | `read` |
| <a id="r10"></a>10 | NGINX 1.30.9, `ngx_http_log_module.c`, format `combined` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/modules/ngx_http_log_module.c) | `read` |
| <a id="r11"></a>11 | RFC 6750, *OAuth 2.0 Bearer Token Usage*, sections 2.3 and 5.3, 2012 [link](https://www.rfc-editor.org/rfc/rfc6750.txt) | `read` |
| <a id="r12"></a>12 | RFC 9112, *HTTP/1.1*, section 3 Request Line, 2022 [link](https://www.rfc-editor.org/rfc/rfc9112.txt) | `read` |
| <a id="r13"></a>13 | NGINX manual, `large_client_header_buffers` [link](https://nginx.org/en/docs/http/ngx_http_core_module.html) | `read` |
| <a id="r14"></a>14 | Go 1.27.0, `net/http/server.go`, `DefaultMaxHeaderBytes` and `errTooLarge` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/server.go) | `read` |
| <a id="r15"></a>15 | JSON:API 1.1, "Sparse Fieldsets" [link](https://jsonapi.org/format/) | `read` |
| <a id="r16"></a>16 | Stripe Docs, "Expanding responses" [link](https://docs.stripe.com/expand?locale=en-US) | `read` |
| <a id="r17"></a>17 | 37signals, "Google Web Accelerator: Hey, not so fast", Signal vs. Noise, 6 May 2005, with comments [link](https://signalvnoise.com/archives2/google_web_accelerator_hey_not_so_fast_an_alert_for_web_app_designers) | `read` |
| <a id="r18"></a>18 | Google, "What Webmasters Need To Know About Google Web Accelerator", as archived on 7 May 2005 [link](https://web.archive.org/web/20050508000000/http://webaccelerator.google.com/webmasterhelp.html) | `read` |
| <a id="r19"></a>19 | The same page as archived on 18 October 2005, questions 3 and 7 [link](https://web.archive.org/web/20051018000000/http://webaccelerator.google.com/webmasterhelp.html) | `read` |
| <a id="r20"></a>20 | Google, start page of the Web Accelerator, as archived on 14 May 2005 [link](https://web.archive.org/web/20050514000000/http://webaccelerator.google.com/) | `read` |
| <a id="r21"></a>21 | Leyden, "Google puts the brake on Web Accelerator", The Register, 13 May 2005 [link](https://www.theregister.co.uk/2005/05/13/google_accelerator_suspended/) | `read` |
| <a id="r22"></a>22 | Heinemeier Hansson, "Google: Recall, Developers: Improve", Loud Thinking, 7 May 2005 [link](https://dhh.dk/arc/000455.html) | `read` |
| <a id="r23"></a>23 | RFC 8058, *Signaling One-Click Functionality for List Email Headers*, sections 1, 3 and 8, January 2017 [link](https://www.rfc-editor.org/rfc/rfc8058.txt) | `read` |
| <a id="r24"></a>24 | Google, "Email sender guidelines", Gmail Help [link](https://support.google.com/a/answer/81126?hl=en) | `read` |
| <a id="r25"></a>25 | Agarwal, "Web vulnerability affecting shared links", Dropbox Blog, 5 May 2014, with updates to 29 May [link](https://blog.dropbox.com/topics/product/web-vulnerability-affecting-shared-links) | `read` |
| <a id="r26"></a>26 | MDN, "Referrer-Policy header" [link](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy) | `read` |
| <a id="r27"></a>27 | WICG, *Prefetch*, `Sec-Purpose` and refusing by status [link](https://wicg.github.io/nav-speculation/prefetch.html) | `read` |
| <a id="r28"></a>28 | PostgreSQL 17 manual, 13.3 "Explicit Locking", row-level locks [link](https://www.postgresql.org/docs/17/explicit-locking.html) | `read` |
| <a id="r29"></a>29 | PostgreSQL 17 manual, 26.4 "Hot Standby" [link](https://www.postgresql.org/docs/17/hot-standby.html) | `read` |
| <a id="r30"></a>30 | RFC 10008, *The HTTP QUERY Method*, June 2026 [link](https://www.rfc-editor.org/rfc/rfc10008.txt) | `read` |
| <a id="r31"></a>31 | Microsoft, "Complete Safe Links overview for Microsoft Defender for Office 365" [link](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about) | `read` |
| <a id="r32"></a>32 | WHATWG, *HTML*, form control infrastructure, attribute `method` [link](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html) | `read` |
| <a id="r33"></a>33 | The same page as archived on 30 July 2005 [link](https://web.archive.org/web/20050730000000/http://webaccelerator.google.com/webmasterhelp.html) | `read` |
| <a id="r34"></a>34 | NGINX manual, `max_fails` and `fail_timeout` [link](https://nginx.org/en/docs/http/ngx_http_upstream_module.html) | `read` |
| <a id="r35"></a>35 | NGINX 1.30.9, `ngx_http_upstream.c`, `ngx_http_upstream_next`: the test of `next_upstream_timeout`, and the status when no server is live [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_upstream.c) | `read` |
| <a id="r36"></a>36 | MDN, browser-compat-data, `Sec-Purpose`, as of December 2026 [link](https://raw.githubusercontent.com/mdn/browser-compat-data/f1c5d4cde171e9df987240f13bdd915dfe3d0bce/http/headers/Sec-Purpose.json) | `read` |
| <a id="r37"></a>37 | Cloudflare Docs, "Connection limits", request limits [link](https://developers.cloudflare.com/fundamentals/reference/connection-limits/) | `read` |
| <a id="r38"></a>38 | Chromium, "Guidelines for URL Display", URL Length [link](https://raw.githubusercontent.com/chromium/chromium/4a2b414f04665bdf13f7ab4444e6b086f05494ca/docs/security/url_display_guidelines/url_display_guidelines.md) | `read` |
| <a id="r39"></a>39 | Yahoo Sender Hub, "FAQs" [link](https://senders.yahooinc.com/faqs/) | `read` |
| <a id="r40"></a>40 | Yahoo Sender Hub, "Sender Best Practices" [link](https://senders.yahooinc.com/best-practices/) | `read` |
