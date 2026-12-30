<!-- ENG-14.67 | deep | L -->
# Double-Entry Ledgers
`ENG-14.67` [Backend & APIs](../../README.md) › Server-Side Engineering › Correctness Patterns · about 88 minutes

A ledger is a list of money movements in which every movement names two places: where the money left and where it went. A plain balance says how much there is, and a ledger also says why. Everybody who holds money for others needs one: banks, marketplaces, wallets, payment companies. After this page you know what debit and credit really mean, and you can design a ledger that stays right when 50 withdrawals arrive at once, prove every night that it's right, and build a small one yourself.

**Needs**: [Money & Precision](../money-precision/README.md), [Isolation Levels](../../../data-storage/isolation-locking/isolation-levels/README.md). **Leads to**: [Reconciliation](../reconciliation/README.md), [Audit Trails](../audit-trails/README.md), [Marketplace Payouts](../../../internet-platforms/money-movement/marketplace-payouts/README.md), [Event Sourcing](../../../system-design/event-patterns/event-sourcing/README.md), [Chargebacks & Disputes](../../../internet-platforms/card-payments/chargebacks-disputes/README.md).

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
    <h8>Twenty euros are missing</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Camp Cash Box</a></td><td>How a number that's rubbed out takes its reason with it</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Envelopes per Line</a></td><td>How a list on which nothing is rubbed out finds the missing 20</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Other People's Money</a></td><td>Why 480 euros can lie in your box and not be yours</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Account Balance on a Phone</a></td><td>Where you used a ledger today, and the words that the page needs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 23 minutes</td></tr>
    <!-- Accounting Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Accounting Model</h3>
    <h8>Two sides</h8></td>
    <td nowrap><code>AM-05</code></td><td><a href="#am-05">Balanced Entries</a></td><td>How 129.90 are written as three entries that add up to zero</td></tr>
    <tr><td nowrap><code>AM-06</code></td><td><a href="#am-06">Debits & Credits</a></td><td>Why your bank says credit when it owes you more</td></tr>
    <tr><td nowrap><code>AM-07</code></td><td><a href="#am-07">Chart of Accounts</a></td><td>Which envelopes a platform needs, and why the bank is one of them</td></tr>
    <tr><td nowrap><code>AM-08</code></td><td><a href="#am-08">Clearing Accounts</a></td><td>How an account that should be empty shows what's still missing</td></tr>
    <!-- Money Flows -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Money Flows</h3>
    <h8>The books of a teapot</h8></td>
    <td nowrap><code>MF-09</code></td><td><a href="#mf-09">Sale, Fee, Refund & Dispute</a></td><td>Every entry of one payment over four months</td></tr>
    <tr><td nowrap><code>MF-10</code></td><td><a href="#mf-10">Payouts</a></td><td>How a debt to a shop becomes a transfer that can still fail</td></tr>
    <tr><td nowrap><code>MF-11</code></td><td><a href="#mf-11">Multi-Currency Entries</a></td><td>Why each currency has to add up to zero alone</td></tr>
    <!-- Ledger in Software -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Ledger in Software</h3>
    <h8>Three tables and a door</h8></td>
    <td nowrap><code>LS-12</code></td><td><a href="#ls-12">Accounts, Transactions & Entries</a></td><td>The columns of Nora's list, and the keys that keep it honest</td></tr>
    <tr><td nowrap><code>LS-13</code></td><td><a href="#ls-13">Ledger API</a></td><td>What a program sends to the ledger, and the three ways it can be refused</td></tr>
    <tr><td nowrap><code>LS-14</code></td><td><a href="#ls-14">Immutable Entries & Reversals</a></td><td>How a mistake is corrected without touching a row</td></tr>
    <tr><td nowrap><code>LS-15</code></td><td><a href="#ls-15">Duplicate Posting Prevention</a></td><td>How a name for each event keeps a repeat out of the books</td></tr>
    <tr><td nowrap><code>LS-16</code></td><td><a href="#ls-16">Pending & Available Balances</a></td><td>Why a shop has 500 EUR and can withdraw 380</td></tr>
    <tr><td nowrap><code>LS-17</code></td><td><a href="#ls-17">Balance Column, History or Ledger</a></td><td>When a plain number is enough, and what a ledger costs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 41 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Four months and twenty milliseconds</h8></td>
    <td nowrap><code>SM-18</code></td><td><a href="#sm-18">Payment in Slow Motion</a></td><td>How four balances move, event by event, and never leave zero</td></tr>
    <tr><td nowrap><code>SM-19</code></td><td><a href="#sm-19">Lost Update</a></td><td>The camp's Monday again, inside a database, in twenty milliseconds</td></tr>
    <!-- Entries on Disk -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Entries on Disk</h3>
    <h8>A rule over several rows</h8></td>
    <td nowrap><code>EN-20</code></td><td><a href="#en-20">Zero-Sum Constraint</a></td><td>How the database itself refuses a line that isn't balanced</td></tr>
    <tr><td nowrap><code>EN-21</code></td><td><a href="#en-21">Entry Row Bytes</a></td><td>What three entries look like in the file, and the ten bytes that hold nothing</td></tr>
    <tr><td nowrap><code>EN-22</code></td><td><a href="#en-22">Two Dates & Past Balances</a></td><td>When it happened, when it was written, and what we owed on any past day</td></tr>
    <!-- Balances -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Balances</h3>
    <h8>From entries to one number</h8></td>
    <td nowrap><code>BA-23</code></td><td><a href="#ba-23">Computed vs Stored Balances</a></td><td>What it costs to add up a million entries, and how a stored balance stays true</td></tr>
    <tr><td nowrap><code>BA-24</code></td><td><a href="#ba-24">Overdraft Prevention</a></td><td>How 50 withdrawals at once are stopped, and why most isolation levels don't help</td></tr>
    <tr><td nowrap><code>BA-25</code></td><td><a href="#ba-25">Hot Accounts</a></td><td>Why every payment wants the same row, and how to split it</td></tr>
    <!-- Proof -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Proof</h3>
    <h8>Every night</h8></td>
    <td nowrap><code>PR-26</code></td><td><a href="#pr-26">Trial Balance</a></td><td>Which check finds which mistake, and what zero can't see</td></tr>
    <tr><td nowrap><code>PR-27</code></td><td><a href="#pr-27">Bank Statement Line</a></td><td>The bank's own record of our 64.90, tag by tag</td></tr>
    <tr><td nowrap><code>PR-28</code></td><td><a href="#pr-28">Period Close</a></td><td>How a month is frozen while its last lines still arrive</td></tr>
    <!-- Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Scale</h3>
    <h8>Years of books</h8></td>
    <td nowrap><code>SC-29</code></td><td><a href="#sc-29">Partitioning & Archival</a></td><td>Size, monthly tables and what may move to cheap storage</td></tr>
    <tr><td nowrap><code>SC-30</code></td><td><a href="#sc-30">Cross-Shard Transfers</a></td><td>What to do when the two sides lie on two different databases</td></tr>
    <tr><td nowrap><code>SC-31</code></td><td><a href="#sc-31">Ledger Databases</a></td><td>What Stripe, Square, Uber and TigerBeetle built, and what each had to solve</td></tr>
    <tr><td nowrap><code>SC-32</code></td><td><a href="#sc-32">Ledger Migration</a></td><td>How to move from a balance column to entries without stopping</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>When the lists don't agree</h8></td>
    <td nowrap><code>RC-33</code></td><td><a href="#rc-33">Synapse, 2024</a></td><td>Two lists of the same money, and up to 96 million dollars between them</td></tr>
    <tr><td nowrap><code>RC-34</code></td><td><a href="#rc-34">FTX, 2019 to 2022</a></td><td>One customer who was allowed to go below zero</td></tr>
    <tr><td nowrap><code>RC-35</code></td><td><a href="#rc-35">Post Office Horizon, 2010 and 2015</a></td><td>A difference that disappeared on one side only, and 8,000 pounds sent four times</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five small files</h8></td>
    <td nowrap><code>BY-36</code></td><td><a href="#by-36">Two Envelopes per Line</a></td><td>Step 1: a list whose balances are sums</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Refusals & Reversals</a></td><td>Steps 2 and 3: what doesn't add up, what came twice, and how a mistake is repaired</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Holds</a></td><td>Step 4: money that's promised can't be promised again</td></tr>
    <tr><td nowrap><code>BY-39</code></td><td><a href="#by-39">Break It: a Forged Row</a></td><td>Step 5: an evening check that finds the day on which somebody changed the past</td></tr>
    <tr><td nowrap><code>BY-40</code></td><td><a href="#by-40">Exercises</a></td><td>Four tasks, from one line to two currencies, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look things up</h8></td>
    <td nowrap><code>RF-41</code></td><td><a href="#rf-41">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Entry Patterns</a></td><td>Thirteen events of a platform and their entries</td></tr>
    <tr><td nowrap><code>RF-43</code></td><td><a href="#rf-43">Glossary</a></td><td>Terms with their place at the camp</td></tr>
    <tr><td nowrap><code>RF-44</code></td><td><a href="#rf-44">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A summer camp, a metal box and a few envelopes. No computer needed.

<a id="id-01"></a>
## `ID-01` Camp Cash Box
<!-- The Idea | Twenty euros are missing | How a number that's rubbed out takes its reason with it -->
Nora leads a summer camp for 24 children. Emil cooks, Lotte plans the trips. The camp's money lies in a metal box, in envelopes: one for food, one for trips. On each envelope stands in pencil how much is in it. Whoever takes money rubs out the number and writes the new one.

![Two old metal cash boxes with handles and clasps, one white and one blue, stacked on a patterned cloth](./figures/cash-boxes.jpg)
*Figure 1: A cash box holds notes. It doesn't know where they came from or whose they are. Photo: Jay Superthato, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:A_display_of_Petty_Cash_Box-Lebokoso_la_madi.jpg). Scaled down.*

In the first year the rule works for a week. Then comes this Monday. Emil needs 60 for vegetables. Lotte moves 20 from Food to Trips, because the ferry will cost more than planned. The food envelope says 200:

![Four pictures of the food envelope. At ten Emil reads 200 and takes 60. At eleven Lotte takes 20, rubs out 200 and writes 180. At twelve Emil rubs out 180 and writes 140. In the evening the envelope says 140 and holds 120, and Nora misses 20](./figures/year-one.svg)
*Figure 2: Nobody stole anything and nobody was careless with a sum. Emil's number was right at ten o'clock, and at twelve he wrote it over Lotte's.*

Each of the two did correct arithmetic. Emil had read 200 before he left, so for him 200 - 60 = 140 was the truth. The envelope holds 200 - 60 - 20 = 120.

What makes the evening so unpleasant isn't the 20 euros. It's that the envelope can't help Nora. It says 140 and nothing else. The number that Lotte wrote is gone, and with it every hint of who took what, when, and what for. The 20 could be missing since eleven o'clock or since last Tuesday.

<a id="id-02"></a>
## `ID-02` Two Envelopes per Line
<!-- The Idea |  | How a list on which nothing is rubbed out finds the missing 20 -->
In the second year Nora makes three rules.

1. **Nobody writes on an envelope.** There's one list, and whoever moves money writes a new line at its end.
2. **Each line names two envelopes**, or more: where the money left, with a minus, and where it went, with a plus. The numbers of a line add up to zero, because money doesn't appear and doesn't vanish. It only moves. Every movement is written down twice, once where the money left and once where it arrived, so this is called **double-entry** bookkeeping.
3. **Nothing is ever rubbed out.** A wrong line gets an opposite line, and then the right one.

"But when Emil buys vegetables, the money is gone!" No, it changed its shape. Emil comes back with a receipt over 60, and the receipt goes into an envelope of its own, called "Spent".

![Three pictures. Lotte writes a line: Food minus 20, Trips plus 20, sum zero. Emil writes a line: Food minus 60, Spent plus 60, sum zero. In the evening Nora adds up the lines for Food, 200 minus 20 minus 60, and gets 120, which is what the envelope holds](./figures/year-two.svg)
*Figure 3: The same Monday with a list. Emil and Lotte each add a line, and neither can destroy the line of the other. The number for Food is the sum of its lines.*

Now a mistake can show itself in two ways:

- **The line doesn't add up.** Lotte writes "Food -20, Trips +12" in a hurry. That makes -8 and not zero. She sees it at once, with the pencil still in her hand.
- **The line adds up, and the envelope says no.** On Tuesday Emil buys bread and milk for 65 and writes "Food -56, Spent +56". The line is zero, and still wrong. In the evening the list says 120 - 56 = 64 for food, and Nora counts 55. She goes through the lines of the day, takes the receipts from the envelope, and finds one over 65.

Emil doesn't rub out the 56. He writes two more lines. Four lines were on the list before him, two from the first day, when the parents' money came in, and Monday's two, so his wrong one is line 5:

| Line | What | Food | Spent | Sum of the line |
|---:|---|---:|---:|---:|
| 5 | Emil: bread and milk | -56 | +56 | 0 |
| 6 | opposite of line 5 | +56 | -56 | 0 |
| 7 | Emil: bread and milk, 65 | -65 | +65 | 0 |

Food is now 120 - 65 = 55, as in the envelope. And anybody who reads the list next month sees what happened: a mistake, its repair, and the day of both.

<a id="id-03"></a>
## `ID-03` Other People's Money
<!-- The Idea |  | Why 480 euros can lie in your box and not be yours -->
On the first day every child brings a deposit of 20 euros. It goes back on Saturday if nothing was broken. That's 24 × 20 = 480 euros, and they lie in the box in an envelope called "Deposits".

On Thursday the food money runs low. There are 480 euros in the box! Can Emil buy meat with them? No. The money is **in** the camp's box, and it isn't **the camp's**.

So Nora adds a second kind of envelope. It holds no notes, only a slip of paper: "480 belong to the parents". The first kind says **where the money is**, or where it went. The second kind says **whose it is**, or who paid it. When a deposit comes in, one line touches both kinds: Deposits +480, Belongs to the parents -480. The minus isn't bad news. It means: this much we have to answer for.

The money for food and trips has a slip too. Before the camp the parents paid 350 for it: 200 went into Food and 150 into Trips, and the slip says "350 paid for the camp". That's one line too: Food +200, Trips +150, Paid for the camp -350. This money may be spent. On Monday Lotte's 20 left 180 in Food and made 170 in Trips, and Emil's 60 went from Food to Spent.

![Two columns of the same height. On the left where the money is: Food 120, Trips 170, Spent 60 and Deposits 480, together 830. On the right whose it is: 480 belong to the parents, 350 were paid for the camp, together 830](./figures/two-sides.svg)
*Figure 4: Monday evening. Every euro is counted twice, once by where it is and once by whose it is. Both columns are 830 high, and they have to be, because each line added the same on both sides or moved something within one.*

This is the oldest trick of bookkeeping, and it gives Nora her evening check. She adds up all envelopes of both kinds, the slips with their minus, and gets zero: 120 + 170 + 60 + 480 - 480 - 350 = 0. If she doesn't, a line is broken. Then she counts the notes, because only the notes know what really happened.

<a id="id-04"></a>
## `ID-04` Account Balance on a Phone
<!-- The Idea |  | Where you used a ledger today, and the words that the page needs -->
Your bank's app shows a number, and below it a list: bread, salary, rent. The list isn't there to decorate the number. The list is the account, and the number is its sum.

A shop on the internet has the same trouble as the camp, only faster. You buy a teapot, two mugs and a tin of tea for 129.90 euros. A payment company takes your money, keeps a small fee, and owes the rest to the shop. For a few days that money lies in the company's bank account and isn't the company's. Next week you send the teapot back, and 65.00 euros have to find the way home.

```mermaid
flowchart LR
    B["You pay 129.90<br/>(money comes in)"] --> P["The payment company's<br/>bank account<br/>(the box)"]
    P -.->|"125.83 of it"| S["belongs to the shop<br/>(slip: belongs to<br/>the parents)"]
    P -.->|"4.07 of it"| F["the company's fee<br/>(slip: paid for the camp)"]
```
*Figure 5: The money lies in one place and has two owners. The solid arrow is money that moves, the dotted ones say whose it is. The shop is in the place of the parents: its money lies in a box that isn't its own.*

