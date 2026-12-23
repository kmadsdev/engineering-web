<!-- AD-07.65 | deep | M -->
# Expand & Contract
`AD-07.65` [System Design](../../README.md) › Service Boundaries › System Evolution · about 67 minutes

How to change something that others are using right now, without closing it. You put the new thing next to the old one, let everybody move over, and take the old one away when nobody needs it any more. Teams change databases, messages and public interfaces this way, every day. After this page you can rename a column under full load, take each step back, and say on which day the old one may go.

**Needs**: [Rolling Updates](../../../devops-platform/release-strategies/rolling-updates/README.md). **Leads to**: [Live Data Migration (Dual Writes)](../live-data-migration/README.md), [Online Schema Changes](../../../data-storage/day-to-day-operations/online-schema-changes/README.md), [Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md), [Schema Registry & Evolution](../../../data-engineering/serialization-formats/schema-registry-evolution/README.md), [Deprecation & Sunset](../deprecation-sunset/README.md).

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
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Forty Keys, One Lock</a></td><td>Why a change of one minute locks 40 people out</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Locks in One Chain</a></td><td>How the old key and the new key both open the gate</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Fortieth Key</a></td><td>How she finds the one person who isn't in anybody's mind</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Gate to the Program</a></td><td>Which part of a computer system is the lock, the key and the bin man</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- Two Versions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Two Versions</h3>
    <h8>The rollout</h8></td>
    <td nowrap><code>VC-05</code></td><td><a href="#vc-05">Two Programs, One Table</a></td><td>Why old and new code always work side by side for a while</td></tr>
    <tr><td nowrap><code>VC-06</code></td><td><a href="#vc-06">What One Step Costs</a></td><td>How many requests fail if the column changes in one moment</td></tr>
    <!-- The Six Steps -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Six Steps</h3>
    <h8>Expand, migrate, contract</h8></td>
    <td nowrap><code>PH-07</code></td><td><a href="#ph-07">Six Steps</a></td><td>Which program reads and writes what at each moment</td></tr>
    <tr><td nowrap><code>PH-08</code></td><td><a href="#ph-08">Writing Both, Filling the Rest</a></td><td>Who writes the new form, and how 20 million old rows get it</td></tr>
    <tr><td nowrap><code>PH-09</code></td><td><a href="#ph-09">Reading the New, and the Way Back</a></td><td>What a rollback needs after each step</td></tr>
    <tr><td nowrap><code>PH-10</code></td><td><a href="#ph-10">Taking the Old One Away</a></td><td>Two questions before the step that can't be taken back</td></tr>
    <tr><td nowrap><code>WH-11</code></td><td><a href="#wh-11">When One Step Is Enough</a></td><td>What the six steps cost, and the changes that don't need them</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>On the clock</h8></td>
    <td nowrap><code>SM-12</code></td><td><a href="#sm-12">65 Days in Slow Motion</a></td><td>What happens to one row and 24 servers from the first step to the last</td></tr>
    <tr><td nowrap><code>SM-13</code></td><td><a href="#sm-13">Two Changes in One Minute</a></td><td>How the new column gets an old name, and why the filling doesn't see it</td></tr>
    <!-- Inside PostgreSQL -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Inside PostgreSQL</h3>
    <h8>Locks, bytes, errors</h8></td>
    <td nowrap><code>PS-14</code></td><td><a href="#ps-14">What Each Statement Costs</a></td><td>Which ALTER TABLE is a matter of milliseconds and which reads or writes every row</td></tr>
    <tr><td nowrap><code>PS-15</code></td><td><a href="#ps-15">Dropped, Not Gone</a></td><td>What's still on the disk after DROP COLUMN</td></tr>
    <tr><td nowrap><code>PS-16</code></td><td><a href="#ps-16">Four Errors to Recognize</a></td><td>What a program sees when a step came too early</td></tr>
    <!-- Other Contracts -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Other Contracts</h3>
    <h8>Beyond the table</h8></td>
    <td nowrap><code>OC-17</code></td><td><a href="#oc-17">Messages, Flags & New Values</a></td><td>Why the readers go first when a message changes</td></tr>
    <tr><td nowrap><code>OC-18</code></td><td><a href="#oc-18">Programs That Aren't Yours</a></td><td>How to tell strangers that the old form will end</td></tr>
    <tr><td nowrap><code>OC-19</code></td><td><a href="#oc-19">How Long Is Silence?</a></td><td>How many quiet days prove that nobody uses the old form</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Knight Capital, 1 August 2012</a></td><td>A flag with an old meaning, and one server that still knew it</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Reddit, 14 March 2023</a></td><td>The other side did everything right, and one user was never counted</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">GitLab's Three Releases</a></td><td>A company that made the last step a rule, with a date in the code</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one program to 24</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">A Column, Renamed</a></td><td>The smallest failure, then the same one on 24 servers</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">The Six Steps</a></td><td>Four versions of the program, and not one error</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Break It & Count</a></td><td>Leave out one rule at a time, then find the last caller</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>Four tasks, from a sum to a trigger</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Formulas & Glossary</a></td><td>The sums of this page, and its words</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A gate with 40 keys. No computer needed.

<a id="id-01"></a>
## `ID-01` Forty Keys, One Lock
<!-- The Idea | A scene | Why a change of one minute locks 40 people out -->
Behind a gate lie 39 small gardens. One padlock on a chain keeps the gate closed, and 40 keys to it are in 40 pockets. The lock is old and can be opened with a hairpin. Mrs. Petrescu looks after the gate, and she has bought a better one.

![Dozens of small gardens with sheds and hedges on a slope, seen from above, with a row of houses behind them](./figures/gardens.jpg)
*Figure 1: Small gardens like these belong to many people, and each comes on another day. Nobody ever meets all of them at once. Photo: Anthony O'Neil, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Allotment_Gardens_-_geograph.org.uk_-_4663755.jpg). Scaled down.*

Changing a padlock takes a minute. So on Sunday at noon she takes the old one off and hangs up the new one.

![Three pictures of the gate. Mrs. Petrescu changes the lock at noon. Ida's old key doesn't fit at four. At six the old lock is back, and three people with new keys are locked out](./figures/sunday.svg)
*Figure 2: The lock changes in a minute. The keys in 40 pockets don't.*

At four Ida comes to water her tomatoes, and her key doesn't fit. By six, three people have fetched a new key from Mrs. Petrescu, and the others are standing in the street. She gives up and hangs the old lock back. Now the three with the new key can't get in.

There's no good minute for this change. At noon the 40 with the old key are locked out, and after the change back those with the new one. She could hand out all the new keys first, and change the lock afterwards. But then she has to reach every single one of the 40, and she'd find out whom she missed when they stand in the street. The lock is one thing in one place, and the keys are 40 things in 40 places. They can't change in the same moment.

<a id="id-02"></a>
## `ID-02` Two Locks in One Chain
<!-- The Idea |  | How the old key and the new key both open the gate -->
The next Sunday Mrs. Petrescu has a better idea. She doesn't replace the lock. She hangs the new one **into the chain next to the old one**, so that the chain is held together by both. Whoever opens either of the two has the gate open.

![A garden gate with tomatoes behind its bars, closed with a chain. The ends of the chain are joined by two padlocks that hang in each other, an old yellow one and a new blue one. Ida opens the old one, Mrs. Petrescu has the key for the new one](./figures/two-locks.svg)
*Figure 3: Two locks that hang in each other. Opening one of them is enough, so nobody is locked out on any day of the change.*

Now she has time. The change has three parts, and none of them locks anybody out:

1. **Add** the new lock. All 40 old keys still open the gate.
2. **Move** people over. Whoever meets her gets a new key, and she ticks a name on her list. This takes weeks, and that's fine.
3. **Remove** the old lock, when nobody uses it any more.

As long as both locks hang there, she can also stop. If the new lock turns out to be bad, she takes it off again, and people go on with the old keys they still have. Only the third part can't be taken back so easily: once the old keys are thrown away, the old lock is of no use to anybody.

It has a price. While both hang there, the gate is only as safe as the older lock, and a hairpin still opens it. So the third part matters. Someone who stops after the second has bought a new lock and gained nothing.

<a id="id-03"></a>
## `ID-03` The Fortieth Key
<!-- The Idea |  | How she finds the one person who isn't in anybody's mind -->
Three weeks later, on a Sunday, all 39 gardeners are ticked. Mrs. Petrescu already has the pliers in her hand. But her list has 40 lines, and on the last one stands only the word *bins*.

![Three pictures. On Sunday Mrs. Petrescu wants to take the old lock off, but line 40 of her list has no name. On Tuesday at six Tomasz tears the paper strip on the old lock. She gives him the new key](./figures/fortieth.svg)
*Figure 4: The strip finds the one person whom nobody had thought of.*

She puts the pliers away and glues a thin strip of paper over the keyhole of the old lock. Whoever opens it has to tear the strip.

