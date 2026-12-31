<!-- ENG-14.12 | deep | M -->
# Cookies
`ENG-14.12` [Backend & APIs](../../README.md) › API Contracts › HTTP Messages · about 69 minutes

A cookie is a short note that a website hands to your browser, and that the browser shows again with every later visit, without asking you. Shops know your cart by it, and dashboards know who's logged in. This page goes from a fair with forgetful booths to the bytes, the rules of the browser and the attacks that use them. After it you can choose the rules for a login cookie, say which request will carry it, and you'll have built a browser's cookie jar yourself.

**Needs**: [Headers](../headers/README.md). **Leads to**: [Server-Side Sessions](../../../security/authentication/server-side-sessions/README.md), [Cross-Site Request Forgery (CSRF)](../../../security/web-vulnerabilities/cross-site-request-forgery/README.md), [Same-Origin Policy & CORS](../../../security/web-defenses/same-origin-policy-cors/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Tag Around the Neck</a></td><td>How thirty booths that forget everybody can still know who Sami is</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Rules on the Back</a></td><td>Who may see the tag, where, and until when</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Five Balloons</a></td><td>How a stranger can order on Sami's tab without ever touching the tag</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">A Copied Number</a></td><td>Why throwing the tag away doesn't help against somebody who has copied it</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">A Photographer at Every Fair</a></td><td>How somebody who has never been told Sami's name knows where he goes</td></tr>
    <tr><td nowrap><code>ID-06</code></td><td><a href="#id-06">From Fair to Browser</a></td><td>Which part of the web is the tag, the book, the booth and the man at the fence</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Header Syntax -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Header Syntax</h3>
    <h8>One line, two headers</h8></td>
    <td nowrap><code>HS-07</code></td><td><a href="#hs-07">Set-Cookie</a></td><td>How a server hangs a tag on a browser, and what each rule on it means</td></tr>
    <tr><td nowrap><code>HS-08</code></td><td><a href="#hs-08">Cookie Header</a></td><td>Why the server gets the front of the tag back, but never the rules</td></tr>
    <!-- Travel Rules -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Travel Rules</h3>
    <h8>When the browser shows it</h8></td>
    <td nowrap><code>TR-09</code></td><td><a href="#tr-09">Domain & Path</a></td><td>Why leaving out Domain is stricter than naming it</td></tr>
    <tr><td nowrap><code>TR-10</code></td><td><a href="#tr-10">Secure & HttpOnly</a></td><td>Two protections against copying, and what neither of them does</td></tr>
    <tr><td nowrap><code>TR-11</code></td><td><a href="#tr-11">SameSite</a></td><td>Which errands the browser runs with the tag, and which without it</td></tr>
    <!-- Cookie Jar -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Cookie Jar</h3>
    <h8>From first day to last</h8></td>
    <td nowrap><code>CJ-12</code></td><td><a href="#cj-12">Expiry & Deletion</a></td><td>How long a cookie lives, and why deleting one so often fails</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3>
    <h8>What a team decides</h8></td>
    <td nowrap><code>PR-13</code></td><td><a href="#pr-13">Session ID or Signed Value</a></td><td>What goes onto the tag: a number, or the facts themselves</td></tr>
    <tr><td nowrap><code>PR-14</code></td><td><a href="#pr-14">Setting It in Practice</a></td><td>Four recipes, and the most common accident of each</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>A day with a clock</h8></td>
    <td nowrap><code>SM-15</code></td><td><a href="#sm-15">One Day in Slow Motion</a></td><td>Which of three cookies travel with four requests, to the millisecond</td></tr>
    <tr><td nowrap><code>SM-16</code></td><td><a href="#sm-16">GitHub's Three Cookies</a></td><td>What a real login page hangs on you before you've typed a letter</td></tr>
    <!-- Inside the Jar -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Inside the Jar</h3>
    <h8>How a browser decides</h8></td>
    <td nowrap><code>JR-17</code></td><td><a href="#jr-17">Storage & Retrieval</a></td><td>The two algorithms, and the four fields that make a cookie the same one</td></tr>
    <tr><td nowrap><code>JR-18</code></td><td><a href="#jr-18">Public Suffix List</a></td><td>Why nobody may hang up a tag for all of co.uk, and what a site is</td></tr>
    <tr><td nowrap><code>JR-19</code></td><td><a href="#jr-19">Cookie Prefixes</a></td><td>How a name can promise what the server can't see</td></tr>
    <tr><td nowrap><code>JR-20</code></td><td><a href="#jr-20">Cost of 20 Cookies</a></td><td>Why one byte more per cookie can cost 152 KB on every page</td></tr>
    <!-- Defaults & Doubt -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Defaults & Doubt</h3>
    <h8>Where browsers disagree</h8></td>
    <td nowrap><code>DF-21</code></td><td><a href="#df-21">Lax by Default</a></td><td>What happens if SameSite is missing, in three browsers and in the first two minutes</td></tr>
    <tr><td nowrap><code>DF-22</code></td><td><a href="#df-22">Two Cookies, One Name</a></td><td>Which one a server believes if a neighbor has planted a second</td></tr>
    <tr><td nowrap><code>DF-23</code></td><td><a href="#df-23">Third-Party Cookies</a></td><td>What was announced, what was done, and what's left of the photographer</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Four tags that went wrong</h8></td>
    <td nowrap><code>RC-24</code></td><td><a href="#rc-24">Firesheep, October 2010</a></td><td>How a double click made strangers in a café into you</td></tr>
    <tr><td nowrap><code>RC-25</code></td><td><a href="#rc-25">GitHub Pages, April 2013</a></td><td>Why GitHub moved every user's website to another domain</td></tr>
    <tr><td nowrap><code>RC-26</code></td><td><a href="#rc-26">Chrome's New Default, 2020</a></td><td>What it takes to change a default for the whole web</td></tr>
    <tr><td nowrap><code>RC-27</code></td><td><a href="#rc-27">Okta's Support System, 2023</a></td><td>How recordings for the help desk became keys to five companies</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 13 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, four files</h8></td>
    <td nowrap><code>BY-28</code></td><td><a href="#by-28">A Jar in Four Steps</a></td><td>Name and value, then host and path, then protection, then the sender</td></tr>
    <tr><td nowrap><code>BY-29</code></td><td><a href="#by-29">Break It</a></td><td>Four failures of Level 3, each with one command</td></tr>
    <tr><td nowrap><code>BY-30</code></td><td><a href="#by-30">Exercises</a></td><td>From two minutes of grace to a page with 34 cookies</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-31</code></td><td><a href="#rf-31">What People Get Wrong</a></td><td>Nine sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-32</code></td><td><a href="#rf-32">Formulas & Glossary</a></td><td>Four sums and the words of this page in one place</td></tr>
    <tr><td nowrap><code>RF-33</code></td><td><a href="#rf-33">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A lantern fair with thirty booths. No computer needed.

<a id="id-01"></a>
## `ID-01` A Tag Around the Neck
<!-- The Idea | A scene | How thirty booths that forget everybody can still know who Sami is -->
At this fair the keepers of the booths forget everybody the moment they turn around. They aren't unfriendly. There are just too many guests.

![Food booths at a fair after sunset, with bright signs above them and a dense crowd in the dark in front](./figures/fair-at-night.jpg)
*Figure 1: Imagine that you serve one of these windows all evening. How many of the people in front of it would you know again? Photo: Tony Webster, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Al%27s_Subs_@_Minnesota_State_Fair_%281304994431%29.jpg). Cropped and scaled down, faces blurred.*

Sami comes at ten in the morning. At the entrance he pays, and Rosa, the cashier, hangs a cardboard tag around his neck. It has a number on it: 8131. In her book she writes "8131 = Sami, paid, until 10 pm".

![Rosa at the entrance has written into her book: 8131 = Sami, paid, until 10 pm. Sami walks with the tag 8131 to booth 12, where Milo calls Rosa and asks who 8131 is](./figures/entrance.svg)
*Figure 2: The tag says nothing about Sami. Only Rosa's book knows who 8131 is.*

From now on Sami shows the tag at every booth, without being asked. At booth 12 Milo sells balloons and drinks. He reads the number, calls Rosa, and hears "Sami, he has paid". So he pours two lemonades and has them written on Sami's tab. A minute later he has forgotten him. That doesn't matter, because the next time the tag will be there again.

The number is all that's on the front. Sami could lose his name, his age and his tab, and nothing would change. They're in the book.

<a id="id-02"></a>
## `ID-02` Rules on the Back
<!-- The Idea |  | Who may see the tag, where, and until when -->
A tag that opens every booth is worth something. So Rosa has written six rules on its back. They're for Sami, and the booths never see them.

![A cardboard tag from both sides. The front shows only 8131. The back lists six rules: only at this fair, only in the food lane, only behind a curtain, never read it out, sent from outside: look but order nothing, until 10 pm](./figures/tag.svg)
*Figure 3: The front is for the booths, the back is for the one who carries it. A booth can't tell which rules a tag came with.*

- **Only at this fair.** At the fair in the next town the number means nothing, and nobody there should learn it.
- **Only in the food lane.** Sami has paid for food and drinks. At the rides the tag stays under his shirt.
- **Only behind a curtain.** Each booth has a curtained counter. In the open, somebody could read the number over his shoulder.
- **Never read it out.** Hold it up at the counter, but don't tell it to anybody who walks along with you, however nicely they ask.
- **Sent from outside? Look, but order nothing.** This one sounds odd. The next scene explains it.
- **Until ten in the evening.** Then the tag goes into the bin.

Sami follows all of them without thinking. That's what makes the tag so comfortable, and it's also the weak spot.

<a id="id-03"></a>
## `ID-03` Five Balloons
<!-- The Idea |  | How a stranger can order on Sami's tab without ever touching the tag -->
First, a fair whose tags have no fifth rule. A man stands outside the fence. He hasn't paid, and he has no tag. But he has a loud voice.