| Word on this page | At the camp | In a computer |
|---|---|---|
| **Account** | an envelope, of either kind | a name with a balance. It says where money is or whose it is |
| **Entry** | one side of a line: "Food -20" | one amount on one account |
| **Transaction** | a whole line, with two sides or more | entries that are written together and add up to zero |
| **Ledger** | the list | all transactions in order. Nothing in it is ever changed |
| **Balance** | how much an envelope should hold | the sum of all entries of an account |
| **Liability** | the slip "belongs to the parents" | money that we owe to somebody |
| **Reversal** | the opposite line | a transaction that undoes an earlier one, without deleting it |
| **Reconciliation** | counting the notes in the evening | comparing the ledger with somebody else's list, such as the bank's |

**Where the picture stops being true.** The camp's envelopes hold real notes, so Nora can count them. An account in a computer holds nothing. It's a claim about money that lies in a bank, and to check it you have to ask the bank. And three people share the camp's box, while in a payment company hundreds of programs write at the same moment.

**Where you've met it**

- **A bank statement**: every line has a date and a reason, and a mistake of the bank is corrected with another line.
- **Splitting costs on a holiday**: "Ana paid 40 for all four of us" is one plus and several minuses, and all friends together are always at zero.
- **A gift card**: the shop has your money, and until you buy something it isn't the shop's.

**In one breath.** When people rub out a number and write a new one, mistakes leave no trace, so a ledger keeps a list of movements on which nothing is erased. Each movement names where money left and where it went, so its numbers add up to zero, and a forgotten side shows at once. Some envelopes say where the money is and others say whose it is, and that's how you know that 480 euros in your box can belong to somebody else.

Nora has seven lines after two days, and one pencil. How do you keep such a list when two million payments arrive every day, from hundreds of programs that all want to write at once?

# Level 2: How it works
The camp is now Orchard, a fictional company that takes payments for many online shops. The box is Orchard's bank account. The parents are the shops, whose money lies there until it's paid out. Nora's list is a database, a program that keeps tables on a disk and lets many other programs read and write them.

| Word | In plain words |
|---|---|
| **Table**, **row**, **column** | a list with fixed columns, and one line in it |
| **SQL** | the language in which programs talk to a database. `INSERT` adds a row, `SELECT` reads, `UPDATE` changes |
| **Key** | a value that names one row. The **primary key** is the main one of a table. A **unique** key can't appear twice: the database refuses the second row |
| **Index** | a sorted list next to a table, like the one at the end of a book. With it the database finds a row, or a key that exists already, without reading everything |
| **Trigger** | a small function that the database starts by itself when a table changes |
| **Debit**, **credit** | the left and the right column of the books. On this page a debit is stored with a plus and a credit with a minus. `AM-06` says why they exist |
| **Queue** | a waiting line for messages between programs. After a failure it may deliver one twice |
| **Database transaction** | several changes that are saved together or not at all. Its successful end is the **commit**. Don't confuse it with a transaction of the ledger, although one usually writes the other |
| **Lock** | while one program changes a row, others that want to change it wait until its commit |
| **Capture** | the moment at which a card payment is really taken |
| **Payout** | the transfer that sends a shop its money |
| **Dispute** | a buyer tells the bank "I want this money back", and the bank takes it first and asks later |
| **Cent** | all amounts are stored in the smallest unit, as whole numbers: 129.90 euros are `12990` |

![Orchard's parts. The payment service sends a transaction to the ledger service, which writes accounts, transactions and entries into one database. A nightly check reads the entries and the bank's statement](./figures/parts.svg)
*Figure 6: Only the ledger service writes to the books, and it has no function that changes an old entry. The nightly check reads both our list and the bank's.*

The way of one payment through these parts:

1. The buyer pays 129.90. The payment service hears from the card network that the capture worked.
2. It sends the ledger service one transaction: three entries, a date, and a key that names the event.
3. The ledger service checks that the entries add up to zero and that the key is new.
4. In one database transaction it writes the transaction, the three entries and the new balances.
5. At night a check adds up everything again, and compares the account "bank" with the statement that the bank sends.

## Reference ledger
| Parameter | Value | Origin |
|---|---|---|
| Payments | 2,000,000 a day = 23/s on average, about 58/s in the busiest hours | set, calc: 23 × 2.5 |
| Entries | 3 per payment = 6,000,000 a day = 2.19 billion a year | set, calc |
| Fee | 2.9 % + 0.30 EUR, not given back on a refund | set |
| Shops | 500,000, each with one account per currency | set |
| Sign | **positive is a debit, negative is a credit**, so "balanced" means "the sum is 0" | set |
| Example | payment `pay_3K8D2WQ7`: 129.90 EUR come in on 14 March 2026, 4.07 are the fee, 125.83 belong to the shop. On 20 March 65.00 go back, and a clerk types 56.00 first | set, calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="am-05"></a>
## `AM-05` Balanced Entries
<!-- Accounting Model | Two sides | How 129.90 are written as three entries that add up to zero -->
A line on Nora's list named two envelopes. A payment names three accounts, because its money has two owners. All three entries are written together, or none of them.

| Account | Kind of envelope | Debit | Credit | Stored |
|---|---|---:|---:|---:|
| Card clearing: the card network owes us | where it is | 129.90 | | 12990 |
| Owed to shop: we owe the shop | whose it is | | 125.83 | -12583 |
| Fee revenue: we earned it | whose it is | | 4.07 | -407 |
| Sum | | 129.90 | 129.90 | **0** |

The fee is 129.90 × 0.029 + 0.30 = 4.0671, rounded to 4.07, and 129.90 - 4.07 = 125.83 (**calc**).

![Two columns of the same height. The left one is card clearing, 129.90. The right one consists of owed to shop, 125.83, and a thin piece on top, fee revenue 4.07](./figures/capture.svg)
*Figure 7: The same picture as at the camp. The left column says where the money is, the right one whose it is, and a thin slice of it is Orchard's.*

- **What it buys**: 129.90 = 125.83 + 4.07 is checked at the moment of writing. A forgotten fee or a cent lost in rounding isn't a wrong number that somebody may find later. It's a refused transaction.
- **What it doesn't buy**: 56.00 in place of 65.00 on both sides adds up to zero too, like Emil's bread. `PR-26` shows which check finds what.
- **How many entries**: at least two. A payment with fee and tax has four, a salary run thousands. The rule stays the same.

