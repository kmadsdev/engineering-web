<!-- NW-13.07 | deep | M -->
# AWS
`NW-13.07` [Cloud](../../README.md) › Cloud Fundamentals › Providers · about 57 minutes

Amazon Web Services rents out computers, storage and more than 200 other things, by the second and by the piece. The names look like a wall. Behind all of them stands the same small mechanism: a signed request to an address, a few checks, a thing that starts, and a clock that runs until somebody stops it. After this page you can follow one request from the key to the bill, find the 25 services that carry most systems, sign a request by hand, and tell which part of AWS another part leans on when a region fails.

**Needs**: [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md), [Message Authentication (HMAC)](../../../security/cryptographic-primitives/message-authentication/README.md). **Leads to**: [Cloud IAM Roles & Policies](../../accounts-access/cloud-iam-roles-policies/README.md), [Virtual Machines (EC2, Compute Engine)](../../compute/virtual-machines/README.md), [Data Transfer Costs](../../finops/data-transfer-costs/README.md), [Amazon Web Services / AWS](../../../systems/amazon-web-services-aws/README.md).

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
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">House of 200 Counters</a></td><td>Why two people who need five things aren't lost among 200</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Thursday's Lamps</a></td><td>How six forgotten lamps cost twice as much as the whole evening</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From the House to AWS</a></td><td>What the card, the ring, the clock and the sign are in a computer</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Addresses -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Addresses</h3>
    <h8>Who and where</h8></td>
    <td nowrap><code>AD-04</code></td><td><a href="#ad-04">Accounts, Roles & Resource Names</a></td><td>How a request says who's asking, and for which thing</td></tr>
    <tr><td nowrap><code>AD-05</code></td><td><a href="#ad-05">Regional Endpoints</a></td><td>To which address a request goes, and what happens without a region</td></tr>
    <!-- Services -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Services</h3>
    <h8>What the names mean</h8></td>
    <td nowrap><code>SV-06</code></td><td><a href="#sv-06">Map of 25 Services</a></td><td>Which counters most systems need, and what they'd be called elsewhere</td></tr>
    <tr><td nowrap><code>SV-07</code></td><td><a href="#sv-07">Container Services Compared</a></td><td>Which of four ways to run a container fits, by who keeps the machines</td></tr>
    <tr><td nowrap><code>SV-08</code></td><td><a href="#sv-08">SQS, SNS, EventBridge & Kinesis</a></td><td>Which of four counters keeps a message, for how long and for whom</td></tr>
    <tr><td nowrap><code>SV-09</code></td><td><a href="#sv-09">Managed Open Software vs AWS-Only Services</a></td><td>Which counters lend a piano, and which lend a curtain</td></tr>
    <!-- Bill & Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Bill & Limits</h3>
    <h8>What it costs</h8></td>
    <td nowrap><code>BL-10</code></td><td><a href="#bl-10">Three Sizes of One Bill</a></td><td>Which line is the largest for a small, a middle and a big shop</td></tr>
    <tr><td nowrap><code>BL-11</code></td><td><a href="#bl-11">Quotas & Budget Alerts</a></td><td>What stops you, what only tells you, and how late it tells you</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 22 minutes</td></tr>
    <!-- One Request -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>One Request</h3>
    <h8>From key to bill</h8></td>
    <td nowrap><code>RQ-12</code></td><td><a href="#rq-12">One Launch in Slow Motion</a></td><td>What happens in the six seconds between the command and the bill</td></tr>
    <tr><td nowrap><code>RQ-13</code></td><td><a href="#rq-13">Signature Version 4</a></td><td>Which bytes are sealed, and what the seal doesn't protect</td></tr>
    <tr><td nowrap><code>RQ-14</code></td><td><a href="#rq-14">Refused Requests</a></td><td>How to read a refusal, and at which station it happened</td></tr>
    <tr><td nowrap><code>RQ-15</code></td><td><a href="#rq-15">Idempotent Launches (Client Tokens)</a></td><td>How a slip that's handed in twice still gives six machines</td></tr>
    <tr><td nowrap><code>RQ-16</code></td><td><a href="#rq-16">API Throttling</a></td><td>Why 600 small orders take five minutes and one big order takes none</td></tr>
    <!-- Inside the House -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Inside the House</h3>
    <h8>What leans on what</h8></td>
    <td nowrap><code>SA-17</code></td><td><a href="#sa-17">Global Services & Control Planes</a></td><td>Which few things have one home, and why us-east-1 matters to everybody</td></tr>
    <tr><td nowrap><code>SA-18</code></td><td><a href="#sa-18">Service Dependencies</a></td><td>Which counters borrow from other counters of the same house</td></tr>
    <tr><td nowrap><code>SA-19</code></td><td><a href="#sa-19">Usage Types on the Bill</a></td><td>How a launch turns into the word BoxUsage and a price</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really broke</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">AWS Virginia, December 7, 2021</a></td><td>How a routine step blocked the network behind the counters for seven hours</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">AWS Virginia, October 20, 2025</a></td><td>Why one empty entry in a register stopped so many other counters</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">An Empty Bucket, April 2024</a></td><td>How a bucket with nothing to lend cost 1,300 dollars in two days</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Four steps</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">A Signed Counter in Four Steps</a></td><td>What a service must check before it hands anything over</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four tasks from a sum to a sweeper</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>Five sums and nine words</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A house that lends everything, a tiny theater and six lamps. No computer needed.

<a id="id-01"></a>
## `ID-01` House of 200 Counters
<!-- The Idea | A scene | Why two people who need five things aren't lost among 200 -->
At the edge of town stands a department store in which nothing is sold. Everything is lent, by the hour. It has more than 200 counters: one for chairs, one for lamps, one for pianos, and many whose names tell a stranger nothing at all.

![Looking up into a department store: four floors of galleries with golden arches around one hall, shop after shop on each floor, under a colored glass dome](./figures/department-store.jpg)
*Figure 1: One entrance, many counters, and each one keeps its own shelves. In the house of this page the counters lend things instead of selling them. Photo: Benh LIEU SONG, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Galerie_Lafayette_Haussmann_Dome.jpg). Scaled down.*

Yara and Tomek run a tiny theater, the Matchbox. For one evening they need 60 chairs, six lamps, a piano, a curtain that opens by itself, and a van. At the entrance they get three things:

- **A card with a number.** Card 1234 belongs to the theater. Everything they borrow is written on it, and so is the bill.
- **A badge.** Tomek's says "stage manager". A stage manager may borrow and bring back. The badge doesn't open the cash office.
- **A ring with a seal.** Tomek writes on a slip what he wants, and presses the ring on it. This is a strange ring: its mark grows out of every word on the slip. If somebody turns 6 lamps into 60 afterwards, the mark no longer fits. The ring itself never leaves Tomek's hand.

![A house with 200 small counters in eight rows. Five are colored: chairs, lamps, piano, curtain and van. Yara and Tomek stand in front with card 1234 and the badge of a stage manager](./figures/house.svg)
*Figure 2: They need five counters. The other 195 can stay a mystery for the whole evening.*

At every counter the same thing happens. Somebody looks at the slip: is the seal right, and is the slip from the last few minutes? May this badge do that, here? Then the things come over the counter, and **a clock starts**. (A few counters charge by the piece instead.) Whoever has understood one counter has understood them all.

The curtain is different in one way. The house invented it, and nobody else in the world lends one like it. The piano is by a maker that everybody knows, so another house has the same. If the Matchbox ever moves, the piano is easy to replace. The stage that was built around the curtain isn't.

<a id="id-02"></a>
## `ID-02` Thursday's Lamps
<!-- The Idea |  | How six forgotten lamps cost twice as much as the whole evening -->
The evening is a success, and it brings two surprises.

![Four pictures. On Tuesday at 18:00 Tomek gets chairs, lamps, piano, curtain and van, and the clocks start. At 18:40 he asks for 15 more chairs and a sign says 60 per card. At 23:00 everything goes back except the lamps in the cellar. On Thursday the bill is 214 instead of 70](./figures/thursday.svg)
*Figure 3: Nothing broke, and nobody made a mistake at a counter. The sign had always hung there, and the clock did what a clock does.*

**The sign.** 75 tickets are sold, so Tomek goes back for 15 more chairs. "60 per card", says a sign. It isn't about money, and it isn't about the badge. The house wants to have chairs for others too, and it wants nobody to borrow 6,000 by a slip of the pen.

**The clock.** At 23:00 they bring back the chairs, the piano, the curtain and the van. The lamps stand in the cellar of the theater, behind the coats. A lamp costs 0.50 an hour whether it shines or not.

| Borrowed on Tuesday from 18:00 | Price per hour | Until | Cost |
|---|---:|---|---:|
| 60 chairs | 0.02 each | Tuesday 23:00 | 6 |
| 6 lamps | 0.50 each | Tuesday 23:00 | 15 |
| piano | 6 | Tuesday 23:00 | 30 |
| curtain | 0.80 | Tuesday 23:00 | 4 |
| van | 3 | Tuesday 23:00 | 15 |
| **the evening** | | | **70** |
| the same 6 lamps, forgotten | 0.50 each | Thursday 23:00, 48 hours more | **144** |

Next time they do three things differently.

![Three pictures. A helper of the theater has a note to bring back six lamps on Tuesday at 23:30. The sign for chairs is raised from 60 to 80 a week before. A letter says that the card has reached 100](./figures/cures.svg)
*Figure 4: Only the first cure stops the clock, and they had to arrange it themselves: the house takes no end on a slip. The second one is for the guests, and the letter only makes the surprise smaller.*

The letter alone would have come late. With the lamps still out, the card passes 100 on Wednesday at 9:00, ten hours after the evening, and the letter needs some hours more. It says "100", and it doesn't fetch the lamps.

<a id="id-03"></a>
## `ID-03` From the House to AWS
<!-- The Idea |  | What the card, the ring, the clock and the sign are in a computer -->
AWS is such a house, and what it lends stands in its own buildings: computers, disks, databases, addresses. A program or a person who wants something sends a slip over the internet. Each counter is called a **service** and has its own name and its own price list. The house has branches all over the world. A branch is called a **region**, and what you borrow in one isn't on the shelves of another.

![Seven pairs. Card and account, ring and secret key, badge and role, counter for lamps and service, clock and price per second, sign and quota, house in the next town and region](./figures/map.svg)
*Figure 5: Everything in the house has its counterpart at AWS. In the rest of this page a lamp is a rented computer.*

