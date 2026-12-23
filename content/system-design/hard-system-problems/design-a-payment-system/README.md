<!-- AD-07.108 | deep | L -->
# Design a Payment System (Stripe)
`AD-07.108` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems · about 72 minutes

A payment system moves money between a buyer and a shop by asking banks. It's needed wherever somebody presses "Pay". Taking a yes is easy. The hard part is the moment in which no answer comes and the money may have moved, or may not. After this page you can design such a system, say what each part writes down and when, and build a small one that loses no money when the bank goes silent.

**Needs**: [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md), [Double-Entry Ledgers](../../../apis-backend/correctness-patterns/double-entry-ledgers/README.md), [Authorization, Capture & Settlement](../../../internet-platforms/card-payments/authorization-capture-settlement/README.md). **Leads to**: [Payment State Machines](../../../internet-platforms/money-movement/payment-state-machines/README.md), [Reconciliation](../../../apis-backend/correctness-patterns/reconciliation/README.md), [Card Tokenization](../../../internet-platforms/card-payments/card-tokenization/README.md), [Fraud & Risk Scoring](../../../machine-learning/prediction-problems/fraud-risk-scoring/README.md), [Two Generals Problem](../../../distributed-systems/fundamental-limits/two-generals-problem/README.md).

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
    <h8>Yes, no, and silence</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Boat in the Fog</a></td><td>Why no answer from the bank is worse than a no</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Line in the Book</a></td><td>How a number and a question replace the second slip</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Yes after the Cash</a></td><td>What happens if the customer pays in another way meanwhile</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Two Lists at Night</a></td><td>Why a careful shop still compares its book with the bank</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 23 minutes</td></tr>
    <!-- Load Estimates -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Load Estimates</h3>
    <h8>What is large and what isn't</h8></td>
    <td nowrap><code>LE-05</code></td><td><a href="#le-05">Payment Volume & Error Rate</a></td><td>Why 116 payments a second are easy and 0.01 % is hard</td></tr>
    <!-- Payment Flow -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Payment Flow</h3>
    <h8>From a click to a yes</h8></td>
    <td nowrap><code>PF-06</code></td><td><a href="#pf-06">Payment States</a></td><td>Which steps are allowed, and what is written before each</td></tr>
    <tr><td nowrap><code>PF-07</code></td><td><a href="#pf-07">Payments API</a></td><td>Create, confirm, capture and refund, with real bodies</td></tr>
    <tr><td nowrap><code>PF-08</code></td><td><a href="#pf-08">Webhook Delivery to Shops</a></td><td>Why the shop hears the result twice, and what it does about it</td></tr>
    <!-- Unknown Outcomes -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Unknown Outcomes</h3>
    <h8>When the bank stays silent</h8></td>
    <td nowrap><code>UO-09</code></td><td><a href="#uo-09">Unknown Outcomes</a></td><td>What you may do after a timeout, and what you may never do</td></tr>
    <!-- Money Records -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Money Records</h3>
    <h8>Where the 42.90 are</h8></td>
    <td nowrap><code>MR-10</code></td><td><a href="#mr-10">Ledger Postings for One Payment</a></td><td>How one payment becomes entries that sum to zero</td></tr>
    <tr><td nowrap><code>MR-11</code></td><td><a href="#mr-11">Refunds, Partial Captures & Payouts</a></td><td>Which sums may never be exceeded, and when the shop gets its money</td></tr>
    <tr><td nowrap><code>MR-12</code></td><td><a href="#mr-12">Disputes & Chargebacks</a></td><td>How a yes is taken back weeks later</td></tr>
    <!-- Bank Connections -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Bank Connections</h3>
    <h8>Three banks, three languages</h8></td>
    <td nowrap><code>BC-13</code></td><td><a href="#bc-13">Acquirer Adapters & Decline Codes</a></td><td>How the core stays simple when each bank is different</td></tr>
    <tr><td nowrap><code>BC-14</code></td><td><a href="#bc-14">Reconciliation with Bank Files</a></td><td>Three lists that must agree, and what the difference means</td></tr>
    <tr><td nowrap><code>BC-15</code></td><td><a href="#bc-15">Cost per Payment</a></td><td>Who gets which part of the 0.89</td></tr>
    <tr><td nowrap><code>BC-16</code></td><td><a href="#bc-16">Card Data Isolation & Fraud Check</a></td><td>A small vault, and a decision in 80 ms</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Slip 88, millisecond by millisecond</h8></td>
    <td nowrap><code>SM-17</code></td><td><a href="#sm-17">Payment with a Lost Yes</a></td><td>What each side knows at each moment of the fog</td></tr>
    <tr><td nowrap><code>SM-18</code></td><td><a href="#sm-18">Crash Points</a></td><td>Nine places at which the program can die, and who repairs each</td></tr>
    <!-- Late Answers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Late Answers</h3>
    <h8>When an answer comes too late</h8></td>
    <td nowrap><code>LA-19</code></td><td><a href="#la-19">Inquiry Race</a></td><td>Why "never seen" is not a no</td></tr>
    <tr><td nowrap><code>LA-20</code></td><td><a href="#la-20">Late Success & Reversal</a></td><td>A yes that arrives after the buyer has paid in another way</td></tr>
    <!-- Data & Formats -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Data & Formats</h3>
    <h8>The book, byte by byte</h8></td>
    <td nowrap><code>DT-21</code></td><td><a href="#dt-21">Payment, Attempt & Entry Tables</a></td><td>Which mistakes the database itself refuses</td></tr>
    <tr><td nowrap><code>DT-22</code></td><td><a href="#dt-22">Bytes of a Reversal</a></td><td>How "don't pay 88" looks on the line to the bank</td></tr>
    <tr><td nowrap><code>DT-23</code></td><td><a href="#dt-23">Line of a Settlement File</a></td><td>What the bank says about slip 88 two days later</td></tr>
    <!-- Scale & Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Scale & Architecture</h3>
    <h8>Where the design breaks</h8></td>
    <td nowrap><code>SC-24</code></td><td><a href="#sc-24">Transaction Boundaries</a></td><td>What commits together, and where the call to the bank stands</td></tr>
    <tr><td nowrap><code>SC-25</code></td><td><a href="#sc-25">Smart Routing & Retries</a></td><td>Which bank to ask, and when a second bank makes things worse</td></tr>
    <tr><td nowrap><code>SC-26</code></td><td><a href="#sc-26">Active-Active Payments</a></td><td>Two regions, one key, and who owns it</td></tr>
    <tr><td nowrap><code>SC-27</code></td><td><a href="#sc-27">Payments at 1 B per Day</a></td><td>How to divide the data, and what to do with the largest shop</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it looks like when it breaks</h8></td>
    <td nowrap><code>RC-28</code></td><td><a href="#rc-28">First Data & Walmart, March 2004</a></td><td>How more than 800,000 card payments were charged two or three times</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">Visa Europe, 1 June 2018</a></td><td>How a switch that failed only halfway stopped 5.2 million payments</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Stripe API Degradation, July 2019</a></td><td>Two database faults, and a rollback that caused the second outage</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Airbnb's Orpheus</a></td><td>How a company turned "book, boat, book" into a library</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A payment core in five steps</h8></td>
    <td nowrap><code>BY-32</code></td><td><a href="#by-32">Pretend Bank & Second Slip</a></td><td>How many buyers does the obvious idea charge twice</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Book & Unknown State</a></td><td>One line before the call, and nobody pays twice</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Inquiry & Cancel</a></td><td>How the unknown slips get their answer</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Ledger, Message & Restart</a></td><td>State, money and message in one commit, and a program that may die anywhere</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Night Job</a></td><td>Three lists, and three mistakes that nobody knew about</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Break It & Exercises</a></td><td>Move one line, and lose money without a trace</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-38</code></td><td><a href="#rf-38">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Formulas</a></td><td>The sums of this page with the reference values</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Glossary</a></td><td>Each term with its picture from the river</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A flower shop, a river and a rowing boat. No computer needed.

<a id="id-01"></a>
## `ID-01` Boat in the Fog
<!-- The Idea | Yes, no, and silence | Why no answer from the bank is worse than a no -->
Odette sells flowers on one side of a river. The bank is on the other side. When a customer wants to pay from their account, she writes a slip: number, name, amount. Her nephew Paco rows over with it, the bank says yes or no, and 20 minutes later he's back.

![A flower shop on the left bank of a river, a bank on the right bank, and Paco in a rowing boat between them. The slip in the boat says 88, 42.90 for tulips, Mr. Lindqvist](./figures/river.svg)
*Figure 1: Odette can't see the bank. All she ever learns about the money is what comes back over the water.*

On Monday at 17:00 Mr. Lindqvist buys tulips for 42.90. Paco leaves with slip 88. Then the fog comes.

![A wide gray river. A long bridge with many arches fades into the fog, and the far bank has nearly disappeared](./figures/river-fog.jpg)
*Figure 2: The river Tweed at Berwick, with fog over the railway bridge. Whoever stands here can't tell what is happening on the other side. Photo: Colin Park, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Berwick-upon-Tweed_-_Royal_Border_Bridge_-_in_fog_-_geograph.org.uk_-_7930258.jpg). Scaled down.*

It's 17:20, and no boat. What does Odette know? Three things may have happened, and all three look the same from her window:

1. Paco never reached the bank. No money has moved.
2. Paco was there, the bank paid, and he's lost on the way **back**. The money has moved.
3. Paco sits on a sandbank with the slip in his pocket. He'll reach the bank **later**.

The obvious idea is to write a new slip and send it with the next boat. Look what it does:

![Four pictures. Paco leaves with slip 88. At 17:20 Odette asks where he is, while the bank's list already shows 88 for 42.90. At 05:30 she sends slip 89. A week later the bank's list shows 88 and 89, and Mr. Lindqvist has paid 85.80 for his tulips](./figures/fog.svg)
*Figure 3: Nobody in this story is careless. The second slip has a new number, so the bank takes it for a second purchase.*

Doing nothing is no better: Mr. Lindqvist gets his tulips, and perhaps nobody ever pays for them. So there are three answers and not two: **yes**, **no** and **I don't know**. The third one needs a plan.

<a id="id-02"></a>
## `ID-02` Line in the Book
<!-- The Idea |  | How a number and a question replace the second slip -->
Odette changes two habits. Both cost her a minute.

**The book comes before the boat.** She gives the slip its number and writes "88, 42.90, on its way" into her book. Only then may Paco row. If she fell asleep right now, whoever takes over the shop would open the book and know that something is out there.

**The next boat carries a question, not money.** "What became of slip 88? If it still comes, don't pay it."

![Four pictures with the book above them. 17:00: the line 88, on its way, is written before the boat leaves. 21:10: Odette tells Mr. Lindqvist that she doesn't know yet and that he shouldn't pay again. 05:30: the book says unknown, and she sends the question. 05:50: the book says yes](./figures/question.svg)
*Figure 4: The same fog and the same lost yes. This time the bank is asked about number 88, and Mr. Lindqvist pays once.*

The second half of the question is easy to forget. Suppose the bank says "88? Never seen". That sounds like a no, but it isn't one: Paco may still sit on his sandbank with the slip. If Odette wrote a new slip now, 88 could land an hour later, and both would be paid. So the bank writes 88 on its own list as "don't pay". After that a new slip is safe.

At noon Paco is back, soaked, and calls "88 is a yes!" Odette looks into the book. There already is a yes behind 88, so she makes him tea and changes nothing.

<a id="id-03"></a>
## `ID-03` Yes after the Cash
<!-- The Idea |  | What happens if the customer pays in another way meanwhile -->
It could have gone another way. At 21:10 the last bus leaves, and Mr. Lindqvist puts 42.90 in cash on the counter. That's sensible of him, and now there are two payments on their way for one bunch of tulips.

![Three pictures. At 21:10 Mr. Lindqvist pays cash while slip 88 is still out. At 21:11 Odette writes "take it back" behind 88. The next morning the bank says that 88 was paid and that it has put 42.90 back](./figures/cash.svg)
*Figure 5: Taking the cash is fine, as long as slip 88 is ended in the same minute.*

Odette may take the cash. But **before** he's out of the door she writes "take it back" behind number 88, and the morning boat brings that to the bank. If 88 was paid, the bank returns the money. If 88 never arrived, the bank won't pay it. Either way he has paid once.

<a id="id-04"></a>
## `ID-04` Two Lists at Night
<!-- The Idea |  | Why a careful shop still compares its book with the bank -->
Books are written by people, on both sides of the river. So every night the bank sends its list of the day, and Odette lays it next to her book.