Sources: [[2]](#r2)[[1]](#r1)

<a id="am-06"></a>
## `AM-06` Debits & Credits
<!-- Accounting Model |  | Why your bank says credit when it owes you more -->
Forget "debit is bad, credit is good". The two words only name the left and the right column of the books. Which one makes an account grow depends on its kind: accounts that say where money is grow on the left, and accounts that say whose it is grow on the right.

| Kind of account | At the camp | At Orchard | Grows with | Normal sign here |
|---|---|---|---|---:|
| **Asset**: what we own or are owed | notes in the envelopes | bank, card clearing | debit | + |
| **Expense**: what we used up | receipts in "Spent" | bank charges, losses | debit | + |
| **Liability**: what we owe | belongs to the parents | owed to shop | credit | - |
| **Revenue**: what we earned | paid for the camp | fee revenue | credit | - |

One question finds the kind of an account: **does it say where money is and what it became, or does it say whose it is and who paid it?** The first kind grows with a debit, the second with a credit. What makes an account smaller stands on its other side.

**Why your bank confuses you.** You bring 100 euros to your bank, and it says "we credited your account". In your own books the 100 are an asset, so for you it's a debit. The bank speaks of its books. There your account is a debt of the bank, and debts grow with a credit:

| 100.00 paid in | Your books | The bank's books |
|---|---|---|
| Debit | money at the bank +100.00 | cash in the vault +100.00 |
| Credit | cash in my pocket -100.00 | owed to you -100.00 |

The same event stands in two books, and what is an asset in one is a liability in the other. That's why the bank's statement has the opposite sign of your own account "bank", and why code that reads it has to turn the sign once (`PR-27`).

Square's ledger uses the same signs as this page: the more negative a book, the more value Square owes, just like the -125.83 of "owed to shop". TigerBeetle, a database for ledgers, has no negative numbers and keeps two growing totals per account, debits and credits. Whichever you choose, show people words, such as "we owe you 125.83", and keep the sign inside.

Sources: [[2]](#r2)[[4]](#r4)

<a id="am-07"></a>
## `AM-07` Chart of Accounts
<!-- Accounting Model |  | Which envelopes a platform needs, and why the bank is one of them -->
The camp had six envelopes. The list of all accounts of a company is its **chart of accounts**, and a platform needs few kinds, some of them with one account per shop and currency.

| Question | Accounts | How many |
|---|---|---|
| Where is it? | bank (own money), bank (shops' money), card clearing | one per bank account and provider |
| Whose is it? | owed to shop, payouts in transit, reserve held back, tax to pay, unknown receipts | one per shop, or one |
| What did we earn or lose? | fee revenue, provider costs, dispute losses, exchange differences | one per product and country |

- **Unknown receipts** keeps you honest. Money whose owner isn't known yet is a debt, not revenue.
- **The account "bank" is our claim about the bank**, not the bank. Only a comparison tells whether the claim is true.
- **Open an account when somebody will ask for its balance.** If the question is only "how much of it was for mugs", a column on the entry is enough.

500,000 shops with accounts in 2 currencies make 1,000,000 accounts, and everything else together stays under 100 (**calc**, two currencies are **set**).

<a id="am-08"></a>
## `AM-08` Clearing Accounts
<!-- Accounting Model |  | How an account that should be empty shows what's still missing -->
A buyer pays today, and the card network sends the money days later. Between the two events the money is neither at the bank nor lost. A **clearing account** stands in between, like a hallway: the first event walks in, the second walks out, and whoever still stands there after ten days is a question.

![A step line of the card clearing account in March 2026. It rises to 129.90 on the 14th, on the 20th it falls to 73.90, goes back to 129.90 and falls to 64.90, and on the 23rd it reaches zero](./figures/clearing.svg)
*Figure 8: The clearing account of one payment. It rises with the capture, falls with the refund, and is empty when the bank has the money. The spike on 20 March is the typing error and its repair. Balances from books.py.*

The question isn't "is it zero", because new payments walk in all day. The question is "which single payment has been in it for more than 10 days without a movement" (**set**):

```sql
SELECT payment, sum(amount) AS open, max(effective_date) AS last_movement
FROM   clearing_entries                    -- entries of the clearing account with their payment
GROUP  BY payment
HAVING sum(amount) <> 0 AND max(effective_date) < current_date - 10;
```

`GROUP BY payment` puts the entries of each payment on a pile of their own, and `sum` adds up each pile. `HAVING` then keeps only the piles that aren't zero and whose last entry is from more than 10 days before today (`current_date`). Our 129.90 never stands still for longer than 6 days, from 14 to 20 March, so it isn't on the list.

**Each entry on this account has to know its payment.** The bank sends one amount for all payments of a day. It's booked as one debit on "bank" and one credit per payment on the clearing account, taken from the card network's detailed report, each with the payment's number in a column of its own. (The small tables of `LS-12` leave that column out, because this page follows one payment.) A single credit for the whole day would leave every payment open forever.

Stripe runs its books on this idea. Its picture is water in pipes: at rest the reservoirs are full and the pipes between them are empty, and water that's stuck in a pipe is a problem. A payment that's booked under a wrong name shows itself too. Then **two** clearing accounts aren't empty: one waits for money that never comes, and the other has money that nobody asked for.

Sources: [[1]](#r1)

<a id="mf-09"></a>
## `MF-09` Sale, Fee, Refund & Dispute
<!-- Money Flows | The books of a teapot | Every entry of one payment over four months -->
Eight things happen to the 129.90 in four months. Each is a line on Orchard's list, and after each line all accounts together are at zero. The database adds up the entries after every step:

```text
$ python3 books.py story
 # date       event                             clearing    bank   fees     shop  sum
 1 2026-03-14 capture                             129.90       0  -4.07  -125.83    0
 2 2026-03-20 refund/1                             73.90       0  -4.07   -69.83    0
 3 2026-03-20 refund/1/reversal                   129.90       0  -4.07  -125.83    0
 4 2026-03-20 refund/1/corrected                   64.90       0  -4.07   -60.83    0
 5 2026-03-23 statement/2026-03-23/1                   0   64.90  -4.07   -60.83    0
 6 2026-03-31 payout/817                               0    4.07  -4.07        0    0
 7 2026-05-11 dispute/1                                0  -10.93  -4.07    15.00    0
 8 2026-06-22 dispute/1/won                            0    4.07  -4.07        0    0
```

| # | What happened | Entries (debit / credit) |
|---:|---|---|
| 1 | The buyer pays | clearing 129.90 / shop 125.83, fees 4.07 |
| 2 | Refund for the teapot, typed wrong | shop 56.00 / clearing 56.00 |
| 3 | Opposite of 2 | clearing 56.00 / shop 56.00 |
| 4 | Refund, typed right | shop 65.00 / clearing 65.00 |
| 5 | The card network pays the rest | bank 64.90 / clearing 64.90 |
| 6 | Payout to the shop | shop 60.83 / bank 60.83 |
| 7 | The buyer disputes the 15.00 for the tea | shop 15.00 / bank 15.00 |
| 8 | The shop wins the dispute | bank 15.00 / shop 15.00 |

- **After line 6** the bank holds 4.07 and the fees are 4.07. That's Orchard's whole business in one line.
- **After line 7** the shop's sign turns. Minus meant "we owe the shop". Plus means that the shop owes Orchard 15.00, because its money was already paid out. The bank shows -10.93, which in a real company means that 10.93 of this dispute were paid with money from somewhere else. The ledger shows this risk in the same second.
- **After line 2** everything adds up, and one number is wrong by 9.00. Swapping two neighboring digits always changes a number by a multiple of 9: here 65 - 56 = (6 × 10 + 5) - (5 × 10 + 6) = 9 × (6 - 5). So a difference that 9 divides is a hint to look for swapped digits.

Orchard's own costs are left out here: the card network's share and the fee for the dispute would be two more entries each.

Sources: **calc**, output of [books.py](books.py). Dates and events are set.

<a id="mf-10"></a>
## `MF-10` Payouts
<!-- Money Flows |  | How a debt to a shop becomes a transfer that can still fail -->
One family wants its 20 euros tonight. Nora writes that on the list now. The notes are still in the box, but they're promised, and nobody can promise them a second time. A bank transfer takes hours or days, and a bank can refuse it days later. So a payout goes through an account of its own, "in transit", and the line 6 above is really two. "In transit" is a debt like "owed to shop": Orchard still owes the 60.83, only no longer to the shop's free balance, but to a transfer that's under way.

```mermaid
stateDiagram-v2
    state "Owed to shop<br/>60.83" as Owed
    state "In transit<br/>60.83" as Transit
    state "Paid<br/>bank -60.83" as Paid
    [*] --> Owed
    Owed --> Transit: 1. payout created
    Transit --> Paid: 3a. bank confirms
    Transit --> Owed: 3b. bank refuses
    Paid --> Owed: 4. the money comes back
```
*Figure 9: The debt is in exactly one state at each moment, and each arrow is a balanced transaction.*

| Step | Debit | Credit | If Orchard stops here |
|---|---|---|---|
| 1. Payout created, if the shop has enough (`BA-24`) | owed to shop 60.83 | in transit 60.83 | the shop can't withdraw it a second time |
| 2. Order to the bank with the key `payout/817` | | | sent again with the same key |
| 3a. The bank confirms | in transit 60.83 | bank 60.83 | done, unless step 4 comes |
| 3b. The bank refuses | in transit 60.83 | owed to shop 60.83 | the debt is back, and the shop is told |
| 4. The money comes back days later, for example because the shop's bank account is closed | bank 60.83 | owed to shop 60.83 | the debt is back. The key is `payout/817/return` |

**"Paid" isn't always the end.** Stripe writes about its own payouts that one may be shown as paid first and change to failed within 5 business days, because the shop's bank sends the money back [[25]](#r25). Our side hears of it through the bank's statement.

**Books first, bank second.** The other order can send money that no book knows about. If Orchard stops after step 1, the worst case is a payout that's late, and it stands in "in transit" until somebody asks. The states in between are the subject of [Payment State Machines](../../../internet-platforms/money-movement/payment-state-machines/README.md).

Sources: [[25]](#r25), **calc**, amounts from `MF-09`.

<a id="mf-11"></a>
## `MF-11` Multi-Currency Entries
<!-- Money Flows |  | Why each currency has to add up to zero alone -->
Euros and dollars can't be added, no more than euros and apples. So a conversion isn't one line from an EUR account to a USD account. It's two balanced halves with an account called "exchange position" between them. The shop's 125.83 EUR become dollars at 1.1000 (**set**):

| Account | EUR | USD |
|---|---:|---:|
| Owed to shop, EUR | +125.83 | |
| Exchange position, EUR | -125.83 | |
| Exchange position, USD | | +138.41 |
| Owed to shop, USD | | -138.41 |
| Sum | 0 | 0 |

The exchange position shows what Orchard has promised and not yet swapped: it owes 138.41 dollars and has kept 125.83 euros for them. If the dollar gets more expensive tonight, this is the account that loses. The rate is stored with the transaction, because 125.83 × 1.1000 = 138.413 (**calc**), and what happens to the 0.3 of a cent is a decision about rounding. Rates and margins are in [Currency Conversion](../../../internet-platforms/money-movement/currency-conversion/README.md).

<a id="ls-12"></a>
## `LS-12` Accounts, Transactions & Entries
<!-- Ledger in Software | Three tables and a door | The columns of Nora's list, and the keys that keep it honest -->
Nora's list becomes three tables: the envelopes, the lines, and the sides of each line.

```mermaid
erDiagram
    ACCOUNT ||--o{ ENTRY : "is moved by"
    TXN ||--|{ ENTRY : "has two or more"
    ACCOUNT {
        bigint id PK
        text name
        char currency
        bigint balance "kept ready"
        bigint max_balance "limit, often empty"
    }
    TXN {
        bigint id PK
        text business_key UK "names the event"
        date effective_date "it happened"
        timestamptz posted_at "it was written"
        bigint reverses "a wrong txn"
    }
    ENTRY {
        bigint txn_id PK
        smallint line PK
        bigint account_id FK
        char currency FK "as the account"
        bigint amount "plus or minus"
    }
```
*Figure 10: An entry belongs to one account and one transaction. The balance in the account row is only a copy of the sum, kept ready for reading.*

```sql
CREATE TABLE account (id bigint PRIMARY KEY, name text NOT NULL, currency char(3) NOT NULL,
  balance bigint NOT NULL DEFAULT 0, max_balance bigint,   -- 0: this debt may not become a claim
  CHECK (balance <= max_balance), UNIQUE (id, currency));
CREATE TABLE txn (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  business_key text NOT NULL UNIQUE,                       -- 'pay_3K8D2WQ7/capture'
  effective_date date NOT NULL, posted_at timestamptz NOT NULL DEFAULT now(),
  reverses bigint UNIQUE REFERENCES txn);                  -- a mistake is reversed once
CREATE TABLE entry (txn_id bigint NOT NULL REFERENCES txn, line smallint NOT NULL,
  account_id bigint NOT NULL, currency char(3) NOT NULL, amount bigint NOT NULL CHECK (amount <> 0),
  PRIMARY KEY (txn_id, line),
  FOREIGN KEY (account_id, currency) REFERENCES account (id, currency));
```

Read it as three lists with their columns. `bigint` is a whole number of up to 19 digits, `text` and `char(3)` are letters, `timestamptz` is a moment in time. `NOT NULL` means that the column may not stay empty, `GENERATED ... AS IDENTITY` lets the database count 1, 2, 3 by itself, `REFERENCES` means that the other row has to exist, and `CHECK` is a condition that's tested on each write. Three details do most of the work:

- **`business_key` is unique.** The same event can't be written twice (`LS-15`).
- **The currency stands in the entry and in its reference to the account**, so nobody can book dollars on an account in euros.
- **`max_balance` is empty for most accounts**, and then the check lets everything pass. It's 0 where a debt may never turn around: such a balance can be -125.83 or 0, and never +15.00. The check sees only this stored balance, not the entries (`BA-24`).

That the entries of a line add up to zero isn't in these three tables, because a `CHECK` sees one row at a time. The database tests it with a trigger, shown in `EN-20`. The complete file is [schema.sql](schema.sql). All output on this page comes from it.

Sources: **calc**, run on PostgreSQL 17.

<a id="ls-13"></a>
## `LS-13` Ledger API
<!-- Ledger in Software |  | What a program sends to the ledger, and the three ways it can be refused -->
Nobody but the ledger service touches the tables. Other programs send it a whole line, never half of one. This is step 2 of the way through the parts, as a request over HTTP, the language of the web. `POST` means "take this and create something". The answer begins with a number: 2xx says that it worked, 4xx that something is wrong with the request.

```http
POST /v1/ledger/transactions HTTP/1.1
Host: ledger.orchard.example
Content-Type: application/json

{"key": "pay_3K8D2WQ7/capture",
 "effective_date": "2026-03-14",
 "entries": [
   {"account": "card_clearing",        "currency": "EUR", "amount": 12990},
   {"account": "shop/acct_5H8T2LWC",   "currency": "EUR", "amount": -12583},
   {"account": "fee_revenue",          "currency": "EUR", "amount": -407}]}
```

```http
HTTP/1.1 201 Created
Content-Type: application/json

{"id": 1, "key": "pay_3K8D2WQ7/capture", "posted_at": "2026-03-14T09:26:54Z"}
```

| Answer | When | What the caller does |
|---|---|---|
| `201 Created` | written | goes on |
| `201 Created` with the old transaction and `Idempotent-Replayed: true` | the key exists with the same entries | goes on, it was a repeat |
| `422 Unprocessable Content`, `key-reused` | the key exists with **other** entries | stops and calls a person: two programs disagree about one event |
| `422 Unprocessable Content`, `not-balanced` | the entries don't add up to zero | repairs its request. Sending it again changes nothing |
| `422 Unprocessable Content`, `not-enough` | the shop's money isn't enough for a payout | makes no payout. Tomorrow the answer can be another one |

The word after the number stands in the body of the answer. `Idempotent-Replayed` says "you had this already, here is the old answer again". Status, header and `key-reused` are the same as on the page [Idempotency](../idempotency/README.md), whose subject is how to repeat a request without doing the thing twice.

What the interface doesn't have matters as much: no `PUT`, no `PATCH`, no `DELETE`. There's only `POST /v1/ledger/transactions/1/reversal`. The API is Orchard's (**set**), and those of real ledger databases look alike: TigerBeetle has `create_transfers` and no call that edits one.

Sources: [[4]](#r4)[[9]](#r9)

<a id="ls-14"></a>
## `LS-14` Immutable Entries & Reversals
<!-- Ledger in Software |  | How a mistake is corrected without touching a row -->
The clerk typed 56.00 for the teapot's 65.00, the same slip as Emil's. Nobody edits that row, because a report, a payout or an e-mail to the shop may already rest on it. A second transaction undoes the first, and a third says what should have been.

| Transaction | Owed to shop | Card clearing | Sum | Shop's balance after it |
|---|---:|---:|---:|---:|
| 2: refund, wrong | +56.00 | -56.00 | 0 | -69.83 |
| 3: reversal of 2 | -56.00 | +56.00 | 0 | -125.83 |
| 4: refund, right | +65.00 | -65.00 | 0 | -60.83 |

- **Why not one entry of 9.00?** It gives the same balance, but then no line shows the refund of 65.00 that really happened. With reversal and new booking, each line belongs to a document.
- **Reversed once.** The column `reverses` is unique, so two clerks who find the same mistake can't undo it twice.
- **Enforced by rights.** Each program signs in to the database with a name, and for each name the database keeps a list of what it may do with which table. On `txn` and `entry` the application may read and insert, nothing else. On `account` it may also change the column `balance`, and the nightly check watches that one. The right to insert would still allow two more entries on an old line, so a second trigger refuses those (`EN-20`). Against somebody with more rights only a second copy helps, or a checksum: a short number computed from every letter and digit of a line and from the checksum of the line before. Change one digit, and this number and all later ones come out different: [Audit Trails](../audit-trails/README.md).

Real attempts on the reference database, and what it answered:

```text
$ python3 books.py errors
a fee of 4.06 in place of 4.07
    ERROR:  transaction 4 is off by 1 EUR
the same capture again
    ERROR:  duplicate key value violates unique constraint "txn_business_key_key"
the same mistake reversed again
    ERROR:  duplicate key value violates unique constraint "txn_reverses_key"
a USD entry on a EUR account
    ERROR:  insert or update on table "entry" violates foreign key constraint "entry_account_id_currency_fkey"
two more entries on an old line
    ERROR:  transaction 1 is finished, entries come only with a new one
the application edits a row
    ERROR:  permission denied for table entry
entries afterwards: 7, sum 0
```

"Off by 1 EUR" means 1 cent here, because the database counts in cents. A real service translates such messages before a person sees them.

Sources: [[1]](#r1)[[2]](#r2), **calc**: output of [books.py](books.py).

<a id="ls-15"></a>
## `LS-15` Duplicate Posting Prevention
<!-- Ledger in Software |  | How a name for each event keeps a repeat out of the books -->
The message "payment captured" can reach the ledger twice: the sender got no answer and tried again, a queue delivered it twice, or somebody ran a repair script. A second line would add up to zero just as well as the first. So each line carries a key, and the key **names the event, not the message**: `pay_3K8D2WQ7/capture`. Whatever way the event comes, it brings the same key, and the unique index refuses the second one.

| Good key | Why | Bad key | Why |
|---|---|---|---|
| `pay_3K8D2WQ7/refund/1` | there can be a second refund, and it's another event | `pay_3K8D2WQ7/refund` | blocks the second refund |
| `statement/2026-03-23/1` | the bank's own name for the line (`PR-27`) | a random number for each try | the repeat has another number |
| `payout/817` | exists before the bank is called | amount and date | two mugs on one day are two sales |

If the key exists, compare the amounts: equal means done, different means alarm. How to answer the repeat, and what to do when the first try is still running, is the subject of [Idempotency](../idempotency/README.md).

Sources: **calc**, the refused line is "the same capture again" in `LS-14`. A key of 20 characters costs about 51 bytes in the index (`SC-29`), so 730 million a year take 37 GB (**calc**).

<a id="ls-16"></a>
## `LS-16` Pending & Available Balances
<!-- Ledger in Software |  | Why a shop has 500 EUR and can withdraw 380 -->
Lotte wants to rent a boat for up to 100 euros on Tuesday. The notes are still in the envelope on Monday, but they're promised. In a ledger this is a **reservation** (also called a hold): it doesn't move the balance, it makes a part of it unavailable.

| | EUR |
|---|---:|
| Posted: owed to the shop | 500.00 |
| Captured, not yet received from the bank | -80.00 |
| Promised for a refund that's still being checked | -40.00 |
| **Available** | **380.00** |

A reservation has an owner, an amount and an end, and it ends in one of three ways: posted (with the real amount, 95 for the boat), voided, or expired. TigerBeetle, the ledger database of `AM-06`, has this built in. A movement that's only promised is called *pending* there, and one that counts is *posted*. Each account has separate totals for the two. The hold that a hotel puts on your card is the same idea at the bank: [Authorization, Capture & Settlement](../../../internet-platforms/card-payments/authorization-capture-settlement/README.md).

**Which number to show?** Both, with words. "500.00, of which 380.00 can be paid out now" saves the support team a call.

Sources: [[5]](#r5), amounts are **set**. A payout needs no row in this table: `MF-10` takes it out of the posted balance at once. How the database refuses more than the 380.00 is in `BA-24`.

<a id="ls-17"></a>
## `LS-17` Balance Column, History or Ledger
<!-- Ledger in Software |  | When a plain number is enough, and what a ledger costs -->
Not everything that counts needs a ledger. A game that gives points can live with the envelope and its pencil. The question is who may ask "why", and what a wrong number costs.

| Design | Answers | Can't answer | Take it when |
|---|---|---|---|
| One column `balance` | how much | why, since when, whose | loss is harmless: points, likes, stock of cheap things |
| Column + history table | how much, and what changed it | where the other side went. A forgotten side shows nowhere | one kind of account, nobody else's money |
| Double-entry ledger in your own database | how much, why, whose, and whether it's complete | what the bank thinks | you hold or move money for others |
| Ledger database or service | the same | the same | one account gets thousands of writes per second, or nobody on the team wants to own the rules |

What it costs at Orchard: about 553 bytes per payment (`SC-29`), so 404 GB a year, and one more write for each account whose balance is kept ready (**calc**). The larger cost is discipline. Every program that moves money has to say both sides, and somebody has to read the nightly check.

The usual mistake is to begin with the column and "add the ledger later". It's possible (`SC-32`), but the history before that day is gone.

Sources: **calc**, the columns "take it when" are our judgment.

You now know the parts and the rules. What happens inside when two programs change one shop's balance in the same hundredth of a second, how fast can this be, and what have real ledgers done when it went wrong?

# Level 3: Under the hood
From here on it's about real times, real bytes and real failures. The lines, the shop and the amounts are the ones from above.

| Laboratory | Value |
|---|---|
| Database | PostgreSQL 17, a fresh server for each program ([pg.py](pg.py)), tables from [schema.sql](schema.sql) |
| Machine | Apple M1 Max, macOS. Where commits are timed, each one is flushed to the drive (`wal_sync_method = fsync_writethrough`), which takes about 5 ms on this machine (`BA-25`) and well below 1 ms on a server drive with a protected cache (typ) |
| Isolation level | READ COMMITTED if nothing else is said: each statement sees what was committed before it began |
| Network | the hot-account test waits 0.5 ms before each statement, as if the program ran on another machine (set) |

![A page of handwriting in brown ink, headed Pittsborough, September 1833. Below it names of customers, each marked Dr, with the goods they took on the left and amounts in two columns on the right](./figures/merchant-ledger.jpg)
*Figure 11: The ledger of the merchants Womack and Goodwin in Pittsboro, North Carolina, a page from September 1833. What to look at: the heading "Sundries to Merchandise, Dr." names both sides at once. Many customers owe something now (Dr. is the old sign for debit), and the goods left the shop. Each name has its items and its sum, and below the last one stands the total of the page. New lines come only at the end. The rest of this level is about keeping that property when hundreds of programs write at once. Photo: Cumberland County Public Library, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Pittsboro_Merchant_Business_Ledger_-_DPLA_-_4cbfce8f8f08c14f851ab74af046c082_%28page_258%29.jpg). Scaled down.*

<a id="sm-18"></a>
## `SM-18` Payment in Slow Motion
<!-- Slow Motion | Four months and twenty milliseconds | How four balances move, event by event, and never leave zero -->
Watch four accounts for four months. In each step at least two numbers change, and the sum below them doesn't.

![Slow motion in eight steps. Four boxes, card clearing, bank, fee revenue and owed to shop, change their balances with each event of the payment, while the sum stays zero](./figures/books-slow-motion.svg)
*Figure 12: The life of 129.90 euros. The marked accounts are the ones that this event touches. Balances computed by books.py.*

| Step | Date | Event | At the camp | Clearing | Bank | Fees | Shop | Sum |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | 14 Mar | Capture | money comes in: a slip for the parents, a slip for the camp | 129.90 | 0 | -4.07 | -125.83 | 0 |
| 2 | 20 Mar | Refund, typed 56.00 | Emil writes 56 for 65 | 73.90 | 0 | -4.07 | -69.83 | 0 |
| 3 | 20 Mar | Opposite of step 2 | the opposite line | 129.90 | 0 | -4.07 | -125.83 | 0 |
| 4 | 20 Mar | Refund, 65.00 | the right line | 64.90 | 0 | -4.07 | -60.83 | 0 |
| 5 | 23 Mar | The network pays | the notes are in the box | 0 | 64.90 | -4.07 | -60.83 | 0 |
| 6 | 31 Mar | Payout | the deposit goes home | 0 | 4.07 | -4.07 | 0 | 0 |
| 7 | 11 May | Dispute, 15.00 | money that already went home is asked for again | 0 | -10.93 | -4.07 | 15.00 | 0 |
| 8 | 22 Jun | Dispute won | it comes home a second time | 0 | 4.07 | -4.07 | 0 | 0 |

Look at the shop after steps 1 and 3: -125.83 both times. A balance can't tell you that something happened in between. The entries can, and that's the difference between the two designs in one line.

Sources: **calc**, [books.py](books.py).

<a id="sm-19"></a>
## `SM-19` Lost Update
<!-- Slow Motion |  | The camp's Monday again, inside a database, in twenty milliseconds -->
Now the envelope with the pencil. A shop is owed 200.00. Two servers of Orchard, let's call them Emil and Lotte, work for it at the same moment: Emil's pays out 60.00, Lotte's refunds 20.00. Both use a plain balance column: read it, compute, write the result. One hour of the camp is 10 ms here (**set**).

![Slow motion in eight steps. Emil's server and Lotte's server both read 200.00. Lotte writes 180.00, then Emil writes 140.00 over it. In the second half both write their change instead, Emil waits for Lotte's lock, and the row ends at 120.00](./figures/race-slow-motion.svg)
*Figure 13: First the pencil, then the list. In the first half Emil's server writes a number that was true 20 ms ago. In the second half it writes only its change, and the database puts the two in a line.*

| Time | Server | With the pencil: it writes the number | With the list: it writes the change |
|---:|---|---|---|
| 0 ms | Emil | reads 200.00, asks another system | asks another system |
| 10 ms | Lotte | reads 200.00 | writes 2 entries, `balance = balance + 2000`, holds the lock |
| 11 ms | Lotte | writes 180.00 | |
| 20 ms | Emil | writes 200.00 - 60.00 = **140.00** | writes 2 entries, `balance = balance + 6000`, has to wait |
| 21 ms | Lotte | | commits, the lock is free |
| 21 ms | Emil | | goes on with the new row: 180.00 - 60.00 = **120.00** |

Why plus, if 60.00 go out? What we owe is stored with a minus, here -20000, so paying out adds. The table and the program show the debt without its sign. The same order of events with two real connections to PostgreSQL:

```text
$ python3 race.py
1. Read the number, compute, write the new number
  Emil  reads the stored balance                            200.00
  Lotte reads the stored balance                            200.00
  Lotte writes 200.00 - 20.00                               180.00
  Emil  writes 200.00 - 60.00                               140.00
  stored 140.00, true 120.00: Lotte's 20.00 are gone

2. Write the change, not the number, and keep the entries
  Lotte adds 2 entries, balance = balance + 2000            not committed yet
  Emil  adds 2 entries, balance = balance + 6000            waits for Lotte's lock
  Lotte commits                                             lock is free
  Emil  goes on with the new version of the row, commits    120.00
  stored 120.00, sum of the entries 120.00
```

Why does the second half work? An `UPDATE` that finds the row locked waits for the other commit. Then PostgreSQL reads the row **again**, in its new version, and computes `balance + 6000` from that. The first program had no such chance: its arithmetic was done outside the database, with a number that nobody guarded. And if the balance is ever wrong all the same, the entries still know the truth: 200.00 - 20.00 - 60.00.

The general form of this failure is in [Lost Updates & Write Skew](../../../data-storage/isolation-locking/lost-updates-write-skew/README.md).

Sources: [[6]](#r6), **calc**: output of [race.py](race.py), the times are set.

<a id="en-20"></a>
## `EN-20` Zero-Sum Constraint
<!-- Entries on Disk | A rule over several rows | How the database itself refuses a line that isn't balanced -->
Who checks that a line adds up to zero? If only the program does, the next program forgets it. The database can do it, but not with a `CHECK`: that sees one row, and balance is a property of several. So a **trigger**, a function that the database starts by itself after each `INSERT`, looks at all new rows together:

```sql
CREATE FUNCTION must_balance() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE bad record; BEGIN
  SELECT txn_id, currency, sum(amount) AS rest INTO bad
    FROM new_rows GROUP BY txn_id, currency HAVING sum(amount) <> 0 LIMIT 1;
  IF FOUND THEN RAISE EXCEPTION 'transaction % is off by % %', bad.txn_id, bad.rest, bad.currency; END IF;
  RETURN NULL;
END $$;
CREATE TRIGGER balanced AFTER INSERT ON entry REFERENCING NEW TABLE AS new_rows
  FOR EACH STATEMENT EXECUTE FUNCTION must_balance();
```

- **Consequence**: all entries of a transaction go into one `INSERT`. A trigger that's deferred to the commit allows several statements and pays with one call per row.
- **A finished line stays finished.** Two more entries that add up to zero would pass this test, also if they're hung on a transaction of last month. They'd change every past balance, and no date would show it. So a second trigger lets entries in only together with a new line. `now()` is the start of the running database transaction, and a new line has exactly that moment in `posted_at`:

```sql
CREATE FUNCTION must_be_new() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE old bigint; BEGIN
  SELECT t.id INTO old FROM new_rows n JOIN txn t ON t.id = n.txn_id WHERE t.posted_at <> now() LIMIT 1;
  IF FOUND THEN RAISE EXCEPTION 'transaction % is finished, entries come only with a new one', old; END IF;
  RETURN NULL;
END $$;
CREATE TRIGGER only_new AFTER INSERT ON entry REFERENCING NEW TABLE AS new_rows
  FOR EACH STATEMENT EXECUTE FUNCTION must_be_new();
```

- **What the two don't see**: a row in `txn` without any entries, and every `UPDATE` or `DELETE` of an entry, because they start only after an `INSERT`. The rights of `LS-14` keep the application from those. For everybody else there's the nightly check.
- **The other shape**: one row with debit account, credit account and one amount. It can't be unbalanced, so no check is needed. TigerBeetle stores it this way. The payment then becomes two linked transfers, both or neither: 125.83 from clearing to the shop, and 4.07 from clearing to the fees.

Sources: [[4]](#r4), **calc**: the messages of both triggers stand in `LS-14`.

<a id="en-21"></a>
## `EN-21` Entry Row Bytes
<!-- Entries on Disk |  | What three entries look like in the file, and the ten bytes that hold nothing -->
How large is one side of a line on the disk? PostgreSQL can show the raw bytes of a table with its extension `pageinspect`. These are the three entries of the capture, exactly as they lie in the file:

```text
$ python3 books.py bytes
line  length  header  txn_id            line  padding       account_id        currency  padding   amount
   1      64      24  0100000000000000  0100  000000000000  0100000000000000  09455552  00000000  be32000000000000
   2      64      24  0100000000000000  0200  000000000000  e803000000000000  09455552  00000000  d9ceffffffffffff
   3      64      24  0100000000000000  0300  000000000000  0200000000000000  09455552  00000000  69feffffffffffff
300,000 rows, columns as in schema.sql: 68.3 bytes per row
300,000 rows, columns sorted by size  : 60.2 bytes per row
```

![One row of the table entry as a grid with eight bytes per line: transaction 1, line 2, six bytes of padding, account 1000, currency EUR, four bytes of padding, amount minus 12583](./figures/entry-bytes.svg)
*Figure 14: The shop's entry, 40 bytes after the header. Ten of them are padding, empty bytes that move the next number to a place whose address 8 divides.*

Read the second row, from left to right. Numbers are stored with the smallest byte first, so `e803` is hexadecimal 03e8 = 1,000:

- **`0100000000000000`**: transaction 1. **`0200`**: its line 2.
- **`e803000000000000`**: account 1000, the shop.
- **`09455552`**: `45 55 52` are the letters E, U, R. The `09` before them says that the value is 4 bytes long, itself included: (9 - 1) / 2 = 4.
- **`d9ceffffffffffff`**: -12583. Turned around it's `ffffffffffffced9`, and a number that begins with `f` is negative in this notation: 2⁶⁴ - 12,583 (**calc**).

Before each row stand 24 bytes of header, with the number of the database transaction that wrote it, and in the page a pointer of 4 bytes: 24 + 40 + 4 = 68 bytes.

**The order of columns costs money.** Three columns of 8 bytes first and the small ones last need no padding between them. The program measured 60.2 bytes per row in place of 68.3. For 6,000,000 entries a day that's 8.1 × 6,000,000 × 365 = 17.7 GB a year (**calc**), for changing the order of five words before the first row is written.

Sources: [[10]](#r10)[[11]](#r11)

<a id="en-22"></a>
## `EN-22` Two Dates & Past Balances
<!-- Entries on Disk |  | When it happened, when it was written, and what we owed on any past day -->
Emil finds a receipt from Monday in his pocket on Wednesday. Which day does he write? Both. A line has a day on which it counts and a moment at which it was written. With only one of them, one of these questions has no answer:

| Question, asked on 25 March | Condition | Shop's debt for 20 March |
|---|---|---:|
| What was it on that day, as we know now? | `effective_date <= '2026-03-20'` | 60.83 |
| What did we tell the shop that evening? | and `posted_at` before that evening | 69.83, if the correction was typed on 21 March |

Entries never change, so every past balance still exists. To answer quickly, take the last saved balance before that day and add what came after it:

```sql
SELECT s.balance + coalesce(sum(e.amount), 0)
FROM   balance_snapshot s
LEFT JOIN (entry e JOIN txn t ON t.id = e.txn_id AND t.effective_date > '2026-02-28'
                             AND t.effective_date <= '2026-03-20') ON e.account_id = s.account_id
WHERE  s.account_id = 1000 AND s.day = '2026-02-28'
GROUP  BY s.balance;                                      -- -6083: we owed 60.83
```

- **Late lines make snapshots wrong.** A line written today for last week changes every saved balance since then. Compute them again from that day on, or refuse such lines once the day is closed (`PR-28`).
- **The trap in `now()`**: in PostgreSQL it's the **start** of the database transaction. A row with `posted_at` 23:59:59 can become visible at 00:00:04, after the report of the day was made. So a report waits until all older transactions have ended, and doesn't trust the clock.

Sources: **calc** from `MF-09`. `balance_snapshot` is a table (account, day, balance) that isn't in the schema file.

<a id="ba-23"></a>
## `BA-23` Computed vs Stored Balances
<!-- Balances | From entries to one number | What it costs to add up a million entries, and how a stored balance stays true -->
The entries are the truth and the balance is their sum. So why store it at all? Because adding up takes longer with every entry, and the fee account gets two million a day.

```text
$ python3 balance_cost.py
  entries    sum, ms  covering, ms  stored, ms
     1000       2.34          0.17       0.036
    10000      19.73          0.76       0.037
   100000      57.12          6.58       0.036
  1000000     168.75         64.77       0.041
the covering index takes 31.5 bytes per entry
```

![Time to know a balance against the number of entries, both axes in steps of ten. Both ways of adding up rise with the entries, the covering index stays far below the other one, and the stored balance stays flat at the bottom](./figures/balance-cost.svg)
*Figure 15: A sum gets slower with each entry. The stored balance is one row, whatever its history. Measured by balance_cost.py on an M1 Max, everything in memory, one processor core. Both axes grow by factors of ten.*

**Why ten times the entries don't take ten times as long.** The table has 3,111,000 rows, 120 on each page of 8 KiB, so about 26,000 pages. The 1,000 entries of the first account lie scattered, nearly each on a page of its own: 1,000 pages for 1,000 numbers. The million entries of the last one share all 26,000 pages, 38 on each, so one visit brings 38 numbers (**calc**). For a small account the way to the entries costs more than the adding.

A **covering index** also holds the amount, sorted by account, so the numbers of one account lie side by side and the table stays closed. That holds for pages that `VACUUM`, PostgreSQL's cleaning job, has marked as visible to everybody. For the newest entries the database still opens the table, and `EXPLAIN ANALYZE` counts these visits as "Heap Fetches". The times here are from right after a `VACUUM`, so they're the best case. It's the simplest way to make the sum faster, and it's still a sum. At two million entries a day, the fee account has 1.46 billion after two years. With the last row of the table that's 1,460 × 64.77 ms, more than a minute for one number (**calc**), if all of it were in memory.

| Way | Reads | When |
|---|---:|---|
| Sum over all entries | all | small accounts, and the nightly check |
| Last night's snapshot + today's entries | 1 + today's | reports, accounts without a limit |
| Stored balance, changed with the entries | 1 | everything that a customer waits for |

- **Same database transaction or nothing.** A balance that a later job or a cache brings up to date is wrong in between, and after a crash it can stay wrong.
- **It's a copy, so it's checked.** Each night it's compared with the sum. If they differ, the entries win, and somebody looks for the program that forgot one of the two.
- **It costs a lock.** The account row is now something that every writer needs. That helps in `BA-24` and hurts in `BA-25`.

Sources: **calc**, measured with [balance_cost.py](balance_cost.py).

<a id="ba-24"></a>
## `BA-24` Overdraft Prevention
<!-- Balances |  | How 50 withdrawals at once are stopped, and why most isolation levels don't help -->
The slip says that the shop is owed 125.83, and fifty requests reach for it at once, as if all the parents came to the box in the same second. Each wants 10.00, so twelve may succeed. The obvious code asks first and writes then, and it lets all fifty through:

```sql
BEGIN;
SELECT -sum(amount) FROM entry WHERE account_id = 1000;   -- all 50 read 125.83
-- the application: 125.83 >= 10.00, go on
INSERT INTO txn ...; INSERT INTO entry ...;               -- 50 different rows, no conflict
COMMIT;
```

A ledger alone doesn't protect you here. Nobody rubs out a number, no entry is lost, every line adds up to zero, and the shop has 374.17 more than it was owed. This is another failure than `SM-19`: there two programs wrote the **same** row, here each writes rows of its own, so nobody waits for anybody. Fifty connections, 5 ms between reading and writing:

```text
$ python3 overdraft.py
design                                paid out  still owed  retries  all sums
read, then insert, READ COMMITTED           50     -374.17        0         0
the same, REPEATABLE READ                   50     -374.17        0         0
the same, SERIALIZABLE, no retry             1      115.83        0         0
the same, SERIALIZABLE, with retry          12        5.83      529         0
lock the account row first                  12        5.83        0         0
the same lock, REPEATABLE READ              50     -374.17        0         0
the first again, trigger and CHECK          12        5.83        0         0
one conditional UPDATE                      12        5.83        0         0
```

- **REPEATABLE READ doesn't help.** Each transaction sees a picture of the past that agrees with itself, and no two write the same row. This is called write skew.
- **SERIALIZABLE helps, and somebody has to pay.** The database refuses transactions that couldn't have run one after the other. The program has to try them again, here 529 times for 50 requests. That number changes from run to run.
- **The lock on the account row helps, at READ COMMITTED**: `SELECT ... FOR UPDATE`, then read, then write. Everybody waits in one line, during both round trips. Under REPEATABLE READ it depends on what the first one did with the row. In the test it only locked it, and then the lock doesn't help, as the row below shows: whoever has waited gets the lock without an error, and still looks at the picture from before the wait. If the first one also changed the row, for example its stored balance, PostgreSQL ends the second transaction with `could not serialize access due to concurrent update` (error 40001). Then nothing is paid twice, but the program has to try again, as under SERIALIZABLE.
- **One conditional `UPDATE` helps, and is the shortest.** The question and the change are one statement:

```sql
WITH shop AS (UPDATE account SET balance = balance + 1000
              WHERE id = 1000 AND balance + 1000 <= 0 RETURNING id),
     transit AS (UPDATE account SET balance = account.balance - 1000 FROM shop WHERE account.id = 4),
     t AS (INSERT INTO txn (business_key, effective_date)
           SELECT gen_random_uuid(), '2026-03-31' FROM shop RETURNING id)
INSERT INTO entry SELECT t.id, l, CASE l WHEN 1 THEN 1000 ELSE 4 END, 'EUR',
                         CASE l WHEN 1 THEN 1000 ELSE -1000 END FROM t, generate_series(1, 2) l;
```

A second request that runs the same statement waits at the first `UPDATE` until the first request has committed. Then it tests the `WHERE` again, on the new version of the row. Both stored balances change with the entries, and the other side is "in transit", as in `MF-10`. Where the test has `gen_random_uuid()`, a real payout puts its key, such as `payout/817`.

**No row inserted has two meanings**: not enough money, or this payout was made already and emptied the account. So before anybody answers "not enough", a new statement looks for the key: `SELECT id FROM txn WHERE business_key = 'payout/817'`. If it's there, the request was a repeat, and the old transaction is the answer.

**With reservations the condition needs one more number.** This statement protects only the posted balance. The shop of `LS-16` is owed 500.00, and only 380.00 of it are free. So the account row gets a column `held`, here 120.00: the 80.00 that haven't arrived and the 40.00 that are promised. Every reservation changes it in its own database transaction, and the condition becomes `balance + held + 1000 <= 0`. The program also sends one payout twice:

```text
$ python3 books.py held
payout/818   380.00 available, 380.01 wanted: refused
payout/819   380.00 available, 380.00 wanted: paid
payout/819     0.00 available, 380.00 wanted: paid before
payout/820     0.00 available,  80.00 wanted: refused
the bank sends the 80.00, held goes down by 80.00
payout/820    80.00 available,  80.00 wanted: paid
```

- **A second lock on the door**: `CHECK (balance <= max_balance)` with `max_balance = 0` stops every `UPDATE` that forgets the condition. It doesn't stop a program that only inserts entries, like the first one above: the stored balance never moves, all fifty go through, and only the nightly comparison finds it. That door closes if the database itself changes the balance, in a trigger on `entry`. The last row but one of the output is the first program again, with such a trigger and the `CHECK`: 12 payouts, and the other 38 end with an error.
- **Order of locks**: whoever changes two stored balances takes them in the same order as everybody else, here the shop first and the shared account last. With opposite orders two programs wait for each other, and the database ends one of them. Between two shops the smaller id goes first.
- **Not every debit may be refused.** A dispute takes the money whether it's there or not. So the rule belongs to the withdrawal, and the `CHECK` only to accounts that no dispute can reach. A shop's account usually can't have it.

Sources: [[6]](#r6), **calc**: output of [overdraft.py](overdraft.py).

<a id="ba-25"></a>
## `BA-25` Hot Accounts
<!-- Balances |  | Why every payment wants the same row, and how to split it -->
There are 500,000 shops and one fee account. Every payment changes its balance, a row has one writer at a time, and the lock lasts until the commit is safe on the drive. So the rate has a ceiling, whatever the number of servers: **1 / (time the lock is held)**.

```text
$ python3 hot_account.py
design                         payments/s  commit, ms
fee row locked first                  106         4.9
fee row locked last                   168         5.1
2 fee rows, one at random             203         9.0
4 fee rows, one at random             401         8.3
8 fee rows, one at random             689         8.6
16 fee rows, one at random           1140         8.6
32 fee rows, one at random           1837         7.6
64 fee rows, one at random           2243         7.2
a new row per payment                2437         7.3
batch of 100, one client             9234         5.0
one row by hand: a pause of 0.5 ms took 0.66 ms, 1,000 / (0.66 + 5.1) = 174
the same with a drive that flushes in 1 ms: 1,000 / (0.66 + 1.0) = 603, so 580 a second keep the row busy 96 % of the time
```

![Payments per second against the number of fee rows, from 1 to 64. From one row to two the measured points hardly rise. Then they climb steeply and flatten, and at 64 rows they are still below a dashed level line, the design in which no row is shared. A second curve, the rate of one row times the number of rows, lies above the points](./figures/hot-account.svg)
*Figure 16: On this machine the second row hardly helps, because from then on two payments want to flush the log at the same moment. From 2 to 16 rows each doubling brings well over half more. Measured by hot_account.py with 32 clients on an M1 Max, the middle one of three runs. Each step to the right doubles the rows.*

**One row by hand.** With the fee row last, a payment holds its lock for one pause and for the commit. The line "one row by hand" adds up the two measured times, and the ceiling that follows is close to the measured 168 payments a second. With the row locked first, the lock also covers four more statements and their way over the network, and 106 a second are left. Moving one line in the program is free.

**Why the second row hardly helps.** Before a commit counts, PostgreSQL flushes its log to the drive, and it lets one process at a time do that. With a single fee row, only one payment is ever at its commit. With two rows, the second payment mostly gets there while the flush of the first is running. It waits for the end of that one, and then for its own. So a commit takes 9.0 ms in place of 5.1, each row is about half as fast, and two rows do little more than one did. This price is paid only once: all who wait are written together by the next flush ([group commit](../../../data-storage/read-vs-write-trade-offs/group-commit/README.md)), so up to 16 rows each doubling brings well over half more. After that the 32 clients are the limit, because each has only one payment under way. And even with 64 rows two of them sometimes pick the same one.

Is it really the flush? The test for that switches it off, which nobody may do with real money, because a crash would then destroy the database:

```text
$ python3 hot_flush.py
flush of the log     fee rows  payments/s  commit, ms  against one row
on                          1         181        4.68             1.00
on                          2         236        7.70             1.30
on                          4         426        8.07             2.35
off                         1         709        0.17             1.00
off                         2        1302        0.12             1.84
off                         4        3467        0.09             4.89
two rows, flush on, a commit waits for: WalSync 57%, WALWrite 43%
```

Without the flush the second row brings about twice as much. Four rows even bring more than four times as much, so a long line at one row costs something of its own: one row needs about 1.4 ms per payment there, and the pause and the commit explain only about 0.8. We haven't measured where the rest goes. With it, a commit is always in one of two states: `WalSync` is the flush itself, and `WALWrite` is the wait for somebody else's.

**On a server the numbers are others.** This Mac needs about 5 ms for a flush. If a flush takes *c* and the pause is 0.66 ms, one row allows 1 / (0.66 + *c*), and two rows at least 2 / (0.66 + 2*c*), if each commit first waits for a whole flush of the other. For 5 ms that's 1.06 times as much, for 1 ms 1.25 times, for 0.1 ms 1.77 times (**calc**). So the faster the drive, the more the second row is worth. Measure on your own server before you choose a number of rows.

| Design | What it does | Price |
|---|---|---|
| Fee row last | the same statements, the hot row at the end | none. Start here |
| Several fee rows | one picked at random, the balance is the sum of all | reading adds up a few rows, and on a slow drive two rows aren't worth it |
| A new row per payment | inserts `(account, -407)`, a job folds the rows into the balance | the balance is as old as the last fold |
| Batch | one client books 100 payments per commit | a payment waits until its batch is full, and one bad payment stops 99 others |

The job that folds the new rows is one statement, so it can run at any time:

```sql
WITH d AS (DELETE FROM balance_delta WHERE account_id = 2 RETURNING amount)
UPDATE account SET balance = balance + (SELECT coalesce(sum(amount), 0) FROM d) WHERE id = 2;
```

- **Which accounts may do this**: only those without a limit. With several rows nobody knows the exact balance at the moment of writing, so there's nothing that the condition of `BA-24` could test. Fees and clearing: yes.
- **One huge shop** can be hot too, and its account has a limit. There, only what makes the debt larger may go into rows of its own: each capture is a new row, and every payout, refund and dispute changes the main row, with the condition. Captures that aren't folded yet make the main row too small, so the test is too strict and never too loose. Fold before you refuse. (This cure follows from the rules above. We haven't measured how fast it is.)
- **The nightly check** has to count the rows that aren't folded yet: main row + new rows = sum of the entries.
- **Do you need it?** 58 payments a second are below the ceiling of one row that's locked last, even with this slow flush. At ten times the load, 580, one row isn't enough here, and neither are two. Begin with 16. On a drive that flushes in 1 ms the ceiling of one row would be 603 (last line of the output). 580 a second would keep it busy nearly all the time, with a long line in front of it.
- **What the test leaves out**: the balance of the clearing account isn't kept there at all. It's as hot as the fees and needs the same cure.

Sources: **calc**, measured with [hot_account.py](hot_account.py).

<a id="pr-26"></a>
## `PR-26` Trial Balance
<!-- Proof | Every night | Which check finds which mistake, and what zero can't see -->
In the evening Nora adds up all envelopes and then counts the notes. The nightly check does the same. The first four questions look only at our own books:

```sql
SELECT currency FROM entry GROUP BY currency HAVING sum(amount) <> 0;               -- zero: everything
SELECT txn_id FROM entry GROUP BY txn_id, currency HAVING sum(amount) <> 0;         -- each: every line
SELECT a.id FROM account a LEFT JOIN entry e ON e.account_id = a.id
GROUP  BY a.id HAVING a.balance <> coalesce(sum(e.amount), 0);                      -- copy: stored = sum
SELECT account_id FROM entry WHERE account_id >= 1000
GROUP  BY account_id HAVING sum(amount) > 0;                                        -- sign: which shop owes us?
```

The fifth, **cover**, asks what parents would ask: is the money at the bank and at the card network, minus the payouts under way, at least as much as what we owe to the shops? The last three compare with somebody else's list: **bank** takes the closing balance of the bank's statement, **network** the card network's report of each capture and refund, and **order** the shop that stands in the order. Now eight mistakes are made on purpose, one after the other. Whoever changes an entry by hand here changes the stored balance to fit, as a careful forger would, so "copy" stays silent:

```text
$ python3 books.py night
mistake                                 zero    each    copy    sign   cover    bank network   order
none                                       -       -       -       -       -       -       -       -
fee entry deleted by hand              FOUND   FOUND       -       -       -       -       -       -
stored balance edited by hand              -       -   FOUND       -       -       -       -       -
refund of 56.00 in place of 65.00          -       -       -       -       -       -   FOUND       -
refund booked on another shop              -       -       -       -       -       -       -   FOUND
refund never booked                        -       -       -       -       -       -   FOUND       -
payout of 100.00, only 60.83 owed          -       -       -   FOUND   FOUND       -       -       -
office rent from the shops' money          -       -       -       -   FOUND       -       -       -
bank charge of 5.00 not booked             -       -       -       -       -   FOUND       -       -
```

- **"Zero" finds one mistake of eight**, and "each" finds the same one and also names the line. So "zero" is only the quick version of "each".
- **The payout of 100.00 is found twice.** The shop has the wrong sign, and the 39.17 that it wasn't owed came out of the other shops' money, so the cover is too small.
- **The rent is booked perfectly.** Both sides are there, the bank agrees, and still it was paid with money that belongs to others. Only "cover" sees that.
- **Four of the eight are found by nobody but somebody else's list.**

"Sign" is the one question whose answer isn't always empty. After the dispute in `SM-18` the shop owes us 15.00, and that's correct. So each row there needs an explanation, such as a dispute, and a row without one is an alarm. All other questions must return nothing.

| Real case below | The check that was missing or not heard |
|---|---|
| Synapse, `RC-33` | cover and bank: what the banks hold against what's owed to people, every day, by both sides |
| FTX, `RC-34` | sign and cover, asked without an exception |
| Post Office Horizon, `RC-35` | each, with an alarm that the person at the counter can see, and a key against repeats |

- **Which day?** The check runs against a copy of the database. Adding up a year each night isn't necessary: only new lines are added to last night's proven result. Such a short check doesn't look at old rows again. A forged one shows itself in the closed totals of `PR-28`, unless two forgeries cancel on the same account and day (`BY-39`).
- **What zero proves**: that nothing was lost inside the books. It says nothing about whether the books describe the world. That's the job of [Reconciliation](../reconciliation/README.md).

Sources: **calc**, output of [books.py](books.py).

<a id="pr-27"></a>
## `PR-27` Bank Statement Line
<!-- Proof |  | The bank's own record of our 64.90, tag by tag -->
Counting the notes means reading the bank's statement. Banks send it as a file in the format camt.053 of the standard ISO 20022, and each movement is one `<Ntry>` inside the statement, `<Stmt>`. This is the line for the 64.90 of 23 March (values **set**, tags as in the samples of two banks):

```xml
<Stmt>
<Id>2026-03-23</Id>
<Ntry>
  <NtryRef>1</NtryRef>
  <Amt Ccy="EUR">64.90</Amt>
  <CdtDbtInd>CRDT</CdtDbtInd>
  <Sts><Cd>BOOK</Cd></Sts>
  <BookgDt><Dt>2026-03-23</Dt></BookgDt>
  <ValDt><Dt>2026-03-23</Dt></ValDt>
  <AcctSvcrRef>NORDEN-26032300417</AcctSvcrRef>
  <BkTxCd><Domn><Cd>PMNT</Cd><Fmly><Cd>RCDT</Cd><SubFmlyCd>ESCT</SubFmlyCd></Fmly></Domn></BkTxCd>
  <NtryDtls><TxDtls>
    <Refs><EndToEndId>SETTLE-20260320</EndToEndId></Refs>
    <RmtInf><Ustrd>129.90 captured, 65.00 refunded</Ustrd></RmtInf>
  </TxDtls></NtryDtls>
</Ntry>
</Stmt>
```

| Tag | Means | In our books |
|---|---|---|
| `Id`, `NtryRef` | the bank's names for the statement and for the line in it | together they become our key `statement/2026-03-23/1`, so a file read twice is booked once. Both are shortened here: a real one looks like `MB24051001290815`, and its form is the bank's choice. With more than one bank account, the account number goes into the key too, because two accounts may use the same names |
| `AcctSvcrRef` | the bank's own reference | the better key where the bank fills it in. The format doesn't demand it |
| `Amt`, `CdtDbtInd` | 64.90, `CRDT` = credit | a credit in the **bank's** books, so a debit in ours: +6490 |
| `Sts` = `BOOK` | booked, not only announced (`PDNG`) | only booked lines count |
| `BookgDt`, `ValDt` | written on, counts from | our two dates |
| `BkTxCd` | kind of movement: payment, received credit transfer, SEPA | which account stands on the other side |
| `EndToEndId`, `Ustrd` | a reference of the sender, and free text | leads to the captures and refunds that are inside |

```text
$ python3 match.py
statement/2026-03-23/1  2026-03-23    64.90  matches the bank
payout/817              2026-03-31   -60.83  open: not on the statement yet
```

One line, one payment: that's the easy case. In reality the card network sends **one** amount for all payments of a day, minus its own fees. Then the line is compared with a sum, and the search for a difference of 9.00 begins in the network's detailed report.

Sources: [[12]](#r12)[[13]](#r13), **calc**: output of [match.py](match.py).

<a id="pr-28"></a>
## `PR-28` Period Close
<!-- Proof |  | How a month is frozen while its last lines still arrive -->
At some point Nora tells the parents: "Food for Monday and Tuesday cost 125 euros". From then on that number may not move. Companies call this the **close**. Orchard's finance team reports March on 3 April, and the world still sends March events after that.

| Event | Happened | Written | Counts in |
|---|---|---|---|
| Payment, normal | 31 March | 31 March | March |
| Bank file, late | 31 March | 2 April | March, still open |
| Provider's invoice | 31 March | 9 April | April, marked "belongs to March" |
| Large error found | March | 20 April | reopening is a decision of people, with names and a reason |

In the database it's one row, `closed_until = '2026-03-31'`, and a trigger that refuses an `effective_date` on or before that day. The booking reads that row with a shared lock, so a close waits for bookings that are under way. A close has a second use: the saved totals of a closed day find a change that somebody made afterwards, even to both sides, as long as it moves the total of an account for that day. You'll build that in step 5.

Sources: **calc**, dates are set, the order of steps is common accounting practice.

<a id="sc-29"></a>
## `SC-29` Partitioning & Archival
<!-- Scale | Years of books | Size, monthly tables and what may move to cheap storage -->
A list on which nothing is ever erased only grows. Almost everybody who reads it wants this month.

This is what one payment takes, measured on 200,000 of them:

```text
$ python3 books.py size
3 rows in entry  204.8 bytes   indexes 94.6 + 97.1 = 191.7
1 row  in txn     76.6 bytes   indexes 22.6 + 51.2 + 6.5 = 80.3
together       553.4 bytes   x 2,000,000 x 365 = 404 GB a year
```

With 2,000,000 payments a day that's 404 GB a year (**calc**, the last line). Half of it is indexes, the sorted lists that make the rows findable. The unique key alone takes 51 bytes.

- **Cut the table by month** (partitions). A closed month moves to cheaper storage as a whole, and the check needs to read only the open one. The column by which a table is cut has to be in the table, so `entry` then needs a date of its own.
- **The catch**: in PostgreSQL a unique constraint on a partitioned table must contain the columns by which it's cut. `business_key` alone then can't be unique, so the same capture could be booked in March and again in April. Keep the keys in a table of their own.
- **At Uber** 12 weeks of entries stayed in DynamoDB and older ones in the company's store for files, before all of it moved to LedgerStore.

Sources: [[3]](#r3)[[7]](#r7), **calc**: output of [books.py](books.py).

<a id="sc-30"></a>
## `SC-30` Cross-Shard Transfers
<!-- Scale |  | What to do when the two sides lie on two different databases -->
One database isn't enough forever. Then accounts are spread over several, called **shards**, and a line can have its two sides on two machines. Lotte's wallet lies on shard 3, Emil's on shard 7, and she sends him 100.00. No single database transaction covers both. So each shard writes a balanced half, with the account "in transit" as its other side:

```mermaid
sequenceDiagram
    participant A as Shard 3<br/>(Lotte)
    participant Q as Outbox and queue
    participant B as Shard 7<br/>(Emil)
    Note over A: one database transaction:<br/>Lotte +100, in transit -100,<br/>message into the outbox
    A->>Q: message t1/in
    Q->>B: t1/in
    Note over B: in transit +100, Emil -100<br/>key t1/in is new
    B--xQ: the answer gets lost
    Q->>B: t1/in again
    Note over B: the key exists,<br/>nothing is written
    B->>Q: done
```
*Figure 17: Each half adds up to zero on its own shard. The message may come twice, the key makes sure that the money comes once. Plus and minus are ours: Lotte's plus means that we owe her 100 less.*

| Crash | Lotte | In transit, both shards | Emil | What follows |
|---|---|---:|---|---|
| before shard 3 commits | unchanged | 0 | unchanged | nothing happened |
| between the halves | 100.00 less | -100.00 | unchanged | the message is sent again |
| after the second half | 100.00 less | 0 | 100.00 more | sent again, refused by the key |

- **What you give up**: for some milliseconds the money is on the road. The books say so, and nobody sees it twice.
- **Do the step that can fail first.** Taking money can be refused, giving it almost never. If Emil's wallet is closed, a third transaction sends the money back.
- **The alternative** is [Two-Phase Commit](../../../distributed-systems/transaction-protocols/two-phase-commit/README.md): both or neither, but with locks on two machines during the round trips between them. How the message gets out safely is the subject of [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).
- **The proof gets a second half**: each shard adds up to zero, and "in transit" over all shards holds nothing that's older than a minute (**set**).

Sources: **calc**. Square names transactions across shards as one reason to leave its old ledger [[2]](#r2).

<a id="sc-31"></a>
## `SC-31` Ledger Databases
<!-- Scale |  | What Stripe, Square, Uber and TigerBeetle built, and what each had to solve -->
Four published designs agree on Nora's rules, two sides and nothing erased. They differ in the problem that made an ordinary database too small.

| System | Published facts | What it solves |
|---|---|---|
| Stripe Ledger | 5 billion events a day = 57,870/s on average (**calc**). 99.99 % of the dollar volume is ingested and verified within 4 days | one list over many systems, and a score for what hasn't cleared |
| Square Books (2019) | on Google Cloud Spanner, the entries of a line stored next to it, balances kept in the entries | grouping payments for a payout was too slow |
| Uber LedgerStore (2024) | more than a trillion entries, a few petabytes | records that can be proven unchanged, and lower cost than DynamoDB |
| TigerBeetle | up to 8,189 transfers per request, accounts and transfers of 128 bytes | hot accounts: the rules for balances run inside the database, so no lock waits for a network |

![A TigerBeetle transfer as a grid with 16 bytes per line: id, debit account, credit account, amount, pending id, user data, then small fields for timeout, ledger, code, flags and timestamp](./figures/transfer-bytes.svg)
*Figure 18: One transfer in TigerBeetle, 128 bytes. Debit account, credit account and one amount: the shape in which a line can't be unbalanced. Fields and their order from its source code, version 0.16.66 [[24]](#r24).*

- **Read the Stripe line with care.** Four days means that money may stay unexplained for a while, even there. The numbers to watch are how much, and how old.
- **When PostgreSQL is enough**: 23 payments a second and 404 GB a year are. The first limit is the hot row, and `BA-25` moves it a long way.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[8]](#r8)[[9]](#r9)[[24]](#r24)

<a id="sc-32"></a>
## `SC-32` Ledger Migration
<!-- Scale |  | How to move from a balance column to entries without stopping -->
What if the pencil numbers are already there, a million of them? They have no history that could be trusted. So the list begins with one opening line per envelope, and from then on both run side by side.

1. **Prepare**: bring out a program that can write both, the old column and the ledger, with a switch per account that's still off. The old program has to be gone everywhere before the first switch is turned on.
2. **Open and write both**: for each account, in one database transaction, lock its row (`SELECT ... FOR UPDATE`), book the old balance against an account "opening balances", and turn the switch on. Every writer locks the same row before it reads the switch, so no change can slip in between. The books add up to zero from the first day.
3. **Compare every night**, both sides in **one** SQL statement. Two statements see two moments, and every write between them looks like a mistake. Each real difference is a bug in the old code or in the new one, and both are worth finding.
4. **Read from the ledger**, for 1 % of the shops, then for all. The old column is still written, so the way back stays open.
5. **Let the old column go, in two releases.** The first one writes only the ledger. From its first write on the old column is wrong, and there's no way back to it. When no older program runs anymore, the column is dropped.

A small rehearsal with 50 shops, while clients write to them without a pause. The last two lines break the recipe on purpose:

```text
$ python3 migrate.py
while clients write                                          wrong
all 50 shops opened, compared while writes go on              none
compared again after the last write                           none
ledger against what the clients asked for                     none
old column, once a program writes only the ledger            FOUND
ledger after the old column is dropped                        none
mistake: the old program still runs at step 2                FOUND
mistake: a shop is opened without the lock                   FOUND
```

The line "old column" is FOUND because it has to be: it's the moment of step 5 after which nobody may read that column. The two mistakes are the ones that the recipe forbids. An old program knows no switch and writes past the ledger. And without the lock a payment slips in between reading the old balance and turning the switch on. The rehearsal shows the order of the steps, not how long a million accounts take.

The shop of `SM-19` on its way through these steps (**calc**):

| Step | Old column | Entries in the ledger | Sum |
|---|---:|---|---:|
| Open | 200.00 | owed to shop -200.00, opening balances +200.00 | 0 |
| Refund, written to both | 180.00 | owed to shop +20.00, in transit -20.00 | 0 |
| Night | 180.00 | the shop's entries: -200.00 + 20.00 = -180.00 | same amount, other sign: equal |

Uber compared what the old and the new store answered to live requests, and wanted at least 99.99 % of the copied data complete and correct. Its upper bound was 99.9999 %. To see one mistake in a million with some certainty you need many millions of comparisons: 100 million at 1,000 a second take 27.8 hours (**calc**).

Sources: [[3]](#r3), **calc**: output of [migrate.py](migrate.py).

<a id="rc-33"></a>
## `RC-33` Synapse, 2024
<!-- Real Cases | When the lists don't agree | Two lists of the same money, and up to 96 million dollars between them -->
Synapse stood between finance apps and banks. People saw their balance in an app, the money lay in accounts at several partner banks, opened "for the benefit of" all customers together, and Synapse's ledger was the list that said which part belonged to whom.

**What people saw.** Synapse filed for bankruptcy on 22 April 2024. Partner banks lost access to its systems and paused payments, and people couldn't get at their savings.

**What happened inside.** The trustee, a person whom the court puts in charge, compared the two lists.

| Date | From the trustee's reports and the authority |
|---|---|
| early June 2024 | the banks together hold about 85 million dollars less than Synapse's trial balance says |
| 13 June 2024 | a second estimate: 65 to 96 million. The range is there because nobody could say yet whether about 31 million of interest and rebates belonged to the customers |
| 8 January 2025 | more than 192 of the 219 million that the banks reported as held are paid out, 87 %. The gap appears to be older than the bankruptcy. Its exact size and sources "have not been clearly established" |
| 21 August 2025 | the US consumer authority CFPB files a complaint: Synapse failed to keep adequate records of where the money was. The banks held 60 to 90 million dollars less than Synapse's records showed |
| 28 November 2025 to 27 November 2026 | the CFPB sets aside 46.2, 9.0 and 30.5 million dollars from its penalty fund for the victims |

![Horizontal bars in millions of dollars: held at the banks 219, paid out by January 2025 192, first estimate of the gap 85, set aside by the CFPB in three steps 85.7](./figures/synapse.svg)
*Figure 19: A public fund has set aside about as much as the first estimate of the gap: 46.2 + 9.0 + 30.5 = 85.7 million dollars. In August 2025 the CFPB gave the gap as 60 to 90 million. Sources: the trustee's reports of June 2024 and January 2025 [[14]](#r14)[[15]](#r15) and the CFPB's list of allocations [[17]](#r17).*

**The cause** is only known in part. The reports name a gap between two lists, not the line at which it began. **What was changed**: the authority for bank deposits, FDIC, proposed a rule in October 2024: banks would compare such shared accounts with the list of owners at least once a day. That's a proposal. The official journal of the US government, the Federal Register, shows neither a final rule nor a withdrawal up to 23 December 2026 [[22]](#r22).

**In the language of the camp**: Nora's list said 480 belong to the parents, the envelope held less, and for a long time nobody counted. On Saturday, when all children go home at once, it's too late to count.

Sources: [[14]](#r14)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)

<a id="rc-34"></a>
## `RC-34` FTX, 2019 to 2022
<!-- Real Cases |  | One customer who was allowed to go below zero -->
FTX was a place to trade digital money. Customers' accounts could not go below zero, with one exception, and it was written into the program. What follows is from the complaints of two US authorities, SEC and CFTC, of December 2022. A complaint is one side's account. In the criminal case a jury found the owner, Sam Bankman-Fried, guilty on all seven counts on 2 November 2023 [[26]](#r26). On 28 March 2024 the sentence followed, 25 years in prison [[27]](#r27), and in June 2026 an appeals court let the conviction stand [[23]](#r23).

**What people saw.** In November 2022 FTX collapsed. Customers wanted their money back, and over 8 billion dollars of customer assets were missing.

**What happened inside.** Two accounts tell the story.

| Account | What a healthy ledger says | What was done, according to the SEC |
|---|---|---|
| The customer account of Alameda, a trading firm of the same owner | sign: a customer can't be below zero | around August 2019 the owner directed code that allowed this one account a negative balance, changed again around May 2020. No other customer had it. According to the CFTC the same mark stood on Alameda's smaller accounts too, also on the one in the next row. The limit was raised until it reached tens of billions of dollars |
| `fiat@ftx.com`, for customers' dollars that had arrived in Alameda's bank accounts | clearing: what Alameda received has to be passed on, and the account empties itself | it grew to more than 8 billion dollars. The name didn't say who owed the money. In 2022 that debt was moved to an account of a person with no apparent connection to Alameda, because otherwise the system would have charged interest |

| When | What |
|---|---|
| around May 2019 | FTX starts |
| around August 2019 | the code allows one customer to go below zero |
| around May 2020 | the exception is changed again |
| 2022 | the debt of `fiat@ftx.com` moves to somebody else's account |
| 11 November 2022 | FTX, Alameda and related firms file for bankruptcy |
| 2 November 2023 | a jury finds the owner guilty on seven counts |
| 28 March 2024 | sentence: 25 years in prison |
| June 2026 | the appeal is rejected |

**What was changed**: the complaints name no repair, only the end of the company.

**The cause**, according to the complaints, wasn't a bug. Somebody gave an order, and the program got an exception for it. A ledger can't prevent that. What it can do is show it to everybody who reads it: a list of all accounts that may go below zero, an account with the wrong sign, and a clearing account that never clears. Our reading: "sign", "cover" and the age of a clearing account are ordinary questions of a nightly check, and a check with a list of exceptions is only as honest as the person who writes the list.

**In the language of the camp**: Emil took notes from "Deposits" summer after summer, with Nora's permission, and the slip "Emil owes us 480" lay in an envelope with somebody else's name.

Sources: [[19]](#r19)[[20]](#r20)[[23]](#r23)[[26]](#r26)[[27]](#r27)

<a id="rc-35"></a>
## `RC-35` Post Office Horizon, 2010 and 2015
<!-- Real Cases |  | A difference that disappeared on one side only, and 8,000 pounds sent four times -->
Horizon is the accounting software of the British Post Office. Its branches used it for their books and their cash. In 2019 the High Court in London examined its bugs one by one. Two of them are exactly the subject of this page.

**2010, receipts and payments mismatch.** What the branch saw: nothing. Somebody closing the period found a difference, pressed "cancel", and went on. The difference disappeared from the screen of the branch, and stayed in the central account. About 60 branches were affected, most between August and October 2010. The maker's own report of 29 September 2010 says why nobody noticed: there was "no explicit message" on the final balance. The judge called the behavior contrary to the principle of double-entry bookkeeping. One list had lost a side, and the check that saw it told the maker and not the person at the counter. A code fix followed in the autumn of 2010.

**2015, Dalmellington.** A branch wanted to send 8,000 pounds in cash to its village branch. A script that should have ended was still waiting in the system. The screen stayed, and each press of "enter" booked the same delivery again:

![One pouch with 8,000 pounds. Enter is pressed four times, and each press writes a line of 8,000 with the same pouch number: 32,000 in the books. With a unique key the second, third and fourth line are refused](./figures/pouch.svg)
*Figure 20: One bag of money, four lines. The number of the bag was in every line. Our reading: a unique key on it would have refused the last three, if the number really is unique. Drawn from paragraphs 167 and 168 of the judgment's appendix.*

8,000 pounds were meant and 32,000 booked, so 24,000 pounds stood in the books that never existed as cash (**calc**). Fujitsu, the maker, then looked for bags whose number appeared more than once. It found 112 possible cases in five years. 108 had been corrected at the time, and four were still open. The fix came in January 2016. Until late 2015 neither the maker nor the Post Office had known that this was a bug: from outside, it looked like a person who had typed something twice.

**A key is only as good as its number.** The judgment also mentions a small batch of bags whose bar codes weren't unique, though they should have been (paragraph 174). A key on the bar code alone would have refused an honest delivery there. The bar code together with the delivery it belongs to is the safer name for the event.

**In the language of the camp**: the first bug rubbed out a difference on the envelope and left it on the list, and told nobody. The second wrote Emil's receipt four times, and then asked Emil where the money was.

Sources: [[21]](#r21)

# Build your own
Nora's list as a program: first the smallest thing that works, then one rule more per step. You need Python 3.9 or newer and nothing else. The database is SQLite, a small one that comes with Python and lives in memory here. Save the files of the folder [`build`](build/) side by side. Each one imports the one before it and holds only what's new. Open a terminal (the window in which you type commands), type `cd` and the path of that folder, and see with `python3 --version` whether you have a Python. Then start a step with `python3 step1.py`.

<a id="by-36"></a>
## `BY-36` Two Envelopes per Line
<!-- Build Your Own | Five small files | Step 1: a list whose balances are sums -->
Two tables, one view, two functions. The balance isn't stored anywhere: `balance` is a question that adds up the entries each time.

```python
"""Step 1: a list with two envelopes per line. Run: python3 step1.py"""
import sqlite3


class Ledger:
    def __init__(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.db.executescript("""
            CREATE TABLE txn (id INTEGER PRIMARY KEY, day TEXT, what TEXT);
            CREATE TABLE entry (txn_id INTEGER, envelope TEXT, amount INTEGER);
            CREATE VIEW balance AS SELECT envelope, sum(amount) AS amount FROM entry GROUP BY envelope;""")

    def post(self, day, what, **sides):
        number = self.db.execute("INSERT INTO txn (day, what) VALUES (?, ?)", (day, what)).lastrowid
        self.db.executemany("INSERT INTO entry VALUES (?, ?, ?)", [(number, e, a) for e, a in sides.items()])
        return number

    def show(self):
        rows = self.db.execute("SELECT envelope, amount FROM balance").fetchall()
        print("  ".join(f"{e} {a}" for e, a in rows), "| sum", sum(a for _, a in rows))


def monday(camp):
    camp.post("Mon", "24 families pay for the camp", food=200, trips=150, camp_fees=-350)
    camp.post("Mon", "24 deposits of 20", deposits=480, owed_to_parents=-480)
    camp.post("Mon", "Lotte: 20 more for the ferry", food=-20, trips=20)
    camp.post("Mon", "Emil: vegetables", food=-60, spent=60)


if __name__ == "__main__":
    camp = Ledger()
    monday(camp)
    camp.show()
    camp.post("Mon", "Lotte in a hurry", food=-20, trips=12)       # nobody stops her yet
    camp.show()
```

```text
$ python3 step1.py
camp_fees -350  deposits 480  food 120  owed_to_parents -480  spent 60  trips 170 | sum 0
camp_fees -350  deposits 480  food 100  owed_to_parents -480  spent 60  trips 182 | sum -8
```

The first line is Monday evening, as in Level 1: food 120, and all six envelopes together are zero. The second line is Lotte's hurry, and nobody stops her: the sum is -8. An evening check would find it, some hours too late.

<a id="by-37"></a>
## `BY-37` Refusals & Reversals
<!-- Build Your Own |  | Steps 2 and 3: what doesn't add up, what came twice, and how a mistake is repaired -->
Step 2 puts three guards at the door: the sum must be zero, the key must be new, and two triggers refuse every change of an old entry. `all_or_nothing` is the database transaction. Whatever stands inside its `with` block runs at the `yield`, and if any of it fails, nothing of it stays.

```python
"""Step 2: refuse what doesn't add up, what came twice, and every change of an old row. Run: python3 step2.py"""
import contextlib, sqlite3
import step1


class Ledger(step1.Ledger):
    def __init__(self):
        super().__init__()
        self.db.executescript("""
            ALTER TABLE txn ADD COLUMN key TEXT;
            CREATE UNIQUE INDEX one_key ON txn (key);
            CREATE TRIGGER no_update BEFORE UPDATE ON entry BEGIN SELECT raise(ABORT, 'entries never change'); END;
            CREATE TRIGGER no_delete BEFORE DELETE ON entry BEGIN SELECT raise(ABORT, 'entries never go'); END;""")

    @contextlib.contextmanager
    def all_or_nothing(self):
        if self.db.in_transaction:                                 # part of a bigger one already
            yield
            return
        with self.db:                                              # commits, or undoes everything after an error
            self.db.execute("BEGIN IMMEDIATE")
            yield

    def post(self, day, what, key=None, **sides):
        if sum(sides.values()) != 0:
            raise ValueError(f"off by {sum(sides.values())}: {what}")
        with self.all_or_nothing():
            number = self.db.execute("INSERT INTO txn (day, what, key) VALUES (?, ?, ?)", (day, what, key)).lastrowid
            self.db.executemany("INSERT INTO entry VALUES (?, ?, ?)", [(number, e, a) for e, a in sides.items()])
        return number


def attempt(action, *args, **sides):
    try:
        action(*args, **sides)
        print("accepted")
    except (ValueError, sqlite3.Error) as error:
        print("refused:", error)


if __name__ == "__main__":
    camp = Ledger()
    step1.monday(camp)
    attempt(camp.post, "Mon", "Lotte in a hurry", food=-20, trips=12)
    attempt(camp.post, "Tue", "Emil: bread", "receipt-7", food=-15, spent=15)
    attempt(camp.post, "Tue", "Emil: bread", "receipt-7", food=-15, spent=15)
    attempt(camp.db.execute, "UPDATE entry SET amount = 1000 WHERE envelope = 'food'")
    camp.show()
```

```text
$ python3 step2.py
refused: off by -8: Lotte in a hurry
accepted
refused: UNIQUE constraint failed: txn.key
refused: entries never change
camp_fees -350  deposits 480  food 105  owed_to_parents -480  spent 75  trips 170 | sum 0
```

Bread for 15 came twice with the same receipt number and was booked once: 120 - 15 = 105.

Now that nothing can be changed, a mistake needs another way out. Step 3 adds the opposite line, and a statement that explains a balance line by line:

```python
"""Step 3: a mistake gets an opposite line, and every balance can be explained. Run: python3 step3.py"""
import step1, step2


class Ledger(step2.Ledger):
    def reverse(self, number, day):
        sides = dict(self.db.execute("SELECT envelope, -amount FROM entry WHERE txn_id = ?", (number,)))
        return self.post(day, f"opposite of line {number}", f"reverse-{number}", **sides)

    def statement(self, envelope):
        total = 0
        for number, day, what, amount in self.db.execute(
                "SELECT id, day, what, amount FROM entry JOIN txn ON id = txn_id WHERE envelope = ? ORDER BY id", (envelope,)):
            total += amount
            print(f"{number:>3} {day}  {what:<30}{amount:>5}{total:>6}")


def tuesday(camp):
    wrong = camp.post("Tue", "Emil: bread and milk", food=-56, spent=56)   # the receipt says 65
    camp.reverse(wrong, "Tue")
    camp.post("Tue", "Emil: bread and milk, 65", food=-65, spent=65)
    return wrong


if __name__ == "__main__":
    camp = Ledger()
    step1.monday(camp)
    wrong = tuesday(camp)
    camp.statement("food")
    camp.show()
    step2.attempt(camp.reverse, wrong, "Tue")                      # a second person repairs it too
```

```text
$ python3 step3.py
  1 Mon  24 families pay for the camp    200   200
  3 Mon  Lotte: 20 more for the ferry    -20   180
  4 Mon  Emil: vegetables                -60   120
  5 Tue  Emil: bread and milk            -56    64
  6 Tue  opposite of line 5               56   120
  7 Tue  Emil: bread and milk, 65        -65    55
camp_fees -350  deposits 480  food 55  owed_to_parents -480  spent 125  trips 170 | sum 0
refused: UNIQUE constraint failed: txn.key
```

The right column is the envelope after each line, and 55 is what Nora counted on Tuesday. The last attempt is a second person who finds the same mistake. The key `reverse-5` is taken, so it's repaired once.

<a id="by-38"></a>
## `BY-38` Holds
<!-- Build Your Own |  | Step 4: money that's promised can't be promised again -->
Lotte reserves 100 for the boat. The notes stay in the envelope, and only 70 of the 170 are free now. The new `post` watches over that: a line that takes promised money is undone.

```python
"""Step 4: some money is promised already, and nobody may spend it twice. Run: python3 step4.py"""
import step1, step2, step3


class Ledger(step3.Ledger):
    def __init__(self):
        super().__init__()
        self.db.execute("CREATE TABLE hold (id INTEGER PRIMARY KEY, envelope TEXT, amount INTEGER, open INTEGER DEFAULT 1)")

    def available(self, envelope):
        return self.db.execute("""SELECT coalesce((SELECT amount FROM balance WHERE envelope = ?1), 0)
            - coalesce((SELECT sum(amount) FROM hold WHERE envelope = ?1 AND open), 0)""", (envelope,)).fetchone()[0]

    def reserve(self, envelope, amount):
        with self.all_or_nothing():                                # nobody else writes between check and insert
            if self.available(envelope) < amount:
                raise ValueError(f"{amount} wanted, {self.available(envelope)} available in {envelope}")
            return self.db.execute("INSERT INTO hold (envelope, amount) VALUES (?, ?)", (envelope, amount)).lastrowid

    def post(self, day, what, key=None, **sides):
        with self.all_or_nothing():
            number = super().post(day, what, key, **sides)
            for envelope in sides:                                 # an error here undoes the line
                held, = self.db.execute("SELECT coalesce(sum(amount), 0) FROM hold WHERE envelope = ? AND open", (envelope,)).fetchone()
                if held and self.available(envelope) < 0:
                    raise ValueError(f"{held} in {envelope} are promised: {what}")
            return number

    def spend(self, hold, day, what, amount):                      # may be less than was reserved
        with self.all_or_nothing():                                # the line and the end of the hold, together
            envelope, limit, is_open = self.db.execute("SELECT envelope, amount, open FROM hold WHERE id = ?", (hold,)).fetchone()
            if not is_open or amount > limit:
                raise ValueError(f"hold {hold} is closed or too small")
            self.db.execute("UPDATE hold SET open = 0 WHERE id = ?", (hold,))
            self.post(day, what, f"hold-{hold}", **{envelope: -amount, "spent": amount})


if __name__ == "__main__":
    camp = Ledger()
    step1.monday(camp)
    boat = camp.reserve("trips", 100)
    print("in the envelope", 170, "| available", camp.available("trips"))
    step2.attempt(camp.reserve, "trips", 90)
    step2.attempt(camp.post, "Mon", "Emil: a new stove", trips=-170, spent=170)
    camp.spend(boat, "Tue", "Lotte: boat", 95)
    print("available", camp.available("trips"))
    camp.show()
```

```text
$ python3 step4.py
in the envelope 170 | available 70
refused: 90 wanted, 70 available in trips
refused: 100 in trips are promised: Emil: a new stove
available 75
camp_fees -350  deposits 480  food 120  owed_to_parents -480  spent 155  trips 75 | sum 0
```

`reserve` asks and writes inside one database transaction that begins with `BEGIN IMMEDIATE`. In SQLite that takes the only pencil in the house, the right to write into this database, and gives it back at the commit. Between the question "is there enough?" and the new row nobody else can write. It's the lock of `BA-24`, as coarse as possible. The boat cost 95, so 170 - 95 = 75 are left, and the hold is gone.

**Break it.** Take the question and the writing apart, and let Emil and Lotte both ask before either of them writes. Save this as `two_hands.py`:

```python
"""Break it: two people ask first and write later, without a hold and with one. Run: python3 two_hands.py"""
import step1, step2, step3, step4

camp = step3.Ledger()
step1.monday(camp)
question = "SELECT amount FROM balance WHERE envelope = 'trips'"
seen = {who: camp.db.execute(question).fetchone()[0] for who in ("Emil", "Lotte")}      # both ask
print("they read", seen)
for who, amount in seen.items():                                                        # then both write
    if amount >= 100:
        camp.post("Tue", f"{who} takes 100", trips=-100, spent=100)
camp.show()
assert camp.db.execute(question).fetchone()[0] == -30

print("-- the same two with step 4")
camp = step4.Ledger()
step1.monday(camp)
for who in ("Emil", "Lotte"):
    print(who, end=" ")
    step2.attempt(camp.reserve, "trips", 100)
assert camp.available("trips") == 70
```

```text
$ python3 two_hands.py
they read {'Emil': 170, 'Lotte': 170}
camp_fees -350  deposits 480  food 120  owed_to_parents -480  spent 260  trips -30 | sum 0
-- the same two with step 4
Emil accepted
Lotte refused: 100 wanted, 70 available in trips
```

Without the hold, 200 left an envelope that held 170, and the sum is still zero. That's the first line of the table in `BA-24`, with two people in place of fifty. With step 4, Lotte hears "no" before anybody has written a line.

<a id="by-39"></a>
## `BY-39` Break It: a Forged Row
<!-- Build Your Own |  | Step 5: an evening check that finds the day on which somebody changed the past -->
Triggers stop a program. They don't stop a person with all rights on the database. So in the evening `close` writes down how much each envelope changed that day, and `check` compares later.

```python
"""Step 5: the evening check, and a close that finds the day of a forged row. Run: python3 step5.py"""
import step1, step3, step4


class Ledger(step4.Ledger):
    def __init__(self):
        super().__init__()
        self.db.execute("CREATE TABLE closed (day TEXT, envelope TEXT, change INTEGER)")

    def day(self, day):
        return dict(self.db.execute("""SELECT envelope, sum(amount) FROM entry JOIN txn ON id = txn_id
                                       WHERE day = ? GROUP BY envelope""", (day,)))

    def close(self, day):                                          # written once, best kept in another place
        self.db.executemany("INSERT INTO closed VALUES (?, ?, ?)", [(day, e, a) for e, a in self.day(day).items()])

    def check(self):
        found = [f"line {n} is off by {s}" for n, s in self.db.execute(
            "SELECT txn_id, sum(amount) FROM entry GROUP BY txn_id HAVING sum(amount) <> 0")]
        for day, in self.db.execute("SELECT DISTINCT day FROM closed").fetchall():
            then, now = dict(self.db.execute("SELECT envelope, change FROM closed WHERE day = ?", (day,))), self.day(day)
            found += [f"{day}, {e}: closed with {then.get(e, 0)}, now {now.get(e, 0)}"
                      for e in sorted({*then, *now}) if then.get(e, 0) != now.get(e, 0)]
        print("\n".join(found) or "nothing found")


def two_days():
    camp = Ledger()
    step1.monday(camp); camp.close("Mon")
    step3.tuesday(camp); camp.close("Tue")
    return camp


if __name__ == "__main__":
    camp = two_days()
    camp.check()
    camp.db.execute("DROP TRIGGER no_update")                      # somebody with all rights
    print("-- one row of line 4 is changed by hand")
    camp.db.execute("UPDATE entry SET amount = -40 WHERE txn_id = 4 AND envelope = 'food'")
    camp.check()
    print("-- the other row as well, so that line 4 adds up again")
    camp.db.execute("UPDATE entry SET amount = 40 WHERE txn_id = 4 AND envelope = 'spent'")
    camp.check()
    print("-- lines 5 and 7 of a new list, both sides, changes that cancel on Tuesday")
    camp = two_days()
    camp.db.execute("DROP TRIGGER no_update")
    for line, amount in ((5, 16), (7, 105)):                       # were 56 and 65
        camp.db.execute("UPDATE entry SET amount = amount / abs(amount) * ? WHERE txn_id = ?", (amount, line))
    camp.check()
```

```text
$ python3 step5.py
nothing found
-- one row of line 4 is changed by hand
line 4 is off by 20
Mon, food: closed with 120, now 140
-- the other row as well, so that line 4 adds up again
Mon, food: closed with 120, now 140
Mon, spent: closed with 60, now 40
-- lines 5 and 7 of a new list, both sides, changes that cancel on Tuesday
nothing found
```

The first forgery is clumsy, and two checks find it. The second one changes both sides, so the line adds up again, and the sum over everything is zero. **Only the closed totals still know that Monday was different.** That's why they belong in another place, where whoever can change the entries can't change them too. The third forgery gets past them as well: 56 + 65 = 121 became 16 + 105 = 121, so Tuesday's totals are right and two lines are lies. Against this kind only checksums help, short numbers computed from each line and all lines before it: [Audit Trails](../audit-trails/README.md).

<a id="by-40"></a>
## `BY-40` Exercises
<!-- Build Your Own |  | Four tasks, from one line to two currencies, with answers that run -->
**1. Saturday (easy).** All children go home. 23 get their 20 euros back. One child broke a lamp, and its 20 stay with the camp, for repairs. Write the line. What's in "Deposits" afterwards, and whose is it?

<details><summary>Answer</summary>

```python
"""Exercise 1: Saturday. 23 children get their deposit back, one broke a lamp. Run: python3 ex1.py"""
import step5

camp = step5.two_days()
camp.post("Sat", "23 deposits back, 20 kept for a lamp", owed_to_parents=480, deposits=-460, repairs=-20)
camp.show()
```

```text
$ python3 ex1.py
camp_fees -350  deposits 20  food 55  owed_to_parents 0  repairs -20  spent 125  trips 170 | sum 0
```

The debt to the parents is 0: 460 went back, and 20 aren't theirs anymore. The envelope "Deposits" still holds 20 euros in notes, and the slip that answers for them now says "repairs". Money can change its owner without moving at all.

</details>

**2. The same receipt again (medium).** In step 2 a repeated key is always refused. A program that lost its answer would like to hear "that's done already, it's line 5". But if the amounts differ, it has to be an alarm. Change `post`.

<details><summary>Answer</summary>

```python
"""Exercise 2: a repeated key is fine if the amounts are the same. Run: python3 ex2.py"""
import step1, step2, step5


class Ledger(step5.Ledger):
    def post(self, day, what, key=None, **sides):
        with self.all_or_nothing():
            old = self.db.execute("SELECT id FROM txn WHERE key = ?", (key,)).fetchone()
            if old is None:
                return super().post(day, what, key, **sides)
            before = dict(self.db.execute("SELECT envelope, amount FROM entry WHERE txn_id = ?", old))
            if before != sides:
                raise ValueError(f"{key} exists with other amounts: {before}")
            return old[0]                                          # done already, nothing to write


camp = Ledger()
step1.monday(camp)
print("line", camp.post("Tue", "Emil: bread", "receipt-7", food=-15, spent=15))
print("line", camp.post("Tue", "Emil: bread", "receipt-7", food=-15, spent=15))
step2.attempt(camp.post, "Tue", "Emil: bread", "receipt-7", food=-51, spent=51)
camp.show()
```

```text
$ python3 ex2.py
line 5
line 5
refused: receipt-7 exists with other amounts: {'food': -15, 'spent': 15}
camp_fees -350  deposits 480  food 105  owed_to_parents -480  spent 75  trips 170 | sum 0
```

The question for the old line stands inside `all_or_nothing`, so no second program can write the same key between the question and the insert.

</details>

**3. A closed day (medium).** Emil finds a receipt of Monday after Monday was closed. Refuse lines for closed days, and show what he writes instead.

<details><summary>Answer</summary>

```python
"""Exercise 3: a closed day takes no more lines. Run: python3 ex3.py"""
import step1, step2, step5


class Ledger(step5.Ledger):
    def post(self, day, what, key=None, **sides):
        with self.all_or_nothing():                                # a close can't slip in between
            if self.db.execute("SELECT 1 FROM closed WHERE day = ?", (day,)).fetchone():
                raise ValueError(f"{day} is closed, use today and name the old day in the text")
            return super().post(day, what, key, **sides)


camp = Ledger()
step1.monday(camp)
camp.close("Mon")
step2.attempt(camp.post, "Mon", "Emil: a forgotten receipt", food=-10, spent=10)
step2.attempt(camp.post, "Tue", "Emil: a forgotten receipt of Mon", food=-10, spent=10)
camp.check()
camp.show()
```

```text
$ python3 ex3.py
refused: Mon is closed, use today and name the old day in the text
accepted
nothing found
camp_fees -350  deposits 480  food 110  owed_to_parents -480  spent 70  trips 170 | sum 0
```

Monday's totals stay what they were, so the check finds nothing. Tuesday carries the line, and its text names the old day.

</details>

**4. A trip abroad (hard).** Lotte changes 100 euros into 110 dollars. With one sum over everything, "-100, +110" is refused and "-100, +100" would be accepted, and both answers are nonsense. Make each currency add up alone.

<details><summary>Answer</summary>

```python
"""Exercise 4: a trip abroad. Each currency adds up to zero alone. Run: python3 ex4.py"""
import step1, step2, step5


class Ledger(step5.Ledger):
    def post(self, day, what, key=None, **sides):
        for currency in ("usd", "eur"):
            rest = sum(a for e, a in sides.items() if e.endswith("_usd") == (currency == "usd"))
            if rest:
                raise ValueError(f"off by {rest} {currency}: {what}")
        return super().post(day, what, key, **sides)


camp = Ledger()
step1.monday(camp)
step2.attempt(camp.post, "Wed", "100 euros become 110 dollars", trips=-100, trips_usd=110)
step2.attempt(camp.post, "Wed", "100 euros become 110 dollars", trips=-100, exchange=100, trips_usd=110, exchange_usd=-110)
for envelope in ("trips", "trips_usd", "exchange", "exchange_usd"):
    print(envelope)
    camp.statement(envelope)
```

```text
$ python3 ex4.py
refused: off by 110 usd: 100 euros become 110 dollars
accepted
trips
  1 Mon  24 families pay for the camp    150   150
  3 Mon  Lotte: 20 more for the ferry     20   170
  5 Wed  100 euros become 110 dollars   -100    70
trips_usd
  5 Wed  100 euros become 110 dollars    110   110
exchange
  5 Wed  100 euros become 110 dollars    100   100
exchange_usd
  5 Wed  100 euros become 110 dollars   -110  -110
```

The two exchange envelopes hold +100 euros and -110 dollars. They say what the exchange cost, and together they're worth zero only at the rate of that day.

</details>

The other programs of this page need PostgreSQL 17: `books.py` prints the four months of the teapot, the refusals, the bytes and the nightly check, `race.py`, `overdraft.py`, `hot_account.py`, `hot_flush.py` and `balance_cost.py` the races and measurements, `migrate.py` the move from a balance column to a ledger. Set `PGBIN` to the folder of your PostgreSQL programs. `match.py` needs only Python.

# Reference
What people get wrong, the entries of common events, the words, and where each number comes from.

<a id="rf-41"></a>
## `RF-41` What People Get Wrong
<!-- Reference | Look things up | Nine sentences that sound right -->
| People say | It's rather like this |
|---|---|
| "Debit means minus" | It means left column. A debit makes the bank account in your own books grow |
| "It adds up to zero, so it's right" | It's complete. Of eight mistakes in `PR-26` the zero found one |
| "We have a history table, that's a ledger" | A history says that a number changed. It doesn't say where the other side went |
| "A ledger makes overdrafts impossible" | Fifty of fifty went through in `BA-24`. The limit needs a lock or a condition |
| "REPEATABLE READ is enough for that" | Not if each writes rows of its own |
| "Store amounts as decimals to be safe" | Whole cents and exact decimals are both safe. Floating point isn't: [Money & Precision](../money-precision/README.md) |
| "The balance in the ledger is the money in the bank" | It's a claim about it. The bank has its own list |
| "Fix the wrong row, it's only one digit" | Then every report that was sent is wrong without a reason. Reverse it and book again |
| "Customers' money in our account is our cash" | It's a debt that happens to lie in your box |

Sources: the topics named in the table.

<a id="rf-42"></a>
## `RF-42` Entry Patterns
<!-- Reference |  | Thirteen events of a platform and their entries -->
| Event | Debit | Credit |
|---|---|---|
| Card payment captured | card clearing 129.90 | owed to shop 125.83, fee revenue 4.07 |
| Network pays | bank 64.90 | card clearing 64.90 |
| Network keeps its own fee of 1.10 | network costs 1.10 | card clearing 1.10 |
| Refund | owed to shop 65.00 | card clearing 65.00 |
| Payout created | owed to shop 60.83 | in transit 60.83 |
| Payout confirmed | in transit 60.83 | bank 60.83 |
| Payout refused | in transit 60.83 | owed to shop 60.83 |
| Payout sent back after "paid" | bank 60.83 | owed to shop 60.83 |
| Dispute opened | owed to shop 15.00 | bank 15.00 |
| Dispute lost | nothing more, if the shop pays it | |
| Shop vanished with a debt of 15.00 | losses 15.00 | owed to shop 15.00 |
| Reserve held back | owed to shop 10.00 | reserve 10.00 |
| Money from an unknown sender | bank 40.00 | unknown receipts 40.00 |

**Formulas**: sum of all entries = 0, per transaction and per currency. Balance = last snapshot + entries after it. Highest rate on one row = 1 / time the lock is held. Available = posted - reserved.

Sources: **calc** from `MF-09` and `MF-10`, the other amounts are set.

<a id="rf-43"></a>
## `RF-43` Glossary
<!-- Reference |  | Terms with their place at the camp -->
| Term | Meaning | At the camp |
|---|---|---|
| Entry, posting | one amount on one account | one side of a line |
| Transaction, journal entry | entries that belong together and add up to zero | a line |
| Debit, credit | left and right column. Here plus and minus | where it is, whose it is |
| Clearing account | stands between two events and should empty itself | the notes in Emil's pocket on his way to the shop |
| Trial balance | all accounts with their sums, total zero | adding up all envelopes |
| Reversal | a transaction with the opposite signs of an earlier one | the opposite line |
| Reconciliation | comparing with somebody else's list | counting the notes |
| Hold, reservation | part of a balance that's promised | "100 for the boat" |
| Write skew | two programs each check a rule, each write their own row, and together break it | both look into the envelope, both take the last 20 |
| Hot account | an account that many transactions change at once | the one envelope everybody needs |
| Close | the moment after which a period no longer changes | the letter to the parents |

Sources: common usage in accounting and databases.

<a id="rf-44"></a>
## `RF-44` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Stripe, "Ledger: Stripe's system for tracking and validating money movement" [link](https://stripe.com/blog/ledger-stripe-system-for-tracking-and-validating-money-movement) | `read` |
| <a id="r2"></a>2 | Square, "Books, an immutable double-entry accounting database service", 16 October 2019 [link](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/) | `read` |
| <a id="r3"></a>3 | Uber, "Migrating a Trillion Entries of Uber's Ledger Data from DynamoDB to LedgerStore", 11 April 2024 [link](https://www.uber.com/blog/migrating-from-dynamodb-to-ledgerstore/) | `read` |
| <a id="r4"></a>4 | TigerBeetle Docs, "Data Modeling" [link](https://docs.tigerbeetle.com/coding/data-modeling/) | `read` |
| <a id="r5"></a>5 | TigerBeetle Docs, "Two-Phase Transfers" [link](https://docs.tigerbeetle.com/coding/two-phase-transfers/) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17 manual, 13.2 Transaction Isolation [link](https://www.postgresql.org/docs/17/transaction-iso.html) | `read` |
| <a id="r7"></a>7 | PostgreSQL 17 manual, 5.12 Table Partitioning, Limitations [link](https://www.postgresql.org/docs/17/ddl-partitioning.html) | `read` |
| <a id="r8"></a>8 | TigerBeetle Docs, "Requests", batch sizes [link](https://docs.tigerbeetle.com/coding/requests/) | `read` |
| <a id="r9"></a>9 | TigerBeetle Docs, "Transfer" and "Account" [link](https://docs.tigerbeetle.com/reference/transfer/) | `read` |
| <a id="r10"></a>10 | PostgreSQL 17 manual, 65.6 Database Page Layout [link](https://www.postgresql.org/docs/17/storage-page-layout.html) | `read` |
| <a id="r11"></a>11 | PostgreSQL 17 manual, F.23 pageinspect [link](https://www.postgresql.org/docs/17/pageinspect.html) | `read` |
| <a id="r12"></a>12 | mBank, "Description of the CAMT.053.001.08 daily statement file format", with an example [link](https://www.mbank.pl/pdf/msp-korporacje/bankowosc-elektroniczna/description-of-the-camt.053.001.08-daily-statement-file-format.pdf) | `read` |
| <a id="r13"></a>13 | ING, "Sample Files NL CAMT.053" [link](https://assets.ing.com/m/19ba05999348c5c7/original/Sample-Files-CAMT.pdf) | `read` |
| <a id="r14"></a>14 | Chapter 11 trustee of Synapse Financial Technologies, status report, 13 June 2024, case 1:24-bk-10646, document 268 [link](https://www.cravath.com/a/web/35oE6X3To78RBSqhCBM2t5/9bU16A/9890-268-06_13_2024-pacer268-main-document-012731-00001-central-district-of-california.pdf) | `read` |
| <a id="r15"></a>15 | The same, status report of 8 January 2025, document 474 [link](https://cravath.com/a/web/nPS3L91uPQPUZ8onarxmyt/9NsX2A/9890-474-01_08_2025-pacer474-main-document-012731-00001-central-district-of-california.pdf) | `read` |
| <a id="r16"></a>16 | CFPB, enforcement action "Synapse Financial Technologies, Inc.", 21 August 2025 [link](https://www.consumerfinance.gov/enforcement/actions/synapse-financial-technologies-inc/) | `read` |
| <a id="r17"></a>17 | CFPB, Civil Penalty Fund, list of allocations, read on 23 December 2026 [link](https://www.consumerfinance.gov/enforcement/payments-harmed-consumers/civil-penalty-fund/) | `read` |
| <a id="r18"></a>18 | FDIC, "Recordkeeping for Custodial Accounts", proposed rule, 2 October 2024 [link](https://www.federalregister.gov/documents/2024/10/02/2024-22565/recordkeeping-for-custodial-accounts) | `read` |
| <a id="r19"></a>19 | SEC v. Bankman-Fried, complaint, 13 December 2022, case 1:22-cv-10501, paragraphs 32 to 42 [link](https://www.sec.gov/files/litigation/complaints/2022/comp-pr2022-219.pdf) | `read` |
| <a id="r20"></a>20 | CFTC v. Bankman-Fried and others, amended complaint, 21 December 2022, case 1:22-cv-10503, paragraphs 3, 6 and 49 [link](https://www.cftc.gov/media/8021/enfftxcomplaint121322/download) | `read` |
| <a id="r21"></a>21 | Bates and others v. Post Office Ltd, judgment no. 6, technical appendix, 16 December 2019, [2019] EWHC 3408 (QB), paragraphs 128 to 140 and 163 to 174 [link](https://www.judiciary.uk/wp-content/uploads/2019/12/bates-v-post-office-appendix-1.pdf) | `read` |
| <a id="r22"></a>22 | Federal Register, all FDIC documents that contain "custodial deposit accounts", newest first. The newest is of 20 November 2024 and gives more time for comments. Asked on 23 December 2026 [link](https://www.federalregister.gov/api/v1/documents.json?conditions%5Bterm%5D=%22custodial+deposit+accounts%22&conditions%5Bagencies%5D%5B%5D=federal-deposit-insurance-corporation&order=newest&fields%5B%5D=title&fields%5B%5D=publication_date&fields%5B%5D=type&per_page=20) | `read` |
| <a id="r23"></a>23 | Courthouse News Service, "Second Circuit denies Sam Bankman-Fried's bid to overturn FTX crypto fraud conviction", 12 June 2026 [link](https://www.courthousenews.com/second-circuit-denies-sam-bankman-frieds-bid-to-overturn-ftx-crypto-fraud-conviction/) | `read` |
| <a id="r24"></a>24 | TigerBeetle 0.16.66, `src/tigerbeetle.zig`, `Transfer` [link](https://raw.githubusercontent.com/tigerbeetle/tigerbeetle/0.16.66/src/tigerbeetle.zig) | `read` |
| <a id="r25"></a>25 | Stripe Docs, "Receive payouts", section "Payout failures", read on 23 December 2026 [link](https://docs.stripe.com/payouts?locale=en-US) | `read` |
| <a id="r26"></a>26 | US Attorney's Office, Southern District of New York, statement on the conviction of Samuel Bankman-Fried, 2 November 2023, archived copy [link](https://web.archive.org/web/2024/https://www.justice.gov/usao-sdny/pr/statement-us-attorney-damian-williams-conviction-samuel-bankman-fried) | `read` |
| <a id="r27"></a>27 | US Department of Justice, "Samuel Bankman-Fried Sentenced to 25 Years for His Orchestration of Multiple Fraudulent Schemes", 28 March 2024, archived copy [link](https://web.archive.org/web/2024/https://www.justice.gov/opa/pr/samuel-bankman-fried-sentenced-25-years-his-orchestration-multiple-fraudulent-schemes) | `read` |
