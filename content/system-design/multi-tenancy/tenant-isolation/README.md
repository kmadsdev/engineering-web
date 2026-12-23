<!-- AD-07.58 | deep | M -->
# Tenant Isolation (Silo, Pool, Bridge)
`AD-07.58` [System Design](../../README.md) › Service Boundaries › Multi-Tenancy · about 65 minutes

One program serves thousands of companies, and none of them may ever see what belongs to another. This page shows three ways to keep them apart, what each one costs, and which wall still stands on the day a programmer forgets something. Afterwards you can choose a design for each customer, build the wall into the database, and write the test that tries to break through it.

**Needs**: nothing for Level 1. For Level 2 it helps to have seen a database table. **Leads to**: [Tenant Routing](../tenant-routing/README.md), [Noisy Neighbors](../noisy-neighbors/README.md), [Row- & Column-Level Security](../../../data-engineering/data-governance/row-column-level-security/README.md), [Design a Multi-Tenant Store Platform (Shopify)](../../infrastructure-platform-problems/design-a-multi-tenant-store-platform/README.md), [Cell-Based Architecture](../../distributed-styles/cell-based-architecture/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Forty Hotels, One Drum</a></td><td>How a laundry keeps the towels of forty hotels apart in one machine</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Slip Without a Number</a></td><td>How a missing number tells a hotel how many rooms its rival sold</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Three Laundries</a></td><td>What it costs to give every hotel its own machine</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The Driver Who Says a Name</a></td><td>Which mistake no wall can stop, however thick it is</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">A Gate With a Dial</a></td><td>How a machine takes over the check that people forget, and how it can fail as well</td></tr>
    <tr><td nowrap><code>ID-06</code></td><td><a href="#id-06">From the Laundry to a Program</a></td><td>Which part of an online service is the hem, the slip, the drum and the badge</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Isolation Models -->
    <tr><td rowspan="8" align="left" valign="middle">
    <h3>Isolation Models</h3>
    <h8>Three ways to live together</h8></td>
    <td nowrap><code>MO-07</code></td><td><a href="#mo-07">Pool Model</a></td><td>What holds 333 customers apart in one table</td></tr>
    <tr><td nowrap><code>MO-08</code></td><td><a href="#mo-08">Bridge Model</a></td><td>What tenants share when each has its own tables</td></tr>
    <tr><td nowrap><code>MO-09</code></td><td><a href="#mo-09">Silo Model</a></td><td>What a customer gets for paying fourteen times as much</td></tr>
    <tr><td nowrap><code>MO-10</code></td><td><a href="#mo-10">One Request, Three Designs</a></td><td>Which of four mistakes each wall stops</td></tr>
    <tr><td nowrap><code>MO-11</code></td><td><a href="#mo-11">Tenant from the Token</a></td><td>Why the server never believes what a request says about itself</td></tr>
    <tr><td nowrap><code>MO-12</code></td><td><a href="#mo-12">Row-Level Security</a></td><td>How the database adds the condition that a programmer forgot</td></tr>
    <tr><td nowrap><code>MO-13</code></td><td><a href="#mo-13">Cost per Tenant</a></td><td>From how many customers on sharing pays off, and by how much</td></tr>
    <tr><td nowrap><code>MO-14</code></td><td><a href="#mo-14">Choosing per Customer</a></td><td>Which tenants get a wall, and when the pool is the wrong answer</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Inside the Shared Table -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Inside the Shared Table</h3>
    <h8>From the badge to the row</h8></td>
    <td nowrap><code>SL-15</code></td><td><a href="#sl-15">Path of One Query</a></td><td>What each layer adds to the request, down to the plan</td></tr>
    <tr><td nowrap><code>SL-16</code></td><td><a href="#sl-16">State of a Pooled Connection</a></td><td>How the setting of one customer reaches the next, and what ends with the transaction</td></tr>
    <tr><td nowrap><code>SL-17</code></td><td><a href="#sl-17">Ways Round a Policy</a></td><td>Who walks past the gate without anybody noticing</td></tr>
    <tr><td nowrap><code>SL-18</code></td><td><a href="#sl-18">Cost of a Policy</a></td><td>When the gate is free, and which search it makes 700 times slower</td></tr>
    <tr><td nowrap><code>SL-19</code></td><td><a href="#sl-19">Limits of Many Schemas</a></td><td>What 24,000 empty tables cost before a customer has written a line</td></tr>
    <!-- Beyond the Table -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Beyond the Table</h3>
    <h8>Copies, keys and single customers</h8></td>
    <td nowrap><code>WP-20</code></td><td><a href="#wp-20">Twelve Meeting Places</a></td><td>Where two tenants' data touch outside the database, and which wall holds there</td></tr>
    <tr><td nowrap><code>WP-21</code></td><td><a href="#wp-21">Per-Tenant Encryption Keys</a></td><td>What an own key adds, and which leak it doesn't stop</td></tr>
    <tr><td nowrap><code>WP-22</code></td><td><a href="#wp-22">Taking One Tenant Out</a></td><td>Why "give me back last Tuesday" is a question of minutes in a silo and of hours in a pool</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Walls that held, and walls that didn't</h8></td>
    <td nowrap><code>RC-23</code></td><td><a href="#rc-23">ChaosDB in Azure Cosmos DB, August 2021</a></td><td>How a notebook for charts led to the keys of other companies</td></tr>
    <tr><td nowrap><code>RC-24</code></td><td><a href="#rc-24">Atlassian, April 2022</a></td><td>Why it took up to 14 days to bring back 775 customers although there were backups</td></tr>
    <tr><td nowrap><code>RC-25</code></td><td><a href="#rc-25">GitHub, March 2021</a></td><td>How a login cookie moved from one request to the next</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From a forgotten line to a burglar in the test</h8></td>
    <td nowrap><code>BY-26</code></td><td><a href="#by-26">A Pool With a Gate in Six Steps</a></td><td>What you need, and what each step adds</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Break It</a></td><td>An attack that fails, and four that work</td></tr>
    <tr><td nowrap><code>BY-28</code></td><td><a href="#by-28">Isolation Tests</a></td><td>How the build finds the table that somebody added on a Friday</td></tr>
    <tr><td nowrap><code>BY-29</code></td><td><a href="#by-29">Exercises</a></td><td>Four problems, from a multiplication to a move</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-30</code></td><td><a href="#rf-30">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-31</code></td><td><a href="#rf-31">Formulas & Glossary</a></td><td>The sums of the page and its words</td></tr>
    <tr><td nowrap><code>RF-32</code></td><td><a href="#rf-32">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A laundry by the sea. No computer needed.

<a id="id-01"></a>
## `ID-01` Forty Hotels, One Drum
<!-- The Idea | A scene | How a laundry keeps the towels of forty hotels apart in one machine -->
Ruta runs a laundry in a town by the sea. Forty hotels send her their towels and sheets, a van a day from each.

![A tiled laundry room with a steel sink, a tumble dryer, two washing machines and a mangle side by side](./figures/laundry-room.jpg)
*Figure 1: One room, a few machines, and many households that share them. This one belongs to an apartment house in Gothenburg. Ruta's laundry is invented, larger, and works on the same principle. Photo: R. Henrik Nilsson, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Condominium_laundry_room_in_Gothenburg_Sweden_2025.jpg). Scaled down.*

On average the washing of one hotel keeps a machine busy for an hour a day. A machine can run ten hours a day, so the 40 hours of all hotels fit into four machines. Ruta has five, in case one breaks. Everything goes into the same big drums: towels of Hotel Astoria next to towels of Hotel Bellevue.

That works because every piece has a number sewn into its hem. Astoria is number 11, Bellevue is number 12. After the wash Emre, who is new, sorts the pieces onto trolleys. What to load is written on a slip from Ruta:

> towels, number 11, to Astoria

<a id="id-02"></a>
## `ID-02` The Slip Without a Number
<!-- The Idea |  | How a missing number tells a hotel how many rooms its rival sold -->
Astoria and Bellevue stand on the same beach and compete for the same guests. One morning the van is waiting already, and Ruta writes the slip in a hurry.

![Three pictures. Ruta writes a slip that says towels to Astoria, without number 11. Emre loads all 200 towels. Nuno of Astoria counts 120 of Bellevue's and knows that it sold 60 rooms](./figures/slip.svg)
*Figure 2: Every towel still has its number, and Emre does exactly what the slip says. What's missing is one condition on the slip.*

Nuno, who manages Astoria, finds 120 towels with the number 12 in his delivery. A room gets two. So he knows now that Bellevue sold 60 rooms last night, on a day when Astoria was half empty.

Three things make this mistake so nasty:

- **Nothing broke.** No alarm, no torn towel. Emre was even faster than usual.
- **The one who's harmed doesn't notice.** Nuno sees it. Carla, who manages Bellevue, will miss some towels at most.
- **It takes only one slip.** Ruta writes forty a day, and all the others were right.

<a id="id-03"></a>
## `ID-03` Three Laundries
<!-- The Idea |  | What it costs to give every hotel its own machine -->
Carla hears of it all the same, and she's furious. "I want my own machine!" Ruta sits down with a pencil. There are three ways to run a laundry for forty hotels.

![Three laundries. In the pool one drum washes all hotels over one boiler. In the bridge hotels 11 and 12 have their own drums over one shared boiler. In the silo each has its own drum and boiler behind a wall](./figures/three.svg)
*Figure 3: The more a hotel has to itself, the less depends on a number that somebody has to look at, and the more machines stand idle.*

- **One drum for all.** Five machines, busy most of the day. The numbers in the hems are the only thing that keeps the hotels apart.
- **Own drums, one boiler.** Each hotel has a drum with its name on it, but hot water, power and the room are shared. A slip without a number does no harm here: in Astoria's drum there's only Astoria's washing. But forty drums need space, and if the boiler fails, all forty hotels wait.
- **A room for each hotel.** Forty machines, forty boilers, forty doors with a key. Each machine runs one hour of its ten and stands still for nine. The hotels have to pay for that.

Ruta doesn't choose one for everybody. Hotel Grande brings nine of every hundred pieces in town, 3.6 hours of washing a day, and is glad to pay for a room of its own. For a guesthouse with four rooms that would be absurd.

<a id="id-04"></a>
## `ID-04` The Driver Who Says a Name
<!-- The Idea |  | Which mistake no wall can stop, however thick it is -->
Carla gets a room of her own for a trial month, with a door and a lock. The next week somebody has her towels again.

![Three pictures. A driver says that he's from Bellevue. Emre gives him trolley 12. Later the driver has to show a badge sealed by Ruta that says 11 Astoria, and gets trolley 11](./figures/driver.svg)
*Figure 4: Emre opened the right door for the wrong person. Only the badge, which the driver can't write himself, cures that.*

The driver came from Astoria and said "Bellevue". Maybe he read the wrong line, maybe he didn't. Emre went to Bellevue's room, unlocked it, and handed over the trolley. The wall was perfect. **A wall protects only if somebody has checked first who is standing in front of it.** From now on each driver wears a badge with the hotel's number and Ruta's seal, and what he says doesn't count.

<a id="id-05"></a>
## `ID-05` A Gate With a Dial
<!-- The Idea |  | How a machine takes over the check that people forget, and how it can fail as well -->
After the trial month Carla sees the bill, and her towels go back into the shared drum. But now Ruta buys a gate for it. Every piece passes through it on the way to a trolley, and it reads the number in the hem. A dial on its side says which hotel's turn it is, and only pieces with that number get through. If a slip forgets the number again, the gate still knows it.

The gate has a trap of its own, and Emre finds it on the first day.

![Four pictures. The dial of the gate stands on 12 for Bellevue. Emre forgets to turn it, and Astoria's trolley gets Bellevue's towels. Ruta has a spring put in that turns the dial back. When Emre forgets again, nothing comes out](./figures/dial.svg)
*Figure 5: The dial remembers the last hotel. With the spring, a forgotten turn stops the work instead of mixing up the towels.*

The spring is the best idea in the whole laundry. It doesn't make Emre remember. It changes what happens when he forgets: *nothing* comes out, a bell rings, and somebody looks.

<a id="id-06"></a>
## `ID-06` From the Laundry to a Program
<!-- The Idea |  | Which part of an online service is the hem, the slip, the drum and the badge -->
Both hotels write their invoices with **Folha**, an online program that thousands of companies use. Bellevue's invoice number 90 210 went to a travel agency, for 14,400 euros. If somebody at Astoria could open it, they'd learn whom Bellevue sells to, and for how much.

Folha's programs look after the invoices as Emre looks after the towels. Behind each click stands a slip: "give me invoice 90 210, *but only if it belongs to Astoria*". Leave out the last words, and the program does what it's told.

| Word | In the laundry | In plain words |
|---|---|---|
| **Tenant** | a hotel | a customer company with all its people and data |
| **Tenant number** | the number in the hem | written on every single record: whose it is |
| **Pool** | one drum for all | tenants share everything, and the number keeps them apart |
| **Silo** | a room for each hotel | each tenant has its own machine |
| **Bridge** | own drum, shared boiler | some of it is shared, some is separate |
| **Token** | the badge with the seal | proof of who you are, which you can't change yourself |
| **Policy** | the gate | a rule in the database that checks each record, whatever the slip says |
| **Leak** | Bellevue's towels at Astoria | one tenant sees something of another |

**Where the picture stops being true.** A towel at Astoria is missing at Bellevue, and somebody may ask for it. A record that leaks is *copied*: nothing is missing, so nobody asks. Towels can also be fetched back, and what Nuno has read stays in his head. And a hotel has one van a day, while Folha answers 6,000 requests a second. A mistake on one slip is repeated thousands of times before lunch.

**Where you've met it.** Your mailbox with a large mail service lies on the same machines as those of strangers. So do the shops, schools and doctors' offices whose websites you use, with their customer lists. An apartment house is a bridge: own door, shared stairs, shared heating.

**In one breath**: many companies share one program because that's cheap, and what keeps them apart is a number on every record or a wall around each customer. A wall costs more, and it stops one kind of mistake: the forgotten condition. No wall helps if the program believes a wrong name, so who's asking must be proven, and a forgotten check must end in "nothing", never in "everything".

How does Folha put the number on a record, what does the gate look like in a database, and what does a room of one's own cost?

# Level 2: How it works
The laundry grows: 8,000 companies instead of 40 hotels, and invoices instead of towels. Folha keeps them in **PostgreSQL**, a widely used database. A few words for this level:

- A **database** keeps **tables**, and a table has **rows**, one per invoice. **SQL** is the language in which a program asks for rows.
- A **query** is one such question. `SELECT * FROM invoices WHERE id = 90210` means "all columns of the invoices whose number is 90210". The part after `WHERE` is the condition on Ruta's slip.
- A **request** is what a browser sends when Rita, who works at Astoria, clicks on something. Folha's **server**, a program that is always running, turns it into queries.
- A **connection** is an open line from the server to the database. Opening one is slow, so a **pool of connections** stays open and is lent out, one request at a time. (This pool has nothing to do with the pool model. The word is just used twice.)
- An **index** is a sorted list that finds a row without reading the whole table. The **primary key** of a table is the combination of columns that names each row and may occur only once. It gets an index by itself.
- A **role** is a user of the database, with a login and rights of its own. Programs log in with one too. A **superuser** is the role that may do everything.

Hotel Bellevue keeps its 12 and is **tenant 12**. Astoria's 11 becomes **tenant 4711**.

![Rita sends a request with a token to Folha's server, which reads tenant 4711 from it, sets it on a pooled connection, and the policy in PostgreSQL adds the condition before the table is read](./figures/parts.svg)
*Figure 6: Badge, dial and gate in Folha. The server reads the badge, sets the dial, and the gate stands inside the database, right in front of the rows.*

One request on the normal way:

1. Rita clicks. Her browser sends the request with a **token**, a small signed text that says "tenant 4711".
2. The server checks the signature and takes the tenant from the token.
3. It borrows a connection and tells the database: this work is for 4711.
4. It sends its query.
5. The database adds "and only if the row belongs to 4711" to the query, and reads.
6. The rows go back to Rita. The connection forgets the 4711 and returns to the pool.

One warning about the name: the *isolation* of this page keeps customers apart. In databases the same word also means how much two transactions running at the same time see of each other. That's another subject.

## Reference SaaS
Software that's rented over the internet instead of bought is called **SaaS**, software as a service.

| Parameter | Value | Origin |
|---|---|---|
| Folha's tenants | 8,000 | set |
| Invoices | 1.4 billion, so 175,000 per tenant on average | set, calc |
| Largest tenant | number 88, a hotel chain, with 9 % = 126 million invoices | set, calc |
| Space for an invoice with its indexes | 2 KB, so 0.35 GB for an average tenant and 2.8 TB for all | set, calc |
| Requests | 6,000 a second | set |
| Tables per tenant | 40 | set |
| Pool | 24 database servers, 333 tenants on each | set, calc |
| Bridge | 160 tenants on a server, so 50 servers | set, calc |
| Small server (for one silo) | 1 processor, 2 GiB of memory, $0.017 an hour | list [[2]](#r2)[[3]](#r3) |
| Large server (pool, bridge) | 4 processors, 32 GiB of memory, 4 × $0.125 an hour | list [[2]](#r2)[[3]](#r3) |
| Disk | $0.115 per GB and month, 32 GiB at least | list [[2]](#r2)[[4]](#r4) |
| A silo is worth it from | more than a quarter of a server for one tenant | set |
| A month | 730 hours | set |

**set** is a value chosen for this page, **calc** is computed here, and **list** is a provider's price list: Azure, PostgreSQL as a managed service, region East US, read on December 23, 2026.

<a id="mo-07"></a>
## `MO-07` Pool Model
<!-- Isolation Models | Three ways to live together | What holds 333 customers apart in one table -->
In the pool, all hotels go into one drum. All tenants of a server lie in the same tables, and each row carries its owner:

```sql
CREATE TABLE invoices (
  tenant_id bigint,            -- the number in the hem
  id        bigint,
  customer  text,
  euros     int,
  PRIMARY KEY (tenant_id, id)  -- the tenant comes first
);
```

`PRIMARY KEY (tenant_id, id)` does two jobs. An invoice number has to be unique only within its tenant. And its index is sorted like a phone book, first by tenant and then by number. So the entries of one tenant stand together, and a query for one tenant never walks past those of the other 332.

**What it's good at.** It's the cheapest design, because the quiet hours of one tenant are filled by the others. A new customer is one new row in a table of tenants, done in milliseconds. A change of the tables is made 24 times, once per server.

**What it costs.** Every query needs the condition, in every program, forever. Here's what happens without it:

```python
# The one line that is missing. Folha keeps the invoices of all its customers in one table. Run: python3 step1.py
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE invoices (tenant_id INT, id INT, customer TEXT, euros INT)")
db.executemany("INSERT INTO invoices VALUES (?, ?, ?, ?)", [
    (12,   90210, "Mar Azul Travel", 14400),      # tenant 12 is Hotel Bellevue
    (12,   90211, "Tennis Club",      2100),
    (4711, 31007, "Lopes Wedding",    5200)])     # tenant 4711 is Hotel Astoria

def right(tenant, number):
    return db.execute("SELECT * FROM invoices WHERE tenant_id = ? AND id = ?", (tenant, number)).fetchall()

def forgotten(tenant, number):
    return db.execute("SELECT * FROM invoices WHERE id = ?", (number,)).fetchall()

print("Astoria asks for 90210, right:    ", right(4711, 90210))
print("Astoria asks for 90210, forgotten:", forgotten(4711, 90210))
```

```text
$ python3 step1.py
Astoria asks for 90210, right:     []
Astoria asks for 90210, forgotten: [(12, 90210, 'Mar Azul Travel', 14400)]
```

`[]` is an empty list: Astoria gets nothing, and that's right. In the second line Astoria reads that Bellevue billed Mar Azul Travel 14,400 euros. The two functions differ only by `tenant_id = ? AND`. Both answer without an error, and a test that only looks at Astoria's own invoices passes with either.

And there are the **neighbors**: a tenant that asks for a huge report slows down the others on its server. That's its own subject, [Noisy Neighbors](../noisy-neighbors/README.md).

<a id="mo-08"></a>
## `MO-08` Bridge Model
<!-- Isolation Models |  | What tenants share when each has its own tables -->
In the bridge, each hotel has its own drum over a shared boiler. In PostgreSQL the drum is a **schema**, a folder of tables inside a database: `t12.invoices` and `t4711.invoices` are two different tables with the same columns. Processor, memory, disk and the backup are shared.

```sql
CREATE SCHEMA t4711;
CREATE TABLE  t4711.invoices (id bigint PRIMARY KEY, customer text, euros int);
SET search_path = t4711;       -- from now on "invoices" means t4711.invoices
```

A forgotten condition does no harm now: in `t4711.invoices` there's nothing of Bellevue's. In exchange somebody has to choose the right folder, on every request. That's what `search_path` does: it's a setting of the connection that says in which folder the database looks when a query only says `invoices`. It stays until somebody changes it, like the dial on the gate.

**The word is used for two things.** For databases, many people mean exactly this: shared server, separate schemas. AWS, Amazon's cloud, uses it more broadly, for any system in which some parts are silos and some are pools [[1]](#r1), for example shared web servers in front of separate databases. Ask what is shared before you discuss whether a bridge is a good idea.

**What it costs.** Folha has 40 tables per tenant. With 160 tenants that makes 6,400 tables on a server, and a new column is added 8,000 times instead of 24 times. What so many tables do to a database is measured in [Limits of Many Schemas](#sl-19).

<a id="mo-09"></a>
## `MO-09` Silo Model
<!-- Isolation Models |  | What a customer gets for paying fourteen times as much -->
In the silo, each hotel has its own room. Tenant 88 gets a database server of its own, and maybe its own cloud account, with its own network, keys and bill.

- **Separate load.** No neighbor can use up its processor.
- **Separate life.** It can be restored, moved, kept in another country or deleted without touching anybody else.
- **Separate keys.** Whoever steals the password of one silo has one customer, not 333.
- **A sentence in the contract.** Banks and public offices often ask for it in writing.

What stays shared is easily overlooked. AWS says of its own definition that even a silo relies on a shared way to sign in, to add customers and to operate everything [[1]](#r1). That shared part is what turns 8,000 databases into one product, and it's also the place where all walls meet again.

**What it costs.** Money, see [Cost per Tenant](#mo-13). And work: 8,000 servers to watch, to update and to repair. If one update in a thousand fails, that's nothing in the pool with its 24, and eight broken customers here.

<a id="mo-10"></a>
## `MO-10` One Request, Three Designs
<!-- Isolation Models |  | Which of four mistakes each wall stops -->
Now the same request goes through all three. Astoria asks for invoice 90 210, which belongs to Bellevue. First everything is right, then a programmer makes one mistake:

```python
# The same request through three designs, right and with three bugs. Run: python3 step2.py
import sqlite3
ROWS = [(12, 90210, "Mar Azul Travel", 14400), (4711, 31007, "Lopes Wedding", 5200)]
COLS = "(tenant_id INT, id INT, customer TEXT, euros INT)"

pool = sqlite3.connect(":memory:")                           # one database, one table for all
pool.execute("CREATE TABLE invoices " + COLS)
bridge = sqlite3.connect(":memory:")                         # one database, a table for each tenant
silo = {t: sqlite3.connect(":memory:") for t in (12, 4711)}  # a database for each tenant
for row in ROWS:
    bridge.execute(f"CREATE TABLE t{row[0]}_invoices " + COLS)
    silo[row[0]].execute("CREATE TABLE invoices " + COLS)
    for db, table in (pool, "invoices"), (bridge, f"t{row[0]}_invoices"), (silo[row[0]], "invoices"):
        db.execute(f"INSERT INTO {table} VALUES (?, ?, ?, ?)", row)

def find(design, tenant, number, where=True):
    db = {"pool": pool, "bridge": bridge, "silo": silo[tenant]}[design]
    table = f"t{int(tenant)}_invoices" if design == "bridge" else "invoices"
    rule = f" AND tenant_id = {int(tenant)}" if where else ""
    return db.execute(f"SELECT customer FROM {table} WHERE id = ?{rule}", (number,)).fetchone()

def cached(cache, design, tenant, number):                   # the key names the invoice, but not the tenant
    if number not in cache:
        cache[number] = find(design, tenant, number)
    return cache[number]

if __name__ == "__main__":
    print(f"{'':8}{'no bug':12}{'no WHERE':12}{'tenant from request':22}cache key without tenant")
    for design in "pool", "bridge", "silo":
        cache = {}
        cached(cache, design, 12, 90210)                         # Bellevue looks at its own invoice first
        answers = [find(design, 4711, 90210), find(design, 4711, 90210, where=False),
                   find(design, 12, 90210),                      # Astoria's request says "I'm tenant 12"
                   cached(cache, design, 4711, 90210)]
        words = ["LEAK" if a else "nothing" for a in answers]
        print(f"{design:8}{words[0]:12}{words[1]:12}{words[2]:22}{words[3]}")
```

```text
$ python3 step2.py
        no bug      no WHERE    tenant from request   cache key without tenant
pool    nothing     LEAK        LEAK                  LEAK
bridge  nothing     nothing     LEAK                  LEAK
silo    nothing     nothing     LEAK                  LEAK
```

Read the table by columns:

- **No bug**: all three are safe. When everybody does everything right, you don't need a wall.
- **No `WHERE`**: only the pool leaks. This is what bridge and silo are bought for.
- **Tenant from the request**: all three leak. The program believed "I'm tenant 12", and opened Bellevue's own database. That's the driver from Level 1.
- **Cache key without tenant**: all three leak. A **cache** keeps answers that were just needed, so that the database isn't asked again. Bellevue's answer was stored under "90210", and Astoria asked for "90210". The rows were behind a wall, the copy wasn't.

So a silo doesn't mean "safe". It removes one kind of mistake, the most frequent kind in a pool, and leaves the others as they are. The next two topics close the first two gaps of the pool, and [Twelve Meeting Places](#wp-20) deals with the copies.

<a id="mo-11"></a>
## `MO-11` Tenant from the Token
<!-- Isolation Models |  | Why the server never believes what a request says about itself -->
The driver may say what he likes, only the badge counts. In a program the badge is a **token**, mostly a [JSON Web Token](../../../security/authentication/json-web-tokens/README.md): three pieces of text, joined by dots. The login service issues it after the password was right.

```python
# The tenant comes out of a signed token, and from nowhere else. Run: python3 step3.py
import base64, hashlib, hmac, json
SECRET, NOW = b"only-the-login-service-knows-this", 1798020000   # a fixed clock, so that every run prints the same

def b64(data): return base64.urlsafe_b64encode(data).rstrip(b"=").decode()
def unb64(text): return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))
def sign(text): return b64(hmac.new(SECRET, text.encode(), hashlib.sha256).digest())

def issue(user, tenant):                                     # the login service, after the password was right
    head = b64(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode())
    body = b64(json.dumps({"sub": user, "tenant": tenant, "exp": NOW + 900}, separators=(",", ":")).encode())
    return f"{head}.{body}.{sign(head + '.' + body)}"

def tenant_of(request):                                      # the only function in Folha that says who asks
    head, body, signature = request["Authorization"].split(" ")[1].split(".")
    if not hmac.compare_digest(signature, sign(head + "." + body)): raise PermissionError("401 signature is wrong")
    claims = json.loads(unb64(body))
    if claims["exp"] < NOW: raise PermissionError("401 token is too old")
    return claims["tenant"]                                  # request["X-Tenant"] is never read

if __name__ == "__main__":
    token = issue("rita", 4711)
    head, body, signature = token.split(".")
    for name, part in ("header", head), ("payload", body), ("signature", signature): print(f"{name:10}{part}")
    print("reads as ", unb64(body).decode())
    print("tenant   ", tenant_of({"Authorization": "Bearer " + token, "X-Tenant": "12"}), "(the request also said X-Tenant: 12)")
    forged = b64(unb64(body).replace(b"4711", b"12"))
    try: tenant_of({"Authorization": f"Bearer {head}.{forged}.{signature}"})
    except PermissionError as error: print("forged   ", error)
```

```text
$ python3 step3.py
header    eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9
payload   eyJzdWIiOiJyaXRhIiwidGVuYW50Ijo0NzExLCJleHAiOjE3OTgwMjA5MDB9
signature 1T85hlhj_dhBQEP_nunI4zxPWRKD3lMrzVxXXVK35YE
reads as  {"sub":"rita","tenant":4711,"exp":1798020900}
tenant    4711 (the request also said X-Tenant: 12)
forged    401 signature is wrong
```

The middle part isn't secret. It's plain text, only written with other characters so that it fits into a web request (that's `b64`, Base64), and anybody can turn it back. What protects it is the third part, the **signature**. The login service puts the first two parts and a secret word into a mixer (`hmac` with `sha256`), and out comes a short text. Change one letter of the input, and something entirely different comes out. The server knows the secret as well, mixes again, and compares. Whoever turns 4711 into 12 would need the signature that fits it, and can't make one without the secret.

The rules that follow:

- **One function knows the tenant**, `tenant_of`. Everything else in Folha gets the number from there.
- **A tenant in the address, in a header or in the body is only a wish.** `folha.example/t/12/invoices/90210` may stand in the address bar. The server compares the 12 with the token, and refuses if they differ.
- **People with several companies**, such as an accountant, choose one when they log in, and get a token for it. The login service checks that they may.
- **Work without a request** has no token: nightly jobs, messages in a queue. They carry the tenant as a field that Folha's own server wrote, and set the dial exactly the same way.
- **The support team** needs to see customers' data now and then. That's a token of its own kind, short-lived and logged, and not a role that may do everything, used every day.

<a id="mo-12"></a>
## `MO-12` Row-Level Security
<!-- Isolation Models |  | How the database adds the condition that a programmer forgot -->
The gate in the laundry reads the number in each hem. PostgreSQL has had it built in for years, under the name **row-level security**: a rule on a table that is applied to every query of an ordinary role, whoever wrote it.

```sql
ALTER TABLE invoices ENABLE ROW LEVEL SECURITY;
ALTER TABLE invoices FORCE ROW LEVEL SECURITY;  -- for the owner too

CREATE POLICY own_rows ON invoices
  USING      (tenant_id = current_setting('app.tenant')::bigint)   -- which rows can be seen
  WITH CHECK (tenant_id = current_setting('app.tenant')::bigint);  -- which rows can be written
```

`app.tenant` is the dial: a setting of the connection with a name that Folha chose. The policy reads it with `current_setting` and compares it with the number in each row. `USING` is asked when a program reads, changes or deletes rows: only those that fit exist for it. `WITH CHECK` is asked about each row that is written, so nobody can put a row under a foreign number [[7]](#r7). A request then looks like this:

```sql
BEGIN;                              -- a transaction: a group of commands that belongs together
SET LOCAL app.tenant = '4711';      -- turn the dial, for this transaction only
SELECT * FROM invoices;             -- the programmer forgot the WHERE
COMMIT;                             -- done, and the dial jumps back
```

What the database makes of it, in a real PostgreSQL 17:

```text
$ python3 step4.py
-- 1. nobody has said for whom
ERROR:  unrecognized configuration parameter "app.tenant"

-- 2. Astoria asks, and the programmer forgot the WHERE
4711 | 31007 | Lopes Wedding | 5200

-- 3. Astoria asks for 90210
(nothing)

...
```

In answer 2 the forgotten condition does no harm: only the Lopes wedding comes back. Answer 1 is the one to remember. If nobody has said for whom the work is, the query fails. It doesn't return everything.

**Two conditions, or the gate stands open.** The program needs a login role of its own, because a superuser and a role with the attribute `BYPASSRLS` pass every policy, with `FORCE` too [[6]](#r6). And `SET LOCAL` works only between `BEGIN` and `COMMIT`. Without a transaction PostgreSQL prints a warning and sets nothing.

**Keep the `WHERE` as well.** The policy is a net, and a net is there for the day you fall. A query with its own condition is easier to read, and it runs just as well on a table that has no policy yet.

<a id="mo-13"></a>
## `MO-13` Cost per Tenant
<!-- Isolation Models |  | From how many customers on sharing pays off, and by how much -->
Forty boilers cost more than one. How much more depends on the number of tenants, because a silo is paid per tenant and a pool per server.

```text
$ python3 cost.py table
tenants      silo    bridge      pool   dollars per tenant and month
     10     16.09     36.87     36.87
    100     16.09      3.69      3.69
  1,000     16.09      2.60      1.14
  8,000     16.09      2.32      1.14
 10,000     16.09      2.34      1.14
all 8,000: silo $128,720, bridge $18,572, pool $9,082
the pool's server is paid off from tenant 23
```

![Three curves over the number of tenants. The silo is flat at 16.09 dollars. Bridge and pool start at 37 dollars with 10 tenants, fall below the silo at 23, and end near 2.3 and 1.1 dollars](./figures/cost.svg)
*Figure 7: A silo costs the same for the first customer and for the ten-thousandth. Sharing starts expensive and gets cheap as the first server fills up. The teeth are new servers that are still nearly empty. Both axes grow in steps of ten times. Computed by `cost.py` from the price list.*

By hand, for one silo: $0.017 × 730 hours = $12.41 for the server, and 32 GB × $0.115 = $3.68 for the smallest disk, together $16.09 a month. For the pool: 24 servers × 4 × $0.125 × 730 = $8,760, and 2,800 GB × $0.115 = $322, together $9,082. Divided by 8,000 that's $1.14.

What the numbers say, and what they don't:

- **The silo costs 14 times as much as the pool**, $128,720 a month instead of $9,082. Most of it is air: an average tenant fills 0.35 of its 32 GB.
- **The first server is paid off from tenant 23 on.** With fewer tenants even silos would be cheaper than this large server. In practice a young company takes a small server for its pool, and then sharing pays from the second tenant on.
- **The bridge costs twice as much as the pool**, only because fewer tenants fit on a server. If 333 fitted, both would cost the same.
- **Not counted**: a second server that takes over when the first one fails (it roughly doubles all three), backups, the web servers, and people. 8,000 databases need tools and somebody on call. That's probably the larger bill, and it can't be read from a price list.

How to split the $9,082 fairly among the tenants, for example to see which one costs more than it pays, is the subject of [Cost Allocation & Showback](../../../cloud/finops/cost-allocation-showback/README.md).

<a id="mo-14"></a>
## `MO-14` Choosing per Customer
<!-- Isolation Models |  | Which tenants get a wall, and when the pool is the wrong answer -->
Ruta didn't choose one design for all hotels, and Folha doesn't either. The pool is the default, and a silo is a product with a price.

```mermaid
flowchart TB
    A["A new tenant"] --> B{"Does a law or a contract<br/>demand its own database<br/>or its own country?"}
    B -->|yes| S["Silo"]
    B -->|no| C{"Does it need more than<br/>a quarter of a server?"}
    C -->|yes| S
    C -->|no| D{"Do customers bring<br/>their own tables?"}
    D -->|yes| R["Bridge"]
    D -->|no| P["Pool with policies"]
```
*Figure 8: Three questions decide. Above a quarter of a server, one tenant's busy day is felt by the other 300.*

Tenant 88 has 126 million of 1.4 billion invoices. A server of the pool holds 58 million on average, so 88 needs more than two servers' worth of space and answers the second question with yes. It moves out, and the pool shrinks from 24 servers to 22, because 91 % of the invoices stay. A large server for 88 costs 4 × $0.125 × 730 + 252 GB × $0.115 = $394 a month. If its requests are 9 % as well, that server gets 540 a second, twice as many as one of the pool. So measure before you sign: if one isn't enough, the next size doubles the $365 for the processor.

| Take | When | It's the wrong choice when |
|---|---|---|
| **Pool with policies** | many small tenants, the same tables for all | a tenant needs its own restore, its own country or its own key, and you've promised it by Friday |
| **Bridge** | tens to a few hundred tenants, tables that differ | thousands of tenants, or a new column every day |
| **Silo** | few, large, regulated, or paying for it | the price per customer is $20, and the database alone costs $16 |

**All customers run the same version.** The silo is a different place, not a different program. A silo with its own special code is a second product that somebody has to look after for years.

The gate works, and it's cheap. But what exactly does the database do with a query, what's left on a connection when the work is over, and who can walk around the gate?

# Level 3: Under the hood
The same request again, now with everything that travels over the wire and everything that's left lying around afterwards. From here on the reader works with databases and servers, or wants to.

| Engineering value | Value | Origin |
|---|---|---|
| PostgreSQL | 17, printed outputs and measurements from an Apple M1 Max, macOS | measured |
| One command to the database and back | 0.5 ms: 0.25 ms for the way, the rest for the work | set |
| Connections to one database server | 100 | set |
| Speed at which a backup is read back or a tenant is copied | 100 MB/s | set |
| A key in a cloud key service | $1 a month (AWS KMS) | list [[12]](#r12) |

<a id="sl-15"></a>
## `SL-15` Path of One Query
<!-- Inside the Shared Table | From the badge to the row | What each layer adds to the request, down to the plan -->
Rita asks for Bellevue's invoice number. She uses a small tool instead of the browser, so that she can add a header that says she's tenant 12. Four texts lie between her keyboard and the table.

**1. What arrives.** The token is the one from [Tenant from the Token](#mo-11):

```http
GET /invoices/90210 HTTP/1.1
Host: folha.example
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJyaXRhIiwidGVuYW50Ijo0NzExLCJleHAiOjE3OTgwMjA5MDB9.1T85hlhj_dhBQEP_nunI4zxPWRKD3lMrzVxXXVK35YE
X-Tenant: 12
```

**2. What the server sends to the database.** It has checked the signature and the date, and it has not looked at `X-Tenant`:

```sql
BEGIN;
SET LOCAL app.tenant = '4711';
SELECT * FROM invoices WHERE id = 90210;
COMMIT;
```

`SET` takes no parameters, so programs usually write `SELECT set_config('app.tenant', $1, true)`. It does the same, and the third argument, `true`, means "for this transaction only" [[5]](#r5). Then no text has to be glued together.

**3. What the database makes of it.** Before planning, PostgreSQL rewrites the query. It fetches the policies of each table and puts their conditions into a list of the table's entry, the `securityQuals` [[8]](#r8). It's in the source file `rowsecurity.c`, and it happens for every table in the query, also inside a view or a subquery. This is why a policy can't be forgotten: it hangs on the table, not on the query.

**4. The plan.** This is answer 4 of `step4.py`:

```text
Index Scan using invoices_pkey on invoices
  Index Cond: ((tenant_id = (current_setting('app.tenant'::text))::bigint) AND (id = 90210))
```

The second part was in the query. The first part nobody wrote. Both sit in the *index condition*, so the database walks down the index to "4711, 90210", finds nothing there, and never touches the row of Bellevue. The policy didn't filter out the row after reading it. It made the row unreachable.

**The order of conditions is a promise.** A condition of the user could give away a row before the policy has thrown it out, for example a function that writes its argument into an error message. So PostgreSQL evaluates the policy first. It makes an exception only for functions marked as **leakproof**, which can't reveal anything about their arguments [[6]](#r6). The `=` on whole numbers is one of them. Many others aren't, and [Cost of a Policy](#sl-18) shows what that costs.

**What Rita sees** is "404 not found", the same answer as for a number that doesn't exist. "403 forbidden" would tell her that there *is* an invoice 90 210.

<a id="sl-16"></a>
## `SL-16` State of a Pooled Connection
<!-- Inside the Shared Table |  | How the setting of one customer reaches the next, and what ends with the transaction -->
The dial without a spring exists in every pool of connections. A connection outlives the request, and a plain `SET` belongs to the connection.

![Nine steps. Bellevue's request sets the tenant to 12 for the session of connection 7 and commits, the setting stays. Astoria's request gets the same connection, forgets to set the tenant, and receives Bellevue's invoices. The second run uses SET LOCAL: with the commit the setting is gone, and Astoria's report gets an error](./figures/connection.svg)
*Figure 9: Steps 1 to 6 are the leak, steps 7 to 9 the same with `SET LOCAL`. Astoria's program is wrong both times. Only the damage differs.*

| Time | Who | Command | Dial with `SET` | Dial with `SET LOCAL` |
|---:|---|---|---|---|
| 0 ms | Bellevue | `BEGIN` | not set | not set |
| 0.5 ms | Bellevue | `SET` or `SET LOCAL app.tenant = '12'` | 12 | 12 |
| 1.0 ms | Bellevue | `SELECT` | 12, own rows | 12, own rows |
| 1.5 ms | Bellevue | `COMMIT` | **12** | **empty** |
| 2.0 ms | Astoria | gets connection 7, `BEGIN`, forgets the setting | 12 | empty |
| 2.5 ms | Astoria | `SELECT` | 12 | empty |
| 3.0 ms | Astoria | the answer | **Bellevue's invoices** | **error** |

Each command takes 0.5 ms there and back. Here's the same with a real database, first with `SET`:

```text
$ python3 step5.py session
Bellevue  BEGIN;
Bellevue  SET app.tenant = '12';
Bellevue  SELECT id, customer, euros FROM invoices;
            90210 | Mar Azul Travel | 14400
            90211 | Tennis Club | 2100
Bellevue  COMMIT;
          connection 7 goes back into the pool, and Astoria's request gets it
Astoria   BEGIN;
Astoria   SELECT id, customer, euros FROM invoices;
            90210 | Mar Azul Travel | 14400
            90211 | Tennis Club | 2100
Astoria   ROLLBACK;
```

And with `SET LOCAL`:

```text
$ python3 step5.py transaction
Bellevue  BEGIN;
Bellevue  SET LOCAL app.tenant = '12';
Bellevue  SELECT id, customer, euros FROM invoices;
            90210 | Mar Azul Travel | 14400
            90211 | Tennis Club | 2100
Bellevue  COMMIT;
          connection 7 goes back into the pool, and Astoria's request gets it
Astoria   BEGIN;
Astoria   SELECT id, customer, euros FROM invoices;
            ERROR:  invalid input syntax for type bigint: ""
Astoria   ROLLBACK;
```

The error message at the end is a small trap. A setting that never existed gives `unrecognized configuration parameter`, as in answer 1 of `step4.py`. After a `SET LOCAL` has ended, the setting still exists on this connection, but it's *empty*, and an empty text isn't a number. So the same mistake has two messages, depending on what the connection did before. Both stop the query, and that's what counts. If you'd rather see zero rows, `nullif(current_setting('app.tenant', true), '')::bigint` gives an unknown tenant, and unknown is never equal to anything. But then a forgotten setting looks like an empty account, and nobody rings the bell. (Keep the `nullif`: with `true` alone, a fresh connection gives zero rows and a used one the error.)

**Two ways to break the spring.** `SET LOCAL` without `BEGIN` sets nothing, and PostgreSQL only warns. Many libraries send each command as a transaction of its own unless told otherwise, and there `set_config(..., true)` is over before the query starts, without even a warning. And the dial jumps back to what the *session* had, not to "nobody": if any old code once said `SET app.tenant = '12'` on this connection, it stands on 12 again after each commit. So `SET` without `LOCAL` must not occur anywhere in the program.

**With a pooler in between.** Many companies put PgBouncer between servers and database, a program that shares a few database connections among thousands of clients. In its transaction mode, each transaction may get another connection. There `SET` is not only unsafe but wrong: the command may land on one connection and the query on another. Its list of features says "Never" for `SET` in this mode, and its manual warns that values changed that way leak to other clients of the same connection [[9]](#r9). The cleaning command that it can send between two clients, `DISCARD ALL`, isn't sent in this mode unless somebody switches it on, because clients are expected not to leave anything behind [[9]](#r9). `SET LOCAL` in the same transaction as the query is right in all modes that allow transactions. How such pools work is in [Connection Pooling](../../../data-storage/query-performance/connection-pooling/README.md).

**The bridge has the same dial.** There it's called `search_path`, and `SET LOCAL search_path` is the spring.

<a id="sl-17"></a>
## `SL-17` Ways Round a Policy
<!-- Inside the Shared Table |  | Who walks past the gate without anybody noticing -->
A gate helps against people who go through it. PostgreSQL lets some pass by on purpose, and others find a way.

| Way | What happens | What closes it |
|---|---|---|
| **The owner of the table** | isn't subject to policies, unless `FORCE` is set [[6]](#r6) | `FORCE`, and an extra role for the program |
| **A superuser**, or a role with `BYPASSRLS` | always passes, with `FORCE` too [[6]](#r6) | the program never logs in with one |
| **A view** | reads with the rights of its owner. If a superuser made it, it shows all tenants, with `FORCE` too | `security_invoker = true`, since version 15 (exercise 3) |
| **A function with `SECURITY DEFINER`** | runs as its owner | the same care as with a superuser |
| **SQL typed by an attacker** | can turn the dial | queries with parameters, always |
| **A number that's unique over all tenants**, or a foreign key on the number alone | the error says if it exists, and a row of Astoria can refer to an invoice of Bellevue | the tenant in both: `UNIQUE (tenant_id, id)`, `FOREIGN KEY (tenant_id, invoice_id)` |
| **A second policy** | several policies on a table are joined with "or", so a new one can only open more, never less [[7]](#r7) | `AS RESTRICTIVE` for rules that must always hold |
| **`TRUNCATE`** | empties the table for all, no policy is asked [[6]](#r6) | don't grant it to the program |
| **A materialized view** | is a stored copy of the rows, and can't have a policy | no rights on it for the program |
| **A partition**, read by its own name | only the policies of the table named in the query count, not those of its parent | rights on the parent only, or a policy on each partition |
| **A PostgreSQL without the latest updates** | gaps in the gate itself: a wrong policy after a change of role (CVE-2024-10976), every row readable through `INSERT ... ON CONFLICT` (CVE-2026-120154) [[10]](#r10) | 18.7, 17.12, 16.16, 15.20 or later, as of December 2026. The outputs on this page come from 17.10, which still has the second gap |

The first one is the most frequent, because it needs no attacker. A young project has one database user, which creates the tables and also answers requests. The policies are there, the tests with two tenants were written later or never, and nothing is filtered. [Break It](#by-27) shows it.

The fifth one is a limit of the whole construction. The dial is an ordinary setting, and whoever can run any SQL on the connection can turn it. **A policy protects against a forgetful programmer, not against somebody who already speaks to the database.** Only something that the program can't change by itself protects against that: a role per tenant with its own password, or a silo.

The sixth one is a leak without a row, and a foreign key (a column that must point to an existing row) has the same one. If invoice numbers must be unique over all tenants, Astoria can try numbers and learn from the error which ones are taken, and so how many invoices the others write. The manual calls this a covert channel, and warns that checks for unique values and references always bypass policies [[6]](#r6).

<a id="sl-18"></a>
## `SL-18` Cost of a Policy
<!-- Inside the Shared Table |  | When the gate is free, and which search it makes 700 times slower -->
Does the gate slow down the sorting? Measured with 2 million invoices, of which the largest tenant has 9 %, 180,000. That tenant asks. "WHERE by hand" has a `tenant_id = 88` in the query and no policy that restricts it, "policy" has only the policy, "both" has the two together:

```text
$ python3 lab.py policy
the largest tenant asks      WHERE by hand   policy   both     ms per request, one connection
one invoice                           0.08     0.10   0.13
sum of 180,000 invoices              62.05    55.71  72.61
search by lower(name)                 0.08    56.22  55.99
search by stored name                 0.08     0.08   0.07

plan of the search, policy alone
Gather (actual rows=1 loops=1)
  Workers Planned: 2
  Workers Launched: 2
  ->  Parallel Bitmap Heap Scan on invoices (actual rows=0 loops=3)
        Recheck Cond: (tenant_id = (current_setting('app.tenant'::text))::bigint)
        Filter: (lower(customer) = 'customer 1000001'::text)
        Rows Removed by Filter: 60000
        Heap Blocks: exact=7172
        ->  Bitmap Index Scan on invoices_pkey (actual rows=180000 loops=1)
              Index Cond: (tenant_id = (current_setting('app.tenant'::text))::bigint)
```

Each number contains all four commands, from `BEGIN` to `COMMIT`. Read it line by line:

- **One invoice and the sum**: no difference that this measurement could show. The three values of a line scatter, and the policy isn't even always the slower one. The setting is read once, and then it's an index search like any other.
- **Search by `lower(name)`**: 0.08 ms becomes 56 ms, 700 times as much. There's an index on exactly this expression, and it isn't used. The plan shows why: `Rows Removed by Filter: 60000` in each of three processes, so all 180,000 invoices of the tenant were read and compared.
- **Search by the stored name**: 0.08 ms again.

![Four bars for the same search. With a WHERE by hand 0.08 ms, with a policy alone 56 ms, with both 56 ms, with a policy and the stored column 0.08 ms](./figures/policy.svg)
*Figure 10: The policy itself costs next to nothing. What's expensive is an index that may not be used any more. Two of the four bars are too short to be seen. Measured by `lab.py policy`.*

The reason is the promise from [Path of One Query](#sl-15): the policy comes first, except for functions that are leakproof. `lower` isn't marked that way. So PostgreSQL may not hand "lower(customer) = ..." to the index, together with the tenant, before the policy has had its turn. It finds the tenant's rows first, and then compares. Writing the `WHERE` in addition doesn't help, because the policy is still there.

The cure is a column that holds the result already, so that only a plain `=` on text remains, which is leakproof:

```sql
ALTER TABLE invoices ADD COLUMN name_lower text GENERATED ALWAYS AS (lower(customer)) STORED;
CREATE INDEX by_stored ON invoices (tenant_id, name_lower);
```

The same happens to `LIKE 'mar%'` and to other searches whose functions aren't marked. An average tenant with 175,000 invoices feels it as much as this one with 180,000. A small one with 200 doesn't. So before you switch policies on, look for `Rows Removed by Filter` in the plans of your largest tenants. (`SELECT proname FROM pg_proc WHERE proleakproof` lists the functions that are allowed ahead.)

<a id="sl-19"></a>
## `SL-19` Limits of Many Schemas
<!-- Inside the Shared Table |  | What 24,000 empty tables cost before a customer has written a line -->
Forty drums need space, even when they're empty. In the bridge each tenant has its own tables, and the database keeps a file card about each table, each column and each index: the **catalog**. Here a database gets more and more schemas, with only three small, empty tables in each:

```text
$ python3 lab.py schemas
schemas   tables   catalog MB   add a column, s   one connection, MB   pg_dump, s
     10       30            8              0.00                  0.7   0.1
    100      300           10              0.01                  2.2   0.1
  1,000    3,000           32              0.10                 22.1   0.2
  8,000   24,000          197              1.07                163.8   out of shared memory
```

![Two lines that grow with the number of schemas. The catalog reaches 197 MB at 8,000 schemas, the memory of one connection 164 MB](./figures/schemas.svg)
*Figure 11: Both grow with the number of tables, although no table holds a single row. The second line is the memory of one connection, and there are 100 of them. Measured by `lab.py schemas`.*

- **The catalog** is harmless: 197 MB on disk for 24,000 tables.
- **The memory of a connection** isn't. PostgreSQL remembers the file card of each table that a connection has ever used, and by default it doesn't forget them. After a visit to all schemas that's 163.8 MB / 24,000 = 6.8 KB per table with its index, *for each connection*. (These tables have two columns. Real ones have more, so take it as the least.) A pooled connection visits all tenants sooner or later. For Folha: 160 tenants × 40 tables = 6,400 tables, times 6.8 KB = 44 MB, times 100 connections = 4.4 GB of the server's 32. With 333 tenants as in the pool it would be 9 GB. That's why the bridge has fewer tenants per server on this page.
- **Adding a column** to 8,000 tables took 1.07 seconds, 0.13 ms each. So the computer isn't the problem. But here nobody else was working. Each of these changes needs the table for itself for a moment, and waits for the longest query that's running on it. And if number 5,000 fails, there are two versions of Folha's tables, and the program has to be able to live with both.
- **The backup** failed at 8,000 schemas. `pg_dump` locks all tables at once, and the lock table has room for `max_locks_per_transaction` × connections = 64 × 100 = 6,400 with the default values [[18]](#r18). That's exactly the number of tables on a server of Folha's bridge, so nothing is left for anybody else. The setting has to be raised, before the day on which somebody needs the backup.

<a id="wp-20"></a>
## `WP-20` Twelve Meeting Places
<!-- Beyond the Table | Copies, keys and single customers | Where two tenants' data touch outside the database, and which wall holds there -->
Towels don't lie only in the drum. They lie on trolleys, in vans and in the lost and found. A row is copied many times after it has left the database, and no policy travels with it.

| Place | How two tenants meet there | The wall that holds |
|---|---|---|
| 1. Cache | the key is `invoice:90210` | the tenant is the first part of every key: `4711:invoice:90210`. One function builds all keys. See [Cache-Aside](../../caching-strategies/cache-aside/README.md) |
| 2. Web cache near the reader (CDN) | the page of one is stored under an address that others use as well | `Cache-Control: private` on everything behind a login |
| 3. Queue | a worker takes messages of all tenants and keeps the last one's setting | the tenant is a field of the message, and one transaction per message |
| 4. Log lines | support searches for an error and reads customers' names | numbers instead of contents, a tenant field, rights by field |
| 5. Exported files | `exports/invoices-2026-12.csv`, the same name for all | a folder per tenant, and links that are signed and expire |
| 6. Search index | a second copy of all rows, in a system without the policies | a filter that one place in the program adds, or an index per tenant |
| 7. Temporary files | `/tmp/report.pdf`, written by two requests at once | a random name per request, deleted at its end |
| 8. Backups | one file holds everybody | few people with access, and a restore that leads into a closed room, not into production |
| 9. Error messages | "90210 already exists", or a stack trace with foreign values | a fixed text for the customer, details in the log |
| 10. Metrics | a label with the customer's name, on a screen that others see | tenant numbers, and no shared screens |
| 11. Prompt of a language model | the search for matching texts runs over all tenants, or a chat history is shared | the search runs with the same token and policy as a click. A sentence in the prompt isn't a wall |
| 12. Memory of the program | a variable that lives longer than the request | nothing about a customer in variables that all requests share, see [GitHub](#rc-25) |

Two patterns repeat. **Names**: wherever something is stored under a name, the tenant belongs in the name. **Carriers**: wherever work is handed on, the tenant goes along as a field, and the next one sets its own dial from it.

Number 11 is young and already has its first case. On May 1, 2025, Asana, a tool for planning work, opened a door for AI programs, a so-called MCP server. On June 4 it found a logic flaw: users of that door could have seen data of other companies [[16]](#r16). Asana told a journalist that roughly 1,000 customers were affected. This is BleepingComputer's account, because at that time Asana had published no statement of its own. It was a second way to the same data, and each way needs its own check.

<a id="wp-21"></a>
## `WP-21` Per-Tenant Encryption Keys
<!-- Beyond the Table |  | What an own key adds, and which leak it doesn't stop -->
Carla could also seal her towels in bags that only she can open. In a database that means encryption with a key per tenant. What does it add?

- **Against the forgotten `WHERE`: usually nothing.** The program holds all keys, because it has to serve all tenants. If it picks the key by the row, it decrypts Bellevue's invoice for Astoria without a murmur. If it picks the key *by the token*, the foreign row can't be read. That's a second wall, but it has to be built that way on purpose.
- **Against a stolen disk or backup: a lot.** The rows are useless without the keys, which lie elsewhere.
- **For the end of a contract: a lot.** Delete the key, and the tenant's rows are unreadable in all backups at once, also in those from which you can't cut out single rows. That holds only if the key isn't in the same backups.
- **For the customer's lawyer.** Some customers want to hold the key themselves and be able to take it away.

**What it costs.** In the key service of AWS a key costs $1 a month [[12]](#r12). For 8,000 tenants that's $8,000 a month, nearly as much as all database servers of the pool, $9,082. So most systems keep one master key there, and 8,000 small keys in a table of their own, encrypted with the master key. That table needs a separate backup, kept for a short time: otherwise last month's backup brings a deleted key back, together with the rows. That's [Envelope Encryption](../../../security/cryptography-in-practice/envelope-encryption-kms/README.md). It also costs the search: the database can't compare or sort what it can't read. That's why companies encrypt single columns, such as bank account numbers, and not whole tables.

<a id="wp-22"></a>
## `WP-22` Taking One Tenant Out
<!-- Beyond the Table |  | Why "give me back last Tuesday" is a question of minutes in a silo and of hours in a pool -->
"Our trainee has deleted all invoices of November. Please give us back Tuesday." In a silo that's an ordinary restore. In the pool, 332 others have kept writing since Tuesday, and nobody may turn back *their* clock. The same difficulty returns when a tenant moves out and when it's deleted: its rows have to be picked out from among everybody's.

**Restore one tenant from the pool:**

1. Restore the backup of the *whole* server next to the live one, up to the minute before the accident. An average server holds 2,800 / 24 = 117 GB. At 100 MB/s that takes 1,170 seconds, about 20 minutes, plus the replay of the changes since the backup.
2. Copy the tenant's rows from there, table by table. Its 0.35 GB take 3.5 seconds.
3. Compare with what the tenant has written since then, and decide with the customer what wins.
4. Write the result back in the right order: customers first, then invoices, then lines, because rows refer to each other.

Of 20 minutes, 3.5 seconds are for the customer. Steps 3 and 4 have no formula, and they decide if it takes an hour or a day. So write and practice this tool *before* the first call. A cheap help is the **soft delete**: a deleted row only gets a date in a column `deleted_at`, and disappears for real 30 days later.

**Move tenant 88 into its silo.** Its 252 GB take 2,520 seconds at 100 MB/s, so 42 minutes, and the chain can't stop writing invoices for that long. PostgreSQL can copy a table while it's in use and then pass on each change. Since version 15 it can do that for part of the rows [[11]](#r11):

```sql
-- in the pool, which runs with wal_level = logical
CREATE ROLE mover LOGIN REPLICATION BYPASSRLS;  -- reads all tenants: give it a password, and delete it after the move
GRANT SELECT ON invoices TO mover;
CREATE PUBLICATION move_88 FOR TABLE invoices WHERE (tenant_id = 88);
-- in the new silo, where the empty tables exist already
CREATE SUBSCRIPTION from_pool CONNECTION 'host=pool-7 dbname=folha user=mover' PUBLICATION move_88;
```

1. Wait until the copy has caught up. It's behind by less than a second then.
2. Stop writes for tenant 88 only. Its users see "back in a minute".
3. Wait for the last change, then compare the number of rows and a checksum on both sides (exercise 4).
4. End the subscription in the silo: `DROP SUBSCRIPTION from_pool`. **Never skip this.** While it runs, it passes on deletions too, and step 6 would empty the silo as well. (In a trial it did, within two seconds.)
5. Change the entry "88 lives on ..." in the table that says where each tenant is, and allow writes again. That table is the subject of [Tenant Routing](../tenant-routing/README.md).
6. Delete the old rows a week later, in small portions. Until then, the way back exists, but only as long as nothing new was written in the silo.

The user `mover` has to be able to read the rows in spite of the policy. That's what `BYPASSRLS` is for, and why this role is deleted after the move. Without it, a trial with PostgreSQL 17 and the policy of this page stopped with `unrecognized configuration parameter "app.tenant"`: nobody had turned the dial. With a policy that gives zero rows instead, the silo would stay empty, and nobody would see an error. The comparison in step 3 catches that. Backups have the same problem, and the backup program `pg_dump` turns the setting `row_security` off for that reason: the query then fails instead of leaving out rows [[6]](#r6).

<a id="rc-23"></a>
## `RC-23` ChaosDB in Azure Cosmos DB, August 2021
<!-- Real Cases | Walls that held, and walls that didn't | How a notebook for charts led to the keys of other companies -->
Cosmos DB is a database service in Microsoft's cloud. Its customers share machines, and what separates them is Microsoft's own software. In August 2021 researchers of the security company Wiz showed that they could step through it. What follows is told by Wiz alone, also where it says what Microsoft did.

**What people saw.** The customers saw nothing. On August 9, 2021, the team got access to databases of other customers. On August 12 they told Microsoft, and on August 14 the feature was switched off [[14]](#r14). On August 23 Microsoft confirmed to them that several thousand customers were affected, and on August 26 it wrote to over 30 % of all Cosmos DB customers that they should change their keys [[13]](#r13)[[14]](#r14).

**What happened inside.** Since 2019 Cosmos DB had notebooks, web pages in which you write a bit of code and see a chart. In February 2021 they were switched on for everybody [[13]](#r13). Each notebook ran in a **container**, a closed-off compartment on a shared machine. Then one wall fell after the other [[14]](#r14):

![From the notebook of one customer, root access led past the firewall in the container to 25 certificates, and with them to the keys of more than 500 databases](./figures/chaos.svg)
*Figure 12: The firewall stood where the attacker already was, and behind it lay the keys. Drawn after the report of Wiz.*

1. Code in Python ran as an ordinary user. Code in C# ran as **root**, the user who may do everything in the container.
2. Rules against forbidden addresses were there, but *inside* the container. Root deleted them with one command, `iptables -F`.
3. One of those addresses was the WireServer, which supplies machines in Azure with their settings. It handed out 25 certificates of Microsoft, together with their private keys.
4. With one of them they could ask the control program of the region for its list. It showed more than 500 databases, also those of others, each with its key in encrypted form. Another of the 25 certificates decrypted those keys.

**The cause** was, in the words of the report, "a chain of misconfigurations" in the notebook feature. The decisive one for this page is the second: a wall that the prisoner can take down himself is none. Wiz recommends putting such rules outside of the container [[14]](#r14).

**What was changed.** When Wiz reported on it, the feature was still off and waiting for a redesign. Some of the stolen credentials were revoked by August 16. Customers were asked to create new keys [[13]](#r13)[[14]](#r14).

![A changing room with two rows of closed metal lockers and a bench between them. Each locker has its own door and lock](./figures/lockers.jpg)
*Figure 13: A door for each owner, and often there's one key somewhere that opens all of them. An attacker looks for that one. Photo: W.carter, [public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Locker_room_-_lockers_closed.jpg). Scaled down.*

In the laundry: Bellevue had its own room with a lock. But the board with all forty keys hung in a corridor that every driver could reach through the ironing room.

<a id="rc-24"></a>
## `RC-24` Atlassian, April 2022
<!-- Real Cases |  | Why it took up to 14 days to bring back 775 customers although there were backups -->
Atlassian makes Jira and Confluence, tools with which teams plan and write. Its customers live together: one service, with its databases and servers, serves many of them [[15]](#r15).

**What people saw.** On April 5, 2022, 775 customers couldn't reach their products any more. The first got them back on April 8, the last on April 18 [[15]](#r15). For the other customers everything worked, over 99.6 % of them.

**What happened inside.** An old app was to be removed from customers' sites. One team asked for it, another team ran an existing script. Instead of the numbers of the app, the request held the numbers of the *whole sites*. The program that deleted things accepted both kinds of numbers and gave no hint which one it had got. Between 07:38 and 08:01 it deleted 883 sites of 775 customers [[15]](#r15).

| April 2022 | What happened |
|---|---|
| 5th, 07:38 to 08:01 UTC | 883 sites are deleted |
| 5th, 08:53 | the cause is found |
| 5th to 14th | first way back, for 112 sites: a new site for each deleted one, about 70 steps, mostly one after the other. At this pace: three weeks for all |
| 9th | a second way is proposed: revive the old records, over 30 steps, many at the same time |
| 14th to 17th | the second way brings back the other 771 sites, about 12 hours per site |
| 18th | everybody is back |

**The cause of the length** wasn't lost data. There were backups, and at most five minutes of changes were lost according to the report. (57 customers were first put back to an earlier point, and for them the rest was still being recovered when the report appeared.) But a customer's site isn't one thing. Its parts lie in many services and many databases, between those of others, who were working with them all the time. So nobody could turn back a whole database. Single pieces had to be taken out of the backups by hand. Atlassian could restore *one* site, and had done so for a small number. It had no process for hundreds at once [[15]](#r15).

**What was changed.** The report announces it as a plan: soft deletes in all systems, so that deleted data stays recoverable for a time, and practiced, automatic restores for many sites at once [[15]](#r15).

In the laundry: the pieces of several hotels were thrown out by mistake, and a copy of each lies in the reserve store, mixed with everybody else's. Each towel has to be fished out by its number, and the laundry had done that only for a few hotels before.

<a id="rc-25"></a>
## `RC-25` GitHub, March 2021
<!-- Real Cases |  | How a login cookie moved from one request to the next -->
GitHub stores programs of millions of developers. On March 2, 2021, somebody reported something strange [[17]](#r17).

**What people saw.** A user was logged in as themselves, and suddenly they were logged in as somebody else. They logged out at once and reported it. A few hours later a second report came. On March 8 GitHub logged out everybody, as a precaution.

**What happened inside.** A program that answers requests keeps notes about each one: who's asking, which cookies came with it. (A **cookie** is the small text by which a site recognizes your browser, a badge like our token.) GitHub's web server Unicorn didn't take a new notepad for each request. It wiped the old one and used it again. That's harmless while one request follows the other. But shortly before, GitHub had added a second worker in the same program, a background thread, and when that ran into an error, its report reached for the shared notepad.

```mermaid
sequenceDiagram
    participant B as Background thread
    participant N as The one notepad
    participant M as Main thread
    M->>N: request 1, not logged in
    B->>N: error, keeps a reference<br/>to the notepad
    M->>N: wiped, request 2:<br/>cookie of user 2
    B->>N: reads the cookie of user 2
    M->>N: wiped, request 3:<br/>cookie of user 3
    B->>N: writes the cookie of user 2
    N-->>M: the answer to user 3<br/>carries user 2's cookie
```
*Figure 14: The page that user 3 got was right. Only the cookie was wrong, and with the next click user 3 was user 2. After GitHub's report.*

**The cause** was a combination: a new thread, an error at the right moment, and one object that several requests share, one after the other.

**What was changed.** On March 5 the background thread was taken out. On March 8 a change to Unicorn followed: each request gets its own notepad [[17]](#r17). That's the spring on the dial, because it holds even if somebody brings back a thread.

In the laundry: the dial stood on the hotel before. This time it wasn't Emre who forgot to turn it, but a second helper who turned it back.

# Build your own
The gate, the dial with its spring and a burglar who tests them, small enough to type along.

<a id="by-26"></a>
## `BY-26` A Pool With a Gate in Six Steps
<!-- Build Your Own | From a forgotten line to a burglar in the test | What you need, and what each step adds -->
You need Python 3.9 or later, and from step 4 on PostgreSQL 15 or later: `brew install postgresql@17` on a Mac, `sudo apt install postgresql` on Debian or Ubuntu. Save all files in one folder. Nothing has to be configured: a helper makes a small database in a temporary folder and deletes it at the end. (It looks for PostgreSQL in the usual place on a Mac, then for the command `initdb`, then in Debian's folder for version 17. If yours lies elsewhere, change `BIN`. It doesn't run as root.)

| Step | What's new | Where |
|---|---|---|
| `step1.py` | one table, one query, one forgotten condition | [Pool Model](#mo-07) |
| `step2.py` | the same request in pool, bridge and silo | [One Request, Three Designs](#mo-10) |
| `step3.py` | a signed token that says who asks | [Tenant from the Token](#mo-11) |
| `step4.py` | a policy in a real database | here |
| `step5.py` | one connection, two tenants | here |
| `step6.py` | a test that breaks in on every build | [Isolation Tests](#by-28) |

**The helper, `pg.py`.** `Connection` is a `psql`, PostgreSQL's command line, that stays open. That's exactly what a pool lends out. `SETUP` makes two roles, two users of the database. One owns the tables and may change them, the other one answers requests and may only read and write rows. `POLICY` is the gate from Level 2. The rest starts and stops the database, and you can copy it without studying it.

```python
# A throwaway PostgreSQL for steps 4 to 6: own folder, no network, gone at the end. Needs PostgreSQL 15 or later.
import os, shutil, subprocess, tempfile
MAC = "/opt/homebrew/opt/postgresql@17/bin"
BIN = MAC if os.path.exists(MAC) else os.path.dirname(os.path.realpath(shutil.which("initdb") or "/usr/lib/postgresql/17/bin/initdb"))

class Connection:                                            # one psql that stays open = one connection of the pool
    def __init__(self, home, role):
        self.p = subprocess.Popen([BIN + "/psql", "-h", home, "-U", role, "-d", "postgres", "-X", "-q", "-At", "-F", " | "],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        self("\\set VERBOSITY terse")
    def __call__(self, sql):
        self.p.stdin.write(sql + "\n\\echo ---done\n"); self.p.stdin.flush()
        lines = list(iter(lambda: self.p.stdout.readline().rstrip("\n"), "---done"))
        return "\n".join(lines) or "(nothing)"

class Postgres:
    def __enter__(self):
        self.home, self.open = tempfile.mkdtemp(prefix="folha", dir="/tmp"), []
        self.run("initdb", "-D", self.home + "/data", "-U", "admin", "-A", "trust", "--locale=C")
        self.run("pg_ctl", "-D", self.home + "/data", "-l", self.home + "/log", "-o", f"-c listen_addresses='' -k {self.home}", "-w", "start")
        return self
    def run(self, tool, *args): subprocess.run([f"{BIN}/{tool}", *args], check=True, stdout=subprocess.DEVNULL)
    def connect(self, role):
        self.open.append(Connection(self.home, role)); return self.open[-1]
    def __exit__(self, *error):
        for c in self.open: c.p.stdin.close(); c.p.wait()
        self.run("pg_ctl", "-D", self.home + "/data", "-m", "fast", "-w", "stop"); shutil.rmtree(self.home)

SETUP = """
CREATE ROLE folha_owner LOGIN;  -- owns the tables and changes them
CREATE ROLE folha_app   LOGIN;  -- answers the customers' requests, owns nothing
GRANT CREATE ON SCHEMA public TO folha_owner;
SET ROLE folha_owner;
CREATE TABLE invoices (tenant_id bigint, id bigint, customer text, euros int, PRIMARY KEY (tenant_id, id));
INSERT INTO invoices VALUES (12, 90210, 'Mar Azul Travel', 14400), (12, 90211, 'Tennis Club', 2100), (4711, 31007, 'Lopes Wedding', 5200);
GRANT SELECT, INSERT, UPDATE, DELETE ON invoices TO folha_app;
"""
POLICY = """
ALTER TABLE invoices ENABLE ROW LEVEL SECURITY;
ALTER TABLE invoices FORCE ROW LEVEL SECURITY;  -- for the owner too
CREATE POLICY own_rows ON invoices
  USING      (tenant_id = current_setting('app.tenant')::bigint)   -- which rows can be seen
  WITH CHECK (tenant_id = current_setting('app.tenant')::bigint);  -- which rows can be written
"""
```

**Step 4: the gate.** Five attempts, all through the role of the program:

```python
# The database adds the missing line by itself. Run: python3 step4.py
from pg import Postgres, SETUP, POLICY

def show(title, answer): print(f"-- {title}\n{answer}\n")

with Postgres() as db:
    db.connect("admin")(SETUP + POLICY)
    app = db.connect("folha_app")
    show("1. nobody has said for whom", app("SELECT * FROM invoices;"))
    app("BEGIN; SET LOCAL app.tenant = '4711';")
    show("2. Astoria asks, and the programmer forgot the WHERE", app("SELECT * FROM invoices;"))
    show("3. Astoria asks for 90210", app("SELECT * FROM invoices WHERE id = 90210;"))
    show("4. the plan of request 3", app("EXPLAIN (COSTS OFF) SELECT * FROM invoices WHERE id = 90210;"))
    show("5. Astoria writes an invoice for tenant 12", app("INSERT INTO invoices VALUES (12, 90212, 'nobody', 1);"))
```

```text
$ python3 step4.py
-- 1. nobody has said for whom
ERROR:  unrecognized configuration parameter "app.tenant"

-- 2. Astoria asks, and the programmer forgot the WHERE
4711 | 31007 | Lopes Wedding | 5200

-- 3. Astoria asks for 90210
(nothing)

-- 4. the plan of request 3
Index Scan using invoices_pkey on invoices
  Index Cond: ((tenant_id = (current_setting('app.tenant'::text))::bigint) AND (id = 90210))

-- 5. Astoria writes an invoice for tenant 12
ERROR:  new row violates row-level security policy for table "invoices"
```

The fifth one is `WITH CHECK` at work: Astoria can't slip a row into Bellevue's books either.

**Step 5: the dial.** Its two outputs stand in [State of a Pooled Connection](#sl-16):

```python
# One connection, two customers, one after the other. Run: python3 step5.py session | transaction
import sys
from pg import Postgres, SETUP, POLICY
kind = sys.argv[1]

with Postgres() as db:
    db.connect("admin")(SETUP + POLICY)
    c7 = db.connect("folha_app")                             # connection 7 of the pool
    def step(who, sql):
        answer = c7(sql)
        print(f"{who:10}{sql}")
        if answer != "(nothing)": print("            " + answer.replace("\n", "\n            "))
    step("Bellevue", "BEGIN;")
    step("Bellevue", "SET app.tenant = '12';" if kind == "session" else "SET LOCAL app.tenant = '12';")
    step("Bellevue", "SELECT id, customer, euros FROM invoices;")
    step("Bellevue", "COMMIT;")
    print("          connection 7 goes back into the pool, and Astoria's request gets it")
    step("Astoria", "BEGIN;")                                # an old report, whose programmer forgot to set the tenant
    step("Astoria", "SELECT id, customer, euros FROM invoices;")
    step("Astoria", "ROLLBACK;")
```

<a id="by-27"></a>
## `BY-27` Break It
<!-- Build Your Own |  | An attack that fails, and four that work -->
```python
# Three ways round the wall. Run: python3 break_it.py owner | input | number
import sys
from pg import Postgres, SETUP, POLICY

def ask(connection, sql): print(f"> {sql}\n{connection(sql)}")

with Postgres() as db:
    db.connect("admin")(SETUP + POLICY)
    app, owner = db.connect("folha_app"), db.connect("folha_owner")
    if sys.argv[1] == "owner":                               # the program logs in with the role that owns the table
        owner("ALTER TABLE invoices NO FORCE ROW LEVEL SECURITY; SET app.tenant = '4711';")
        ask(owner, "SELECT * FROM invoices;")
        ask(owner, "ALTER TABLE invoices FORCE ROW LEVEL SECURITY; SELECT * FROM invoices;")
    if sys.argv[1] == "input":                               # a search box whose text is glued into the query
        for typed in ("x' OR 'a' = 'a", "x'; SET LOCAL app.tenant = '12'; SELECT * FROM invoices WHERE 'a' = 'a",
                      "x' UNION ALL SELECT i.* FROM set_config('app.tenant', '12', true) LEFT JOIN invoices i ON 'a' = 'a"):
            app("BEGIN; SET LOCAL app.tenant = '4711';")
            ask(app, f"SELECT * FROM invoices WHERE customer = '{typed}';"); app("ROLLBACK;")
    if sys.argv[1] == "number":                              # a number that must be unique over all tenants
        owner("CREATE TABLE drafts (tenant_id bigint, id bigint UNIQUE); GRANT SELECT, INSERT ON drafts TO folha_app;" + POLICY.replace("invoices", "drafts"))
        app("BEGIN; SET LOCAL app.tenant = '12'; INSERT INTO drafts VALUES (12, 90210); COMMIT; SET app.tenant = '4711';")
        ask(app, "SELECT count(*) FROM drafts;")
        ask(app, "INSERT INTO drafts VALUES (4711, 90210);")
```

**The wrong role.** The program logs in as the owner of the table. The policy exists, the tenant is set correctly, and Astoria sees everything. `FORCE` cures it:

```text
$ python3 break_it.py owner
> SELECT * FROM invoices;
12 | 90210 | Mar Azul Travel | 14400
12 | 90211 | Tennis Club | 2100
4711 | 31007 | Lopes Wedding | 5200
> ALTER TABLE invoices FORCE ROW LEVEL SECURITY; SELECT * FROM invoices;
4711 | 31007 | Lopes Wedding | 5200
```

**The search box.** A customer types something, and the program glues it into the SQL. The first text is the classic trick that makes a condition always true. The gate holds: only Astoria's row comes back. The second text turns the dial first, and gets Bellevue's rows. The third does the same inside a single command, because `set_config` can be called in the middle of a query:

```text
$ python3 break_it.py input
> SELECT * FROM invoices WHERE customer = 'x' OR 'a' = 'a';
4711 | 31007 | Lopes Wedding | 5200
> SELECT * FROM invoices WHERE customer = 'x'; SET LOCAL app.tenant = '12'; SELECT * FROM invoices WHERE 'a' = 'a';
12 | 90210 | Mar Azul Travel | 14400
12 | 90211 | Tennis Club | 2100
> SELECT * FROM invoices WHERE customer = 'x' UNION ALL SELECT i.* FROM set_config('app.tenant', '12', true) LEFT JOIN invoices i ON 'a' = 'a';
12 | 90210 | Mar Azul Travel | 14400
12 | 90211 | Tennis Club | 2100
```

Many libraries let only one command through per text, and that stops the second attack, but not the third. Queries with parameters, in which the typed text never becomes a part of the command, stop all of them.

**The guessed number.** The table `drafts` demands numbers that are unique over all tenants. Astoria sees 0 drafts, and learns all the same that somebody has a draft 90 210:

```text
$ python3 break_it.py number
> SELECT count(*) FROM drafts;
0
> INSERT INTO drafts VALUES (4711, 90210);
ERROR:  duplicate key value violates unique constraint "drafts_id_key"
```

<a id="by-28"></a>
## `BY-28` Isolation Tests
<!-- Build Your Own |  | How the build finds the table that somebody added on a Friday -->
Policies hang on tables, and every month new tables appear. So the wall needs a guard that looks at *all* of them, also at those that didn't exist when the test was written. It asks the database's own catalog:

```python
# The burglar in the test suite: runs on every build. Run: python3 step6.py | python3 step6.py friday
import sys
from pg import Postgres, SETUP, POLICY

TABLES = """SELECT c.relname FROM pg_class c JOIN pg_attribute a ON a.attrelid = c.oid AND a.attname = 'tenant_id'
  WHERE c.relkind IN ('r', 'p')"""
UNLOCKED = TABLES + """ AND NOT (c.relrowsecurity AND c.relforcerowsecurity
  AND EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = c.oid)) ORDER BY 1;"""
STRONG = "SELECT rolname FROM pg_roles WHERE rolname = 'folha_app' AND (rolsuper OR rolbypassrls);"

with Postgres() as db:
    admin = db.connect("admin"); admin(SETUP + POLICY)
    if "friday" in sys.argv:                                 # a new feature, written in a hurry
        admin("""CREATE TABLE notes (tenant_id bigint, text text); GRANT SELECT ON notes TO folha_app;
                 INSERT INTO notes VALUES (12, 'Bellevue is for sale');""")
    checks = [("every table with a tenant_id is locked", admin(UNLOCKED)), ("the app's role can't skip policies", admin("RESET ROLE;" + STRONG))]
    app = db.connect("folha_app")
    for table in admin(TABLES + " ORDER BY 1;").split("\n"):
        app("BEGIN; SET LOCAL app.tenant = '4711';")         # Astoria tries to read everything
        checks.append((f"Astoria sees no foreign row in {table}", app(f"SELECT * FROM {table} WHERE tenant_id <> 4711;")))
        app("ROLLBACK;")
    for name, found in checks:
        print(f"ok    {name}" if found == "(nothing)" else f"FAIL  {name}: {found}")
    print("build", "passes" if all(found == "(nothing)" for _, found in checks) else "stopped")
```

```text
$ python3 step6.py
ok    every table with a tenant_id is locked
ok    the app's role can't skip policies
ok    Astoria sees no foreign row in invoices
build passes
```

On Friday somebody adds a table `notes` and forgets the policy:

```text
$ python3 step6.py friday
FAIL  every table with a tenant_id is locked: notes
ok    the app's role can't skip policies
ok    Astoria sees no foreign row in invoices
FAIL  Astoria sees no foreign row in notes: 12 | Bellevue is for sale
build stopped
```

There are two kinds of tests in it, and you need both. The first two checks read the *configuration*, and find a table before it holds any data. The last ones *try to break in*, and find holes that no list of settings knows. An important detail is that they log in with the program's own role. With the administrator's role each test would see everything, or, if it only checks that Astoria gets its own rows, pass for the wrong reason.

The break-in needs something to steal: an empty table passes every time, so the test data must hold rows of a foreign tenant in each table. The first check covers only a part of that gap: a table with no policy at all. A policy that says `USING (true)` on an empty table passes both.

What neither of them sees: a table without a column `tenant_id`, a view or a materialized view, a function with `SECURITY DEFINER`, a cache, a search index. Add a rule that each new table either has that column or stands on a short list of shared tables, and break-in attempts through the web interface: log in as Astoria, ask for each of Bellevue's numbers, expect 404 each time.

<a id="by-29"></a>
## `BY-29` Exercises
<!-- Build Your Own |  | Four problems, from a multiplication to a move -->
**1. The price of a promise.** The sales team wants to promise a silo to each of the 300 tenants that come after number 88 in size. What does that cost a month, if small servers are enough?

<details><summary>Answer</summary>

300 × $16.09 = $4,827 a month. Moving them out saves less than you'd hope: with 7,700 tenants left, counted as average ones, the pool needs 7,700 / 333.3 = 23.1, so 24 servers as before. By the number of tenants nothing is saved at all. These are the largest ones, though, and they take more than an average share of rows with them, so in practice it's a server or several. A price for the silo below $16 loses money in any case.
</details>

**2. The cache behind the wall.** In `step2.py` all three designs leak through the cache. Repair it with one line.

<details><summary>Answer</summary>

The tenant becomes part of the key. `python3 answers.py cache` contains this function and tries all three designs:

```python
def cached(cache, design, tenant, number):
    key = (tenant, number)                               # the tenant is part of the name
    if key not in cache: cache[key] = step2.find(design, tenant, number)
    return cache[key]
```

```text
$ python3 answers.py cache
pool Bellevue: ('Mar Azul Travel',) Astoria: None
bridge Bellevue: ('Mar Azul Travel',) Astoria: None
silo Bellevue: ('Mar Azul Travel',) Astoria: None
```

`None` means "nothing found". The hit rate hardly suffers, because two tenants never had a right to the same entry anyway.
</details>

**3. The view.** A **view** is a stored query that can be read like a table. The owner of the tables has no `FORCE` and creates a view of all invoices above 5,000 euros. What does Astoria see through it, and which single command repairs it?

<details><summary>Answer</summary>

It sees Bellevue's too. A view reads with the rights of the role that owns it, and the owner passes the gate. `ALTER VIEW large SET (security_invoker = true)` makes it read with the rights of whoever asks. With `FORCE` this owner would be held by the gate as well, but a view made by a superuser wouldn't:

```text
$ python3 answers.py view
view of the owner:
12 | 90210 | Mar Azul Travel | 14400
4711 | 31007 | Lopes Wedding | 5200
security_invoker:
4711 | 31007 | Lopes Wedding | 5200
```
</details>

**4. The move.** Move tenant 12 from the pool into a silo and prove that nothing is missing before you delete anything.

<details><summary>Answer</summary>

Two databases, a copy, and a proof from each side: number of rows, sum of euros, and a checksum, a short text computed from all rows in a fixed order, which changes if a single letter differs. Only if the proofs are equal, the old rows go:

```python
        a(SETUP + "RESET ROLE;"); b(SETUP + "DELETE FROM invoices; RESET ROLE;")
        proof = "SELECT count(*), sum(euros), md5(string_agg(i::text, ';' ORDER BY id)) FROM invoices i WHERE tenant_id = 12;"
        a(f"COPY (SELECT * FROM invoices WHERE tenant_id = 12) TO '{pool.home}/12.copy';")
        b(f"COPY invoices FROM '{pool.home}/12.copy';")
        print("pool:", a(proof)); print("silo:", b(proof))
        assert a(proof) == b(proof)
        a("DELETE FROM invoices WHERE tenant_id = 12;")
        print("left in the pool:", a("SELECT count(*) FROM invoices WHERE tenant_id = 12;"))

{"cache": cache, "view": view, "move": move}[sys.argv[1]]()
```

```text
$ python3 answers.py move
pool: 2 | 16500 | b3738d90c3585a20d378c4c5c697365a
silo: 2 | 16500 | b3738d90c3585a20d378c4c5c697365a
left in the pool: 0
```

In real life the tenant keeps writing during the copy. That's what the publication in [Taking One Tenant Out](#wp-22) is for.
</details>

The page's other programs: `python3 cost.py table` prints the costs of Level 2, `python3 lab.py policy` and `python3 lab.py schemas` repeat the measurements of Level 3.

# Reference
Mistakes, sums, words and sources, to look things up.

<a id="rf-30"></a>
## `RF-30` What People Get Wrong
<!-- Reference | To look things up | Nine sentences that sound right -->
| Sentence | What's true |
|---|---|
| "Each customer has their own database, so we're safe." | Safe from a forgotten condition. Not from a wrong tenant, a shared cache or a shared key |
| "We have row-level security." | Which role does the program log in with? If it owns the tables and `FORCE` is missing, there's no gate |
| "The tenant is in the address, and we check that the user is logged in." | Logged in isn't enough. The tenant in the address has to be the one in the token |
| "We set the tenant at the start of the request." | With `SET` it stays after the end as well. `SET LOCAL`, inside the transaction |
| "Policies make every query slow." | A comparison on a whole number uses the index as before. Searches with functions that aren't leakproof can lose theirs |
| "The data is encrypted, so tenants can't see each other's." | The program decrypts for whoever it believes to be asking |
| "A silo is only a question of money." | It's also 8,000 updates, 8,000 backups and 8,000 things that can fail |
| "We can move to silos later." | Yes, if `tenant_id` is in every table and every key from the first day. Adding it later is the expensive part |
| "Nobody has complained, so nothing leaked." | The one who sees too much rarely calls, and the one who's harmed can't know |

<a id="rf-31"></a>
## `RF-31` Formulas & Glossary
<!-- Reference |  | The sums of the page and its words -->
- **Silo** a month = tenants × (server + smallest disk) = n × $16.09
- **Pool** a month = ⌈n / tenants per server⌉ × $365 + GB × $0.115
- **Break-even**: (large server + smallest disk) / a silo = (365 + 3.68) / 16.09 = 22.9, so from tenant 23 on
- **Restoring one tenant from a pool** ≈ size of the *whole* server / speed, not the size of the tenant

| Word | Meaning |
|---|---|
| Tenant | a customer company, with all its users and data |
| Pool, bridge, silo | everything shared, partly shared, nothing shared but the operation |
| Row-level security, policy | a condition that the database adds to every query on a table |
| `FORCE` | the policy holds for the table's owner too |
| `SET LOCAL` | a setting that ends with the transaction |
| Leakproof | a function that reveals nothing about its arguments, and may run before the policy |
| Connection pool | open lines to the database that requests borrow one after the other |
| Schema | a folder of tables inside a database |
| Covert channel | information that gets out without a row, for example through an error |
| Soft delete | a mark instead of a deletion, with a date for the real one |

<a id="rf-32"></a>
## `RF-32` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS, SaaS Lens, "Silo, Pool, and Bridge Models" [link](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/silo-pool-and-bridge-models.html) | `read` |
| <a id="r2"></a>2 | Microsoft, Azure Retail Prices API, Azure Database for PostgreSQL flexible server, region eastus: B1MS, Edsv5 per vCore, Storage Data Stored, read on December 23, 2026 [link](https://prices.azure.com/api/retail/prices?$filter=serviceName%20eq%20%27Azure%20Database%20for%20PostgreSQL%27%20and%20armRegionName%20eq%20%27eastus%27%20and%20priceType%20eq%20%27Consumption%27) | `read` |
| <a id="r3"></a>3 | Microsoft, "Compute options, Azure Database for PostgreSQL", read in December 2026 [link](https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/concepts-compute) | `read` |
| <a id="r4"></a>4 | Microsoft, "Storage options, Azure Database for PostgreSQL", read in December 2026 [link](https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/concepts-storage) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17, "SET" and "System Administration Functions" (`set_config`) [link](https://www.postgresql.org/docs/17/functions-admin.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17, "Row Security Policies" [link](https://www.postgresql.org/docs/17/ddl-rowsecurity.html) | `read` |
| <a id="r7"></a>7 | PostgreSQL 17, "CREATE POLICY" [link](https://www.postgresql.org/docs/17/sql-createpolicy.html) | `read` |
| <a id="r8"></a>8 | PostgreSQL 17.2, `src/backend/rewrite/rowsecurity.c` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_2/src/backend/rewrite/rowsecurity.c) | `read` |
| <a id="r9"></a>9 | PgBouncer, "Configuration" and [Features](https://www.pgbouncer.org/features.html), read in December 2026 [link](https://www.pgbouncer.org/config.html) | `read` |
| <a id="r10"></a>10 | PostgreSQL, "Security Information", read on December 23, 2026 [link](https://www.postgresql.org/support/security/), with [CVE-2024-10976](https://www.postgresql.org/support/security/CVE-2024-10976/) and [CVE-2026-120154](https://www.postgresql.org/support/security/CVE-2026-120154/) | `read` |
| <a id="r11"></a>11 | PostgreSQL 17, "Row Filters" of logical replication [link](https://www.postgresql.org/docs/17/logical-replication-row-filter.html) | `read` |
| <a id="r12"></a>12 | AWS, "KMS pricing", read in December 2026 [link](https://aws.amazon.com/kms/pricing/) | `read` |
| <a id="r13"></a>13 | N. Ohfeld, S. Tzadik, "ChaosDB: How we hacked thousands of Azure customers' databases", Wiz, August 26, 2021 [link](https://www.wiz.io/blog/chaosdb-how-we-hacked-thousands-of-azure-customers-databases) | `read` |
| <a id="r14"></a>14 | Wiz, "ChaosDB explained: Azure's Cosmos DB vulnerability walkthrough", November 11, 2021 [link](https://www.wiz.io/blog/chaosdb-explained-azures-cosmos-db-vulnerability-walkthrough) | `read` |
| <a id="r15"></a>15 | Atlassian, "Post-Incident Review on the Atlassian April 2022 outage" [link](https://www.atlassian.com/blog/atlassian-engineering/post-incident-review-april-2022-outage) | `read` |
| <a id="r16"></a>16 | B. Toulas, "Asana warns MCP AI feature exposed customer data to other orgs", BleepingComputer, June 18, 2025 [link](https://www.bleepingcomputer.com/news/security/asana-warns-mcp-ai-feature-exposed-customer-data-to-other-orgs/) | `read` |
| <a id="r17"></a>17 | D. Bussink, "How we found and fixed a rare race condition in our session handling", GitHub, March 18, 2021 [link](https://github.blog/security/vulnerability-research/how-we-found-and-fixed-a-rare-race-condition-in-our-session-handling/) | `read` |
| <a id="r18"></a>18 | PostgreSQL 17, "Lock Management" [link](https://www.postgresql.org/docs/17/runtime-config-locks.html) | `read` |