![Odette's book and the bank's list side by side. Slips 86, 87 and 88 agree. Slip 90 stands in the book with 18.00 and on the bank's list with 81.00](./figures/lists.svg)
*Figure 6: Three lines agree. In the fourth, somebody at the bank swapped two digits, and the customer would have paid 63 too much.*

The question in the fog finds the slips that Odette knows are missing. The night list finds the mistakes that **nobody** knows about.

**The same thing in a computer.** When you press "Pay" in a web shop, a payment company does Odette's work. It writes a line into its book, which is a program that keeps tables safely (a **database**). Then it calls a bank over the internet, and waits for a yes or a no. Now and then nothing comes back: a cable is cut, a computer restarts, a message gets lost. That's the fog.

![Your phone, a payment company and a bank as three boxes. The company has sent 88 for 42.90, the bank has paid, and the yes gets lost on the way back. A second arrow from the company to the bank asks what became of 88](./figures/computer.svg)
*Figure 7: The river again. The phone shows "please wait", because the company's book says "sent" and nobody has told it more.*

| Word on this page | In the scene | In plain words |
|---|---|---|
| **Attempt** | slip 88 | one try to get the money from one bank |
| **Key** | the number on the slip | a name for something you ask for. Asking twice with the same key counts once |
| **State** | the word behind the number in the book | where the attempt stands: sent, yes, no, unknown or canceled |
| **Timeout** | the moment at which Odette stops waiting | silence that has lasted too long. It isn't an answer |
| **Status inquiry** | "What became of 88?" | a question about an attempt that moves no money |
| **Reversal** | "Don't pay it, or give it back" | the end of an attempt, whether or not it has arrived |
| **Ledger** | the pages on which the money is counted | a book in which every amount stands twice: where it comes from and where it goes |
| **Reconciliation** | the two lists at night | comparing your own records with those of the bank |

**Where the picture stops being true.** Paco carries one slip at a time, a real bank answers thousands of calls at once. Odette can wait until morning, a buyer in front of a screen waits some seconds. And her slip goes to *the* bank, while a real card payment passes two or more: the shop's bank asks the card network, and that asks the buyer's bank.

**Where you've met it.** The page that says "Please don't close this window or press the button twice". The hotel that shows up twice in your banking app, until one line vanishes some days later. The order with the note "We're checking your payment".

**In one breath.** Before a payment system asks the bank for money, it writes down the number of the request. If no answer comes, it doesn't ask for the money again, it asks what became of that number, and tells the bank not to pay it any more if it still arrives. And every night it compares its book with the bank's list, line by line.

What does this look like if 10 million slips a day cross the river?

# Level 2: How it works
Word gets around that Odette never charges anybody twice. The baker gives her his slips, then the shoe shop, then a thousand web shops. She stops selling flowers. Her company is called Skiff, after a small rowing boat, and it's an invented payment company in the style of Stripe. The flower shop is still a customer.

Twelve words for readers who haven't worked with servers:

| Word | In plain words |
|---|---|
| **Database**, **row** | a program that keeps tables safely, and one line in such a table. The book is a table, slip 88 is a row |
| **Transaction**, **commit** | several changes that are saved together or not at all, and the moment at which they're saved |
| **API** | the list of calls that a program accepts from other programs |
| **POST** | the kind of web request that asks a server to do something. **GET** only reads |
| **JSON** | a way to write named values as text: `{"amount": 4290}` |
| **Webhook** | a request in the other direction: Skiff calls the shop when something has happened |
| **Acquirer** | the shop's side of the card world: a bank or company that passes the request on. Alder, Birch and Cedar are Skiff's three |
| **Card network**, **issuer** | Visa or Mastercard, for example, and the bank that gave the buyer the card |
| **Authorization**, **capture** | the buyer's bank says yes and holds the money, and later the shop really takes it. Often both happen in one step |
| **Settlement** | the bank really pays Skiff, some days after the yes |
| **Interchange** | the part of the fee that goes to the buyer's bank |
| **Peak** | the busiest moment, for which the machines have to be large enough |

![The parts of Skiff. The buyer's browser sends the card to a vault for card numbers. The shop calls the API, which hands over to the payment core. The core uses a fraud check, a ledger and the connectors, which get the card number from the vault. Each connector talks to one bank: Alder, Birch or Cedar. A night job gets lists from the core, the ledger and the banks](./figures/parts.svg)
*Figure 8: The payment core is Odette with her book. The banks on the right may go silent. The night job gets its three lists from the core, the ledger and the files of the banks (drawn for Cedar only).*

One payment takes this way:

1. The buyer's browser sends the card number straight to the **vault** and gets a replacement for it. The shop never sees the number.
2. The flower shop sends "42.90 for order 8 412 907" to the **API**, with the replacement and a key of its own.
3. The **payment core** writes the payment into its database. From now on a crash can't make Skiff forget it.
4. The **fraud check** looks at it for 80 ms.
5. The core writes an attempt with its number into the database, in the state `sent`. Then the **connector** calls Alder.
6. Alder asks the card network, which asks the buyer's bank. The answer comes back the same way.
7. The core saves the answer, the entries in the **ledger** and a message for the shop, all in one commit.
8. Skiff answers the shop, and sends the message as a webhook as well.

## Reference processor
| Parameter | Value | Origin |
|---|---|---|
| Payments | 10,000,000 a day = 116/s on average, 1,200/s at peak | set, calc: 10,000,000 / 86,400 s |
| Average amount | 45 EUR, so 450 M EUR a day | set, calc |
| Example | 42.90 EUR for order 8 412 907, Monday, 14 December 2026, 17:00 UTC | set |
| One message between shop and Skiff | 40 ms | set |
| One commit in the database | 5 ms | set |
| Fraud check | 80 ms | set |
| Bank answers after | 0.8 s, half of it on the way there | set |
| Skiff tells the shop "processing" after | 10 s | set |
| Skiff stops waiting for the bank after | 30 s | set |
| Attempts without an answer | 1 in 1,000 = 10,000 a day, half of them after the money moved | set, calc |
| Lines that don't match at night | 0.02 % = 2,000 a day, 95 % of them explained by a rule | set, calc |
| A clerk solves | 60 cases a day | set |
| Price for the shop | EU 1.5 % + 0.25 EUR [[12]](#r12), US 2.9 % + 0.30 USD | Stripe's list price for standard cards of the European Economic Area, set |
| Network, acquirer | 0.15 % and 0.02 per payment | set |
| A message to another region and its answer | 80 ms, as on our page on Idempotency | set |
| Skiff keeps a shop's key for | 7 days, as on our page on Idempotency | set |
| Fraud check is silent | below 100 EUR the payment goes on, above it the buyer confirms | set |
| All machines together | 100,000 EUR a month | set |
| One database accepts | 2,000 payments/s | set |

**set** is a value chosen for this page, **calc** is computed here. Five values are those of our page on [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md), which means "asking twice has the same effect as asking once": the 40 ms, the bank's 0.8 s, one lost answer in 1,000, the 80 ms between regions and the 7 days. One differs: the payment service there stops waiting for the bank after 8 s, because the shop's request is waiting too. Skiff answers the shop first and can wait 30 s.

**Slip 88 has several names from here on.** The shop's name for its request is the key `8412907-pay`. Skiff calls the payment `pay_88`, and its first attempt, the real slip 88, is `8412907-1`. In the bank's old message format it's number `000088`.

A minute of the river is 40 ms here. So Paco's 20 minutes are the 0.8 s of the bank, 21:10 is about 10 s, and 05:30 the next morning is 30 s.

<a id="le-05"></a>
## `LE-05` Payment Volume & Error Rate
<!-- Load Estimates | What is large and what isn't | Why 116 payments a second are easy and 0.01 % is hard -->
Odette's fleet isn't the problem. A hundred boats a second sounds like a lot, but a single good database can note them. The problem is what goes wrong with a few of them.

10,000,000 / 86,400 = 115.7 payments a second (**calc**). Even the peak of 1,200/s is moderate: Stripe reported more than 152,000 transactions a minute "at peak volume" between Black Friday and Cyber Monday 2025 [[16]](#r16), and that's 2,533/s. It doesn't say on which of the four days.

Now the errors. If 0.01 % go wrong, 10,000,000 × 0.0001 = 1,000 people a day have paid twice, or haven't got what they paid for.

![A rising straight line: wrong payments a day against the share that goes wrong, both axes logarithmic. 0.01 percent is 1,000 a day. A dashed line marks the 60 cases that one clerk solves](./figures/errors.svg)
*Figure 9: 99.99 % right sounds excellent and means 1,000 angry people every day. Each grid line is ten times the one before. Computed by `load.py`.*

```text
$ python3 load.py errors
115.7 payments a second on average, 450 M EUR a day
share wrong   wrong a day   EUR a day   clerks at 60 cases a day
   1.0000%       100,000   4,500,000                    1,666.7
   0.1000%        10,000     450,000                      166.7
   0.0100%         1,000      45,000                       16.7
   0.0010%           100       4,500                        1.7
   0.0001%            10         450                        0.2
```

At 0.01 % Skiff needs 17 clerks who do nothing else, at 0.0001 % one for an hour or two a day. That's why the rest of this page spends its effort on states and not on speed.

- **A minute offline** costs 6,944 payments on average, worth 312,500 EUR, and 3.24 M EUR at the peak (**calc**). Not all of them come back. For the payment path, being available matters more than being fast.
- **Being wrong costs more than being offline.** A shop that hears "try again later" is annoyed. A buyer who was charged twice calls the bank.

Sources: [[16]](#r16)

<a id="pf-06"></a>
## `PF-06` Payment States
<!-- Payment Flow | From a click to a yes | Which steps are allowed, and what is written before each -->
A payment is a row with a word in it, and the word may only change in certain ways. This table of allowed steps is called a **state machine**. In Odette's book, "yes" can't become "on its way" again either.

There are two of them. An **attempt** is one slip to one bank. The **payment** is what the shop wants: 42.90 for order 8 412 907. A payment can have several attempts, but only one that's open.

```mermaid
stateDiagram-v2
    [*] --> sent: row saved, then the call
    sent --> yes: bank says yes
    sent --> no: bank says no
    sent --> unknown: 30 s of silence
    unknown --> yes: inquiry finds a yes
    unknown --> no: inquiry finds a no
    unknown --> canceled: bank promises<br/>to refuse it
    sent --> canceled: the same, after a crash<br/>or if it isn't wanted
    yes --> canceled: bank has<br/>taken it back
```
*Figure 10: The states of an attempt. There's no arrow from unknown to a new attempt: it has to become no or canceled first. "The shop doesn't want it any more" isn't a state. It's a second mark on the row, set before the bank is told.*

| Step | Saved before it | If the program dies here |
|---|---|---|
| payment created | nothing yet | the shop has no answer and repeats the request with its key |
| attempt becomes `sent` | payment and key | nobody called the bank. The row is found after the restart and settled |
| call to the bank | the attempt with its number | the number is known, so Skiff can ask about it |
| `yes`, `no` | the bank's answer | the old state is still there, Skiff asks again |
| cancel sent to the bank | the mark `unwanted` on the attempt | the mark is still there, and the cancel goes out again |
| message to the shop | state, entries and message in one commit | the message is still marked as not sent, and goes out later |

The rule behind the table: **save the intention, act, save the result**. Two states that people like to leave out matter most. `unknown` isn't `no`, and `canceled` is written only when the bank has confirmed it. The race behind it stands in [LA-19](#la-19), the buyer who pays in another way in [LA-20](#la-20).

On our page on Idempotency the record of a key has only two states, `started` and `done`. It guards the shop's request to Skiff. The five states here guard Skiff's call to the bank.

The payment sums up its attempts in words for the shop:

```mermaid
stateDiagram-v2
    direction LR
    [*] --> processing: attempt sent
    processing --> requires_card: attempt is no,<br/>or was never seen
    requires_card --> processing: another card
    processing --> requires_capture: yes,<br/>money is held
    processing --> succeeded: yes, and<br/>taken at once
    requires_capture --> succeeded: capture
    requires_capture --> canceled: hold released
    processing --> canceled: shop cancels,<br/>bank confirms
    succeeded --> canceled: reversed before<br/>the bank's file
```
*Figure 11: What the shop gets to see. Capture and release are calls to the bank too, so each of them can get lost in the fog and be asked for.*

Stripe's words are `requires_payment_method`, `requires_confirmation`, `requires_action`, `requires_capture`, `processing`, `succeeded` and `canceled` [[7]](#r7). `processing` is made for slow methods such as bank debits, which can take days. Skiff uses the same word for its own fog.

Sources: [[7]](#r7)

<a id="pf-07"></a>
## `PF-07` Payments API
<!-- Payment Flow |  | Create, confirm, capture and refund, with real bodies -->
The shop needs four calls: "I'd like 42.90", "now", "take the held money" and "give it back". The bodies below are Skiff's own, in the style of Stripe's PaymentIntents. A shop that ships at once can do the first three in one call.

```http
POST /v1/payments HTTP/1.1
Host: api.skiff.example
Authorization: Bearer sk_test_flowers
Idempotency-Key: 8412907-pay
Content-Type: application/json

{"amount": 4290, "currency": "eur", "order": "8412907",
 "card": "tok_lindqvist", "confirm": true, "capture": "automatic"}
```

- **`amount` is a whole number of cents.** Computers store 42.90 in their usual type for fractions (binary floating point) only approximately, see [Money & Precision](../../../apis-backend/correctness-patterns/money-precision/README.md).
- **`Idempotency-Key`** is the shop's name for this one request. It's saved with the order, so a second click or a restart sends the same key. If the card is refused and the buyer takes another one, that's a new request: `confirm` with the new card and a new key, `8412907-confirm-2`. Never a new key while the outcome is open.
- **The same key twice**: while the first request still runs, Skiff answers 409, "wait and repeat". With another amount it answers 422, because that's a mistake in the shop. Once Skiff has answered, the same key gets the same answer again for 7 days. So after a 202 the shop asks with GET: a repeat would tell it nothing new.
- **`Authorization: Bearer`** carries the shop's secret. Whoever bears it is taken for the shop, so it never goes into a browser.
- **`card`** is a replacement for the card number ([BC-16](#bc-16)).

On a clear day the answer says `succeeded`. In the fog, after 10 s, it's this one:

```http
HTTP/1.1 202 Accepted
Content-Type: application/json

{"id": "pay_88", "order": "8412907", "amount": 4290, "currency": "eur",
 "status": "processing", "captured": 0, "refunded": 0}
```

The status 202 means "accepted, but not finished". The shop shows: "We're checking your payment. Please don't pay again. We'll write to you." The other calls:

| Call | Body | What it does |
|---|---|---|
| `POST /v1/payments/pay_88/confirm` | `{"card": "tok_lindqvist"}` | starts an attempt, if the payment was created without `confirm` |
| `POST /v1/payments/pay_88/capture` | `{"amount": 4290}` | takes held money, for example when the flowers leave the shop |
| `POST /v1/payments/pay_88/cancel` | `{}` | ends a payment that isn't finished, also one in the fog. One that has just succeeded too, as long as the bank can still reverse it ([LA-20](#la-20)) |
| `POST /v1/refunds` | `{"payment": "pay_88", "amount": 2000}` | gives 20.00 back, after a success |
| `GET /v1/payments/pay_88` | none | asks for the state. Always safe |

Every POST carries its own key: `8412907-pay`, `8412907-refund-1`. Without one, a shop whose connection breaks can't tell a second refund of 20.00 from a repeated one.

<a id="pf-08"></a>
## `PF-08` Webhook Delivery to Shops
<!-- Payment Flow |  | Why the shop hears the result twice, and what it does about it -->
Odette's postcard to Mr. Lindqvist can get lost as well. If she sends another one to be safe, he may get two. For him that's no trouble: he sees that both say 88.

A **webhook** is Skiff's postcard. It's needed because the answer may come long after the shop's own request has ended.

```text
$ python3 wire.py message
POST /skiff HTTP/1.1
Host: flowers.example
Content-Type: application/json
Content-Length: 155
Skiff-Signature: t=1797267630,v1=dddd12d2fec61407734cdb0e6805c7008f03efd8f1ae92ee396f58aac415ebd9

{"id":"evt_1","type":"payment.succeeded","created":1797267630,"data":{"id":"pay_88","order":"8412907","amount":4290,"currency":"eur","status":"succeeded"}}
```

- **`id`** names the message. The shop saves it in the same commit in which it marks the order as paid. If `evt_1` comes again, it's already there, and the shop just answers 200.
- **`Skiff-Signature`** proves the sender. Time, body and a secret that only Skiff and the shop know are mixed into one long number (HMAC-SHA256). The shop does the same calculation and compares. Whoever doesn't know the secret can't produce the number, so nobody else can write "order 8412907 is paid".

Stripe promises neither exactly one delivery nor an order. It retries for up to three days, says that an endpoint may get the same event more than once, and that events can arrive in another order than they happened [[6]](#r6). So a good shop doesn't build on the message alone: it reads the payment with GET when it's in doubt. The webhook can also overtake the answer to the shop's own request. Then the shop hears "paid" first and "processing" second, and must not turn a paid order back into an open one. More in [Webhook Signatures & Retries](../../../apis-backend/developer-facing-apis/webhook-signatures-retries/README.md).

Sources: [[6]](#r6)

<a id="uo-09"></a>
## `UO-09` Unknown Outcomes
<!-- Unknown Outcomes | When the bank stays silent | What you may do after a timeout, and what you may never do -->
Fog over the river: 30 s without an answer. Skiff has 10,000 such attempts a day, and 5,000 of them have moved money. A new slip for each would charge 5,000 people twice, 225,000 EUR a day (**calc**).

| Move | Works if | Doesn't help if |
|---|---|---|
| **Repeat** the same call with the same number | the bank remembers numbers and gives its old answer again, as Adyen does with its `idempotency-key` [[20]](#r20) | the bank takes each call for a new one, or has forgotten the number |
| **Ask** what became of the number | the bank offers an inquiry | the answer is "never seen": the call may still be on its way |
| **Reverse** the number | the attempt isn't wanted any more, or was never seen | you wanted the money: then it starts anew, with the next number |
| New number, same or another bank | the old attempt is `no` or `canceled` | the old one is `unknown`. **Never then** |

Skiff's order: ask first. A yes or a no ends it. "Never seen" is followed by a reversal, and only after the bank has confirmed that may a second attempt start. Not every bank lets you ask. In the classic message flow of the card world there's no question: after a timeout the reversal goes out at once, and is repeated until it's answered [[13]](#r13). That gives up some good payments, and it's just as safe.

- **If the question gets no answer either**, it's asked again after 1, 2, 4, 8 minutes and so on. A question may be asked as often as you like. The same goes for a reversal, as long as it names the same attempt.
- **A bank without an inquiry** leaves two ways: the reversal, or the file of the next day.
- **An error from a server isn't a no.** Stripe tells its own customers to treat a 500 as "indeterminate" and not to use a new key until the first outcome is known [[18]](#r18).

Sources: [[13]](#r13)[[18]](#r18)[[20]](#r20)

<a id="mr-10"></a>
## `MR-10` Ledger Postings for One Payment
<!-- Money Records | Where the 42.90 are | How one payment becomes entries that sum to zero -->
"Yes" in the book says that Mr. Lindqvist has paid. It doesn't say who has the money now. On Monday evening nobody but the bank has it, and Skiff owes most of it to the flower shop.

Skiff writes each movement as entries that add up to zero:

| When | Account | Amount |
|---|---|---:|
| Monday, with the yes | Alder owes us | 42.90 |
| | we owe the flower shop | −42.01 |
| | our fee, 1.5 % + 0.25 | −0.89 |
| Wednesday, Alder pays | money in our bank account | 42.69 |
| | costs of the card world | 0.21 |
| | Alder owes us | −42.90 |
| Thursday, payout | we owe the flower shop | 42.01 |
| | money in our bank account | −42.01 |

By hand: 42.90 × 0.015 = 0.64, plus 0.25 = 0.89, and 42.90 − 0.89 = 42.01 (**calc**). After Thursday "Alder owes us" is back at 0, and Skiff has 42.69 − 42.01 = 0.68 left. If an account such as "Alder owes us" doesn't return to 0, a payment is stuck. That's the first thing that people look at in the morning.

Entries are never changed. A mistake is corrected by a new entry. The rules behind this are in [Double-Entry Ledgers](../../../apis-backend/correctness-patterns/double-entry-ledgers/README.md).

<a id="mr-11"></a>
## `MR-11` Refunds, Partial Captures & Payouts
<!-- Money Records |  | Which sums may never be exceeded, and when the shop gets its money -->
Two of the tulips were broken, and Odette's shop gives 20.00 back. A refund isn't a payment that never happened. It's a second movement in the other direction, with its own key, its own attempt and its own fog.

- **Two borders**: never take more than the buyer's bank has allowed, and never give back more than was taken (captured ≤ authorized, refunded ≤ captured). 42.90 allows 20.00 and then 22.90, not 25.00. The database checks it, not only the program ([DT-21](#dt-21)). Stripe has the same rule: several refunds, never more than the charge [[8]](#r8).
- **A refund takes time.** Stripe tells buyers to expect it after about 5 to 10 business days, and doesn't return its fee to the shop [[8]](#r8).
- **Canceling is cheaper than refunding.** Before the money is taken, the hold on the card is just released. (A hold is money that the buyer can't spend any more, but that nobody has taken yet.) That's why shops that ship later capture later.
- **Payouts**: the shop's money is "pending" until the bank has paid Skiff, then "available". If Skiff pays out on Monday what Alder brings on Wednesday, it lends 450 M EUR for each day of difference.
- **A balance can become negative**: a refund after the payout. Then the next sales pay for it, and if the shop closes, Skiff does.

Sources: [[8]](#r8)

<a id="mr-12"></a>
## `MR-12` Disputes & Chargebacks
<!-- Money Records |  | How a yes is taken back weeks later -->
Six weeks later Mr. Lindqvist finds 42.90 on his statement and doesn't remember any tulips. He doesn't ask Odette, he asks his bank. That's his right, and it moves the money before anybody has decided who is right. The complaint is called a **dispute**, and the money that goes back is a **chargeback**. The whole way is on [Chargebacks & Disputes](../../../internet-platforms/card-payments/chargebacks-disputes/README.md).

```mermaid
stateDiagram-v2
    [*] --> open: buyer complains at<br/>their bank, money goes back
    open --> lost: shop accepts,<br/>or sends nothing in time
    open --> evidence: shop sends proof
    evidence --> won: money returns
    evidence --> lost: money stays<br/>with the buyer
```
*Figure 12: A payment that says "yes" since Monday can lose its money months later. So yes is the end of the attempt, not of the story.*

The card network takes the money back from Skiff at once, plus a fee, and Skiff takes both from the shop's balance. Stripe does it the same way, and names about 120 days after the payment as the usual time in which buyers file card disputes [[21]](#r21)[[22]](#r22). In the ledger, if the network takes a fee of 10.00 EUR and Skiff charges the shop 15.00 (both **set**):

| Account | Amount |
|---|---:|
| Alder owes us: 42.90 and the network's fee are gone | −52.90 |
| we owe the flower shop 42.90 + 15.00 less | 57.90 |
| our dispute fee | −15.00 |
| costs of the card world | 10.00 |

- **It arrives as a line in the bank's file** or as a message, never as an answer to a call. Skiff can't refuse it, only record it.
- **The balance may become negative**, because the 42.01 were paid out long ago. For shops that sell now and deliver in months, such as organizers of concerts, Skiff keeps a part of the money back.
- **A double charge comes back this way too**, with a fee on top. That's one more reason to find it at night, before the buyer does.

Sources: [[21]](#r21)[[22]](#r22)

<a id="bc-13"></a>
## `BC-13` Acquirer Adapters & Decline Codes
<!-- Bank Connections | Three banks, three languages | How the core stays simple when each bank is different -->
The second bank up the river wants its slips in blue ink and says "perhaps on Friday" when it means no. Odette doesn't want that in her book. So each boat has a helmsman who translates.

A **connector** is such a translator: one program per bank, with the same five calls for the core: pay, capture, reverse, refund, ask. It knows the bank's format, its opening hours, its time limits, and whether it remembers numbers.

The most important translation is that of the no:

| Kind of no | Example from Stripe's list [[19]](#r19) | Another try? |
|---|---|---|
| final | `lost_card`, `expired_card`, `invalid_account` | no. The buyer needs another card |
| about the money | `insufficient_funds` | not now. For a subscription perhaps after payday |
| a hiccup | `issuer_not_available`, `reenter_transaction` | yes, once, also through another bank |
| no reason given | `do_not_honor`, `generic_decline` | the buyer asks their bank |

A bank that sends a code nobody has seen before gets the state `unknown` and a person who looks at it, never a silent `no`. And card networks charge for hopeless retries, see [Authorization, Capture & Settlement](../../../internet-platforms/card-payments/authorization-capture-settlement/README.md).

Sources: [[19]](#r19)

<a id="bc-14"></a>
## `BC-14` Reconciliation with Bank Files
<!-- Bank Connections |  | Three lists that must agree, and what the difference means -->
Every night Alder sends a file with all payments that it has really settled. Skiff lays three lists side by side: the attempts, the ledger and the file. In the scene there were two, because Odette's book was both.

| Attempts | Ledger | File | What it means | Who repairs it |
|---|---|---|---|---|
| yes | 42.90 | 42.90 | all is well | nobody |
| yes | 42.90 | missing | too late for today's file, or the bank forgot it | wait a day, then ask Alder |
| unknown | nothing | 42.90 | the answer never came | the job itself: becomes yes, entries are written. If it's marked `unwanted`: a refund |
| canceled | nothing | 42.90 | the reversal didn't work | the job sends a refund |
| yes | 42.90 | 24.90 | somebody mistyped, or another currency | a person |
| missing | missing | 42.90 | the row was never saved | a person, at once. This is the alarm that should never ring |

With 0.02 % of 10,000,000 there are 2,000 differences a night. Rules explain 95 %, and 100 are left, less than two clerks' work (**calc**). Without the rules it would be 33 clerks.

Stripe describes the same idea at a larger size: 99.99 % of its dollar volume is fully ingested and verified within four days [[15]](#r15). The remaining 0.01 % of 450 M EUR would be 45,000 EUR a day at Skiff.

Sources: [[15]](#r15)

<a id="bc-15"></a>
## `BC-15` Cost per Payment
<!-- Bank Connections |  | Who gets which part of the 0.89 -->
Rowing is nearly free. What costs money is the permission of the banks.

![Three stacked columns for a payment of 42.90. EU credit card: 0.13 for the card's bank, 0.06 network, 0.02 acquirer, 0.68 left. US debit card of a large bank: 0.23, 0.06, 0.02, 1.23 left. US debit card of a small bank: 0.86, 0.06, 0.02, 0.60 left](./figures/cost.svg)
*Figure 13: The largest cost is set by a law or by the card network, not by an engineer. The machines are too thin to be seen. Computed by `load.py`, amounts in EUR on the left and in USD in the other two.*

```text
$ python3 load.py cost
card                  shop pays  card's bank  network  acquirer  machines  left
EU credit                 0.893        0.129    0.064     0.020    0.0003  0.68
US debit, large bank      1.544        0.231    0.064     0.020    0.0003  1.23
US debit, small bank      1.544        0.858    0.064     0.020    0.0003  0.60
```

- **The card's bank** gets the *interchange*. In the EU it's at most 0.2 % for consumer debit and 0.3 % for consumer credit cards [[10]](#r10): 42.90 × 0.003 = 0.129. In the US there are two groups of debit cards: those whose fee is limited by law, and exempt ones, mostly from small banks. Visa's table from 24 October 2026 has 0.05 % + 0.21 USD for the first and 1.65 % + 0.15 for the second in its basic e-commerce class [[11]](#r11).
- **The machines** cost 100,000 / 304 M payments = 0.0003 EUR, three hundredths of a cent (**calc**). Halving them would save 1,645 EUR a day, as much as 37 payments of 45 EUR.
- **What's left** isn't profit, and it isn't anybody's real margin: the shares of the network and the acquirer are **set**. It pays for fraud, for buyers who demand their money back, for clerks and for engineers.

The fixed 0.25 hurts small amounts. A coffee for 2.00 costs the shop 0.03 + 0.25 = 0.28, or 14 % (**calc**).

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="bc-16"></a>
## `BC-16` Card Data Isolation & Fraud Check
<!-- Bank Connections |  | A small vault, and a decision in 80 ms -->
Odette never writes an account number into her book. If somebody steals the book, they learn who likes tulips, and nothing more.

- **The vault** is a small system that keeps card numbers and hands out replacements such as `tok_lindqvist`. Only the vault and the connectors ever see the real number. The security rules of the card industry (PCI DSS) apply to every system that touches one, with yearly checks, so the fewer, the better. How it works: [Card Tokenization](../../../internet-platforms/card-payments/card-tokenization/README.md).
- **The buyer's browser sends the card straight to the vault**, so the shop never has it either.
- **The fraud check** gets 80 ms and says yes, no, or "let the buyer confirm it in their banking app". Both mistakes cost money: a missed fraud is refunded, a false alarm loses a sale. See [Fraud & Risk Scoring](../../../machine-learning/prediction-problems/fraud-risk-scoring/README.md).
- **If the fraud check itself is silent**, Skiff has to decide beforehand. Skiff's rule: below 100 EUR the payment goes on, above it the buyer has to confirm. No money has moved yet, so this silence is harmless compared to that of a bank.

So the normal way takes 40 + 5 + 80 + 5 + 800 + 5 + 40 = 975 ms (**calc**). 800 of them belong to the bank.

What exactly happens in the other case, millisecond by millisecond, and what if Skiff's own program dies in the middle of it?

# Level 3: Under the hood
The same Monday evening, with a clock that counts milliseconds, and with a program that may die at any line.

<a id="sm-17"></a>
## `SM-17` Payment with a Lost Yes
<!-- Slow Motion | Slip 88, millisecond by millisecond | What each side knows at each moment of the fog -->
At 530 ms the money has moved, and Skiff doesn't know it for another 30.4 seconds. This is Figure 4 again, with programs in place of people.

![Slow motion in twelve steps with the shop, Skiff's book and ledger, and bank Alder. The attempt goes from sent to unknown to yes, while the bank has had its yes since 530 ms. The shop shows please wait from 10,040 ms and paid from 30,980 ms](./figures/slow.svg)
*Figure 14: Watch the gap between the two right-hand boxes. From 530 to 30,940 ms the bank's list and Skiff's book say different things, and the word "unknown" admits it. Times from `flow.py`.*

```text
$ python3 flow.py
      0  shop   sends POST with key 8412907-pay
     40  Skiff  the request is here
     45  Skiff  payment and key are saved
    130  Skiff  attempt 8412907-1 saved as sent, call to Alder
    530  Alder  books 42.90, says yes, the yes gets lost
    930  Skiff  an answer usually comes now
 10,040  Skiff  tells the shop: processing
 30,130  Skiff  30 s of silence, attempt is saved as unknown
 30,135  Skiff  asks Alder: what became of 8412907-1?
 30,535  Alder  finds it: yes
 30,935  Skiff  yes is here
 30,940  Skiff  yes, 3 entries and message 1 in one commit
 30,980  shop   message 1, order is paid; its thanks get lost
 35,980  shop   message 1 again, known, nothing happens
 45,730  Skiff  Alder's first yes arrives, the book says yes already
```

| In the program | On the river |
|---|---|
| 130 ms: attempt saved, call leaves | 17:00, "88, on its way", Paco rows off |
| 930 ms: the usual time for an answer | 17:20, and no boat |
| 10,040 ms: `processing` to the shop | 21:10, "I don't know yet. Please don't pay again" |
| 30,135 ms: inquiry | 05:30, "What became of 88?" |
| 30,935 ms: yes | 05:50, the boat is back |
| 35,980 ms: message 1 comes again | a second postcard to Mr. Lindqvist |
| 45,730 ms: Alder's first yes arrives | noon, Paco calls "88 is a yes!" |

The last line is the late original. It can come because many bank connections stay open for all payments. By then it's only news.

Three limits are at work here, and their order matters: the usual answer (0.8 s) < the shop's patience (10 s) < Skiff's patience with the bank (30 s).

- **Why wait 30 s if 99.9 % answer in about one?** Because the inquiry has to come after the bank's own time limits. Whoever asks after 2 s often hears "never seen" or "in progress", and has learned nothing. Visa described limits of generally 10 to 15 s in its own system [[2]](#r2).
- **Why not let the shop wait 30 s too?** Because the buyer would close the page. An honest `processing` keeps them from paying again.
- **The shop's own limit has to be longer than Skiff's 10 s.** If it gave up after 5 s, there would be a second fog between shop and Skiff. The key `8412907-pay` covers that one.

Sources: [[2]](#r2)

<a id="sm-18"></a>
## `SM-18` Crash Points
<!-- Slow Motion |  | Nine places at which the program can die, and who repairs each -->
Odette may fall asleep at any moment. The shop has been designed well if whoever opens the book next knows what to do. So we let the program die at each of nine places and start it again.

```text
$ python3 crash.py
  dies                            book     bank        then      entries  told
1 before the line is in the book  no line  never seen  no line         0     0
2 line written, call not made     sent     never seen  canceled        0     1
3 after 30 s of silence           unknown  yes         yes             3     1
4 answer here, not written down   sent     yes         yes             3     1
5 all saved, shop not told        yes      yes         yes             3     1
6 shop told, not noted            yes      yes         yes             3     2
7 after the question              unknown  yes         yes             3     1
8 after the cancel                unknown  canceled    canceled        0     1
9 "take it back" noted, not sent  unknown  yes         canceled        0     1
```

`book` and `bank` are what the two sides say right after the crash. `then` is the state after `recover()` has run, and `told` counts the messages that reached the shop. The program checks in each row that a payment with a yes has exactly three entries, and that the bank has charged once or not at all.

| Place | What the buyer sees | Who repairs it |
|---:|---|---|
| 1 | an error, after the shop's time limit | the shop repeats its request with the same key |
| 2 | "We're checking", then "please try again" | `recover()` finds `sent`, hears "never seen" and cancels |
| 3, 7 | "We're checking", then "paid" | `recover()` asks (again) |
| 4 | the same | `recover()`: a yes that was only in memory is asked for once more |
| 5 | "paid", some seconds late | the message is still marked as not sent |
| 6 | "paid" | the shop gets the message twice and knows its number |
| 8 | "please try again" | `recover()` asks, hears "canceled" and saves it |
| 9 | the cash is accepted | `recover()` finds the mark `unwanted` and sends the cancel, without asking first |

- **Place 2 and place 3 look alike in the book.** Skiff can't know whether the call had left. That's why both are asked and neither is simply sent again.
- **`recover()` must not touch attempts that are still being worked on.** The toy has one worker. A real system leaves young attempts alone, unless the buyer doesn't want them any more. In PostgreSQL:

```sql
WHERE (unwanted AND state IN ('sent', 'unknown', 'yes'))
   OR state = 'unknown'
   OR (state = 'sent' AND sent_at < now() - interval '35 seconds')
```

  That's 30 s of patience plus a margin. Without the last condition the repair job would cancel healthy payments.
- **Place 9 needs its own mark.** If only the word "unknown" stood in the book, `recover()` would ask, hear yes, and book a sale that nobody wants any more. The buyer would have paid twice.
- **Place 6 can't be closed.** Between two computers a message can be lost or doubled, but never proven to be delivered once, see [Two Generals Problem](../../../distributed-systems/fundamental-limits/two-generals-problem/README.md). So the receiver counts.

<a id="la-19"></a>
## `LA-19` Inquiry Race
<!-- Late Answers | When an answer comes too late | Why "never seen" is not a no -->
Paco on the sandbank is a real case in networks. A request can wait in a queue at the acquirer while the inquiry, sent 30 s later, takes another way and overtakes it.

![Two vertical lines for Skiff and Alder. Slip 88 leaves at 0 s and gets stuck. The question at 30.0 s gets "never seen" back at 30.8 s. The cancel is noted by 31.6 s. At 45 s slip 88 lands and is refused](./figures/race.svg)
*Figure 15: At 30.8 s "never seen" is true, and at 45 s it would be false. The cancel turns a snapshot into a promise.*

So Skiff doesn't ask only "have you seen it?". It makes sure that the answer can't change any more. The bank has to remember a cancel for a number it has never seen. Such a note for something that doesn't exist is called a **tombstone**.

How much does it matter? [`step3.py`](build/step3.py) sends 10,000 payments to a bank that is silent ten times as often as in the reference table, 1 in 100 instead of 1 in 1,000. The word `trusting` makes it take "never seen" for a no:

```text
$ python3 step3.py trusting
answers to the question: {'yes': 37, 'no': 58, 'canceled': 0}
paid twice: 10, still unknown: 0
```
```text
$ python3 step3.py
answers to the question: {'yes': 37, 'no': 3, 'canceled': 55}
paid twice: 0, still unknown: 0
```

The trusting version charges 10 people twice, although it asks each time. The careful one charges nobody twice.

**What if the bank has no tombstones?** Some answer a reversal for an unknown number with an error. Then only time helps: repeat inquiry and reversal until the bank's own limit for old requests has passed, or wait for the file. Ask for this limit before you sign the contract. Whether a late original is refused is a question for the bank's specification and for a test, not for hope.

<a id="la-20"></a>
## `LA-20` Late Success & Reversal
<!-- Late Answers |  | A yes that arrives after the buyer has paid in another way -->
Mr. Lindqvist has put the cash on the counter. In the web shop he sees `processing` after 10 s, and two seconds later he has paid with another method. Now the first payment isn't wanted any more, and it may already have worked.

```text
$ python3 flow.py cash
      0  shop   sends POST with key 8412907-pay
     40  Skiff  the request is here
     45  Skiff  payment and key are saved
    130  Skiff  attempt 8412907-1 saved as sent, call to Alder
    530  Alder  books 42.90, says yes, the yes gets lost
    930  Skiff  an answer usually comes now
 10,040  Skiff  tells the shop: processing
 12,080  shop   Mr. Lindqvist has paid another way, the shop asks Skiff to cancel
 12,125  Skiff  8412907-1 saved as unwanted, 0400 to Alder: undo it
 12,525  Alder  finds the yes and takes it back
 12,925  Skiff  0410: reversed
 12,930  Skiff  canceled and message 1 in one commit
 12,970  shop   message 1: canceled
```

- **The shop has to say so.** Skiff can't see that the order has been paid elsewhere. Before the shop accepts another way, it cancels `8412907-pay`, and it may do that although the state is `processing`.
- **The wish is saved first, the result later.** At 12,125 ms the attempt gets the mark `unwanted`. That's Odette's "take it back" at 21:11. If the program dies now, `recover()` finds the mark and sends the reversal again. `canceled` is saved at 12,930 ms, after the bank has confirmed.
- **If the yes had already been saved**, the same reversal turns it into `canceled`, and the three entries get three mirrored ones, all in one commit.
- **A late yes for a canceled attempt is normal**: the bank sent it before the reversal arrived. It changes nothing in the book. If it comes while the reversal is still out, `finish()` books it but doesn't tell the shop, and `recover()` takes it back.
- **Only the file shows a broken promise**: "canceled" here, 42.90 there. Then Skiff refunds it and calls the bank.
- **Reversal or refund?** As long as the bank hasn't put the payment into its nightly file, a reversal makes it vanish. Afterwards it's a refund, a second movement that the buyer sees some days later. The connector knows the hour and picks the right one.
- **The shop forgot to cancel.** Then `payment.succeeded` comes for an order that's already paid. The shop has to notice that and refund it. A shop that only checks "is it paid? yes, fine" keeps the money twice.

<a id="dt-21"></a>
## `DT-21` Payment, Attempt & Entry Tables
<!-- Data & Formats | The book, byte by byte | Which mistakes the database itself refuses -->
Odette's rule was "no new slip while 88 is unknown". A rule that only stands in a program is broken by the next program. So it goes into the table.

```sql
CREATE TABLE payment (
  id TEXT PRIMARY KEY, shop TEXT NOT NULL, idem_key TEXT NOT NULL,
  amount INTEGER NOT NULL CHECK (amount > 0), currency TEXT NOT NULL,
  captured INTEGER NOT NULL DEFAULT 0 CHECK (captured BETWEEN 0 AND amount),
  refunded INTEGER NOT NULL DEFAULT 0 CHECK (refunded BETWEEN 0 AND captured),
  UNIQUE (shop, idem_key));
CREATE TABLE attempt (
  number TEXT PRIMARY KEY, payment_id TEXT NOT NULL REFERENCES payment (id), bank TEXT NOT NULL,
  state TEXT NOT NULL CHECK (state IN ('sent', 'unknown', 'yes', 'no', 'canceled')), sent_at TEXT NOT NULL,
  unwanted INTEGER NOT NULL DEFAULT 0);
CREATE UNIQUE INDEX one_open_attempt ON attempt (payment_id) WHERE state IN ('sent', 'unknown', 'yes');
CREATE TABLE refund (
  number TEXT PRIMARY KEY, payment_id TEXT NOT NULL REFERENCES payment (id), amount INTEGER NOT NULL CHECK (amount > 0),
  state TEXT NOT NULL CHECK (state IN ('sent', 'unknown', 'yes', 'no')));
CREATE TABLE entry (
  payment_id TEXT NOT NULL REFERENCES payment (id), kind TEXT NOT NULL, account TEXT NOT NULL, cents INTEGER NOT NULL,
  UNIQUE (payment_id, kind, account));
```

`one_open_attempt` is the most valuable line of this page. It's a **partial** unique index: it only counts rows whose state is `sent`, `unknown` or `yes`. So a payment can have many failed attempts, and only one that may have moved money. We try five commands. The database should refuse four of them and allow one:

```text
$ python3 tables.py
the same key again                 UNIQUE constraint failed: payment.shop, payment.idem_key
Birch while Alder is unknown       UNIQUE constraint failed: attempt.payment_id
refund before the money is there   CHECK constraint failed: refunded BETWEEN 0 AND captured
Birch after Alder is canceled      allowed
refund 25.00 after 20.00 of 42.90  CHECK constraint failed: refunded BETWEEN 0 AND captured
```

The second line is the wrong boat of Figure 3: `UNIQUE` means that no two rows may have the same value there. `CHECK` is a condition that each row must fulfill. After Alder has confirmed the cancel, the same command is allowed. The program uses SQLite, so that it runs everywhere. PostgreSQL has partial indexes and `CHECK` too, and there the state change locks its row, so that two workers can't both make it.

- **Two numbers on the payment row**, `captured` and `refunded`, guard the borders. `refunded` goes up in the same commit as the new row in `refund`, **before** the call to the bank. A clear no lowers it again, an unknown refund keeps its place. If it went up only after the bank's yes, the `CHECK` would fire when the money is gone. Summing up the refunds first and then inserting one more would let two refunds of 25.00 pass at the same time.
- **The entries have a unique line** per payment, kind and account. A second refund needs its own kind, such as `refund-2`.
- **`unwanted`** is the mark from [LA-20](#la-20). It stands next to the state, because the wish and the bank's answer are two different things.
- **What's missing here on purpose**: that the entries sum to zero. How a database checks that is in [Double-Entry Ledgers](../../../apis-backend/correctness-patterns/double-entry-ledgers/README.md).

<a id="dt-22"></a>
## `DT-22` Bytes of a Reversal
<!-- Data & Formats |  | How "don't pay 88" looks on the line to the bank -->
Before there were lines to the bank, a payment really was a slip. The seller laid the card into this machine, pulled the handle over it, and the raised card number was pressed through to the paper.

![A small plastic machine with an orange handle. Below the handle lies a form with several layers, and a number is printed at its edge](./figures/card-imprinter.jpg)
*Figure 16: Look at the edge of the paper. A number was printed on the form before anybody used it: a key, given before the act. Photo: My another account, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Credit_card_imprinter.JPG). Scaled down.*

Today many banks still speak ISO 8583, a format from 1987. A message is a type, a bitmap that says which fields follow, and the fields one after the other. The neighbor page takes the question `0100` apart, "may I have 42.90?". Here is its undoing, `0400`, as Skiff sends it at 30.8 s in Figure 15:

```text
$ python3 wire.py reversal
type    0400
bitmap  F220000108408000 0000004000000000
2       16 4111111111111111                            card
3          000000                                      purchase
4          000000004290                                42.90, in cents
7          1214170031                                  14 December, 17:00:31 UTC
11         000088                                      running number of the call
32      05 12345                                       who asks: Skiff's number at Alder
37         008412907001                                order 8412907, attempt 1
42         SKIFF-FLOWERS01                             the shop
49         978                                         EUR
90         010000008812141700000000001234500000000000  which call to undo
167 characters in all:
0400F2200001084080000000004000000000164111111111111111000000000000004290121417
00310000880512345008412907001SKIFF-FLOWERS01978010000008812141700000000001234500000000000
```

- **`0400`**: 04 is the class of reversals, the last two digits say that it's a request. The bank answers with `0410` [[13]](#r13).
- **Two bitmaps**: the very first bit says that a second one follows, for the fields 65 to 128. In it one bit is set, `0000004000000000`, and that's field 90. By hand: 90 − 64 = 26, the 26th bit from the left is the second bit of the seventh hex digit, so 4.
- **Field 90** has 42 digits and is the slip number of this world:

![Field 90 as a row of 42 characters: type 0100, number 000088, date and time 1214170000, acquirer 00000012345, forwarder eleven zeros](./figures/field90.svg)
*Figure 17: The bank finds the original by all of these together. The number 000088 alone wouldn't do.*

**Why not?** Field 11 has six digits. At the peak each of the three banks gets 400 calls/s, so the numbers start again after 1,000,000 / 400 = 2,500 s, or 42 minutes (**calc**). A reversal that's repeated an hour later with nothing but `000088` could hit another buyer's payment. So number, time and acquirer belong together. The field formats are those of the free program jPOS [[14]](#r14). The message is made by our program and shortened to what this page needs: real networks want more fields, among them a reason.

Sources: [[13]](#r13)[[14]](#r14)

<a id="dt-23"></a>
## `DT-23` Line of a Settlement File
<!-- Data & Formats |  | What the bank says about slip 88 two days later -->
The bank's list is a text file with one line per payment. This one has the columns of Adyen's settlement details report [[9]](#r9), with the names shortened and Skiff's values:

```text
$ python3 wire.py file
Skiff,Flowers,ALD7700000000088,8412907-1,visa,2026-12-14 17:00:00,UTC,Settled,ALD7700000000088,EUR,,42.90,1,EUR,,42.69,,0.02,0.06,0.13
  Merchant Reference 8412907-1
  Type               Settled
  Gross Credit       42.90
  Markup             0.02
  Scheme Fees        0.06
  Interchange        0.13
  Net Credit         42.69
```

- **Merchant Reference** is the number that Skiff has sent along. It's the bridge between the two lists. If a bank cuts it off after 12 characters, the night job is blind, so test it with the longest number.
- **Net Credit** = 42.90 − 0.02 − 0.06 − 0.13 = 42.69, the amount that the ledger booked on Wednesday. If the parts don't match the contract, Skiff has been charged too much. That's worth checking: 0.01 on each payment is 100,000 EUR a day.
- **Type** isn't always `Settled`. Fees, chargebacks and the payout itself are lines of the same file [[9]](#r9). A type that the job doesn't know stops it. Skipping it silently would hide money.
- **The file can come twice, late, or in halves.** So it has a number too, and reading it again changes nothing.

Sources: [[9]](#r9)

<a id="sc-24"></a>
## `SC-24` Transaction Boundaries
<!-- Scale & Architecture | Where the design breaks | What commits together, and where the call to the bank stands -->
Odette doesn't hold the pen over the book until Paco is back. She writes, puts the book away, and serves the next customer. A program that opens a database transaction, calls the bank and commits afterwards does the opposite.

| | Call inside the transaction | Call between short ones |
|---|---:|---:|
| Database connections in use at the peak, bank answers in 0.8 s | 960 | 18 |
| The same if all banks are silent for 30 s | 36,000 | 18 |
| After a crash in the middle | the row is gone, the money isn't | the row says `sent` |

There are three short ones: payment and key, the attempt, the answer. By hand: 1,200/s × 0.8 s = 960, and 1,200 × 3 × 0.005 s = 18 (**calc**, [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md)). A PostgreSQL server typically allows 100 connections by default [[23]](#r23). The third row is worse than the first two: a transaction that isn't committed is rolled back when the program dies, and with it the only trace of slip 88.

What has to be **in one commit**: the new state, the three entries, and the message for the shop. All of them lie on the same database server, because Skiff divides its data by shop ([SC-27](#sc-27)). A message that's saved with the state and sent later is a [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).

What can't be in it: the bank. No database can roll back a boat.

Sources: [[23]](#r23)

<a id="sc-25"></a>
## `SC-25` Smart Routing & Retries
<!-- Scale & Architecture |  | Which bank to ask, and when a second bank makes things worse -->
There's a second bank up the river. It's tempting to send Paco's brother there as soon as the fog comes. But slip 88 may have been paid at the first bank, and the second one knows nothing about that.

So a second bank helps in two cases only: after a **clear no**, and for **new** payments. The model (all values **set**): banks say yes to 90 % of what they answer. Of the 10 % no, 3 are hiccups, and Birch would accept a third of those. From minute 20 to 40, Alder leaves 80 % of the calls without an answer. Half of those calls did reach it, and it said yes to 90 % of them as always.

![Share of payments with a yes over 60 minutes. With one bank it falls from 90 to 18 percent between minute 20 and 40. If new payments go to Birch, it falls for one minute and returns to 89 percent](./figures/route.svg)
*Figure 18: The first minute is lost in any case. After that it matters whether anybody looks at the share of silent calls. Computed by `route.py`.*

```text
$ python3 route.py
                                clear day   in the fog, first minute   later
one bank                            90.0%                    18.0%      18.0%
second bank after a clear no        91.0%                    18.2%      18.2%
and new payments go elsewhere       91.0%                    18.2%      89.3%
after silence straight to Birch: 138,889 payments in 20 minutes, 45,000 paid twice = 2.0 M EUR
```

By hand: in the first minute 0.2 × 0.91 = 18.2 %. Later 1 % of the payments still go to Alder as a probe, so 0.01 × 18.2 + 0.99 × 90 = 89.3 %.

- **A second try after a clear no** adds one point on a clear day. That's 100,000 payments a day, the cheapest improvement on this page.
- **Switching new payments away** saves the evening. It's a [circuit breaker](../../../reliability-performance/resilience-patterns/circuit-breaker/README.md) per bank that counts silence, not only errors.
- **The last line is the expensive one**: whoever sends silent payments straight to Birch charges 45,000 buyers twice in 20 minutes: 138,889 payments × 0.8 silent × 0.5 arrived × 0.9 yes at Alder × 0.9 yes at Birch. It looks good on the dashboard, because the share of yes goes up.

**When switching loses**: if Birch can't carry the load (ask for its limit first, and test it on a quiet day), if its yes rate for these cards is much lower, or if the fault lies in the card network behind both banks. Then the switch moves the silence and helps nobody.

<a id="sc-26"></a>
## `SC-26` Active-Active Payments
<!-- Scale & Architecture |  | Two regions, one key, and who owns it -->
Odette opens a second shop, with a second book. If Mr. Lindqvist asks in both shops about the same tulips, both books are empty, and two slips leave.

Two data centers that both take payments are called active-active. The danger is a request that times out in the west and is repeated in the east. So **each key has one owner**:

![Two regions. Shops A to M go to the region West, which owns their keys, shops N to Z to East. A request for a key of A to M that arrives in the East is passed on to the West](./figures/regions.svg)
*Figure 19: Both regions work, but never on the same key. A request that lands in the wrong one is passed on.*

**When the west fails**, the east takes over its shops. Then it matters what the east knows:

| Copy between the regions | Cost per payment | After a failover |
|---|---|---|
| later (asynchronous) | nothing | the last seconds are missing. Slips are on the water that nobody has in the book |
| before the call leaves (synchronous) | 80 ms per commit | each slip is known, `recover()` asks for them |

With synchronous copies of all three commits, the 975 ms become 975 + 3 × 80 = 1,215 ms. A middle way waits only once, before the call, for one copy that holds payment, key and attempt: 975 + 80 = 1,055 ms (**calc**). A failover may then lose the bank's answer, and that can be asked for. It never loses the key or the number of a slip.

One more rule: before the east takes over, the west has to be stopped for certain. Otherwise there are two owners. See [Leader Election](../../../distributed-systems/coordination-services/leader-election/README.md).

<a id="sc-27"></a>
## `SC-27` Payments at 1 B per Day
<!-- Scale & Architecture |  | How to divide the data, and what to do with the largest shop -->
A hundred times more slips. Is that realistic? 973 million payments and cash withdrawals a day carried Visa's brand in its fiscal year 2026 [[17]](#r17), so 11,257/s on average. Skiff would be as large as that.

```text
$ python3 load.py size
...
1 billion a day: 11,574/s, peak x 10.4 = 120,000/s, at 2,000/s each 60 databases
a shop with 20 % of it: 24,000/s = 12 databases for itself
one row takes 1 / 5 ms = 200 changes/s, so this shop's balance needs 120 parts
```

One database takes 2,000 payments/s in our reference table, so 60 of them are needed (a **set** value: measure your own before you order servers), each with a part of the shops. That works because everything about one payment belongs to one shop: key, payment, attempts, entries and message lie on the same server and fit into one commit.

- **The largest shop doesn't fit.** With 20 % of all payments it needs 12 servers. Its payments are divided by their key: the same key always lands on the same server, and the payment's ID contains the number of that server, so that a refund finds it.
- **Its balance is the hot spot.** A change locks the row until its commit, 5 ms later. So one row takes at most 200 changes a second, and 24,000 need 24,000 × 0.005 = 120 partial balances, ten on each of the 12 servers. The payout adds them up. Or the payment only writes its entries, and a job sums them every few seconds. The mechanism is in [Hot Accounts](../../../apis-backend/correctness-patterns/double-entry-ledgers/README.md#ba-14).
- **The night job grows too**: 1 billion lines. It's divided by the same number as the payments, and 0.02 % would be 200,000 differences. At that size the share has to fall, not the number of clerks rise.

Sources: [[17]](#r17)

<a id="rc-28"></a>
## `RC-28` First Data & Walmart, March 2004
<!-- Real Cases | What it looks like when it breaks | How more than 800,000 card payments were charged two or three times -->
**What people saw.** More than 800,000 credit and debit card transactions at Wal-Mart stores in the USA were billed two or three times. Wal-Mart put up signs in its stores, and First Data asked everybody who had paid with a Visa or Mastercard on 31 March to check their statement [[3]](#r3).

| When | What |
|---|---|
| Wednesday, 31 March 2004 | the extra Visa and Mastercard charges occur |
| Thursday | they're posted to the accounts |
| Sunday, 4 April | First Data, which processed the payments, says that they've been reversed |
| Tuesday, 6 April | until then some customers may not see it on their account |

**What happened inside.** First Data spoke of a "computer hardware problem". Its spokeswoman had no details about it, and said that it was unclear how many customers were affected [[3]](#r3). How broken hardware led to double charges isn't in the report.

**What was changed.** The extra charges were reversed. First Data said that it had taken additional measures, not which [[3]](#r3).

**What found it.** The problem showed up in reports that the company makes for quality control [[3]](#r3). That's the family of the night list ([BC-14](#bc-14)): a check that compares, after the fact and without knowing what went wrong.

**Our reading**, not First Data's: a second charge can only pass if it looks new to the bank. A number that's given once per purchase and checked at the receiver ([UO-09](#uo-09)) refuses it, whatever the reason for the repeat.

In the flower shop: the same slips were paid two or three times, nobody outside knows why, and a list made afterwards showed it.

Sources: [[3]](#r3)

<a id="rc-29"></a>
## `RC-29` Visa Europe, 1 June 2018
<!-- Real Cases |  | How a switch that failed only halfway stopped 5.2 million payments -->
**What people saw.** From a Friday afternoon until after midnight, many people in the UK couldn't pay with their Visa cards. Visa's European systems got 51.2 million transactions in that time, from cards of the UK and elsewhere, and 5.2 million failed: 10 %. For UK cards alone it was 2.4 of 27.6 million, or 9 % [[2]](#r2).

![Share of failed transactions of UK cards over the ten hours. About 7 percent most of the time, 35 percent from 15:05 to 15:15 and from 17:40 to 18:30](./figures/visa.svg)
*Figure 20: At no time was everything down. Average values per period from Visa's letter [[2]](#r2). It gives no finer course.*

| Time (British) | What |
|---|---|
| 14:35 | the data center team notices a partial degradation |
| 15:05 to 15:15 | first peak, 35 % of the UK transactions fail |
| 16:05 | first public statement |
| 17:40 to 18:30 | second peak, again 35 % |
| about 19:10 | the faulty system in the first data center is fully switched off |
| 20:15 | the impact is largely resolved |
| 00:45 | normal service in both data centers |

**What happened inside.** Two data centers ran in parallel, and each could take over alone. Each had a main switch, a device that directs transactions, and a second one as a backup. A part in one switch had "a very rare partial failure". It wasn't dead enough for the backup to start. The sick center went on sending synchronization messages to the healthy one, the messages piled up there, and slowed that one down too [[2]](#r2).

**What the letter teaches a payment system.** "Failed" meant two things: improperly declined, or no answer within the time limit, generally 10 to 15 s [[2]](#r2). The first is a wrong no, the second is fog. Many buyers tried again, and counted that way the share of failures falls by about half. Each of those second tries is exactly the moment for which attempt numbers exist.

**Two averages of the same day.** For UK cards, 60 minutes at 35 % and 550 at 7 % make 9.8 % (**calc**). Visa's 2.4 of 27.6 million are 8.7 %. The first counts every minute the same, the second every transaction. They'd agree if the 60 worst minutes, 9.8 % of the time, had seen only 6 % of the transactions. The letter gives no numbers per minute, and says "closer to 7 percent", so the rest stays open.

**Money on hold.** Some transactions failed, and the buyer's bank had still put a hold on the amount. Visa worked with the banks to have these removed [[2]](#r2). That's possibility 2 of the river: the way there worked, the way back didn't.

**What was changed.** The faulty parts of the switch were replaced. Visa engaged EY for an independent review. The move of the European processing to its global system VisaNet had been under way since February, had nothing to do with the failure according to Visa, and was planned to end that year [[2]](#r2).

**What a payment system can do on such a day.** A time limit means `unknown`: keep the number, reverse it, and only then offer another way to pay. Another acquirer behind the same network wouldn't have helped, that's the case in which [SC-25](#sc-25) loses. Another kind of payment could: Visa estimates that 40 % of British debit cardholders also carry a credit card of Mastercard or American Express.

In the flower shop: the bank has two doors. One got stuck half open, and the crowd in front of it spilled over and slowed down the good one.

Sources: [[2]](#r2)

<a id="rc-30"></a>
## `RC-30` Stripe API Degradation, July 2019
<!-- Real Cases |  | Two database faults, and a rollback that caused the second outage -->
**What people saw.** On 10 July 2019 most requests to Stripe's API failed, twice: for 27 minutes and for 93 minutes, two hours in all [[1]](#r1).

| Time (UTC) | What |
|---|---|
| three months before | the databases get a new minor version with an undetected fault in the failover |
| four days before | two nodes stall. They stop reporting how far they're behind, but still answer health checks |
| 16:35 | the primary of one shard fails, and the others can't elect a new one |
| 17:02 | after a restart of all nodes of the cluster, the API is back |
| 20:42 | the election protocol is rolled back to the older version |
| 21:14 | the second outage begins: the processors of the database are overloaded |
| 21:26 | the cause is found: the old version doesn't get along with a newer setting |
| 22:47 | fully recovered |

A **shard** is one part of the divided data, the **primary** is the only machine of a shard that accepts changes.

**What happened inside.** One shard couldn't write. Programs that needed it waited until their time limits. The shard was used so widely that the waiting took the computing power of the whole API [[1]](#r1). The second outage had another cause with the same symptoms. The team first followed the plan that had worked in the afternoon.

**What was changed.** Stripe added alarms for nodes that stop reporting. It announced circuit breakers around single clusters, more isolation between shards, and safer tools for quick configuration changes [[1]](#r1).

**What a shop could do.** For two hours most requests ended in an error or in silence, so in `unknown`. Stripe wrote to those who had five or more failed POST requests. A shop that saved its key before the call could repeat with the same key and not pay twice, as long as Stripe kept the key, which is at least 24 hours today [[5]](#r5). But a request that has ended in a 500 gets the same 500 again [[18]](#r18). Then the shop reads the payment or waits for the webhook. It never takes a new key while the outcome is unknown. And see [SC-24](#sc-24): a slow dependency is only dangerous to those who hold something while they wait.

In the flower shop: the bookkeeper of one shelf fell ill, everybody stood waiting at that shelf, and soon no one served the customers at the door.

Sources: [[1]](#r1)

<a id="rc-31"></a>
## `RC-31` Airbnb's Orpheus
<!-- Real Cases |  | How a company turned "book, boat, book" into a library -->
This case is a cure, not an accident. When Airbnb split its large program into services, one payment became a chain of calls over the network, and each of them can time out.

**What they built.** Orpheus is a library that every payment service uses. It cuts each request into three phases [[4]](#r4):

```mermaid
sequenceDiagram
    participant S as Service
    participant D as Its database
    participant B as Bank or<br/>other service
    S->>D: Pre-RPC: save the request<br/>(one commit)
    S->>B: RPC: the call itself
    B-->>S: answer
    S->>D: Post-RPC: save the answer<br/>(one commit)
```
*Figure 21: Book, boat, book. An RPC is a call to another computer. The two outer phases may not use the network, the middle one may not use the database.*

- **"We've learned the hard way"** that network calls inside the outer phases exhaust the connection pool, writes the author [[4]](#r4). That's the 960 against 18 of [SC-24](#sc-24).
- **A lease**: a request belongs to one worker for a limited time, and that time is longer than the time limit of the call. This is the 35 s of [SM-18](#sm-18).
- **Only the main database**: keys are never read from a copy. A copy that's a second behind would say "never seen", which is the fog inside one's own house.
- **Errors are sorted** into those that may be repeated and those that may not. A wrong label there either blocks a payment or charges twice.

**What came out of it.** Airbnb reports "five nines in consistency" for its payments, while the yearly volume doubled [[4]](#r4). 99.999 % would still leave 100 cases a day at Skiff's 10 million. That's what the night list is for.

In the flower shop: Odette wrote her two habits on a card and hung it in all of her shops.

Sources: [[4]](#r4)

# Build your own
A payment company in five small steps, against a pretend bank that loses answers. You need Python 3.9 or later and nothing else. SQLite, the small database of steps 2 to 5, comes with it and needs no server. Each step imports the ones before it, so keep the file names. Put all files into one folder: `bank.py`, `step1.py` to `step5.py`, and `broken.py`. You start each of them with `python3` and its name.

<a id="by-32"></a>
## `BY-32` Pretend Bank & Second Slip
<!-- Build Your Own | A payment core in five steps | How many buyers does the obvious idea charge twice -->
First the bank, [`bank.py`](build/bank.py). It answers yes to nine of ten, and one call in 100 ends in silence, ten times as often as in the reference table, so that you see something. It knows Odette's three kinds of fog: the slip sank, the slip is late, the answer sank.

```python
# The bank on the other side of the river. It says yes or no, and now and then nothing at all.
import random

class Silence(Exception): pass              # the boat didn't come back

class Bank:
    def __init__(self, silent=0.01, seed=88):
        self.dice, self.silent = random.Random(seed), silent
        self.answers = {}                   # slip number -> yes, no or canceled
        self.file = []                      # what the bank really moved: (number, cents)
        self.water = []                     # slips that are still on their way

    def pay(self, number, cents):
        fate = self.dice.random()
        if fate < self.silent * 0.3: raise Silence              # 3 of 10: the slip sank
        if fate < self.silent * 0.5:                            # 2 of 10: it will arrive later
            self.water.append((number, cents)); raise Silence
        answer = self.receive(number, cents)
        if fate < self.silent: raise Silence                    # 5 of 10: the answer sank
        return answer

    def receive(self, number, cents):
        if number not in self.answers:                          # the same number is never paid twice
            self.answers[number] = "yes" if self.dice.random() < 0.9 else "no"
            if self.answers[number] == "yes": self.file.append((number, cents))
        return self.answers[number]

    def land(self):                                             # the late boats arrive
        while self.water: self.receive(*self.water.pop())

    def ask(self, number): return self.answers.get(number, "never seen")

    def cancel(self, number, cents):                            # "if it still comes, don't pay it"
        if self.ask(number) == "yes": self.file.append((number, -cents))
        self.answers[number] = "canceled"
        return "canceled"
```

Step 1 does the obvious: no answer, so a new slip.

```python
# Step 1: no answer? Write a new slip and send the next boat.
from collections import Counter
from bank import Bank, Silence

def charge(bank, order, cents):
    for attempt in (1, 2, 3):
        try: return bank.pay(f"{order}-{attempt}", cents)       # a new number each time
        except Silence: pass
    return "no"

def twice(bank):                                                # orders that the bank has paid more than once
    paid = Counter()
    for number, cents in bank.file: paid[number.split("-")[0]] += cents // abs(cents)
    return sum(n > 1 for n in paid.values())

if __name__ == "__main__":
    bank = Bank()
    for order in range(10_000): charge(bank, order, 4290)
    bank.land()
    print("10,000 orders of 42.90")
    print(f"paid twice: {twice(bank)}, too much: {twice(bank) * 42.90:,.2f} EUR")
```
```text
$ python3 step1.py
10,000 orders of 42.90
paid twice: 44, too much: 1,887.60 EUR
```

One call in 100 without an answer, and about half of those end in a double charge. In Figure 3 that was Mr. Lindqvist, here it's 44 people.

<a id="by-33"></a>
## `BY-33` Book & Unknown State
<!-- Build Your Own |  | One line before the call, and nobody pays twice -->
New: a table, a commit **before** the call, and the state `unknown`.

```python
# Step 2: a line in the book before the boat leaves, and a third state: unknown.
import sqlite3
from bank import Bank, Silence
from step1 import twice

def open_book():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE slip (number TEXT PRIMARY KEY, cents INT, state TEXT, unwanted INT DEFAULT 0)")
    return db

def note(db, number, state):
    with db: db.execute("UPDATE slip SET state = ? WHERE number = ?", (state, number))

def charge(db, bank, number, cents):
    with db: db.execute("INSERT INTO slip (number, cents, state) VALUES (?, ?, 'sent')", (number, cents))   # first the book
    try: answer = bank.pay(number, cents)                       # then the boat
    except Silence: answer = "unknown"
    note(db, number, answer)
    return answer

if __name__ == "__main__":
    db, bank = open_book(), Bank()
    for order in range(10_000): charge(db, bank, f"{order}-1", 4290)
    bank.land()
    print("the book:", dict(db.execute("SELECT state, COUNT(*) FROM slip GROUP BY state")))
    unknown = [n for n, in db.execute("SELECT number FROM slip WHERE state = 'unknown'")]
    print(f"paid twice: {twice(bank)}")
    print(f"of {len(unknown)} unknown slips the bank has paid {sum(bank.ask(n) == 'yes' for n in unknown)}")
```
```text
$ python3 step2.py
the book: {'no': 1021, 'unknown': 95, 'yes': 8884}
paid twice: 0
of 95 unknown slips the bank has paid 50
```

Nobody has paid twice. But 95 buyers are waiting, and 50 of them have paid without getting anything. An honest "I don't know" is only half of the work.

<a id="by-34"></a>
## `BY-34` Inquiry & Cancel
<!-- Build Your Own |  | How the unknown slips get their answer -->
New: `settle()`. It asks, and if the bank has never seen the slip, it cancels it before a second one leaves.

```python
# Step 3: ask what became of the slip. "Never seen" is not a no: the boat may still be on the water.
import sys
from bank import Bank
from step1 import twice
from step2 import open_book, note, charge

def settle(db, bank, number, cents, careful=True):
    answer = bank.ask(number)
    if answer == "never seen": answer = bank.cancel(number, cents) if careful else "no"
    note(db, number, answer)
    return answer

if __name__ == "__main__":
    db, bank, careful = open_book(), Bank(), "trusting" not in sys.argv
    seen = {"yes": 0, "no": 0, "canceled": 0}
    for order in range(10_000):
        if charge(db, bank, f"{order}-1", 4290) != "unknown": continue
        answer = settle(db, bank, f"{order}-1", 4290, careful)
        seen[answer] += 1
        if answer == "canceled" or not careful and answer == "no":
            if charge(db, bank, f"{order}-2", 4290) == "unknown": settle(db, bank, f"{order}-2", 4290)
    bank.land()                                                 # now the late boats arrive
    print("answers to the question:", seen)
    print(f"paid twice: {twice(bank)}, still unknown:",
          db.execute("SELECT COUNT(*) FROM slip WHERE state = 'unknown'").fetchone()[0])
```
```text
$ python3 step3.py
answers to the question: {'yes': 37, 'no': 3, 'canceled': 55}
paid twice: 0, still unknown: 0
```

No attempt is unknown any more, and nobody has paid twice. Run it with `trusting` and compare: [LA-19](#la-19) shows the result.

<a id="by-35"></a>
## `BY-35` Ledger, Message & Restart
<!-- Build Your Own |  | State, money and message in one commit, and a program that may die anywhere -->
New: three entries per payment, messages for the shop, `recover()`, and `at(place)`, which lets the program die where you want.

```python
# Step 4: the answer, the money entries and the message to the shop are saved together, or not at all.
import sys
from bank import Bank, Silence
from step2 import open_book, note

class Crash(Exception): pass
dies = 0                                                        # the place at which the program dies
def at(place):
    if place == dies: raise Crash

class Shop:
    def __init__(self): self.heard, self.knows = 0, {}
    def hear(self, id, number, text):
        self.heard += 1
        self.knows.setdefault(id, (number, text))               # a known id changes nothing

def open_books():
    db = open_book()
    db.executescript("""
      CREATE TABLE entry (number TEXT, kind TEXT, account TEXT, cents INT, UNIQUE (number, kind, account));
      CREATE TABLE message (id INTEGER PRIMARY KEY, number TEXT, text TEXT, sent INT DEFAULT 0)""")
    return db

def finish(db, number, cents, answer):
    fee = round(cents * 0.015) + 25
    with db:                                                    # one commit for all of it
        new = db.execute("UPDATE slip SET state = ?1 WHERE number = ?2 AND (state IN ('sent', 'unknown')"
                         " OR state = 'yes' AND ?1 = 'canceled')", (answer, number))
        if new.rowcount == 0: return                            # somebody has finished it before
        if answer == "yes":
            for account, amount in (("bank owes us", cents), ("we owe the shop", fee - cents), ("our fee", -fee)):
                db.execute("INSERT INTO entry VALUES (?, 'sale', ?, ?)", (number, account, amount))
        if answer == "yes" and db.execute("SELECT unwanted FROM slip WHERE number = ?", (number,)).fetchone()[0]:
            return                                              # booked, but not reported: recover() takes it back
        if answer == "canceled":                                # was it a yes before? Then its entries are mirrored
            db.execute("INSERT INTO entry SELECT number, 'reversal', account, -cents FROM entry WHERE number = ?", (number,))
        db.execute("INSERT INTO message (number, text) VALUES (?, ?)", (number, answer))

def pay(db, bank, shop, number, cents):
    at(1)
    with db: db.execute("INSERT INTO slip (number, cents, state) VALUES (?, ?, 'sent')", (number, cents))
    at(2)
    try: answer = bank.pay(number, cents)
    except Silence:
        note(db, number, "unknown"); at(3)
        return recover(db, bank, shop)
    at(4); finish(db, number, cents, answer); at(5)
    deliver(db, shop)

def deliver(db, shop):
    for id, number, text in db.execute("SELECT id, number, text FROM message WHERE sent = 0").fetchall():
        shop.hear(id, number, text); at(6)
        with db: db.execute("UPDATE message SET sent = 1 WHERE id = ?", (id,))

def take_back(db, bank, shop, number):                          # the buyer has paid in another way
    with db: db.execute("UPDATE slip SET unwanted = 1 WHERE number = ?", (number,))        # first the book, again
    at(9); recover(db, bank, shop)

def recover(db, bank, shop):                                    # runs after a start, and every minute
    for number, cents, unwanted in db.execute("SELECT number, cents, unwanted FROM slip WHERE state IN ('sent', 'unknown')"
                                              " OR state = 'yes' AND unwanted").fetchall():
        answer = "never seen" if unwanted else bank.ask(number); at(7)      # unwanted: no question, just the cancel
        if answer == "never seen": answer = bank.cancel(number, cents); at(8)
        finish(db, number, cents, answer)
    deliver(db, shop)

if __name__ == "__main__":
    db, bank, shop = open_books(), Bank(silent=0), Shop()
    pay(db, bank, shop, "8412907-1", 4290)
    for row in db.execute("SELECT account, cents FROM entry"): print(f"{row[0]:16}{row[1] / 100:8.2f}")
    print("sum", db.execute("SELECT SUM(cents) FROM entry").fetchone()[0], "| the shop knows:", shop.knows)
```
```text
$ python3 step4.py
bank owes us       42.90
we owe the shop   -42.01
our fee            -0.89
sum 0 | the shop knows: {1: ('8412907-1', 'yes')}
```

Look at the `UPDATE` in `finish()`, where `?1` stands for the answer and `?2` for the number. Its `WHERE ... state IN ('sent', 'unknown')` lets only the first yes through. A second one changes no row (`rowcount` is the number of changed rows) and returns at once, as Odette did when Paco came at noon. `take_back()` is the cash: a mark in the book, and then the cancel. The nine places are tested by [`crash.py`](build/crash.py), and its output is in [SM-18](#sm-18).

<a id="by-36"></a>
## `BY-36` Night Job
<!-- Build Your Own |  | Three lists, and three mistakes that nobody knew about -->
New: `night()` compares the book, the entries and the bank's file. Then we put three mistakes in by hand.

```python
# Step 5: at night three lists lie side by side: our book, our entries, and the file from the bank.
from collections import Counter
from bank import Bank
from step4 import Shop, open_books, pay

def night(db, bank):
    book = {n: c for n, c in db.execute("SELECT number, cents FROM slip WHERE state = 'yes'")}
    entries = dict(db.execute("SELECT number, SUM(cents) FROM entry WHERE account = 'bank owes us' GROUP BY number"))
    file = Counter()
    for number, cents in bank.file: file[number] += cents
    for number in sorted({*book, *entries, *file}):
        row = book.get(number, 0), entries.get(number, 0), file[number]
        if len(set(row)) > 1: yield number, *row

if __name__ == "__main__":
    db, bank, shop = open_books(), Bank(), Shop()
    for order in range(10_000): pay(db, bank, shop, f"{order}-1", 4290)
    print("differences on a good night:", len(list(night(db, bank))))
    bank.file.append(("stray-1", 4290))                         # the bank paid something that we never sent
    bank.file.remove(("17-1", 4290)); bank.file.append(("17-1", 2490))      # two digits swapped by hand
    with db: db.execute("DELETE FROM entry WHERE number = '43-1'")          # somebody "repaired" our entries
    print(f"{'slip':10}{'book':>8}{'entries':>9}{'bank':>8}")
    for number, *row in night(db, bank): print(f"{number:10}" + "{:8.2f}{:9.2f}{:8.2f}".format(*(c / 100 for c in row)))
```
```text
$ python3 step5.py
differences on a good night: 0
slip          book  entries    bank
17-1         42.90    42.90   24.90
43-1         42.90     0.00   42.90
stray-1       0.00     0.00   42.90
```

After 10,000 payments with fog, there's no difference. That's the proof that steps 2 to 4 work together. Then each of the three mistakes shows up in its own column: the bank typed 24.90, our entries are missing, and the bank paid something that we never sent. Note that the entries still sum to zero without those of slip 43. Only the comparison with the other lists finds it.

<a id="by-37"></a>
## `BY-37` Break It & Exercises
<!-- Build Your Own |  | Move one line, and lose money without a trace -->
**Break it.** Write the slip into the book *after* the call instead of before it. The program dies in one of 1,000 payments, right after the bank's answer, and starts again.

```python
# Break it: note the slip after the call instead of before it, and let the program die now and then.
import random, sys
from bank import Bank
from step4 import Crash, Shop, open_books, recover, finish

def pay(db, bank, number, cents, late_note, dies):
    note = lambda: db.execute("INSERT INTO slip (number, cents, state) VALUES (?, ?, 'sent')", (number, cents))
    if not late_note: note(); db.commit()
    answer = bank.pay(number, cents)
    if dies: raise Crash                                        # the bank has answered, and nobody writes it down
    if late_note: note()
    finish(db, number, cents, answer)

for late_note in (True, False):
    db, bank, shop, dice = open_books(), Bank(silent=0), Shop(), random.Random(7)
    for order in range(10_000):
        try: pay(db, bank, f"{order}-1", 4290, late_note, dies=dice.random() < 0.001)
        except Crash: recover(db, bank, shop)                   # the program starts again and looks into its book
    known = {n for n, in db.execute("SELECT number FROM slip WHERE state = 'yes'")}
    lost = [c for n, c in bank.file if n not in known]
    print("note after the call: " if late_note else "note before the call:",
          f"{len(lost)} payments without a line, {sum(lost) / 100:,.2f} EUR nobody knows about")
```
```text
$ python3 broken.py
note after the call:  11 payments without a line, 471.90 EUR nobody knows about
note before the call: 0 payments without a line, 0.00 EUR nobody knows about
```

The same crashes, the same bank, one line in another place. In the first case nothing in Skiff's database says that something is missing. Only the night job would find it, as rows that exist at the bank alone. At 10 million payments a day it would be a thousand times as many.

**Exercises**, from easy to hard. All answers are in [`answers.py`](build/answers.py). It begins with these lines:

```python
# Answers to the exercises: python3 answers.py 1, 2, 3 or 4
import sys
from bank import Bank, Silence
from step1 import charge, twice
from step4 import Shop, finish, open_books, recover, take_back
```

1. Work out by hand how many of 100,000 orders step 1 charges twice, and check it. How many would it be a day in the reference table?

<details><summary>Answer</summary>

A silence is dangerous if the slip arrives anyway: 5 of 10 lose only the answer, 2 of 10 are late, so 0.7. The bank says yes to the first slip with 0.9 and to the second with 0.9. 100,000 × 0.01 × 0.7 × 0.9 × 0.9 = 567.

```python
def one():
    bank, orders = Bank(), 100_000
    for order in range(orders): charge(bank, order, 4290)
    bank.land()
    print(f"by hand {orders * 0.01 * 0.7 * 0.9 * 0.9:.0f}, counted {twice(bank)}, for 10 M a day and 1 in 1,000: {10_000_000 * 0.001 * 0.567:,.0f}")
if sys.argv[1] == "1": one()
```
```text
$ python3 answers.py 1
by hand 567, counted 566, for 10 M a day and 1 in 1,000: 5,670
```

With a tenth of the silence and 100 times the orders it would be 5,670 buyers a day. [UO-09](#uo-09) says 5,000, because the reference table assumes that half of the silent slips were paid. Here it's 0.7 × 0.9 = 63 %, as the late slips count too, and the second slip gets a yes in only 9 of 10 cases. (A third slip is rare enough to leave out.)
</details>

2. Mr. Lindqvist pays cash while slip 88 is out, and the shop calls `take_back()`. Show that it's right in three cases: the slip never arrived, it was paid but the answer is lost, and the yes stands in the book already.

<details><summary>Answer</summary>

```python
def two():
    for known in ("never arrived", "paid, answer lost", "paid, we know it"):
        db, bank, shop = open_books(), Bank(silent=0), Shop()
        with db: db.execute("INSERT INTO slip (number, cents, state) VALUES ('88-1', 4290, 'sent')")
        if known != "never arrived": bank.receive("88-1", 4290)
        if known == "paid, we know it": finish(db, "88-1", 4290, "yes")
        take_back(db, bank, shop, "88-1")
        late = bank.receive("88-1", 4290)               # and here slip 88 lands (again)
        entries = [c for c, in db.execute("SELECT cents FROM entry WHERE account = 'bank owes us'")]
        print(f"{known:18} bank {sum(c for _, c in bank.file)}, our entries {entries}, a late slip: {late}")
if sys.argv[1] == "2": two()
```
```text
$ python3 answers.py 2
never arrived      bank 0, our entries [], a late slip: canceled
paid, answer lost  bank 0, our entries [], a late slip: canceled
paid, we know it   bank 0, our entries [4290, -4290], a late slip: canceled
```

In all three the bank ends with 0, and slip 88 is refused if it lands later. In the last line there are two entries, 42.90 and its mirror. Nothing was deleted, so the history can still be read.
</details>

3. The bank carries out the cancel, but its answer gets lost, twice. Is it safe to send it again?

<details><summary>Answer</summary>

```python
def three():
    class Deaf(Bank):                                   # does what it's told, but its first two answers are lost
        lost = 2
        def cancel(self, number, cents):
            answer = super().cancel(number, cents)
            if self.lost: self.lost -= 1; raise Silence
            return answer
    bank, tries, answer = Deaf(silent=0), 0, None
    bank.receive("88-1", 4290)
    while answer is None:
        tries += 1
        try: answer = bank.cancel("88-1", 4290)
        except Silence: pass                            # the same number again, a bit later
    print(f"{answer} after {tries} tries, bank's list: {bank.file}")
if sys.argv[1] == "3": three()
```
```text
$ python3 answers.py 3
canceled after 3 tries, bank's list: [('88-1', 4290), ('88-1', -4290)]
```

Yes, because the cancel names the slip. The second time the bank finds "canceled" and gives nothing back again. A cancel that only said "give back 42.90" would have paid out three times.
</details>

4. Two workers, A and B, find slip 88 unknown at the same moment. Both ask, both hear yes, both call `finish()`. How many entries are there, and which line decides it?

<details><summary>Answer</summary>

```python
def four():
    db, bank, shop = open_books(), Bank(silent=0), Shop()
    with db: db.execute("INSERT INTO slip (number, cents, state) VALUES ('88-1', 4290, 'unknown')")
    bank.receive("88-1", 4290)
    for worker in "AB": finish(db, "88-1", 4290, bank.ask("88-1"))      # both have asked, both write
    recover(db, bank, shop)
    print(db.execute("SELECT COUNT(*) FROM entry").fetchone()[0], "entries, the shop heard it", shop.heard, "time")
if sys.argv[1] == "4": four()
```
```text
$ python3 answers.py 4
3 entries, the shop heard it 1 time
```

Three entries and one message. The `UPDATE` of worker B finds no row in the state `sent` or `unknown` any more, so `rowcount` is 0 and it returns. If that check were missing, the `UNIQUE` line of the table `entry` would still refuse the second set.
</details>

The other programs of this page print its tables: `python3 load.py errors`, `cost`, `size` or `cases`, `python3 flow.py`, `python3 route.py`, `python3 tables.py`, and `python3 wire.py message`, `reversal` or `file`.

# Reference
For looking things up.

<a id="rf-38"></a>
## `RF-38` What People Get Wrong
<!-- Reference | To look things up | Seven sentences that sound right -->
| What people say | What's true |
|---|---|
| "No answer means it failed" | half of the silent attempts have moved money ([UO-09](#uo-09)) |
| "We have idempotency keys, so nobody pays twice" | the key protects the way from the shop to you. From you to the bank there's a second one, and a new attempt has a new number |
| "The bank says it has never seen it, so we can try again" | not before it has promised to refuse it ([LA-19](#la-19)) |
| "The call belongs into the transaction, then all is atomic" | the bank can't be rolled back, and the row that would help you can ([SC-24](#sc-24)) |
| "If Alder is slow, we send it to Birch" | only new payments. The silent ones have to be ended first ([SC-25](#sc-25)) |
| "Our ledger balances, so the money is right" | it also balances if three entries are missing ([BY-36](#by-36)) |
| "Payments need a very fast system" | 116/s on average. They need one that never forgets ([LE-05](#le-05)) |

<a id="rf-39"></a>
## `RF-39` Formulas
<!-- Reference |  | The sums of this page with the reference values -->
| Question | Formula | Here |
|---|---|---|
| Payments per second | a day / 86,400 | 10,000,000 / 86,400 = 116 |
| Wrong payments a day | a day × share | 10,000,000 × 0.0001 = 1,000 |
| Buyers charged twice by blind repeats | a day × silent × booked | 10,000,000 × 0.001 × 0.5 = 5,000, if the second try gets a yes |
| Connections in use | calls/s × seconds held | 1,200 × 3 × 0.005 = 18 |
| Numbers start again after | 10^digits / calls per second | 1,000,000 / 400 = 2,500 s |
| Money that you lend | a day's volume × days between payout and settlement | 450 M EUR × 2 = 900 M EUR |
| Cases for people | a day × mismatch × (1 − solved by rules) | 10,000,000 × 0.0002 × 0.05 = 100 |

<a id="rf-40"></a>
## `RF-40` Glossary
<!-- Reference |  | Each term with its picture from the river -->
| Term | In plain words | On the river |
|---|---|---|
| **Acquirer** | the shop's side of the card world | the bank to which Paco rows |
| **Active-active** | two data centers that both take payments | two shops, each with its own customers in the book |
| **Attempt** | one try at one bank | slip 88 |
| **Idempotent** | doing it twice has the same effect as once | "88 is a yes!" at noon |
| **Chargeback** | the buyer's bank takes the money back after a complaint | Mr. Lindqvist doesn't remember any tulips |
| **Interchange** | the part of the fee that the card's bank gets | the bank's price for a yes |
| **Outbox** | messages saved with the state, sent later | postcards that lie in the book until the mail goes |
| **Partial unique index** | a rule of the database that counts only certain rows | no new slip while one is out |
| **Reversal** | undoing an attempt before it's settled | "don't pay 88, or give it back" |
| **Settlement** | the bank really pays | the coins come over on Wednesday |
| **Tombstone** | a note that something must never happen again | "88: don't pay" on the bank's list |
| **Vault** | the only place with card numbers | a locked drawer, away from the book |

<a id="rf-41"></a>
## `RF-41` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Stripe, David Singleton, "Root cause analysis: significantly elevated error rates on 2019-07-10", 12 July 2019 [link](https://stripe.com/rcas/2019-07-10) | `read` |
| <a id="r2"></a>2 | Visa Europe, letter of Charlotte Hogg to the Treasury Committee of the House of Commons, 15 June 2018 [link](https://www.parliament.uk/globalassets/documents/commons-committees/treasury/correspondence/2017-19/visa-response-150618.pdf) | `read` |
| <a id="r3"></a>3 | Associated Press at NBC News, "Glitch overcharges Wal-Mart shoppers", 4 April 2004 [link](https://www.nbcnews.com/news/amp/wbna4664113) | `read` |
| <a id="r4"></a>4 | Jon Chew, "Avoiding double payments in a distributed payments system", Airbnb Tech Blog [link](https://medium.com/airbnb-engineering/avoiding-double-payments-in-a-distributed-payments-system-2981f6b070bb) | `read` |
| <a id="r5"></a>5 | Stripe, API Reference, "Idempotent requests", opened 23 December 2026 [link](https://docs.stripe.com/api/idempotent_requests?lang=curl) | `read` |
| <a id="r6"></a>6 | Stripe Docs, "Receive Stripe events in your webhook endpoint", opened 23 December 2026 [link](https://docs.stripe.com/webhooks?locale=en-US) | `read` |
| <a id="r7"></a>7 | Stripe Docs, "How Payment Intents and Setup Intents work", opened 23 December 2026 [link](https://docs.stripe.com/payments/paymentintents/lifecycle?locale=en-US) | `read` |
| <a id="r8"></a>8 | Stripe Docs, "Refund and cancel payments", opened 23 December 2026 [link](https://docs.stripe.com/refunds?locale=en-US) | `read` |
| <a id="r9"></a>9 | Adyen Docs, "Settlement details report", opened 23 December 2026 [link](https://docs.adyen.com/reporting/settlement-reconciliation/transaction-level/settlement-details-report) | `read` |
| <a id="r10"></a>10 | Regulation (EU) 2015/751 on interchange fees, articles 3 and 4 [link](https://eur-lex.europa.eu/eli/reg/2015/751/oj) | `read` |
| <a id="r11"></a>11 | Visa, "Visa USA Interchange Reimbursement Fees", 24 October 2026 [link](https://usa.visa.com/content/dam/VCOM/download/merchants/visa-usa-interchange-reimbursement-fees.pdf) | `read` |
| <a id="r12"></a>12 | Stripe, prices for Ireland, standard cards of the European Economic Area, opened 23 December 2026 [link](https://stripe.com/en-ie/pricing) | `read` |
| <a id="r13"></a>13 | jPOS, *Programmer's Guide*: message types, table 8 "Authorization timeout" [link](https://jpos.org/doc/proguide-draft.pdf) | `read` |
| <a id="r14"></a>14 | jPOS, `ISO87APackager.java`, field formats of ISO 8583:1987 in ASCII [link](https://raw.githubusercontent.com/jpos/jPOS/95f6961ffe6ea0cff5f7194388a841dc053fad0f/jpos/src/main/java/org/jpos/iso/packager/ISO87APackager.java) | `read` |
| <a id="r15"></a>15 | Ilya Ganelin, "Ledger: Stripe's system for tracking and validating money movement", 16 February 2024 [link](https://stripe.com/blog/ledger-stripe-system-for-tracking-and-validating-money-movement) | `read` |
| <a id="r16"></a>16 | Stripe, "Businesses on Stripe processed more than $40 billion from Black Friday through Cyber Monday", 2 December 2025 [link](https://stripe.com/en-ch/newsroom/news/bfcm2025) | `read` |
| <a id="r17"></a>17 | Visa Inc., *Form 10-K* for the year to 30 September 2026 [link](https://www.sec.gov/Archives/edgar/data/0001403161/000140316126000134/v-20260930.htm) | `read` |
| <a id="r18"></a>18 | Stripe Docs, "Advanced error handling", opened 23 December 2026 [link](https://docs.stripe.com/error-low-level?locale=en-US) | `read` |
| <a id="r19"></a>19 | Stripe Docs, "Stripe decline codes", opened 23 December 2026 [link](https://docs.stripe.com/declines/codes?locale=en-US) | `read` |
| <a id="r20"></a>20 | Adyen Docs, "API idempotency", opened 23 December 2026 [link](https://docs.adyen.com/development-resources/api-idempotency) | `read` |
| <a id="r21"></a>21 | Stripe Docs, "Disputes", opened 23 December 2026 [link](https://docs.stripe.com/disputes?locale=en-US) | `read` |
| <a id="r22"></a>22 | Stripe Docs, "How disputes work", timing of card disputes, opened 23 December 2026 [link](https://docs.stripe.com/disputes/how-disputes-work?locale=en-US) | `read` |
| <a id="r23"></a>23 | PostgreSQL 17 manual, 19.3 Connections and Authentication, `max_connections` [link](https://www.postgresql.org/docs/17/runtime-config-connection.html) | `read` |