![Two large padlocks. On the left the strip of paper over the keyhole is whole, on the right it's torn in the middle](./figures/strip.svg)
*Figure 5: The list says who has a new key. The paper strip says whether somebody still uses the old one, and that's a different question.*

On Tuesday morning the strip is torn. Tomasz empties the bins, every fourth Tuesday, at six in the morning. He was given a key years ago, nobody told him about a new lock, and nobody thought of him. If the old lock had gone on Sunday, his truck would have stood in front of a closed gate two days later.

He gets his new key. But maybe he isn't the last one. So she sets a rule: the old lock comes off when the strip has stayed whole for **five weeks**. Why five? The rarest visitor she knows comes every four weeks. After five weeks of silence, he must have been here once, and he used the new key.

On day 58 of the two locks, five weeks after Tomasz tore the strip, she takes the old lock off. Nobody notices. That's what a good change looks like.

<a id="id-04"></a>
## `ID-04` From the Gate to the Program
<!-- The Idea |  | Which part of a computer system is the lock, the key and the bin man -->
A web shop keeps its customers in a **table**, a large list with columns, just like one on paper. One column is called `name` and holds "Ana Maria Silva". Now the shop wants two columns, the first name and the last name, so that a letter can begin with "Dear Ana".

The column is the lock. The keys are in the **programs**: the lines of code that ask for `name`. The shop runs the same program on 24 computers, and a few other programs also read the table, such as one that prints letters once a month. If the column changes in one moment, all of them stand in front of a closed gate.

![On the left the servers not changed yet, those already changed and a monthly job. On the right a table with the old column name and the new columns first_name and last_name. The first and the last use the old column, the changed servers the new ones](./figures/programs.svg)
*Figure 6: The table holds the same name twice for a while. Each program uses the form that it knows, and the monthly job is Tomasz.*

| Word | At the gate | In plain words |
|---|---|---|
| **Table, column** | the gate, the lock on it | a list in the database, and one kind of entry in it |
| **Program** | somebody with a key | code that asks for the column by its name |
| **Contract** | "this key opens this gate" | what others rely on: a name, a form, an address |
| **List of users** | the ticks | the programs that you know of |
| **Last use** | the paper strip, torn or whole | a note of who still asked for the old column, and when |
| **Expand** | hang the second lock into the chain | add the new form, and leave the old one alone |
| **Migrate** | hand out new keys, tick the names | move the programs and the old data to the new form |
| **Contract** (the last step) | take the old lock off | remove the old form when nobody uses it |
| **Rollback** | hang everything back as it was | return to the program from before |

The word *contract* has two meanings here, and engineers use both: an agreement, and to become smaller. *Expand and contract* means to make wider and then narrow again.

**Where the picture stops being true.** A lock holds nothing, a column holds data. When a second lock is hung up, it works at once. When a second column is added, it's **empty**, and 20 million old names have to be copied into it. And while both columns exist, every change of a name has to reach both, or one of them tells an old story. Nobody at the gate has this trouble. Most of what can go wrong in Level 3 comes from it.

**Where you've met it.** You change a phone number: for some months both phones are switched on, you write to everybody, and you note who still calls the old one. An app says "please update to go on": that's the end of the third part, and you were on the list. And when a country prints new banknotes, the old ones are good for some time longer.

**In one breath**: never change something that others are using in one step. Put the new next to the old, move everybody over in their own time, and take the old away only when it's been silent for longer than its rarest visitor stays away. Until then you can always go back.

How do 24 computers get a new program while the shop is open, and in which order must the table and the programs change?

# Level 2: How it works
The gate becomes the web shop Maré. The keys are lines of code now, and instead of 40 people who come now and then, 1,200 requests a second come through. This is the way of one of them:

![Ana's phone sends a request to one of 24 servers. The server sends a query to the database and gets one row of the table customers back](./figures/request.svg)
*Figure 7: Every one of the 24 servers has its own copy of the program. The table exists once.*

1. Ana opens her account on her phone. The request goes to any one of the 24 servers.
2. The program on this server asks the database: `SELECT name FROM customers WHERE id = 88213`.
3. The database finds her row and sends back "Ana Maria Silva".
4. The program builds the page and sends it to her phone.

If the table has no column `name` at that moment, step 3 is an error, and Ana sees a broken page.

These words come up from here on:

- A **server** is a computer that answers others over a network. Here it means one running copy of the program. A **request** is one question to it.
- A **database** keeps the tables. A **query** is a question or an order to it, written in the language SQL. The database here is PostgreSQL, version 17.
- A **row** is one line of a table: one customer. `NULL` is an entry that's empty, and `NOT NULL` is a rule on a column: whoever tries to store an empty entry there gets an error.
- `SELECT` reads rows, `UPDATE` changes them, `INSERT` adds one. `SELECT *` asks for *all* columns, whatever they are.
- To **deploy** is to bring a new version of the program to the servers. In a **rolling** deploy they get it one after the other, so that the rest keeps working.
- The **schema** is the form of the tables: which columns there are, and what they may hold.
- To **backfill** is to write the new column for the rows that existed before it.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Table `customers` | 20 M rows | set, as on the shop's other pages |
| Servers with the program | 24 | set |
| Rolling deploy | one server after the other, 15 s each, 6 minutes in all | set |
| Requests that need a customer's name | 1,200/s, which is 50/s per server | set |
| Changes of a name | 1/s, and 5 of 100 are corrected within a minute | set |
| Backfill | groups of 5,000 rows, one every 0.5 s with its pause | set, the work inside is measured [below](#ps-14) |
| Rarest reader of the old column | the monthly letters, every 28 days | set |
| Example | customer 88,213, `name` = "Ana Maria Silva", becomes `first_name` = "Ana", `last_name` = "Maria Silva" | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

The rule of the example is simple: everything before the first space is the first name. For Ana it's wrong, because "Ana Maria" are both her first names. A program can't know that. It can only write down a guess, and ask her the next time she's there. Joining the two parts with a space always gives the old text back, and that's what makes the way back possible.

<a id="vc-05"></a>
## `VC-05` Two Programs, One Table
<!-- Two Versions | The rollout | Why old and new code always work side by side for a while -->
Servers get a new program one after the other, because a shop that restarts all of them at once is closed for that time. The price is a time in which both versions are alive. Here it lasts 6 minutes, and during all of it a customer's first request may reach the new program and the next one the old.

![24 servers in two rows of twelve. The first nine carry the letter B, the other fifteen A. All of them work on one table](./figures/rollout.svg)
*Figure 8: The servers change one by one. The table exists only once, so it has to suit both programs.*

The servers can't all change at once, and the table can't change in parts. So every version of the table has to work with **two** programs: the one that's leaving and the one that's coming. You can draw this as a small table and check it before you write any code:

| | table has only `name` | table has both | table has only the new form |
|---|---|---|---|
| **old program** (uses `name`) | works | works | fails |
| **new program** (uses the new form) | fails | works, once the columns are filled | works |

A path from the left column to the right one, on which no running program ever stands on "fails", goes through the middle. That's all of expand and contract in one picture. The rest is care.

The same holds for the way back. A rollback is a rollout in the other direction, and it's needed at the worst moment. A change of the table that only the new program understands takes it away.

<a id="vc-06"></a>
## `VC-06` What One Step Costs
<!-- Two Versions |  | How many requests fail if the column changes in one moment -->
Suppose that somebody does change the column in one step: add the new columns, fill them, drop `name`, all in one moment. Before that moment the new program fails, after it the old one. When is the best time?

![Three curves over the 360 seconds of a rollout. If the change comes at the start, the share of failing requests falls from 100 percent to nearly zero. At the end, it climbs from zero to 96 percent. In the middle, it climbs to 50 percent and falls again](./figures/one-step.svg)
*Figure 9: There's no good moment. A change at the start fails the old servers, one at the end the new ones. In the middle both fail in turn (the green line lies on the other two). Computed by build/step2.py.*

By hand, for a change at the start: the first server is broken for 15 s until it gets its new program, the second for 30 s, the last for 360 s. That's 15 × (1 + 2 + ... + 24) = 15 × 300 = 4,500 seconds in which some server is broken, at 50 requests a second each:

```
at the start    15 s x 300 x 50/s = 225,000 failed requests    52.1 % of 432,000
in the middle   15 s x 144 x 50/s = 108,000                    25.0 %
at the end      15 s x 276 x 50/s = 207,000                    47.9 %
```

Even at the best moment, 108,000 requests fail within six minutes. And this still leaves out that nobody can fill 20 million rows in a moment: a single order that rewrites all of them holds on to every row until it's finished.

A faster rollout makes the number smaller and never zero. Zero needs either a closed shop or the six steps.

<a id="ph-07"></a>
## `PH-07` Six Steps
<!-- The Six Steps | Expand, migrate, contract | Which program reads and writes what at each moment -->
The way through the middle has three changes of the table and three deploys. Four versions of the program take part, and each knows how to live with its neighbors:

| Program | Reads | Writes |
|---|---|---|
| **A**, the old one | `name` | `name` |
| **B** | `name` | both |
| **C** | the new form | both |
| **D**, the new one | the new form | the new form |

![Bars over time. Program A gives way to B, B to C, C to D, and neighbors overlap. The old column is written until D runs and is dropped much later. The new columns are incomplete until the old rows are filled, and only then does C read them](./figures/phases.svg)
*Figure 10: Where two bars overlap, two programs run at the same time. Below each overlap stands a column that both can use.*

1. **Add** two empty columns. Program A doesn't look at them.
2. **Deploy B.** It still reads the old column, and writes every change into both forms.
3. **Fill** the old rows, group by group. If the old column has an index, a sorted list for quick searching, the new ones get theirs. Then count the rows in which the two forms differ. It has to be 0.
4. **Deploy C.** It reads the new form, and still writes both. The old column stays right, in case you have to go back.
5. **Deploy D**, when nobody reads `name` any more. It writes only the new form.
6. **Drop** the old column, when nobody wants to go back to C any more.

Step 1 is *expand*, steps 2 to 5 are *migrate*, step 6 is *contract*. Danilo Sato described the pattern in 2014 as *parallel change, also known as expand and contract*, and counts most reworkings of a database among its uses. [[1]](#r1)

Each step is a few lines of SQL. Lines that begin with `--` are remarks for people. The file runs as it stands here, on PostgreSQL 17:

```sql
-- 1 Expand. Give up after a second instead of making everybody wait
SET lock_timeout = '1s';
ALTER TABLE customers ADD COLUMN first_name text, ADD COLUMN last_name text;

-- 2 Program B writes both forms
UPDATE customers SET name = 'Ana Maria Silva', first_name = 'Ana', last_name = 'Maria Silva' WHERE id = 88213;

-- 3 Fill the old rows. This is one group of 5,000 numbers. A loop runs it for each group, each as its own transaction
UPDATE customers SET first_name = split_part(name, ' ', 1), last_name = substr(name, length(split_part(name, ' ', 1)) + 2)
 WHERE id >= 85001 AND id < 90001 AND rtrim(first_name || ' ' || last_name) IS DISTINCT FROM rtrim(name);
-- An index on name needs a partner on the new columns. Its build waits for older transactions, so it runs without the limit
SET lock_timeout = 0;
CREATE INDEX CONCURRENTLY customers_by_last_name ON customers (last_name, first_name);
-- The gate before step 4: this has to be 0
SELECT count(*) AS differ FROM customers
 WHERE rtrim(first_name || ' ' || last_name) IS DISTINCT FROM rtrim(name);

-- 4 Program C reads the new form and still writes both
SELECT first_name, last_name FROM customers WHERE id = 88213;

-- 5 Program D knows only the new form. First the old column has to allow empty. A new day is a new session, so set the limit again
SET lock_timeout = '1s';
ALTER TABLE customers ALTER COLUMN name DROP NOT NULL;
INSERT INTO customers (id, first_name, last_name) VALUES (88214, 'Rui', 'Costa');

-- 6 Contract
SET lock_timeout = '1s';
ALTER TABLE customers DROP COLUMN name;
```

- `ALTER TABLE` changes the table itself: it adds a column, removes one, or changes a rule.
- `lock_timeout = '1s'` means: if somebody else is using the table and you can't have it within a second, give up with an error. Then try again. The setting is forgotten when you sign out, so each day sets it anew.
- `split_part(name, ' ', 1)` is the text before the first space, `substr(...)` is the rest.
- `a IS DISTINCT FROM b` means "a and b are different", and it also counts an empty entry as different from a name. `||` joins two texts, and `rtrim` cuts off spaces at the end.
- **The comparison joins the two parts, and doesn't split the name again.** Once C runs, Ana can enter "Ana Maria" and "Costa" herself. Joined, that's still her `name`, so the row counts as right. A comparison that splits would call it wrong, and the next filling would undo what she typed.

- **What else hangs on `name`?** Look before step 4. An *index* is a second list, sorted by one column, with which the database finds a name without reading 20 million rows. PostgreSQL drops an index together with its column and says nothing, so the new columns need their own before C asks for them. `CONCURRENTLY` builds it while the shop goes on. But it waits until older transactions have ended, so the limit of a second is switched off for it. If the build fails, it leaves an invalid index that you have to drop. [[16]](#r16) A *view* is a stored query with a name of its own. If one uses `name`, the drop fails with a hint to use `CASCADE`, which would remove the view as well. Look at what depends on the column before you follow the hint. [[4]](#r4)
- **Why B and C can't be one program.** A program that reads the new form and writes both would stand next to A during its rollout. A writes only `name`, so its changes would be missing from what the new program shows.
- **Why C and D can't be one.** D writes only the new form. Next to it, B still reads `name` and would show old names.
- **Why the columns may be empty at first.** Program A adds customers without knowing the new columns. If they were `NOT NULL`, each new customer would be refused. The same trap waits at the other end: before D runs, the old column has to give up its own `NOT NULL`. [It's step 5 in the file](#ps-16).

The versions don't have to be four releases of the code. Many teams put B, C and D into one release and switch between them with a [feature flag](../../../devops-platform/release-strategies/feature-flags/README.md), a setting that every server reads while it runs, such as `names = C`. It makes each step faster, and changes nothing about the order: the servers don't all notice the new setting in the same moment.

<a id="ph-08"></a>
## `PH-08` Writing Both, Filling the Rest
<!-- The Six Steps |  | Who writes the new form, and how 20 million old rows get it -->
From step 2 on, each change of a name has to reach both forms. There are two places where this can happen:

| | In the program | In the database, with a trigger |
|---|---|---|
| How | the `UPDATE` names all three columns | the database runs a small function at every change of `name` |
| Reaches | the programs that were changed | every writer: program A, scripts, a person who types SQL by hand |
| Weakness | a forgotten script writes only one form | it's easily forgotten, and **it overwrites** what a later program knows better |
| Good for | few writers that you all know | many writers, or programs that you can't change |

With a trigger, the mistake of [Two Changes in One Minute](#sm-13) can't happen, because even program A writes both forms. But look at its other side. This is a real run:

```text
$ python3 pg.py trigger
CREATE FUNCTION fill_new_form() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  NEW.first_name := split_part(NEW.name, ' ', 1);
  NEW.last_name  := substr(NEW.name, length(split_part(NEW.name, ' ', 1)) + 2);
  RETURN NEW;
END $$;
CREATE TRIGGER both_forms BEFORE INSERT OR UPDATE OF name ON customers FOR EACH ROW EXECUTE FUNCTION fill_new_form();

program A knows only name, and the new form follows:
  id   |      name       | first_name |  last_name
-------+-----------------+------------+-------------
 88213 | Ana Maria Costa | Ana        | Maria Costa
(1 row)

a later program sends two fields, and the trigger splits the old text again:
UPDATE customers SET name = 'Ana Maria Costa', first_name = 'Ana Maria', last_name = 'Costa' WHERE id = 88213;
  id   |      name       | first_name |  last_name
-------+-----------------+------------+-------------
 88213 | Ana Maria Costa | Ana        | Maria Costa
(1 row)

program D adds a customer without the old column, and the trigger empties the new ones:
INSERT INTO customers (id, first_name, last_name) VALUES (88214, 'Rui', 'Costa');
  id   | name | first_name | last_name
-------+------+------------+-----------
 88214 |      |            |
(1 row)
```

The first run is right, the other two are damage. Ana had typed "Ana Maria" and "Costa" into two new fields, and the trigger split the old text again. And the new customer Rui has no name at all, because D sends no `name` and the trigger splits nothing into nothing. There's no error in either case. So drop the trigger (`DROP TRIGGER both_forms ON customers;`) when the last program that writes only `name` is gone, and in any case before a program offers two fields and before step 5. In general: exactly one form is the **truth** at any moment, and the other is made from it. Until step 4 the truth is `name`, afterwards the new form.

**Filling** is done in small groups. Each group is a transaction of its own, which means that its rows change together and are then free again:

```
20,000,000 rows / 5,000 per group  = 4,000 groups
4,000 groups x 0.5 s               = 2,000 s = 33 minutes
```

- **Small groups**, because an `UPDATE` keeps its rows for itself until it ends. A customer who changes their name in this time waits. A few hundredths of a second aren't noticed, some minutes are. [Both are measured below](#ps-14).
- **A pause between them**, for two reasons. Most databases have a second server that repeats every change and has to keep up. And PostgreSQL writes a changed row anew and clears the old one away later, which needs time, too. [Online Schema Changes](../../../data-storage/day-to-day-operations/online-schema-changes/README.md) has the tools for it.
- **It can stop and go on.** Note the last number that's done. A group that runs twice does no harm, because it only touches rows whose two forms differ.
- **Only after the last A is gone.** While A still runs, it can write a row that was already filled.

If the new form lives in *another database*, one transaction can't hold both writes, and everything becomes harder. That's [Live Data Migration](../live-data-migration/README.md).

<a id="ph-09"></a>
## `PH-09` Reading the New, and the Way Back
<!-- The Six Steps |  | What a rollback needs after each step -->
The step from B to C looks like the big one, because now customers see the new form. It's one of the safest, since C goes on writing the old one. That's what the double work is for: **you pay for the way back as long as you may need it.**

| After step | Back to | What it needs |
|---:|---|---|
| 1 | no new columns | drop them, they're empty |
| 2 | A | deploy A. When B comes back later, fill again: A has written only `name` meanwhile |
| 3 | B is still there | nothing |
| 4 | B | deploy B. Both forms are still written, so nothing has to be filled again |
| 5 | C | deploy C |
| 5 | B, two steps at once | deploy C, wait for the last D, write `name` from the new form in groups as in step 3 (about 33 minutes), count with the query of step 3 until 0 differ, then deploy B. [Exercise 3](#by-26) shows why C can't be left out |
| 6 | C | not possible until the column is back: add it, deploy C, and fill it from the new form |

A rollback of one version is always possible, up to the last step. Two versions at once aren't. So a tool that goes back "to last week's version" needs to know which steps lie in between.

The build at the end plays all of these. `failed` counts requests with an error, `wrong` counts answers with an old name:

```text
$ python3 step4.py back
from B to A, after step 2       0 failed     0 wrong
from C to B, after step 4       0 failed     0 wrong
from D to C, after step 5       0 failed     0 wrong
from D to B, two at once        0 failed    32 wrong
from D to C, after step 6      26 failed     0 wrong
```

The fourth line is the unpleasant one. No request fails, no alarm rings, and customers see their old names.

**Look before you switch.** Program C can compare for a while before it trusts: read both forms, answer with the old one, and count the differences. It's the same idea as [Parallel Run](../parallel-run/README.md), for one column. The count of step 3 finds rows that differ at one moment. This one finds programs that write only one form.

<a id="ph-10"></a>
## `PH-10` Taking the Old One Away
<!-- The Six Steps |  | Two questions before the step that can't be taken back -->
There are two questions, and they belong to two different steps:

- **Before step 5: does anybody still *read* `name`?** When D stops writing it, the column stays there with the names of yesterday. A reader who was forgotten gets no error. The monthly letters would be printed with old names, and nobody would know.
- **Before step 6: could we want to go back to C?** C needs the column to exist. A week without trouble is a usual answer (typ).

At the gate, both were the same step, because a lock that hangs unused goes on working. A column that nobody writes turns into a wrong column. So the five weeks of silence are counted **before step 5**.

| How to find readers | What it finds | What it can't see |
|---|---|---|
| Search the code for `name` | the programs in your repositories | scripts on somebody's laptop, reports, a tool of the finance team, `SELECT *` |
| [Ask the database](#oc-19) which queries it got | everything that has run since the count began | whoever hasn't come yet: the monthly letters |
| Take away the right to read the column | whoever comes, with a clear error, and you can give it back in a second | whoever doesn't come during the test |

The third is a good last test, because it shows who'd be hurt by steps 5 and 6, and can be undone at once. In PostgreSQL each program signs in with a user name, and each user has a list of what they may do. Let the letters sign in as `letters`. `REVOKE` takes all rights on the table away from them, `GRANT` gives back the right to read three columns, and `name` isn't one of them. `BEGIN` and `COMMIT` make both happen in one moment. The last line asks whether it worked:

```sql
BEGIN;
REVOKE ALL ON customers FROM letters;
GRANT SELECT (id, first_name, last_name) ON customers TO letters;
COMMIT;
SELECT has_column_privilege('letters', 'customers', 'name', 'SELECT');   -- must be f, for false
```

- **Taking away only `name` does nothing** as long as `letters` may read the whole table. That's why `REVOKE` takes everything.
- **Rights have more than one source.** A user also has those of its groups and those that everybody has (`PUBLIC`). If the last line says `t`, the test proves nothing. It also stops nobody who comes through a view, because a view normally reads with the rights of its owner.
- **Write down the old rights first.** PostgreSQL's own console `psql` shows them with `\dp customers`. To end the test you have to give all of them back, not only the reading. [[2]](#r2)

How long to wait has an answer that can be computed. It's in [How Long Is Silence?](#oc-19).

<a id="wh-11"></a>
## `WH-11` When One Step Is Enough
<!-- The Six Steps |  | What the six steps cost, and the changes that don't need them -->
The six steps cost three deploys, a backfill, weeks of attention, and code that's written only to be deleted. Not every change needs them.

| Change | Steps | Why |
|---|---|---|
| Add a column that may be empty | 1 and a deploy | nobody has to know it. That's only the *expand* |
| Drop a column that no code uses | a deploy, then the drop | first the code forgets it, then the table |
| Rename a column | think twice, then all six | a new name rarely pays for them. A comment, or another name in the program only, is cheaper |
| Split, merge or change the type of a column | all six | the data itself changes its form |
| Make a rule stricter: `NOT NULL`, shorter text | all but the second column | old programs must first stop writing what will be forbidden |
| A program with one copy, or a shop that may close at night | one step in the closed time | no second version is alive. The way back then is a backup |

The question isn't "how large is the table?". It's "can I change all users of it in the same moment?" Inside one program, the editor renames all uses at once, and it takes a second. Between two programs, nobody does.

![A railway track on gravel with three rails instead of two, seen along the track towards a yard](./figures/dual-gauge.jpg)
*Figure 11: A track with three rails in Gladstone, South Australia. Trains of two widths can use it. Photo: Keith Norgrove, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:South_Australian_Railways_dual-gauge_centraliser,_Gladstone_%28KNorgrove%29.jpg).*

Railways had the same question with their tracks. Where lines with two widths met, a third rail let both kinds of trains use one track. It cost a rail for as long as both kinds were running, and it's the same bargain.

The six steps are known now, with their order and their reasons. What do they look like on the clock? Where do they fail without an error? And what's really on the disk when a column is "gone"?

# Level 3: Under the hood
The same six steps with a clock next to them, then the places where they go wrong.

More values, which only this level needs:

| Parameter | Value | Origin |
|---|---|---|
| Database | PostgreSQL 17, one primary server | set |
| Check for differences before step 4 | 0 rows | rule |
| Silence before step 5 | 35 days without a read of `name` | set: 28 days and a week on top |
| Time between step 5 and step 6 | 7 days | set |
| `lock_timeout` before each `ALTER TABLE` | 1 s | set anew in each session. The default is 0, which means no limit [[17]](#r17) |
| `lock_timeout` for `CREATE INDEX CONCURRENTLY` | 0 | set. With 1 s, a transaction of 4 s next to it was enough to end the build in a test, and an invalid index stayed |
| Statements that `pg_stat_statements` remembers | 5,000 | default [[3]](#r3) |

<a id="sm-12"></a>
## `SM-12` 65 Days in Slow Motion
<!-- Slow Motion | On the clock | What happens to one row and 24 servers from the first step to the last -->
Mrs. Petrescu needed 58 days for her gate. Maré needs 65 for its column, and only 51 minutes of them are work for the machines: three deploys of 6 minutes and 33 minutes of filling. (If the new columns need an index, its build comes on top.) Nearly everything else is waiting for the bin man.

![Animation in nine steps. Two boxes on the left are the servers and their program, two on the right the old column and the new columns. The arrows show who uses which column, from 24 servers with program A to 24 servers with program D and no old column](./figures/slow-motion.svg)
*Figure 12: At no moment does an arrow end at a column that isn't there, or at one that's wrong.*

| Time | Step | Servers | `name` of customer 88,213 | New form |
|---|---|---|---|---|
| Day 0, 09:59 | before | 24 × A | Ana Maria Silva | |
| 10:00 | **1** add two columns | 24 × A | Ana Maria Silva | empty |
| 10:05 to 10:11 | **2** deploy B, at 10:08 half way | 12 × A, 12 × B | Ana Maria Silva | empty, because she changed nothing |
| 10:11 | the last A is gone | 24 × B | Ana Maria Silva | empty |
| 10:15 to 10:49 | **3** fill 4,000 groups, then count: 0 rows differ | 24 × B | Ana Maria Silva | Ana, Maria Silva |
| Day 1, 10:00 to 10:06 | **4** deploy C | 12 × B, 12 × C at 10:03 | Ana Maria Silva | Ana, Maria Silva |
| Day 23, 06:00 | the count of readers shows the monthly letters. They get a new query | 24 × C | Ana Maria Silva | Ana, Maria Silva |
| Day 58, 10:00 to 10:06 | 35 days of silence. Allow `name` to be empty, then **5** deploy D | 24 × D at the end | Ana Maria Silva, from now on nobody keeps it up to date | Ana, Maria Silva |
| Day 65, 10:00 | **6** drop `name` | 24 × D | | Ana, Maria Silva |

- **Four minutes between 10:11 and 10:15.** The deploy tool says "done" when the new servers answer. The old ones may still be finishing their last requests ([Graceful Shutdown](../../../reliability-performance/resilience-patterns/graceful-shutdown/README.md)). One forgotten A is enough to write past the filling. Ask the database who's connected, and don't trust the tool alone.
- **A day between step 3 and step 4** isn't necessary. It's time to build the index on the new columns, and to count once more after a day of real changes.
- **Day 23 is Tomasz.** Nothing in the first 22 days hinted at him.

<a id="sm-13"></a>
## `SM-13` Two Changes in One Minute
<!-- Slow Motion |  | How the new column gets an old name, and why the filling doesn't see it -->
Between 10:05 and 10:11 there's a hole that has no counterpart at the gate. Rui Costa has just mistyped his name as "Rui Csta". He sees it at once and corrects it. The two requests reach two different servers.

![Rui sends his name with a typo to a new server, which writes both forms. Twenty seconds later his correction reaches an old server, which writes only the column name](./figures/two-changes.svg)
*Figure 13: Both servers did what their program says. Now the old column says Costa, and the new one still says Csta.*

The new form isn't empty. It's **old**. A filling that looks for empty rows goes past it:

```sql
UPDATE customers SET ... WHERE first_name IS NULL;        -- doesn't see Rui's row
UPDATE customers SET ... WHERE rtrim(first_name || ' ' || last_name) IS DISTINCT FROM rtrim(name);   -- does
```

The first form is the one that comes to mind. When C comes, Rui reads "Csta" again, and he's sure that he corrected it.

How often does it happen? In a rollout of 24 servers, with *k* of them new, the first of two changes reaches a B and the second an A with a chance of k/24 × (24 − k)/23. The mean over the rollout is 17 %:

```
6 minutes x 60 s x 1 change/s      = 360 changes of a name
360 x 5 %                          =  18 corrected within a minute
18 x 17 %                          = about 3 customers with an old name in the new column
```

Three of 20 million. Nobody finds that by trying out the new page, and the count before step 4 finds it in one query.

If the filling runs **during** the rollout, it's much worse. Each A that still runs writes past every row that's already filled. If all rows were filled when the rollout began, half of the 360 changes would reach an A: up to 180 customers. So the order is: B on all servers, the last A gone, then fill, and then compare instead of looking for empty rows.

And a filling that's **run again too late** does the opposite harm. After step 5 the truth is the new form, and `name` is out of date. A job that somebody forgot in the nightly schedule would then copy the old names over the new ones. Delete the job together with step 3.

<a id="ps-14"></a>
## `PS-14` What Each Statement Costs
<!-- Inside PostgreSQL | Locks, bytes, errors | Which ALTER TABLE is a matter of milliseconds and which reads or writes every row -->
Adding a column to 20 million rows sounds like a lot of work, and it's hardly any. PostgreSQL only notes in its catalog that the table has two more columns. A row that doesn't have them yet is read as if they were empty. Other forms of the same command do read or write every row. Here is a table of a million customers:

```text
$ python3 pg.py bench
1,000,000 rows, 114 MB
ADD COLUMN, may be empty                                   0.5 ms
ADD COLUMN with DEFAULT 'none'                             1.0 ms
ADD COLUMN with DEFAULT gen_random_uuid()              1,195.2 ms
filling 5,000 rows, median of 200 groups                  12.9 ms
  the table afterwards                                     146 MB
SET NOT NULL, reads every row under the strong lock       66.6 ms
ADD CHECK (... IS NOT NULL) NOT VALID                      0.9 ms
VALIDATE CONSTRAINT, reads every row, others work on      59.5 ms
SET NOT NULL with that check in place                      0.5 ms
DROP COLUMN                                                0.8 ms
  the table afterwards                                     146 MB
filling all rows in one UPDATE                         4,039.7 ms
  the table afterwards                                     249 MB
```

Measured on an Apple M1 Max with PostgreSQL 17 and the whole table in memory. For the 20 million rows of the shop, count on 20 times as much for the lines that read or write every row, and on more if the table doesn't fit into memory. The other lines stay as they are.

- **The six steps themselves are cheap.** Adding and dropping take about a millisecond, for a million rows as for twenty. The filling is the work: 4,000 groups × 13 ms = 52 s of writing, spread over 33 minutes.
- **One large `UPDATE` holds on to its rows.** Here it's 4 s, and it was 13 s in another run on the same computer. We didn't look for the reason; the disk is a likely one. For the shop that's 80 to 260 s in which nobody can change their name. And the table is more than twice as large afterwards, because the old version of every row stays until it's cleared away. In groups, with a cleaning now and then, the space is used again.

- **Fast doesn't mean harmless.** Nearly every `ALTER TABLE` needs the table for itself for a moment, the lock called `ACCESS EXCLUSIVE`. [[4]](#r4) If a long report is reading, the command waits for it, and all later requests wait behind the command. [Monolith](../../single-deployment-styles/monolith/README.md) shows this queue. That's why the file of step 1 begins with `lock_timeout`: after a second the command gives up, the shop goes on, and you try again.
- **A default value is fine if it's the same for all.** It's noted once in the catalog. A default that has to be computed for each row, such as a random number, writes the whole table anew under the strong lock. [[5]](#r5)
- **`NOT NULL` in two parts.** The direct way reads every row while nobody else can use the table. With a check that's first added as `NOT VALID` and then validated, the reading happens under a weaker lock that lets reads and writes go on. If such a check exists, `SET NOT NULL` skips the reading. [[4]](#r4)

<a id="ps-15"></a>
## `PS-15` Dropped, Not Gone
<!-- Inside PostgreSQL |  | What's still on the disk after DROP COLUMN -->
Taking off the old lock is quick, and `DROP COLUMN` is, too. It also doesn't take anything off. The documentation says that it "simply makes it invisible" to SQL. [[4]](#r4) You can look at the bytes of Ana's row with the extension `pageinspect`:

```text
$ python3 pg.py bytes

before
row version 1: 2 columns, null bits -, 24 bytes
  955801000000000021416e61204d617269612053696c7661
  .X......!Ana Maria Silva

after ADD COLUMN: the same bytes
row version 1: 2 columns, null bits -, 24 bytes
  955801000000000021416e61204d617269612053696c7661
  .X......!Ana Maria Silva

filled
row version 2: 4 columns, null bits -, 40 bytes
  955801000000000021416e61204d617269612053696c766109416e61194d617269612053696c7661
  .X......!Ana Maria Silva.Ana.Maria Silva

after DROP COLUMN: the old name is still there
row version 2: 4 columns, null bits -, 40 bytes
  955801000000000021416e61204d617269612053696c766109416e61194d617269612053696c7661
  .X......!Ana Maria Silva.Ana.Maria Silva
 attnum |           attname            | attisdropped
--------+------------------------------+--------------
      1 | id                           | f
      2 | ........pg.dropped.2........ | t
      3 | first_name                   | f
      4 | last_name                    | f
(4 rows)

the next change of this row
row version 3: 4 columns, null bits 10110000, 24 bytes
  955801000000000009416e61194d6172696120436f737461
  .X.......Ana.Maria Costa
```

![Two rows of boxes. Above, the row after the column was dropped: number, old name, first name and last name, 40 bytes. Below, the row after its next change: number, first name and last name, 24 bytes](./figures/bytes.svg)
*Figure 14: The dropped name stays in the row until something else in this row changes. Bytes from pg.py.*

Read the line `filled` from left to right:

| Bytes | Meaning |
|---|---|
| `9558010000000000` | the number 88,213 = 0x15895, lowest byte first |
| `21` | length of the next text with this byte: 0x21 = 33 = 2 × 16 + 1, so 16 bytes |
| `416e61204d617269612053696c7661` | "Ana Maria Silva", 15 letters |
| `09`, `416e61` | 2 × 4 + 1: 4 bytes, "Ana" |
| `19`, `4d617269612053696c7661` | 2 × 12 + 1: 12 bytes, "Maria Silva" |

- **After `ADD COLUMN` the row is the same**, byte for byte. Its header says "2 columns", and whoever asks for the third gets `NULL`.
- **After `DROP COLUMN` it's the same again.** Only the catalog has changed: column 2 is now called `........pg.dropped.2........`.
- **At the next change of the row** the new version leaves the name out. The null bits `10110000` say it: columns 1, 3 and 4 are there, column 2 isn't.

Two things follow. The file doesn't become smaller at once. For 20 million rows with 16 bytes that's 320 MB, seldom worth a rewrite of the table. And **dropping a column isn't erasing it**. If the law or a customer asks that data be deleted, the old names are still in the file, in the backups and on the copies of the database. Then rewrite the table after the drop, and mind the backups. `VACUUM FULL customers` does it: in a test, the old name was gone from the row afterwards. But it keeps everybody else away from the table until it's done, readers too.

<a id="ps-16"></a>
## `PS-16` Four Errors to Recognize
<!-- Inside PostgreSQL |  | What a program sees when a step came too early -->
Each early step has its own message. If you know them, the first line in the log tells you which step it was:

```text
$ python3 pg.py errors
1. SELECT * is prepared, then a column is added
ERROR:  0A000: cached plan must not change result type

2. program D adds a customer, but name is still NOT NULL
ERROR:  23502: null value in column "name" of relation "customers" violates not-null constraint
DETAIL:  Failing row contains (88214, null, Rui, Costa).
SCHEMA NAME:  public
TABLE NAME:  customers
COLUMN NAME:  name

3. program C is still running when name is dropped
ERROR:  42703: column "name" of relation "customers" does not exist

4. the monthly letters may no longer read the old column, as a test
ERROR:  42501: permission denied for table customers
```

1. **`0A000`** is the surprise: it's an error of the *first* step, the harmless one. Many drivers and connection pools *prepare* a query once and use it a thousand times. PostgreSQL may make a new plan for it, but its result has to keep its columns. [[6]](#r6) With `SELECT *`, two new columns are a new result. The connection fails with each repetition until it prepares the query again. So program A must name its columns before step 1.
2. **`23502`**: step 5 without `DROP NOT NULL`. Only new customers are hit, which is why a test with an old customer misses it.
3. **`42703`**: step 6 while something still uses the column. The most common one.
4. **`42501`**: the test closing from [Taking the Old One Away](#ph-10). It looks like a mistake in the rights, so tell your colleagues before you start it. The name of the column isn't in it.

Frameworks can cause the third one without a line of your code. Rails, for example, reads the list of columns when it starts and keeps it, so that even a column that you never mention is looked up. GitLab's rule for it is [one of the cases below](#rc-22).

<a id="oc-17"></a>
## `OC-17` Messages, Flags & New Values
<!-- Other Contracts | Beyond the table | Why the readers go first when a message changes -->
A column has one place where both forms can stand. A message that lies in a queue has been written already, and nobody rewrites it. The new program will read old messages, and during a rollout, old programs will read new ones.

So the order turns around. Whoever **reads** learns the new form first, and only then does somebody write it. At the gate, that would be the other way to do it: hand out all the new keys first, and hang up the new lock when everybody has one.

```mermaid
sequenceDiagram
    autonumber
    participant S as Shop (writes)
    participant Q as Queue
    participant L as Letters (read)
    S->>Q: name
    Note over L: new version first:<br/>understands both forms
    S->>Q: name + first_name + last_name
    Q->>L: reads the new form if it's there
    S->>Q: first_name + last_name
    Note over Q: wait until the oldest<br/>message has gone
    Note over L: forgets name
```
*Figure 15: The reader changes first and last, the writer in between.*

| Change of a message | Who goes first | What breaks otherwise |
|---|---|---|
| A new field that may be missing | the writer, if readers ignore what they don't know | a strict reader refuses the whole message |
| A new value, such as the order status `on_hold` | the readers | they meet a value they have no line of code for |
| A field becomes required | the writers, then the readers insist | readers refuse messages of the old writers |
| A field goes away | the readers stop needing it, then the writers stop sending | the reader fails on the first message without it |
| A field gets another meaning | nobody. Take a new name | old readers do the old thing with the new value |

- **The wait is as long as the oldest message.** If the queue keeps messages for 7 days, a reader may forget the old form 7 days after the last message that has only `name`, plus the messages that somebody will play again from a store of failed ones.
- **A new value looks harmless and isn't.** To the writer it's one more word. To a reader with a list of known words it's an error, or worse, the last `else`.
- **Never use an old name for something new.** [Protocol Buffers](../../../data-engineering/serialization-formats/protocol-buffers/README.md), Google's format for messages, numbers its fields, and its manual says that a number should never be used again, because the bytes don't show by which definition they were written. [[7]](#r7) The [first case below](#rc-20) shows what that costs with a flag.

A registry can check such rules before a program is deployed: [Schema Registry & Evolution](../../../data-engineering/serialization-formats/schema-registry-evolution/README.md).

<a id="oc-18"></a>
## `OC-18` Programs That Aren't Yours
<!-- Other Contracts |  | How to tell strangers that the old form will end -->
A public interface has keys in the pockets of people you've never met. You can't deploy their programs. You can only offer both forms, say until when, and count.

This is one answer of Maré's interface, asked for in its old version. It's made by [api.py](./api.py) and printed as it went over the line, without the lines `Server` and `Date`:

```text
$ python3 api.py
GET /v1/customers/88213 HTTP/1.1
X-Caller: monthly-letters

HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 89
Deprecation: @1782864000
Sunset: Thu, 31 Dec 2026 23:59:59 GMT
Link: </docs/names>; rel="deprecation"; type="text/html"

{"id": 88213, "first_name": "Ana", "last_name": "Maria Silva", "name": "Ana Maria Silva"}

callers of the old form: {'monthly-letters': 1}
```

- **Both forms are in it.** `name` is made from the new columns at the moment of the answer. For the outside world, the old form costs one line of code and no column. So the table can finish its change long before the interface does.
- **`Deprecation: @1782864000`** says since when the old form shouldn't be used: a time in seconds, here 1 July 2026, 00:00 UTC (RFC 9745). [[8]](#r8)
- **`Sunset`** says from when on it may be gone (RFC 8594). It's a hint and no promise, and it must not be earlier than the other date. [[8]](#r8)[[9]](#r9) Let a library write the weekday: the example in the RFC itself says "Sat, 31 Dec 2018", and that day was a Monday.
- **Both speak about the whole address**, `/v1/customers/88213`, and not about one field in it. That the field `name` goes away stands on the linked page.
- **The last line is the paper strip.** Each caller has a name, so there's somebody to write to.

A program doesn't read headers, and neither does the person who wrote it three years ago. That's why some providers also close the old way **for a few hours, as announced**. On 19 April 2021 GitHub published such a plan for an old way of signing in: three *brownouts* of 12, 24 and 48 hours, and the removal on 8 September. [[10]](#r10) Whoever didn't read the mail sees an error, and it's gone again before much has happened.

A brownout finds the people who don't read. It doesn't find the ones who seldom come. For a caller with one request every 28 days (672 hours):

```
12 h of 672 h                  =  1.8 % chance to meet it
12 h + 24 h + 48 h = 84 h      = 12.5 %
```

**Apps on phones** are the slowest. The old version runs until its owner updates it, and a phone can lie in a drawer for a year. The server keeps the old form, counts requests by app version, and at the end answers versions below a limit with "please update". Build this answer into the first version of an app. Later it's too late, because the old ones don't know it.

<a id="oc-19"></a>
## `OC-19` How Long Is Silence?
<!-- Other Contracts |  | How many quiet days prove that nobody uses the old form -->
The strip stayed whole for a week. Is it safe now? For somebody who comes every 28 days, a quiet week says very little.

![A staircase that falls from 39 callers to 0 within 21 days, then a single step of height 1 on day 23 and another on day 51](./figures/last-callers.svg)
*Figure 16: After three weeks the count says zero, and it's wrong. The caller of day 23 comes again on day 51 if nobody talks to them. Computed by build/step5.py.*

If the visitor has a fixed rhythm of 28 days and you know nothing else, their next visit is equally likely on each of the next 28 days. After *w* silent days, (28 − w) of the 28 are still to come:

```
 7 silent days:  21 of 28 = 75 %  chance that you lock them out
21 silent days:   7 of 28 = 25 %
28 silent days:   0
```

Without a fixed rhythm, it's worse. Someone who comes *on average* every 28 days, at any moment, stays away for w days with a chance of e^(−w/28):

```text
$ python3 step5.py wait
the old lock was silent for   locked out, monthly   locked out, now and then
           1 days                27 of 28                    96 %
           7 days                21 of 28                    78 %
          14 days                14 of 28                    61 %
          21 days                 7 of 28                    47 %
          28 days                 0 of 28                    37 %
          35 days                 0 of 28                    29 %
          56 days                 0 of 28                    14 %
          84 days                 0 of 28                     5 %
```

![Two falling curves over the days without use. For a caller with a fixed rhythm the chance falls in a straight line to zero at 28 days. For a caller at random it falls slowly and is still 29 percent at 35 days](./figures/waiting.svg)
*Figure 17: 35 days are enough for the monthly letters. For a person who looks something up now and then, they aren't. Lines computed, circles counted by build/step5.py.*

For 5 % you'd have to wait 28 × ln 20 = 84 days. And a job that runs once a year for the tax office isn't found by any reasonable wait. So waiting is one of three tools: the wait finds the regular callers, the search in the code finds the rare ones that belong to you, and the list of names tells you whom to ask.

**Count callers, not calls.** One query of the letters in 28 days stands against 1,200 a second:

```
1,200/s x 86,400 s x 28 days = 2,903,040,000 requests
1 of 2.9 billion             = a share that every graph draws as zero
```

**The usual counter forgets exactly this one.** `pg_stat_statements` lists the queries of a PostgreSQL server with their number of calls. It keeps 5,000 different ones by default, and when there are more, it throws out the *least executed*. [[3]](#r3) The rare visitor is the first to go. Look at `dealloc` in `pg_stat_statements_info`: if it isn't 0, the list has holes. It also counts for each server alone, copies of the database included, and it doesn't note when the last call was.

So let a job save this once a day, and compare it with the day before. The run is a small one: 1,200 reads by the web servers, one by the letters.

```text
$ python3 pg.py readers
SELECT userid::regrole AS who, calls, query FROM pg_stat_statements
 WHERE query ~* '^select' AND query ~* '\mname\M' ORDER BY calls;

   who   | calls |             query
---------+-------+--------------------------------
 letters |     1 | SELECT id, name FROM customers
(1 row)

may letters still read name?
 still
-------
 f
(1 row)
```

- **What it needs**: the module has to be loaded when PostgreSQL starts (`shared_preload_libraries`), and each program needs its own user name. Otherwise the line says only that *somebody* reads `name`.
- **What it can't see**: a `SELECT *` doesn't contain the word. Search the list for the star as well. Queries inside a function of the database aren't listed at all, unless you set `pg_stat_statements.track = all`. [[3]](#r3)
- **For an interface of your own** it's simpler: one line per caller with the time of its last use, as the program in [Programs That Aren't Yours](#oc-18) keeps it. Such a table forgets nobody.

<a id="rc-20"></a>
## `RC-20` Knight Capital, 1 August 2012
<!-- Real Cases | It happened | A flag with an old meaning, and one server that still knew it -->
Knight traded stocks in the United States, for its customers and through its own computers. On this morning its computers bought and sold for about 45 minutes what nobody had ordered, and it lost more than 460 million dollars. All facts here are from the order of the SEC, the American stock market authority. [[11]](#r11)

Knight's program SMARS sent orders to the markets. It ran on eight servers. In it was a function called *Power Peg*, which Knight had stopped using in 2003. **It was never removed.** For a new program for orders of private customers, the *RLP*, the developers took the flag that had once switched on Power Peg and gave it the new meaning. The old code was to be deleted at the same time.

![Eight servers. Seven have the new code, the eighth the old one. The same flag starts the new program on seven servers and the old Power Peg program on the eighth](./figures/knight.svg)
*Figure 18: One flag, two meanings. Which one counts depends on the server that an order happens to reach.*

| When | What happened |
|---|---|
| 2003 | Power Peg is no longer used, and stays in the program |
| 2005 | The function that counts the traded shares and stops an order when it's complete is moved to an earlier place. Nobody tests Power Peg again |
| From 27 July 2012 | The new code is copied to the servers in stages. One technician misses one of the eight. No second person checks it, and no written rule asks for that |
| 1 August, from about 8:01 | A system sends 97 e-mails with the words "Power Peg disabled". They weren't meant as an alarm, and staff generally didn't read such mails when they came |
| From the opening at 9:30, about 45 minutes | Seven servers handle the new orders correctly. The eighth starts Power Peg, which never learns that an order is complete. 212 orders become 4 million trades in 154 stocks |
| During it | In one of the attempts to stop it, Knight removes the **new** code from the seven good servers. Now the flag starts Power Peg there as well |

**The cause in terms of this page.** Two steps were wrong, and each has a rule. The *contract* of 2003 was never finished: nine years later the old lock was still hanging there and could be opened. And a new thing got an **old name**. A new flag would have meant nothing to the eighth server, and Power Peg would have stayed asleep. (That's our reading. The order doesn't discuss it.)

The attempt with the seven servers was a rollback, and it made things worse, because the *orders* still carried the flag. A way back has to fit everything that's still on its way.

**What followed.** The SEC ordered Knight to pay 12 million dollars and to hire an independent consultant who reviews its controls.

*At the gate: she had left an old lock from 2003 hanging there, and then cut the new keys so that they fit it.*

<a id="rc-21"></a>
## `RC-21` Reddit, 14 March 2023
<!-- Real Cases |  | The other side did everything right, and one user was never counted -->
On this day Reddit was down for more than five hours, after one of its clusters had been moved to version 1.24 of Kubernetes, the software that runs its programs on many machines. Reddit's own page refuses scripts, so the facts here come from an article that quotes it at length. [[12]](#r12)

In Kubernetes, machines carry labels. Those that steer the others were called `master`, and the project wanted to call them `control-plane`. It did this by the book, and the plan is public. [[13]](#r13) In version 1.20 the new label came **next to** the old one, and everybody was asked to change over. In 1.24 the old one was removed, also from clusters that already existed. [[14]](#r14)

![Bars over the Kubernetes versions 1.19 to 1.24. The label master ends with 1.23, the label control-plane begins with 1.20. Reddit's selector asks for master all the time and finds nothing in 1.24](./figures/reddit.svg)
*Figure 19: Both locks hung there for four versions. One key was never exchanged, because nobody knew that it existed.*

**What happened inside.** Some machines of this cluster passed on the routes by which its programs find each other. They were chosen by a rule: "all with the label `master`". After the move no machine had this label. No machine was chosen, and the routes were gone.

**Why nobody knew.** The rule had been set up years before by an earlier team, and all who knew of it had moved on. It wasn't in any repository. So a search through the code would have found nothing. One engineer happened to remember it, while the report was being written.

**What it teaches.** The provider had added, announced, waited and removed. It couldn't count, because software that runs at a customer doesn't report who reads a label. In such a case the *user* has to do the counting: before the move, ask the running cluster, and not the repository, for everything that mentions the old name.

The same plan has a second, finer example. Machines can also carry a mark that keeps programs away, unless a program says that it tolerates the mark. Here the project went in four stages: programs learn to tolerate the new mark, the new mark is added, the old mark is removed, programs forget the old one. That's [the readers first](#oc-17), and for the same reason. [[13]](#r13)

What Reddit changed afterwards isn't in the article.

*At the gate: the old lock came off after a long time and many notices. Tomasz hadn't seen any of them, and she had no paper strip.*

<a id="rc-22"></a>
## `RC-22` GitLab's Three Releases
<!-- Real Cases |  | A company that made the last step a rule, with a date in the code -->
GitLab is a program for developers that runs on gitlab.com and also on the servers of its customers, who update when they like. Its guide for developers has a chapter about changes without downtime. For a column that goes away it asks for three releases. [[15]](#r15)

| Release | Step | Why alone |
|---|---|---|
| M | the program ignores the column | the running copies have read the list of columns at their start and keep it |
| M+1 | the column is dropped | the guide calls it a "destructive operation that can't be rolled back easily" |
| M+2 | the line that ignores it is deleted | otherwise it stays for ever |

Its example, from the guide:

```ruby
class User < ApplicationRecord
  ignore_column :updated_at, remove_with: '12.7', remove_after: '2019-12-22'
end
```

**What goes wrong otherwise.** If ignoring and dropping come in the same release, copies of the program that still run can fail, because they look for the dropped column until their list is read anew. A customer who runs GitLab themselves then has to restart every copy.

**The part worth copying** is the date. Each `ignore_column` says in which release and after which day it has to go. A machine can read that, and so the last step doesn't depend on somebody's memory. Knight's Power Peg had no such line.

*At the gate: when she hangs up the second lock, she writes on it on which day the first one comes off, and who is to do it.*

# Build your own
A table, 24 servers and four versions of a program, all in memory. You see the errors of the one-step change first, then you make them go away, and then you bring them back.

<a id="by-23"></a>
## `BY-23` A Column, Renamed
<!-- Build Your Own | From one program to 24 | The smallest failure, then the same one on 24 servers -->
Everything needs only Python 3.9 or later. Save each program under the name in the command below it, all in one folder, because the later ones import the earlier ones. SQLite, the small database that comes with Python, has to be 3.35 or later: `python3 -c "import sqlite3; print(sqlite3.sqlite_version)"` shows yours.

```python
# Step 1: one program, one table, and a column that changes its form
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT)")
db.execute("INSERT INTO customers VALUES (88213, 'Ana Maria Silva')")

def program():
    return db.execute("SELECT name FROM customers WHERE id = 88213").fetchone()[0]

print("before:", program())
db.execute("ALTER TABLE customers RENAME COLUMN name TO full_name")
try:
    print("after: ", program())
except sqlite3.OperationalError as error:
    print("after:  error,", error)
```

```text
$ python3 step1.py
before: Ana Maria Silva
after:  error, no such column: name
```

The program did nothing wrong. Now there are 24 of them, and one gets its new version per turn:

```python
# Step 2: 24 servers get the new program one by one. The column changes in one step: at the start, in the middle or at the end
import sqlite3
SERVERS, ROWS = 24, 200
FIRST = "substr(name, 1, instr(name || ' ', ' ') - 1)"          # everything before the first space
LAST = "substr(name, instr(name || ' ', ' ') + 1)"              # everything after it

def table():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT)")
    db.executemany("INSERT INTO customers VALUES (?, ?)", [(n, f"Ana Maria Silva-{n}") for n in range(ROWS)])
    return db

def in_one_step(db):
    db.execute("ALTER TABLE customers ADD COLUMN first_name TEXT")
    db.execute("ALTER TABLE customers ADD COLUMN last_name TEXT")
    db.execute(f"UPDATE customers SET first_name = {FIRST}, last_name = {LAST}")
    db.execute("ALTER TABLE customers DROP COLUMN name")

READ = {"old": "SELECT name FROM customers WHERE id = ?",
        "new": "SELECT first_name || ' ' || last_name FROM customers WHERE id = ?"}

def rollout(change_at):                                         # returns the failed requests of each turn
    db, servers, failed = table(), ["old"] * SERVERS, []
    for turn in range(SERVERS):                                 # one turn = 15 seconds, then the next server is new
        if turn == change_at: in_one_step(db)
        failed.append(0)
        for number, version in enumerate(servers):              # each server answers one request per turn
            try: db.execute(READ[version], (number,)).fetchone()
            except sqlite3.OperationalError: failed[-1] += 1
        servers[turn] = "new"
    return failed

if __name__ == "__main__":
    for name, turn in (("at the start", 0), ("in the middle", 12), ("at the end", 24)):
        failed = rollout(turn)
        print(f"{name:14}{sum(failed):4} of {SERVERS * SERVERS} requests fail = {100 * sum(failed) / SERVERS ** 2:4.1f} %   first turns {failed[:3]}, last turns {failed[-3:]}")
    assert sum(rollout(0)) == 24 * 25 / 2 and sum(rollout(24)) == 23 * 24 / 2
```

```text
$ python3 step2.py
at the start   300 of 576 requests fail = 52.1 %   first turns [24, 23, 22], last turns [3, 2, 1]
in the middle  144 of 576 requests fail = 25.0 %   first turns [0, 1, 2], last turns [3, 2, 1]
at the end     276 of 576 requests fail = 47.9 %   first turns [0, 1, 2], last turns [21, 22, 23]
```

These are the numbers of [What One Step Costs](#vc-06). One turn here is 15 seconds there, and one request here stands for 750: 50 a second for 15 seconds.

<a id="by-24"></a>
## `BY-24` The Six Steps
<!-- Build Your Own |  | Four versions of the program, and not one error -->
Each version is two entries: what it reads and what it writes. The class keeps a list of what each customer typed last, so it notices a wrong name, too, and not only an error. In each turn one customer changes their name and corrects it at once, and the two requests reach two different servers.

```python
# Step 3: the same change in six steps, with four versions of the program
import random, sqlite3
from step2 import FIRST, LAST, SERVERS, ROWS, table

READS  = {"A": "name", "B": "name", "C": "rtrim(first_name || ' ' || last_name)", "D": "rtrim(first_name || ' ' || last_name)"}
WRITES = {"A": "name = :text", "D": "first_name = :first, last_name = :last"}
WRITES["B"] = WRITES["C"] = WRITES["A"] + ", " + WRITES["D"]     # B and C write both forms
class Shop:
    def __init__(self):
        self.db, self.servers, self.dice = table(), ["A"] * SERVERS, random.Random(7)
        self.truth = dict(self.db.execute("SELECT id, name FROM customers"))    # what each customer typed last
        self.asked = self.failed = self.wrong = 0

    def turn(self):                                             # a customer changes their name and corrects it at once, then each server reads one
        n = self.dice.randrange(ROWS)
        for version in self.dice.sample(self.servers, 2):       # the two changes reach two different servers
            text = f"Ana {self.dice.randrange(1000)} Silva-{n}"
            first, _, last = text.partition(" ")
            try:
                self.db.execute(f"UPDATE customers SET {WRITES[version]} WHERE id = {n}", dict(text=text, first=first, last=last))
                self.truth[n] = text
            except sqlite3.OperationalError: self.failed += 1
        self.asked += 2 + SERVERS
        for version in self.servers:
            m = self.dice.randrange(ROWS)
            try:
                shown = self.db.execute(f"SELECT {READS[version]} FROM customers WHERE id = {m}").fetchone()[0]
                self.wrong += shown != self.truth[m]
            except sqlite3.OperationalError: self.failed += 1

    def deploy(self, version, until=SERVERS):
        for number in range(until):
            self.turn()
            self.servers[number] = version
        self.turn()

    def expand(self):
        self.db.execute("ALTER TABLE customers ADD COLUMN first_name TEXT")
        self.db.execute("ALTER TABLE customers ADD COLUMN last_name TEXT")

    def backfill(self, rows="first_name IS NULL OR rtrim(first_name || ' ' || last_name) <> name"):
        for start in range(0, ROWS, 10):                        # ten rows at a time, and the shop goes on in between
            self.db.execute(f"UPDATE customers SET first_name = {FIRST}, last_name = {LAST} WHERE id >= {start} AND id < {start + 10} AND ({rows})")
            self.turn()

    def differ(self):                                           # rows whose two forms don't say the same
        return self.db.execute("SELECT count(*) FROM customers WHERE first_name IS NULL OR rtrim(first_name || ' ' || last_name) <> name").fetchone()[0]

    def contract(self):
        self.db.execute("ALTER TABLE customers DROP COLUMN name")
        self.turn()

STEPS = [("1 add two empty columns", lambda s: (s.expand(), s.turn())), ("2 deploy B: writes both", lambda s: s.deploy("B")),
         ("3 fill the old rows", lambda s: s.backfill()), ("4 deploy C: reads the new", lambda s: s.deploy("C")),
         ("5 deploy D: only the new", lambda s: s.deploy("D")), ("6 drop the old column", lambda s: s.contract())]

if __name__ == "__main__":
    shop = Shop()
    print(f"{'step':28}{'requests':>9}{'failed':>8}{'wrong':>7}")
    for name, step in STEPS:
        before = shop.asked, shop.failed, shop.wrong
        step(shop)
        print(f"{name:28}{shop.asked - before[0]:9,}{shop.failed - before[1]:8}{shop.wrong - before[2]:7}")
    assert shop.failed == shop.wrong == 0
    print("columns left:", [row[1] for row in shop.db.execute("PRAGMA table_info(customers)")])
```

```text
$ python3 step3.py
step                         requests  failed  wrong
1 add two empty columns            26       0      0
2 deploy B: writes both           650       0      0
3 fill the old rows               520       0      0
4 deploy C: reads the new         650       0      0
5 deploy D: only the new          650       0      0
6 drop the old column              26       0      0
columns left: ['id', 'first_name', 'last_name']
```

Look at `backfill`. The shop goes on between the groups, and the condition compares the two forms.

<a id="by-25"></a>
## `BY-25` Break It & Count
<!-- Build Your Own |  | Leave out one rule at a time, then find the last caller -->
Now every rule of this page is broken once. `back` prints the table of [Reading the New, and the Way Back](#ph-09), `break` the one below:

```python
# Step 4: take each step back, and break the order.   python3 step4.py back | break
import sys
from step3 import Shop, STEPS, SERVERS

def play(*actions):
    shop = Shop()
    for action in actions:
        if action is four: shop.gate = shop.differ()            # the count that should be 0 before step 4
        action(shop)
    return shop

one, two, three, four, five, six = [step for _, step in STEPS]
to = lambda version, until=SERVERS: lambda shop: shop.deploy(version, until)
only_empty = lambda shop: shop.backfill("first_name IS NULL")

def back():
    ways = [("from B to A, after step 2", (one, two, to("A"))), ("from C to B, after step 4", (one, two, three, four, to("B"))),
            ("from D to C, after step 5", (one, two, three, four, five, to("C"))),
            ("from D to B, two at once", (one, two, three, four, five, to("B"))),
            ("from D to C, after step 6", (one, two, three, four, five, six, to("C")))]
    for name, way in ways:
        shop = play(*way)
        print(f"{name:28}{shop.failed:5} failed{shop.wrong:6} wrong")

def broken():
    ways = [("nothing broken", (one, two, three, four, five, six)),
            ("no filling at all", (one, two, four)),
            ("filled while A still writes", (one, to("B", 12), three, two, four)),
            ("filled only empty rows", (one, two, only_empty, four)),
            ("C left out: from B to D", (one, two, three, five)),
            ("filled once more after D", (one, two, three, four, five, three)),
            ("dropped before D", (one, two, three, four, six, five))]
    for name, way in ways:
        shop = play(*way)
        print(f"{name:28}{shop.failed:5} failed{shop.wrong:6} wrong   rows that differ before step 4: {getattr(shop, 'gate', '-')}")

assert round(100 * sum(k * (24 - k) for k in range(24)) / (24 * 23) / 24) == 17     # first change at a B, second at an A

if __name__ == "__main__":
    {"back": back, "break": broken}[sys.argv[1]]()
```

```text
$ python3 step4.py break
nothing broken                  0 failed     0 wrong   rows that differ before step 4: 0
no filling at all               0 failed   262 wrong   rows that differ before step 4: 188
filled while A still writes     0 failed    13 wrong   rows that differ before step 4: 11
filled only empty rows          0 failed     3 wrong   rows that differ before step 4: 2
C left out: from B to D         0 failed     2 wrong   rows that differ before step 4: -
filled once more after D        0 failed    27 wrong   rows that differ before step 4: 0
dropped before D               25 failed     0 wrong   rows that differ before step 4: 0
```

| Line | What the customers see | The rule |
|---|---|---|
| no filling at all | most names are missing | fill before you read |
| filled while A still writes, filled only empty rows | a few old names, no error | wait for the last A, compare |
| C left out | B shows old names next to D | neighbors must understand each other |
| filled once more after D | old names come back | delete the job |
| dropped before D | errors, because C still writes `name` | the drop comes last |

Five of the six broken ways give no error at all. The count before step 4 sees three of them. The other two go wrong at a later step. The numbers depend on the dice in the program. With other dice, "filled only empty rows" is 0 in some runs, and that's the nature of this mistake.

The last program is the paper strip. It has 39 callers that change over within three weeks and one that comes every 28 days:

```python
# Step 5: who still uses the old form? 40 callers, one of them comes every 28 days.   python3 step5.py days | wait
import math, random, sys
EVERY = 28

def callers(first_visit=23):                                    # caller -> the days on which it uses the old form
    dice = random.Random(3)
    days = {f"garden {n}": range(0, dice.randint(1, 21)) for n in range(1, 40)}     # each day until its new key is there
    days["bins"] = range(first_visit, 400, EVERY)
    return days

def drop_day(days, silence):                                    # the first day after so many days without any use
    quiet = 0
    for day in range(400):
        used = [who for who, when in days.items() if day in when]
        if used == ["bins"]: days["bins"] = range(day, day + 1) # found: from now on it has the new key
        quiet = 0 if used else quiet + 1
        if quiet == silence: return day

def missed(silence):                                            # in how many of the 28 possible rhythms is the bin man locked out?
    count = 0
    for first in range(21, 21 + EVERY):
        days = callers(first)
        count += drop_day(days, silence) < first
    return count

if __name__ == "__main__" and sys.argv[1] == "days":
    days = callers()
    for day in (0, 5, 10, 15, 18, 20, 21, 22, 23, 24, 51):
        used = [who for who, when in days.items() if day in when]
        print(f"day {day:2}: {len(used):2} use the old form  {'#' * len(used)}{'  <- ' + used[0] if len(used) == 1 else ''}")
    print("silent for 35 days on day", drop_day(callers(), 35))
    assert drop_day(callers(), 35) == 23 + 35
elif __name__ == "__main__":
    print("the old lock was silent for   locked out, monthly   locked out, now and then")
    for silence in (1, 7, 14, 21, 28, 35, 56, 84):
        print(f"{silence:12} days{missed(silence):18} of {EVERY}{100 * math.exp(-silence / EVERY):22.0f} %")
```

```text
$ python3 step5.py days
day  0: 39 use the old form  #######################################
day  5: 30 use the old form  ##############################
day 10: 22 use the old form  ######################
day 15: 19 use the old form  ###################
day 18:  9 use the old form  #########
day 20:  3 use the old form  ###
day 21:  0 use the old form
day 22:  0 use the old form
day 23:  1 use the old form  #  <- bins
day 24:  0 use the old form
day 51:  1 use the old form  #  <- bins
silent for 35 days on day 58
```

`python3 step5.py wait` prints the table of [How Long Is Silence?](#oc-19).

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | Four tasks, from a sum to a trigger -->
Save the answers in one file, `answers.py`, next to the others. It begins with these lines:

```python
# Answers of the exercises: python3 answers.py 1 | 3 | 4
import sys
from step2 import FIRST, LAST
from step3 import Shop
from step4 import one, two, three, four, five, to, play
```

**1.** A service has 40 servers, each takes 10 s to change and answers 60 requests a second. The column changes in one step, exactly in the middle. How many requests fail?

<details><summary>Answer</summary>

In the first 20 turns 0, 1, ..., 19 new servers fail, together 190. In the last 20 turns 20, 19, ..., 1 old ones fail, together 210. That's 400 turns of one server:

```python
if sys.argv[1] == "1":
    n, seconds, per_second = 40, 10, 60
    turns = sum(range(n // 2)) + sum(n - i for i in range(n // 2, n))
    print(f"{turns} turns x {seconds} s x {per_second}/s = {turns * seconds * per_second:,} of {n * n * seconds * per_second:,} requests = {100 * turns / n ** 2:.0f} %")
```

```text
$ python3 answers.py 1
400 turns x 10 s x 60/s = 240,000 of 960,000 requests = 25 %
```

It's 25 % again. The number of servers and their speed change how many fail, and not the share.

</details>

**2.** The column `mail` may be empty today, and shall be required. Write down the steps, and say what happens if you begin with the rule.

<details><summary>Answer</summary>

1. Deploy a program that never writes an empty `mail`, and wait for the last old one to go.
2. Fill or clean up the rows that are empty.
3. `ALTER TABLE customers ADD CONSTRAINT mail_there CHECK (mail IS NOT NULL) NOT VALID;` New and changed rows are checked from now on.
4. `ALTER TABLE customers VALIDATE CONSTRAINT mail_there;` This reads all rows while others go on working.
5. `ALTER TABLE customers ALTER COLUMN mail SET NOT NULL;` then drop the check.

If the rule comes first, `SET NOT NULL` fails as long as one row is empty. If no row is, it succeeds, and the old programs then get error `23502` for each customer without a mail address. There's no second column here, but still an order: first the writers, then the data, then the rule.

</details>

**3.** D is running, and you have to go back to B. Write the missing step, and try it in two orders.

<details><summary>Answer</summary>

The old column has to be written from the new form. If you do only that and then deploy B, the Ds that still run go on writing only the new form, and B shows old names. With C in between, everybody writes both:

```python

def old_from_new(shop):
    shop.db.execute("UPDATE customers SET name = rtrim(first_name || ' ' || last_name)")

if sys.argv[1] == "3":
    for name, way in (("fill name, then B", (old_from_new, to("B"))), ("C, fill name, then B", (to("C"), old_from_new, to("B")))):
        shop = play(one, two, three, four, five, *way)
        print(f"{name:22}{shop.failed:4} failed{shop.wrong:4} wrong")
```

```text
$ python3 answers.py 3
fill name, then B        0 failed  10 wrong
C, fill name, then B     0 failed   0 wrong
```

</details>

**4.** Let the database write the new form, so that the filling may begin while A is still running.

<details><summary>Answer</summary>

```python
def trigger(shop):
    shop.db.execute(f"""CREATE TRIGGER both_forms AFTER UPDATE OF name ON customers BEGIN
        UPDATE customers SET first_name = {FIRST}, last_name = {LAST} WHERE id = new.id; END""")

if sys.argv[1] == "4":
    for name, way in (("without a trigger", (one, to("B", 12), three, two, four)), ("with the trigger", (one, trigger, to("B", 12), three, two, four))):
        shop = play(*way)
        print(f"{name:22}{shop.failed:4} failed{shop.wrong:4} wrong   rows that differ before step 4: {shop.gate}")
```

```text
$ python3 answers.py 4
without a trigger        0 failed  13 wrong   rows that differ before step 4: 11
with the trigger         0 failed   0 wrong   rows that differ before step 4: 0
```

With the trigger, A writes both forms without knowing it. In a real database, drop the trigger when the last A is gone. [Writing Both, Filling the Rest](#ph-08) shows what it does to the names of D.

</details>

The other programs of the page: `python3 pg.py steps`, `errors`, `trigger`, `readers`, `bytes` and `bench` need PostgreSQL 17 (set the variable `PGBIN` to the folder that holds its program `initdb`), and `python3 api.py` prints the answer with its headers.

# Reference
The errors, sums, words and sources of this page, to look up.

<a id="rf-27"></a>
## `RF-27` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right -->
| People say | It's rather like this |
|---|---|
| "We rename the column and deploy at the same moment" | A rollout has no moment. Here 25 to 52 % of its requests fail |
| "The deploy is done, so the old program is gone" | Its last requests may still run, and jobs, scripts and reports were never part of the deploy |
| "The filling is done when no row is empty" | A row can be filled and old. Compare the two forms |
| "Adding a column is always harmless" | `SELECT *` in prepared queries fails, a computed default rewrites the table, and the lock can hold up the shop |
| "If it goes wrong, we roll back" | By one version, yes. By two, only after the old form has been written again |
| "The old column hurts nobody" | From the day on which nobody writes it, it gives old answers without an error. Knight's old code hurt after nine years |
| "No calls in the last week, so it can go" | For a monthly caller that's wrong in 75 % of the cases |
| "Dropped means deleted" | In PostgreSQL the bytes stay until the row changes, and the backups have them, too |
| "Expand and contract is about databases" | It holds for each agreement whose users change at different times: messages, flags, labels, addresses |

<a id="rf-28"></a>
## `RF-28` Formulas & Glossary
<!-- Reference |  | The sums of this page, and its words -->
| Question | Formula | Here |
|---|---|---|
| Failing requests, change at the start | t × r × n(n + 1)/2, with n servers, t seconds each, r requests a second per server | 15 × 50 × 300 = 225,000 |
| at the end | t × r × n(n − 1)/2 | 15 × 50 × 276 = 207,000 |
| in the middle, n even | t × r × n²/4 | 15 × 50 × 144 = 108,000 |
| First change at a new server, second at an old one | mean of k(n − k) / (n(n − 1)) | 17 % |
| Time to fill | rows / group × time per group | 4,000 × 0.5 s = 33 minutes |
| Chance to lock out a caller with rhythm T after w silent days | (T − w)/T, from w = T on 0 | 7 days: 75 % |
| the same for a caller at random | e^(−w/T) | 35 days: 29 % |

| Word | At the gate |
|---|---|
| Expand & contract, parallel change | two locks in one chain, then one |
| Dual write | whoever changes something on one lock does it on both |
| Backfill | the new lock learns what the old one knew |
| Read switch | people use the new key |
| Deprecation, sunset | the note "this lock comes off on 31 December", and the day itself |
| Brownout | the old lock is blocked for an afternoon, as announced |
| Compatibility matrix | the list of which key opens which lock |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Danilo Sato, "Parallel Change", 13 May 2014 [link](https://martinfowler.com/bliki/ParallelChange.html) | `read` |
| <a id="r2"></a>2 | PostgreSQL 17 documentation, GRANT [link](https://www.postgresql.org/docs/17/sql-grant.html) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17 documentation, F.30 pg_stat_statements [link](https://www.postgresql.org/docs/17/pgstatstatements.html) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17 documentation, ALTER TABLE [link](https://www.postgresql.org/docs/17/sql-altertable.html) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17 documentation, 5.7 Modifying Tables [link](https://www.postgresql.org/docs/17/ddl-alter.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17.2, `plancache.c`, the check of a prepared query's result [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_2/src/backend/utils/cache/plancache.c) | `read` |
| <a id="r7"></a>7 | Protocol Buffers, Language Guide (proto 3), "Consequences of Reusing Field Numbers", opened in December 2026 [link](https://protobuf.dev/programming-guides/proto3/) | `read` |
| <a id="r8"></a>8 | RFC 9745, "The Deprecation HTTP Response Header Field", March 2025 [link](https://www.rfc-editor.org/rfc/rfc9745.txt) | `read` |
| <a id="r9"></a>9 | RFC 8594, "The Sunset HTTP Header Field", May 2019 [link](https://www.rfc-editor.org/rfc/rfc8594.txt) | `read` |
| <a id="r10"></a>10 | GitHub Changelog, "Sunsetting API Authentication via Query Parameters, and the OAuth Applications API", 19 April 2021 [link](https://github.blog/changelog/2021-04-19-sunsetting-api-authentication-via-query-parameters-and-the-oauth-applications-api/) | `read` |
| <a id="r11"></a>11 | U.S. Securities and Exchange Commission, order in the matter of Knight Capital Americas LLC, Release No. 34-70694, 16 October 2013 [link](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf) | `read` |
| <a id="r12"></a>12 | Funky Penguin's Geek Cookbook, "How a Kubernetes 1.24 upgrade broke Reddit for > 5h", 24 March 2023, with long quotes from Reddit's report [link](https://geek-cookbook.funkypenguin.co.nz/blog/2023/03/24/post-mortem-reddit-pi-day-kube-1.25/) | `read` |
| <a id="r13"></a>13 | Kubernetes, KEP-2067, "Rename the kubeadm master label and taint" [link](https://raw.githubusercontent.com/kubernetes/enhancements/4bc1288ebf599c39a74161294769689f713618f7/keps/sig-cluster-lifecycle/kubeadm/2067-rename-master-label-taint/README.md) | `read` |
| <a id="r14"></a>14 | Kubernetes 1.24.0, changelog, "second stage" of kubeadm's plan [link](https://raw.githubusercontent.com/kubernetes/kubernetes/v1.24.0/CHANGELOG/CHANGELOG-1.24.md) | `read` |
| <a id="r15"></a>15 | GitLab documentation, "Avoiding downtime in migrations", opened in December 2026 [link](https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/) | `read` |
| <a id="r16"></a>16 | PostgreSQL 17 documentation, CREATE INDEX, "Building Indexes Concurrently" [link](https://www.postgresql.org/docs/17/sql-createindex.html) | `read` |
| <a id="r17"></a>17 | PostgreSQL 17 documentation, 19.11 Client Connection Defaults, `lock_timeout` [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
