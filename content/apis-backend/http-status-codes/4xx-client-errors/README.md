<!-- ENG-14.28 | deep | M -->
# 4xx Client Errors
`ENG-14.28` [Backend & APIs](../../README.md) › API Contracts › HTTP Status Codes · about 54 minutes

When a program asks another one for something and the answer is no, the no has a number. The numbers from 400 to 499 say: you, the caller, have to do something before this can work. Which number it is decides what that is: log in, fix the request, look again, wait, or give up. After this page you can choose the right number for every no of your own service, keep strangers from learning what isn't theirs, write a client that does the right thing after each one, and tell at night whether one customer is broken or your own release.

**Needs**: [Headers](../../http-messages/headers/README.md). **Leads to**: [Problem Details (RFC 9457)](../problem-details/README.md), [429 & Retry-After](../../rate-limiting/429-retry-after/README.md), [5xx Server Errors](../5xx-server-errors/README.md), [Broken Access Control](../../../security/web-vulnerabilities/broken-access-control/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 7 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Parcel Counter at the Station</a></td><td>Why nine people who hear "no" have to do nine different things</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Curious Neighbor</a></td><td>How an honest no gives away a secret</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Kiosk to Web Shop</a></td><td>Which part of a web shop is the slip, the counter and the no</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Reading a Code -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reading a Code</h3>
    <h8>The first digit, then the action</h8></td>
    <td nowrap><code>SC-04</code></td><td><a href="#sc-04">Status Classes & Client Reactions</a></td><td>What a program does after each of the numbers</td></tr>
    <!-- Identity & Visibility -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Identity & Visibility</h3>
    <h8>Who asks, and what they may know</h8></td>
    <td nowrap><code>IV-05</code></td><td><a href="#iv-05">401 vs 403</a></td><td>No proof of identity against not enough rights</td></tr>
    <tr><td nowrap><code>IV-06</code></td><td><a href="#iv-06">403 vs 404</a></td><td>When admitting that an order exists is already a leak</td></tr>
    <tr><td nowrap><code>IV-07</code></td><td><a href="#iv-07">404 vs 410</a></td><td>What a crawler and a sync job do differently after each</td></tr>
    <!-- Content & Format -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Content & Format</h3>
    <h8>What was on the slip</h8></td>
    <td nowrap><code>CT-08</code></td><td><a href="#ct-08">400 vs 422</a></td><td>Broken syntax against a valid order nobody can ship</td></tr>
    <tr><td nowrap><code>CT-09</code></td><td><a href="#ct-09">Method, Format & Size (405, 406, 413 to 415, 431)</a></td><td>Six refusals that the server can give before it reads the body</td></tr>
    <!-- State & Timing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>State & Timing</h3>
    <h8>The slip was fine, the shelf wasn't</h8></td>
    <td nowrap><code>ST-10</code></td><td><a href="#st-10">409, 412 & 428</a></td><td>State conflict, stale version, or no version at all</td></tr>
    <tr><td nowrap><code>ST-11</code></td><td><a href="#st-11">408, 425 & 429</a></td><td>The three that may be sent again, and how soon</td></tr>
    <tr><td nowrap><code>ST-12</code></td><td><a href="#st-12">Rare 4xx Codes</a></td><td>Payment, courts, wrong connections and a teapot</td></tr>
    <!-- Error Policy -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Error Policy</h3>
    <h8>Beyond three digits</h8></td>
    <td nowrap><code>EP-13</code></td><td><a href="#ep-13">Status vs Error Code</a></td><td>Where the status ends and your own error code begins</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 18 minutes</td></tr>
    <!-- Order of Checks -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Order of Checks</h3>
    <h8>One request, eleven questions</h8></td>
    <td nowrap><code>CO-14</code></td><td><a href="#co-14">Check Order in Slow Motion</a></td><td>How one good request passes all checks, and why they stand in this order</td></tr>
    <tr><td nowrap><code>CO-15</code></td><td><a href="#co-15">Existence & Timing Leaks</a></td><td>What a stranger learns if two checks change places</td></tr>
    <!-- In the Wild -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>In the Wild</h3>
    <h8>Real answers, real programs</h8></td>
    <td nowrap><code>WR-16</code></td><td><a href="#wr-16">GitHub's 401, 404, 422 & 451 on the Wire</a></td><td>What a large public API really sends, and where it departs from the standard</td></tr>
    <tr><td nowrap><code>WR-17</code></td><td><a href="#wr-17">Client Libraries & 4xx</a></td><td>What real programs do after the same number, and why a wrong one sends them elsewhere</td></tr>
    <!-- Running It -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Running It</h3>
    <h8>Codes in production</h8></td>
    <td nowrap><code>OP-18</code></td><td><a href="#op-18">Status Code Stability</a></td><td>Why a more correct code can break a client that worked for years</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it cost to use the wrong number</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">crates.io & the 200 That Meant No</a></td><td>How a package registry needed years to say 400</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Googlebot & the 404 as a Brake</a></td><td>How sites that wanted a slower crawler told it that they were gone</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">451, a Number for a Reason</a></td><td>Why a court's no got its own number, and what GitHub sends today</td></tr>
    <!-- Running It -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Running It</h3></td>
    <td nowrap><code>OP-22</code></td><td><a href="#op-22">4xx Monitoring</a></td><td>How to tell one broken integration from your own bad release</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A kiosk in four steps</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Counter & Client</a></td><td>Eight checks in a row, and a client with five reactions</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It: What the Stranger Sees</a></td><td>Swap two checks, then keep the words and lose the secret by the clock</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four exercises, from choosing a code to an alarm that's fooled</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">Decision Table</a></td><td>From what went wrong to code, header and reaction</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Common Mistakes</a></td><td>Which beliefs about 4xx are wrong, and why</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Glossary</a></td><td>Terms with their place at the kiosk</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A parcel counter at a railway station. No computer needed.

<a id="id-01"></a>
## `ID-01` Parcel Counter at the Station
<!-- The Idea | A scene | Why nine people who hear "no" have to do nine different things -->
Mr. Pham runs a kiosk at a railway station. Behind the newspapers he keeps parcels for people who weren't at home. Whoever shows the slip from their mailbox and an ID with the same name gets the parcel. On the slip they can also choose a day on which it's brought to their home.

This morning nine people leave without one. Mr. Pham has done nothing wrong, his shelves are in order, and still nobody gets a parcel. Each time the reason lies on the other side of the counter.

![Nine small pictures. Each shows a person at the counter, what Mr. Pham says, and what the person does next: fetch an ID, ask for a note, check the number, stop coming, bring a whole slip, pick another day, call home, print a new slip, wait](./figures/nine-people.svg)
*Figure 1: Nine times no, and nine different things to do next. Read the last line of each picture: that's what the answer is for.*

Imagine that he said only "no" to all of them. Paul would come back with the same torn slip. Ida would come back tomorrow, and the day after, for a parcel that left on Monday. And Timo, who asks every ten seconds, would ask 30 times in the next five minutes.

So a good no doesn't explain what's wrong with the kiosk's day. **It tells the person what to do next.** If you look closely, there are only five things:

- **Show who you are**: the man without paper.
- **Repair what you brought**: Paul, Greta, who wanted her parcel brought home on February 30, and Lotte if she finds her wrong digit.
- **Look again, because something has changed**: Omar and Nele.
- **Wait**: Timo.
- **Stop asking**: Ida. And Ruben too, until his neighbor has written him a note.

<a id="id-02"></a>
## `ID-02` Curious Neighbor
<!-- The Idea |  | How an honest no gives away a secret -->
Parcel 7Q2 on shelf 8 is for Mrs. Duarte. In the afternoon a neighbor comes by. He has no slip. He only asks, very friendly, if there's something for her.

![Three pictures. The neighbor asks if there's anything for Mrs. Duarte. Mr. Pham says yes, but not for you. The neighbor writes into his notebook that a parcel is waiting for her](./figures/neighbor.svg)
*Figure 2: Mr. Pham kept the parcel and gave away the news. The neighbor didn't want more than that.*

With "yes, but not for you" the neighbor knows that a parcel is waiting, so probably nobody has been at home. For a box of tea that's gossip. For a parcel from a clinic or a lawyer it's worse.

The cure is a sentence that's the same on both days:

![Three pictures. A parcel lies on shelf 8, and Mr. Pham says nothing here for you. On another day the shelf is empty, and he says the same words just as fast. The neighbor's notebook has a question mark](./figures/neighbor-cure.svg)
*Figure 3: "Nothing here for you" is true on both days, so it says nothing about the shelf.*

It has to be the same in every way. If Mr. Pham first walked to the shelf, looked, and then said it, the neighbor would only have to count the seconds.

But why did Ruben this morning hear "this parcel isn't yours"? He also asked for 7Q2, and he isn't Mrs. Duarte either. The difference is in his hand: he had her slip. He already knew about the parcel, so the honest answer told him nothing new, and it helped him: now he knows that a note from her is enough.

![A wall of small metal doors in an old post office, each with a number and a lock, none with a name](./figures/post-office-boxes.jpg)
*Figure 4: A wall that says "nothing here for you" to everybody without a key. The doors have numbers and no names, so a stranger can't tell which box is whose. Photo: Frank Schulenburg, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:PO_boxes_at_the_historic_Chico_Post_Office_%282024%29-L1005460.jpg). Scaled down.*

<a id="id-03"></a>
## `ID-03` From Kiosk to Web Shop
<!-- The Idea |  | Which part of a web shop is the slip, the counter and the no -->
Web shops have such counters too. An app on a phone sends a slip over the internet, and a program in a data center looks at it. That program can't frown or point at the slip. So each answer begins with a number of three digits. If it begins with a 2, all is well. If it begins with a **4**, the caller has to do something. If it begins with a 5, the kiosk itself has a problem.

![Mrs. Duarte, Ruben and the neighbor each send a request with a key to Orchard, which is Mr. Pham's counter. Behind it is a store with the orders, the shelves](./figures/web-shop.svg)
*Figure 5: The same three people at a computer's counter. The key says who's asking, and nobody but the counter sees the shelves.*

| Word | At the kiosk | In plain words |
|---|---|---|
| **Client** | the person in front of the counter | the program that asks |
| **Server** | Mr. Pham | the program that answers |
| **Request** | the slip | one question from a client to a server |
| **API** | the counter with its rules | the way in for programs, as a shop door is the way in for people |
| **Key** | the ID card | a secret text that shows who's asking |
| **Status code** | the kind of no | three digits at the start of each answer |
| **4xx** | "you have to do something" | any status code from 400 to 499 |
| **5xx** | "our shelf fell over" | the server failed. The same request may work later |

**Where the picture stops being true.** Mr. Pham sees a face and hears a voice, and he explains until it's understood. A program sees a number and a few words that its programmer thought of months ago. And people get tired of asking. A program that wasn't told to stop can ask the same wrong question a hundred times a second, all night.

**Where you've met it.** "Page not found" on a website is the 404. "Please log in again" in an app often begins with a 401. And if a site told you that you've tried too often, it was probably a 429.

**In one breath**: when a program is told no, the first digit says whose turn it is, and a 4 means it's the caller's. The other two digits say what the caller has to do: show who it is, repair the question, look again, wait, or stop asking. And to a stranger a good counter says the same no whether the thing exists or not.

Which numbers are there, and which one belongs to which no?

# Level 2: How it works
The kiosk grows: 4,000 slips a second instead of one a minute, and the people at the counter are programs. Mr. Pham's counter is now **Orchard**, a fictional API for online shops.

| Word | Meaning |
|---|---|
| **HTTP** | the language of the web: a request, and an answer that begins with a status code |
| **Method** | the first word of a request: `GET` reads, `POST` creates, `PATCH` changes a part, `DELETE` removes |
| **Path** | the address of the thing, such as `/v1/orders/ord_7Q2M9KX4` |
| **Header field** | one line about the message, name and value: `Retry-After: 5` |
| **Body** | the content, after the headers |
| **JSON** | a way to write data as text: `{"date":"2027-02-27"}` |
| **Token** | the key: a long secret text in the header `Authorization` |
| **Version, `ETag`** | a number that changes with each change of the thing. The server sends it as `ETag: "8"` |
| **`If-Match`** | a condition in a request: "only if the version is still this one" |
| **Gateway** | the entrance of a company's servers, a program that looks at every request first |
| **Integration** | a program of another company that calls the API |
| **Cache** | a place that keeps copies of answers and hands them out again |

One request goes this way:

1. The client sends method, path, headers and body.
2. The gateway checks size, key and pace.
3. The **order service**, the program behind the gateway, looks for the order, checks what the key may do, and then reads the body.
4. The first check that says no ends the way. Its code goes back, and the later checks never see the request.
5. The client reads the number and decides what to do.

![Four callers send a PATCH to Orchard, once for an order that exists and once for one that never did. Without a key 401 both times, the stranger 404 both times, Ruben 403 and 404, Mrs. Duarte 200 and 404](./figures/four-views.svg)
*Figure 6: The same request from four callers, for a real order and for an invented number. The first two can't tell the orders apart. Ruben can, and he may: it's the order of his own shop.*

## Reference order
| Parameter | Value | Origin |
|---|---|---|
| The order | `ord_7Q2M9KX4` of Mrs. Duarte's teapot shop, parcel 7Q2 of Level 1 | set |
| The request | `PATCH /v1/orders/ord_7Q2M9KX4/delivery`, a new delivery date | set |
| Version of the delivery sheet | `"8"`, it was `"7"` this morning. Shelves 7 and 8 of Level 1 | set |
| Requests | 4,000/s = 240,000 a minute, from 12,000 integrations | set, calc |
| Usual 4xx | 1 % of them = 2,400 a minute | set, calc |
| Limit | 100 requests/s for each key | set |
| Way from the client to Orchard | 40 ms, and 40 ms back | set |
| Time in Orchard | 5 ms, of it 0.6 ms for one question to the database | set |
| New errors in an incident | 3,600 a minute = 60/s | set, calc |
| Clients that compare a code exactly, `== 400` | 1 in 100 of the integrations | set |
| Where it fails | two checks in the wrong order, or a no that comes 40 ms later | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

Everybody from Level 1 is now a program, and they all want the same thing: to choose another delivery day. Only Timo just reads. Mrs. Duarte has opened a teapot shop, and the orders are the shop's. Lotte, Ida, Paul, Greta, Omar and Nele work with its full key, so only their mistakes differ. Ida and Omar ask for two other orders of the shop, whose parcels are gone.

| Who | What's wrong with the request | Answer |
|---|---|---|
| the man without paper | no key | `401` |
| Ruben | a key of Mrs. Duarte's shop that may only read | `403` |
| Lotte | types `ord_7Q2M9KX5`, which never existed | `404` |
| Ida | the parcel of that order was sent back to the sender | `410` |
| Paul | the body breaks off: `{"date":"2027-0` | `400` |
| Greta | a perfect body with the date `2027-02-30` | `422` |
| Omar | the parcel of that order was collected two minutes ago | `409` |
| Nele | says `If-Match: "7"`, and the sheet is at `"8"` | `412` |
| Timo | asks more often than he may | `429` |
| the curious neighbor | a key of another shop | `404` |

<a id="sc-04"></a>
## `SC-04` Status Classes & Client Reactions
<!-- Reading a Code | The first digit, then the action | What a program does after each of the numbers -->
The first digit says whose turn it is. The HTTP standard asks every client to understand it, even if it has never seen the exact number: an unknown `471` has to be treated like `400` [[1]](#r1). So a client needs only a few branches.

```mermaid
flowchart LR
    A["Answer 4xx"]
    A -- "401" --> L["Log in once,<br/>then ask again"]
    A -- "408, 421, 425, 429" --> W["Send it again, later or<br/>on a new connection"]
    A -- "409, 412, 428" --> R["Reload, look,<br/>then decide"]
    A -- "403, 404, 410, 451" --> G["Give up and<br/>tell somebody"]
    A -- "400, 422, any other" --> F["Fix: a person<br/>or a programmer"]
```
*Figure 7: Five reactions are enough for all codes. The last branch also takes numbers that don't exist yet.*

- **Repeating the same request is right only in the second branch**, which this page calls "wait", after the commonest of them. After a login or a reload it's no longer the same request. (One kind of 409 is an exception, see [ST-10](#st-10).) For 403 the standard says it outright: don't repeat automatically with the same credentials [[1]](#r1).
- **Against 5xx**: there the request may be fine, and a repetition may work. A 4xx sent instead of a 5xx makes clients give up on a problem that would have been over in a minute. A 5xx sent instead of a 4xx makes them hammer you with a request that can never work. The server's side of it is [5xx Server Errors](../5xx-server-errors/README.md).
- **Each reaction happens once or a few times, never forever.** A new key that's refused again won't get better the third time.

Sources: [[1]](#r1)

<a id="iv-05"></a>
## `IV-05` 401 vs 403
<!-- Identity & Visibility | Who asks, and what they may know | No proof of identity against not enough rights -->
"Who are you?" and "I know who you are, and no" are two answers. The man without paper can help himself. Ruben can't, whatever ID he fetches.

| | `401 Unauthorized` | `403 Forbidden` |
|---|---|---|
| Says | no valid key: none, a wrong one, or one that has run out | the key is good and isn't enough |
| Client | gets a new key, tries **once** more | stops. A person has to ask for the right |
| Must contain | `WWW-Authenticate`, which names the way to log in | nothing, a reason helps |
| At the kiosk | "who are you?" | "I know you, but this isn't yours" |

The names are a trap: `Unauthorized` is about who you are, which engineers call **authentication**. What you may do is **authorization**, and that's `Forbidden`.

For tokens the rules are finer [[2]](#r2). Without a key the server only says which kind it wants. If a key came and is bad, it adds the reason, so that the client knows that a new one is worth a try:

```text
HTTP/1.1 401 Unauthorized                                 HTTP/1.1 403 Forbidden
WWW-Authenticate: Bearer realm="orchard",                 WWW-Authenticate: Bearer realm="orchard",
                  error="invalid_token"                                     error="insufficient_scope", scope="orders:write"
```

`Bearer` is the kind of key: whoever carries it may use it, like a cinema ticket. `realm` names the area that the key is for, and `scope` the right that was missing.

Without that difference a client logs in again after a 403, gets a perfect new key with the same small rights, and is refused again.

Sources: [[1]](#r1)[[2]](#r2)

<a id="iv-06"></a>
## `IV-06` 403 vs 404
<!-- Identity & Visibility |  | When admitting that an order exists is already a leak -->
"This order isn't yours" is an answer to the question "does this order exist?". The curious neighbor gets it for free. The standard allows a server to hide the thing and answer `404` instead [[1]](#r1).

The rule is the slip in Ruben's hand: **`403` for a caller who may know that the thing exists, `404` for everybody else.**

| Caller | May know about it? | Answer |
|---|---|---|
| Ruben, key of the same shop, may only read | yes, he can read it | `403` |
| a key of another shop | no | `404`, the same as for an order that never existed |
| no key at all | no | `401`, before anybody looks for the order |

How much does it matter? That depends on what can be guessed. An order number of Orchard has 8 random characters out of 32. That makes 32⁸ = 1.1 trillion possible numbers. After ten years with 2 million orders a day, 7.3 billion of them are taken, 0.66 % (**calc**, [order.py](./order.py)). A stranger who tries 100 a second hits 57,364 real ones a day, and each hit says only "some shop has this order". But `/customers/ana@example.com` or `/repos/acme/secret-merger` can be guessed, and then the "yes, but not for you" *is* the secret.

- **What it costs**: support. A customer with the wrong key reads "no such order", sees the order on the screen, and calls. So write the possible cause into the text of every `404`: "No such order, or your key can't see it." It's the same text in both cases, so it leaks nothing.
- **The other way round** also hides something. Amazon's storage service S3 answers `403` for a missing file if your key may not list the folder, and `404` if it may [[3]](#r3). Then the programmer with a typing error looks for the mistake in the rights.

Sources: [[1]](#r1)[[3]](#r3)

<a id="iv-07"></a>
## `IV-07` 404 vs 410
<!-- Identity & Visibility |  | What a crawler and a sync job do differently after each -->
Lotte's number may be right tomorrow. Ida's parcel won't come back. `404` says "not here, and I don't say if that's for now or for good". `410 Gone` says "it was here, and it's likely gone for good" [[1]](#r1).

![A hall full of parcels, wooden crates and car tires, stacked on tables and on the floor](./figures/dead-letter-office.jpg)
*Figure 8: Where parcels ended that could neither be delivered nor returned: a dead letter office, probably in Washington, D.C., on September 22, 1922. The sender only knew that nothing had arrived. A 410 is the note that was missing. Photo: Library of Congress, author unknown, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Dead_letter_office_large.jpg). Scaled down.*

- **To say 410 you have to remember.** Orchard keeps the row of the ended delivery with a mark, a **tombstone**. If the row is deleted, only 404 is left. The standard doesn't oblige anybody to keep the mark for any length of time.
- **Who gains from it**: programs that keep lists. A job that copies orders into another system can delete its copy after a 410, but after a 404 it should first ask whether the path or the key was wrong. Google's crawler treats both alike [[4]](#r4).
- **A stranger gets no 410.** "It was here" is news as well. Ida gets it because the order belongs to her shop.
- **Both can be cached**: a box on the way may keep the answer and give it to the next one who asks. It may do that even if the server says nothing about it [[1]](#r1). Cloudflare, for example, keeps a 404 or a 410 for a static file, such as a picture, for 3 minutes by default, if the answer has no lifetime of its own [[5]](#r5). Ask for the photo of a new product one second before it's uploaded, and it can stay "not found" for 3 minutes. Send `Cache-Control: no-store`, "keep no copy", with a 404 that may soon be wrong. Requests with an `Authorization` header are safer: a shared cache may keep their answers only if the server allows it [[6]](#r6).

Sources: [[1]](#r1)[[4]](#r4)[[5]](#r5)[[6]](#r6)

<a id="ct-08"></a>
## `CT-08` 400 vs 422
<!-- Content & Format | What was on the slip | Broken syntax against a valid order nobody can ship -->
Paul's slip can't be read. Greta's can be read perfectly, and says February 30. The first is a mistake of the program that wrote the slip. The second is often a mistake of the person who filled it in.

| | `400 Bad Request` | `422 Unprocessable Content` |
|---|---|---|
| Body | `{"date":"2027-0` | `{"date":"2027-02-30"}` |
| Says | I can't read this | I can read it, and it can't be done |
| Who fixes it | the programmer | often the user: show the text next to the field |
| Useful content | where the reading stopped | a list with every wrong field, not only the first |

- **The line is soft.** By the standard a server may use 400 for anything that looks like the client's mistake [[1]](#r1). Stripe answers a missing field with 400 [[7]](#r7), GitHub with 422 [[8]](#r8). Both are fine. Choose one line, write it down, and never move it ([OP-18](#op-18)).
- **422 isn't "try again".** The same body will be refused tomorrow.
- **Where it isn't enough**: whether a date is a holiday or the street exists is still 422. Whether the parcel is *still here* depends on the state and not on the body. That's a 409.

Sources: [[1]](#r1)[[7]](#r7)[[8]](#r8)

<a id="ct-09"></a>
## `CT-09` Method, Format & Size (405, 406, 413 to 415, 431)
<!-- Content & Format |  | Six refusals that the server can give before it reads the body -->
Some slips are refused at a glance: the wrong form, the wrong language, a slip as large as a poster. All these codes can be decided from the first lines of the request.

| Code | Says | Answer should contain | Who usually sends it |
|---|---|---|---|
| `405 Method Not Allowed` | this path exists, but not this method | `Allow: GET, PATCH`, required | the service |
| `406 Not Acceptable` | I can't write the format that you want to read (`Accept`) | the formats that exist | the service, rarely: many send JSON anyway |
| `415 Unsupported Media Type` | I can't read the format that you've sent | `Accept: application/json` | the service |
| `413 Content Too Large` | the body is too large | the limit | the first box on the way |
| `414 URI Too Long` | the address is too long | the limit | the first box on the way |
| `431 Request Header Fields Too Large` | the headers are too large | the name of the field | the first box on the way |

The first box decides, and its default is often not the one you had in mind. NGINX, a program that many companies use as their gateway, refuses bodies above 1 MB with 413 until somebody changes its setting `client_max_body_size` [[9]](#r9). So the order service never sees the 3 MB photo, its log is empty, and the customer has an error that nobody can find. **Look at the box in front first, if a 4xx isn't in your own log.**

A missing `405` also sends people looking in the wrong place: GitHub answers a wrong method with 404 and says so in its documentation [[8]](#r8).

Sources: [[1]](#r1)[[8]](#r8)[[9]](#r9)[[10]](#r10)

<a id="st-10"></a>
## `ST-10` 409, 412 & 428
<!-- State & Timing | The slip was fine, the shelf wasn't | State conflict, stale version, or no version at all -->
Omar and Nele did nothing wrong. While they were on their way, the world changed. Their programs have to look again.

| Code | Kiosk | Cause | Client |
|---|---|---|---|
| `412 Precondition Failed` | "shelf 7? your slip is old" | the condition `If-Match: "7"` isn't true, the version is `"8"` | loads the new sheet, puts its change onto it, asks again |
| `409 Conflict` | "your wife took it two minutes ago" | the order's state doesn't allow this, not even with the newest version | loads the order, and tells the person if it's over |
| `428 Precondition Required` | "which shelf? please write it down" | the server insists on a condition, and there was none | loads the sheet, sends its version along |

- **412 protects from the lost update**: two people change the same sheet, and the second one wipes out the first. How that happens, step by step, is in [REST](../../request-response-styles/rest/README.md).
- **A reload isn't a repetition.** A program that takes the new version and sends its old change again without looking has switched off the protection.
- **Omar gets 409 only because his version is current.** His program read the sheet after the parcel was collected and never looked at the state. With an old version he'd get 412 first, reload, and learn it there.
- **409 has two meanings, and they need opposite reactions.** "The parcel was collected" is final. "The first payment with this key is still running" means: ask again soon ([Idempotency](../../correctness-patterns/idempotency/README.md)). The number can't tell them apart, so the body has to ([EP-13](#ep-13)).

Sources: [[1]](#r1)[[10]](#r10)

<a id="st-11"></a>
## `ST-11` 408, 425 & 429
<!-- State & Timing |  | The three that may be sent again, and how soon -->
Timo's request was fine, only its moment was bad. After these three the same request can simply be sent again. Two others belong to them now and then: the rare 421 ([ST-12](#st-12)), and the 409 that says the first try is still running.

| Code | Says | When to repeat |
|---|---|---|
| `408 Request Timeout` | your request didn't arrive completely in time | at once, on a new connection |
| `425 Too Early` | your request came in the first packet of a resumed connection, where an attacker could copy it and send it again | after both sides have finished opening the connection [[11]](#r11) |
| `429 Too Many Requests` | you ask too often | after `Retry-After`, in seconds or as a date |

Mr. Pham's "come back in five minutes" is `Retry-After: 300`, because the header counts seconds. The header is optional [[10]](#r10), so a client needs a plan without it: wait, and double the wait each time. If a thousand clients were refused in the same second, they shouldn't come back in the same second, so each adds a random part. How to count, and which limit is fair, is the subject of [429 & Retry-After](../../rate-limiting/429-retry-after/README.md) and [Token Bucket](../../rate-limiting/token-bucket/README.md).

How often to try and when to stop is the subject of [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md).

**With a POST that costs money, use an [idempotency key](../../correctness-patterns/idempotency/README.md) for every repetition**: a name that the client gives to the request and sends along each time, so that the server can recognize it and do the work once.

Sources: [[1]](#r1)[[10]](#r10)[[11]](#r11)

<a id="st-12"></a>
## `ST-12` Rare 4xx Codes
<!-- State & Timing |  | Payment, courts, wrong connections and a teapot -->
You'll choose one of these perhaps once a year, but you'll meet them.

| Code | Says | Note |
|---|---|---|
| `402 Payment Required` | the payment failed | the standard only reserves it "for future use" [[1]](#r1). Stripe uses it for a request that was valid and failed, such as a declined card [[7]](#r7), and so does Orchard |
| `407 Proxy Authentication Required` | log in to the proxy in between | like 401, for a box on the way |
| `411 Length Required` | say how long the body is | |
| `416 Range Not Satisfiable` | the file has no such part | after a broken download that continues at the wrong place |
| `417 Expectation Failed` | I can't do what your `Expect` field asks | |
| `418` | "I'm a teapot" | a joke of April 1, 1998 [[25]](#r25), used so often that the number is now reserved and can't be given to anything else [[1]](#r1). Not for Mrs. Duarte's teapots |
| `421 Misdirected Request` | right request, wrong server | a browser may use one open connection for two website names, if the server has shown a proof (a certificate) for both. This server doesn't serve the other name. Send it again on a new connection |
| `424 Failed Dependency` | something else had to work first and failed | from WebDAV, an extension of HTTP for editing files. Stripe uses it for an outside partner that failed [[7]](#r7) |
| `426 Upgrade Required` | speak a newer protocol | names it in `Upgrade` |
| `451 Unavailable For Legal Reasons` | a legal demand forbids it | [RC-21](#rc-21) tells where the number comes from |

Sources: [[1]](#r1)[[7]](#r7)[[25]](#r25)

<a id="ep-13"></a>
## `EP-13` Status vs Error Code
<!-- Error Policy | Beyond three digits | Where the status ends and your own error code begins -->
Three digits can't say "February has no 30th day". They're for programs that know nothing about orders: caches, libraries, monitors. For the program that knows orders, the reason stands in the body. The header `Content-Type` says that this body is an error in a standard form.

```text
HTTP/1.1 422 Unprocessable Content
Content-Type: application/problem+json

{"type":"https://api.orchard.example/problems/no-such-date",      <- a program compares this
 "title":"This day doesn't exist",                                <- a person reads this
 "status":422,
 "errors":[{"pointer":"/date","detail":"2027-02-30 isn't a day of the calendar"}]}
```

- **The number picks the reaction, the `type` picks the case.** A client that knows `no-such-date` can mark the field. One that doesn't know it still sees 422 and knows: fix.
- **Never let clients read the sentence.** Somebody will correct its spelling one day, and every program that compared it breaks.
- **Don't invent status codes.** Mark Nottingham, an editor of the HTTP standard, calls it a mistake to press an application's own meanings into the shared numbers [[12]](#r12). "404 means out of stock" is wrong for every cache in between.
- **Don't say 200 with an error inside.** Then every helper on the way sees a success. [RC-19](#rc-19) shows how long it can take to undo that.

The format is a standard of its own: [Problem Details](../problem-details/README.md).

Sources: [[12]](#r12)

You know which no belongs to which mistake. But a request can have three mistakes at once. Which no comes first, and what does the order give away?

# Level 3: Under the hood
Each no comes out of one check, and the checks stand in a row. Their order decides what a refusal costs, and what a stranger learns.

<a id="co-14"></a>
## `CO-14` Check Order in Slow Motion
<!-- Order of Checks | One request, eleven questions | How one good request passes all checks, and why they stand in this order -->
Mrs. Duarte's program sends a request without a mistake: her key, the right order, `If-Match: "8"`, February 27. It has to pass every check, so we can stand at each one and see who was sent home there.

![Slow motion in eleven steps. The request leaves Mrs. Duarte's program, passes size, key and pace in the gateway, then path, existence, rights, format, version, syntax, meaning and state in the order service, and the answer 200 comes back after 85 ms](./figures/check-order.svg)
*Figure 9: The cheap questions come first, the ones that need the order later, and the only one that changes something last. The times are set, computed by order.py.*

The same way as a table, with the clock of the caller:

```text
$ python3 order.py
caller's clock  check                          its codes      who went home here
    0.00 ms     the request leaves, 40 ms of way
   40.02 ms     size of the head and the body  413, 414, 431  -
   40.12 ms     who is asking                  401            the man without paper
   40.32 ms     how often                      429            Timo
   40.82 ms     on to the order service
   40.83 ms     path and method                404, 405       -
   41.43 ms     exists for this shop           404, 410       Lotte, the curious neighbor, Ida
   41.44 ms     rights of the key              403            Ruben
   41.45 ms     format of the body             415            -
   41.46 ms     version                        428, 412       Nele
   41.49 ms     syntax of the body             400            Paul
   41.51 ms     meaning of the body            422            Greta
   44.50 ms     state, and write               409            Omar
   45.00 ms     back to the gateway
   85.00 ms     the answer is there

...
```

A refusal ends the way at once. Paul's 400 is decided 41.49 ms after the start on the caller's clock. The answer still has to go back: 0.5 ms to the gateway and 40 ms to him. So a 401 is there after 80.6 ms and Paul's 400 after 82.0 ms (**calc**). One answer hardly shows the difference, but somebody who asks many times can measure it ([CO-15](#co-15)). And everybody can see the order in the *code*, if a request has two mistakes. A request without a key and with a torn body gets 401, not 400.

**calc**: 40 + 5 + 40 = 85 ms for the good request, and 5 ms is the sum of the thirteen durations in the program.

**Why this order?** Mr. Pham doesn't look for a parcel before he has seen an ID. It saves him walks, and it keeps him from saying too much. The same two reasons, cost and silence, sort the checks of a server.

| Rule | Because |
|---|---|
| Size before everything | a 5 GB body must not fill the memory while you check a key. A body that comes in pieces, without a length, is counted while it arrives |
| Identity before the database | a key that's checked by computing alone costs 0.1 ms in the gateway. With the order looked up first, 10,000 requests a second with a wrong key are 10,000 extra questions a second for the database, and 10,000 × 0.6 ms = 6 of them are open at every moment (**calc**) |
| Pace after identity | the limit belongs to a key. A second, coarser limit for each internet address stands *before* identity, or somebody can try keys as fast as they like |
| Existence and owner in one question | [the next topic](#co-15) |
| Rights before everything that speaks about the order | "sheet has changed" and "already collected" are news about it |
| Version before the body | the standard says so: conditions are checked after the normal checks and just before the body is processed [[1]](#r1) |
| Meaning before state, and state last | state can change until the last moment, so it's checked in the same transaction that writes. In Orchard it's a part of the action, and conditions come before the action. So Omar with an old version would get 412 and not 409 |

- **If a request has an old version *and* a date that doesn't exist**, it gets 412. That's useful: Nele will look at the new sheet anyway, and perhaps the date is no longer her problem.
- **Conditions don't rescue a refused request.** If the answer without the condition would be 401 or 404, the server has to ignore `If-Match` [[1]](#r1). So a 412 always says: the thing exists, and you may touch it. That's why a stranger must never see one.
- **The version is compared twice.** The check at 41.46 ms only saves work. Between it and the write somebody else can be faster, so the write itself says `WHERE version = 8`, and 0 changed rows are a 412 too.

Sources: [[1]](#r1)

<a id="co-15"></a>
## `CO-15` Existence & Timing Leaks
<!-- Order of Checks |  | What a stranger learns if two checks change places -->
A program that finds the order first and asks for the owner later is easy to write and looks right. Every test with two customers passes: the stranger never gets the order. But look at the codes from his side.

![A table of answers to a stranger for four orders. With the shop in the question all four are 404. With the owner checked later, 403, 403, 410, 404. With the owner at the very end, 403, 409, 410, 404](./figures/stranger-view.svg)
*Figure 10: Four orders, seen by the curious neighbor. In the first row he learns nothing. In the last one he can follow the life of somebody else's parcel. Here he knows the current version of each sheet. Output of step3.py.*

In the last row he has never seen a single byte of the order, and he knows whether it's waiting, collected or sent back. The version doesn't protect it: with a wrong one he gets a 412, which already says that the order exists, and versions are small numbers that can be tried. The cure isn't a better sentence but a better question to the database:

```sql
SELECT shop_id, state, version, delivery_date FROM deliveries WHERE order_id = $1;           -- then compare the owner
SELECT state, version, delivery_date FROM deliveries WHERE order_id = $1 AND shop_id = $2;   -- no row: 404. That's all
```

The second one can't be forgotten halfway: without the right shop there's no row, so there's nothing to leak. An index on `(shop_id, order_id)` finds nothing in both cases, for a strange order and for an invented one, so the work is the same too.

**Then the seconds that the neighbor counts.** If the code says 404 in both cases, but for a real order the server first asks a second program about the owner, the honest 404 comes 40 ms later. That's plenty. Researchers measured in 2009 how small a difference can be and still be found by asking many times: 15 to 100 µs over the internet, 100 ns in a local network [[13]](#r13). 40 ms is 400 times the 100 µs (**calc**). [BY-24](#by-24) lets you see it.

| Trace | How it betrays the order | Cure |
|---|---|---|
| code | 403, 409, 410 or 412 to a stranger | owner in the question |
| text | "order not found" against "Order not found." | one function writes every 404 |
| time | a second question only for real orders | the same work in both cases. Waiting a fixed time is fragile: under load the waits differ too |
| headers | `ETag` or `Allow` only for real orders | the same function again |

Where it isn't worth it: a list of public products has nothing to hide. There an honest 410 helps more than silence.

Sources: [[13]](#r13)

<a id="wr-16"></a>
## `WR-16` GitHub's 401, 404, 422 & 451 on the Wire
<!-- In the Wild | Real answers, real programs | What a large public API really sends, and where it departs from the standard -->
Four requests to `api.github.com`, sent on December 24, 2026 without a key. These are the lines that matter here. `curl -i https://api.github.com/user` shows you the first answer with all its headers.

```text
GET /user                              HTTP/1.1 401 Unauthorized            Content-Length: 120
GET /repos/github/no-such-repo-14-28   HTTP/1.1 404 Not Found               Content-Length: 118
GET /search/issues?q=                  HTTP/1.1 422 Unprocessable Entity
GET /repos/(taken down)/yuzu           HTTP/1.1 451 Unknown                 Content-Length: 188

all four:  Content-Type: application/json; charset=utf-8
the first: X-RateLimit-Limit: 60      X-RateLimit-Remaining: 42     X-RateLimit-Resource: core
```

- **The 404 is Mr. Pham's sentence.** GitHub's documentation gives the reason in so many words: 404 instead of 403 "to avoid confirming the existence of private repositories" [[8]](#r8). So we can't say whether `github/no-such-repo-14-28` is private or was never there. That's the point.
- **The 401 has no `WWW-Authenticate`**, although the standard says that it must [[1]](#r1). GitHub's own tools know how to log in. A general client that looks for the field finds nothing.
- **The words are the old ones.** Since 2022 the standard calls 422 "Unprocessable Content" [[1]](#r1), and to 451 GitHub writes "Unknown". It doesn't matter: the words after the number are only a recommendation, and HTTP/2 doesn't send them at all. A program that compares them is broken already.
- **The 451 has no `Link` with `rel="blocked-by"`**, which the standard recommends for whoever does the blocking [[14]](#r14).
- **A no costs a question too.** A caller without a key has 60 of them, and the counter fell with our refused requests. After `/user` 42 were left.

For a wrong field the documentation promises a list `errors` in the body, and each entry has a `code` such as `missing_field`, `invalid` or `already_exists` [[8]](#r8). The number says "fix", the code says what.

Sources: [[1]](#r1)[[8]](#r8)[[14]](#r14)

<a id="wr-17"></a>
## `WR-17` Client Libraries & 4xx
<!-- In the Wild |  | What real programs do after the same number, and why a wrong one sends them elsewhere -->
The number is read by programs whose authors you'll never meet. The same 404 sends one of them home and another one to the next shop.

| Program | Which 4xx it treats specially | What it does | Every other 4xx |
|---|---|---|---|
| `go` command, sources separated by commas | 404, 410 | asks the next source in its list | stops with an error [[15]](#r15) |
| Cargo, Rust's package tool, code of version 0.90.0 | 404, 410, 451 | "there's no such package". 401: it needs a login | an error [[16]](#r16) |
| `curl --retry` | 408, 429 | waits and asks again, like after some 5xx | no repetition. Without the option there's never one [[17]](#r17) |
| urllib3 2.8.1, under many Python programs | 413, 429 | repeats if the answer has `Retry-After` and repetitions are allowed, but by default neither POST nor PATCH | hands it to the caller, unless you list more codes [[18]](#r18) |
| Stripe's Python library 17.2 | 409 | repeats, with the same key. The server can overrule it with a header | mostly hands it to the caller [[19]](#r19) |
| Google's crawler | 429 | slows down | the page is treated as gone [[4]](#r4) |

Read the first row twice. A company runs its own source for Go packages and puts it before the public one. If it wants to forbid a package and hides it politely with 404, the `go` command goes on to the public source and gets it there. With 403 it stops. The documentation recommends exactly that for a gatekeeper [[15]](#r15). **So "hide it behind a 404" isn't always the safe choice: ask what the client does after a 404.**

And after a 401? A job that runs every minute with an old key doesn't only waste requests. GitHub answers several wrong logins in a short time by refusing *every* login of that user for a while, also with the right key, and it uses 403 for that [[20]](#r20). One forgotten job locks out its owner, and the 403 sends them looking for missing rights. So: one new key, one more try, then stop and tell a person.

Sources: [[4]](#r4)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)[[19]](#r19)[[20]](#r20)

<a id="op-18"></a>
## `OP-18` Status Code Stability
<!-- Running It | Codes in production | Why a more correct code can break a client that worked for years -->
A slip with "no" printed in blue has been read by machines for ten years. If you print it in green because green is more correct, the machines stop.

Say Orchard always answered 400 for February 30, and somebody changes it to 422. By the standard nothing can happen: a client that doesn't know 422 treats it as 400 [[1]](#r1). But a program in some shop says:

```python
if answer.status == 400: show_error_next_to_field(answer)
elif answer.status == 200: go_on()
else: page_the_night_shift()              # "can't happen"
```

If 1 in 100 of the 12,000 integrations compares like this, 120 shops are broken after the release (**calc**), and each finds out in its own way.

| Change | Safe? |
|---|---|
| a new `type` in the body, same code | mostly. Clients have to be told that new ones will come |
| a new code for a situation that didn't exist before, such as a new limit with 429 | mostly, if clients have a last branch for "any other 4xx" |
| 400 becomes 422, 403 becomes 404 | no. Only in a new version of the API |
| 200 with an error inside becomes 4xx | no, and it's worth it. [RC-19](#rc-19) shows how |
| 4xx becomes 5xx or the other way round | no. Clients start or stop repeating |

Orchard keeps each integration on the version it started with, and one of its 23 dated versions is the place for such a change ([API Versioning](../../contract-design/api-versioning/README.md)). Before the switch, count from your logs who still depends on the old number.

Sources: [[1]](#r1)

<a id="rc-19"></a>
## `RC-19` crates.io & the 200 That Meant No
<!-- Real Cases | What it cost to use the wrong number | How a package registry needed years to say 400 -->
**What people saw.** crates.io is the public store of packages for the language Rust, and Cargo is the tool that publishes them. If a package had no description, Cargo showed a neat message. Behind it the server had answered `200 OK`, with the error in the body [[21]](#r21).

**What happened inside.** By the team's own account the tools were connected in the rapid early work, and the API "initially didn't return the correct HTTP response status codes". Then Rust 1.0 promised stability. An old Cargo that got a 400 would no longer show the neat message, but the raw answer:

```text
error: failed to get a 200 OK response, got 400
...
{"errors":[{"detail":"missing or empty metadata fields: description, license. ..."}]}
```

**The line that decided.** Old versions of Cargo took every number except 200 for a failure of the conversation, and not for an answer worth reading.

| When | What |
|---|---|
| mid-2019 | Cargo 1.34 learns to read 4xx and 5xx, and shows the message from the body |
| until 2024 | the server goes on saying 200 on seven endpoints, so that old versions keep working |
| February 6, 2024 | the team announces the change. Its logs show "only very few requests" from Cargo 1.33 and older |
| March 4, 2024 | the announced day of the switch to 4xx and 5xx. We found no report that says whether it happened on that day |
| December 24, 2026 | we ask one of the seven for 1,000 packages on a page, and get `HTTP/1.1 400 Bad Request` (our own request) |

**What was changed**, in this order: first the client learned both ways, then years passed, then the logs said who was left, then the server changed. And the damage was known beforehand: old versions still work, only their message is ugly.

At the kiosk: for years Mr. Pham said "yes, of course" and handed over a note saying "no". Everybody had learned to read the note. He could only stop once nearly nobody relied on the friendly "yes".

Sources: [[21]](#r21)

<a id="rc-20"></a>
## `RC-20` Googlebot & the 404 as a Brake
<!-- Real Cases |  | How sites that wanted a slower crawler told it that they were gone -->
**What people saw.** In February 2023 Google wrote that over the last few months more website owners, and some of the networks that deliver websites, had used 404 and other 4xx codes to slow down its crawler, the program that reads the web for the search [[22]](#r22). They wanted fewer visits.

**What happened inside.** Every 4xx except 429 tells the crawler that the page doesn't exist. Google's documentation describes what follows [[4]](#r4):

```mermaid
flowchart LR
    S["Site is too busy<br/>and answers"] -- "404 or 403" --> A["the page is gone"] --> B["it leaves<br/>the search results"]
    S -- "429" --> C["you're too fast"] --> D["the crawler<br/>slows down"]
```
*Figure 11: The same wish, two numbers. Only one of them says "slower". The other one says "forget me".*

**The value that decided**: the number between 403 or 404, and 429. And there was a second trap. A site tells crawlers in a file named `robots.txt` what they shouldn't read. If that file is answered with a 4xx, it counts as missing, so the forbidden pages are open for reading [[22]](#r22).

**What was changed.** Google asked site owners to stop, and pointed to its instructions for a slower crawl. Which sites lost which pages isn't in the post.

At the kiosk: Mr. Pham was tired of a customer who came too often. Instead of "come back in five minutes" he told her "there's no parcel", and she took him at his word.

Sources: [[4]](#r4)[[22]](#r22)

<a id="rc-21"></a>
## `RC-21` 451, a Number for a Reason
<!-- Real Cases |  | Why a court's no got its own number, and what GitHub sends today -->
**What people saw.** A page that a court or an authority had forbidden answered 403, like a page that needs more rights. Nobody could tell the two apart, and no program could count them.

**What happened.** Terence Eden pointed out that 403 doesn't really fit and proposed a code of its own, and Tim Bray wrote the draft [[14]](#r14). The chair of the working group, Mark Nottingham, was against it at first: there are only 100 numbers from 400 to 499, and he saw no program that would do anything different with this one. Then sites began to use it, and groups that watch censorship said that they wanted to search the web for it. That was the program [[23]](#r23).

| When | What |
|---|---|
| December 18, 2015 | the standard is approved |
| February 2016 | it appears as RFC 7725. The number is a bow to Ray Bradbury, who wrote *Fahrenheit 451*, a novel about burned books. He's thanked on the last page |
| April 29, 2024 | GitHub acts on a demand from Nintendo against copies of a program that imitates its console, and takes down a network of 8,535 repositories [[24]](#r24) |
| December 24, 2026 | we ask for one that the notice names, and get a 451 ([WR-16](#wr-16)) |

**The value that decided**: whether a machine would act on the difference. That's the test for every new code, also for your own `type`: if no client does anything different, a sentence in the body is enough.

**What it can't do.** A 451 is voluntary. Who isn't allowed to speak about the ban will send a 403 or 404, and nobody can tell. For Cargo 0.90.0 it means the same as 404 ([WR-17](#wr-17)): no such package.

At the kiosk: "I'd like to give it to you, but this letter forbids it." The parcel stays where it is, and at least the customer knows whom to argue with.

Sources: [[14]](#r14)[[23]](#r23)[[24]](#r24)

<a id="op-22"></a>
## `OP-22` 4xx Monitoring
<!-- Running It |  | How to tell one broken integration from your own bad release -->
On a normal day Orchard sends 2,400 answers a minute with 4xx, and all is well: people mistype. One evening it's 6,000. Has a customer broken something, or have you?

![Three curves over 60 minutes. One broken integration and your own release both jump from 2,400 to 6,000 a minute. The lost rights check stays near 2,300](./figures/sum-of-errors.svg)
*Figure 12: Two incidents can't be told apart by their sum, and the most dangerous one hardly shows. Simulated by callers.py, the rates are set.*

Ask who gets them:

![Three columns of 100 percent. On a usual day and after your own release the caller at the top gets 10 percent. With one broken integration it gets 94 percent](./figures/who-has-them.svg)
*Figure 13: The code that moved, sorted by caller. In the middle one caller has nearly all of the 401. After a bad release they're spread like the traffic itself. Simulated by callers.py, the rates are set.*

```text
$ python3 callers.py
                               4xx/min  code that moved  its callers  largest of them
usual                            2,400                -        1,719            10.3%
one broken integration           6,000 401: 243 to 3843        1,050            93.7%
your release, all callers        6,000 422: 472 to 4072        6,789            10.2%
rights check lost                2,304     403: 95 to 0            0             0.0%
by hand, share of the largest caller: 1 / 9.97 = 10.0%
```

- **One broken integration**: 401 has risen, and 93.7 % of all 401 go to one caller. An old key in an endless loop. Write to that shop, and wake nobody.
- **Your release**: 422 has risen for 6,789 callers within ten minutes, against 1,719 on a usual day. Thousands of customers don't make the same mistake in the same minute. Take the release back.
- **Rights check lost**: the sum falls by 4 %, about 96 a minute. That's only twice the usual wobble of √2,400 = 49 (**calc**). But the 403 have fallen to **zero**, and that's a door standing open. Watch each code for itself, and alarm on "too few" as well.
- **The last line** is the check by hand: if the caller of rank *n* sends 1/*n* of the largest one's traffic, the largest has 1 / 9.97 of all. The simulation gives nearly the same share.

So count by caller, code and path, and alarm on the *number of callers* whose own share of errors has jumped. It has a gap: a release that hurts only your largest customer looks like the first case. Exercise 4 shows it, and the cure: put the time of each release into the same graph.

**calc**, all rates are set. Nothing here is a measurement of a real API.

# Build your own
A counter that says no, a client that understands it, and a stranger who listens closely. Python 3.9 or later, nothing else to install. Make an empty folder, save each program there under the name in its first lines (`step1.py`, `step2.py` and so on), open a terminal in that folder, and type the line after the `$`.

<a id="by-23"></a>
## `BY-23` Counter & Client
<!-- Build Your Own | A kiosk in four steps | Eight checks in a row, and a client with five reactions -->
**Step 1** is the counter. Each check is a small function that either does nothing or raises a `No`. Their order is a list, so it can be changed later. Mr. Pham's shelves are the dictionary `SHEETS`.

```python
# Step 1: a counter that says no, for each reason with another number. Run: python3 step1.py
import datetime, json, sys, threading, time
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SHEETS = {"ord_7Q2M9KX4": {"shop": "duarte", "state": "waiting", "version": 8, "date": "2027-02-26"},
          "ord_3B6R1XC2": {"shop": "duarte", "state": "collected", "version": 9, "date": "2027-02-20"},
          "ord_5T8W3NH6": {"shop": "duarte", "state": "sent back", "version": 4, "date": "2027-01-08"}}
KEYS = {"key_duarte": ("duarte", "read write"), "key_ruben": ("duarte", "read"),
        "key_timo": ("duarte", "read write"), "key_curious": ("other-shop", "read write")}
LIMITS, WINDOW, asked = {"key_timo": 3}, 2.0, {}           # Timo may ask 3 times in 2 seconds, everybody else 1,000 times
ONE_AT_A_TIME = threading.Lock()                           # nobody changes a sheet between check 5 and the writing

class No(Exception):
    def __init__(self, status, why, **headers): self.status, self.why, self.headers = status, why, headers

def who(r):                                                # 1. who is asking?
    if len(r.headers.get_all("Authorization", [])) > 1: raise No(400, "one-key-only")
    kind, _, key = (r.headers["Authorization"] or "").partition(" ")
    r.key = key.strip() if kind.lower() == "bearer" else ""
    wrong = ', error="invalid_token"' if r.key else ""     # a key that's wrong or too old is named, a missing one isn't
    if r.key not in KEYS: raise No(401, "log-in-first", WWW_Authenticate='Bearer realm="orchard"' + wrong)
    r.shop, r.rights = KEYS[r.key]
def pace(r):                                               # 2. how often?
    recent = asked[r.key] = [t for t in asked.get(r.key, []) if time.monotonic() - t < WINDOW]
    if len(recent) >= LIMITS.get(r.key, 1000): raise No(429, "rate-limit", Retry_After="2")
    recent.append(time.monotonic())
def exists(r):                                             # 3. does it exist FOR THIS SHOP?
    r.sheet = SHEETS.get(r.path.removeprefix("/v1/orders/").removesuffix("/delivery"))
    if not r.sheet or r.sheet["shop"] != r.shop: raise No(404, "no-such-order")
    if r.sheet["state"] == "sent back": raise No(410, "sent-back-to-sender")
def rights(r):                                             # 4. may this key do that?
    if r.need not in r.rights: raise No(403, "key-may-only-read")
def version(r):                                            # 5. does the caller know the newest sheet?
    if not r.seen: raise No(428, "say-which-version-you-saw")
    seen = [v.strip() for v in r.seen.split(",")]          # one version, several, or * for "any, if the sheet exists"
    if "*" not in seen and f'"{r.sheet["version"]}"' not in seen: raise No(412, "sheet-has-changed")
def syntax(r):                                             # 6. can the body be read?
    try: r.date = json.loads(r.body)["date"]
    except (ValueError, KeyError, TypeError, RecursionError): raise No(400, "body-is-not-readable")
def meaning(r):                                            # 7. does it make sense?
    try: datetime.date.fromisoformat(r.date)
    except (ValueError, TypeError): raise No(422, "no-such-date")
def state(r):                                              # 8. is it still possible?
    if r.sheet["state"] == "collected": raise No(409, "already-collected")
READ, WRITE = [who, pace, exists, rights], [who, pace, exists, rights, version, syntax, meaning, state]

class Counter(BaseHTTPRequestHandler):
    def do_GET(self): self.need = "read"; self.serve(READ)
    def do_PATCH(self): self.need = "write"; self.serve(WRITE)
    def serve(self, checks):
        self.seen, length = self.headers["If-Match"], self.headers["Content-Length"] or "0"
        try:
            if not length.isdecimal(): raise No(400, "length-is-not-a-number")
            if len(length) > 9 or int(length) > 10_000: raise No(413, "body-over-10-kB")            # decided before a byte of it is read
            self.body = self.rfile.read(int(length))
            with ONE_AT_A_TIME:
                for check in checks: check(self)
                if self.need == "write": self.sheet.update(date=self.date, version=self.sheet["version"] + 1)
            status, kind, headers = 200, "application/json", {"ETag": f'"{self.sheet["version"]}"'}
            answer = {k: self.sheet[k] for k in ("state", "date")}
        except No as no:
            status, kind, headers = no.status, "application/problem+json", no.headers
            answer = {"type": "https://api.orchard.example/problems/" + no.why, "status": no.status}
        body = json.dumps(answer, separators=(",", ":")).encode()
        self.send_response_only(status)
        for name, value in {"Content-Type": kind, "Content-Length": len(body), **headers}.items():
            self.send_header(name.replace("_", "-"), str(value))
        self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass                        # no log

def ask(port, method, order, key=None, seen=None, body=None):
    line = HTTPConnection("127.0.0.1", port, timeout=10)
    headers = {**({"Authorization": f"Bearer {key}"} if key else {}), **({"If-Match": seen} if seen else {})}
    line.request(method, f"/v1/orders/{order}/delivery", body, headers)
    r = line.getresponse(); text = r.read().decode(); line.close()
    return r.status, dict(r.getheaders()), json.loads(text)

def start():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Counter)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port

ORDER, GOOD = "ord_7Q2M9KX4", '{"date":"2027-02-27"}'
PEOPLE = [("no paper", ORDER, None, '"8"', GOOD), ("Ruben", ORDER, "key_ruben", '"8"', GOOD),
          ("Lotte", "ord_7Q2M9KX5", "key_duarte", '"8"', GOOD), ("Ida", "ord_5T8W3NH6", "key_duarte", '"4"', GOOD),
          ("Paul", ORDER, "key_duarte", '"8"', '{"date":"2027-0'), ("Greta", ORDER, "key_duarte", '"8"', '{"date":"2027-02-30"}'),
          ("Omar", "ord_3B6R1XC2", "key_duarte", '"9"', GOOD), ("Nele", ORDER, "key_duarte", '"7"', GOOD),
          ("the curious", ORDER, "key_curious", '"8"', GOOD), ("Mrs. Duarte", ORDER, "key_duarte", '"8"', GOOD)]
if __name__ == "__main__":
    port = start()
    for name, *call in PEOPLE:
        status, headers, answer = ask(port, "PATCH", *call)
        print(f"{name:12} {status}  {answer.get('type', '').rsplit('/', 1)[-1] or answer}")
    for turn in range(4): status, headers, answer = ask(port, "GET", ORDER, "key_timo")
    print(f"{'Timo, 4th':12} {status}  {answer['type'].rsplit('/', 1)[-1]}, Retry-After: {headers['Retry-After']}")
```

```text
$ python3 step1.py
no paper     401  log-in-first
Ruben        403  key-may-only-read
Lotte        404  no-such-order
Ida          410  sent-back-to-sender
Paul         400  body-is-not-readable
Greta        422  no-such-date
Omar         409  already-collected
Nele         412  sheet-has-changed
the curious  404  no-such-order
Mrs. Duarte  200  {'state': 'waiting', 'date': '2027-02-27'}
Timo, 4th    429  rate-limit, Retry-After: 2
```

- **All nine people and the neighbor are there**, and the last answer belongs to Timo's fourth question.
- **Line `exists`** asks for the order and the shop together. That's why Lotte and the neighbor get the same words.
- **The size** is decided before the body is read, from the length that the client announces. The format isn't checked here, so an XML body gets 400 and not 415.
- **`If-Match: *`** passes check 5: it means "any version, if the sheet exists". Who sends it has given up the protection from the lost update.
- **The lock** lets one request through at a time. Without it, two requests with version 8 could both pass the check and both write.

To see the bytes of two answers, save this as `wire.py`. The words after the number come from Python's own list, here still with the old name of 422:

```python
# The bytes of two answers, exactly as they leave step 1. Run: python3 wire.py
import socket
from step1 import start

port = start()
for title, key, body in (("without a key", "", '{"date":"2027-02-27"}'), ("Greta", "Authorization: Bearer key_duarte\r\n", '{"date":"2027-02-30"}')):
    line = socket.create_connection(("127.0.0.1", port), timeout=10)
    line.sendall(f"PATCH /v1/orders/ord_7Q2M9KX4/delivery HTTP/1.1\r\nHost: api.orchard.example\r\n{key}"
                 f"If-Match: \"8\"\r\nContent-Length: {len(body)}\r\n\r\n{body}".encode())
    answer = b"".join(iter(lambda: line.recv(4096), b"")).decode(); line.close()
    print(f"--- {title}\n{answer}")
```

```text
$ python3 wire.py
--- without a key
HTTP/1.0 401 Unauthorized
Content-Type: application/problem+json
Content-Length: 73
WWW-Authenticate: Bearer realm="orchard"

{"type":"https://api.orchard.example/problems/log-in-first","status":401}
--- Greta
HTTP/1.0 422 Unprocessable Entity
Content-Type: application/problem+json
Content-Length: 73

{"type":"https://api.orchard.example/problems/no-such-date","status":422}
```

**Step 2** is the other side: a client that turns the number into an action.

```python
# Step 2: a client that knows five things to do. Run: python3 step2.py
import time
from email.utils import parsedate_to_datetime
from step1 import ORDER, PEOPLE, SHEETS, ask, start

def what_next(status):                                     # the whole art: from a number to an action
    if status in (408, 421, 425, 429): return "wait"         # 421: a new connection helps, and ask() always opens one
    if status == 401: return "log in"
    if status in (409, 412, 428): return "reload"
    if status in (403, 404, 410, 451): return "give up"
    return "fix"                                           # 400, 422, and every 4xx we've never heard of

def pause(text):                                           # Retry-After is a number of seconds, or a date
    try: return float(text)
    except ValueError: return max(0, parsedate_to_datetime(text).timestamp() - time.time())

def change_date(port, order, key, seen, body, saw_date="2027-02-26"):
    done = []                                              # each cure is tried once, then a person has to look
    while True:
        status, headers, answer = ask(port, "PATCH", order, key, seen, body)
        if status < 400: return done + [f"{status} saved"]
        step = what_next(status)
        if step in ("fix", "give up") or f"{status} {step}" in done: return done + [f"{status} {step}, tell a person"]
        done.append(f"{status} {step}")
        if step == "wait": time.sleep(pause(headers.get("Retry-After", "1")))
        if step == "log in": key = "key_duarte"            # stands for: fetch a new token
        if step == "reload":
            status, headers, sheet = ask(port, "GET", order, key)
            if status != 200: return done + [f"{status} on the reload, tell a person"]
            if sheet["state"] != "waiting": return done + [f"it's {sheet['state']}, tell a person"]
            if sheet["date"] != saw_date: return done + [f"somebody chose {sheet['date']}, tell a person"]
            seen = headers["ETag"]

if __name__ == "__main__":
    port = start()
    for name, *call in PEOPLE:
        SHEETS[ORDER].update(version=8, date="2027-02-26")   # everybody finds the same sheet
        print(f"{name:12} " + " -> ".join(change_date(port, *call)))
    for turn in range(3): ask(port, "GET", ORDER, "key_timo")
    SHEETS[ORDER].update(version=8, date="2027-02-26")
    print(f"{'Timo':12} " + " -> ".join(change_date(port, ORDER, "key_timo", '"8"', '{"date":"2027-02-27"}')))
```

```text
$ python3 step2.py
no paper     401 log in -> 200 saved
Ruben        403 give up, tell a person
Lotte        404 give up, tell a person
Ida          410 give up, tell a person
Paul         400 fix, tell a person
Greta        422 fix, tell a person
Omar         409 reload -> it's collected, tell a person
Nele         412 reload -> 200 saved
the curious  404 give up, tell a person
Mrs. Duarte  200 saved
Timo         429 wait -> 200 saved
```

- **Three are cured without a person**: the missing key, Nele's old version, and Timo's hurry.
- **Nele's program looks before it repeats.** It only sends its date again if nobody has chosen another one in the meantime.
- **`Retry-After` can be a date.** `pause` reads both forms. A client that only knows numbers crashes on the first date.
- **Omar's reload** ends with a sentence for a person. A blind repetition would have got 409 for ever.
- **Lotte gets "give up"**: a program can't know the right digit. She can.

<a id="by-24"></a>
## `BY-24` Break It: What the Stranger Sees
<!-- Build Your Own |  | Swap two checks, then keep the words and lose the secret by the clock -->
**Step 3** changes only the order of the checks, and asks with the neighbor's key for four orders: one waiting, one collected, one sent back, one that never existed.

```python
# Step 3: swap two checks and look through a stranger's eyes. Run: python3 step3.py
import step1
from step1 import GOOD, SHEETS, No, ask, exists, rights, start, state, syntax, version, meaning, who, pace

def exists_for_anybody(r):                                 # the tempting version: find it first ...
    r.sheet = SHEETS.get(r.path.removeprefix("/v1/orders/").removesuffix("/delivery"))
    if not r.sheet: raise No(404, "no-such-order")
    if r.sheet["state"] == "sent back": raise No(410, "sent-back-to-sender")
def owner(r):                                              # ... and ask about the owner later
    if r.sheet["shop"] != r.shop: raise No(403, "not-your-order")

ORDERS = {"right order": step1.WRITE,
          "owner one check later": [who, pace, exists_for_anybody, owner, rights, version, syntax, meaning, state],
          "owner at the very end": [who, pace, exists_for_anybody, version, syntax, meaning, state, owner, rights]}
ORDERS["the same, version guessed"] = ORDERS["owner at the very end"]
TRIED = ["ord_7Q2M9KX4", "ord_3B6R1XC2", "ord_5T8W3NH6", "ord_7Q2M9KX5"]      # waiting, collected, sent back, never existed

if __name__ == "__main__":
    port = start()
    print(f"{'the stranger tries':26}" + "".join(f"{o:>14}" for o in TRIED))
    for name, checks in ORDERS.items():
        step1.WRITE[:] = checks                            # the server reads this list for each request
        seen = {o: '"1"' if "guessed" in name or o not in SHEETS else f'"{SHEETS[o]["version"]}"' for o in TRIED}
        print(f"{name:26}" + "".join(f"{ask(port, 'PATCH', o, 'key_curious', seen[o], GOOD)[0]:>14}" for o in TRIED))
```

```text
$ python3 step3.py
the stranger tries          ord_7Q2M9KX4  ord_3B6R1XC2  ord_5T8W3NH6  ord_7Q2M9KX5
right order                          404           404           404           404
owner one check later                403           403           410           404
owner at the very end                403           409           410           404
the same, version guessed            412           412           410           404
```

The first line is silence. In the others, three of four answers tell him something, also in the last one, where he only guesses that the version is 1. No line of the counter is wrong on its own, only the order is.

**Step 4** always says 404 with the same words. But in the first version a second program is asked about the owner, and only if the order exists:

```python
# Step 4: the same words, but one answer comes later. Run: python3 step4.py
import time
import step1
from step1 import SHEETS, No, ask, exists, pace, rights, start, who

def two_questions(r):                                      # finds the order, then asks a second program who owns it
    r.sheet = SHEETS.get(r.path.removeprefix("/v1/orders/").removesuffix("/delivery"))
    if not r.sheet: raise No(404, "no-such-order")
    time.sleep(0.040)                                      # that program needs 40 ms
    if r.sheet["shop"] != r.shop: raise No(404, "no-such-order")

def fastest(port, order, tries=5):                         # noise only adds time, so the fastest try is the best one
    times = []
    for _ in range(tries):
        begin = time.perf_counter(); status, _, answer = ask(port, "GET", order, "key_curious")
        times.append(time.perf_counter() - begin)
    return status, answer["type"].rsplit("/", 1)[-1], min(times)

if __name__ == "__main__":
    port = start()
    for name, check in (("two questions", two_questions), ("one question", exists)):
        step1.READ[:] = [who, pace, check, rights]
        for order in ("ord_7Q2M9KX4", "ord_7Q2M9KX5"):
            status, words, best = fastest(port, order)
            print(f"{name:14} {order}  {status} {words}  {'more' if best > 0.040 else 'less'} than 40 ms")
```

```text
$ python3 step4.py
two questions  ord_7Q2M9KX4  404 no-such-order  more than 40 ms
two questions  ord_7Q2M9KX5  404 no-such-order  less than 40 ms
one question   ord_7Q2M9KX4  404 no-such-order  less than 40 ms
one question   ord_7Q2M9KX5  404 no-such-order  less than 40 ms
```

The words are equal, the clock isn't. With one question both numbers take the same way, and the difference is gone. In a real network the noise is larger than here, so the neighbor simply asks more often and keeps the fastest answer.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four exercises, from choosing a code to an alarm that's fooled -->
**1. Choose the code** (easy). a) The body is perfect JSON, but the order has already been paid. b) The key is right, and the shop hasn't booked this feature. c) Your database is down. d) The body is XML. e) Somebody asks for an invoice of another shop.

<details><summary>Answer</summary>

a) `409`, the state doesn't allow it. b) `403`, and the text says which plan is needed: the caller may know about the feature. c) No 4xx at all: `503`. The caller did nothing wrong and should try again later. d) `415`. e) `404`, with the same words as for an invoice that never existed.

</details>

**2. Add 405** (medium). A delivery sheet can't be deleted. Answer `DELETE` with 405 and an `Allow` header, but don't tell the neighbor that the sheet exists.

<details><summary>Answer</summary>

```python
# Exercise 2: a method that the sheet doesn't have. Run: python3 ex2.py
import step1
from step1 import Counter, No, ask, exists, pace, start, who

def method(r): raise No(405, "sheets-are-never-deleted", Allow="GET, PATCH")
def do_DELETE(self): self.need = "write"; self.serve([who, pace, exists, method])
Counter.do_DELETE = do_DELETE

port = start()
for name, order, key in (("Mrs. Duarte", step1.ORDER, "key_duarte"), ("the curious", step1.ORDER, "key_curious")):
    status, headers, answer = ask(port, "DELETE", order, key)
    print(f"{name:12} {status}  Allow: {headers.get('Allow', '-')}")
```

```text
$ python3 ex2.py
Mrs. Duarte  405  Allow: GET, PATCH
the curious  404  Allow: -
```

The new check stands *after* `exists`, so the neighbor gets his usual 404. If 405 depended only on the path and never on the order, it could stand first: then everybody gets it, for real and invented numbers alike.

</details>

**3. The client that forgets** (medium). What happens if a client logs in again after each 401 and doesn't count? Close the shop's account and try. Stop it after 100 requests.

<details><summary>Answer</summary>

```python
# Exercise 3: a client that forgets that it has just logged in. Run: python3 ex3.py
import step1
from step1 import GOOD, KEYS, ORDER, ask, start
from step2 import change_date, what_next

def forgetful(port, patience):                             # logs in again after every 401, without counting
    for request in range(1, patience + 1):
        status, _, _ = ask(port, "PATCH", ORDER, "key_duarte", '"8"', GOOD)
        if what_next(status) != "log in": return request, status
    return request, status

port = start()
del KEYS["key_duarte"]                                     # the shop's account was closed this morning
print("forgetful client: %d requests, the last one %d, still trying when we pulled the plug" % forgetful(port, 100))
print("step 2:           " + " -> ".join(change_date(port, ORDER, "key_duarte", '"8"', GOOD)))
```

```text
$ python3 ex3.py
forgetful client: 100 requests, the last one 401, still trying when we pulled the plug
step 2:           401 log in -> 401 log in, tell a person
```

It never ends by itself. Orchard's limit for each key doesn't stop it either: a closed key gets its 401 before anything is counted. One loop with 80.6 ms a turn sends 3,600 / 0.0806 = about 45,000 requests an hour (**calc**, without the time for the logins), and only the coarser limit for each address ends it. At GitHub it would lock out the owner's good keys as well ([WR-17](#wr-17)). The client of step 2 needs two requests and then calls a person.

</details>

**4. The alarm that's fooled** (hard). Your release breaks one field that only the largest customer uses. Which of the two pictures of [OP-22](#op-22) do you see? What tells you the truth?

<details><summary>Answer</summary>

```text
$ python3 callers.py big
                               4xx/min  code that moved  its callers  largest of them
your release, one big caller     6,000 422: 472 to 4072        1,719            89.6%
by hand, share of the largest caller: 1 / 9.97 = 10.0%
```

One caller has most of the errors, so it looks like *their* mistake, and by the rule of OP-22 nobody is woken. Three things tell the truth: it began in the minute of your release, the code is 422 and not 401, and the customer has changed nothing. So the alarm needs a second rule: a jump for any large customer within an hour after a release goes to the people who released.

</details>

[order.py](./order.py) prints the times of Level 3 and the sums about keys and guessed numbers, [callers.py](./callers.py) the table of [OP-22](#op-22).

# Reference
Tables to come back to, when you have to choose a code or explain one.

<a id="rf-26"></a>
## `RF-26` Decision Table
<!-- Reference | Look it up | From what went wrong to code, header and reaction -->
Go from top to bottom and stop at the first line that fits.

| What's wrong | Code | Don't forget | Client |
|---|---|---|---|
| body, address or headers too large | `413`, `414`, `431` | name the limit | fix |
| request didn't arrive completely | `408` | | wait |
| no key, wrong or old key | `401` | `WWW-Authenticate` | log in, once |
| too many requests | `429` | `Retry-After` | wait |
| path exists, but not with this method, whatever the number in it | `405` | `Allow` | fix |
| it was there and is gone for good, and the caller may know | `410` | keep a tombstone | give up, delete the link |
| path doesn't exist, or the thing doesn't, or the caller may not know | `404` | the same words and the same time | give up |
| caller knows it and may not | `403` | say which right is missing | give up |
| a law forbids it | `451` | who demands it, `Link` with `rel="blocked-by"` | give up |
| format of the body, format of the answer | `415`, `406` | what you can read or write | fix |
| condition missing | `428` | which header you want | reload |
| condition not true | `412` | the new `ETag` | reload |
| body can't be read | `400` | where the reading stopped | fix |
| body makes no sense | `422` | all wrong fields at once | fix |
| state doesn't allow it | `409` | the state, and if waiting helps | reload |
| a payment was refused | `402` | the reason, if the bank gives one | another card |
| anything on your side | no 4xx, but 5xx | | later |

Codes and required headers are those of the standards [[1]](#r1)[[10]](#r10)[[14]](#r14), the order is Orchard's.

<a id="rf-27"></a>
## `RF-27` Common Mistakes
<!-- Reference |  | Which beliefs about 4xx are wrong, and why -->
| Belief | What's true |
|---|---|
| "401 means that you have no right to do this" | It means that nobody knows who you are. A missing right is 403 |
| "A 4xx is the client's fault, so it isn't our problem" | Your release can make thousands of good requests wrong. Then you're to blame, and the number still begins with 4 |
| "Never repeat a 4xx" | 408, 421, 425 and 429 are made for repeating, and 401, 409 and 412 can work after one more step |
| "404 hides everything" | Not if the 404 for a real thing comes later, or has another text. And some clients go on to another source after it |
| "422 is more correct than 400, so let's change it" | For new endpoints, yes. For old ones it's a break |
| "Fewer errors are good news" | If 403 falls to zero after a release, the check may be gone |
| "The text after the number means something" | It's a recommendation, HTTP/2 doesn't send it, and GitHub writes "Unknown" after 451 |

Sources: [[1]](#r1)

<a id="rf-28"></a>
## `RF-28` Glossary
<!-- Reference |  | Terms with their place at the kiosk -->
| Term | At the kiosk |
|---|---|
| **Authentication** | looking at the ID |
| **Authorization** | deciding whether this person may take this parcel |
| **Challenge** (`WWW-Authenticate`) | "please show me your ID card, a library card won't do" |
| **Existence leak** | "yes, but not for you" |
| **Timing leak** | walking to the shelf before saying "nothing here" |
| **Tombstone** | the note "went back to the sender on Monday" |
| **Precondition** (`If-Match`) | "from shelf 7" on the slip |
| **Conflict** | the parcel was collected two minutes ago |
| **`Retry-After: 300`** | "come back in five minutes" |
| **Problem details** | the sentence that comes with the no |
| **Rate limit** | how often one person may ask |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9110, HTTP Semantics, June 2022, sections 13.2, 15 and 15.5 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r2"></a>2 | RFC 6750, Bearer Token Usage, October 2012, section 3 [link](https://www.rfc-editor.org/rfc/rfc6750.txt) | `read` |
| <a id="r3"></a>3 | Amazon S3 service description in botocore 1.40.0, `GetObject` and `HeadObject` [link](https://raw.githubusercontent.com/boto/botocore/1.40.0/botocore/data/s3/2006-03-01/service-2.json) | `read` |
| <a id="r4"></a>4 | Google, How HTTP status codes affect Google's crawlers, read December 2026 [link](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) | `read` |
| <a id="r5"></a>5 | Cloudflare, Cache by status code, read December 2026 [link](https://developers.cloudflare.com/cache/how-to/configure-cache-status-code/) | `read` |
| <a id="r6"></a>6 | RFC 9111, HTTP Caching, June 2022, section 3.5 [link](https://www.rfc-editor.org/rfc/rfc9111.txt) | `read` |
| <a id="r7"></a>7 | Stripe, Advanced error handling, read December 2026 [link](https://docs.stripe.com/error-low-level?locale=en-US) | `read` |
| <a id="r8"></a>8 | GitHub, Troubleshooting the REST API, read December 2026 [link](https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api) | `read` |
| <a id="r9"></a>9 | NGINX, core module, `client_max_body_size`, read December 2026 [link](https://nginx.org/en/docs/http/ngx_http_core_module.html) | `read` |
| <a id="r10"></a>10 | RFC 6585, Additional HTTP Status Codes (428, 429, 431), April 2012 [link](https://www.rfc-editor.org/rfc/rfc6585.txt) | `read` |
| <a id="r11"></a>11 | RFC 8470, Using Early Data in HTTP (425), September 2018 [link](https://www.rfc-editor.org/rfc/rfc8470.txt) | `read` |
| <a id="r12"></a>12 | Mark Nottingham, How to Think About HTTP Status Codes, May 11, 2017 [link](https://www.mnot.net/blog/2017/05/11/status_codes) | `read` |
| <a id="r13"></a>13 | Crosby, Wallach, Riedi, Opportunities and Limits of Remote Timing Attacks, ACM TISSEC 12(3), January 2009 [link](https://www.cs.rice.edu/~dwallach/pub/crosby-timing2009.pdf) | `read` |
| <a id="r14"></a>14 | RFC 7725, An HTTP Status Code to Report Legal Obstacles, February 2016 [link](https://www.rfc-editor.org/rfc/rfc7725.txt) | `read` |
| <a id="r15"></a>15 | Go Modules Reference, GOPROXY protocol [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/_content/ref/mod.md) | `read` |
| <a id="r16"></a>16 | Cargo 0.90.0, `http_remote.rs` [link](https://raw.githubusercontent.com/rust-lang/cargo/0.90.0/src/cargo/sources/registry/http_remote.rs) | `read` |
| <a id="r17"></a>17 | curl manual, `--retry`, read December 2026 [link](https://curl.se/docs/manpage.html) | `read` |
| <a id="r18"></a>18 | urllib3 2.8.1, `util/retry.py` [link](https://raw.githubusercontent.com/urllib3/urllib3/2.8.1/src/urllib3/util/retry.py) | `read` |
| <a id="r19"></a>19 | stripe-python 17.2.0, `_http_client.py` [link](https://raw.githubusercontent.com/stripe/stripe-python/v17.2.0/stripe/_http_client.py) | `read` |
| <a id="r20"></a>20 | GitHub, Authenticating to the REST API, "Failed login limit", read December 2026 [link](https://docs.github.com/en/rest/authentication/authenticating-to-the-rest-api) | `read` |
| <a id="r21"></a>21 | Rust Blog, crates.io: API status code changes, February 6, 2024 [link](https://blog.rust-lang.org/2024/02/06/crates-io-status-codes/) | `read` |
| <a id="r22"></a>22 | Google Search Central, Don't use 403s or 404s for rate limiting, February 17, 2023 [link](https://developers.google.com/search/blog/2023/02/dont-404-my-yum) | `read` |
| <a id="r23"></a>23 | Mark Nottingham, Why 451?, December 18, 2015 [link](https://www.mnot.net/blog/2015/12/18/451) | `read` |
| <a id="r24"></a>24 | GitHub, takedown notice of April 29, 2024, Nintendo [link](https://raw.githubusercontent.com/github/dmca/e56f20e8d358f6c9043bedc3141c916279c9e7e0/2024/04/2024-04-29-nintendo.md) | `read` |
| <a id="r25"></a>25 | RFC 2324, Hyper Text Coffee Pot Control Protocol, April 1, 1998 [link](https://www.rfc-editor.org/rfc/rfc2324.txt) | `read` |