| Word | In the house | In plain words |
|---|---|---|
| **Account** | card 1234 | who pays, and whose things these are |
| **Role** | the badge | a list of what its wearer may do |
| **Secret key** | the ring | a secret that makes signatures and never travels |
| **Signature** | the seal | proof that this request is from the owner of the key, and unchanged |
| **Service** | a counter | one kind of thing that you can rent |
| **Region** | the house in this town | a group of buildings in one part of the world |
| **Metering** | the clock | counting what you use, by the second, the piece or the gigabyte |
| **Quota** | "60 per card" | the most that one account gets before it has to ask |

**Where the picture stops being true.** A ring whose mark depends on the text doesn't exist in metal. In a computer it's plain arithmetic, and you'll build it at the end of this page. The clerk at the counter knows Tomek's ring because the house gave it to him: AWS holds the same secret and presses its own seal to compare. Nobody at AWS looks at your slip. Programs check it, in thousandths of a second. Lamps come back on a cart, but a rented computer is simply switched off, and what was stored in it can be gone. And **not everything has a clock**. Some counters charge per visit, or per gigabyte that you carry out. Nothing of that can be brought back, so the helper with the watch can't save it.

**Where you've met it.** Many of the apps on your phone rent their computers there or at one of its two big rivals, Google and Microsoft. On October 20, 2025, the part of AWS near Washington had trouble for most of a day, and many services around the world with it. [Level 3](#rc-21) tells why so many counters failed together.

**In one breath**: AWS is a house with 200 counters and one way of asking: a sealed slip. The counter checks the seal, the badge and the sign on the wall, then it hands the thing over and starts a clock, or counts the pieces. The clock runs until you bring the thing back, whether you use it or not.

What does such a slip look like on the wire, which 25 counters does everybody need, and which line of the bill grows when a small shop gets big?

# Level 2: How it works
The Matchbox now sells its tickets online. The things it borrows are computers, a database and a place for its posters. A few words come first:

- **Request**: a message from one program to another that asks for something. On the web it has a method (`GET` fetches, `POST` hands something in), an address and some lines called headers.
- **API**: the list of requests that a service understands. AWS calls each one an action, such as `RunInstances`.
- **Virtual machine**: a rented computer. It's a share of a big one, and at AWS its name is an instance.
- **vCPU**: one processor of a virtual machine, usually half of a real core.
- **Bucket**: a named place for files at the service S3.
- **Load balancer**: a machine that spreads visitors over several others.
- **NAT gateway**: the way out to the internet for machines that can't be reached from outside.
- **Zone**: a group of buildings inside a region that's meant to fail alone.
- **Control plane**: the part of a service that takes orders and writes down who has what. It starts and lists machines, and it isn't the machines themselves.
- **Tag**: a label that you stick on a thing, such as `show = premiere`.
- **Security group**: a list on a machine's door that says who may connect.
- **CDN**: many places around the world that keep copies, so that a picture comes from nearby.
- **Kubernetes**: a program that starts containers on many machines and keeps them running. A container is a program packed with everything it needs.

![Console, command line and program send the same signed request to ec2.us-east-1. Behind it stand the checks, then the control plane, which starts six machines. A meter counts them per second](./figures/parts.svg)
*Figure 6: Three ways to ask, one kind of request. The web page of AWS, the command line and a program of your own all end at the address of the service.*

The way of one request, here for six machines before a premiere:

1. Yara types a command, clicks a button or runs a tool. Each builds the same text: "`RunInstances`, six pieces, this size".
2. The tool signs the text with the secret key and sends it to `ec2.us-east-1.amazonaws.com`.
3. The service checks the seal, then the badge, then its limits.
4. It writes down six new machines and answers with their names and a request ID.
5. The machines start. From that second on they're billed.

## Reference account

