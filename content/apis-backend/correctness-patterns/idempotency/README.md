<!-- ENG-14.63 | deep | L -->
# Idempotency
`ENG-14.63` [Backend & APIs](../../README.md) › Server-Side Engineering › Correctness Patterns · about 78 minutes

You ask for something, no answer comes, and you ask again. Idempotency is what makes the second time harmless: one cake, one payment, however often you ask. It matters wherever money, orders or messages cross a network, because networks lose answers every day. After this page you can explain the problem at dinner, and you will have built a small payment server and killed it on purpose. If you build such systems for a living, you can also say what the next try finds after a crash at each step.

**Needs**: [POST (Create data, not safe, not idempotent)](../../http-methods/post/README.md), [Isolation Levels](../../../data-storage/isolation-locking/isolation-levels/README.md). **Leads to**: [Durable Execution (Temporal, Step Functions)](../durable-execution/README.md), [Exactly-Once Processing](../../../distributed-systems/delivery-guarantees/exactly-once-processing/README.md), [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md), [Payment State Machines](../../../internet-platforms/money-movement/payment-state-machines/README.md), [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).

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
    <h8>One cake or two</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Birthday Cake Order</a></td><td>Why silence on the phone tells you nothing about the cake</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Word in the Order Book</a></td><td>How one word and one book turn two calls into one cake</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Pay Button</a></td><td>Where you used this today, and the words that the page needs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 19 minutes</td></tr>
    <!-- The Contract -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Contract</h3>
    <h8>What is promised</h8></td>
    <td nowrap><code>CO-04</code></td><td><a href="#co-04">Idempotent Requests</a></td><td>What the word promises, and which requests keep it by nature</td></tr>
    <tr><td nowrap><code>CO-05</code></td><td><a href="#co-05">Ambiguous Timeouts</a></td><td>What lost answers cost with 2 million payments a day, and what that depends on</td></tr>
    <!-- The Key -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Key</h3>
    <h8>The name of one intention</h8></td>
    <td nowrap><code>IK-06</code></td><td><a href="#ik-06">Key Generation</a></td><td>Why a key made inside the retry loop is worthless</td></tr>
    <tr><td nowrap><code>IK-07</code></td><td><a href="#ik-07">Key Scope</a></td><td>Why a key belongs to one account and not to the whole world</td></tr>
    <tr><td nowrap><code>IK-08</code></td><td><a href="#ik-08">Business Keys</a></td><td>When the order number is a better key than random bytes</td></tr>
    <!-- The Record -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Record</h3>
    <h8>What the server remembers</h8></td>
    <td nowrap><code>IR-09</code></td><td><a href="#ir-09">Request Flow</a></td><td>What a server does with a key, step by step</td></tr>
    <tr><td nowrap><code>IR-10</code></td><td><a href="#ir-10">Replay, 409 & 422</a></td><td>What the messages look like: first answer, repeat, wait and misuse</td></tr>
    <tr><td nowrap><code>IR-11</code></td><td><a href="#ir-11">Stored Responses</a></td><td>Whether a refusal, an error and a time-out are remembered</td></tr>
    <tr><td nowrap><code>IR-12</code></td><td><a href="#ir-12">Key Expiry</a></td><td>What it costs to remember, and what a retry on day 3 does</td></tr>
    <!-- Choices -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Choices</h3>
    <h8>When to take which</h8></td>
    <td nowrap><code>CH-13</code></td><td><a href="#ch-13">Idempotency Strategies Compared</a></td><td>Which of five ways fits your request, and what each one costs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 36 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>One payment, five tries</h8></td>
    <td nowrap><code>SM-14</code></td><td><a href="#sm-14">Payment Retry Timeline</a></td><td>What the record says at each moment while the money moves once</td></tr>
    <!-- On Disk -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>On Disk</h3>
    <h8>From the wire to the page</h8></td>
    <td nowrap><code>ST-15</code></td><td><a href="#st-15">Bytes of the Key Header</a></td><td>Why the same key with and without quotes is two keys</td></tr>
    <tr><td nowrap><code>ST-16</code></td><td><a href="#st-16">Record Schema</a></td><td>Which columns answer the four questions of the next attempt</td></tr>
    <tr><td nowrap><code>ST-17</code></td><td><a href="#st-17">Unique Index Entry</a></td><td>What another session can see of a claim that isn't committed yet</td></tr>
    <tr><td nowrap><code>ST-18</code></td><td><a href="#st-18">Request Fingerprint</a></td><td>How the server notices that a known key came with another request</td></tr>
    <!-- Races -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Races</h3>
    <h8>Two at the same moment</h8></td>
    <td nowrap><code>RA-19</code></td><td><a href="#ra-19">Atomic Key Insert</a></td><td>How an insert decides between two requests in the same millisecond</td></tr>
    <tr><td nowrap><code>RA-20</code></td><td><a href="#ra-20">Concurrent Duplicates</a></td><td>Whether the second one waits, gets a 409, or takes over</td></tr>
    <tr><td nowrap><code>RA-21</code></td><td><a href="#ra-21">Automatic POST Retries</a></td><td>Who sends a POST again although nobody configured a retry</td></tr>
    <!-- Crash Recovery -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Crash Recovery</h3>
    <h8>When the power goes out</h8></td>
    <td nowrap><code>CR-22</code></td><td><a href="#cr-22">Atomic Effect & Record</a></td><td>Why one database transaction ends most of the trouble</td></tr>
    <tr><td nowrap><code>CR-23</code></td><td><a href="#cr-23">Crash Points</a></td><td>What the next attempt finds after a crash at each of five points</td></tr>
    <tr><td nowrap><code>CR-24</code></td><td><a href="#cr-24">External Side Effects</a></td><td>How to go on when the outside call may have happened</td></tr>
    <tr><td nowrap><code>CR-25</code></td><td><a href="#cr-25">Recovery Points</a></td><td>How a long request restarts at its last finished step</td></tr>
    <tr><td nowrap><code>CR-26</code></td><td><a href="#cr-26">Leases & Fencing Tokens</a></td><td>When another may take over, and what happens if the first wakes up</td></tr>
    <!-- Many Machines -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Many Machines</h3>
    <h8>One book for everybody</h8></td>
    <td nowrap><code>DS-27</code></td><td><a href="#ds-27">Record Location</a></td><td>What happens when the record isn't where the retry looks for it</td></tr>
    <tr><td nowrap><code>DS-28</code></td><td><a href="#ds-28">Key Propagation</a></td><td>Which key each service in a chain should use</td></tr>
    <tr><td nowrap><code>DS-29</code></td><td><a href="#ds-29">Consumer Deduplication</a></td><td>How a message has its effect once, and what "exactly once" really sells</td></tr>
    <tr><td nowrap><code>DS-30</code></td><td><a href="#ds-30">Retry Amplification</a></td><td>Where 3 tries in each layer multiply, and where the record stops them</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it looks like when it breaks</h8></td>
    <td nowrap><code>RC-31</code></td><td><a href="#rc-31">Santander, Christmas 2021</a></td><td>How 75,000 payments were made twice, and how little is known about the reason</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">NGINX & the Repeated POST</a></td><td>How a proxy sent a POST twice that the client had sent once</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">Segment's Duplicate Events</a></td><td>How 0.6 % of billions of messages came twice, and how long to remember them</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one line of memory to a takeover</h8></td>
    <td nowrap><code>BY-34</code></td><td><a href="#by-34">Server Without a Key</a></td><td>Step 1: the smallest server that takes a payment, and how it charges twice</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Key & Unique Index</a></td><td>Steps 2 and 3: a key alone fails for two at once, writing first repairs it</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Kill & Takeover</a></td><td>Step 4: kill the server before and after the bank call, and let the next call finish</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Break & Measure</a></td><td>Steps 5 and 6: take away the bank's memory, then count double payments</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Exercises</a></td><td>Four questions from easy to hard, with answers that ran</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 5 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look things up</h8></td>
    <td nowrap><code>RF-39</code></td><td><a href="#rf-39">Common Mistakes</a></td><td>What people believe about idempotency, and why it's wrong</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Idempotency APIs Compared</a></td><td>What Stripe, PayPal, AWS, Adyen and the IETF draft decided at each point</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Formulas & Programs</a></td><td>The arithmetic of the page, and which file computes or runs what</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td nowrap><code>RF-43</code></td><td><a href="#rf-43">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A bakery, a telephone and a birthday. No computer needed.

<a id="id-01"></a>
## `ID-01` Birthday Cake Order
<!-- The Idea | One cake or two | Why silence on the phone tells you nothing about the cake -->
Ben orders a birthday cake with cream roses for his daughter Mia by phone. Two bakers, Ana and Carl, take the calls. He says "one cake for Saturday, please", and in that second the line goes dead. Did the bakery hear him?

![A round birthday cake with pink and yellow cream roses, purple flowers and a small sign that says Happy Birthday](./figures/birthday-cake.jpg)
*Figure 1: A cake like this is made for one child. If the bakery makes a second one by mistake, nobody else wants it. Photo: Tim-desser, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Birthday_Cake_Bloomsburg,_Pennsylvania.jpg). Scaled down.*

He can't know. Three different things may have happened, and all three sound the same to him:

![Three pictures of Ben, who says: one cake for Saturday, please. In the first the order book stays empty, in the second it has half a line, in the third the whole order](./figures/dead-line.svg)
*Figure 2: Three different things happened in the bakery. Ben hears the same silence each time, so the silence can't tell him what to do.*

- If he **doesn't call again**, Mia may have no cake on Saturday.
- If he **calls again** and simply repeats the order, there may be two cakes, and he pays for both.
- If he **waits**, his answer doesn't come back. A dead line stays silent.

So the trouble isn't the bad telephone line. The trouble is that the second call looks exactly like a new order. The bakery can't tell "I'm asking again" from "I want another one".

<a id="id-02"></a>
## `ID-02` Word in the Order Book
<!-- The Idea |  | How one word and one book turn two calls into one cake -->
The bakery finds a simple cure: an order book, and a word that the customer chooses **before the first call**. Ben picks "Mia's cake". He writes it on a piece of paper next to the phone, so that he says the same word every time.

The rules in the bakery are short:

1. The customer says the word together with the order.
2. Before anybody bakes, they look for the word in the book.
3. The word isn't there: write it down with the note "started", then bake. When the cake is ready, change the note to "done".
4. The word is there with "done": say "yes, your cake is ready". Bake nothing.
5. The word is there with "started": say "somebody is working on it, please call again later". Bake nothing.

Now Ben may call five times. There's one cake.

**Two calls in the same second.** Ben calls again, and at the same moment his wife calls from her own phone with the same word. Ana takes one call, Carl the other. If each of them had a book, both would find nothing and both would bake. So there's **one** book, and only one hand can write on its next free line. Ana is first and writes. Carl comes a second later, looks, and finds the word.

**The baker who faints.** At ten o'clock Ana writes "started" and puts the cake into the oven. Then she faints. The book says "started" for the rest of the day, Ben is told to call later each time, and nobody finishes his order. So the bakery adds two rules:

- **A time.** Next to "started" Ana writes until when the order is hers: twelve o'clock. After that another baker may take it over. Here the bakery waits on purpose. If Carl looked for the cake at one minute past ten, Ana might still be mixing the dough. He would find nothing and bake a second one.
- **The oven.** Before Carl bakes, he looks into it. Maybe the cake is there already.

![Four pictures of a kitchen with an order book and an oven. Ana writes Mia's cake, started, until 12:00, and the cake is in the oven. Carl reads the line on the phone and bakes nothing. Ana lies on the floor at twelve o'clock. Carl opens the oven, finds the cake and changes the note to done](./figures/order-book.svg)
*Figure 3: The word is written before the baking begins, so the second caller changes nothing. And whoever takes over looks into the oven first.*

Remember the oven. The book says what the bakery **planned**. Only the oven knows what really **happened**, and the hardest part of this page is about that difference.

<a id="id-03"></a>
## `ID-03` Pay Button
<!-- The Idea |  | Where you used this today, and the words that the page needs -->
The same thing happens when you press "Pay" on your phone in a train and the train enters a tunnel. The shop's checkout sent "pay 129.90 euros" to a company that takes payments for shops, and no answer came back. Did you pay? The checkout will ask again, and you must not pay twice.

```mermaid
sequenceDiagram
    participant P as The shop's checkout<br/>(Ben)
    participant S as The payment company<br/>(the bakery)
    participant B as The bank<br/>(the oven)
    P->>S: Pay 129.90, word "mia-1"
    Note over S: writes "started"
    S->>B: move 129.90
    B->>S: moved
    Note over S: writes "done"
    S--xP: "paid" gets lost in the tunnel
    P->>S: Pay 129.90, word "mia-1"
    Note over S: finds "done",<br/>doesn't ask the bank
    S->>P: "paid"
```
*Figure 4: The second message is the same as the first, with the same word. The payment company looks it up and repeats its answer, and the money moves once.*

| Word on this page | In the bakery | In a computer |
|---|---|---|
| **Client** | Ben, who calls | the program that asks: an app, or the checkout of a shop |
| **Server** | the bakery. Ana and Carl are two of its workers | the computers that do the work and answer. One can stop while another goes on |
| **Bank** | the oven | another company's computer that really moves the money. You can only ask it, you can't look inside |
| **Request** and **answer** | the call, and the "yes" | two messages. Either of them can get lost |
| **Retry** | calling again | sending the same request again |
| **Key** | the word "Mia's cake" | a word that the client picks before the first try and repeats every time |
| **Record** | the line in the book: the word, "started" or "done" | the same line, saved on a disk, together with the answer |
| **Lease** | the time next to "started" | how long one worker may keep the job before another takes over |
| **Idempotent** | five calls, one cake | doing it again changes nothing more. Say "eye-dem-POH-tent" |

**Where the picture stops being true.** Carl can look into the oven. A computer can only send the bank one more message, and that one can get lost too. And the bakery has two bakers, but a payment company has many computers that work at the same moment, and each can stop between any two steps.

**Where you've met it**

- **The button of a lift.** Press it five times, and the lift comes once.
- **A light switch with "on" and "off".** Pressing "on" twice leaves the light on. A switch that only says "change" is different: press it twice, and the room is dark again.
- **A pay button.** From outside you can't see whether the problem is solved. A button that turns gray only stops your finger, and the app or the network may still send the same request again. It's solved if the same request, sent twice, moves the money once.