![Three pictures. A man outside the fence calls: Quick, five balloons, booth 12. Sami orders five balloons at booth 12 and shows his tag. In Rosa's book stand 5 balloons for 15 euros under 8131](./figures/balloons.svg)
*Figure 4: The tag was genuine, the number was right, and nobody stole anything. Only the wish wasn't Sami's.*

Sami is helpful and quick, and he runs. At the booth he does what he always does: he shows the tag. Milo sees a genuine number. Five balloons at 3 euros each are 15 euros on Sami's tab.

The man never learned the number. He didn't need it. He only needed somebody who shows it by himself. That's why the fifth rule exists.

![Two pictures. The man calls again, but rule 5 says: from outside, only look. At booth 12 the tag stays under Sami's shirt, and Milo asks: And who are you?](./figures/balloons-rule.svg)
*Figure 5: With the rule, an errand from outside reaches the booth without a tag. Milo sees a stranger, and a stranger has no tab.*

If the man calls "Have a look at the lanterns!", Sami may go there with his tag, since looking costs nothing. Only ordering is refused. The rule doesn't cover everything, though. Somebody who calls from *inside* the fence isn't "from outside".

<a id="id-04"></a>
## `ID-04` A Copied Number
<!-- The Idea |  | Why throwing the tag away doesn't help against somebody who has copied it -->
The second danger is simpler. Once, Sami shows his tag in the open, and somebody behind him reads along.

![Three pictures. In a dark corner a copycat reads 8131 and writes it on a tag of his own. At booth 12 Milo greets him as Sami. Sami cuts his string and thinks that all is good, but the copycat's tag still says 8131](./figures/copied.svg)
*Figure 6: For the booths, whoever wears 8131 is Sami. They have nothing else to go by.*

Sami notices, cuts the string and throws his tag away. He feels safe, but he has only removed his own copy. The book still says "8131 = Sami", so the other tag goes on working. What helps is at the entrance.

![Two pictures. Rosa strikes 8131 out of the book and gives Sami the number 5290. At booth 12 Milo tells the copycat: 8131, not in the book](./figures/struck.svg)
*Figure 7: A tag ends where the book is, not where the tag is.*

<a id="id-05"></a>
## `ID-05` A Photographer at Every Fair
<!-- The Idea |  | How somebody who has never been told Sami's name knows where he goes -->
There's one more person. A photographer has a stand at this fair. On Saturday he hung a small tag of his own around Sami's neck: P-77. On Sunday Sami goes to a horse fair in another town, and on Monday to a book fair. The same photographer has a stand there too, and each time he looks for his own tag.

![Three fairs on three days. On Saturday the photographer hangs a tag P-77 on Sami, on Sunday and Monday he recognizes it. In his notebook stands under P-77: Saturday lanterns, Sunday horses, Monday books](./figures/photographer.svg)
*Figure 8: The three fairs don't know each other. The one who has a stand at all of them sees the whole path.*

He doesn't know Sami's name. But his notebook knows that P-77 likes lanterns, horses and books. If he sells that to people who print advertisements, the leaflets at the next fair will be about horses. A guest can refuse such tags from people who aren't the organizer. Some do, and this page comes back to it.

<a id="id-06"></a>
## `ID-06` From Fair to Browser
<!-- The Idea |  | Which part of the web is the tag, the book, the booth and the man at the fence -->
A program that shows you web pages is a **browser**: Chrome, Safari, Firefox. The computers that send the pages are called **servers**. Many servers work like Milo. They answer one question and forget who asked. So at the login the server gives the browser a small text with a number, and the browser shows it again with every question to this website. That text is a **cookie**.

Now Sami sits at home. He sells lanterns on the internet, and he looks after his shop on a website called the dashboard. His browser carries tag 8131. In another window he opens a strange page that promises free balloons. In this page a hidden order form is waiting, addressed to the dashboard, and it sends itself. Sami clicks nothing. His browser delivers the order on its own and shows tag 8131 with it, as Sami did at the fair. The strange page is the man outside the fence. And if somebody copies the number, a second browser shows 8131, and the dashboard greets it as Sami.

![Sami's browser holds the cookie 8131. A strange website pushes a hidden order at it, and the browser sends the order with 8131 to the dashboard. A copycat's browser also shows 8131. The dashboard asks the session store, where 8131 = Sami](./figures/web.svg)
*Figure 9: The fair once more, in computers. Both arrows into the dashboard carry a genuine number, and neither of them was Sami's wish.*

| Word | At the fair | In plain words |
|---|---|---|
| **Browser** | Sami, who carries the tag | the program that shows you websites, and speaks to them for you |
| **Server** | Milo and the other booths | a computer that answers questions, and forgets who asked |
| **Cookie** | the tag with 8131 | a short text that a website gives to the browser, and gets back with each question |
| **Rules of a cookie** | the back of the tag | where, how and until when the browser may show it. The website sees only the front |
| **Session** | "8131 = Sami, paid, until 10 pm" | what the website remembers about one login |
| **Session store** | Rosa's book | where all sessions are written down |
| **Cookie jar** | the string with all of Sami's tags | the place in the browser where it keeps the cookies of all websites |
| **Strange website** | the man outside the fence | a website that belongs to somebody else, and may try to use your cookies without seeing them |
| **Third party** | the photographer | somebody whose picture or script sits on the page of a website that isn't theirs |

**Where the picture stops being true.** Sami would become suspicious after the second call from the fence. A browser never does. It looks at the rules and at nothing else, and it doesn't ask you before it sends. Sami wears two tags, but a browser can keep thousands. Copying cardboard takes a minute. A cookie is text, and it can be copied in no time, without a trace. And Sami can only be in one place, while a browser runs a hundred errands at the same moment.

**Where you've met it.** You closed a shop's page yesterday, and today your cart is still full. You log in to your mail once and stay logged in for weeks. You look at shoes, and then the shoes follow you across three other websites: that can be the photographer. And the question "Do you accept cookies?" is asked because, in the European Union, tags that aren't needed for what you came for require your permission.

**In one breath**: websites forget everybody, so they hang a numbered tag on your browser, and it shows the tag by itself each time it comes back. Rules on the tag say where it may be shown, because strangers can send your browser on errands and use the tag without ever seeing it. And whoever copies the number is you, until the website strikes it out of its book.

What does the tag look like in a computer, and how does a browser decide in which cases to show it?

# Level 2: How it works
The fair becomes a company. Orchard runs a dashboard in which merchants look after their web shops, and Sami is one of them. His browser has replaced his legs. Milo and the other keepers have become the dashboard, which forgets everybody just as they did, and a database has taken the place of Rosa's book.

These words are needed from here on.

- A browser sends a **request**, and the server sends a **response**. Both begin with lines of the form `Name: value`, which are called **[headers](../headers/README.md)**. The rules for all this are HTTP.
- An address such as `https://dash.orchard.example/orders/7` has three parts that matter here. `https` means that the way is encrypted, so nobody on it can read along (`http` alone isn't). `dash.orchard.example` is the **host**, the name of the server. `/orders/7` is the **path**.
- `orchard.example` is a **domain**, and `dash.orchard.example` is a **subdomain** of it. All hosts under one domain that somebody has registered form a **site**.
- **GET** asks for something and shouldn't change anything. **POST** hands something in, such as an order. Clicking a link makes a GET, and a form usually makes a POST.
- A **script** is a small program inside a page. It runs in the visitor's browser.
- A **frame** is a window inside a page that shows another page.
- **Random** here means: made by a generator whose results nobody can guess.
- A **byte** (B) is the room for one letter or digit, and 1 KB is about 1,000 of them.
- A **signature** is a number that a server computes from a text and a secret that only it knows. Whoever changes the text would need the secret to compute the new number.
- A **cache** keeps copies of responses, so that the next one who asks gets an answer faster. A *shared* cache stands between many visitors and the server.
- **Chromium** is the open source code from which Chrome is made.

![Sami's browser holds a page and the cookie jar. The page sends a request with a Cookie header to the dashboard, the dashboard answers with Set-Cookie into the jar, and asks the session store who it is](./figures/parts.svg)
*Figure 10: The jar is in the browser, the session is at Orchard. The cookie is the only thing that joins them.*

The normal way, from the login on:

1. Sami types his name and password. The browser sends them in a POST to `/login`.
2. The dashboard checks them, draws a random number, and writes a session under this number into the **session store**: "this is Sami, until 10 pm".
3. The response has a header `Set-Cookie` with the number and the rules. The browser puts both into its **cookie jar**.
4. Sami clicks on his orders. The browser looks into the jar, finds a cookie that fits, and adds a header `Cookie` with the number to the request.
5. The dashboard has forgotten him. It reads the number, asks the store, and shows *his* orders.

Steps 4 and 5 repeat with each click. Nothing in the page has to ask for it.

## Reference cookie
| Parameter | Value | Origin |
|---|---|---|
| Dashboard | `https://dash.orchard.example` | set |
| Shops of the merchants | 500,000 at `https://NAME.orchard.example`, such as `candles.orchard.example` | set |
| Page of the man outside the fence | `https://win-balloons.example` | set |
| Name of the cookie | `__Host-session` | set |
| Its value: 8131 in the scene and in the toy programs | 32 random bytes, written as 43 characters | calc |
| Name, `=` and value | 14 + 1 + 43 = 58 B | calc |
| Rules | `Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=43200` | set |
| Life | 43,200 s = 12 h, from 10 am to 10 pm | calc |
| Way between browser and any of these servers | 40 ms in each direction | set |
| From the strange page's arrival to its picture request, and to its form | 1 ms and 2 ms | set |
| One page of the dashboard | 60 requests: the page, its scripts and pictures | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. 32 bytes make 43 characters because each character carries 6 bits: 256 / 6 = 42.7.

<a id="hs-07"></a>
## `HS-07` Set-Cookie
<!-- Header Syntax | One line, two headers | How a server hangs a tag on a browser, and what each rule on it means -->
A server hangs up a tag with one line in its response. The first part is the front, and everything after the first `;` is the back.

```http
HTTP/1.1 200 OK
Set-Cookie: __Host-session=YtfPWBkjfDag9qMukwDhprFGdF9u49EhxUef5UplKCs; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=43200
Cache-Control: no-store
```

The rules are called **attributes**. If one is missing, the browser takes a default, and two of the defaults surprise people.

| Attribute | Rule on the tag | What it says to the browser | If it's missing |
|---|---|---|---|
| `Domain=orchard.example` | only at this fair | show it to this domain and all its subdomains | only to the exact host that set it, which is *stricter* |
| `Path=/orders` | only in the food lane | show it for `/orders` and everything below | the folder of the address that set it, for `/account/login` that's `/account` |
| `Secure` | only behind a curtain | show it only over encrypted connections | over unencrypted ones too |
| `HttpOnly` | never read it out | send it, but don't let scripts in the page read it | scripts can read it |
| `SameSite=Lax` | sent from outside: only look | what to do if another site has caused the request | depends on the browser: say it always |
| `Max-Age=43200` | until 10 pm | throw it away after so many seconds | until the browser is closed, more or less |
| `Expires=` a date | until 10 pm | the older form of the same. If both are there, `Max-Age` wins | |

A response can hang up several tags, each in a `Set-Cookie` line of its own. An attribute that a browser doesn't know is skipped. That's how `SameSite`, which Chrome knows since version 51, could be added to a header from the nineties. It also means that a typing error in an attribute gives no error message anywhere.

**What may stand in a value.** The first `;` ends it, even between quotation marks: of `note="a;b"` only `"a` arrives, with the quotation mark. A server should also keep out spaces, commas, backslashes and letters such as `ë`, since programs treat them differently. If a text needs them, encode it first, for example as Base64. A further `=` does no harm: the name ends at the first one.

Sources: [[1]](#r1)[[2]](#r2)[[7]](#r7)[[8]](#r8)[[14]](#r14)

<a id="hs-08"></a>
## `HS-08` Cookie Header
<!-- Header Syntax |  | Why the server gets the front of the tag back, but never the rules -->
On the way back only the front is shown. All cookies that fit are put in one line, name and value, and nothing else.

```http
GET /orders HTTP/1.1
Host: dash.orchard.example
Cookie: __Host-session=YtfPWBkjfDag9qMukwDhprFGdF9u49EhxUef5UplKCs; lang=en
```

- **The server can't see the rules.** Was the cookie `Secure`? Who set it, and until when does it hold? The request doesn't say. So a server can't check that a cookie was set the way it wanted. It can only choose a name that makes some mistakes impossible (see [Cookie Prefixes](#jr-19)).
- **The value is text from outside.** A user can change it in the browser, and anybody with a program can send any value. A cookie `role=admin` is a wish and not a proof. That's why the reference cookie holds only a number that nobody can guess.
- **The page didn't write this line.** The browser added it, also for pictures and for forms. The programmer of a page doesn't see it happen, and neither does the user.

Sources: [[2]](#r2)

<a id="tr-09"></a>
## `TR-09` Domain & Path
<!-- Travel Rules | When the browser shows it | Why leaving out Domain is stricter than naming it -->
Each cookie belongs to a host. `Domain` doesn't narrow that down, it opens it.

![Four hosts and two cookies. The cookie without Domain is sent only to dash.orchard.example. The one with Domain=orchard.example is sent to dash, candles and orchard.example itself, and neither goes to win-balloons.example](./figures/hosts.svg)
*Figure 11: Without `Domain` the cookie stays with the host that set it. With it, every shop under orchard.example gets the cookie too. For a language that's fine. A login number would then go to every shop that Sami visits, and strangers run them.*

- **Host.** Without `Domain` the browser compares the whole name. With `Domain=orchard.example` it also accepts every name that ends in `.orchard.example`. A server can name its own domain or one above it, never a neighbor's.
- **Path.** `Path=/orders` fits `/orders` and `/orders/7`, but not `/ordersheet`: the comparison stops at a slash.
- **Port.** That's the number after the host, as in `localhost:3000`: one computer can run several servers, each behind a number. It plays no part. Two programs on ports 3000 and 8080 of one computer share their cookies, which explains many odd logins on developers' laptops.
- **A path is no wall.** Two applications under one host, `/shop` and `/blog`, can read each other's cookies with a little trick: a script in the blog opens a shop page in a frame and reads its cookies there, if they aren't `HttpOnly`. Whoever needs a wall takes another host, and leaves out `Domain`.

Sources: [[2]](#r2)[[7]](#r7)[[42]](#r42)

<a id="tr-10"></a>
## `TR-10` Secure & HttpOnly
<!-- Travel Rules |  | Two protections against copying, and what neither of them does -->
Both protect the number against somebody who wants to copy it, on two different ways.

| | `Secure` | `HttpOnly` |
|---|---|---|
| Protects against | somebody on the way: in the café's Wi-Fi, at a provider | a hostile script in the page itself |
| How | the browser leaves the cookie out if the address begins with `http://` | a script that asks for the page's cookies (`document.cookie`) isn't told about this one |
| Doesn't help against | a copy out of the browser's files or a recorded log | a script that doesn't read the number, but sends orders from the page right away |
| Price | the site has to be reachable over [HTTPS](../../../security/cryptography-in-practice/tls-https/README.md) everywhere | the page's own scripts can't read it either |

`Secure` keeps the number from being read. It doesn't keep somebody on the way from *planting* one: they answer an unencrypted request to any host of the site and set a cookie in its name. Against that, the site sends the header `Strict-Transport-Security` with `includeSubDomains`, so that the browser no longer makes unencrypted requests ([Security Headers](../../../security/web-defenses/security-headers/README.md)). Its accident: browsers that have seen the header can no longer reach a subdomain that doesn't offer HTTPS yet. The standard itself warns of this [[43]](#r43).

For a login cookie there's no reason to leave out either of them. A cookie such as `lang=en`, which scripts have to read, goes without `HttpOnly`.

How a hostile script gets into a page is told in [Cross-Site Scripting](../../../security/web-vulnerabilities/cross-site-scripting/README.md). `HttpOnly` makes such an attack smaller. It doesn't end it: somebody who walks along beside Sami can't learn the number, but can still say "come, let's order something" when he stands at the counter.

Sources: [[2]](#r2)[[7]](#r7)

<a id="tr-11"></a>
## `TR-11` SameSite
<!-- Travel Rules |  | Which errands the browser runs with the tag, and which without it -->
This is the rule against the man outside the fence. It asks: which page has caused this request?

If the page and the target belong to the same site, the request is **same-site**, and the rule lets everything pass. If not, it's **cross-site**, and the value decides:

| | `Strict` | `Lax` | `None` |
|---|---|---|---|
| In a sentence | never, if another site sends you | only if you go there to look | always |
| Click on a link on another site (GET, opens a page) | no | **yes** | yes |
| Form on another site (POST, opens a page) | no | no | **yes** |
| Picture, script or frame on another site | no | no | yes, if the browser allows third-party cookies |
| Condition | | | works only with `Secure` |
| Take it for | a second cookie that's needed for dangerous actions | the login | a widget that has to know its user inside other websites |

- **Why not always `Strict`?** A colleague sends Sami a link to an order. He clicks it in his web mail, and the dashboard shows him the login page, although he's logged in. With `Lax` it opens.
- **Why isn't `Lax` enough on its own?** It lets every GET through that opens a page. If the dashboard had an address such as `GET /supplies/order?count=5`, the man outside would only need a link. GET must not change anything.
- **A site isn't a host.** `candles.orchard.example` and `dash.orchard.example` are the same site. A strange merchant's shop there can send a form to the dashboard, and it carries all three kinds of cookie. `SameSite` keeps out strangers and not neighbors.

An application that moves money needs a second check beside it, such as a random number in each form, or a look at the header `Origin`, in which the browser names the exact host of the page that's sending. Unlike `SameSite`, it tells `candles.orchard.example` from the dashboard: accept a POST only if it says `https://dash.orchard.example`. [Cross-Site Request Forgery](../../../security/web-vulnerabilities/cross-site-request-forgery/README.md) shows how.

Sources: [[2]](#r2)

<a id="cj-12"></a>
## `CJ-12` Expiry & Deletion
<!-- Cookie Jar | From first day to last | How long a cookie lives, and why deleting one so often fails -->
`Set-Cookie` has no command for deleting. The server sets the cookie once more, with an end that lies in the past:

```http
Set-Cookie: __Host-session=; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=0
```

- **It has to be the same cookie.** The browser knows a cookie by its name, its domain and its path. If one of them differs, it stores a second cookie, sees that it's over, and throws that one away. The old one stays. This is the usual reason for "logout doesn't work".
- **A cookie without an end** is called a session cookie, and it should go when the browser is closed. But browsers that reopen yesterday's tabs also bring back these cookies. So the end that counts has to be written into the session store.
- **Long lives are cut.** Browsers should keep no cookie longer than 400 days after it was last set. Safari keeps a cookie that was written by a script for at most 7 days.
- **There's also a broom.** A logout can send the header `Clear-Site-Data: "cookies"`. It can't pick one cookie: it empties the whole registered domain with all subdomains.
- **Deleting isn't logging out.** A logout strikes the session out of the store and deletes the cookie. It strikes first: if the second step fails, the number is dead all the same. A logout that only deletes the cookie leaves every copy working, as at the fair.

Sources: [[2]](#r2)[[7]](#r7)[[36]](#r36)[[38]](#r38)

<a id="pr-13"></a>
## `PR-13` Session ID or Signed Value
<!-- Production | What a team decides | What goes onto the tag: a number, or the facts themselves -->
The tag can hold a number that stands in a book, or it can hold the facts and a signature that only the server can make.

![An orange wristband of silicone on a gray table, with the word Compass and a symbol for contactless reading](./figures/wristband.jpg)
*Figure 12: The same idea on a wrist. Compass is the fare card of Vancouver's trains and buses, here as a wristband: the wearer shows it at each gate, and nobody asks for a name. Photo: Emma0mb, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Compass_Card_Wristband_Concession.jpg). Scaled down.*

| | Session ID | Signed value |
|---|---|---|
| In the cookie | 43 random characters | user, end, and a signature over both |
| Each request | asks the session store | checks the signature, no question to anybody |
| End it at once | strike out one line | not possible without a list of the ended ones, which is a store again |
| Log everybody out at once | empty the store | change the key: every signature made with the old one is wrong from then on |
| Size | 58 B | often several hundred bytes, on each request |
| Take it for | logins | facts that may be a few minutes old |

For a login that has to be ended when a laptop is stolen, take the ID. [Stateless vs Stateful Services](../../../system-design/core-trade-offs/stateless-vs-stateful-services/README.md) computes both ways, and [Server-Side Sessions](../../../security/authentication/server-side-sessions/README.md) shows the store.

And two cases in which the answer is "no cookie at all". A program that calls an interface isn't a browser, has no jar and no person to log in: it sends an [API key](../../../security/authentication/api-keys/README.md) in the header `Authorization`. And large things such as a cart with 40 lines belong in the store, since a cookie travels with each picture.

<a id="pr-14"></a>
## `PR-14` Setting It in Practice
<!-- Production |  | Four recipes, and the most common accident of each -->
Most cookies of a company fall into four kinds.

| For | Line | The accident next to it |
|---|---|---|
| Login | `__Host-session=…; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=43200` | not drawing a new number at the login. Whoever planted the old number before is logged in too |
| Language, light or dark | `lang=en; Path=/; Secure; SameSite=Lax; Max-Age=31536000` | using it for a decision about rights |
| Login for several subdomains | `__Secure-sso=…; Domain=orchard.example; Path=/; Secure; HttpOnly; SameSite=Lax` | one subdomain is a customer's page or a forgotten test server: it receives the number |
| Widget inside other websites | `__Host-chat=…; Path=/; Secure; HttpOnly; SameSite=None; Partitioned` | expecting it to know the user again on the next website: `Partitioned` means one separate tag per website |

- **State each attribute**, also when it equals the default. Defaults differ between browsers and change without your release.
- **A response with a personal `Set-Cookie` gets `Cache-Control: no-store`.** `Set-Cookie` by itself doesn't keep a shared cache from storing the response. A cache that does so hangs the same tag on the next hundred visitors. [HTTP Caching](../http-caching/README.md) tells the rest.
- **On `http://localhost`**, which is the developer's own computer, nothing travels over a network. So most browsers let `Secure` cookies pass there without encryption, and Safari doesn't.

Which requests carry a cookie has been told in tables so far. What does it look like in the second in which the trap snaps shut, and what does a jar look like from inside?

Sources: [[2]](#r2)[[8]](#r8)[[35]](#r35)

# Level 3: Under the hood
The same day at the dashboard, now with a clock. Two documents describe what a browser has to do. **RFC 6265** from April 2011 is the published standard. Its successor, the draft **rfc6265bis**, is what today's browsers follow. Version 22 of December 2025 was in its final review at the RFC Editor on December 23, 2026, so it may have a number of its own by now. `SameSite`, the prefixes and the limit of 400 days are only in the draft.

| | RFC 6265 (2011) | Draft rfc6265bis-22 | Chromium 159, in its source |
|---|---|---|---|
| Name and value of one cookie | room for at least 4,096 B, attributes included | more than 4,096 B: refused | 4,096 B |
| One attribute | | longer than 1,024 B: ignored | 1,024 B |
| Cookies of one domain | at least 50 | at least 50 | above 180 the browser deletes 30 or more |
| Cookies in all | at least 3,000 | at least 3,000 | above 3,300 it deletes 300, but none that was used in the last 30 days |
| Longest life | no limit | 400 days | 400 days |
| `SameSite` missing | attribute unknown | treated like `Lax` | like `Lax`, with an exception of 2 minutes |
| `Secure` cookie from an `http` page | accepted | refused | |

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[5]](#r5)[[6]](#r6)

<a id="sm-15"></a>
## `SM-15` One Day in Slow Motion
<!-- Slow Motion | A day with a clock | Which of three cookies travel with four requests, to the millisecond -->
Sami logs in at ten, and at one o'clock a man calls over the fence. To compare the three values of `SameSite`, the dashboard hands out the number three times at this login, in cookies called `Strict`, `Lax` and `None`. All three are `Secure` and live for 12 hours.

![An animation in eight steps. The three cookies wait in the jar. With a click in the dashboard all three travel. With a link from mail.example Lax and None travel. A picture and a form on win-balloons.example bring only None to the dashboard, which books 15 euros. In the evening all three are gone](./figures/day.svg)
*Figure 13: What decides isn't the number and isn't the target. It's the page on the left that sends. Times from day.py.*

| Time | What happens | At the fair | Strict | Lax | None |
|---|---|---|:-:|:-:|:-:|
| 10:00:00.080 | the answer to the login arrives, three cookies go into the jar | Rosa hangs up the tag | | | |
| 11:00:00.000 | Sami clicks inside the dashboard: `GET /orders` | he goes to a booth by himself | yes | yes | yes |
| 12:00:00.000 | he clicks a link in his web mail: `GET /orders/7` | "Have a look at the lanterns!" | no | yes | yes |
| 13:00:00.080 | he has opened `win-balloons.example`, and the page is there | a man stands at the fence | | | |
| 13:00:00.081 | the page wants a picture from the dashboard: `GET /logo.png` | "Bring me the poster!" | no | no | yes |
| 13:00:00.082 | its form sends itself: `POST /supplies` | "Quick! Five balloons, booth 12!" | no | no | yes |
| 13:00:00.122 | the order arrives. With `None` the dashboard finds 8131 and books 15 euros. With one of the others it finds no cookie and asks for a login | Milo reads the tag, or sees a stranger | | | |
| 22:00:00.080 | 43,200 s after the login all three have ended | the tag goes into the bin | | | |

This is the whole trap, as it stands in the page of the man outside:

```html
<form action="https://dash.orchard.example/supplies" method="post">
  <input type="hidden" name="item" value="balloon">
  <input type="hidden" name="count" value="5">
</form>
<script>document.forms[0].submit()</script>
```

And this is what reaches the dashboard if the cookie says `None`. The browser tells the truth about the sender in `Origin`, but only a server that reads the line notices.

```http
POST /supplies HTTP/1.1
Host: dash.orchard.example
Origin: https://win-balloons.example
Content-Type: application/x-www-form-urlencoded
Content-Length: 20
Cookie: None=8131

item=balloon&count=5
```

Between opening the page and the order lie 122 ms, and Sami has clicked nothing in it. His window jumps to the dashboard's answer, but by then the order is booked. The attacker sees neither the cookie nor the answer. For an order he doesn't need to. The times follow from the reference table: 80 ms until the strange page is there, 2 ms until its form is sent, 40 ms to the dashboard.

The picture at 13:00:00.081 holds for a browser that lets third-party cookies through, as Chrome does unless its user has changed that. Safari would leave the cookie out there. The form opens a new page, so it isn't a foreign part of a page, and that blocking doesn't apply to it.

```text
$ python3 day.py
leaves        arrives       request         cookies that travel
11:00:00.000  11:00:00.040  GET /orders     Strict, Lax, None  Sami clicks inside the dashboard
12:00:00.000  12:00:00.040  GET /orders/7   Lax, None          a link in his web mail
13:00:00.081  13:00:00.121  GET /logo.png   None               a picture on a strange page
13:00:00.082  13:00:00.122  POST /supplies  None               a form that sends itself
```

Sources: [[2]](#r2)[[15]](#r15)[[19]](#r19)

<a id="sm-16"></a>
## `SM-16` GitHub's Three Cookies
<!-- Slow Motion |  | What a real login page hangs on you before you've typed a letter -->
What does a big site write on the back of its tags? This is the answer of `https://github.com/login` on December 24, 2026 (GMT). The long values are cut off, and the other header lines are left out.

```http
HTTP/1.1 200 OK
Date: Thu, 24 Dec 2026 02:06:12 GMT
Cache-Control: no-store
Set-Cookie: _gh_sess=ckWRa%2FTw2x...; path=/; HttpOnly; secure; SameSite=Lax
Set-Cookie: _octo=GH1.1.236977...; expires=Fri, 24 Dec 2027 02:06:12 GMT; domain=.github.com; path=/; secure; SameSite=Lax
Set-Cookie: logged_in=no; expires=Fri, 24 Dec 2027 02:06:12 GMT; domain=.github.com; path=/; HttpOnly; secure; SameSite=Lax
```

| | `_gh_sess` | `_octo` | `logged_in` |
|---|---|---|---|
| Goes to | only `github.com` itself, since `domain` is missing | `github.com` and every subdomain | the same |
| Lives until | the browser is closed | 365 days later, under the limit of 400 | the same |
| Scripts can read it | no | **yes** | no |
| From another site | only with a click that opens a page | the same | the same |

- **The session doesn't leave its host, two others do.** `raw.` or `gist.github.com` can see *that* somebody is logged in, but not get at the session. This is our reading of the rules, GitHub's page doesn't explain it.
- **Capitals don't matter in attributes.** `secure` and `path` work like `Secure` and `Path`. In names and values they do matter.
- **The dot in `.github.com` is ignored.** It comes from an older standard. `domain=github.com` means the same today.
- **`no-store` stands next to it.** No cache may keep this response, so nobody gets somebody else's `_gh_sess`.

Sources: [[2]](#r2)[[4]](#r4)

<a id="jr-17"></a>
## `JR-17` Storage & Retrieval
<!-- Inside the Jar | How a browser decides | The two algorithms, and the four fields that make a cookie the same one -->
The jar is a table, and two procedures work on it: one when a response arrives, one before each request leaves. After the login at the dashboard it holds these rows:

| Name | Domain | Host-only | Path | Ends | Secure | HttpOnly | SameSite |
|---|---|---|---|---|---|---|---|
| `__Host-session` | dash.orchard.example | yes | / | 22:00:00 | yes | yes | Lax |
| `lang` | orchard.example | no | / | in a year | yes | no | Lax |

The first four columns are the key. In RFC 6265 the key was name, domain and path, and the draft adds the host-only flag. The rest can be overwritten.

**Storing.** The draft has 24 steps. These decide in practice, in this order: refuse more than 4,096 B, work out the end, refuse a `Domain` that's a public suffix or not above this host, refuse `Secure` from an unencrypted page, refuse `None` without `Secure`, check the prefix of the name. Only then does the browser look for a row with the same key. If there's one, the new cookie takes its place and *keeps the old creation time*.

**Sending.** Each row has to pass six questions, and one "no" keeps the cookie at home. The last column asks them for the balloon form of 13:00, with the cookie `__Host-session`.

| | Question | Field in the row | The balloon form |
|---:|---|---|---|
| 1 | Has it not ended yet? | Ends | yes, it holds until 22:00 |
| 2 | Is the host equal? With `Domain`, a subdomain will do | Domain, Host-only | yes, `dash.orchard.example` |
| 3 | Does the path fit? | Path | yes, `/` fits everything |
| 4 | If `Secure`: is the way encrypted? | Secure | yes, `https` |
| 5 | If `HttpOnly`: is it a request, and not a script that wants to read? | HttpOnly | yes, a request |
| 6 | Is it the same site, or `None`? If not: is it `Lax`, with a GET that opens a page? | SameSite | **no**: another site, `Lax`, but a POST |

Only the last question has a second chance, and only for `Lax`. The balloon form fails there, so 8131 stays at home.

At the end the browser sorts: the longest path first, and among equal paths the oldest first. Chromium's source does exactly that. The draft only says "SHOULD", and no server should build on the order. Some do all the same (see [Two Cookies, One Name](#df-22)).

One more detail matters for whoever tests `SameSite`: an address that was typed in or opened from a bookmark has no page that sends it, so it counts as same-site. A reload keeps the status that the first visit had. If Sami came from his web mail, `Strict` stays at home after F5 as well.

Sources: [[1]](#r1)[[2]](#r2)[[5]](#r5)

<a id="jr-18"></a>
## `JR-18` Public Suffix List
<!-- Inside the Jar |  | Why nobody may hang up a tag for all of co.uk, and what a site is -->
Nobody may hang up a tag that every fair in the country accepts. If `win-balloons.example` could set a cookie with `Domain=example`, each `.example` address would receive it. For `com` a simple rule would do: at least one dot. But under `co.uk` everybody can register names too, so `Domain=co.uk` has a dot and is just as bad.

No rule can compute that. So there's a list, kept as a community project and built into the browsers: the **Public Suffix List**. The version of December 22, 2026 has 10,632 rules (**calc**, lines without comments). It does two jobs:

- **It limits `Domain`.** A cookie for a public suffix is refused, unless the host itself bears exactly this name. Then it becomes a host-only cookie.
- **It defines the site.** A site is the longest suffix that fits and one name more. If no rule fits, the last part of the name counts as the suffix. `SameSite` compares sites.

| Host | Suffix | Site |
|---|---|---|
| `dash.orchard.example` | `example` (not listed, so the last part counts) | `orchard.example` |
| `www.fair.co.uk` | `co.uk` | `fair.co.uk` |
| `ana.github.io` | `github.io` | `ana.github.io` |

The list also has a private part. `github.io` is on it, and `myshopify.com`, because strangers have their pages under both. So `ana.github.io` and `ben.github.io` are different sites, and neither can set a cookie for the other. Orchard's shops under `*.orchard.example` don't have this protection. It could move them to `orchard-shops.example` and enter this name in the list. The dashboard's own domain must not be on it, or its cookies with `Domain=orchard.example` would be refused.

The price of a list: it's part of the browser, so a new entry only works after an update. An old browser goes on treating the shops as one site.

Sources: [[2]](#r2)[[11]](#r11)[[39]](#r39)

<a id="jr-19"></a>
## `JR-19` Cookie Prefixes
<!-- Inside the Jar |  | How a name can promise what the server can't see -->
A booth can't look at the back of a tag. But suppose that nobody could hang up a tag whose number starts with "H" unless its back held certain rules. Then the front would tell. That's what a prefix does: the browser refuses the cookie if the name and the rules don't fit.

| The name begins with | The browser demands | What the server knows then |
|---|---|---|
| `__Secure-` | `Secure`, set over an encrypted connection | nobody on an open Wi-Fi has planted it |
| `__Host-` | the same, `Path=/`, and no `Domain` | this very host has set it, no subdomain and no neighbor |
| `__Http-` | `Secure` and `HttpOnly` | it came in a response, not from a script |
| `__Host-Http-` | all of these together | this host's server has set it |

`__Host-` works in Chrome since version 49, in Firefox since 50 and in Safari since 13. The two with `Http` are newer: Chrome 140 and Firefox 143, but not Safari. They aren't in version 22 of the draft either. A browser that doesn't know a prefix treats it as an ordinary name, so nothing breaks, but nothing is promised.

**The promise ends at a server that tidies up names.** A neighbor can set a cookie whose name begins with an invisible space, the Unicode character U+2000, and goes on with `__Host-session`. For the browser that's an ordinary name. Django 5.2 cuts off such spaces with Python's `strip()`, sees `__Host-session` twice, and takes the last. PortSwigger published this in 2025, and Django answered that nobody should allow cookies from subdomains that they don't trust. So the server compares names byte for byte, and strangers get another domain.

`__Host-` costs one thing. The cookie can't be shared between subdomains. An `sso` cookie for all of `orchard.example` can only have `__Secure-`, and then each subdomain can overwrite it.

Sources: [[2]](#r2)[[7]](#r7)[[8]](#r8)[[32]](#r32)[[41]](#r41)

<a id="jr-20"></a>
## `JR-20` Cost of 20 Cookies
<!-- Inside the Jar |  | Why one byte more per cookie can cost 152 KB on every page -->
Each picture carries all tags too. A page of the dashboard makes 60 requests, and many real sites have collected 20 cookies: login, language, tests, statistics. What does it cost if each of them has 100 B?

**Over [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md)** the line is written out each time. It has 8 + 20 × 100 + 19 × 2 + 2 = 2,048 B, and 60 of them make 122,880 B. At 10 Mbit/s upwards that takes 98 ms (**calc**). It goes in the direction in which home connections are slowest.

**[HTTP/2](../../../networking/http-versions/http-2/README.md)** has a memory. Both ends keep a table of the header fields that they've already seen, and a repeated field shrinks to a number of one byte. Browsers put each cookie into the table on its own. So the first request pays 20 × 102 B, and the other 59 pay 20 B each: 2,040 + 1,180 = 3,220 B. That's 38 times less.

But the table has a size: 4,096 B, unless the server allows more. Each entry counts with its name, its value and 32 B on top, and if a new one doesn't fit, the oldest falls out. The other fields of the request take 800 B here. So for 20 cookies there's room for (4,096 − 800) / 20 − 6 − 32 = 126 B each.

![A graph. With HTTP/1.1 the bytes of the cookies rise evenly from 51 to 243 KB. With HTTP/2 they stay under 4 KB up to 126 B per cookie and then jump to the line of HTTP/1.1. Measured points of nghttp2 follow the same jump, a little lower](./figures/bytes.svg)
*Figure 14: Up to 126 B per cookie HTTP/2 saves nearly everything, and from 127 B nothing at all, because the full table then throws out each field just before it's needed again. The curves are computed by cookie_bytes.py, the points are measured with a real HTTP/2 library by h2_real.py.*

With 127 B the cookies and the other fields need 20 × 165 + 800 = 4,100 B, and that's 4 B too many. When the last cookie goes in, the oldest entry falls out: the name of the host. In the next request it's missing, goes in again, and pushes out the next field. **Every request runs once around the table and finds nothing.** The cookies jump from 3,740 to 156,000 B. That's 152 KB more on each page, because of 20 B.

```text
$ python3 cookie_bytes.py
one cookie  Cookie line   HTTP/1.1, 60 requests   HTTP/2, 60 requests   its other fields
    40 B         848 B              50,880 B               2,020 B              972 B
    60 B       1,248 B              74,880 B               2,420 B              972 B
    80 B       1,648 B              98,880 B               2,820 B              972 B
   100 B       2,048 B             122,880 B               3,220 B              972 B
   110 B       2,248 B             134,880 B               3,420 B              972 B
   120 B       2,448 B             146,880 B               3,620 B              972 B
   130 B       2,648 B             158,880 B             159,600 B           22,920 B
   140 B       2,848 B             170,880 B             171,600 B           22,920 B
   160 B       3,248 B             194,880 B             195,600 B           22,920 B
   200 B       4,048 B             242,880 B             243,600 B           22,920 B
   300 B       6,048 B             362,880 B             364,800 B           22,920 B
   400 B       8,048 B             482,880 B             484,800 B           22,920 B
the other fields take 800 B of the table, so 20 cookies fit up to 126 B each
```

The last column is what the ten other fields cost on the way in all 60 requests, and not their 800 B of room in the table. They miss too, so they jump from 972 to 22,920 B.

Is that only a toy? The same 60 requests, sent with the library nghttp2 inside Node, and counted at the socket:

```text
$ python3 h2_real.py
60 B each: 2,073 B more than without cookies
100 B each: 2,630 B more than without cookies
120 B each: 2,914 B more than without cookies
140 B each: 139,780 B more than without cookies
200 B each: 191,560 B more than without cookies
400 B each: 361,720 B more than without cookies
140 B each, and the server allows a table of 65,536 B:
  the sender keeps its own limit: 139,780 B more
  the sender uses 65,536 B too: 3,195 B more
Node 26.14.0, nghttp2 1.71.0
```

The jump is there. The numbers are lower than in the model because nghttp2 also packs letters more tightly (Huffman coding, which the model leaves out). At 120 B it's 2,914 B and at 140 B 139,780 B. Two conditions: both programs send ten other fields of a browser's usual size, and one connection carries all requests.

| Cure | At 20 cookies of 140 B | Where it doesn't help |
|---|---|---|
| Halve the values: one ID instead of five facts | under 3 KB per page | |
| A larger table: the server allows it, the sender has to use it | 3,195 B per page (measured), for more memory per connection | HTTP/1.1 has no table. A sender may stay at its own limit, as nghttp2 does by default. Chromium's code takes over what the server allows |
| Pictures from another site without cookies | only the requests that stay pay | a new connection costs a few round trips |

**And above it there's a wall.** Servers limit a header line. NGINX takes 8 KB by default and answers a longer one with status 400. 20 cookies of 400 B make 8,048 B, just below. One more cookie, and over HTTP/1.1 each request of this user fails, also the one that should delete cookies. Then the user has to empty the jar, or you raise `large_client_header_buffers`, send the deletions, and lower it again. So count bytes before you add number 21.

Sources: [[9]](#r9)[[10]](#r10)[[33]](#r33)[[37]](#r37)[[40]](#r40)

<a id="df-21"></a>
## `DF-21` Lax by Default
<!-- Defaults & Doubt | Where browsers disagree | What happens if SameSite is missing, in three browsers and in the first two minutes -->
Most cookies in the world were written before `SameSite` existed. What should a browser do with a tag that has no fifth rule? The draft says: treat it like `Lax`. Only Chromium does it by default.

| | Chrome | Firefox | Safari |
|---|---|---|---|
| Missing `SameSite` is treated like `Lax` | since 80 | only behind a setting (since 69) | no |
| `None` is refused without `Secure` | since 80 | since 131 | no |
| `http` and `https` of one domain are different sites | since 91 | only behind a setting (since 79) | no |
| `Partitioned` | since 114 | since 141 | since 26.2 |

So a cookie without the attribute is protected in Chrome and not in Firefox and Safari. A test in one browser proves nothing about the others.

**The two minutes.** Even in Chrome the default isn't the same as a written `Lax`. Some login systems send the user back with a POST from another site, and their fresh cookies would have been missing there. So a cookie *without* the attribute still travels with such a POST during its first 2 minutes. In Chromium's source the constant is called `kLaxAllowUnsafeMaxAge`. The balloon form would work in the first 120 seconds after the login, and a tester who tries it after three minutes sees a protected cookie. Write `SameSite=Lax`, and the exception is gone.

Sources: [[2]](#r2)[[6]](#r6)[[8]](#r8)

<a id="df-22"></a>
## `DF-22` Two Cookies, One Name
<!-- Defaults & Doubt |  | Which one a server believes if a neighbor has planted a second -->
A guest can wear two tags that look alike. The names are equal, and only the back differs: one is for `dash.orchard.example`, one for all of `orchard.example`. The request then carries both, and the server doesn't see which is which.

```http
Cookie: session=6666; session=8131
```

Whoever controls one shop under `orchard.example` can cause this: their script sets `session=6666; Domain=orchard.example; Path=/supplies`. `6666` is a genuine session, their own.

![The dashboard sets session=8131 for its own host, a shop sets session=6666 for all hosts and the path /supplies. Both lie apart in the jar. In the request only two equal names arrive, and the dashboard takes 6666](./figures/toss.svg)
*Figure 15: In the jar the two are easy to tell apart. On the way to the server the difference is lost.*

Which one counts?

| Program | It takes | From its source |
|---|---|---|
| Rack 3.2 (Ruby on Rails) | the first | `unless cookies.key?(key)` |
| Go 1.27, `r.Cookie("session")` | the first | returns inside the loop |
| npm package `cookie` 1.0 (Express) | the first | `if (obj[key] === undefined)` |
| Python, `http.cookies` | the last | run in [Break It](#by-29) |
| Django 5.2 | the last | `cookiedict[key] = …` |

Python's parser also gives up at the first cookie that it can't read. From `x={"a":1}; session=8131` it returns no `session` at all, so one careless cookie of a neighbor logs Sami out.

**Neither of the two is safe.** With a longer path the planted cookie comes first. With the same path and a later birth it comes last. The attacker chooses. If they win, Sami works in *their* account without noticing, and the bank account that he enters there is entered at theirs.

`SameSite` doesn't help, because the shop is the same site. `HttpOnly` doesn't either: it protects the old cookie from being read and overwritten, and here a second one appears beside it.

**Refusing two equal names isn't enough.** All hosts of one site share the 180 places in Chromium's jar. A shop's script can hang up 180 cookies of its own. Chromium then throws out those without `Secure` first, and after them the ones that weren't used for longest. So the script makes its cookies `Secure`, and Sami's session, unused for a while, falls out. Then the script removes its 180 and plants `session=6666`, which now arrives alone. The server sees nothing odd.

| Protection | Planted number | Flooded jar |
|---|---|---|
| Server refuses two equal names | stops it | doesn't see it |
| Name with `__Host-` | the browser refuses it | Sami is logged out, but nothing foreign gets in |
| A registered domain of their own for the shops | can't happen: a shop can't set a cookie for `orchard.example` | can't happen: its cookies count for another site |

Sources: [[2]](#r2)[[5]](#r5)[[25]](#r25)[[29]](#r29)[[30]](#r30)[[31]](#r31)[[32]](#r32)

<a id="df-23"></a>
## `DF-23` Third-Party Cookies
<!-- Defaults & Doubt |  | What was announced, what was done, and what's left of the photographer -->
The photographer needs three things: a stand on many pages (a picture, a button, a script), a cookie with `SameSite=None`, and a browser that lets it through. The third has been fought over for more than 25 years.

![A timeline from 1997 to 2025 with plans as empty circles and facts as full ones. Safari has blocked third-party cookies since March 2020, Firefox has separated them since June 2022. Chrome announced their end in January 2020, blocked them for 1 % of its browsers as a test from January 2024, proposed a choice instead in July 2024, and in April 2025 stayed with what it had](./figures/third-party.svg)
*Figure 16: Full circles happened, empty ones were announced. Chrome's end of third-party cookies got as far as a test with 1 % of its browsers. Dates from the vendors' own pages.*

As of December 2026:

- **Safari** blocks all of them by default, since version 13.1 of March 24, 2020.
- **Firefox** keeps a jar of its own for each website you visit, on the desktop by default since June 14, 2022. The photographer gets his cookie back, but only at the same fair.
- **Chrome** lets them through, except in Incognito mode. On January 4, 2024 it began to block them by default for 1 % of its browsers, as a test. All others were to follow in the second half of that year, and that didn't happen. On April 22, 2025 Google decided to "maintain our current approach" and not to show a new prompt. On October 17, 2025 it announced that most of the tools that should have replaced them will be retired. We found no later change on Google's pages.

**What replaces the honest uses.** A help chat inside a shop needs a memory, but not across shops. For this there's `Partitioned` (its name in the plans was CHIPS). The browser adds the site in the address bar to the key of the cookie:

```http
Set-Cookie: __Host-chat=c_51; Path=/; Secure; HttpOnly; SameSite=None; Partitioned
```

| In the address bar | Key in the jar | The chat reads |
|---|---|---|
| `lanterns.example` | (lanterns.example, chat.example, `__Host-chat`) | c_51 |
| `horses.example` | (horses.example, chat.example, `__Host-chat`) | nothing, a new guest |

**The law asks a different question.** The EU's directive 2002/58, in the wording of 2009, allows storing or reading something on a user's device only with consent, unless it's strictly necessary for a service that the user has asked for. It speaks of neither cookies nor third parties. So a login cookie needs no banner, and a statistics cookie of the site itself may need one. Each member state has put this into a law of its own.

Sources: [[13]](#r13)[[14]](#r14)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)[[19]](#r19)[[20]](#r20)[[21]](#r21)[[34]](#r34)[[44]](#r44)

<a id="rc-24"></a>
## `RC-24` Firesheep, October 2010
<!-- Real Cases | Four tags that went wrong | How a double click made strangers in a café into you -->
The rule that was missing: **behind a curtain, always, and not only at the entrance** (`Secure`, and HTTPS on every page).

**What people saw.** On October 24, 2010 Eric Butler showed a small extension for Firefox at a conference. You sat down in an open Wi-Fi and pressed "Start Capturing". As soon as somebody in the room opened a site that the extension knew, their name and photo appeared in a sidebar. A double click, and you were logged in as them.

**What happened inside.** The sites encrypted the login itself, so the password was safe. After that they went on unencrypted, and each request carried the cookie. In Butler's words, on an open wireless network "cookies are basically shouted through the air".

```mermaid
sequenceDiagram
    participant S as Laptop in the café
    participant C as Copycat, same Wi-Fi
    participant W as Website
    S->>W: login with password (encrypted)
    W-->>S: Set-Cookie: session=8131
    S->>W: GET /home, Cookie: session=8131 (readable)
    Note over C: reads along
    C->>W: GET /home, Cookie: session=8131
    W-->>C: Hello Sami!
```
*Figure 17: The password never leaked. It didn't have to, since the number is enough. The number is from the scene.*

**The cause.** The cookies were sent on unencrypted requests. That's what a browser does if the server hasn't said `Secure`, and a site with unencrypted pages can't say it.

**What was changed.** Take Facebook, which Butler's post names. On January 26, 2011 it offered HTTPS for the whole site as an option, recommended for "coffee shops, airports, libraries or schools". The post doesn't mention Firesheep. On July 31, 2013 HTTPS became the default for all users, and the login cookies got the attribute `Secure`. That created a new problem: an unencrypted request now arrived without a cookie, and the server couldn't tell a stranger from a user. So Facebook added a second cookie, `csm`, that goes along everywhere and whose value doesn't matter. Its presence says "send this one to HTTPS".

In the language of the fair: Rosa handed over the tag behind a curtain, and then Sami carried it openly past thirty booths.

Sources: [[22]](#r22)[[23]](#r23)[[24]](#r24)

<a id="rc-25"></a>
## `RC-25` GitHub Pages, April 2013
<!-- Real Cases |  | Why GitHub moved every user's website to another domain -->
The rule that was missing: **no strangers under the domain that carries your session.**

**What people saw.** Users' websites lived at `NAME.github.com`. A security researcher, Egor Homakov, showed on his blog that such a page could log visitors out of GitHub and be a nuisance in other ways. On Friday, April 5, 2013 all these pages moved to `github.io`.

**What happened inside.** GitHub's session cookie had no `Domain` and was `HttpOnly`, so no page could read it. But a page could throw a second one beside it, in one line of JavaScript:

```http
GET /libgit2/libgit2 HTTP/1.1
Host: github.com
Cookie: logged_in=yes; _session=EVIL_SESSION_TOKEN; _session=THIS_IS_A_SESSION_TOKEN;
```

**The cause.** The request holds names and values, but no origin. And Rack, the layer below GitHub's application, took the first of the two.

**What was changed.** GitHub had long planned the move, against phishing and against cookies set by strangers' pages. Now it hurried. Until it was complete, GitHub looked at the raw line. If `_session` appeared twice, it answered with a redirect that deleted the cookie of `.github.com`. That failed for a cookie with `Path=/notifications`: the deletion for `/` didn't hit it, and the browser went around in circles. So GitHub deleted once for each part of the path, five `Set-Cookie` lines for `/libgit2/libgit2/pull/1457`. A second attack wrote the name as `_%73ession`. In the raw line the two names differ, but Rack decoded both to `_session`. So GitHub decoded every name itself before it compared. The third attack couldn't be stopped on the server at all: Chrome sent only the 180 newest cookies, so a script that set enough of its own knocked out the genuine session, and the planted one arrived alone (Figure 15 with only the lower row). For all of these there's one cure that lasts: another registered domain.

In the language of the fair: the renters of the booths next door could hang a second tag on Sami, and the keeper read the one on top.

Sources: [[25]](#r25)

<a id="rc-26"></a>
## `RC-26` Chrome's New Default, 2020
<!-- Real Cases |  | What it takes to change a default for the whole web -->
The rule that was missing: **say each attribute, so that a new default can't surprise you.**

**What people saw.** Sites whose cookies had to travel with requests from other sites had to add `SameSite=None; Secure`. Whoever didn't lost these cookies on the day on which Chrome switched its default for a visitor, without having changed a line.

| Date | What Chrome did |
|---|---|
| October 2019 | half of the users of two test versions get the new default |
| February 4, 2020 | Chrome 80 is released, with the change still switched off |
| Week of February 17 | the first small group of ordinary users gets it |
| March 2 and 9 | the group grows |
| **April 3** | **taken back**, "in light of the extraordinary global circumstances due to COVID-19" |
| May 28 | announced: it goes on on July 14 |
| July 14 | it starts again, for versions 80 and later |
| August 11 | the target is 100 % of users |

**The cause.** A default that protects everybody also hits everybody who relied on the old one. Chromium's page doesn't say which sites had broken by April, or how many. The only reason that it gives for the step back is the pandemic.

**What was changed.** The rule stayed the same, only the calendar moved. Chrome could go back because the default was a switch that its maker can turn for a share of the users at a time, without a new version. Companies got a policy with which they could keep the old behavior in their own browsers for a while.

In the language of the fair: all tags without a fifth rule were now read as if it stood there. And there was a trial at a few entrances first.

Sources: [[12]](#r12)

<a id="rc-27"></a>
## `RC-27` Okta's Support System, 2023
<!-- Real Cases |  | How recordings for the help desk became keys to five companies -->
The rule that was missing: **a recording of your requests contains your tags.** And: whoever has the book must be able to end every one of them at once.

**What people saw.** Okta runs logins for other companies. On September 29, 2023 the customer 1Password reported suspicious activity, on October 2 BeyondTrust did, and on October 12 a third one. On October 18 Cloudflare discovered an attack in its own Okta account.

**What happened inside.** When a login page misbehaves, support asks for a **HAR file**. It's a recording that the browser makes of all requests and responses, with all their headers. In it, this can be read in plain text:

```json
{"request": {"method": "GET", "url": "https://dash.orchard.example/orders",
             "headers": [{"name": "Cookie", "value": "__Host-session=YtfPWBkjfDag9qMukwDhprFGdF9u49EhxUef5UplKCs"}]}}
```

(Our example in the format of such a file, not Okta's data.) Neither `Secure` nor `HttpOnly` protects here: the browser itself has written it down. From September 28 to October 17 an attacker had access to files of 134 customers in Okta's support system. Some were HAR files with session tokens, and with these they took over the sessions of 5 customers.

**The cause.** The attacker used a service account, a login for programs, that could read support cases. An employee had been signed in to a personal Google profile in the browser of the work laptop, and the name and password of the service account had been saved there. Okta calls the compromise of this personal account or device "the most likely avenue". For 14 days its investigation found no suspicious downloads: opening a file through a case and through the tab "Files" leaves different entries in the log, and it had only looked for one kind.

| Date (2023) | |
|---|---|
| October 13 | BeyondTrust gives Okta an IP address of the attacker, and with it the other entries are found |
| October 17 | the service account is switched off, and the tokens in the known HAR files are revoked |
| October 19 | more downloaded files are found, and their tokens are revoked too |

**What was changed.** Okta switched off the account, forbade personal Google profiles in Chrome on its laptops, and extended its monitoring. It also released a protection as an option: an administrator's session is bound to the network, and whoever comes from another one has to log in again. Its advice for everybody is to remove cookies and tokens from a HAR file before sending it.

In the language of the fair: Sami sent the help desk a film of his evening, and in each picture you can read his tag.

Sources: [[26]](#r26)[[27]](#r27)[[28]](#r28)

# Build your own
You build Sami's browser: a cookie jar in Python that parses, stores, matches and forgets. No library is needed, only Python 3.9 or later. Save each program with a text editor under the name in its first line, all in one folder. Then open a terminal, go to this folder with `cd`, and type the line that begins with `$`, without the `$`. To read the code you need functions, dictionaries and a little about classes.

<a id="by-28"></a>
## `BY-28` A Jar in Four Steps
<!-- Build Your Own | Python, four files | Name and value, then host and path, then protection, then the sender -->
**Step 1: a string with tags.** The jar takes `Set-Cookie` apart and shows each cookie to everybody. That's the mistake that the next step repairs.

```python
# Step 1: a jar that keeps a name and a value, and shows them to everybody. Run: python3 step1.py


def parse(line):
    """'session=8131; Path=/; Secure' -> name, value, and the rules in lower case"""
    pair, *rest = line.split(";")
    name, _, value = pair.partition("=")
    rules = {}
    for part in rest:
        key, _, setting = part.partition("=")
        rules[key.strip().lower()] = setting.strip()
    return name.strip(), value.strip(), rules


class Jar:
    def __init__(self):
        self.cookies = {}

    def store(self, url, line):
        name, value, rules = parse(line)
        self.cookies[name] = {"name": name, "value": value}
        return "stored"

    def header(self, url):
        return "; ".join(f"{c['name']}={c['value']}" for c in self.cookies.values())


if __name__ == "__main__":
    print(parse("session=8131; Path=/; Secure; HttpOnly"))
    jar = Jar()
    jar.store("https://dash.orchard.example/login", "session=8131; Path=/; Secure; HttpOnly")
    jar.store("https://dash.orchard.example/login", "lang=en")
    print("to the dashboard :", jar.header("https://dash.orchard.example/orders"))
    print("to a stranger    :", jar.header("https://win-balloons.example/"))
```

```text
$ python3 step1.py
('session', '8131', {'path': '/', 'secure': '', 'httponly': ''})
to the dashboard : session=8131; lang=en
to a stranger    : session=8131; lang=en
```

The attributes are parsed, but nobody obeys them yet. The stranger gets 8131.

**Step 2: only at this fair, only in this lane.** The new class takes everything over from step 1 and replaces `store` and `header` with better ones (that's called inheritance). `urlsplit` cuts an address into host and path. Each cookie now has four fields as its key, and `travels` asks for host and path. Python dictionaries keep the place of a key that's overwritten, so an overwritten cookie stays as old as it was.

```python
# Step 2: which host, which path? Only matching cookies travel. Run: python3 step2.py
from urllib.parse import urlsplit

import step1

# The real list has thousands of rules. If none fits, the last part counts, as in "example".
SUFFIXES = {"example", "com", "co.uk", "github.io"}


def domain_match(host, domain):
    return host == domain or host.endswith("." + domain)


def path_match(path, rule):
    return path == rule or path.startswith(rule if rule.endswith("/") else rule + "/")


class Jar(step1.Jar):
    def store(self, url, line):
        name, value, rules = step1.parse(line)
        at = urlsplit(url)
        domain = rules.get("domain", "").lower().removeprefix(".") if "domain" in rules else ""
        if domain in SUFFIXES and domain != at.hostname:
            return f"refused: {domain} is a public suffix"
        if domain and not domain_match(at.hostname, domain):
            return f"refused: {at.hostname} isn't part of {domain}"
        path = rules.get("path", "")
        if not path.startswith("/"):                         # no Path: the folder of the page
            path = at.path[:at.path.rfind("/")] or "/"
        cookie = {"name": name, "value": value, "domain": domain or at.hostname,
                  "host_only": not domain, "path": path}
        return self.check(cookie, rules, at) or self.keep(cookie)

    def check(self, cookie, rules, at):
        """a reason to refuse the cookie, or None. Steps 3 and 4 add reasons"""

    def keep(self, cookie):
        key = cookie["name"], cookie["domain"], cookie["host_only"], cookie["path"]
        self.cookies[key] = cookie                           # same key: overwritten, keeps its place
        return "stored"

    def travels(self, cookie, at, **request):
        same_host = at.hostname == cookie["domain"]
        host_fits = same_host or (not cookie["host_only"] and domain_match(at.hostname, cookie["domain"]))
        return host_fits and path_match(at.path or "/", cookie["path"])

    def header(self, url, **request):
        at = urlsplit(url)
        fitting = [c for c in self.cookies.values() if self.travels(c, at, **request)]
        fitting.sort(key=lambda c: -len(c["path"]))          # longest path first, then the oldest
        return "; ".join(f"{c['name']}={c['value']}" for c in fitting) or "(none)"


if __name__ == "__main__":
    jar = Jar()
    login = "https://dash.orchard.example/login"
    print("session :", jar.store(login, "session=8131; Path=/"))
    print("lang    :", jar.store(login, "lang=en; Path=/; Domain=orchard.example"))
    print("draft   :", jar.store(login, "draft=7; Path=/orders"))
    print("all     :", jar.store(login, "all=1; Domain=example"))
    print("other   :", jar.store(login, "other=1; Domain=win-balloons.example"))
    print()
    for url in ("https://dash.orchard.example/orders/7", "https://dash.orchard.example/ordersheet",
                "https://candles.orchard.example/", "https://win-balloons.example/"):
        print(f"{url:41s} {jar.header(url)}")
    assert jar.header("https://dash.orchard.example/orders/7") == "draft=7; session=8131; lang=en"
    assert jar.header("https://win-balloons.example/") == "(none)"
```

```text
$ python3 step2.py
session : stored
lang    : stored
draft   : stored
all     : refused: example is a public suffix
other   : refused: dash.orchard.example isn't part of win-balloons.example

https://dash.orchard.example/orders/7     draft=7; session=8131; lang=en
https://dash.orchard.example/ordersheet   session=8131; lang=en
https://candles.orchard.example/          lang=en
https://win-balloons.example/             (none)
```

Two cookies are refused, and `/ordersheet` doesn't get the `draft` for `/orders`. `lang` also goes to the shop, because it has a `Domain`.

**Step 3: curtain, silence, ten o'clock.** Now `check` can refuse, and there's a clock.

```python
# Step 3: encrypted only, hidden from scripts, an end, and names that promise. Run: python3 step3.py
from email.utils import parsedate_to_datetime
from urllib.parse import urlsplit

import step2

DAY = 86_400


class Jar(step2.Jar):
    now = 0                                                  # the clock, in seconds since 1970

    def check(self, cookie, rules, at):
        cookie["secure"] = "secure" in rules
        cookie["http_only"] = "httponly" in rules
        if cookie["secure"] and at.scheme != "https":
            return "refused: Secure, but the connection isn't encrypted"
        prefix = cookie["name"].lower()
        if prefix.startswith(("__secure-", "__host-")) and not cookie["secure"]:
            return "refused: this name needs Secure"
        if prefix.startswith("__host-") and not (cookie["host_only"] and rules.get("path") == "/"):
            return "refused: __Host- needs Path=/ and no Domain"
        cookie["ends"] = None                                # None: until the browser closes
        if rules.get("max-age", "").removeprefix("-").isdecimal():   # Max-Age wins over Expires
            cookie["ends"] = self.now + min(int(rules["max-age"]), 400 * DAY)
        elif "expires" in rules:
            try:
                end = parsedate_to_datetime(rules["expires"]).timestamp()
                cookie["ends"] = min(end, self.now + 400 * DAY)
            except (TypeError, ValueError):                  # not a date: as if Expires weren't there
                pass

    def keep(self, cookie):
        super().keep(cookie)
        before = len(self.cookies)
        self.sweep()
        return "stored" if len(self.cookies) == before else "deleted"

    def sweep(self):
        self.cookies = {k: c for k, c in self.cookies.items() if c["ends"] is None or c["ends"] > self.now}

    def travels(self, cookie, at, script=False, **request):
        if cookie["secure"] and at.scheme != "https" or cookie["http_only"] and script:
            return False
        return super().travels(cookie, at, **request)

    def header(self, url, **request):
        self.sweep()
        return super().header(url, **request)

    def close(self):
        self.cookies = {k: c for k, c in self.cookies.items() if c["ends"] is not None}


if __name__ == "__main__":
    jar, dash = Jar(), "https://dash.orchard.example/"
    print("over http  :", jar.store("http://dash.orchard.example/", "session=1; Secure"))
    print("wrong name :", jar.store(dash, "__Host-session=1; Secure; Path=/; Domain=orchard.example"))
    print("right      :", jar.store(dash, "__Host-session=8131; Path=/; Secure; HttpOnly; Max-Age=43200"))
    print("lang       :", jar.store(dash, "lang=en; Path=/"))
    print()
    print("https request :", jar.header(dash))
    print("http request  :", jar.header(dash.replace("https", "http")))
    print("a script      :", jar.header(dash, script=True))
    jar.close()
    print("browser closed:", jar.header(dash))
    jar.now = 43_199
    print("after 11:59:59:", jar.header(dash))
    jar.now = 43_200
    print("after 12:00:00:", jar.header(dash))
    assert urlsplit(dash).scheme == "https" and jar.header(dash) == "(none)"
```

```text
$ python3 step3.py
over http  : refused: Secure, but the connection isn't encrypted
wrong name : refused: __Host- needs Path=/ and no Domain
right      : stored
lang       : stored

https request : __Host-session=8131; lang=en
http request  : lang=en
a script      : lang=en
browser closed: __Host-session=8131
after 11:59:59: __Host-session=8131
after 12:00:00: (none)
```

`lang` had no end and is gone when the browser closes. The session ends when the clock says 43,200, not one second later.

**Step 4: who sent you?** The jar learns what a site is, and asks for the page that caused the request.

```python
# Step 4: who sent you? The jar looks at where a request comes from. Run: python3 step4.py
import step2
import step3


def site(host):
    """dash.orchard.example -> orchard.example: the public suffix and one name more"""
    parts = host.split(".")
    for i in range(1, len(parts)):
        if ".".join(parts[i:]) in step2.SUFFIXES:
            return ".".join(parts[i - 1:])
    return host


class Jar(step3.Jar):
    def check(self, cookie, rules, at):
        cookie["same_site"] = rules.get("samesite", "").lower()
        if cookie["same_site"] not in ("strict", "none"):
            cookie["same_site"] = "lax"                      # Chromium's default since 2020
        if cookie["same_site"] == "none" and "secure" not in rules:
            return "refused: SameSite=None needs Secure"
        return super().check(cookie, rules, at)

    def travels(self, cookie, at, sent_by=None, method="GET", new_page=True, **request):
        """sent_by: the host of the page that causes the request, None if a person typed the address"""
        if sent_by and site(sent_by) != site(at.hostname) and cookie["same_site"] != "none":
            looking = new_page and method == "GET"
            if cookie["same_site"] == "strict" or not looking:
                return False
        return super().travels(cookie, at, **request)


REQUESTS = [   # what happens, and what the browser knows about the request
    ("Sami clicks inside the dashboard", "GET", "/orders", dict(sent_by="dash.orchard.example")),
    ("a link in his web mail", "GET", "/orders/7", dict(sent_by="mail.example")),
    ("a form that sends itself", "POST", "/supplies", dict(sent_by="win-balloons.example", method="POST")),
    ("a picture on a strange page", "GET", "/logo.png", dict(sent_by="win-balloons.example", new_page=False)),
    ("a script on a strange page", "POST", "/supplies",
     dict(sent_by="win-balloons.example", method="POST", new_page=False)),
    ("a form on a neighbor's shop", "POST", "/supplies", dict(sent_by="candles.orchard.example", method="POST")),
]


def filled():
    jar = Jar()
    for name in ("Strict", "Lax", "None"):
        jar.store("https://dash.orchard.example/login", f"{name}=8131; Path=/; Secure; SameSite={name}; Max-Age=43200")
    return jar


if __name__ == "__main__":
    jar = filled()
    print(f"{'what happens':34s}{'request':18s}{'Strict':8s}{'Lax':8s}None")
    for what, method, path, request in REQUESTS:
        sent = jar.header("https://dash.orchard.example" + path, **request)
        row = ["yes" if name + "=" in sent else "-" for name in ("Strict", "Lax", "None")]
        print(f"{what:34s}{method + ' ' + path:18s}{row[0]:8s}{row[1]:8s}{row[2]}")
    print("\nNone without Secure:", jar.store("https://dash.orchard.example/", "x=1; SameSite=None"))
    assert "Lax" not in jar.header("https://dash.orchard.example/supplies", **REQUESTS[2][3])
    assert "Strict" in jar.header("https://dash.orchard.example/supplies", **REQUESTS[5][3])
```

```text
$ python3 step4.py
what happens                      request           Strict  Lax     None
Sami clicks inside the dashboard  GET /orders       yes     yes     yes
a link in his web mail            GET /orders/7     -       yes     yes
a form that sends itself          POST /supplies    -       -       yes
a picture on a strange page       GET /logo.png     -       -       yes
a script on a strange page        POST /supplies    -       -       yes
a form on a neighbor's shop       POST /supplies    yes     yes     yes

None without Secure: refused: SameSite=None needs Secure
```

Read the last two rows of the table together. A stranger's POST brings only `None`. The neighbor's shop brings all three, because it's the same site. No value of `SameSite` separates them.

What a real jar does beyond this: it knows the whole suffix list, treats IP addresses separately (`127.0.0.1` isn't a subdomain of `0.0.1`), enforces the limits on size and number, keeps a cookie without `=` as a value without a name, and refuses an unencrypted cookie that would lay itself over a `Secure` one.

<a id="by-29"></a>
## `BY-29` Break It
<!-- Build Your Own |  | Four failures of Level 3, each with one command -->
All four are in one file. Each starts with a jar from step 4.

```python
# Break the jar, or rather the server that trusts it. Run: python3 breakit.py sibling | flood | delete | copied
import sys
from http.cookies import SimpleCookie

from step4 import Jar

DASH, SHOP = "https://dash.orchard.example/", "https://candles.orchard.example/"


def first(header):                       # how Go, Rack and the npm package "cookie" choose
    return next(p.split("=", 1)[1] for p in header.split("; ") if p.startswith("session="))


def last(header):                        # how Python's own library chooses
    return SimpleCookie(header)["session"].value


def sibling():
    for path in ("/supplies", "/"):
        jar = Jar()
        jar.store(DASH, "session=8131; Path=/; Secure; HttpOnly")
        answer = jar.store(SHOP, f"session=6666; Path={path}; Domain=orchard.example")
        sent = jar.header(DASH + "supplies")
        print(f"shop sets Path={path:9s} {answer}\n  Cookie: {sent}")
        print(f"  a server that takes the first: {first(sent)}, the last: {last(sent)}")
    jar = Jar()
    print("\nwith the name __Host-session:")
    print("  dashboard:", jar.store(DASH, "__Host-session=8131; Path=/; Secure; HttpOnly"))
    print("  shop     :", jar.store(SHOP, "__Host-session=6666; Path=/; Secure; Domain=orchard.example"))
    print("  shop     :", jar.store(SHOP, "__Host-session=6666; Path=/; Secure"), "for its own host")
    print("  Cookie   :", jar.header(DASH + "supplies"))
    assert jar.header(DASH + "supplies") == "__Host-session=8131"


class SmallJar(Jar):
    def keep(self, cookie):                  # Chromium's limit: above 180 for one site, 30 have to go
        answer = super().keep(cookie)
        if len(self.cookies) > 180:
            order = sorted(self.cookies, key=lambda k: self.cookies[k]["secure"])
            for key in order[:30]:           # those without Secure first, then the oldest
                del self.cookies[key]
        return answer


def flood():
    for name, secure in (("session", ""), ("session", "; Secure"), ("__Host-session", "; Secure")):
        jar = SmallJar()
        jar.store(DASH, f"{name}=8131; Path=/; Secure; HttpOnly")
        for end in ("", "; Max-Age=0"):      # fill the jar, then take everything out again
            for i in range(180):
                jar.store(SHOP, f"c{i}=x; Path=/{secure}; Domain=orchard.example{end}")
        print(f"{name}, flood {'with' if secure else 'without'} Secure: {jar.header(DASH)} is left")
        print("  the shop plants its own:", jar.store(SHOP, f"{name}=6666; Path=/; Secure; Domain=orchard.example"))
        print("  Cookie:", jar.header(DASH))
    assert jar.header(DASH) == "(none)"


def delete():
    jar = Jar()
    jar.store(DASH, "session=8131; Path=/; Domain=orchard.example; Secure")
    for line in ("session=; Max-Age=0", "session=; Max-Age=0; Path=/",
                 "session=; Max-Age=0; Path=/supplies; Domain=orchard.example",
                 "session=; Max-Age=0; Path=/; Domain=orchard.example"):
        jar.store(DASH + "account/logout", line)
        print(f"{line:61s} -> {jar.header(DASH)}")
    assert jar.header(DASH) == "(none)"


def copied():
    book = {"8131": "Sami"}              # the server's session store
    ask = lambda header: book.get(header.partition("=")[2], "401 who are you?")
    sami, copycat = Jar(), Jar()
    sami.store(DASH, "session=8131; Path=/; Secure")
    copycat.store(DASH, "session=8131; Path=/; Secure")
    print("Sami    :", ask(sami.header(DASH)))
    print("copycat :", ask(copycat.header(DASH)))
    sami.store(DASH, "session=; Max-Age=0; Path=/")
    print("the browser deletes the cookie, the book stays as it is")
    print("Sami    :", ask(sami.header(DASH)))
    print("copycat :", ask(copycat.header(DASH)))
    del book["8131"]
    print("the server strikes 8131 from the book")
    print("copycat :", ask(copycat.header(DASH)))
    assert ask(copycat.header(DASH)).startswith("401")


if __name__ == "__main__":
    {"sibling": sibling, "flood": flood, "delete": delete, "copied": copied}[sys.argv[1]]()
```

**A neighbor plants a second tag.** A shop under the same domain sets a cookie with the same name.

```text
$ python3 breakit.py sibling
shop sets Path=/supplies stored
  Cookie: session=6666; session=8131
  a server that takes the first: 6666, the last: 8131
shop sets Path=/         stored
  Cookie: session=8131; session=6666
  a server that takes the first: 8131, the last: 6666

with the name __Host-session:
  dashboard: stored
  shop     : refused: __Host- needs Path=/ and no Domain
  shop     : stored for its own host
  Cookie   : __Host-session=8131
```

A server that takes the first value falls for the longer path. One that takes the last falls for the later birth. With `__Host-` the browser refuses the attack, and the shop can only hang the tag on itself. The dashboard never sees that one.

**A flood of tags.** The dashboard now refuses two equal names. So the shop first fills the jar. `SmallJar` has Chromium's limit of 180, and throws out 30: first those without `Secure`, then the oldest. (Chromium goes by the last use, not by the birth.)

```text
$ python3 breakit.py flood
session, flood without Secure: session=8131 is left
  the shop plants its own: stored
  Cookie: session=8131; session=6666
session, flood with Secure: (none) is left
  the shop plants its own: stored
  Cookie: session=6666
__Host-session, flood with Secure: (none) is left
  the shop plants its own: refused: __Host- needs Path=/ and no Domain
  Cookie: (none)
```

A flood without `Secure` washes only itself away, and the server would still see two names. With `Secure`, 6666 arrives alone, and no check on the server can notice. With `__Host-` Sami only has to log in again.

**The deletion that doesn't delete.**

```text
$ python3 breakit.py delete
session=; Max-Age=0                                           -> session=8131
session=; Max-Age=0; Path=/                                   -> session=8131
session=; Max-Age=0; Path=/supplies; Domain=orchard.example   -> session=8131
session=; Max-Age=0; Path=/; Domain=orchard.example           -> (none)
```

Three of the four attempts look right and do nothing. Only the last one has the name, the domain and the path of the original.

**A copied number.** `book` plays the session store.

```text
$ python3 breakit.py copied
Sami    : Sami
copycat : Sami
the browser deletes the cookie, the book stays as it is
Sami    : 401 who are you?
copycat : Sami
the server strikes 8131 from the book
copycat : 401 who are you?
```

The copycat survives Sami's logout as long as the book isn't touched. That's Figure 6 and Figure 7 in ten lines.

<a id="by-30"></a>
## `BY-30` Exercises
<!-- Build Your Own |  | From two minutes of grace to a page with 34 cookies -->
**1. Two minutes of grace (easy).** Change the jar so that a cookie without `SameSite` still travels with a stranger's POST during its first 2 minutes, as in Chromium. Does it still travel after exactly 120 seconds?

<details><summary>Answer</summary>

```python
# Exercise 1: a cookie without SameSite travels with a stranger's POST in its first two minutes. Run: python3 ex1.py
import step4


class Jar(step4.Jar):
    def check(self, cookie, rules, at):
        cookie["default"] = "samesite" not in rules
        cookie["born"] = self.now
        return super().check(cookie, rules, at)

    def travels(self, cookie, at, method="GET", new_page=True, **request):
        if cookie["default"] and new_page and self.now - cookie["born"] <= 120:
            method = "GET"                                   # treated as if it only wanted to look
        return super().travels(cookie, at, method=method, new_page=new_page, **request)


dash, form = "https://dash.orchard.example/", dict(sent_by="win-balloons.example", method="POST")
jar = Jar()
jar.store(dash, "plain=1; Path=/; Secure")
jar.store(dash, "named=1; Path=/; Secure; SameSite=Lax")
for jar.now in (60, 120, 121):
    print(f"{jar.now:3d} s after the login: {jar.header(dash + 'supplies', **form)}")
```

```text
$ python3 ex1.py
 60 s after the login: plain=1
120 s after the login: plain=1
121 s after the login: (none)
```

At 120 seconds it still travels, at 121 it doesn't. The draft calls "2 minutes or less" a reasonable limit. The cookie with the written `Lax` never does.
</details>

**2. The photographer, locked in (medium).** Give each site in the address bar its own jar, and send Sami to two fairs, and then to a subdomain of the first. When does the photographer recognize him?

<details><summary>Answer</summary>

```python
# Exercise 2: one jar per site in the address bar. Run: python3 ex2.py
from collections import defaultdict

import step4

PHOTO = "https://photographer.example/stand.js"
jars = defaultdict(step4.Jar)                                # Partitioned: the site in the address bar picks the jar


def visit(fair, number):
    jar = jars[step4.site(fair)]
    known = jar.header(PHOTO, sent_by=fair, new_page=False)
    if known == "(none)":
        jar.store(PHOTO, f"guest=P-{number}; Path=/; Secure; SameSite=None; Partitioned")
    print(f"{fair:26s} the photographer reads {known}")


for number, fair in enumerate(["www.lanterns.example", "horses.example", "tickets.lanterns.example"], start=77):
    visit(fair, number)
assert len(jars) == 2
```

```text
$ python3 ex2.py
www.lanterns.example       the photographer reads (none)
horses.example             the photographer reads (none)
tickets.lanterns.example   the photographer reads guest=P-77
```

Only within the same site, there also on another subdomain. This is how Firefox treats all third-party cookies, and other browsers those with `Partitioned`. A real browser has one jar with a longer key, and the effect is the same.
</details>

**3. A server that doesn't guess (medium).** Write a function that refuses a request with two cookies of the same name, and another that produces the lines that clean up. Test it with the attack from Break It.

<details><summary>Answer</summary>

```python
# Exercise 3: a server that doesn't guess between two cookies of one name. Run: python3 ex3.py


def session_of(header, name="session"):
    values = [part.split("=", 1)[1] for part in header.split("; ") if part.startswith(name + "=")]
    return values[0] if len(values) == 1 else None


def clean_up(path, name="session", domain="orchard.example"):
    """one deletion for each folder of the path, because the server can't see which one it was"""
    parts = [p for p in path.split("/") if p]
    folders = ["/"] + ["/" + "/".join(parts[:i]) for i in range(1, len(parts) + 1)]
    folders += [folder + "/" for folder in folders[1:]]                    # "/supplies/" is another path
    return [f"{name}=; Max-Age=0; Path={folder}; Domain={domain}; Secure" for folder in folders]


if __name__ == "__main__":
    from breakit import DASH, SHOP
    from step4 import Jar
    for line in clean_up("/supplies/12"):
        print("Set-Cookie:", line)
    for planted in ("/", "/supplies", "/supplies/", "/supplies/12"):
        jar = Jar()
        jar.store(DASH, "session=8131; Path=/; Secure; HttpOnly")
        jar.store(SHOP, f"session=6666; Path={planted}; Domain=orchard.example")
        before = jar.header(DASH + "supplies/12")
        for line in clean_up("/supplies/12"):
            jar.store(DASH + "supplies/12", line)
        after = jar.header(DASH + "supplies/12")
        print(f"{planted:13s} before: {before} -> {session_of(before)}   after: {after} -> {session_of(after)}")
        assert session_of(before) is None and session_of(after) == "8131"
```

```text
$ python3 ex3.py
Set-Cookie: session=; Max-Age=0; Path=/; Domain=orchard.example; Secure
Set-Cookie: session=; Max-Age=0; Path=/supplies; Domain=orchard.example; Secure
Set-Cookie: session=; Max-Age=0; Path=/supplies/12; Domain=orchard.example; Secure
Set-Cookie: session=; Max-Age=0; Path=/supplies/; Domain=orchard.example; Secure
Set-Cookie: session=; Max-Age=0; Path=/supplies/12/; Domain=orchard.example; Secure
/             before: session=8131; session=6666 -> None   after: session=8131 -> 8131
/supplies     before: session=6666; session=8131 -> None   after: session=8131 -> 8131
/supplies/    before: session=6666; session=8131 -> None   after: session=8131 -> 8131
/supplies/12  before: session=6666; session=8131 -> None   after: session=8131 -> 8131
```

`/supplies` and `/supplies/` are two different paths, so each folder needs two deletions. All of them carry `Domain=orchard.example`, so they don't hit Sami's own cookie, which is host-only. An attacker can plant the cookie again at the next visit to the shop, or flood the jar. That's why this is a bandage, and `__Host-` and a separate domain are the cure.
</details>

**4. How many fit (with pencil).** The other fields take 800 B of a table of 4,096 B. How many cookies of 60 B fit into it? And what happens with one more?

<details><summary>Answer</summary>

Each entry needs 6 + 60 + 32 = 98 B. (4,096 − 800) / 98 = 33.6, so 33 fit. With 34 every request runs around the table once and finds nothing. The first request pays 33 × 62 = 2,046 B, and the other 59 pay 33 B each: 3,993 B in all. With 34 each of the 60 requests pays in full: 60 × 34 × 62 = 126,480 B.
</details>

The tables of the deep part come from `python3 day.py`, `python3 cookie_bytes.py` and `python3 h2_real.py` (this one needs Node).

# Reference
Everything to look up: errors, sums, words and sources.

<a id="rf-31"></a>
## `RF-31` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right, and what's true instead -->
| What people say | What's true |
|---|---|
| "`Domain=dash.orchard.example` limits the cookie to this host." | It opens it to everything below this host. Only leaving out `Domain` limits it |
| "The server can check that the cookie is `Secure`." | It gets names and values. Only a prefix in the name tells it something |
| "With `HttpOnly` a hostile script can do no harm." | It can't read the number, but it can send requests that carry it |
| "`SameSite=Lax` replaces every other protection against forged requests." | It lets GET through, treats subdomains as friends, and isn't the default in every browser |
| "Logout means deleting the cookie." | It means striking the session out of the store. A copy doesn't notice a deletion |
| "A session cookie is gone when I close the browser." | Browsers that restore tabs restore it too |
| "Third-party cookies have been abolished." | In Safari they're blocked, in Firefox separated, and in Chrome they work, as of December 2026 |
| "Cookies are small, they cost nothing." | They travel with each request. When the table of HTTP/2 overflows, 2.5 KB of cookies become 156 KB per page |
| "Cookies are programs that spy on me." | They're text and do nothing by themselves. What gives you away is that a third party gets its own number back on many sites |

<a id="rf-32"></a>
## `RF-32` Formulas & Glossary
<!-- Reference |  | Four sums and the words of this page in one place -->
| What | Formula | Here |
|---|---|---|
| `Cookie` line | 10 + n × size + (n − 1) × 2 | 20 cookies of 100 B: 2,048 B |
| Per page, HTTP/1.1 | requests × line | 60 × 2,048 = 122,880 B |
| Per page, HTTP/2, if all fit | n × (size + 2) + (requests − 1) × n | 3,220 B |
| Largest cookie that still fits | (table − other fields) / n − 38 | 126 B |

| Term | Means | At the fair |
|---|---|---|
| Attribute | a rule in `Set-Cookie` that the server never sees again | a line on the back |
| CHIPS, `Partitioned` | a cookie whose key contains the site in the address bar | a photographer's tag that holds at one fair |
| Cross-site | the page that causes a request belongs to another site | a call over the fence |
| `Clear-Site-Data` | a header that empties the jar for a whole domain | cutting all strings of one fair |
| CSRF | a forged request that uses the victim's cookie | the five balloons |
| HAR file | the browser's recording of all requests | the film of the evening |
| HPACK | HTTP/2's table of header fields already seen | "the same as before" |
| Host-only | without `Domain`, only for the host that set it | only at this booth's counter |
| Public suffix | a name under which strangers can register, such as `co.uk` | a field where anybody may hold a fair |
| Site | the public suffix and one name more | everything inside one fence |
| Session fixation | planting a known number before the login | hanging a tag on somebody and waiting until they pay |
| Third-party cookie | a cookie of a site that isn't in the address bar | the photographer's tag |

<a id="rf-33"></a>
## `RF-33` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 6265, "HTTP State Management Mechanism", April 2011 [link](https://www.rfc-editor.org/rfc/rfc6265.txt) | `read` |
| <a id="r2"></a>2 | draft-ietf-httpbis-rfc6265bis-22, "Cookies: HTTP State Management Mechanism", December 2025, sections 4.1.3, 5.2, 5.5 to 5.8, 6.1 [link](https://www.ietf.org/archive/id/draft-ietf-httpbis-rfc6265bis-22.txt) | `read` |
| <a id="r3"></a>3 | IETF Datatracker, state of this draft, opened December 23, 2026 [link](https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/) | `read` |
| <a id="r4"></a>4 | GitHub, response headers of the login page, fetched December 24, 2026 GMT [link](https://github.com/login) | `read` |
| <a id="r5"></a>5 | Chromium 159.0.8154.112, `net/cookies/cookie_monster.cc`, limits and `CookieSorter` [link](https://raw.githubusercontent.com/chromium/chromium/159.0.8154.112/net/cookies/cookie_monster.cc) | `read` |
| <a id="r6"></a>6 | Chromium 159.0.8154.112, `net/cookies/cookie_constants.cc`, two minutes; `parsed_cookie.h` and `canonical_cookie.cc` beside it, sizes and 400 days [link](https://raw.githubusercontent.com/chromium/chromium/159.0.8154.112/net/cookies/cookie_constants.cc) | `read` |
| <a id="r7"></a>7 | MDN, `Set-Cookie`, opened December 23, 2026 [link](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) | `read` |
| <a id="r8"></a>8 | MDN browser-compat-data 7.2.4, `Set-Cookie.json` [link](https://raw.githubusercontent.com/mdn/browser-compat-data/v7.2.4/http/headers/Set-Cookie.json) | `read` |
| <a id="r9"></a>9 | RFC 7541, "HPACK", May 2015, section 4 [link](https://www.rfc-editor.org/rfc/rfc7541.txt) | `read` |
| <a id="r10"></a>10 | QUICHE, `hpack_encoder.cc`, Chromium's sender: each cookie on its own, all of them into the table [link](https://raw.githubusercontent.com/google/quiche/27c170c2ecafd645a26f273f7efcb78f604ebac5/quiche/http2/hpack/hpack_encoder.cc) | `read` |
| <a id="r11"></a>11 | Public Suffix List, version 2026-12-22 [link](https://publicsuffix.org/list/public_suffix_list.dat) | `read` |
| <a id="r12"></a>12 | The Chromium Projects, "SameSite Updates", timeline [link](https://www.chromium.org/updates/same-site/) | `read` |
| <a id="r13"></a>13 | Google, "Partitioned cookies (CHIPS)" [link](https://privacysandbox.google.com/cookies/chips) | `read` |
| <a id="r14"></a>14 | RFC 2109, "HTTP State Management Mechanism", February 1997, section 4.3.5 [link](https://www.rfc-editor.org/rfc/rfc2109.txt) | `read` |
| <a id="r15"></a>15 | WebKit, "Full Third-Party Cookie Blocking and More", March 24, 2020 [link](https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/) | `read` |
| <a id="r16"></a>16 | Mozilla, "Firefox rolls out Total Cookie Protection by default", June 14, 2022 [link](https://blog.mozilla.org/en/mozilla/firefox-rolls-out-total-cookie-protection-by-default-to-all-users-worldwide/) | `read` |
| <a id="r17"></a>17 | Google, "The next step toward phasing out third-party cookies in Chrome", December 2023 [link](https://blog.google/products/chrome/privacy-sandbox-tracking-protection/) | `read` |
| <a id="r18"></a>18 | Google, "A new path for Privacy Sandbox on the web", July 22, 2024 [link](https://privacysandbox.com/news/privacy-sandbox-update/) | `read` |
| <a id="r19"></a>19 | Google, "Next steps for Privacy Sandbox and tracking protections in Chrome", April 22, 2025 [link](https://privacysandbox.com/news/privacy-sandbox-next-steps/) | `read` |
| <a id="r20"></a>20 | Google, "Update on Plans for Privacy Sandbox Technologies", October 17, 2025 [link](https://privacysandbox.com/news/update-on-plans-for-privacy-sandbox-technologies/) | `read` |
| <a id="r21"></a>21 | Chromium Blog, "Building a more private web: A path towards making third party cookies obsolete", January 14, 2020, only title and date [link](https://web.archive.org/web/2020/https://blog.chromium.org/2020/01/building-more-private-web-path-towards.html) | `seen` |
| <a id="r22"></a>22 | Eric Butler, "Firesheep", October 24, 2010 [link](https://codebutler.com/2010/10/24/firesheep/) | `read` |
| <a id="r23"></a>23 | Facebook, "A Continued Commitment to Security", January 26, 2011 [link](https://web.archive.org/web/2011/http://blog.facebook.com/blog.php?post=486790652130) | `read` |
| <a id="r24"></a>24 | Facebook Engineering, "Secure browsing by default", July 31, 2013 [link](https://engineering.fb.com/2013/07/31/web/secure-browsing-by-default/) | `read` |
| <a id="r25"></a>25 | GitHub, "Yummy cookies across domains", April 9, 2013 [link](https://github.blog/2013-04-09-yummy-cookies-across-domains/) | `read` |
| <a id="r26"></a>26 | Okta, "Unauthorized Access to Okta's Support Case Management System: Root Cause and Remediation", November 3, 2023 [link](https://sec.okta.com/articles/2023/11/unauthorized-access-oktas-support-case-management-system-root-cause/) | `read` |
| <a id="r27"></a>27 | Okta, "Tracking Unauthorized Access to Okta's Support System", October 20, 2023 [link](https://sec.okta.com/articles/2023/10/tracking-unauthorized-access-oktas-support-system) | `read` |
| <a id="r28"></a>28 | Cloudflare, "How Cloudflare mitigated yet another Okta compromise", October 20, 2023 [link](https://blog.cloudflare.com/how-cloudflare-mitigated-yet-another-okta-compromise/) | `read` |
| <a id="r29"></a>29 | Rack 3.2.4, `lib/rack/utils.rb`, `parse_cookies_header` [link](https://raw.githubusercontent.com/rack/rack/v3.2.4/lib/rack/utils.rb) | `read` |
| <a id="r30"></a>30 | Go 1.27, `net/http/request.go`, `Request.Cookie` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/request.go) | `read` |
| <a id="r31"></a>31 | npm package `cookie` 1.0.2, `src/index.ts` [link](https://raw.githubusercontent.com/jshttp/cookie/v1.0.2/src/index.ts) | `read` |
| <a id="r32"></a>32 | Django 5.2, `django/http/cookie.py` [link](https://raw.githubusercontent.com/django/django/5.2/django/http/cookie.py) | `read` |
| <a id="r33"></a>33 | NGINX, `ngx_http_core_module`, `large_client_header_buffers` [link](https://nginx.org/en/docs/http/ngx_http_core_module.html) | `read` |
| <a id="r34"></a>34 | Directive 2002/58/EC in the version of December 19, 2009, article 5(3) [link](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02002L0058-20091219) | `read` |
| <a id="r35"></a>35 | RFC 9111, "HTTP Caching", June 2022, section 7.3 [link](https://www.rfc-editor.org/rfc/rfc9111.txt) | `read` |
| <a id="r36"></a>36 | WebKit, "Intelligent Tracking Prevention 2.1", client-side cookies capped to 7 days [link](https://webkit.org/blog/8613/intelligent-tracking-prevention-2-1/) | `read` |
| <a id="r37"></a>37 | RFC 9113, "HTTP/2", June 2022, section 8.2.3 [link](https://www.rfc-editor.org/rfc/rfc9113.txt) | `read` |
| <a id="r38"></a>38 | MDN, `Clear-Site-Data`, opened December 24, 2026 [link](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data) | `read` |
| <a id="r39"></a>39 | Public Suffix List, "Format": the algorithm and its default rule [link](https://github.com/publicsuffix/list/wiki/Format) | `read` |
| <a id="r40"></a>40 | Chromium 159.0.8154.112, `net/spdy/spdy_session.cc`, `HandleSetting`: takes over the server's table size [link](https://raw.githubusercontent.com/chromium/chromium/159.0.8154.112/net/spdy/spdy_session.cc) | `read` |
| <a id="r41"></a>41 | PortSwigger Research, "Cookie Chaos: How to bypass __Host and __Secure cookie prefixes", 2025 [link](https://portswigger.net/research/cookie-chaos-how-to-bypass-host-and-secure-cookie-prefixes) | `read` |
| <a id="r42"></a>42 | MDN, `Document.cookie`, section "Security": a frame gets around `Path`, opened December 23, 2026 [link](https://developer.mozilla.org/en-US/docs/Web/API/Document/cookie) | `read` |
| <a id="r43"></a>43 | RFC 6797, "HTTP Strict Transport Security (HSTS)", November 2012, section 11.4.1 [link](https://www.rfc-editor.org/rfc/rfc6797.txt) | `read` |
| <a id="r44"></a>44 | Google, "Third-party cookies restricted by default for 1% of Chrome users", January 2024 [link](https://privacysandbox.google.com/blog/cookie-countdown-2024jan) | `read` |