| Parameter | Value | Origin |
|---|---|---|
| Account, region | `123456789012`, `us-east-1` in Northern Virginia | set |
| Machine | `m6i.xlarge`, 4 vCPU and 16 GiB, $0.192 per hour | list [[1]](#r1) |
| Launch for the premiere | 6 machines = 24 vCPU | set |
| Quota for such machines | 40 vCPU = 10 machines | set, 5 vCPU in a new account [[2]](#r2) |
| Way to the region | 10 ms in one direction | set |
| Hours in a month | 730 | calc |

**set** is a value chosen for this page, **calc** is computed here, **list** is AWS's public price in December 2026 without any discount. The "60 per card" of the house is the 40 vCPU of this account.

<a id="ad-04"></a>
## `AD-04` Accounts, Roles & Resource Names
<!-- Addresses | Who and where | How a request says who's asking, and for which thing -->
Every counter needs to know whose card it is, which badge, and which lamp exactly. AWS has one form of name for all three, the ARN (Amazon Resource Name):

```text
arn:aws:ec2:us-east-1:123456789012:instance/i-0c4e8a1b2c3d4e5f6     one machine
arn:aws:iam::123456789012:role/stage-manager                         one role
arn:aws:s3:::matchbox-posters/premiere.pdf                           one file
     |   |        |               |
     |   |        |               the thing itself, in the words of its service
     |   region   account
     partition and service
```

The six fields are the word `arn`, the partition, the service, the region, the account and the thing itself. The colons between them are always there, and some fields are empty for a reason [[3]](#r3). A role has no region, because identities count in all regions. A bucket has neither region nor account in its name, because bucket names are unique among all customers. That sounds harmless, and [one of the cases](#rc-22) is about exactly this.

- **The account is the hard wall.** Two accounts share nothing until both sides agree. That's why companies give production and tests separate ones ([Landing Zones & Account Structure](../../accounts-access/landing-zones-account-structure/README.md)).
- **The first field is a wall too.** A partition is a separate AWS with its own accounts: `aws` for most of the world, `aws-cn` for China, `aws-us-gov` for the American government. An account lives in exactly one of them.
- **What a role may do** is written in policies, and the order in which they're read has its own page: [Cloud IAM Roles & Policies](../../accounts-access/cloud-iam-roles-policies/README.md).

Sources: [[3]](#r3)[[4]](#r4)

<a id="ad-05"></a>
## `AD-05` Regional Endpoints
<!-- Addresses |  | To which address a request goes, and what happens without a region -->
Tomek has to go to the house in which the lamps stand. For a program that's a matter of the address, which AWS calls an endpoint. It has the same form for most services:

```text
https://ec2.us-east-1.amazonaws.com        machines in Northern Virginia
https://ec2.eu-west-1.amazonaws.com        machines in Ireland: another list, another quota
https://iam.amazonaws.com                  identities, one address for all commercial regions
```

AWS had 40 regions with 127 zones in December 2026 [[5]](#r5). A machine, a queue or a table lives in one region, and a list of machines shows only those of the address you asked. **A forgotten machine in another region isn't hidden, you just asked the wrong house.** The bill shows all of them.

- **No region is a region too.** `ec2.amazonaws.com` without one goes to `us-east-1` [[4]](#r4). So do old scripts and copied commands.
- **Global services** such as IAM, CloudFront and Route 53 have one address. What that means on a bad day stands in [Level 3](#sa-17).
- **The address is part of the seal.** A request signed for Ireland is refused in Virginia.

Sources: [[4]](#r4)[[5]](#r5)

<a id="sv-06"></a>
## `SV-06` Map of 25 Services
<!-- Services | What the names mean | Which counters most systems need, and what they'd be called elsewhere -->
Read the first column and forget the names at first. Each row is something that a system needs, in the order in which most people meet it.

| What it is | AWS | [Google Cloud](../google-cloud/README.md) | [Azure](../microsoft-azure/README.md) | Explained in |
|---|---|---|---|---|
| who may do what | IAM | IAM | Entra ID, Azure RBAC | [Cloud IAM](../../accounts-access/cloud-iam-roles-policies/README.md) |
| files, any number | S3 | Cloud Storage | Blob Storage | [Object Storage](../../../data-storage/files-blocks-objects/object-storage/README.md) |
| a computer by the second | EC2 | Compute Engine | Virtual Machines | [Virtual Machines](../../compute/virtual-machines/README.md) |
| a disk over the network | EBS | Hyperdisk | Managed Disks | [Block Storage](../../../data-storage/files-blocks-objects/block-storage/README.md) |
| your own private network | VPC | VPC | Virtual Network | [VPC](../../cloud-networking/virtual-private-cloud/README.md) |
| one door for many machines | Elastic Load Balancing | Cloud Load Balancing | Load Balancer, Application Gateway | [Layer 4 vs Layer 7 Balancing](../../../networking/load-balancing/layer-4-vs-layer-7-balancing/README.md) |
| more machines when it's busy | EC2 Auto Scaling | managed instance groups | Scale Sets | [Autoscaling Groups](../../compute/autoscaling-groups/README.md) |
| names on the internet | Route 53 | Cloud DNS | Azure DNS | [DNS Resolution](../../../networking/dns/dns-resolution/README.md) |
| copies near the reader | CloudFront | Cloud CDN | Front Door | [CDNs](../../../networking/proxies-cdns/content-delivery-networks/README.md) |
| PostgreSQL or MySQL, run for you | RDS | Cloud SQL | Azure Database | [PostgreSQL](../../../data-storage/relational-engines/postgresql/README.md) |
| PostgreSQL on storage of its own | Aurora | AlloyDB | HorizonDB (preview) | [Distributed SQL](../../../data-storage/relational-engines/distributed-sql/README.md) |
| one row by its key, very fast | DynamoDB | Firestore, Bigtable | Cosmos DB | [Key-Value Stores](../../../data-storage/database-families/key-value-stores/README.md) |
| a memory that forgets | ElastiCache | Memorystore | Managed Redis | [Distributed Caches](../../../system-design/cache-operations/distributed-caches/README.md) |
| a function that runs when called | Lambda | Cloud Run functions | Azure Functions | [Functions](../../compute/functions/README.md) |
| containers, started for you | ECS, Fargate | Cloud Run | Container Apps | [Managed Containers](../../compute/managed-containers/README.md) |
| Kubernetes | EKS | GKE | AKS | [Managed Kubernetes](../../compute/managed-kubernetes/README.md) |
| a front door for requests | API Gateway | API Gateway | API Management | [Functions](../../compute/functions/README.md) |
| a list of work | SQS | Pub/Sub, Cloud Tasks | Service Bus, Queue Storage | [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md) |
| one message to many | SNS | Pub/Sub | Service Bus | [below](#sv-08) |
| "tell me when something happens" | EventBridge | Eventarc | Event Grid | [below](#sv-08) |
| a log of events to read again | Kinesis Data Streams | Pub/Sub, Managed Service for Apache Kafka | Event Hubs | [Apache Kafka](../../../distributed-systems/brokers/apache-kafka/README.md) |
| steps that must all happen | Step Functions | Workflows | Logic Apps | [Durable Execution](../../../apis-backend/correctness-patterns/durable-execution/README.md) |
| numbers, logs and alarms | CloudWatch | Cloud Monitoring, Cloud Logging | Azure Monitor | [Budgets & Anomaly Alerts](../../finops/budgets-anomaly-alerts/README.md) |
| who called what, and when | CloudTrail | Cloud Audit Logs | Activity Log | [Cloud IAM](../../accounts-access/cloud-iam-roles-policies/README.md) |
| keys that encrypt | KMS | Cloud KMS | Key Vault | [Envelope Encryption & KMS](../../../security/cryptography-in-practice/envelope-encryption-kms/README.md) |

The Google and Azure columns name the nearest relative in December 2026, not the same thing. Most pairs stand in Google's and Microsoft's own tables [[6]](#r6)[[7]](#r7)[[40]](#r40). Aurora also speaks MySQL, its two relatives here don't. Two that come soon after: CloudFormation reads a file that lists the things you want and orders them all for you. Bedrock rents out language models, such as those behind a chat assistant, and charges by the amount of text.

The Matchbox needs seven rows: IAM, S3, EC2, EBS, VPC, a load balancer and RDS.

![Bars per year. 12 in 2005, 295 in 2014, 1,023 in 2017 and between 2,000 and 2,800 every year since 2020](./figures/announcements.svg)
*Figure 7: Nobody reads all of it. Since 2020 AWS has published more than 2,000 announcements a year, six to eight a day. Many only bring a known service to one more region or size. Counted on December 23, 2026 in AWS's own list [[8]](#r8), the numbers are in announcements.csv.*

The counters came slowly, and the base of the list is old: S3 in March 2006, a queue in July and computers in August of the same year. Load balancing followed in 2009, DynamoDB in 2012, Lambda in 2014, Fargate in 2017 and Bedrock in 2023. The dates with their announcements are in `launches.csv` next to this page.

Sources: [[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[37]](#r37)[[40]](#r40)

<a id="sv-07"></a>
## `SV-07` Container Services Compared
<!-- Services |  | Which of four ways to run a container fits, by who keeps the machines -->
AWS has several counters for it, and the question that separates them is simple: who looks after the machine underneath?

| You bring | You take care of | Counter | Good when | Loses when |
|---|---|---|---|---|
| a container | nothing below it | Fargate, started through ECS | few people, changing load | the machines would be full all day |
| a container | your own EC2 machines | ECS on EC2 | steady load, or a machine type of your choice | nobody wants to patch machines |
| Kubernetes files | the cluster's versions, extras and machines. With EKS Auto Mode, AWS runs the machines too | EKS | several teams that know Kubernetes, or another cloud too | there are three services and two engineers |
| a function | nothing | Lambda | calls come rarely or in bursts | it waits a lot, or is busy all day |

The last two columns are a rule of thumb, not a statement by AWS. Your own load and prices decide.

Kubernetes has an entrance fee: $0.10 per hour for each cluster, $73 a month before the first container runs, and $0.60 per hour once its version is out of standard support [[10]](#r10). For the Matchbox that's more than its two machines. The simplest service of the family, App Runner, takes no new customers any more, and AWS points to a simple mode of ECS instead [[11]](#r11). **A counter that nobody else has can also close.**

Sources: [[10]](#r10)[[11]](#r11)

<a id="sv-08"></a>
## `SV-08` SQS, SNS, EventBridge & Kinesis
<!-- Services |  | Which of four counters keeps a message, for how long and for whom -->
Four counters pass messages on, and beginners take the wrong one because all four sound alike. Ask two questions: how many should get it, and what happens if the receiver is away?

| | SQS | SNS | EventBridge | Kinesis Data Streams |
|---|---|---|---|---|
| In a picture | a box of tasks, each taken by one worker | a loudspeaker | a switchboard with rules | a diary that many read |
| Who gets a message | one of the workers | every subscriber | every target whose rule fits | every reader, each at its own pace |
| Kept for | 4 days, at most 14 [[12]](#r12) | not kept. To a queue or a function it's tried 100,015 times over 23 days [[13]](#r13) | not kept. Tried for 24 hours and up to 185 times [[14]](#r14) | 24 hours, at most 365 days [[15]](#r15) |
| After reading | the worker deletes it | gone | gone | still there |
| Sold ticket at the Matchbox | "print this ticket" | "sold: tell mail, seats and statistics" | "only if the ticket costs over 100" | "all clicks, to count them again tomorrow" |

- **The usual pair is SNS in front of SQS**: one message to many, and a queue for each receiver, so that nobody misses it when they're down.
- **A queue delivers more than once now and then.** So a worker checks first whether this ticket is already printed, see [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).
- **"Dropped" is a real outcome.** SNS and EventBridge throw a message away when their tries are used up, unless you gave them a second queue for the failures, a [dead-letter queue](../../../distributed-systems/delivery-guarantees/dead-letter-queues/README.md).

Sources: [[12]](#r12)[[13]](#r13)[[14]](#r14)[[15]](#r15)

<a id="sv-09"></a>
## `SV-09` Managed Open Software vs AWS-Only Services
<!-- Services |  | Which counters lend a piano, and which lend a curtain -->
The piano is by a known maker, the curtain is the house's own. Each row of the map is one or the other, and it decides how hard it is to leave.

| | Piano: open software, run for you | Curtain: only here |
|---|---|---|
| Examples | RDS for PostgreSQL, ElastiCache, EKS, managed Kafka | DynamoDB, SQS, Lambda's events, Step Functions, IAM |
| What you talk to | a protocol that others speak too | AWS's own API, signed |
| What you save | backups, patches, a second copy | often the machines as well |
| Moving out | copy the data, change an address | copy the data, and rewrite each place that calls it |

- **Take the curtain where it earns more than it binds.** A queue behind one small module of your program is a day's work to replace. Fifty tables read from everywhere aren't.
- **It isn't only about the API.** S3 is AWS's own invention, and others now accept its requests: Cloudflare's R2 implements the S3 API, with some operations missing [[41]](#r41), and Google's Cloud Storage works with some tools written for S3 [[42]](#r42). What holds people there is the volume: each gigabyte that leaves costs money ([Data Transfer Costs](../../finops/data-transfer-costs/README.md)).
- **Permissions are the quiet part.** Roles and policies don't move, whatever the rest is made of. More in [Vendor Lock-In & Portability](../../cloud-models/vendor-lock-in-portability/README.md).

Sources: [[41]](#r41)[[42]](#r42)

<a id="bl-10"></a>
## `BL-10` Three Sizes of One Bill
<!-- Bill & Limits | What it costs | Which line is the largest for a small, a middle and a big shop -->
The clock doesn't ask how busy you are. That's why the same shop, built the same way, has another largest line at each size. Here it is with a load balancer, machines and a database in two zones, two NAT gateways and a bucket for posters. Each answer has 50 KB. These are the set values that sizes.py works with, at the list prices of us-east-1, opened on December 23, 2026. The database is PostgreSQL [[1]](#r1)[[16]](#r16):

| | One theater | A city | A country |
|---|---:|---:|---:|
| Requests a month | 100,000 | 30 million | 3 billion |
| Sent to visitors | 5 GB | 1.5 TB | 150 TB |
| Machines, each with a 20 GB disk | 2 `t3.small` at $0.0208 an hour | 4 `m6i.large` at $0.096 | 40 `m6i.xlarge` at $0.192 |
| Database in two zones | `db.t4g.small` at $0.065, 20 GB | `db.m6i.large` at $0.356, 200 GB | `db.r6i.4xlarge` at $4.00, 4,000 GB |
| Through the NAT gateways | 1 GB | 100 GB | 10 TB |
| In the bucket | 10 GB | 200 GB | 20 TB |

```text
$ python3 sizes.py
$ per month       one theater        a city     a country
internet                 0.00        126.00     11,312.20
machines                33.57        286.72      5,670.40
database                52.05        305.88      3,840.00
load balancer           16.46         28.43      1,216.42
NAT gateways            65.75         70.20        515.70
addresses               14.60         14.60         14.60
bucket                   0.23          4.60        460.00
together               182.66        836.42     23,029.33
largest line     NAT gateways      database      internet
its share                 36%           37%           49%
$ per million        1,826.58         27.88          7.68
```

![Three columns of shares. At one theater the NAT gateways are the largest with 36 percent, at a city the database with 37 percent, at a country the internet traffic with 49 percent](./figures/sizes.svg)
*Figure 8: A small shop pays for things that stand there, a big one for what goes out. Computed by sizes.py.*

One line by hand, the database of the city: $0.356 x 730 h = $259.88, and 200 GB x $0.23 = $46.00, together $305.88 of $836.43, or 37 %.

- **One theater** (100,000 requests a month) pays most for two gateways that hardly anything passes: 2 x $0.045 x 730 h = $65.70, and one gigabyte adds 5 cents. The cure is to do without them. Machines with public addresses of their own reach the internet directly, and a [security group](../../cloud-networking/security-groups-network-acls/README.md) lets nobody in except the load balancer. A third of the bill is gone. What's lost is the second wall: one wrong line in that list, and the machines stand open.
- **A city** (30 million) has filled its machines and its database. Here two things save the most: machines of the right size, and a [commitment](../../finops/savings-plans-reserved-capacity/README.md), the promise to rent for one or three years at a lower price.
- **A country** (3 billion) sends 150 TB to its visitors, and half the bill is the last step to the internet. Now a CDN and smaller answers pay off, and nobody cares about a gateway.
- **Per million requests** the price falls from $1,827 to $7.68. The small shop isn't badly built. It pays for standing ready.

The first 100 GB to the internet each month are free, which is why the theater pays nothing there. What isn't in the table: traffic between the two zones, requests to the bucket, backups, logs, a support plan, and the credits that a new customer gets. For the smallest size a function that costs nothing while nobody calls is often the better answer ([Functions](../../compute/functions/README.md)).

Sources: [[1]](#r1)[[16]](#r16)

<a id="bl-11"></a>
## `BL-11` Quotas & Budget Alerts
<!-- Bill & Limits |  | What stops you, what only tells you, and how late it tells you -->
"60 per card" stops Tomek. The letter doesn't. AWS has both, and people confuse them until the first large bill.

| | Quota | API rate limit | Budget alert |
|---|---|---|---|
| In the house | the sign | only so many slips a minute | the letter |
| Counts | things you have, such as vCPU | calls per second | money |
| When you pass it | the request fails at once | the request fails, try again later | a mail |
| Protects | the house, and you from a loop | the house | nobody by itself. It informs |
| Example | 5 vCPU of ordinary machines in a new account, 0 of the P family with graphics cards [[2]](#r2) | 5 launch calls at once, then 2 per second [[17]](#r17) | updated up to three times a day, usually 8 to 12 hours apart [[18]](#r18) |

With 5 vCPU, the first `m6i.xlarge` starts and the second one is refused, and **the premiere's six machines need a request beforehand**. AWS may approve such a request, approve a part of it, or say no [[19]](#r19).

- **A quota isn't a promise.** It's the permission to ask. Whether a host is free is another question ([Virtual Machines](../../compute/virtual-machines/README.md)).
- **Quotas count per region**, unless AWS notes otherwise [[39]](#r39). A second region that you plan to flee to needs its own request, long before.
- **What really stops a clock is a helper with a watch**: a job of your own that deletes each thing after its end. Exercise 4 builds one. A budget can do more than write if you give it an action: it can then stop chosen machines, or forbid new ones [[43]](#r43). It still works with numbers that are hours old.

Sources: [[2]](#r2)[[17]](#r17)[[18]](#r18)[[19]](#r19)[[39]](#r39)[[43]](#r43)

You now know the counters, the clock and the signs. But how can a clerk who holds only a slip of paper be sure that Tomek wrote it, and that nobody changed the 6?

# Level 3: Under the hood
One request in slow motion, its seal byte by byte, everything that can stop it, and what the counters lean on themselves.

<a id="rq-12"></a>
## `RQ-12` One Launch in Slow Motion
<!-- One Request | From key to bill | What happens in the six seconds between the command and the bill -->
Yara orders six machines for the premiere, 10 ms away from the region. It's Tomek's slip from Level 1 again, with milliseconds instead of minutes.

![Eight steps from the laptop over the front door, IAM and EC2 to the hosts, with their times](./figures/launch.svg)
*Figure 9: The answer comes after one second, the machines after six. In between they have names and a state, and cost nothing. Times from journey.py.*

```text
$ python3 journey.py
done at      who         what
    0 ms    laptop      signs the request with the secret key
   40 ms    network     opens the connection, two round trips
   50 ms    network     the request travels
   51 ms    front door  time stamp, key and seal are checked
   55 ms    IAM         may this role launch machines here?
   60 ms    EC2         rate, quota and slip number are checked
  990 ms    EC2         picks hosts, writes six entries 'pending'
 1000 ms    network     the answer travels
 6000 ms    hosts       machines start, state 'running', the bill starts
```

The way and the work inside are set values, the sums follow from them. Three things to look at:

- **50 of the first 60 ms are travel.** The check of the seal needs almost nothing. A program that keeps its connection open saves 40 ms with every further call.
- **"200 OK" doesn't mean "it runs".** The answer describes six entries with the state `pending`. Whoever connects right after it finds nobody. Ask `DescribeInstances` until the state is `running`, or let the tool wait (`aws ec2 wait instance-running`).
- **The bill starts at `running`**, not at the command, and counts seconds, with a minimum of 60 [[36]](#r36). It ends when you stop or terminate the machine. Its disks go on costing until they're deleted.

AWS documents each of these checks, but not their order inside, nor how long each takes. The steps from 51 to 990 ms are this page's picture of it.

Sources: [[17]](#r17)[[20]](#r20)[[25]](#r25)[[36]](#r36)

<a id="rq-13"></a>
## `RQ-13` Signature Version 4
<!-- One Request |  | Which bytes are sealed, and what the seal doesn't protect -->
This is the slip. The key in it is the one that AWS publishes for tests, everything else is what a tool would send. The line breaks inside the last header and the body are only for reading.

```text
$ python3 step1.py launch
POST / HTTP/1.1
content-type: application/x-www-form-urlencoded; charset=utf-8
host: ec2.us-east-1.amazonaws.com
x-amz-date: 20261215T170000Z
authorization: AWS4-HMAC-SHA256
    Credential=AKIDEXAMPLE/20261215/us-east-1/ec2/aws4_request,
    SignedHeaders=content-type;host;x-amz-date,
    Signature=b8fd1bf4f59960067ee677705023bc6fddee6006f5924b29a7a6da9f6d5d4eec
content-length: 143

Action=RunInstances
&Version=2016-11-15
&InstanceType=m6i.xlarge
&ImageId=ami-0a1b2c3d4e5f60718
&MinCount=6
&MaxCount=6
&ClientToken=premiere-lamps-1
```

| Part | What it says |
|---|---|
| `Credential=AKIDEXAMPLE` | the ID of the key. It's public, and AWS finds the secret and the account with it |
| `20261215/us-east-1/ec2/aws4_request` | the scope: this seal is good for that day, that region, that service |
| `x-amz-date` | the second in which it was sealed, in UTC |
| `SignedHeaders` | the headers that the seal covers. The host must be one of them |
| `Signature` | 32 bytes, written as 64 characters |
| the body | the action, its settings and the slip number. Its fingerprint is inside the seal |

![Upper row: the secret key goes through day, region and service and becomes the signing key. Lower row: the request in fixed form becomes a fingerprint. Both meet in the signature](./figures/signature.svg)
*Figure 10: Above, the secret is ground down to a key for one day, one region and one service. Below, the text is ground down to 32 bytes. The last step joins them.*

Two tools do the work. **SHA-256** turns any text into 32 bytes, its fingerprint: change one letter, and about half of the bits change, in no order that anybody can predict. An **[HMAC](../../../security/cryptographic-primitives/message-authentication/README.md)** is a fingerprint in which a secret is stirred in. Whoever has the result can't get the secret back. They could only try secrets one after the other, and there are far too many.

Four steps make the seal [[21]](#r21). The request is written in one fixed form, so that both sides see the same bytes. Settings in the address are sorted by name there, so `?b=2&a=1` and `?a=1&b=2` get the same seal. Its fingerprint goes into a short text with the time and the scope. The secret key is turned into a signing key by four HMACs, one after the other: day, region, service, and the word `aws4_request`. That key signs the short text. AWS does the same with its copy of the secret and compares.

**Why so many steps?** Because the machine that checks requests in Ireland shouldn't hold a secret that works everywhere. It only needs the key of the day for Ireland and its service. The page [Cloud IAM](../../accounts-access/cloud-iam-roles-policies/README.md) shows the same with a temporary key, and measures it: about 12 µs in Python for the whole signature.

What the seal doesn't do:

- **It doesn't hide anything.** The slip can be read by whoever holds it. Only the encrypted connection (TLS) keeps it private.
- **It doesn't count.** The same slip handed in twice within a few minutes fits twice. Exercise 2 tries it, and the [slip number](#rq-15) is the cure.
- **It doesn't cover what isn't listed.** A header that's missing in `SignedHeaders` can be changed on the way.
- **It says who, not whether.** The badge is checked afterwards.

A sister, SigV4a, signs with a pair of keys and names a set of regions instead of one. It's needed for addresses that lead to several regions [[21]](#r21).

Sources: [[20]](#r20)[[21]](#r21)[[22]](#r22)

<a id="rq-14"></a>
## `RQ-14` Refused Requests
<!-- One Request |  | How to read a refusal, and at which station it happened -->
The clerk usually says at which point he stopped reading, and that's half of the repair. Here is a real refusal from December 23, 2026: the question "who am I?" without any seal. The tool that asked kept only the headers of the answer.

```http
GET /?Action=GetCallerIdentity&Version=2011-06-15 HTTP/1.1
Host: sts.us-east-1.amazonaws.com

HTTP/1.1 403 Forbidden
x-amzn-RequestId: 05db1ea3-36ae-4544-8504-b9b77dcf98d8
Content-Type: text/xml
Content-Length: 297
Date: Wed, 23 Dec 2026 08:13:08 GMT
```

Even a refusal has a request ID. It's the number that helps AWS's support to find the case, so write it into your logs. The reason stands in the body, a short XML text. This is its form at EC2, with an example from the manual [[23]](#r23):

```xml
<Response>
  <Errors><Error>
    <Code>InvalidInstanceID.NotFound</Code>
    <Message>The instance ID 'i-1a2b3c4d' does not exist</Message>
  </Error></Errors>
  <RequestID>ea966190-f9aa-478e-9ede-example</RequestID>
</Response>
```

A program reads the `Code`, a person the `Message`.

| Refusal | Where it stopped | Usual cause |
|---|---|---|
| `MissingAuthenticationToken` | before the seal | the request isn't signed: the tool found no key, or something removed the header |
| `SignatureDoesNotMatch` | the seal | wrong secret, a space in the path, a proxy that changed a header |
| "Signature expired", `RequestExpired` | the time stamp | the clock of the machine is wrong |
| "Credential should be scoped to a valid Region" | the scope | signed for another region |
| `UnauthorizedOperation`, `AccessDenied` | the badge | no rule allows it, or one forbids it |
| `VcpuLimitExceeded` | the sign | the quota is used up. Trying again doesn't help |
| `RequestLimitExceeded` | the queue at the counter | too many calls. Trying again later helps |
| `InsufficientInstanceCapacity` | the shelf | nothing free in this zone. Try another zone or size, with a new slip number |

**How old may a slip be?** In most cases five minutes, says the general manual [[20]](#r20). EC2 gives 15 minutes in its own [[23]](#r23). Don't plan with either: keep the [clock](../../../distributed-systems/time-order/clock-skew-ntp/README.md) right.

A program should try the same again only for `RequestLimitExceeded`, and for errors of the 500 kind. `InsufficientInstanceCapacity` needs another plan first. AWS's own libraries do that by themselves, a few times, with growing and random pauses ([Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md)).

Sources: [[20]](#r20)[[23]](#r23)[[24]](#r24)

<a id="rq-15"></a>
## `RQ-15` Idempotent Launches (Client Tokens)
<!-- One Request |  | How a slip that's handed in twice still gives six machines -->
Tomek phones the counter and orders six lamps, and the line goes dead. Did they write it down? If he orders again, there may be twelve. If he doesn't, there may be none.

The cure is a number that he chooses himself, before the first try. "Slip premiere-lamps-1: six lamps." The counter keeps a list of the numbers it has seen. The same number with the same words gets the old answer, and nothing new happens. The same number with other words is refused, with `IdempotentParameterMismatch` [[25]](#r25).

| Try | Slip number | Words | Answer | Machines |
|---:|---|---|---|---:|
| 1 | premiere-lamps-1 | six | lost on the way back | 6 |
| 2 | premiere-lamps-1 | six | the same six names | 6 |
| 3 | premiere-lamps-1 | seven | `IdempotentParameterMismatch` | 6 |
| 4 | none | six | `VcpuLimitExceeded`: 48 of 40 vCPU | 6 |

In the last row only the sign saved them. With a quota of 64 vCPU there would be twelve machines.

- **The default protects less than it seems.** Without a number of your own, a random one is used for the request [[26]](#r26). That helps when the library repeats this one request. If your script crashes and starts again, it makes a new number and asks for six more.
- **So take the number from the thing you want**, not from the clock: `premiere-lamps-1`, or the number of the deployment. It has room for 64 characters.
- **The number counts once per zone, if the slip names one.** A subnet names one too, so that's the usual case. The same slip sent to another zone starts six more. Only a slip without zone and subnet counts once in the whole region. So after a lost answer, ask first what the first try made, and change the zone afterwards.

The general pattern, with its table and its races, is at [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

Sources: [[25]](#r25)[[26]](#r26)

<a id="rq-16"></a>
## `RQ-16` API Throttling
<!-- One Request |  | Why 600 small orders take five minutes and one big order takes none -->
The counter for machines has a dish of tokens on it. Each slip costs one. The dish holds five, and two new ones fall in every second. For launches there's a second dish that counts machines instead of slips: it holds 1,000, and also gets two per second [[17]](#r17).

Say that the Matchbox rehearses a national sale and wants 600 machines. (Its quota would have to be 2,400 vCPU for that.) A loop calls ten times a second, one machine per call, and repeats what was refused:

```text
$ python3 throttle.py
600 machines     calls    refused    last call accepted
  1 in a call     600       2376       297.5 s
 10 in a call      60        216        27.5 s
100 in a call       6          0         0.5 s
600 in a call       1          0         0.0 s
```

![A line climbs from 1 to 600 machines in 297.5 seconds, two per second. A dot at time zero shows that one call for 600 machines is accepted at once](./figures/throttle.svg)
*Figure 11: With the standard limits the first five are free, then the refill decides. A faster program only gets more refusals. Computed by throttle.py.*

One row by hand: 600 calls need 600 tokens. Five are there, 595 have to fall in, at two per second. 595 / 2 = 297.5 s. With one call for 600, one token of five and 600 of 1,000 are enough.

These are the standard limits, and you can plan with them. For machines of the M, C and R families EC2 refills up to ten times faster while the zone has room to spare. That's 20 calls and 20 machines a second, for launches of at most 150 at a time. It isn't promised and can drop to nothing at any moment [[17]](#r17).

**A dish like this makes monitoring blind.** Listing all machines without a filter has its own dish of 50 with 10 per second, for the whole account in that region. If 30 programs ask once a second, it's empty after 2.5 s, and then two of three questions are refused. A deployment tool that asks the same way is refused too. Two cures:

- **Ask in pages** (`MaxResults`) or by ID. That's a dish of 100 with 100 per second, or more. A filter by tag alone isn't enough: 100 with 20.
- **Ask less.** One program asks and the others read its answer, or EventBridge tells you about each change.

`MaxCount=600` has its own risk. With `MinCount=600` you get all or nothing, with `MinCount=1` whatever is there. Say which one you mean.

Sources: [[17]](#r17)[[26]](#r26)

<a id="sa-17"></a>
## `SA-17` Global Services & Control Planes
<!-- Inside the House | What leans on what | Which few things have one home, and why us-east-1 matters to everybody -->
The house in every town has its own shelves. A few things exist only once: the list of badges, the register of names, the plan of the road signs. That list stands in the office of the first house, and copies hang everywhere.

AWS splits most services into two parts. The **control plane** changes things: create, describe, delete. The **data plane** does the daily work: answer a query, pass on a packet, check a badge [[28]](#r28). The first is a large program with many helpers and fails more often. The second is built to go on alone. In general terms: [Control Plane vs Data Plane](../../../system-design/core-trade-offs/control-plane-vs-data-plane/README.md).

| Global service | Changes are made in | The daily work happens |
|---|---|---|
| IAM | us-east-1 | in every region, from copies |
| Route 53 | us-east-1, since December 2025 with a standby in us-west-2 | at many places in the world |
| CloudFront | us-east-1 | at many places in the world |
| Organizations | us-east-1 | nowhere, it only manages |
| Global Accelerator | us-west-2 | at many places in the world |

So when the control plane in us-east-1 is down, your roles in Frankfurt go on working. What you can't do from anywhere is create a role, change a CloudFront setting or, for some calls, a bucket: creating a bucket asks us-east-1 for the name, whatever region it's for, and so does changing its policy [[27]](#r27).

- **An emergency plan must not begin with "create".** Roles, buckets, DNS entries and quotas of the second region are made on a quiet day. That's [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md).
- **Use the regional addresses** for sessions (STS) and for the console. Their general addresses live in one region.

![Long gray windowless buildings behind a black fence and a row of trees, with a road and a lawn in front. A row of large machines stands on the roof](./figures/ashburn.jpg)
*Figure 12: The other end of an address in us-east-1 is a place. These halls in Ashburn, Virginia, are described by the photographer as AWS's. Neither the building nor AWS's manual says which services are inside. Photo: Vahurzpu, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:AWS_servers_in_Ashburn,_group_1,_2020-10-09_1.jpg). Scaled down.*

Sources: [[27]](#r27)[[28]](#r28)

<a id="sa-18"></a>
## `SA-18` Service Dependencies
<!-- Inside the House |  | Which counters borrow from other counters of the same house -->
The counters borrow from each other. The lamp counter keeps its list in the filing room, the piano counter rents the van. A guest doesn't see that until the filing room is locked.

AWS has no public map of this. The best source is its own reports after an outage, because they have to say why service B failed when A did. From the report on October 2025 [[30]](#r30):

```mermaid
flowchart LR
    D["DynamoDB<br/>in us-east-1"] --> E["EC2: starting<br/>new machines"]
    D --> L["Lambda: creating<br/>and calling functions"]
    D --> S["STS and console<br/>sign-in"]
    D --> R["Redshift queries"]
    E --> N["Network Load Balancer:<br/>new machines whose<br/>network came late"]
    N --> C["Amazon Connect:<br/>phone calls"]
    L --> C
```
*Figure 13: Read an arrow as "is needed by". One counter that others use as a filing cabinet took four with it, and two more through those. From AWS's report.*

- **The product page doesn't name its helpers.** A service that promises 99.9 % can still fail together with your database, because both lean on the same third one ([Correlated Failures](../../../reliability-performance/failure-modes/correlated-failures/README.md)).
- **Starting is the fragile part.** In both reports of this page the machines that were already running went on. Whatever has to launch something, such as autoscaling, a new container or a replacement, stood still.
- **How to use a report**: list every service with its times, and mark each sentence with "relies on", "depends on" or "because". AWS publishes one when a significant share of control plane calls fails or infrastructure is hit [[31]](#r31).

Sources: [[30]](#r30)[[31]](#r31)

<a id="sa-19"></a>
## `SA-19` Usage Types on the Bill
<!-- Inside the House |  | How a launch turns into the word BoxUsage and a price -->
The clock writes a line for every hour. At the end of the month these lines are the bill, and the words on them aren't the words of the console. One of the premiere's six machines, one hour, in the names of the export's columns [[35]](#r35):

| Column | Value |
|---|---|
| `line_item_usage_account_id` | `123456789012` |
| `line_item_usage_start_date` | `2026-12-15T18:00:00Z` |
| `line_item_operation` | `RunInstances` |
| `line_item_usage_type` | `BoxUsage:m6i.xlarge` |
| `line_item_usage_amount` | `1.0` |
| `line_item_unblended_cost` | `0.192` |

The action of the request has become a column. `BoxUsage` is the old word for "a machine ran". In Oregon the same line says `USW2-BoxUsage:m6i.xlarge`, so **the region hides in the first letters**, and northern Virginia mostly has none. Six machines for five hours are 30 such lines, together 30 x 0.192 = $5.76.

If a line on your bill means nothing to you, search the price list for its usage type. If you want to know who started it, look for `RunInstances` in CloudTrail at the hour of its first line. How lines find a team is explained at [Cost Allocation & Showback](../../finops/cost-allocation-showback/README.md).

Sources: [[1]](#r1)[[35]](#r35)

<a id="rc-20"></a>
## `RC-20` AWS Virginia, December 7, 2021
<!-- Real Cases | What really broke | How a routine step blocked the network behind the counters for seven hours -->
**What people saw.** From 7:33 in the morning, Pacific time, new machines couldn't be started in us-east-1 and the list of machines came late or not at all. Logins to the console failed. Machines that were already running went on.

**What happened inside.** AWS has two networks there. Customers and most services live in the main one. A smaller internal network holds the helpers: monitoring, internal names (DNS), the services that check rights, and parts of the control plane of EC2. Devices between the two pass the traffic across.

![Bars over the day in Pacific time. The internal network is congested from 7:30 to 14:22. Launching fails until 14:40, sessions until 16:28, API Gateway until 16:37. Machines that were already running aren't affected](./figures/december.svg)
*Figure 14: Yellow is what customers felt. The last two yellow bars end two hours after the red one: a repaired network doesn't mean that everything behind it is repaired. Where the report names no start, the bar begins at 7:30. Source: AWS's report [[29]](#r29).*

| Pacific time | Event |
|---|---|
| 7:30 | an automated step adds capacity to one service in the main network. Many clients in the internal network react in an unexpected way, and a wave of connections overwhelms the devices between the networks |
| right after | delays cause more attempts, and those cause more delay. AWS's own live monitoring is hit too |
| 9:28 | internal DNS is moved away from the crowded paths. It helps, the congestion stays |
| 13:34 | much better |
| 14:22 | all devices have recovered |
| 14:40 | machines can be started again |
| 16:37 | API Gateway has largely recovered. Its servers had to be replaced, and that had to wait for EC2 |

**The cause.** The step itself was routine. The clients had a rule to wait longer after each failure, but a hidden fault kept them from backing off enough. That code had been in use for years, and this step showed it for the first time.

**What was changed.** AWS switched the automated step off at once, and added network settings that protect the devices. A fix for the clients was announced for the following two weeks, and a new status page and a support system that runs in several regions for the year after.

**What it teaches.** Lambda itself ran normally, and its usual front door, API Gateway, didn't. S3 and DynamoDB worked, but not through VPC endpoints. Nobody could have guessed that from the names. In the language of the house: the lamps on loan kept shining. The corridor behind the counters was blocked, so nobody could fetch new ones, and the clerks couldn't see why.

Sources: [[29]](#r29)

<a id="rc-21"></a>
## `RC-21` AWS Virginia, October 20, 2025
<!-- Real Cases |  | Why one empty entry in a register stopped so many other counters -->
**What people saw.** Late on October 19, at 23:48 Pacific time, everything that wanted to open a new connection to DynamoDB in us-east-1 failed. Soon starting machines, functions, logins and phone centers failed too.

**What happened inside.** DynamoDB's address, `dynamodb.us-east-1.amazonaws.com`, is kept up to date by two kinds of programs: one makes plans, several others put them into the register of names. One of these was unusually slow. It overwrote a newer plan with its old one, just as another was cleaning up old plans. The old plan was deleted, and **the entry was empty**. The database ran, and nobody could find it.

| Pacific time | Event |
|---|---|
| 23:48 | the entry is empty |
| 2:25 | the entry is back, connections return until 2:40 |
| 2:25 to 5:28 | new machines still can't be started. The program that keeps a lease with each host has lost too many at once and can't catch up |
| from 5:28 | launches begin to succeed, but many are held back on purpose, and new machines get their network late: the program that hands out network settings has a backlog. The report gives two times: in its details launches begin to succeed at 5:28, in its summary only from 10:37 |
| 5:30 to 14:09 | some network load balancers have errors, because checks of new machines fail |
| 13:50 | starting machines works normally |

**The cause** was a race between two of these programs that had always been possible. The automation couldn't repair the empty entry by itself, people had to.

**What was changed.** AWS switched the automation off worldwide. A repair of the race, a limit on how much a load balancer may drop at once, and further tests for EC2 were announced in the report.

**What it teaches.** The entry was missing for 2 hours and 37 minutes, and the day was lost for 14 and a half hours. The rest was the counters behind it, one after another. It's the filing room of [Service Dependencies](#sa-18): locked for two and a half hours of the night, and the lamp counter needed until the early afternoon to sort its lists. The first part is told in full at [AWS DynamoDB Outage (2025)](../../../reliability-performance/outage-case-studies/aws-dynamodb-outage/README.md), the part of the machines at [Virtual Machines](../../compute/virtual-machines/README.md).

Sources: [[30]](#r30)

<a id="rc-22"></a>
## `RC-22` An Empty Bucket, April 2024
<!-- Real Cases |  | How a bucket with nothing to lend cost 1,300 dollars in two days -->
**What people saw.** On April 29, 2024, the engineer Maciej Pocwierz described what had happened to them a few weeks before. They had created one private bucket in Ireland for a test and put some files into it. Two days later the bill said more than $1,300, with nearly 100 million `PUT` requests in one day.

**What happened inside.** A popular open tool saves backups to S3, and its default settings held an example name for the bucket. Pocwierz had chosen the same name by chance. Every installation that nobody had configured tried to save its backups there. S3 refused them all, and **counted each refusal as a request**.

![Four backup tools of strangers send their files to one empty bucket, because its name is the example in the tool's settings. Every request is refused, and the bucket's owner pays](./figures/bucket.svg)
*Figure 15: It wasn't an attack. Bucket names are unique among all customers, so an example in somebody's manual can be your address.*

100 million requests at $0.005 per 1,000 are $500 for that one day. Over half of the bill came from us-east-1, where Pocwierz had no bucket: requests without a region went there first and were passed on, and the owner paid for that as well.

**The cause.** Refused requests cost the owner of the bucket the same as others. AWS's support confirmed that this was intended.

**What was changed.** AWS canceled this bill as an exception. On May 13, 2024 it announced that owners no longer pay for requests that are refused with 403, if these come from outside their own account or organization [[33]](#r33). The makers of the tool changed their default.

**What it teaches.** Give buckets a name with a random end. And know the limit of the new rule: a mistake of your own program, inside your account, still counts [[34]](#r34). In the house: strangers held slips with the number of your card by mistake. The clerk sent them all away, and wrote each visit on your bill.

Sources: [[32]](#r32)[[33]](#r33)[[34]](#r34)

# Build your own
A ring, a counter and a clock in four steps. Python 3.9 or later, no account, nothing leaves your computer.

<a id="by-23"></a>
## `BY-23` A Signed Counter in Four Steps
<!-- Build Your Own | Four steps | What a service must check before it hands anything over -->
Make a folder, save each program in it under the name that stands in its first command, and open a terminal there. Each later step reads the files before it.

**Step 1: press the seal.** The program signs the simplest request of AWS's public test suite, and stops if the result isn't theirs to the last digit [[22]](#r22).

```python
"""Step 1: press the seal. Signature Version 4 with the standard library.
Run: python3 step1.py        python3 step1.py launch"""
import hashlib, hmac, sys
from urllib.parse import quote

def sha(data): return hashlib.sha256(data).hexdigest()
def mac(key, text): return hmac.new(key, text.encode(), hashlib.sha256).digest()

def canonical(method, path, headers, body):
    names = sorted(headers)
    lines = [f"{n}:{headers[n].strip()}" for n in names]
    return "\n".join([method, quote(path), "", *lines, "", ";".join(names), sha(body)])

def signing_key(secret, day, region, service):
    key = ("AWS4" + secret).encode()
    for word in (day, region, service, "aws4_request"):
        key = mac(key, word)
    return key

def sign(secret, method, path, headers, body, region, service):
    stamp = headers["x-amz-date"]
    scope = f"{stamp[:8]}/{region}/{service}/aws4_request"
    text = "\n".join(["AWS4-HMAC-SHA256", stamp, scope, sha(canonical(method, path, headers, body).encode())])
    return scope, text, mac(signing_key(secret, stamp[:8], region, service), text).hex()

SECRET = "wJalrXUtnFEMI/K7MDENG+bPxRfiCYEXAMPLEKEY"      # AWS publishes this one for tests
TEST = {"host": "example.amazonaws.com", "x-amz-date": "20150830T123600Z"}
EXPECTED = "5fa00fa31553b73ebf1942676e86291e8372ff2a2260956d9b8aae1d763fbf31"

LAUNCH = (b"Action=RunInstances&Version=2016-11-15&InstanceType=m6i.xlarge&ImageId=ami-0a1b2c3d4e5f60718"
          b"&MinCount=6&MaxCount=6&ClientToken=premiere-lamps-1")
HEADERS = {"content-type": "application/x-www-form-urlencoded; charset=utf-8",
           "host": "ec2.us-east-1.amazonaws.com", "x-amz-date": "20261215T170000Z"}

if __name__ == "__main__" and sys.argv[1:] == ["launch"]:
    scope, text, seal = sign(SECRET, "POST", "/", HEADERS, LAUNCH, "us-east-1", "ec2")
    print("POST / HTTP/1.1")
    for name, value in HEADERS.items(): print(f"{name}: {value}")
    print(f"authorization: AWS4-HMAC-SHA256\n    Credential=AKIDEXAMPLE/{scope},"
          f"\n    SignedHeaders={';'.join(sorted(HEADERS))},\n    Signature={seal}")
    print(f"content-length: {len(LAUNCH)}\n\n" + LAUNCH.decode().replace("&", "\n&"))
elif __name__ == "__main__":
    scope, text, seal = sign(SECRET, "GET", "/", TEST, b"", "us-east-1", "service")
    print("1 canonical request\n" + canonical("GET", "/", TEST, b""))
    print("\n2 string to sign\n" + text)
    print("\n3 signing key\n" + signing_key(SECRET, "20150830", "us-east-1", "service").hex())
    print("\n4 signature\n" + seal)
    assert seal == EXPECTED
    print("the same as in AWS's test suite")
```

```text
$ python3 step1.py
1 canonical request
GET
/

host:example.amazonaws.com
x-amz-date:20150830T123600Z

host;x-amz-date
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

2 string to sign
AWS4-HMAC-SHA256
20150830T123600Z
20150830/us-east-1/service/aws4_request
bb579772317eb040ac9ed261061d46c1f17a8133879d6129b6e1c25292927e63

3 signing key
938127b5336810ddb6a5d6af445fcac9e371f9ed418ed386b022aed82901be75

4 signature
5fa00fa31553b73ebf1942676e86291e8372ff2a2260956d9b8aae1d763fbf31
the same as in AWS's test suite
```

Compare the first block with the function `canonical`: method, path, an empty line for the missing query (the settings after a `?` in the address, which this small signer doesn't handle), the headers in alphabetical order, their names, and the fingerprint of the body. The body is empty here, and `e3b0c442...` is the fingerprint of nothing. You'll see it often.

**Step 2: a counter that checks.** This one is a real web server on your own computer: a program that waits for requests. `127.0.0.1` is the address of the computer itself, and the port is a door number that the system picks. It knows the key's secret, makes its own seal from what arrived, and compares. The clock on its wall stands still, so that you get the same output.

```python
"""Step 2: a counter that checks the seal. A real HTTP server on a free port.
Run: python3 step2.py"""
import hmac, re, threading, urllib.error, urllib.request
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from step1 import sign, SECRET

NOW = datetime(2026, 12, 15, 17, 0, 0)                  # the clock on the wall of the counter
HERE = ("us-east-1", "ec2")
KEYS = {"AKIDEXAMPLE": (SECRET, "stage-manager")}       # key ID -> its secret and its badge
stamp = lambda t: t.strftime("%Y%m%dT%H%M%SZ")

def check(method, path, headers, body):
    """Returns (status, message, badge)."""
    found = re.match(r"AWS4-HMAC-SHA256 Credential=(\w+)/(\d+)/([\w-]+)/([\w-]+)/aws4_request, "
                     r"SignedHeaders=([\w;-]+), Signature=(\w+)", headers.get("authorization", ""))
    if not found: return 403, "MissingAuthenticationToken", None
    key_id, day, region, service, names, seal = found.groups()
    if key_id not in KEYS: return 403, "InvalidClientTokenId", None
    if not {"host", "x-amz-date"} <= set(names.split(";")): return 403, "host and date must be signed", None
    if (region, service) != HERE: return 403, f"Credential should be scoped to a valid Region, not {region}", None
    age = NOW - datetime.strptime(headers["x-amz-date"], "%Y%m%dT%H%M%SZ")
    if abs(age) > timedelta(minutes=5): return 403, f"Signature expired: {age} old", None
    secret, badge = KEYS[key_id]
    signed = {n: headers[n] for n in names.split(";")}
    mine = sign(secret, method, path, signed, body, region, service)[2]
    if not hmac.compare_digest(mine, seal): return 403, "SignatureDoesNotMatch", None
    return 200, "the seal fits", badge

def serve(answer):
    class Counter(BaseHTTPRequestHandler):
        def do_POST(self):
            body = self.rfile.read(int(self.headers.get("content-length", 0)))
            status, message, badge = check("POST", self.path, {k.lower(): v for k, v in self.headers.items()}, body)
            if status == 200: status, message = answer(badge, body.decode())
            data = message.encode()
            self.send_response(status); self.send_header("content-length", str(len(data)))
            self.end_headers(); self.wfile.write(data)
        def log_message(self, *args): pass
    server = ThreadingHTTPServer(("127.0.0.1", 0), Counter)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server

def send(port, body, secret=SECRET, region="us-east-1", when=NOW, change=None):
    headers = {"host": f"127.0.0.1:{port}", "x-amz-date": stamp(when)}
    scope, _, seal = sign(secret, "POST", "/", headers, body.encode(), region, "ec2")
    headers["authorization"] = (f"AWS4-HMAC-SHA256 Credential=AKIDEXAMPLE/{scope}, "
                                f"SignedHeaders=host;x-amz-date, Signature={seal}")
    request = urllib.request.Request(f"http://127.0.0.1:{port}/", (change or body).encode(), headers)
    try:
        with urllib.request.urlopen(request) as r: return r.status, r.read().decode()
    except urllib.error.HTTPError as e: return e.code, e.read().decode()

if __name__ == "__main__":
    port = serve(lambda badge, body: (200, f"the seal fits, badge {badge}")).server_port
    slip = "Action=RunInstances&Count=6"
    print("as it should be   ", *send(port, slip))
    print("6 became 60       ", *send(port, slip, change=slip + "0"))
    print("another ring      ", *send(port, slip, secret="guessed"))
    print("ten minutes old   ", *send(port, slip, when=NOW - timedelta(minutes=10)))
    print("for another house ", *send(port, slip, region="eu-west-1"))
```

```text
$ python3 step2.py
as it should be    200 the seal fits, badge stage-manager
6 became 60        403 SignatureDoesNotMatch
another ring       403 SignatureDoesNotMatch
ten minutes old    403 Signature expired: 0:10:00 old
for another house  403 Credential should be scoped to a valid Region, not eu-west-1
```

Five slips, one accepted. Read the second one twice: the headers and the seal were untouched, and one added zero in the body was enough. `compare_digest` takes the same time wherever the first difference is, so nobody can guess a seal letter by letter from how long the answer takes.

**Step 3: what comes after the seal.** The badge, the slip number, the sign, and the clock.

```python
"""Step 3: behind the seal. Badge, slip number, sign on the wall, and the clock of the bill.
Run: python3 step3.py"""
import itertools, threading
from urllib.parse import parse_qs
from step2 import serve, send

RIGHTS = {"stage-manager": {"RunInstances", "TerminateInstances"}}
QUOTA, VCPU, PRICE = 40, 4, 0.192                       # vCPUs per account, per machine, dollars per hour
running, tokens, lock, number = {}, {}, threading.Lock(), itertools.count(1)   # machine -> hour it started, slip number -> (slip, answer)
clock, bill = [18.0], [0.0]                             # the hour of day, and what is owed so far

def answer(badge, body):
    form = {k: v[0] for k, v in parse_qs(body).items()}
    action = form["Action"]
    if action not in RIGHTS[badge]: return 403, f"UnauthorizedOperation: {badge} may not {action}"
    with lock:                                          # check and entry are one step
        if action == "TerminateInstances":
            for name in form["Ids"].split(","):
                if name in running: bill[0] += (clock[0] - running.pop(name)) * PRICE
            return 200, f"{len(running)} left"
        token = form.get("ClientToken")
        if token in tokens:
            old, reply = tokens[token]
            return (200, reply) if old == body else (400, "IdempotentParameterMismatch")
        n = int(form["Count"])
        if (len(running) + n) * VCPU > QUOTA:
            return 400, f"VcpuLimitExceeded: {len(running) * VCPU} in use, {n * VCPU} asked, {QUOTA} allowed"
        names = [f"i-{next(number)}" for _ in range(n)]
        for name in names: running[name] = clock[0]
        reply = ",".join(names)
        if token: tokens[token] = (body, reply)
        return 200, reply

if __name__ == "__main__":
    port = serve(answer).server_port
    order = "Action=RunInstances&Count=6&ClientToken=premiere-lamps-1"
    print("six machines      ", *send(port, order))
    print("the same slip     ", *send(port, order), "-> running:", len(running))
    print("same number, 7    ", *send(port, order.replace("=6", "=7")))
    print("five more         ", *send(port, "Action=RunInstances&Count=5"))
    print("empty the bucket  ", *send(port, "Action=DeleteBucket"))
    clock[0] = 23.0
    print("23:00, four back  ", *send(port, "Action=TerminateInstances&Ids=i-1,i-2,i-3,i-4"))
    clock[0] = 23.0 + 48
    print("two days later    ", *send(port, "Action=TerminateInstances&Ids=i-5,i-6"))
    evening, forgotten = 6 * 5 * PRICE, 2 * 48 * PRICE
    assert abs(bill[0] - evening - forgotten) < 1e-9
    print(f"bill ${bill[0]:.2f} = evening ${evening:.2f} + forgotten ${forgotten:.2f}")
```

```text
$ python3 step3.py
six machines       200 i-1,i-2,i-3,i-4,i-5,i-6
the same slip      200 i-1,i-2,i-3,i-4,i-5,i-6 -> running: 6
same number, 7     400 IdempotentParameterMismatch
five more          400 VcpuLimitExceeded: 24 in use, 20 asked, 40 allowed
empty the bucket   403 UnauthorizedOperation: stage-manager may not DeleteBucket
23:00, four back   200 2 left
two days later     200 0 left
bill $24.19 = evening $5.76 + forgotten $18.43
```

Lines two and three are the slip number at work, line four is the sign. In the last two lines two machines are forgotten for two days: four of the six cost their evening, two cost 53 hours each. The two forgotten days are three quarters of the bill. The `lock` matters. The server works on several slips at once, and a lock lets only one of them into the marked lines at a time. Without it, two slips at the same moment could both find room under the quota.

**Step 4, break it: a space in the wrong place.** Tomek stores a file with a space in its name. In a web address a space travels as `%20`. The question is which bytes the seal covers, and there are two answers. S3 seals the path as it travels. The other services encode it once more, so that `%` becomes `%25`. AWS's own Python library does exactly that, with an exception for S3 [[38]](#r38).

```python
"""Step 4, break it: a space in the wrong place. The file is "premiere plan.pdf", the wire carries "%20".
Run: python3 step4.py"""
from urllib.parse import quote, quote_plus
from step1 import mac, sha, signing_key, SECRET, TEST

def seal(written_path):
    lines = ["GET", written_path, "", *(f"{n}:{v}" for n, v in TEST.items()), "", "host;x-amz-date", sha(b"")]
    text = "\n".join(["AWS4-HMAC-SHA256", TEST["x-amz-date"], "20150830/us-east-1/service/aws4_request",
                      sha("\n".join(lines).encode())])
    return mac(signing_key(SECRET, "20150830", "us-east-1", "service"), text).hex()

# AWS's own test: the path "/example space/", encoded once
assert seal(quote("/example space/")) == "652487583200325589f1fba4c7e578f72c47cb61beeca81406b39ddec1366741"

wire = quote("/premiere plan.pdf")                      # what the server receives
s3, others = seal(wire), seal(quote(wire))              # S3 seals it as it came, the others encode it once more
word = lambda ok: "fits" if ok else "refused"
print(f"on the wire: {wire}\n\n{'what the program sealed':28}{'S3':10}other services")
for path in ("/premiere plan.pdf", quote_plus("/premiere plan.pdf", "/"), wire, quote(wire)):
    print(f"{path:28}{word(seal(path) == s3):10}{word(seal(path) == others)}")
```

```text
$ python3 step4.py
on the wire: /premiere%20plan.pdf

what the program sealed     S3        other services
/premiere plan.pdf          refused   refused
/premiere+plan.pdf          refused   refused
/premiere%20plan.pdf        fits      refused
/premiere%2520plan.pdf      refused   fits
```

Each kind of service accepts one spelling of four, and the message for the others is the same as for a wrong key. A signer that was written for S3 works for years, and fails at the first path with a space at another service. When you see `SignatureDoesNotMatch`, print your canonical request and compare it line by line with what the service expects. The other programs of this page print the tables: `sizes.py`, `throttle.py` and `journey.py`.

Sources: [[21]](#r21)[[22]](#r22)

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four tasks from a sum to a sweeper -->
**1. Another forgotten weekend.** The six machines of the premiere run on from Friday 23:00 to Monday 9:00. What do these hours cost?

<details><summary>Answer</summary>

Friday 23:00 to Monday 9:00 is 1 + 24 + 24 + 9 = 58 hours. 6 machines x 58 h x $0.192 = $66.82. The evening itself, five hours, cost $5.76.

</details>

**2. The copied slip.** Somebody copies a complete slip with its seal and hands it in again a second later. Use steps 2 and 3 to find out what happens, with and without a slip number.

<details><summary>Answer</summary>

```python
"""Exercise 2: somebody copies a whole slip, seal and all, and hands it in again.
Run: python3 replay.py"""
from step2 import serve, send
from step3 import answer, running

port = serve(answer).server_port
bare = "Action=RunInstances&Count=2"
numbered = bare + "&ClientToken=slip-1"
send(port, bare); send(port, bare)
print("without a slip number, sent twice:", len(running), "machines")
running.clear()
send(port, numbered); send(port, numbered)
print("with a slip number, sent twice:   ", len(running), "machines")
```

```text
$ python3 replay.py
without a slip number, sent twice: 4 machines
with a slip number, sent twice:    2 machines
```

The seal fits both times, because nothing was changed and the slip is fresh. Only the number tells the counter that it has seen it. The two sent slips are made in the same frozen second here, so they're the same to the last byte.

</details>

**3. Thirty dashboards.** 30 programs ask for the list of machines once a second. How long until the first refusal, and what share is refused later? The dish holds 50 and gets 10 per second. What changes if they filter by a tag, where the dish holds 100 and gets 20? And in pages, with 100 and 100?

<details><summary>Answer</summary>

30 leave per second and 10 come in, so the dish loses 20 per second and is empty after 50 / 20 = 2.5 s. From then on 10 of 30 are answered, and 20 of 30 = 67 % are refused. With a tag filter it's 100 / 10 = 10 s and 33 %. In pages 100 come in and only 30 go out, so nothing is ever refused.

```text
$ python3 throttle.py poll
30 programs, each asks once a second    first refusal    refused in the first minute
all machines, no filter                      2.5 s       1151 of 1800 (64%)
filtered by a tag                           10.0 s        501 of 1800 (28%)
in pages, or by ID                           never          0 of 1800 (0%)
```

In the first minute the first two rows are a little below 67 and 33 %, because the full dish helps at the start.

</details>

**4. An end for every machine.** Write a sweeper that looks once an hour and ends each machine whose end has passed. The six machines start at 18:00, the last guest leaves at 23:00, and without the sweeper somebody finds them 48 hours later. What does each hour of caution in the chosen end cost?

<details><summary>Answer</summary>

```python
"""Exercise 4: every machine gets an end when it's launched, and a sweeper looks once an hour.
Run: python3 sweeper.py"""
PRICE = 0.192

def owed(end, looks_at, back_at):
    """Hours billed for one machine started at 18:00 and forgotten until back_at."""
    if end is None: return back_at - 18
    first_look = next(h for h in looks_at if h >= end)
    return min(first_look, back_at) - 18

hourly = [h + 0.5 for h in range(18, 100)]                # the sweeper looks at half past
for name, end in [("no end", None), ("end at 23:00", 23), ("end at midnight", 24)]:
    hours = owed(end, hourly, 71)
    print(f"{name:16} {hours:5.1f} h each, six machines ${6 * hours * PRICE:6.2f}")
assert owed(23, hourly, 71) == 5.5
```

```text
$ python3 sweeper.py
no end            53.0 h each, six machines $ 61.06
end at 23:00       5.5 h each, six machines $  6.34
end at midnight    6.5 h each, six machines $  7.49
```

An hour of caution costs 6 x $0.192 = $1.15, forgetting costs $55.30 more than the evening. The sweeper looks at half past, so an end at 23:00 is noticed at 23:30. It has a weakness: if the premiere lasts longer, it switches the machines off in the middle of the last act. So the end must be easy to move.

</details>

# Reference
Wrong sentences, formulas, words and sources, for looking up.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right -->
| People say | What's true |
|---|---|
| "The console can do more than the API" | It sends the same kind of signed requests to the same services |
| "I closed the tab, so it's off" | Only stopping or terminating the machine stops its clock, and the disk goes on |
| "A budget stops the spending" | By itself it sends a mail, hours later. Only an action that you attach stops a machine |
| "We're in Frankfurt, Virginia doesn't concern us" | Running things don't. Changing roles, CloudFront or a bucket's policy does |
| "Signed means safe to repeat" | The same slip fits twice. The slip number makes it safe |
| "The quota is raised, so we'll get the machines" | You may ask for them. Whether they're there is a question of the hour |
| "A small site costs almost nothing" | Things that stand ready cost the same without visitors: $183 a month in the example |
| "Managed means the same as elsewhere" | For PostgreSQL nearly. DynamoDB has relatives at Google and Azure, with other requests |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | Five sums and nine words -->
| Question | Formula | Here |
|---|---|---|
| What does a forgotten thing cost? | pieces x hours x price | 6 x 48 x $0.192 = $55.30 |
| When is the last of n calls accepted? | (n - size of the dish) / refill | (600 - 5) / 2 = 297.5 s |
| When does polling run dry? | size / (calls - refill), per second | 50 / (30 - 10) = 2.5 s |
| Which share is refused then? | 1 - refill / calls | 1 - 10 / 30 = 67 % |
| vCPU needed for a launch | machines x vCPU | 6 x 4 = 24 |

| Word | Meaning |
|---|---|
| ARN | the full name of a thing at AWS, with six fields |
| Canonical request | the request in the one form that both sides sign |
| Client token | a number chosen by the caller, so that a repeated request has one effect |
| Control plane, data plane | the part that changes things, the part that does the daily work |
| Endpoint | the internet address of a service in a region |
| HMAC | a fingerprint of a text that only somebody with the key can make |
| Partition | a separate AWS with its own accounts: `aws`, `aws-cn`, `aws-us-gov` |
| SigV4 | Signature Version 4, the way requests are signed |
| STS | the service that hands out temporary keys |
| Usage type | the word on the bill for what was counted |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS, EC2 on-demand price file for US East (N. Virginia), Linux, published December 22, 2026 [link](https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia)/Linux/index.json) | `read` |
| <a id="r2"></a>2 | AWS, "Amazon EC2 instance type quotas", opened December 23, 2026 [link](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-quotas.html) | `read` |
| <a id="r3"></a>3 | AWS, IAM User Guide, "Amazon Resource Names (ARNs)" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference-arns.html) | `read` |
| <a id="r4"></a>4 | AWS General Reference, "AWS service endpoints" [link](https://docs.aws.amazon.com/general/latest/gr/rande.html) | `read` |
| <a id="r5"></a>5 | AWS, "Global Infrastructure", opened December 23, 2026 [link](https://aws.amazon.com/about-aws/global-infrastructure/) | `read` |
| <a id="r6"></a>6 | Google Cloud, "Compare AWS and Azure services to Google Cloud" [link](https://docs.cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison) | `read` |
| <a id="r7"></a>7 | Microsoft, "Azure for AWS Professionals" [link](https://learn.microsoft.com/en-us/azure/architecture/aws-professional/) | `read` |
| <a id="r8"></a>8 | AWS, index of "What's New", sorted by date, with the number of entries per year, asked on December 23, 2026 [link](https://aws.amazon.com/api/dirs/items/search?item.directoryId=whats-new-v2&sort_by=item.additionalFields.postDateTime&sort_order=asc&size=100&item.locale=en_US) | `read` |
| <a id="r9"></a>9 | AWS, "Announcing Amazon S3 - Simple Storage Service", March 13, 2006 [link](https://aws.amazon.com/about-aws/whats-new/2006/03/13/announcing-amazon-s3---simple-storage-service/) | `read` |
| <a id="r10"></a>10 | AWS, "Amazon EKS Pricing", opened December 23, 2026 [link](https://aws.amazon.com/eks/pricing/) | `read` |
| <a id="r11"></a>11 | AWS, "What is AWS App Runner?" [link](https://docs.aws.amazon.com/apprunner/latest/dg/what-is-apprunner.html) | `read` |
| <a id="r12"></a>12 | AWS, "Amazon SQS message quotas" [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) | `read` |
| <a id="r13"></a>13 | AWS, "Amazon SNS message delivery retries" [link](https://docs.aws.amazon.com/sns/latest/dg/sns-message-delivery-retries.html) | `read` |
| <a id="r14"></a>14 | AWS, "How EventBridge retries delivering events" [link](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-retry-policy.html) | `read` |
| <a id="r15"></a>15 | AWS, "Quotas and limits", Kinesis Data Streams [link](https://docs.aws.amazon.com/streams/latest/dev/service-sizes-and-limits.html) | `read` |
| <a id="r16"></a>16 | AWS, public price lists of us-east-1: databases [link](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonRDS/current/us-east-1/index.csv), load balancers [link](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSELB/current/us-east-1/index.csv), addresses [link](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonVPC/current/us-east-1/index.csv), storage [link](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/us-east-1/index.csv), traffic to the internet [link](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/us-east-1/index.csv) | `read` |
| <a id="r17"></a>17 | AWS, "Request throttling for the Amazon EC2 API" [link](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-throttling.html) | `read` |
| <a id="r18"></a>18 | AWS, "Managing your costs with AWS Budgets" [link](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) | `read` |
| <a id="r19"></a>19 | AWS, "What is Service Quotas?" [link](https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html) | `read` |
| <a id="r20"></a>20 | AWS, "AWS Signature Version 4 for API requests" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html) | `read` |
| <a id="r21"></a>21 | AWS, "Create a signed AWS API request" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv-create-signed-request.html) | `read` |
| <a id="r22"></a>22 | AWS, aws-c-auth, test suite for Signature Version 4, "get-vanilla" (keys, request, signature), "get-vanilla-query-order-key-case" and "get-space-unnormalized", commit 24bae874 [link](https://raw.githubusercontent.com/awslabs/aws-c-auth/24bae874ee6964b56f1ccc9aac6cae220f699907/tests/aws-signing-test-suite/v4/get-vanilla/context.json) | `read` |
| <a id="r23"></a>23 | AWS, "Error codes for the Amazon EC2 API" [link](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/errors-overview.html) | `read` |
| <a id="r24"></a>24 | AWS, "Troubleshoot Signature Version 4 signing for AWS API requests" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv-troubleshooting.html) | `read` |
| <a id="r25"></a>25 | AWS, "Ensuring idempotency in Amazon EC2 API requests" [link](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html) | `read` |
| <a id="r26"></a>26 | AWS, EC2 API Reference, "RunInstances" [link](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html) | `read` |
| <a id="r27"></a>27 | AWS, "AWS Fault Isolation Boundaries: Global services" [link](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/global-services.html) | `read` |
| <a id="r28"></a>28 | AWS, "AWS Fault Isolation Boundaries: Control planes and data planes" [link](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/control-planes-and-data-planes.html) | `read` |
| <a id="r29"></a>29 | AWS, "Summary of the AWS Service Event in the Northern Virginia (US-EAST-1) Region", December 2021 [link](https://aws.amazon.com/message/12721/) | `read` |
| <a id="r30"></a>30 | AWS, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region", October 2025 [link](https://aws.amazon.com/message/101925/) | `read` |
| <a id="r31"></a>31 | AWS, "Post-Event Summaries" [link](https://aws.amazon.com/premiumsupport/technology/pes/) | `read` |
| <a id="r32"></a>32 | Pocwierz, "How an empty S3 bucket can make your AWS bill explode", April 29, 2024 [link](https://medium.com/@maciej.pocwierz/how-an-empty-s3-bucket-can-make-your-aws-bill-explode-934a383cb8b1) | `read` |
| <a id="r33"></a>33 | AWS, "Amazon S3 will no longer charge for several HTTP error codes", May 13, 2024 [link](https://aws.amazon.com/about-aws/whats-new/2024/05/amazon-s3-no-charge-http-error-codes/) | `read` |
| <a id="r34"></a>34 | AWS, "Billing for Amazon S3 error responses" [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ErrorCodeBilling.html) | `read` |
| <a id="r35"></a>35 | AWS, Data Exports, "Line item columns" of the Cost and Usage Report 2.0 [link](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-cur2-line-item.html) | `read` |
| <a id="r36"></a>36 | AWS, "Amazon EC2 instance state changes" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html) | `read` |
| <a id="r37"></a>37 | AWS, "Overview of Amazon Web Services", with the number of more than 200 services [link](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/introduction.html) | `read` |
| <a id="r38"></a>38 | AWS, botocore, "auth.py", classes SigV4Auth and S3SigV4Auth, commit a0995f49 [link](https://raw.githubusercontent.com/boto/botocore/a0995f49faf705badf04554cf0f9b4668ab33140/botocore/auth.py) | `read` |
| <a id="r39"></a>39 | AWS General Reference, "AWS service quotas" [link](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html) | `read` |
| <a id="r40"></a>40 | Microsoft, "Compare AWS and Azure Database Services", opened December 23, 2026 [link](https://learn.microsoft.com/en-us/azure/architecture/aws-professional/databases) | `read` |
| <a id="r41"></a>41 | Cloudflare, R2 documentation, "S3 API compatibility", opened December 23, 2026 [link](https://developers.cloudflare.com/r2/api/s3/api/) | `read` |
| <a id="r42"></a>42 | Google Cloud, "Interoperability with other storage providers" [link](https://docs.cloud.google.com/storage/docs/interoperability) | `read` |
| <a id="r43"></a>43 | AWS, "Configuring AWS Budgets actions" [link](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-controls.html) | `read` |