**In one breath.** Ben orders a cake by phone and the line dies before he hears "yes", and if he simply calls again, he may get two, because the bakery can't tell a repeat from a new order. So he picks a word before the first call and says it every time, and the bakery writes it into its own book before it bakes: a second call finds the word, and nothing is baked twice. If a baker faints halfway, the book can't say whether the cake was made, so the next baker looks into the oven before baking again.

So we need a word, a book, one free line, a time and a way to ask the oven. How do you build these five things so that they still hold with 2 million payments a day?

# Level 2: How it works
Ben is now the checkout of a web shop. The bakery is Orchard, a company that takes payments for many shops, and Ana and Carl are two of its servers. The oven is the bank. The book is a database, a program that keeps tables on a disk and lets many others read and write them at once.

## Reference endpoint
`POST /v1/payments` is the address at which Orchard, a fictional platform for online shops, takes payments. The bank is a separate company, reached over the network. In the table, **set** means chosen for this example and **calc** means computed from other values.

| Parameter | Value | Origin |
|---|---|---|
| Payments | 2,000,000 a day = 23/s on average | set, calc: 2,000,000 / 86,400 |
| Attempts without an answer | 1 in 1,000 = 2,000 a day, half of them after the money moved | set, calc |
| From the shop to Orchard | 40 ms each way | set |
| Bank answers in | 0.8 s on average, 0.09 s if it repeats a known answer. Orchard gives up after 8 s | set |
| Time limit of the payment service | 10 s, after which it stops working on the request | set |
| Lease: how long a started request belongs to one worker. In the bakery it was two hours | 15 s = 10 s limit + 5 s margin | set, calc |
| Client's time limit per attempt | 10 s, tries again for at most 24 h | set |
| Keys are kept for | 7 days = 14,000,000 records | set, calc |
| Database | PostgreSQL 17, one primary per region, isolation level READ COMMITTED (each statement sees what was saved before it began) | set |
| Regions | 2, with 80 ms for a message to the other one and its answer | set |

Eight more words, for readers who haven't worked with servers:

| Word | In plain words |
|---|---|
| **Table**, **row** | a list with fixed columns, and one line in it. The order book is a table, "Mia's cake" is a row |
| **Index** | a sorted list next to a table, like the one at the end of a book. A **unique** index refuses a second entry with the same value |
| **Transaction** | several changes that the database saves together. If the power fails in the middle, it keeps none of them. The end of a successful one is called **commit** |
| **Header** | a line of the form `Name: value` at the top of a message, before its content |
| **Hash**, **fingerprint** | a short number computed from a text. Another text gives another number, so you can compare two texts without keeping them |
| **JSON** | a way to write named values as text: `{"amount":12990}` |
| **Primary** | the one database machine that accepts changes. Copies of it follow a moment later |
| **SQL** | the language in which programs talk to a database. `INSERT` adds a row, `SELECT` reads, `UPDATE` changes |

The example on every level is one payment: 129.90 EUR for order `ord_7Q2M9KX4`. The key of the shop is `5f0c7c1e-8d0b-4f0e-9a51-0b6f3f2f6a77`, and Orchard names the payment `pay_3K8D2WQ7`.

<a id="co-04"></a>
## `CO-04` Idempotent Requests
<!-- The Contract | What is promised | What the word promises, and which requests keep it by nature -->
A request is idempotent if sending it twice has the same effect on the server as sending it once. "Set the light to on" is. "Change the light" isn't.

Some requests are idempotent by nature, because they name the **result** and not the **change**. Look for that form first, because it needs no key and no record:

| Statement | In plain words | Run twice |
|---|---|---|
| `UPDATE account SET balance = balance - 12990 WHERE id = 7` | take 129.90 off the balance: a change | 2 × 129.90 = 259.80 gone (**calc**) |
| `UPDATE orders SET status = 'paid' WHERE id = 'ord_7Q2M9KX4'` | this order is paid: a result | same result |
| the same with `AND status = 'awaiting_payment'` | this order is paid, if it was waiting for that | second run changes 0 rows |
| `INSERT INTO ledger_entry ...` with `UNIQUE (payment_id, side)` | add this booking, only once per payment and side: the fact has a name | second run fails |

**Row 2 has a trap.** "Set to paid", then "set to refunded", then a late repeat of "set to paid" leaves a refunded order marked as paid. Row 3 closes that hole.

In HTTP, the language of the web, each request begins with a verb. `GET` reads, `PUT` replaces, `DELETE` removes, and `POST` asks for something new, such as a payment. The first three are defined as idempotent, `POST` isn't [[1]](#r1). The promise is about the **effect**, not about the answer, and client code often breaks on that. The server begins each answer with a number: `2xx` means it worked (`201` created, `204` done, nothing to show), `4xx` that the client has to change or do something (`404` not found, `409` conflict), `5xx` that the server failed.

| Request, sent twice | Effect | First answer | Second answer |
|---|---|---|---|
| `DELETE /v1/webhooks/wh_1` | deleted once | `204` | often `404` |
| `POST /v1/payments`, only a unique order number | paid once | `201` | `409` "already exists" |
| `POST /v1/payments` with a key and a stored answer | paid once | `201` | the same `201` |

Row 2 is safe for the money and bad for the client. It asked for a payment, got an error, and has to find out that the "error" was its own success. Amazon describes the same choice and prefers an answer that means the same as the first [[5]](#r5).

A good payment endpoint therefore makes two promises: **the effect happens once, and the answer to a repeat means the same as the first.**

Sources: [[1]](#r1)[[5]](#r5)

<a id="co-05"></a>
## `CO-05` Ambiguous Timeouts
<!-- The Contract |  | What lost answers cost with 2 million payments a day, and what that depends on -->
When a client stops waiting, that's a time-out. It's the dead telephone line: the client can't tell whether nothing happened, everything happened, or it's still happening.

| Where it broke | Money moved? | What the client sees |
|---|---|---|
| The request never arrived | no | time-out |
| The server died before it called the bank | no | time-out or closed connection |
| The server is only slow | not yet | time-out |
| The server died after the bank paid | yes | time-out or closed connection |
| The answer was lost on the way back | yes | time-out |

How much does it cost to send again without a key? Every try without an answer leads to another try. But only those that broke **after** the payment do harm.

Take 100 payments and a bad day on which 20 % of all tries get no answer, half of them after the payment. 20 clients send again, 4 of these (20 % of 20) a third time, then 0.8 on average, and so on: 100 + 20 + 4 + 0.8 + ... = 100 / (1 - 0.2) = 125 tries. 10 % of the 125 paid without saying so, and each of them was followed by another payment. That's 12.5 payments too many (**calc**). With L for the share of tries without an answer, and a for the share that paid without an answer:

**extra payments = payments × a / (1 - L)**

For Orchard L is 0.1 % and a is half of it: 2,000,000 × 0.0005 / 0.999 = **1,001 extra payments a day**, or 130,030 EUR, if each is as large as the example (**calc**).

"Half of it" is our set value, and the result hangs on it. It depends on where the client's time limit falls: a limit just above the normal duration cuts off many payments that succeed a moment later.

| Of the tries without an answer, paid | Extra payments a day (**calc**) |
|---:|---:|
| 10 % | 200 |
| 50 % (Orchard) | 1,001 |
| 90 % | 1,802 |

![Two parallel lines on a log scale. Without a key 1,001 extra payments a day at 0.1 percent of lost answers and 10,101 at 1 percent. With a key, of which 1 percent of the clients make a new one for each try, 10 and 101](./figures/double-charges.svg)
*Figure 5: At Orchard, where 0.1 % of the tries get no answer, a key turns 1,001 double payments a day into 10. These 10 come from clients that make a new key for each try, set to 1 % of them. Computed by [`arithmetic.py`](arithmetic.py).*

Never sending again isn't better. Then the other 1,000 cases are lost sales, and nobody knows which ones they are.

HTTP has a rule for this. A client shouldn't repeat a non-idempotent request by itself, unless it knows that the request is idempotent anyway, or that the first one was never applied [[1]](#r1). A key gives it that knowledge. The theory is in [Partial Failure](../../../distributed-systems/failure-models/partial-failure/README.md).

Sources: [[1]](#r1)

<a id="ik-06"></a>
## `IK-06` Key Generation
<!-- The Key | The name of one intention | Why a key made inside the retry loop is worthless -->
Ben chose his word before the first call and wrote it down. The key is the same: it names one intention, "pay this order, this time". It has to exist before the first attempt and survive everything that can happen to the client, including its own crash.

```python
# Wrong: a new key for every attempt. The server sees three different payments.
for attempt in range(3):
    post("/v1/payments", body, key=str(uuid.uuid4()))

# Right: the key is saved in the shop's database before the first byte is sent.
key = db.one("""UPDATE checkout SET payment_key = COALESCE(payment_key, %s)
                WHERE id = %s RETURNING payment_key""", [str(uuid.uuid4()), checkout_id])
db.commit()
for attempt in range(3):
    post("/v1/payments", body, key=key)
```

`uuid4()` throws a coin 122 times and writes the result as 36 characters [[2]](#r2). Two such rows of throws are practically never the same, so everybody can make a name without asking anybody. It's called a UUID.

In words: `COALESCE` keeps the key that's already there and takes the new one only if the field is empty. `RETURNING` hands back the value that is now saved. So the code may run again after a crash and gets the same key.

- **The first byte is too late.** Some HTTP libraries repeat a request by themselves, before your own loop knows about it ([RA-21](#ra-21)).
- **Libraries only cover their own loop.** Stripe, a large payment company whose rules many others have copied, gives its customers libraries. They create a key and reuse it for their automatic retries. For attempts in separate calls, or after a restart, Stripe tells you to generate and save the key yourself [[3]](#r3).
- **In a browser or an app**, make the key when the payment form opens and save it with the shopping cart. A key made in the click handler is new for each click.
- **Random is enough.** With 2,000,000 keys a day for 10 years, n = 7.305 × 10⁹. They form about n² / 2 pairs, and each pair is equal with a chance of 1 in 2¹²². So the chance that any two are equal is n² / (2 × 2¹²²) = **5.0 × 10⁻¹⁸** (**calc**).
- **A clock isn't.** Two million payments a day named by the millisecond give n² / (2 × 86,400,000) = 23,148 pairs a day with the same name (**calc**, evenly spread).
- **No personal data in it**, because keys end up in logs, the files in which servers note each request. Stripe asks explicitly not to use e-mail addresses [[4]](#r4).

Sources: [[2]](#r2)[[3]](#r3)[[4]](#r4)

<a id="ik-07"></a>
## `IK-07` Key Scope
<!-- The Key |  | Why a key belongs to one account and not to the whole world -->
The scope of a key is the circle inside which it has to be unique. Two families may both say "Mia's cake". The bakery has to look for the word together with the customer's name, and so does Orchard: the unique pair is `(account_id, key)`. The account comes from the login of the request, never from its content.

| What has to be unique | What goes wrong |
|---|---|
| `key` alone | A shop that sends `order-1001` gets another shop's stored answer |
| `(login, key)` | The login is replaced between attempt 1 and 2, the key looks new, the payment runs twice |
| `(account_id, key)` | Nothing, if test and live mode count as two accounts |
| `(account_id, operation, key)` | Safe, but a client that uses one key for a payment and a refund never hears of its bug |

Orchard takes row 3. Adyen, a payment company, stores keys per company account [[8]](#r8). The draft of an internet standard for the header leaves the scope to the server [[6]](#r6).

Sources: [[6]](#r6)[[8]](#r8)

<a id="ik-08"></a>
## `IK-08` Business Keys
<!-- The Key |  | When the order number is a better key than random bytes -->
A random key recognizes a repeated **request**. It can't recognize a repeated **intention**: if Ben says "Mia's cake" and his wife says "cream roses for Mia", the bakery bakes twice. A customer with two open browser tabs does exactly that.

| Key | Two attempts of one click | Two tabs, one order | New card after a refusal |
|---|---|---|---|
| random, one per click | once | **pays twice** | works |
| `ord_7Q2M9KX4` | once | once | **repeats "declined" until it expires** |
| `ord_7Q2M9KX4/2`, order and number of the try | once | once, if both tabs read the same number | works |
| random key, plus one live payment per order | once | once | works |

Orchard takes the last row. "One live payment per order" is a fact about orders, so it lives in the table of payments and never expires:

```sql
CREATE UNIQUE INDEX payment_one_live ON payment (account_id, order_id)
  WHERE status IN ('pending', 'paid');
```

In words: refuse a second row with the same account and the same order, but look only at payments that are waiting or paid. A declined one doesn't count.

The payment is saved as `pending` before the bank is called. The second tab therefore fails before any money moves, as a run of [`inside.sh`](inside.sh) shows:

```text
ERROR:  duplicate key value violates unique constraint "payment_one_live"
DETAIL:  Key (account_id, order_id)=(acct_5H8T2LWC, ord_7Q2M9KX4) already exists.
```

A shop that splits one order over two cards needs another rule, such as a limit on the sum. Stripe names both strategies, random keys and keys derived from an object such as a shopping cart [[3]](#r3).

Sources: [[3]](#r3)

<a id="ir-09"></a>
## `IR-09` Request Flow
<!-- The Record | What the server remembers | What a server does with a key, step by step -->
The server does what the bakery did, in five steps. One thing decides whether they work: **the key is written before the work begins**, not after it.

```mermaid
flowchart TB
    A["Request with a key"] --> B{"Valid?"}
    B -- no --> X["400, nothing saved"]
    B -- yes --> C["Try to save the key as started"]
    C --> D{"Was it new?"}
    D -- yes --> E["Call the bank, save the result as done"]
    E --> F["201, first answer"]
    D -- no --> G{"Same request as before?"}
    G -- no --> H["422, wrong use of the key"]
    G -- yes --> I{"State of the record?"}
    I -- done --> J["The stored answer again"]
    I -- "started, lease runs" --> K["409, ask again later"]
    I -- "started, lease over" --> E
```
*Figure 6: Only two arrows lead to the bank: a new key, and a started one whose worker has been silent for too long.*

1. **Check first.** *Ana listens to the order.* Who is calling, and is the request well formed? A mistake here is answered at once and not saved, so that the client can repair it and keep its key.
2. **Claim the key.** *She writes the word, "started" and a time.* Save it with the note `started` and a **lease**: a time after which another worker may take over. The database accepts the same key only once.
3. **Do the work.** *She bakes. If she took the order over, she asks the oven first.* Call the bank with a name that was saved together with the key.
4. **Save the result.** *She writes "done".* Save the payment and the answer, in one step.
5. **Answer.** *She says "yes".* If this message gets lost, the next attempt finds `done`.

<a id="ir-10"></a>
## `IR-10` Replay, 409 & 422
<!-- The Record |  | What the messages look like: first answer, repeat, wait and misuse -->
All of this is visible in four pairs of messages. Each is plain text: the first line says what is wanted or how it went, the headers follow, and after an empty line comes the content. The request is the same in the first three:

```http
POST /v1/payments HTTP/1.1
Host: api.orchard.example
Authorization: Bearer orchard-demo-key
Idempotency-Key: "5f0c7c1e-8d0b-4f0e-9a51-0b6f3f2f6a77"
Content-Type: application/json
Content-Length: 56

{"order":"ord_7Q2M9KX4","amount":12990,"currency":"EUR"}
```

The amount is in cents, so 12990 means 129.90 EUR. `Authorization` says who is calling: `Bearer` means that whoever carries the secret behind it is let in. `Content-Length` is the size of the content in bytes. **The first answer**, after the bank has paid:

```http
HTTP/1.1 201 Created
Location: /v1/payments/pay_3K8D2WQ7
Content-Type: application/json
Content-Length: 92

{"id":"pay_3K8D2WQ7","order":"ord_7Q2M9KX4","amount":12990,"currency":"EUR","status":"paid"}
```

**The repeat**, once the record is `done`. The stored answer is sent again, which is called a replay. One line is new:

```http
HTTP/1.1 201 Created
Location: /v1/payments/pay_3K8D2WQ7
Idempotent-Replayed: true
Content-Type: application/json
Content-Length: 92

{"id":"pay_3K8D2WQ7","order":"ord_7Q2M9KX4","amount":12990,"currency":"EUR","status":"paid"}
```

**The repeat while the first still runs.** `Retry-After` is the rest of the lease in seconds:

```http
HTTP/1.1 409 Conflict
Retry-After: 5
Content-Type: application/problem+json
Content-Length: 141

{"type":"https://api.orchard.example/problems/payment-still-running","title":"The first request with this key is still running","status":409}
```

**The same key with `"amount":1299`.** The server refuses, because either answer would be wrong:

```http
HTTP/1.1 422 Unprocessable Content
Content-Type: application/problem+json
Content-Length: 120

{"type":"https://api.orchard.example/problems/key-reused","title":"This key was used with another request","status":422}
```

- **`409` doesn't mean "failed".** It means "I don't know yet, ask again with the same key". A client that takes it for a failure and makes a new key pays twice. Stripe's Python library treats a `409` as a reason to try again [[16]](#r16).
- **Two kinds of `409`.** The second browser tab of [IK-08](#ik-08) also gets one, and it must not ask again. The `type` tells them apart, here `.../order-already-paid`. The format, a small JSON object for errors, is [Problem Details](../../http-status-codes/problem-details/README.md).
- **`409` and `422`** are what the draft standard says for these two cases [[6]](#r6). `Idempotent-Replayed: true` is the header that Stripe sends [[3]](#r3).

Sources: [[3]](#r3)[[6]](#r6)[[16]](#r16)

<a id="ir-11"></a>
## `IR-11` Stored Responses
<!-- The Record |  | Whether a refusal, an error and a time-out are remembered -->
The bakery writes "done" only when the cake exists. An answer that says "I didn't start" isn't written down, or Ben could never repair his order. An answer that says "I don't know" isn't final either.

| Result | Work started? | Stored | What the same key does next |
|---|---|---|---|
| `400`, `401`, `403`, `429`, `503` at the door | no | no | runs as a new request |
| `201` paid | yes | yes | same `201` |
| `402` card declined | yes | yes | same `402`. A new card is a new intention and needs a new key |
| `500`, and nothing was saved | no | no | runs as a new request |
| `500` or time-out after the bank was called | yes, unknown | stays `started` | `409`, then takeover and the true result |

**In the last row the real services disagree.** Stripe runs an older and a newer API side by side, v1 and v2. The first one stores the `500` as well. The same key gets the same `500` again, and Stripe tells you to treat the result as unknown [[3]](#r3)[[4]](#r4). That's simple and honest, and it leaves the search for the truth to the client. Stripe's v2 carries failed work to its end when possible and returns a new answer [[4]](#r4). Orchard does the same.

If the API has versions, store the version next to the answer, or store the payment and write the answer anew. Otherwise a client that has moved to a newer version gets an old form back.

Sources: [[3]](#r3)[[4]](#r4)

<a id="ir-12"></a>
## `IR-12` Key Expiry
<!-- The Record |  | What it costs to remember, and what a retry on day 3 does -->
An old order book is thrown away one day. After that the word "Mia's cake" is new again, and whoever calls with it gets a second cake. So the record has to live longer than the longest time that any client, queue or backup may still send its key.

[`size.sql`](size.sql) measures the size of a record in PostgreSQL 17. The key has 36 characters, the fingerprint 32 bytes, the answer 128. Keys arrive in random order, dates in rising order:

| Bytes per record | Table | Index of keys | Index of dates | Total |
|---|---:|---:|---:|---:|
| 1,000,000 finished records, loaded once | 303.4 | 104.8 | 22.5 | 430.7 |
| kept for 7 days, after 21 days of use | 370.6 | 120.8 | 57.8 | 549.3 |

The second row is the one to plan with, 28 % more (**calc**). There each record is written twice, as `started` and as `done`, and the oldest day is deleted every day. PostgreSQL doesn't overwrite a row. It writes a new version next to the old one, and a clean-up called `VACUUM`, here once a day, makes the place of the old one free again. Some of that space is always empty. So the storage below is a floor. For Orchard's 7 days in use it's 14 M × 549.3 B = 7.69 GB (**calc**).

| Kept for | Records | Storage, at least (**calc**) | A retry on day 3 |
|---|---:|---:|---|
| 24 hours | 2 M | 0.86 GB | **a second payment**, unless a business key stops it |
| 7 days (Orchard) | 14 M | 6.03 GB | the stored `201` |
| 45 days | 90 M | 38.76 GB | the stored `201` |

- **Storage isn't the argument for 24 hours.** Stripe v1 may remove keys once they're at least 24 hours old [[4]](#r4). Brandur Leach, who wrote about building this in PostgreSQL, proposes about 72 hours with a reason: a bug released on Friday can still be repaired on Monday [[17]](#r17).
- **The client has to stop first.** Orchard's clients stop after 24 hours, six days before the key goes. After that they ask what happened instead of sending again.
- **The promise is the smaller of two**: the time you chose, and what fits on the disk. If records are dropped when space runs out, the time shrinks on the day with the most traffic ([RC-33](#rc-33)). So watch the age of the oldest finished record, and raise an alarm when it falls below 7 days.
- **Never delete `started`.** An old unfinished record is a payment with an unknown result. It belongs in an alarm.
- **Don't cut the table by day.** A large table can be split into parts, called partitions, one per day. Throwing away a whole part is quick, so the idea is tempting. But each part has its own index. A key that arrives today is only looked for in the part of today [[18]](#r18), and yesterday's entry stands in another one. The same key before and after midnight, from [`inside.sh`](inside.sh):

```text
day 14: INSERT 0 1        first time, accepted
day 14: INSERT 0 0        known, refused
day 15: INSERT 0 1        accepted again: a second payment
```

Cut the table by account instead, and delete old rows in small batches: 2,000,000 a day are 23 rows a second.

Sources: [[4]](#r4)[[17]](#r17)[[18]](#r18)

<a id="ch-13"></a>
## `CH-13` Idempotency Strategies Compared
<!-- Choices | When to take which | Which of five ways fits your request, and what each one costs -->
A key with a record is the strongest tool and the most expensive one. Take the first row that fits.

| Way | Fits when | Costs | Doesn't protect against |
|---|---|---|---|
| **Name the result** ("set to paid") | the request replaces a value | nothing | late repeats, unless the old state is a condition |
| **Condition** (the header `If-Match`: "only if it's still version 7") | clients edit the same thing | one number per row | the repeat gets an error although it had worked |
| **Business key** (one payment per order) | the matter has a name | one unique index | a wrong or missing answer to the repeat |
| **Key and record, one database** | the whole effect is in your database | one more row, written twice, in the same transaction | nothing inside, if the record is kept long enough |
| **Key, record, lease and a name for the outside** | another company is called | the same row in two transactions, a takeover, a job for leftovers | an outside partner that can't recognize a repeat |

- **A payment endpoint needs rows 3 and 5 together.** Two tabs need the business key, lost answers the record.
- **Reading needs none of it.** Neither does a click counter that may be wrong by one.
- **From about four outside calls on**, a workflow engine, a program that saves after each step how far a long task is, keeps this record better than you do: [Durable Execution](../durable-execution/README.md).

What a client has to configure is little: one key per intention, saved before sending. A time limit per attempt that's longer than a normal answer, 10 s against 0.8 s here. An end to the retries, 24 hours. And growing pauses between them, see [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md).

The rules are clear now. But "save the key, unless it's there" has to be decided between two requests in the same thousandth of a second, and the server can lose power between any two lines. What exactly happens then?

# Level 3: Under the hood
One payment in slow motion, then the bytes, the races, the crashes and the other machines. Real programs answer every question that can be answered by running them.

<a id="sm-14"></a>
## `SM-14` Payment Retry Timeline
<!-- Slow Motion | One payment, five tries | What the record says at each moment while the money moves once -->
The shop pays 129.90 EUR, and everything goes wrong that can. The server dies after the bank has paid, two retries arrive in the same millisecond, and three days later a restored backup sends the payment again. It's the story of the order book: Ana faints, Carl waits for the end of her time, and then he asks the oven.

A **try** is one send by the shop. An **attempt** is one claim on the record: it starts at 1, and each takeover adds one. Here five tries become two attempts. The **lease** is the time next to "started", 15 s.

![Animation in 12 steps with a shop, Orchard and a bank. Below each stands its memory: the saved key, the record, and how often money moved. The record goes from no record over started, attempt 1 and started, attempt 2 to done, and the money moves once](./figures/payment-slow-motion.svg)
*Figure 7: Watch the box under Orchard. It's the only thing that all five tries can see, and it survives Ana's server. Times are those of the reference endpoint.*

| Time | What happens | In the bakery | Record afterwards | Money moved |
|---:|---|---|---|---:|
| 0.00 s | The shop saves the key and sends try 1 | Ben writes down his word and calls | none | 0 |
| 0.04 s | Ana's server commits the claim, lease until 15.04 s | Ana writes "started" and her time | `started`, attempt 1 | 0 |
| 0.05 s | It calls the bank with `pay_3K8D2WQ7` | she bakes | `started`, attempt 1 | 0 |
| 0.85 s | The bank moves the money and answers | the cake is ready in the oven | `started`, attempt 1 | **1** |
| 0.86 s | Ana's server loses power. Not even a closed connection reaches the shop | Ana faints | `started`, attempt 1 | 1 |
| 10.00 s | The shop gives up waiting. Its library sends try 2, a job for unfinished checkouts sends try 3 | Ben and his wife call at the same moment | `started`, attempt 1 | 1 |
| 10.04 s | Carl's server finds a lease with 5 s left, so tries 2 and 3 get `409`, `Retry-After: 5`. The library waits 5 s, the job doesn't come back today | Carl reads "started". Ana's time isn't over: "please call later" | `started`, attempt 1 | 1 |
| 15.12 s | Try 4 arrives, sent by the library, 0.08 s after the end of the lease. Carl's server takes over | Ana's time is over, Carl takes the order | `started`, attempt 2 | 1 |
| 15.13 s | It calls the bank with the same `pay_3K8D2WQ7` | Carl asks the oven about "Mia's cake" | `started`, attempt 2 | 1 |
| 15.22 s | The bank knows the name and repeats its first answer. Orchard saves record and payment | he finds it baked and writes "done" | `done`, `201` | 1 |
| 15.26 s | The shop has its answer | Ben hears "yes" | `done`, `201` | 1 |
| day 3 | The shop restores a backup from before 15.26 s. Its job finds the checkout open and sends try 5: same `201` | Ben calls once more, the book says "done" | `done`, `201` | 1 |

Five tries reached Orchard, two calls reached the bank, and 129.90 EUR moved once. Three things carried it:

- **The claim was committed before the call.** Otherwise tries 2 and 3 would have found nothing at 10.04 s and paid again.
- **The name for the bank was in the claim.** Try 4 could only repeat the call because it knew `pay_3K8D2WQ7`.
- **The key was saved at the client.** Even the backup had it.

From 0.85 s to 15.22 s the record is wrong about the world. It says "started" while the money has moved. No design removes that window. A good one makes it harmless.

<a id="st-15"></a>
## `ST-15` Bytes of the Key Header
<!-- On Disk | From the wire to the page | Why the same key with and without quotes is two keys -->
The key is a line of 57 bytes in a request of 262. The two quotation marks belong to it, and they cause real trouble.

| Bytes | Content | Meaning |
|---:|---|---|
| 15 | `Idempotency-Key` | name of the header, upper and lower case don't matter |
| 2 | `: ` | separator |
| 1 | `"` | begins a string in the draft's format |
| 36 | `5f0c7c1e-8d0b-4f0e-9a51-0b6f3f2f6a77` | the key |
| 1 | `"` | ends the string |
| 2 | CR LF | end of the line |

15 + 2 + 1 + 36 + 1 + 2 = 57 bytes. The head has 206 bytes with its empty line, the body 56 (**calc**, [`arithmetic.py`](arithmetic.py)).

The draft standard defines the value as a string in quotes [[6]](#r6). Stripe's examples send the key without them [[4]](#r4). A server that saves the raw text sees two different keys. A client library that starts to add quotes, on the day of an update, then turns each open retry into a new payment. So take the quotes off before you compare, and accept both forms.

The name of the header has an effect of its own: some programs repeat a `POST` only if it's there ([RA-21](#ra-21)).

Sources: [[4]](#r4)[[6]](#r6)

<a id="st-16"></a>
## `ST-16` Record Schema
<!-- On Disk |  | Which columns answer the four questions of the next attempt -->
The line in the order book has to answer four questions. Is this the same request? Is somebody working on it? May I take over? What do I answer?

```sql
CREATE TABLE idempotency_record (
  account_id    text        NOT NULL,
  key           text        NOT NULL CHECK (length(key) BETWEEN 1 AND 255),
  fingerprint   bytea       NOT NULL,                  -- same request?
  state         text        NOT NULL DEFAULT 'started' CHECK (state IN ('started', 'done')),
  attempt       int         NOT NULL DEFAULT 1,        -- fencing token, +1 at every takeover
  locked_until  timestamptz NOT NULL,                  -- the lease of that attempt
  payment_id    text        NOT NULL,                  -- chosen here, also the bank's reference
  status_code   int,
  response_body text,
  created_at    timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (account_id, key),
  CHECK ((state = 'done') = (status_code IS NOT NULL))
);
```

```mermaid
flowchart LR
    N(["no row"]) -- insert --> S1["started, attempt 1"]
    S1 -- "result saved" --> D["done"]
    S1 -- "lease over" --> S2["started, attempt 2"]
    S2 -- "result saved" --> D
    D -- "after 7 days" --> X(["deleted"])
```
*Figure 8: The record has two states, and each takeover raises the attempt by one. There's no state "failed": a refused card is "done" with 402, and everything else is unfinished.*

- **The key is an opaque text**, not a `uuid` column, because clients choose it. 255 characters is also Stripe's limit [[4]](#r4).
- **`payment_id` is chosen before the bank is called.** It's the one value that all attempts share.
- **The clock is the database's.** `locked_until` is written and compared with `now()` on the primary. Two application servers never compare their own clocks.
- **Large or secret answers** don't belong here. Save the payment's id and build the answer from the payment.

The full file, with the table of payments, is [`schema.sql`](schema.sql).

Sources: [[4]](#r4)

<a id="st-17"></a>
## `ST-17` Unique Index Entry
<!-- On Disk |  | What another session can see of a claim that isn't committed yet -->
The free line in the book is an entry in a B-tree, a sorted tree of pages on disk. It's written **before** the transaction commits, and that's why a second request can stumble over it. [`inside.sh`](inside.sh) claims a key, doesn't commit, and looks into the pages from another session (PostgreSQL 17, extension `pageinspect`):

```text
 visible_rows
            0                                       a normal query sees nothing

itemoffset | 1
ctid       | (0,1)                                  but the entry is there, 64 bytes long
itemlen    | 64
data       | 1d 61 63 63 74 5f 35 48 38 54 32 4c 57 43 4b 35 66 30 63 37 63 31 65 2d ... 37 37 00 00 00 00 00
```

![A map of the 64 bytes: 6 bytes where the row is, 2 bytes size, a length byte 1d and the account, a length byte 4b and the key, 5 bytes padding](./figures/index-entry.svg)
*Figure 9: The entry holds the account, the key and the place of the row. It doesn't hold whether the row counts. For that, PostgreSQL has to look at the row itself. Bytes from inside.sh.*

`1d` is the length byte of a short text: 0x1d = 29 = 2 × 14 + 1, so 14 bytes with itself, and `acct_5H8T2LWC` has 13. `4b` = 75 = 2 × 37 + 1 for the 36 characters of the key. With the 8 bytes in front that's 8 + 14 + 37 = 59, padded to 64 (**calc**).

Whether the row counts depends on `t_xmin`, the number of the transaction that wrote it, and on one bit:

| Moment | `t_xmin` | Flags | Bit 0x100, "writer committed" | Transaction 743 is |
|---|---:|---|---|---|
| A has inserted, not committed | 743 | `0x803` | 0 | in progress |
| A has committed | 743 | `0x803` | 0 | committed |
| after the first reader | 743 | `0x903` | 1 | committed |

`COMMIT` doesn't touch the row. The first reader looks up transaction 743 in the commit log, and then sets the bit so that later readers don't have to.

This is the second request, in PostgreSQL's own source code [[38]](#r38). `_bt_check_unique` finds the entry, sees an unfinished writer, and returns its number as `xwait`:

```c
if (unlikely(TransactionIdIsValid(xwait)))
{
    /* Have to wait for the other guy ... */
    _bt_relbuf(rel, insertstate.buf);              /* let go of the page */
    ...
    if (speculativeToken)
        SpeculativeInsertionWait(xwait, speculativeToken);
    else
        XactLockTableWait(xwait, rel, &itup->t_tid, XLTW_InsertIndex);
    /* start over... */
    goto search;                                   /* and look again */
}
```

It gives the page back, sleeps until transaction 743 ends, and **searches again from the start**. That's Carl, who waits until Ana has finished writing and then reads the line. `INSERT ... ON CONFLICT` runs the same check, first without writing anything and then once more while it inserts [[39]](#r39).

**A surprise**: an insert that fails isn't free. After 1,000 repeats of a known key the table holds:

| Statement | Row versions | Table |
|---|---:|---:|
| plain `INSERT`, error `23505` each time | 1,001 | 147,456 bytes |
| `INSERT ... ON CONFLICT DO NOTHING` | 1 | 8,192 bytes |

The plain insert writes its row first and asks the index afterwards. Each refused one leaves a dead row for the clean-up.

Sources: [[38]](#r38)[[39]](#r39)

<a id="st-18"></a>
## `ST-18` Request Fingerprint
<!-- On Disk |  | How the server notices that a known key came with another request -->
Ben calls with "Mia's cake", but now he wants two of them. That's not a repeat, and "yes, it's ready" would be a wrong answer. The server notices because it has saved a hash of the first request, a short number computed from all its bytes.

SHA-256 over method, path and body, first 4 bytes, from [`arithmetic.py`](arithmetic.py):

| Body | Hash of the raw bytes | Hash after sorting the fields |
|---|---|---|
| `{"order":"ord_7Q2M9KX4","amount":12990,"currency":"EUR"}` | `e34370bd` | `a2eb4041` |
| `{"amount":12990,"currency":"EUR","order":"ord_7Q2M9KX4"}` | `a2eb4041` | `a2eb4041` |
| `{"order":"ord_7Q2M9KX4","amount":1299,"currency":"EUR"}` | `3e0305d1` | `35894032` |

- **Raw or sorted?** Rows 1 and 2 are the same payment. A client that builds its JSON anew for each attempt can change the order of the fields, and raw bytes give a false alarm. RFC 8785 defines one form of JSON for hashing [[9]](#r9).
- **Hash what the client sent, not what you made of it.** If defaults are filled in first, a release with a new default changes the hash of requests that are being retried at that moment.
- **What to answer**: the draft says `422` [[6]](#r6). Stripe, Square and Amazon return an error too [[4]](#r4)[[5]](#r5)[[10]](#r10).
- **A hash doesn't hide a card number.** If the first 6 and last 4 of its 16 digits are known, 10⁶ candidates are left. One core of an Apple M1 Max tried 987,655 of them in 0.64 s and had the number. Use a hash with a secret key (HMAC), or leave the field out.

Sources: [[4]](#r4)[[5]](#r5)[[6]](#r6)[[9]](#r9)[[10]](#r10)

<a id="ra-19"></a>
## `RA-19` Atomic Key Insert
<!-- Races | Two at the same moment | How an insert decides between two requests in the same millisecond -->
Ana and Carl look into the book at the same moment, both find nothing, both bake. "Look, then write" always has that gap. So the write itself has to be the question, and the unique index gives the answer:

```sql
INSERT INTO idempotency_record (account_id, key, fingerprint, locked_until, payment_id)
VALUES ($1, $2, $3, now() + interval '15 s', $4)
ON CONFLICT DO NOTHING
RETURNING state, attempt;      -- 1 row: the request is mine. 0 rows: somebody was here first
```

[`race.sh`](race.sh) lets session A insert a key and stay in its transaction for 2 s. Session B inserts the same key half a second later (Apple M1 Max, PostgreSQL 17):

![Timeline. A inserts at 0 ms and commits at about 2,000 ms. B inserts the same key at about 510 ms, waits about 1,490 ms, and gets 0 rows](./figures/race.svg)
*Figure 10: B gets no answer until A's transaction has ended, whatever the end is. The space between the lines isn't to scale. The wait was measured, 1,489 to 1,492 ms in three runs of race.sh. A sleeps for 2,000 ms, and B's start is the difference.*

While B sleeps, a third session sees what it waits for. It's not a row, it's the number of a transaction:

```text
   locktype    |     mode      | granted | count
 transactionid | ExclusiveLock | t       |     1        <- A holds its own transaction number
 transactionid | ShareLock     | f       |     1        <- B asks for it, and gets it when A ends
```

| How A ends | B's `INSERT` returns | after, in three runs | B's next `SELECT` sees |
|---|---|---:|---|
| 1. `COMMIT` | `INSERT 0 0`, no row from `RETURNING` | 1,489 to 1,492 ms | A's row: `done`, `201`, `pay_1` |
| 2. `ROLLBACK` | `INSERT 0 1`, row `started`, attempt 1 | 1,490 to 1,491 ms | its own row. B is now the first |
| 3. A's program is killed with `SIGKILL` | `INSERT 0 1` | 1,489 to 1,497 ms | its own row |
| 4. `COMMIT`, B in REPEATABLE READ | `ERROR 40001: could not serialize access due to concurrent update` | 1,487 to 1,494 ms | nothing, B's transaction is lost |
| 5. `COMMIT`, B with `lock_timeout = '300ms'` | `ERROR 55P03: canceling statement due to lock timeout` | 303 ms | nothing, B's transaction is lost |

Two rows surprise people:

- **Row 1: the insert reports a conflict with a row that it can't show you.** In READ COMMITTED a statement sees the state at its own start, and A's row was committed later. The **next** statement sees it [[12]](#r12)[[13]](#r13). So insert and select have to be two statements. The popular single statement fails exactly in the race it was written for:

```sql
WITH ins AS (INSERT INTO idempotency_record (...) VALUES (...) ON CONFLICT DO NOTHING RETURNING state)
SELECT 'mine' AS who, state FROM ins
UNION ALL SELECT 'theirs', state FROM idempotency_record WHERE key = 'k1';
--  who | state
-- (0 rows)          neither mine nor theirs, although A has committed
```

- **Row 3: the dead program kept the key for 0.8 s after its death.** It was killed 1.2 s after its insert, while the database ran a statement for it. PostgreSQL only notices a dead client when it talks to it. [`killed_client.sh`](killed_client.sh) kills A 0.7 s after B asked:

| What A's session was doing | B waited |
|---|---:|
| idle inside its transaction | 699 ms, freed at once |
| running a 5 s statement | 4,481 ms, until the statement ended |
| the same, with `client_connection_check_interval = '200ms'` (default 0 = off, in 17 and still in 19 [[14]](#r14)[[31]](#r31)) | 889 ms |

A machine that loses power sends nothing at all, not even a closed connection. Then only `idle_in_transaction_session_timeout` ends the transaction, and it's off by default [[15]](#r15).

**PostgreSQL 19 closes the gap of row 1.** Its new `ON CONFLICT ... DO SELECT` waits in the same way and then returns the other session's row [[29]](#r29)[[30]](#r30). This form is written from the manual and wasn't run here:

```sql
INSERT INTO idempotency_record (...) VALUES (...)
ON CONFLICT (account_id, key) DO SELECT
RETURNING old.key IS NULL AS mine, state, attempt, status_code, response_body;   -- PostgreSQL 19
```

Other stores answer the same question differently. The PostgreSQL row was run, the others are from their documentation:

| Store | "Save it unless it's there" | The second one |
|---|---|---|
| PostgreSQL 17 | `INSERT ... ON CONFLICT DO NOTHING` | waits for the end of the first transaction |
| MySQL 9.7, InnoDB | `INSERT` with a unique key | gets a shared lock on the entry after a duplicate-key error. Three sessions can deadlock when the first rolls back [[41]](#r41) |
| Redis | `SET key value NX` | gets a null answer at once [[40]](#r40). There's no common transaction with your database |
| DynamoDB | a write with a condition | fails at once, and returns the existing item if `ReturnValuesOnConditionCheckFailure` is `ALL_OLD` [[21]](#r21) |

A loop is still needed around insert and select. If the row is deleted between the two, B finds nothing and starts again.

Sources: [[11]](#r11)[[12]](#r12)[[13]](#r13)[[14]](#r14)[[15]](#r15)[[21]](#r21)[[29]](#r29)[[30]](#r30)[[31]](#r31)[[40]](#r40)[[41]](#r41)

<a id="ra-20"></a>
## `RA-20` Concurrent Duplicates
<!-- Races |  | Whether the second one waits, gets a 409, or takes over -->
Two tries of one payment overlap whenever the client is less patient than the server. What the second one is told depends on where the first one is:

| The second attempt finds | Meaning | Orchard answers |
|---|---|---|
| its insert waits | the first is inside its first transaction, a few ms | waits, at most 300 ms, then `409` |
| `started`, lease running | the first is talking to the bank | `409`, `Retry-After` = seconds left in the lease |
| `started`, lease over | the first is dead or stuck | takes over ([CR-26](#cr-26)) |
| `done`, same fingerprint | finished | the stored answer |
| any state, other fingerprint | a bug in the client | `422` |

**Why not let the second one wait to the end?** It would work without any code: keep the insert uncommitted until the bank has answered, and the database makes the others wait. For a few milliseconds that's right. With a bank in the middle each payment holds a transaction and a connection for the whole call. By [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md) (number inside = arrivals × time) that's 23.1/s × 0.8 s = 19 open transactions on a good day, and 23.1/s × 8 s = 185 when the bank is slow (**calc**), waiting duplicates not included. So the claim is committed first, and later tries see `started`.

A friendlier `409` holds the second request for up to 5 s and reads the record every 100 ms. That costs up to 5 / 0.1 = 50 lookups for each waiting request (**calc**), and most clients then never see a `409`.

<a id="ra-21"></a>
## `RA-21` Automatic POST Retries
<!-- Races |  | Who sends a POST again although nobody configured a retry -->
Ben didn't call twice, his telephone did. Programs keep a connection open and use it for the next request. If the server closes it at the moment in which the next request leaves, the sender sees a broken connection. It can't tell whether the server took the request first. What then happens is decided in the HTTP library:

| Sender | A `POST` on a reused connection breaks after it was written |
|---|---|
| Go 1.27, `net/http` | not repeated. **Repeated, if it has the header `Idempotency-Key` or `X-Idempotency-Key`**, and the body can be read again [[43]](#r43)[[44]](#r44) |
| Chromium 159 | repeated, whatever the method, if no part of an answer has arrived [[45]](#r45) |

Go reads the header as a promise that a repeat does no harm. So the day on which a client adds the key can be the day of its first automatic duplicate. That has two consequences:

- **The server has to expect two of one click** even if no client has configured a retry. A server that accepts the header and ignores it is worse off than without it.
- **The key has to exist before the first byte is sent.** The library repeats the same bytes, below your own code.

More programs, and why idle connections break so often: [POST](../../http-methods/post/README.md).

Sources: [[43]](#r43)[[44]](#r44)[[45]](#r45)

<a id="cr-22"></a>
## `CR-22` Atomic Effect & Record
<!-- Crash Recovery | When the power goes out | Why one database transaction ends most of the trouble -->
If the bakery could write the line and bake the cake in one single motion, nobody could faint in between. A database can do that, as long as the whole effect lives inside it. Then a crash leaves both or neither.

```sql
BEGIN;
INSERT INTO idempotency_record (...) VALUES (...) ON CONFLICT DO NOTHING RETURNING state;  -- 0 rows: replay
UPDATE store_credit SET cents = cents - 12990 WHERE customer_id = 7 AND cents >= 12990;
UPDATE idempotency_record SET state = 'done', status_code = 201, response_body = $1
 WHERE account_id = $2 AND key = $3;
COMMIT;
```

No lease, no takeover: the database rolls back, and the next try starts from nothing. Amazon states the same rule for its services: the token and all changes are recorded in one atomic operation [[5]](#r5).

- **Messages belong in the same transaction**, as a row in an outbox table ([Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md)).
- **The answer to `COMMIT` can get lost too.** Then the server is a client with a dead line. The cure is the same: read the record by its key. If it's there, the transaction was committed.

Sources: [[5]](#r5)

<a id="cr-23"></a>
## `CR-23` Crash Points
<!-- Crash Recovery |  | What the next attempt finds after a crash at each of five points -->
With a bank in the middle, one transaction isn't enough, because the bank can't take part in it. The request becomes: commit the claim, call the bank, commit the result. A crash can hit at five points, and the next try can only see three different records.

![A table of five crash points A to E. Our record says none, started, started, started, done. The bank has nothing, nothing, unknown, paid, paid](./figures/crash-points.svg)
*Figure 11: After the crashes B, C and D our record is the same, and the bank's truth is a different one each time. More columns don't help.*

| Crash | Our record | At the bank | The next try must |
|---|---|---|---|
| **A** before the claim is saved | none | nothing | start normally |
| **B** claim saved, bank not called | `started` | nothing | wait for the lease, take over, call the bank |
| **C** call sent, no answer yet | `started` | **unknown** | the same as B |
| **D** bank has paid, result not saved | `started` | paid | the same as B |
| **E** result saved, answer not sent | `done` | paid | send the stored answer |

Why do more columns not help? A mark "I'm about to call" is written before the call, a mark "I have called" after it. The crash can always fall between the mark and the call. The knowledge is only at the bank, so only the bank can decide it. That's Carl in front of the oven.

[`crash_lab.py`](crash_lab.py) kills a payment server with `SIGKILL` at each point and calls it again with the same key, at once and after the lease. The lease is 1.5 s here, and the bank is a second database that works on after the server's death (Apple M1 Max, PostgreSQL 17):

```text
crash  record after    at bank  retry at once        retry after the lease  transfers
-- the bank recognizes a repeated reference
A      none                0  201 paid             201 paid (replayed)    1
B      started, attempt 1  0  409 still running    201 paid               1
C      started, attempt 1  0  409 still running    201 paid               1
D      started, attempt 1  1  409 still running    201 paid               1
E      done, attempt 1     1  201 paid (replayed)  201 paid (replayed)    1
-- the bank does not recognize a repeated reference
A      none                0  201 paid             201 paid (replayed)    1
B      started, attempt 1  0  409 still running    201 paid               1
C      started, attempt 1  0  409 still running    201 paid               2
D      started, attempt 1  1  409 still running    201 paid               2
E      done, attempt 1     1  201 paid (replayed)  201 paid (replayed)    1
```

The code is the same in both halves. In C and D the customer pays twice as soon as the bank doesn't recognize the reference. Orchard's own table is perfect in all ten runs, and in two of them it's wrong about the world.

Sources: [[3]](#r3)

<a id="cr-24"></a>
## `CR-24` External Side Effects
<!-- Crash Recovery |  | How to go on when the outside call may have happened -->
Carl finds "started" and an empty kitchen. What he may do depends on one property of the oven: can he ask it about "Mia's cake"?

| The bank | What the takeover does | Remaining risk |
|---|---|---|
| **recognizes a repeated reference** | sends the same call with the same `pay_3K8D2WQ7` | none, while the bank still remembers it |
| **can only be asked** by reference | asks. Found: save it. **Not found: that isn't a no yet** | the first call may still be on its way |
| **neither** | doesn't call again. The payment stays `pending` until the bank's statement shows it | hours or days of not knowing |

- **"Not found" is only true for the moment of the question.** In run C of the lab the bank had nothing when the server died, and paid 0.2 s later. Wait until the first call can't be carried out anymore, ask again, and only then send.
- **The reference is saved before the call and doesn't contain the attempt number.** Otherwise attempt 2 is a new payment for the bank.
- **Check how long the other side remembers.** If it may forget after 24 hours, a takeover on day 2 has no protection. That payment goes to [Reconciliation](../reconciliation/README.md).

A real bank of the first kind: the Open Banking standard of the United Kingdom makes the header `x-idempotency-key` part of its payment calls. The key has at most 40 characters. The bank has to recognize it for 24 hours, must not create a second payment, and answers `201` with the **current** state. A client has to wait at least 1 second before it repeats, and must not use the repeat to ask for news [[42]](#r42).

**Clients don't always come back.** A job has to finish what they leave behind:

```sql
SELECT account_id, key FROM idempotency_record
 WHERE state = 'started' AND locked_until < now()
 ORDER BY locked_until LIMIT 100 FOR UPDATE SKIP LOCKED;     -- then a takeover for each
```

For the third kind of bank Orchard answers `202` with the payment as `pending`, and reports the end by [webhook](../../push-streaming-styles/webhooks/README.md).

Sources: [[42]](#r42)

<a id="cr-25"></a>
## `CR-25` Recovery Points
<!-- Crash Recovery |  | How a long request restarts at its last finished step -->
A wedding cake has several steps, and a new baker doesn't start again with the flour. A request with several outside calls works the same way. Cut it into phases: a local transaction, one outside call, then a local transaction that saves the result and the name of the next step.

| `step` after the commit | Next outside call | Name used outside |
|---|---|---|
| `claimed` | capture 129.90 at the bank | `pay_3K8D2WQ7` |
| `captured` | book it in the ledger service | `pay_3K8D2WQ7/capture` |
| `booked` | send the receipt | `pay_3K8D2WQ7/receipt` |
| `done` | none | |

A takeover reads `step` and continues there. Only the one call after the last saved step can have an unknown result. A release that adds a step has to keep the old names, because records from before the release still wait between two of them.

Airbnb's payment library makes the same cut and calls the phases Pre-RPC, RPC and Post-RPC. Its two rules: no network calls in the first and last, no database work in the middle one [[7]](#r7). Brandur Leach describes it for PostgreSQL as atomic phases with recovery points [[17]](#r17).

Sources: [[7]](#r7)[[17]](#r17)

<a id="cr-26"></a>
## `CR-26` Leases & Fencing Tokens
<!-- Crash Recovery |  | When another may take over, and what happens if the first wakes up -->
Ana has fainted, and Carl takes over at twelve. Then Ana wakes up and goes on where she stopped. In a computer that's the normal case: a worker isn't dead, only frozen by a memory clean-up, a paused [virtual machine](../../../cloud/compute/virtual-machines/README.md) or a slow disk.

![Timeline. Ana, worker 1, claims with number 1 and freezes. Carl, worker 2, takes over at 15.1 s with number 2 and writes. Worker 1 wakes at 20 s, writes as 1 and is refused](./figures/fencing.svg)
*Figure 12: Every takeover raises the number in the record. A worker writes only if its own number is still the current one, so the late one changes nothing. The times are an example.*

Taking over is one statement with conditions. Of several candidates one gets a row:

```sql
UPDATE idempotency_record
   SET attempt = attempt + 1, locked_until = now() + interval '15 s'
 WHERE account_id = $1 AND key = $2 AND state = 'started' AND locked_until < now()
RETURNING attempt, payment_id;                    -- 0 rows: somebody else has it
```

Finishing asks again whether the claim is still yours. `attempt` is the **fencing token**, a number that only grows and is checked by the store at the moment of writing [[19]](#r19):

```sql
WITH fence AS (
  UPDATE idempotency_record SET state = 'done', status_code = 201, response_body = $3
   WHERE account_id = $1 AND key = $2 AND state = 'started' AND attempt = $4   -- the number I got
  RETURNING payment_id)
UPDATE payment SET status = 'paid' FROM fence WHERE id = fence.payment_id;
```

Output of [`race.sh`](race.sh), shortened:

```text
-- workers 2 and 3 try to take over an ended lease        UPDATE 1 (attempt 2), then UPDATE 0
-- worker 1 wakes up and finishes with attempt = 1        UPDATE 0
-- worker 2 finishes with attempt = 2                     UPDATE 1
```

- **Asking "is my lease still valid?" before the write isn't enough.** The pause can come between the question and the write.
- **The fence protects Orchard's database, not the bank.** Worker 1 may wake up just before its call to the bank, and nothing in PostgreSQL can stop that call. Only the shared reference makes it harmless.
- **Length**: 10 s limit + 5 s margin = 15 s. Airbnb's rule is the same: longer than the time-out of the outside call [[7]](#r7). Too short costs double work, too long keeps customers waiting after a crash.
- **Renewing the lease** during a long call allows a short one. But a worker that hangs and still renews holds its key forever, so limit the renewals.

Sources: [[7]](#r7)[[19]](#r19)

<a id="ds-27"></a>
## `DS-27` Record Location
<!-- Many Machines | One book for everybody | What happens when the record isn't where the retry looks for it -->
A bakery with two shops and two books bakes two cakes again. The record only helps if every retry looks into the **same** book, and in a book that's up to date.

| Where the record is | What goes wrong | What to do |
|---|---|---|
| **On a copy** that runs behind the primary | A retry reads the copy, finds nothing and pays again. Airbnb describes this danger of its own design [[7]](#r7) | Read and write records on the primary only |
| **On a primary that is lost**, with a copy 100 ms behind | 23.1/s × 0.1 s = 2.3 claims are gone (**calc**), and their retries look new | Let these transactions wait for a second machine (`synchronous_commit`) |
| **Only in Redis**, saved to disk once a second | A crash can lose 1 s of writes [[23]](#r23) = 23 keys (**calc**), in the same second in which clients lose their answers | Keep the record next to the effect, use a cache only in front of it |
| **In two regions**, each with its own records | A retry often takes another way because something is broken, and arrives in the other region | Give every account a home region |

**Regions in numbers.** With a home region the other one forwards the request, which costs up to 80 ms and only for those requests. A claim that both regions confirm costs at least 80 ms for each payment, and needs a third place to decide who goes on when one is lost. Adyen says openly that it doesn't check for duplicates across its regional addresses [[8]](#r8), so a client has to stay in one region for all tries.

If the home region can't be reached, Orchard's other region answers `503` and doesn't take the payment. A late payment is repaired by a retry, a double one only by a refund.

Sources: [[7]](#r7)[[8]](#r8)[[23]](#r23)

<a id="ds-28"></a>
## `DS-28` Key Propagation
<!-- Many Machines |  | Which key each service in a chain should use -->
Behind the counter the order goes on: to the oven, to the cashier, to the driver. If all of them used the word "Mia's cake", the driver couldn't tell the delivery from the pick-up of the empty box. Pass on the identity of the payment, and derive a name for each effect:

| From, to | Key used | Why |
|---|---|---|
| client, gateway | `5f0c7c1e-...` | the client's intention |
| gateway, payment service | the same, unchanged | a gateway that makes its own key per try breaks everything behind it |
| payment service, bank | `pay_3K8D2WQ7` | saved in the claim, the same for all tries |
| payment service, ledger | `pay_3K8D2WQ7/capture` | a later refund is `pay_3K8D2WQ7/refund/1` |
| ledger, e-mail | `pay_3K8D2WQ7/receipt` | one receipt, whoever triggers it |

**A derived key depends only on things that are the same in every try.** Time, attempt number, host name and random bytes don't qualify.

It also has to fit. Adyen accepts 64 characters [[8]](#r8), Open Banking 40 [[42]](#r42). A name-based UUID (version 5) always has 36, and the same name always gives the same one:

```text
pay_3K8D2WQ7/capture     c7fa269f-7494-5c02-80b8-974f367cf70c
pay_3K8D2WQ7/refund/1    1e03edfd-d358-582f-9e96-b5b7b6c7f3db
```

Sources: [[8]](#r8)[[42]](#r42)

<a id="ds-29"></a>
## `DS-29` Consumer Deduplication
<!-- Many Machines |  | How a message has its effect once, and what "exactly once" really sells -->
A queue between two services is a postman who rings again when nobody signs. So every consumer is an endpoint with retries. Its record is smaller, because nobody waits for an answer:

```sql
BEGIN;
INSERT INTO inbox (consumer, message_id) VALUES ('ledger', 'evt_1') ON CONFLICT DO NOTHING;  -- 0 rows: skip
INSERT INTO ledger_entry (payment_id, side, amount) VALUES ('pay_3K8D2WQ7', 'debit', 12990);
COMMIT;                                              -- only now tell the queue that it's done
```

No network can deliver a message exactly once, because the sender can't know whether the last one arrived. What products sell under that name is delivery at least once, plus a memory that drops repeats. So ask how long the memory is:

| Product | Drops repeats for |
|---|---|
| Amazon SQS, FIFO queue, `MessageDeduplicationId` | 5 minutes [[20]](#r20) |
| DynamoDB `TransactWriteItems`, `ClientRequestToken` | 10 minutes after the first request is completed [[21]](#r21) |
| Orchard, `Idempotency-Key` | 7 days |

A producer that restarts after 6 minutes and sends again gets its message delivered twice, by a queue that kept its promise. The table and its clean-up belong to [Transactional Inbox](../../../distributed-systems/transaction-protocols/transactional-inbox/README.md), the theory to [Exactly-Once Processing](../../../distributed-systems/delivery-guarantees/exactly-once-processing/README.md).

Sources: [[20]](#r20)[[21]](#r21)

<a id="ds-30"></a>
## `DS-30` Retry Amplification
<!-- Many Machines |  | Where 3 tries in each layer multiply, and where the record stops them -->
Ben calls three times, and each time the telephone exchange tries the bakery three times. The bakery's phone rings nine times for one cake. The oven hears nothing of it, because eight of the nine callers find the line in the book. Copies multiply from layer to layer, up to the one that holds the record.

![Two rows. Above: the shop sends 3 requests to the gateway, the gateway 9 to the payment service, which holds the record and makes 3 calls to the bank. Below: the payment service makes 3 calls to a bank gateway, that makes 9 to the bank, and the bank 27 to its provider](./figures/retry-layers.svg)
*Figure 13: In the upper row nine requests reach the record and one gets past it. In the lower row the layers that repeat lie behind the record, and nothing stops them. Worst case, in which no layer gets an answer. Computed by [`arithmetic.py`](arithmetic.py).*

| Layer, 3 tries each | Sends for one click, at most (**calc**) | What becomes of it |
|---|---:|---|
| shop | 3 | |
| gateway | 3 × 3 = 9 | one wins the claim. 8 are a lookup of the record and get a `409` or the stored answer |
| payment service, to the bank | 3, not 27 | only the winner calls. Each takeover after 15 s may add up to 3 |

The 3 calls to the bank need errors that come quickly: after one time-out of 8 s the limit of 10 s leaves no room for another. So what grows at Orchard is its own load, 9 requests and 9 lookups for one click, at the moment when something is already in trouble.

27 calls happen where the layers lie **below** the record. If the payment service, a gateway in front of the bank and the bank itself all try three times, the bank's provider gets 3 × 3 × 3 = 27. All carry the same reference, so the money moves once, if the provider recognizes it.

Let **one** layer retry, and let the others pass the error on. Budgets and waiting times are in [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md), the cost of a refusal in [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md).

<a id="rc-31"></a>
## `RC-31` Santander, Christmas 2021
<!-- Real Cases | What it looks like when it breaks | How 75,000 payments were made twice, and how little is known about the reason -->
**What people saw.** On the morning of 25 December 2021, 75,000 payments by about 2,000 business customers of Santander's British bank "were made twice to their recipients". The bank had paid out 130 million GBP by mistake [[22]](#r22). That's 130,000,000 / 75,000 = 1,733 GBP on average (**calc**). Wages and payments to suppliers could have been among them, the bank said.

**What happened inside.** The bank spoke of a "technical issue" and of a scheduling issue which "we quickly identified and rectified". The second payments came from its own reserves, so no customer was out of pocket [[22]](#r22). What was scheduled wrongly is not public.

**What happened afterwards, and what Santander hasn't said.**

| When | What |
|---|---|
| 25 December, morning | the payments are made twice |
| by 30 December | the bank asks many other banks to help recover the money, and says that it can also ask the recipients directly [[22]](#r22) |
| the same days | one bank tells The Times that it would be reluctant if the owner of the account had already spent the money and would be overdrawn [[22]](#r22) |
| since then | what was changed in the system: not public |

A double payment can't be rolled back. It has to be asked for, one recipient at a time.

**Our reading**, not the bank's: two different stories fit its words. A job may have run twice. Or somebody sent a batch again because its confirmation was missing, which is the lost answer of this page. The cure is the same for both. The name of a payment has to come from the instruction itself, such as "standing order 17, due 25 December", with a unique index on it ([IK-08](#ik-08)). A key that's made anew for each run or each request would let both through. In the bakery: two cakes were delivered, and nobody outside knows whether the order was read twice or given twice.

<!-- no figure: the bank published no detail that a picture could show -->

Sources: [[22]](#r22)

<a id="rc-32"></a>
## `RC-32` NGINX & the Repeated POST
<!-- Real Cases |  | How a proxy sent a POST twice that the client had sent once -->
**What people saw.** People who ran NGINX found that it sent a `POST` twice, although the client had sent it once. NGINX, a program that stands in front of many web servers, passes a request on to one of several servers. When that server didn't answer in time, NGINX gave the same request to the next one. In the ticket about it a user is "surprised more people don't take this more seriously" [[35]](#r35).

```mermaid
sequenceDiagram
    participant C as Client
    participant N as NGINX before 1.9.13
    participant A as Server 1
    participant B as Server 2
    C->>N: POST, one time
    N->>A: POST
    Note over A: pays, but needs<br/>more than 60 s
    A--xN: no answer in time
    N->>B: the same POST
    Note over B: would pay again<br/>(our illustration)
    B->>N: 201
    N->>C: 201
```
*Figure 14: The client sends one request and gets one answer, and two servers did the work. The repeated `POST` is what the ticket describes. The payment in it is our illustration.*

**What happened inside.** Two defaults met, here as today's manual has them: `proxy_read_timeout` is 60 s, and `proxy_next_upstream` is `error timeout`, "try the next server after an error or a time-out" [[36]](#r36). The 60 s are the longest pause between two reads, not a limit for the whole answer. And `error` covers more than a server that can't be reached: also one that resets the connection after it got the request, for example because it crashes or restarts [[36]](#r36). Then the repeat comes at once and not after 60 s. The decision was one condition, and it didn't ask for the method. From `ngx_http_upstream.c`, version 1.9.12 [[34]](#r34):

```c
if (u->peer.tries == 0
    || !(u->conf->next_upstream & ft_type)      /* give up only if this kind of failure isn't listed */
    || ...
```

**What was changed.** Version 1.9.13 of 29 March 2016 adds a second bit, and asks for both [[32]](#r32)[[33]](#r33):

```c
if (u->request_sent
    && (r->method & (NGX_HTTP_POST|NGX_HTTP_LOCK|NGX_HTTP_PATCH)))
{
    ft_type |= NGX_HTTP_UPSTREAM_FT_NON_IDEMPOTENT;
}

if (u->peer.tries == 0
    || ((u->conf->next_upstream & ft_type) != ft_type)   /* every bit must be allowed */
```

For a `POST` that was already sent, `ft_type` now means "time-out **and** not idempotent". The default list has only the first, so NGINX gives up and answers `504`.

- **`request_sent` is the fine point.** If nothing was sent to server 1 yet, a repeat is harmless, and NGINX still tries the next server.
- **How an operator sees it.** The variables `$upstream_addr` and `$upstream_status` list every server that was asked, separated by commas [[46]](#r46). Write them into the access log, and a repeated request looks like this (example with our addresses):

```text
"POST /v1/payments HTTP/1.1" 201 upstream_addr="10.0.0.1:8080, 10.0.0.2:8080" upstream_status="504, 201"
```

  The error log has `upstream timed out` and `while reading response header from upstream` for the first server. Both texts are in the source [[33]](#r33).
- **Two limits exist, and both are off by default**: `proxy_next_upstream_tries` for the number of servers and `proxy_next_upstream_timeout` for the time [[36]](#r36).
- **`proxy_next_upstream error timeout non_idempotent;` brings the old behavior back.** Look for that word in configurations.
- **Our reading**: with an `Idempotency-Key` and one record for both servers the old behavior would have been harmless, because the second copy carries the same key. In the bakery, Ben called once and the telephone exchange rang both bakers. Every proxy, gateway and library between client and server may repeat a request, and you don't know all of them.

Sources: [[32]](#r32)[[33]](#r33)[[34]](#r34)[[35]](#r35)[[36]](#r36)[[46]](#r46)

<a id="rc-33"></a>
## `RC-33` Segment's Duplicate Events
<!-- Real Cases |  | How 0.6 % of billions of messages came twice, and how long to remember them -->
**What people saw.** Segment collects events from phones and web pages, such as "room booked". About 0.6 % of the events that arrived within 4 weeks were ones it already had [[37]](#r37). That's 6 in 1,000, and for a shop that counts its sales with them, 0.6 % too many.

**What happened inside.** It's the train in the tunnel. The phone sends its events, the server takes them, and the answer gets lost. The phone keeps the events and sends them again [[37]](#r37).

![A phone sends an event twice through the API into a queue. A worker passes it on once into the second queue](./figures/segment.svg)
*Figure 15: The duplicate is let in at the door and stopped one step later, by a worker that remembers as many ids as fit on its disk. Drawn from Segment's description [[37]](#r37).*

**The decision that carries it**: the **client** makes the id of each message, before the first try. If a client sends none, Segment's API assigns one [[37]](#r37). Such an id can't recognize a phone's repeat, because it's made anew for each arrival.

**What was changed.** In 2017 Segment described how it replaced a large group of Memcached servers with this design [[37]](#r37):

| Part | What it does |
|---|---|
| Kafka, a queue on disk, input side | split by message id, so that the same id always reaches the same worker |
| Worker with RocksDB, a database on its local disk | looks up the id. Known: drop. New: save it and pass the message on |
| [Bloom filter](../../../data-structures-algorithms/probabilistic-structures/bloom-filters/README.md) | RocksDB's own filter, one for each of its files and loaded into memory. It answers "certainly new" for most ids, and the file isn't read |
| Window: 4 weeks as the target, limited by the size of each RocksDB | the oldest ids go first. Under a spike the window can fall below 24 hours, and then an engineer on call is woken |

The worker can crash between saving the id, passing the message on and confirming the input. After a restart it reads the output queue, calls it the source of truth, and repairs its own table from it [[37]](#r37).

Segment chose size over time on purpose. A fixed window would let a spike fill the disk and stop the service for everybody. The price is a promise that depends on the load [[37]](#r37).

**Our reading**: a phone that was offline for a day and then repeats an event can be counted twice, if a spike came in between. The three places where the worker can crash are those of [CR-23](#cr-23), with the same cure: ask the outside. And how long you remember is a question of space and not only of the calendar ([IR-12](#ir-12)). In the bakery: when the book is full, the oldest page is torn out, whatever its date.

Sources: [[37]](#r37)

# Build your own
A payment server on your laptop, first naive, then better by one idea per step. You need Python 3.9 or newer and nothing else. Two files are ready in the folder [`build`](build/) next to this page: [`server.py`](build/server.py) is the server in four versions, and [`play.py`](build/play.py) plays a shop that loses answers. Save both in one folder, and you can start, because both files are complete. If you'd rather type the server yourself, all of `server.py` is on this page: put `pay_2`, `pay_3` and `pay_4` from the later steps, and `pay_5` from the first exercise, above the line `class Door`. Open a terminal in that folder. With a number `play.py` plays that step, without one it plays all six in about 9 seconds:

```bash
python3 play.py 1
python3 play.py
```

`play.py` starts the server, sends the requests, kills the server when a step asks for it, and counts the transfers at the bank. The database is SQLite, a small one that lives in a single file and comes with Python. The complete output of one run is in [`output.txt`](build/output.txt). Your payment ids will be different ones, the rest is the same.

<a id="by-34"></a>
## `BY-34` Server Without a Key
<!-- Build Your Own | From one line of memory to a takeover | Step 1: the smallest server that takes a payment, and how it charges twice -->
The file begins with its settings. `play.py` passes the version, a free port (the number of the door on your computer) and a folder for the two databases:

```python
# A payment server in four versions, each one idea better. play.py starts it: python3 play.py
import hashlib, json, os, signal, sqlite3, sys, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION, PORT, FOLDER = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
BANK_TIME = float(os.environ.get("BANK_TIME", 0.2))        # seconds the bank needs
BANK_REMEMBERS = os.environ.get("BANK_REMEMBERS", "yes") == "yes"
LEASE = 0.6                                                # seconds until another may take over
```

The smallest server has two parts. The bank is a second database that needs 0.2 s for a transfer. The function `pay_1` calls it and answers:

```python
def db(name):                                              # every statement commits by itself
    return sqlite3.connect(f"{FOLDER}/{name}.db", timeout=5, isolation_level=None)


def bank_pay(ref, amount):                                 # another company, with its own database
    time.sleep(BANK_TIME)
    with_memory = "INSERT OR IGNORE INTO transfer VALUES (?, ?)"   # ref is UNIQUE: a repeat does nothing
    db("bank").execute(with_memory, (ref if BANK_REMEMBERS else ref + uuid.uuid4().hex, amount))


def new_id():
    return "pay_" + uuid.uuid4().hex[:8]


def pay_1(key, body, crash):                               # version 1: no memory at all
    pid = new_id()
    bank_pay(pid, body["amount"])
    return 201, f"{pid} paid"
```

And this is the door through which requests come in. `VERSION` chooses the function, and `X-Crash` is a switch that we need in step 4:

```python
class Door(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        pay = globals()[f"pay_{VERSION}"]
        code, text = pay(self.headers["Idempotency-Key"], body, self.headers.get("X-Crash"))
        try:
            self.send_response(code)
            self.end_headers()
            self.wfile.write(text.encode())
        except OSError:
            pass                                           # nobody is listening anymore

    def log_message(self, *args): pass


db("bank").execute("CREATE TABLE IF NOT EXISTS transfer (ref TEXT UNIQUE, amount INTEGER)")
db("shop").execute("""CREATE TABLE IF NOT EXISTS record (key TEXT PRIMARY KEY, state TEXT,
    answer TEXT, pid TEXT, attempt INTEGER, lease_end REAL)""")
ThreadingHTTPServer(("127.0.0.1", PORT), Door).serve_forever()
```

The last lines create the two tables and open the door. The shop's side is in `play.py`. `KEY` and `BODY` are the word and the order that it sends. The class `Server` starts a server on a free port, counts the transfers at its bank, and ends it. `call` sends a payment and gives up after `patience` seconds, and `show` prints a line:

```python
import http.client, json, os, random, socket, sqlite3, subprocess, sys, tempfile, threading, time

HERE, PORT = os.path.dirname(os.path.abspath(__file__)), None      # each server gets a free port
KEY, BODY = "mia-1", {"order": "ord_7Q2M9KX4", "amount": 12990}


class Server:
    def __init__(self, version, **env):
        self.version, self.folder = version, tempfile.mkdtemp()
        self.env = {**os.environ, **env}
        self.start()

    def start(self):
        global PORT
        with socket.socket() as s: s.bind(("127.0.0.1", 0)); PORT = s.getsockname()[1]
        self.process = subprocess.Popen([sys.executable, f"{HERE}/server.py", str(self.version), str(PORT), self.folder], env=self.env)
        while True:                                    # wait until it opens its door
            if self.process.poll() is not None: sys.exit("server.py stopped at once, its message is above")
            try: return socket.create_connection(("127.0.0.1", PORT), 1).close()
            except OSError: time.sleep(0.02)

    def transfers(self):
        return sqlite3.connect(f"{self.folder}/bank.db").execute("SELECT count(*) FROM transfer").fetchone()[0]

    def stop(self, note):
        print(f"   => the bank moved the money {self.transfers()} time(s). {note}")
        self.process.kill(); self.process.wait()


def call(key=KEY, body=BODY, patience=5, crash=None):
    door = http.client.HTTPConnection("127.0.0.1", PORT, timeout=patience)
    try:
        door.request("POST", "/v1/payments", json.dumps(body), {"Idempotency-Key": key, **({"X-Crash": crash} if crash else {})})
        answer = door.getresponse()
        return f"{answer.status} {answer.read().decode()}"
    except (OSError, http.client.HTTPException):
        return "no answer"
    finally:
        door.close()


def show(what, result): print(f"   {what:<34} {result}")
```

The rest of the file plays the six steps with these parts.

`play.py 1` sends a payment and hangs up after 0.1 s. The bank needs 0.2 s, so the answer comes too late. Then it sends the same payment again:

```text
Step 1. Version 1, no key
   call, line dead after 0.1 s        no answer
   same call again                    201 pay_199da675 paid
   => the bank moved the money 2 time(s). One cake, paid twice.
```

**What's new**: you have made the double charge of [CO-05](#co-05) yourself. The server didn't notice that nobody was listening anymore. It finished its work.

<a id="by-35"></a>
## `BY-35` Key & Unique Index
<!-- Build Your Own |  | Steps 2 and 3: a key alone fails for two at once, writing first repairs it -->
**Step 2, look first.** The obvious idea: look for the key, pay if it isn't there, then write it down.

```python
def pay_2(key, body, crash):                               # version 2: look, pay, then write it down
    book = db("shop")
    row = book.execute("SELECT answer FROM record WHERE key = ?", (key,)).fetchone()
    if row:
        return 201, row[0] + " (replayed)"
    code, answer = pay_1(key, body, crash)
    book.execute("INSERT OR IGNORE INTO record (key, state, answer) VALUES (?, 'done', ?)", (key, answer))
    return code, answer
```

```text
   call, line dead after 0.1 s        no answer
   same call again                    201 pay_aa3a457f paid (replayed)
   => the bank moved the money 1 time(s). Repaired.
   one of two calls at once           201 pay_b5c46c5f paid
   one of two calls at once           201 pay_c29792d6 paid
   same call later                    201 pay_b5c46c5f paid (replayed)
   => the bank moved the money 2 time(s). Both looked before either had written.
```

It passes the test that everybody writes, one call after the other. Two calls at once break it: both look, both find nothing, both pay. That's Ana and Carl with the gap between looking and writing.

**Step 3, write first.** Version 3 saves the key before it pays. `INSERT OR IGNORE` is SQLite's `ON CONFLICT DO NOTHING`, and `rowcount` is the number of lines that the statement really changed: 1 if the key was new, 0 if it was there:

```python
def pay_3(key, body, crash):                               # version 3: write first, and the index decides
    book, pid = db("shop"), new_id()
    mine = book.execute("INSERT OR IGNORE INTO record (key, state, pid) VALUES (?, 'started', ?)", (key, pid)).rowcount
    if not mine:                                           # somebody was here before
        state, answer = book.execute("SELECT state, answer FROM record WHERE key = ?", (key,)).fetchone()
        return (201, answer + " (replayed)") if state == "done" else (409, "still running, ask again")
    bank_pay(pid, body["amount"])
    if crash == "after bank": os.kill(os.getpid(), signal.SIGKILL)         # for step 4
    answer = f"{pid} paid"
    book.execute("UPDATE record SET state = 'done', answer = ? WHERE key = ?", (answer, key))
    return 201, answer
```

```text
   one of two calls at once           201 pay_0f9d2d55 paid
   one of two calls at once           409 still running, ask again
   same call later                    201 pay_0f9d2d55 paid (replayed)
   => the bank moved the money 1 time(s). The index let one through.
```

**What's new**: the order. Claim, pay, save. The line with `crash` is a switch that kills the server, for the next step.

<a id="by-36"></a>
## `BY-36` Kill & Takeover
<!-- Build Your Own |  | Step 4: kill the server before and after the bank call, and let the next call finish -->
Now `play.py` sends `X-Crash: after bank`. The server pays, and then it kills itself with `SIGKILL`, an order of the operating system to stop at once, without a last word. That's the closest a laptop comes to a power cut. Version 3 survives with a clean book and a customer who never hears anything:

```text
   call, server killed after bank     no answer
   same call at once                  409 still running, ask again
   same call 0.7 s later              409 still running, ask again
   => the bank moved the money 1 time(s). Right, but the shop never hears it.
```

Version 4 gives the claim an end. Seven places are new, and the program names them:

```python
def pay_4(key, body, crash):                               # version 4: version 3 with a lease and a takeover
    book, pid, attempt, now = db("shop"), new_id(), 1, time.time()
    mine = book.execute("""INSERT OR IGNORE INTO record (key, state, pid, attempt, lease_end)
        VALUES (?, 'started', ?, 1, ?)""", (key, pid, now + LEASE)).rowcount                  # new: number and lease
    if not mine:
        state, answer, pid, attempt = book.execute(                                          # new: whose pid, which attempt
            "SELECT state, answer, pid, attempt FROM record WHERE key = ?", (key,)).fetchone()
        if state == "done":
            return 201, answer + " (replayed)"
        won = book.execute("""UPDATE record SET attempt = attempt + 1, lease_end = ?
            WHERE key = ? AND state = 'started' AND attempt = ? AND lease_end < ?""",
            (now + LEASE, key, attempt, now)).rowcount                                       # new: take over an ended lease
        if not won:
            return 409, "still running, ask again"
        attempt += 1                                                                         # new: go on with the SAME pid
    if crash == "before bank": os.kill(os.getpid(), signal.SIGKILL)
    bank_pay(pid, body["amount"])
    if crash == "after bank": os.kill(os.getpid(), signal.SIGKILL)
    answer = f"{pid} paid"
    saved = book.execute("UPDATE record SET state = 'done', answer = ? WHERE key = ? AND attempt = ?",
                         (answer, key, attempt)).rowcount                                    # new: only with my number
    return (201, answer) if saved else (409, "another attempt took over, ask again")
```

When the lease of 0.6 s is over, the `UPDATE` in the middle raises `attempt`, and the function goes on with the **same** `pid`:

```text
Step 4. Version 4, take over after 0.6 s
   call, server killed before bank    no answer
   same call at once                  409 still running, ask again
   same call 0.7 s later              201 pay_cdb4f155 paid
   => the bank moved the money 1 time(s). Right, and the shop knows.
   call, server killed after bank     no answer
   same call at once                  409 still running, ask again
   same call 0.7 s later              201 pay_8a94efa4 paid
   => the bank moved the money 1 time(s). Right, and the shop knows.
```

**What's new**: both crashes look the same to the shop and to the book. In the first the takeover made the transfer, in the second the bank ignored it. The server doesn't know which, and doesn't have to.

<a id="by-37"></a>
## `BY-37` Break & Measure
<!-- Build Your Own |  | Steps 5 and 6: take away the bank's memory, then count double payments -->
**Break it.** `BANK_REMEMBERS=no` makes the bank treat every call as a new one. Not a line of our server changes:

```text
Step 5. Break it: a bank without a memory
   call, server killed after bank     no answer
   same call at once                  409 still running, ask again
   same call 0.7 s later              201 pay_5e00e4d5 paid
   => the bank moved the money 2 time(s). Our book is perfect, and wrong.
```

That's crash D of [CR-23](#cr-23). No test that looks only at our own table finds it.

**Measure it.** Step 6 makes 100 payments for each row. After each answer it throws a die and sometimes pretends that the answer got lost, then sends again:

```text
   answers lost   extra, version 1   extra, version 4   formula 100 x b / (1 - b)
            0%                  0                  0                    0
           10%                  8                  0                   11
           20%                 18                  0                   25
           30%                 50                  0                   43
           40%                 70                  0                   67
```

![Extra transfers against lost answers. Version 1 rises from 0 to 70 near the formula, which ends at 67. Version 4 stays at 0](./figures/measured.svg)
*Figure 16: Without a key the double payments follow the formula of CO-05. Version 4 has the record and the takeover, and there are none, however many answers get lost. Measured by [`play.py`](build/play.py), step 6.*

Here every lost answer comes **after** the payment, so a and L of [CO-05](#co-05) are the same number b, and the formula becomes b / (1 - b). One row by hand: at 20 % it's 100 × 0.2 / 0.8 = 25 extra. The die gave 18. For so few payments a distance of 5 or 6 is normal and 7 is no surprise, just as 100 throws of a coin rarely give exactly 50 heads. (The standard deviation is √(100 × 0.2) / 0.8 = 5.6, **calc**.)

<a id="by-38"></a>
## `BY-38` Exercises
<!-- Build Your Own |  | Four questions from easy to hard, with answers that ran -->
Predict first, then run. Save each program next to `play.py`, for example as `try.py`, below these lines, and start it with `python3 try.py`. All four together are [`exercises.py`](build/exercises.py).

```python
import sqlite3, threading, time
from play import Server, call, show, BODY
```


**1. Easy.** Send a payment to version 4, then the same key with an amount of 12.99 EUR. What does it answer? Then repair it in a version 5.

```python
for version in (4, 5):
    s = Server(version); call()
    show(f"version {version}, now 12.99 EUR", call(body={**BODY, "amount": 1299})); s.stop("")
```

<details><summary>Answer</summary>

```text
   version 4, now 12.99 EUR           201 pay_a712b6e4 paid (replayed)
   => the bank moved the money 1 time(s).
   version 5, now 12.99 EUR           422 this key belongs to another request
   => the bank moved the money 1 time(s).
```

Version 4 says "paid" to a request that it never read. Version 5 saves a hash of the first request and compares, the fingerprint of [ST-18](#st-18). It keeps it in a table of its own, so that version 4 stays as it is. A real server puts it into the record:

```python
def pay_5(key, body, crash):                               # exercise 1: version 4 that also compares the request
    book, mark = db("shop"), hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
    book.execute("CREATE TABLE IF NOT EXISTS mark (key TEXT PRIMARY KEY, sha TEXT)")
    book.execute("INSERT OR IGNORE INTO mark VALUES (?, ?)", (key, mark))
    if book.execute("SELECT sha FROM mark WHERE key = ?", (key,)).fetchone()[0] != mark:
        return 422, "this key belongs to another request"
    return pay_4(key, body, crash)
```
</details>

**2. Easy.** Send a payment to version 4, delete the record, and send it again. How often does the money move?

```python
s = Server(4); show("first call", call())
sqlite3.connect(f"{s.folder}/shop.db", isolation_level=None).execute("DELETE FROM record")
show("same call after the deletion", call()); s.stop("")
```

<details><summary>Answer</summary>

Twice. For the server the key is new, so it makes a new `pid`, and for the bank that's a new transfer. This is the retry on day 3 with a memory of 24 hours, see [IR-12](#ir-12).

```text
   first call                         201 pay_734f957f paid
   same call after the deletion       201 pay_4cb750ac paid
   => the bank moved the money 2 time(s).
```
</details>

**3. Medium.** Start version 4 with `BANK_TIME=1.5`, longer than the lease of 0.6 s. Send the same payment twice, 0.8 s apart. Who gets the `201`, and how often does the money move?

```python
s = Server(4, BANK_TIME="1.5")
slow = threading.Thread(target=lambda: show("worker 1, attempt 1", call())); slow.start()
time.sleep(0.8); show("worker 2, attempt 2", call()); slow.join(); s.stop("")
```

<details><summary>Answer</summary>

```text
   worker 1, attempt 1                409 another attempt took over, ask again
   worker 2, attempt 2                201 pay_3773fab5 paid
   => the bank moved the money 1 time(s).
```

Worker 1 isn't dead, only slow. It comes back with attempt 1 while the record says 2, and its last `UPDATE` changes nothing. The attempt number works like a fence that keeps the late worker out, see [CR-26](#cr-26). The money moved once only because both used the same `pid`.
</details>

**4. Hard.** The shop never calls again after a crash. Write a job that finishes its payment.

<details><summary>Answer</summary>

Look for records that are `started` with an ended lease, and send each one through the normal door with its own key:

```python
s = Server(4); show("call, server killed after bank", call(crash="after bank"))
s.process.wait(); s.start(); time.sleep(0.7)
book = sqlite3.connect(f"{s.folder}/shop.db")
for (key,) in book.execute("SELECT key FROM record WHERE state = 'started' AND lease_end < ?", (time.time(),)).fetchall():
    show(f"the job calls with {key}", call(key=key))    # works because every order in this toy has the same body
s.stop("")
```

```text
   call, server killed after bank     no answer
   the job calls with mia-1           201 pay_95b8c932 paid
   => the bank moved the money 1 time(s).
```

The job needs no logic of its own, because the takeover is already safe against others. In the toy all orders have the same content. A real job needs the original request, so the record or the payment has to hold it.
</details>

# Reference
For looking things up: mistakes, other people's APIs, formulas, words and sources.

<a id="rf-39"></a>
## `RF-39` Common Mistakes
<!-- Reference | Look things up | What people believe about idempotency, and why it's wrong -->
| People say | In fact |
|---|---|
| "We have retries with a key, so we're safe" | Only if the key is the same in every try, saved before the first, and the record outlives the last |
| "Look whether the key exists, then insert it" | Two at once both see nothing. The insert has to decide ([RA-19](#ra-19), [BY-35](#by-35)) |
| "`409` means the payment failed" | It means "not known yet". A new key now pays twice |
| "Idempotent means the same answer" | It means the same effect. The same answer is a second promise |
| "One more column will tell us whether the bank was called" | The crash fits between the column and the call ([CR-23](#cr-23)) |
| "The lease keeps two workers apart" | Only while nobody freezes. The fence and the shared reference do ([CR-26](#cr-26)) |
| "The queue delivers exactly once" | For 5 minutes, or whatever its memory is ([DS-29](#ds-29)) |
| "Our clients don't repeat requests" | Then their HTTP library or a proxy may ([RA-21](#ra-21), [RC-32](#rc-32)). And a scheduled payment can be made twice for a reason that nobody publishes ([RC-31](#rc-31)) |

**How to notice trouble**: count repeats, `409`, `422` and takeovers per hour, and watch the age of the oldest `started` record. Repeats that fall to zero are an alarm too. With 2,000 lost answers a day, none at all means that the keys have stopped matching.

<a id="rf-40"></a>
## `RF-40` Idempotency APIs Compared
<!-- Reference |  | What Stripe, PayPal, AWS, Adyen and the IETF draft decided at each point -->
The header looks the same everywhere, the promises don't. "Not stated" means that the pages cited here don't say it, so ask before you rely on it.

| | Stripe v1 [[3]](#r3)[[4]](#r4) | PayPal REST [[24]](#r24)[[25]](#r25) | AWS | Adyen [[8]](#r8) | IETF draft -09 [[6]](#r6) |
|---|---|---|---|---|---|
| Name | `Idempotency-Key`, up to 255 characters | `PayPal-Request-Id`, not on all APIs | a parameter such as `ClientToken` (EC2, up to 64 characters [[26]](#r26)) | `idempotency-key`, up to 64 | `Idempotency-Key`, a quoted string |
| Refused by validation (`400`) | not stored, may be retried | not stated | not stated. The caller has to repair it [[5]](#r5) | not stated | left to the server's documentation |
| Server error (`500`) | **stored and replayed**. v2: carried on, new answer | retry allowed while the ID is stored, returns the latest status | may be retried until it succeeds [[5]](#r5) | retry only if the header `transient-error` is `true` | left to the server's documentation |
| Same key, other parameters | error | not stated | error for a parameter mismatch [[5]](#r5)[[21]](#r21) | not stated | `422` (SHOULD) |
| Duplicate while the first runs | `409`, not stored | first is processed, the second might fail | DynamoDB: `TransactionInProgressException` [[21]](#r21) | `422` or `409` with code `704`, or a transient error | `409` (SHOULD) |
| Kept for | at least 24 hours | up to 45 days. Orders: 6 hours, up to 72 on request [[27]](#r27) | SQS 5 min, DynamoDB 10 min, EC2 the instance's life plus an interval [[5]](#r5)[[20]](#r20)[[21]](#r21) | 7 to 14 days | the server defines it and should publish it |
| Scope | your account | not stated | the caller [[5]](#r5). EC2: per region or zone [[26]](#r26) | company account, one region | the server defines it |

- **The draft isn't a standard yet.** Version 09 is dated 21 November 2026, is listed as an active working group document, and expires on 25 May 2027 [[6]](#r6)[[28]](#r28).
- **AWS isn't one API.** Between SQS and EC2 the memory differs from 5 minutes to the life of a machine. Read the page of the operation, not of the company.
- **PayPal's "latest status" isn't a repeat of the first answer.** If the payment has moved on, the client sees the new state. Open Banking does the same [[42]](#r42).

Sources: [[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[8]](#r8)[[20]](#r20)[[21]](#r21)[[24]](#r24)[[25]](#r25)[[26]](#r26)[[27]](#r27)[[28]](#r28)[[42]](#r42)

<a id="rf-41"></a>
## `RF-41` Formulas & Programs
<!-- Reference |  | The arithmetic of the page, and which file computes or runs what -->
| Question | Formula | Orchard (**calc**) |
|---|---|---|
| Extra payments without a key | N × a / (1 - L), L = share of tries without an answer, a = share that paid without an answer. If all losses come after the payment, a = L | 2,000,000 × 0.0005 / 0.999 = 1,001 a day |
| Two equal random keys | n² / (2 × 2¹²²) | 5.0 × 10⁻¹⁸ in 10 years |
| Storage of the records | payments a day × days × bytes per record | 2 M × 7 × 430.7 B = 6.03 GB at least, with 549.3 B in use 7.69 GB |
| Open transactions, if the claim isn't committed first | rate × duration of the call | 23.1/s × 0.8 s = 19 |
| Requests at the last layer, without a record in between | tries to the power of layers | 3² = 9 at the payment service, then 3 calls |
| Lease | time limit of a worker + margin | 10 + 5 = 15 s |

| File | Shows |
|---|---|
| [`build/server.py`](build/server.py), [`play.py`](build/play.py), [`exercises.py`](build/exercises.py) | the server in four versions, the shop, the answers. Python only |
| [`schema.sql`](schema.sql) | both tables and their indexes for PostgreSQL |
| [`race.sh`](race.sh), [`killed_client.sh`](killed_client.sh) | seven races for one key, and how long a dead client keeps it |
| [`inside.sh`](inside.sh) | the index entry and the row before and after the commit, dead rows, the key at midnight, two tabs |
| [`crash_lab.py`](crash_lab.py) | a server killed at five points, with two kinds of bank |
| [`arithmetic.py`](arithmetic.py) | all numbers marked calc, and the curves of figure 5 |
| [`size.sql`](size.sql) | bytes per record, loaded once and after 21 days of use. Takes a minute |

The programs outside of `build/` need PostgreSQL 17 in a throwaway folder:

```bash
initdb -D /tmp/pg-lab && pg_ctl -D /tmp/pg-lab -o "-c listen_addresses='' -k /tmp/pg-lab" start
bash race.sh /tmp/pg-lab && bash inside.sh /tmp/pg-lab && python3 crash_lab.py /tmp/pg-lab
psql -X -q -h /tmp/pg-lab -f size.sql postgres
pg_ctl -D /tmp/pg-lab stop
```

<a id="rf-42"></a>
## `RF-42` Glossary
<!-- Reference |  | Terms with an everyday image -->
| Term | Meaning | Everyday image |
|---|---|---|
| Idempotent | doing it again changes nothing more | pressing the button of a lift that's already coming |
| Idempotency key | the name of one intention, the same in all its attempts | a cloakroom ticket |
| Fingerprint | a hash of the request, stored with the key | the description of the coat on the ticket |
| Claim | the committed record that says "I'm working on this" | a towel on a chair |
| Lease | a claim that ends by itself | a parking ticket |
| Fencing token | a growing number that the store checks at each write | a new door code for each guest |
| Takeover | a later attempt continues the work of a dead one | a relief driver with the same delivery note |
| Replay | sending the stored answer again | a copy of the receipt |
| Recovery point | the last step known to be finished | a bookmark |
| Business key | a name that comes from the matter itself | the invoice number on a bank transfer |

<a id="rf-43"></a>
## `RF-43` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9110, *HTTP Semantics*, section 9.2.2 Idempotent Methods, 2022 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r2"></a>2 | RFC 9562, *Universally Unique IDentifiers*, UUID version 4 layout, 2024 [link](https://www.rfc-editor.org/rfc/rfc9562.txt) | `read` |
| <a id="r3"></a>3 | Stripe, "Advanced error handling" [link](https://docs.stripe.com/error-low-level?locale=en-US) | `read` |
| <a id="r4"></a>4 | Stripe, API Reference, "Idempotent requests" [link](https://docs.stripe.com/api/idempotent_requests) | `read` |
| <a id="r5"></a>5 | Malcolm Featonby, "Making retries safe with idempotent APIs", Amazon Builders' Library [link](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) | `read` |
| <a id="r6"></a>6 | Jena, Dalal, Tishkin, *The Idempotency-Key HTTP Header Field*, draft-ietf-httpapi-idempotency-key-header-09, 21 November 2026, work in progress [link](https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-09.txt) | `read` |
| <a id="r7"></a>7 | Jon Chew, "Avoiding double payments in a distributed payments system", Airbnb Tech Blog [link](https://medium.com/airbnb-engineering/avoiding-double-payments-in-a-distributed-payments-system-2981f6b070bb) | `read` |
| <a id="r8"></a>8 | Adyen Docs, "API idempotency" [link](https://docs.adyen.com/development-resources/api-idempotency/) | `read` |
| <a id="r9"></a>9 | RFC 8785, *JSON Canonicalization Scheme (JCS)*, 2020 [link](https://www.rfc-editor.org/rfc/rfc8785.txt) | `read` |
| <a id="r10"></a>10 | Square Developer, "Idempotency" [link](https://developer.squareup.com/docs/build-basics/common-api-patterns/idempotency) | `read` |
| <a id="r11"></a>11 | PostgreSQL 17 manual, 62.5 Index Uniqueness Checks [link](https://www.postgresql.org/docs/17/index-unique-checks.html) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17 manual, 13.2 Transaction Isolation [link](https://www.postgresql.org/docs/17/transaction-iso.html) | `read` |
| <a id="r13"></a>13 | PostgreSQL 17 manual, INSERT [link](https://www.postgresql.org/docs/17/sql-insert.html) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17 manual, 19.3 Connections and Authentication, `client_connection_check_interval` [link](https://www.postgresql.org/docs/17/runtime-config-connection.html) | `read` |
| <a id="r15"></a>15 | PostgreSQL 17 manual, 19.11 Client Connection Defaults, `idle_in_transaction_session_timeout` [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
| <a id="r16"></a>16 | stripe-python, `_http_client.py`, `_should_retry` [link](https://raw.githubusercontent.com/stripe/stripe-python/ddc3841092e59b1d056a165633cdbd35e3fc32c9/stripe/_http_client.py) | `read` |
| <a id="r17"></a>17 | Brandur Leach, "Implementing Stripe-like Idempotency Keys in Postgres", 2017 [link](https://brandur.org/idempotency-keys) | `read` |
| <a id="r18"></a>18 | PostgreSQL 17 manual, 5.12 Table Partitioning, Limitations [link](https://www.postgresql.org/docs/17/ddl-partitioning.html) | `read` |
| <a id="r19"></a>19 | Martin Kleppmann, "How to do distributed locking", 2016 [link](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html) | `read` |
| <a id="r20"></a>20 | AWS, service model of Amazon SQS in botocore, `MessageDeduplicationId` [link](https://raw.githubusercontent.com/boto/botocore/a0995f49faf705badf04554cf0f9b4668ab33140/botocore/data/sqs/2012-11-05/service-2.json) | `read` |
| <a id="r21"></a>21 | AWS, service model of DynamoDB in botocore, `ClientRequestToken` [link](https://raw.githubusercontent.com/boto/botocore/a0995f49faf705badf04554cf0f9b4668ab33140/botocore/data/dynamodb/2012-08-10/service-2.json) | `read` |
| <a id="r22"></a>22 | CBS News and AFP, "Bank seeks to recover $175 million it paid out on Christmas by mistake", 30 December 2021 [link](https://www.cbsnews.com/news/santander-bank-seeks-to-recover-175-million-christmas-mistake) | `read` |
| <a id="r23"></a>23 | Redis documentation, latest version, "Redis persistence", opened 22 December 2026 [link](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/) | `read` |
| <a id="r24"></a>24 | PayPal Developer, "Idempotency", updated 11 August 2026 [link](https://developer.paypal.com/api/rest/reference/idempotency/) | `read` |
| <a id="r25"></a>25 | PayPal Developer, "Making PayPal REST API requests", 45 days [link](https://developer.paypal.com/api/make-api-requests.md) | `read` |
| <a id="r26"></a>26 | AWS, "Ensuring idempotency in Amazon EC2 API requests" [link](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html) | `read` |
| <a id="r27"></a>27 | PayPal, OpenAPI file of the Orders API v2, `PayPal-Request-Id` [link](https://raw.githubusercontent.com/paypal/paypal-rest-api-specifications/1d6f9b9ef2c04cac3e06762addbcb02c5cf93a01/openapi/checkout_orders_v2.json) | `read` |
| <a id="r28"></a>28 | IETF Datatracker, status of draft-ietf-httpapi-idempotency-key-header, opened 22 December 2026 [link](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) | `read` |
| <a id="r29"></a>29 | PostgreSQL 19 manual, INSERT, `ON CONFLICT DO SELECT` and `old` in `RETURNING` [link](https://www.postgresql.org/docs/19/sql-insert.html) | `read` |
| <a id="r30"></a>30 | PostgreSQL 19 manual, 13.2 Transaction Isolation [link](https://www.postgresql.org/docs/19/transaction-iso.html) | `read` |
| <a id="r31"></a>31 | PostgreSQL 19 manual, 19.3 Connections and Authentication [link](https://www.postgresql.org/docs/19/runtime-config-connection.html) | `read` |
| <a id="r32"></a>32 | nginx, CHANGES, 1.9.13 of 29 March 2016 [link](https://nginx.org/en/CHANGES) | `read` |
| <a id="r33"></a>33 | nginx 1.9.13, `ngx_http_upstream.c`, `ngx_http_upstream_next` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.9.13/src/http/ngx_http_upstream.c) | `read` |
| <a id="r34"></a>34 | nginx 1.9.12, the same function before the change [link](https://raw.githubusercontent.com/nginx/nginx/release-1.9.12/src/http/ngx_http_upstream.c) | `read` |
| <a id="r35"></a>35 | nginx, ticket 488, "proxy_next_upstream_action to distinguish different network actions" [link](https://trac.nginx.org/nginx/ticket/488) | `read` |
| <a id="r36"></a>36 | nginx, module `ngx_http_proxy_module`, defaults of `proxy_next_upstream` and `proxy_read_timeout`, opened 22 December 2026 [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r37"></a>37 | Amir Abu Shareb, "Delivering billions of messages exactly once", Segment, 29 June 2017 [link](https://segment.com/blog/exactly-once-delivery/) | `read` |
| <a id="r38"></a>38 | PostgreSQL 17.2, `nbtinsert.c`, `_bt_doinsert` and `_bt_check_unique` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_2/src/backend/access/nbtree/nbtinsert.c) | `read` |
| <a id="r39"></a>39 | PostgreSQL 17.2, `execIndexing.c`, comment "Speculative insertion" [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_2/src/backend/executor/execIndexing.c) | `read` |
| <a id="r40"></a>40 | Redis documentation, latest version, `SET`, opened 22 December 2026 [link](https://redis.io/docs/latest/commands/set/) | `read` |
| <a id="r41"></a>41 | MySQL 9.7 manual, 17.7.3 Locks Set by Different SQL Statements in InnoDB [link](https://dev.mysql.com/doc/refman/9.7/en/innodb-locks-set.html) | `read` |
| <a id="r42"></a>42 | Open Banking Limited, Read-Write API Profile v4.0, Idempotency [link](https://openbankinguk.github.io/read-write-api-site3/v4.0/profiles/read-write-data-api-profile.html) | `read` |
| <a id="r43"></a>43 | Go 1.27.0, `net/http/transport.go`, `shouldRetryRequest` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/transport.go) | `read` |
| <a id="r44"></a>44 | Go 1.27.0, `net/http/request.go`, `isReplayable` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/request.go) | `read` |
| <a id="r45"></a>45 | Chromium 159.0.8154.113, `net/http/http_network_transaction.cc`, `ShouldResendRequest` [link](https://raw.githubusercontent.com/chromium/chromium/d5259508ce2741a8a95a777bc5322901f84ffbf2/net/http/http_network_transaction.cc) | `read` |
| <a id="r46"></a>46 | nginx, module `ngx_http_upstream_module`, `$upstream_addr` and `$upstream_status`, opened 22 December 2026 [link](https://nginx.org/en/docs/http/ngx_http_upstream_module.html) | `read` |
