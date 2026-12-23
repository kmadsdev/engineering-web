<!-- NW-13.26 | deep | L -->
# Cloud IAM Roles & Policies
`NW-13.26` [Cloud](../../README.md) › Cloud Services › Accounts & Access · about 81 minutes

Every time a program touches something in a cloud, a guard that knows nobody decides from paper whether it may. This page follows that guard: from a nurse at a medicine room, over the sentences that you write yourself, down to the signature of one request, the eight checks behind it, and three thefts that got past them. After it you can read a policy, take a refused request to the sentence that refused it, say what a stolen key can still do and for how long, and you have built the guard yourself.

**Needs**: nothing for Level 1 and 2. **Leads to**: [Workload Identity Federation](../workload-identity-federation/README.md), [Landing Zones & Account Structure](../landing-zones-account-structure/README.md), [Authorization Services (Cedar, OpenFGA)](../../../security/authorization/authorization-services/README.md), [Server-Side Request Forgery (SSRF)](../../../security/web-vulnerabilities/server-side-request-forgery/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The Guard Who Knows Nobody</a></td><td>Why a good guard decides from paper and not from faces</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Stolen Badge</a></td><td>What a copied badge can do, and why the honest nurses suffer from the cure</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Box 7</a></td><td>How an honest courier brings your box to the wrong person</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Medicine Room to a Cloud</a></td><td>Which part of a cloud is the guard, the badge, the list and the courier</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- Policies -->
    <tr><td rowspan="10" align="left" valign="middle">
    <h3>Policies</h3>
    <h8>The sheets of paper</h8></td>
    <td nowrap><code>PO-05</code></td><td><a href="#po-05">Policy Statement</a></td><td>What one sentence of a policy says, field by field</td></tr>
    <tr><td nowrap><code>PO-06</code></td><td><a href="#po-06">Kinds of Policies</a></td><td>Which kinds can give a right, and which can only take one away</td></tr>
    <tr><td nowrap><code>PO-07</code></td><td><a href="#po-07">Roles & Sessions</a></td><td>Who borrows a role, how it's opened, and why nobody logs in as one</td></tr>
    <tr><td nowrap><code>PO-08</code></td><td><a href="#po-08">Cross-Account Access</a></td><td>Why a read across accounts needs two yeses, and four for an encrypted file</td></tr>
    <tr><td nowrap><code>PO-09</code></td><td><a href="#po-09">Creating a Role</a></td><td>The four commands that make a role, and the two that test it</td></tr>
    <tr><td nowrap><code>PO-10</code></td><td><a href="#po-10">Access Denied Messages</a></td><td>How the text of a refusal leads you to the policy that refused</td></tr>
    <tr><td nowrap><code>PO-11</code></td><td><a href="#po-11">Permissions Boundaries, SCPs & RCPs</a></td><td>How to let teams create roles without letting them create power</td></tr>
    <tr><td nowrap><code>PO-12</code></td><td><a href="#po-12">Tag-Based Access Control</a></td><td>One policy for 14 teams, and what must be true about the tags</td></tr>
    <tr><td nowrap><code>PO-13</code></td><td><a href="#po-13">Cost & Quotas</a></td><td>What IAM costs, which limit a growing company meets first, and what 6,144 characters hold</td></tr>
    <tr><td nowrap><code>PO-14</code></td><td><a href="#po-14">Google Cloud & Azure</a></td><td>What changes when rights hang on a tree of resources instead of the role</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 39 minutes</td></tr>
    <!-- Policy Evaluation -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Policy Evaluation</h3>
    <h8>One yes, many places to say no</h8></td>
    <td nowrap><code>PE-15</code></td><td><a href="#pe-15">One Read, Check by Check</a></td><td>What happens between a signed request and the file, in eight checks</td></tr>
    <tr><td nowrap><code>PE-16</code></td><td><a href="#pe-16">Request Context</a></td><td>What the service writes down before anyone evaluates it</td></tr>
    <tr><td nowrap><code>PE-17</code></td><td><a href="#pe-17">Signed Request (SigV4)</a></td><td>How AWS knows who's calling, although the key is never sent</td></tr>
    <tr><td nowrap><code>PE-18</code></td><td><a href="#pe-18">Policy Evaluation Order</a></td><td>Which policy decides, from explicit deny to implicit deny</td></tr>
    <tr><td nowrap><code>PE-19</code></td><td><a href="#pe-19">Principal Forms</a></td><td>Whom a policy on a thing names decides how much its yes is worth</td></tr>
    <tr><td nowrap><code>PE-20</code></td><td><a href="#pe-20">Condition Keys</a></td><td>How a missing fact turns a deny on, or turns it into nothing</td></tr>
    <tr><td nowrap><code>PE-21</code></td><td><a href="#pe-21">Policy Propagation</a></td><td>Why a change needs seconds, and why AWS gives no number for it</td></tr>
    <!-- Temporary Credentials -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Temporary Credentials</h3>
    <h8>Keys with an end</h8></td>
    <td nowrap><code>TC-22</code></td><td><a href="#tc-22">AssumeRole Response</a></td><td>The three strings of a borrowed role, and what an old nursing badge lacks</td></tr>
    <tr><td nowrap><code>TC-23</code></td><td><a href="#tc-23">Instance Metadata Credentials (IMDSv2)</a></td><td>How a machine gets its role, and why version 2 asks for a PUT</td></tr>
    <tr><td nowrap><code>TC-24</code></td><td><a href="#tc-24">Confused Deputy & External IDs</a></td><td>How a vendor's other customer reaches your account, and what stops it</td></tr>
    <tr><td nowrap><code>TC-25</code></td><td><a href="#tc-25">PassRole & Privilege Escalation</a></td><td>How harmless permissions add up to an administrator</td></tr>
    <tr><td nowrap><code>TC-26</code></td><td><a href="#tc-26">Session Revocation</a></td><td>What a stolen session can still do, how to end it, and what each way costs</td></tr>
    <tr><td nowrap><code>TC-27</code></td><td><a href="#tc-27">CloudTrail Records</a></td><td>Which line in the log shows the theft of 09:20, and which reads never appear</td></tr>
    <tr><td nowrap><code>TC-28</code></td><td><a href="#tc-28">Session Length & IAM Outages</a></td><td>How long a badge should live if the desk can fail and a thief can come</td></tr>
    <!-- Access Reviews -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Access Reviews</h3>
    <h8>From what may to what does</h8></td>
    <td nowrap><code>AR-29</code></td><td><a href="#ar-29">Unused Permissions</a></td><td>How much of what's granted is ever used, and why nobody complains</td></tr>
    <tr><td nowrap><code>AR-30</code></td><td><a href="#ar-30">Least-Privilege Policy Generation</a></td><td>Shrinking a role without breaking the yearly job</td></tr>
    <tr><td nowrap><code>AR-31</code></td><td><a href="#ar-31">Effective Access & Automated Reasoning (Zelkova)</a></td><td>Who could read this bucket, answered for all requests and not for a sample</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it looked like</h8></td>
    <td nowrap><code>RC-32</code></td><td><a href="#rc-32">Published Access Keys</a></td><td>How fast a key on GitHub is used, and what AWS does about it</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">Capital One, March 2019</a></td><td>How the badge of a firewall opened the storerooms of a bank</td></tr>
    <tr><td nowrap><code>RC-34</code></td><td><a href="#rc-34">Uber, October 2016</a></td><td>How a key without an end, kept in private code, opened a company's storage</td></tr>
    <tr><td nowrap><code>RC-35</code></td><td><a href="#rc-35">BeyondTrust, December 2024</a></td><td>How one key led from a vendor's account into another, and to 17 customers</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Osei in Python</h8></td>
    <td nowrap><code>BY-36</code></td><td><a href="#by-36">A Policy Engine in Six Steps</a></td><td>From 15 lines that know one list to a theft that you can replay</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Break It</a></td><td>One word in a never, and requests without the fact pass</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Exercises</a></td><td>Four tasks from one sheet to a search over all callers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-39</code></td><td><a href="#rf-39">What People Get Wrong</a></td><td>Nine sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Formulas</a></td><td>The sums of this page, to put your own numbers in</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A medicine room, a guard and a nurse. No computer needed.

<a id="id-01"></a>
## `ID-01` The Guard Who Knows Nobody
<!-- The Idea | A scene | Why a good guard decides from paper and not from faces -->
Harbor Hospital has a medicine room, and somebody has to stand at its door. That's Osei. He has a good reason to be strict, and an odd way of doing it: **he knows nobody, on purpose.** He doesn't care that you've been here for twenty years or that you look honest. He decides everything from paper.

![Shelves of a hospital pharmacy with jars and packets of medicine in small labeled compartments, and yellow bins below](./figures/pharmacy.jpg)
*Figure 1: The shelves of a hospital pharmacy. Everything lies within reach of whoever is inside, so somebody has to stand at the door. Photo: Mattes, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Hospital_Pharmacy.JPG). Scaled down.*

Across the yard stands Linden Clinic. It's a house of its own, with its own boss, but its nurses fetch their medicine from Harbor. One of them is Ruth. This morning at 08:40 she took a badge from the cupboard. It doesn't carry her name. It says "ward nurse", and that it ends at 14:40.

Now it's 09:05, and she stands at the front door of the medicine room.

![Four pictures. Ruth shows her badge and asks for morphine for room 12. Osei checks the sheet of nevers, which forbids the yard window. Harbor's list allows the nurses of Linden. Linden's sheet allows ward nurses to fetch. Osei hands it over](./figures/front.svg)
*Figure 2: One never would have ended it. Without a never, it still takes a yes from both houses.*

Osei always goes through his paper in the same order:

1. He writes down **what is asked**: who (a ward nurse of Linden), what (fetch), which one (morphine), and how she came (by the front door).
2. He looks for a **never**. Harbor has one: "Never through the yard window, whoever it is." One never that fits ends the matter, however many lists say yes.
3. He looks for a **yes from Harbor**, which owns the medicine. Harbor's list says that Linden's ward nurses may fetch.
4. He looks for a **yes from Linden**, which sent her. Linden may have nurses who shouldn't fetch morphine, and only Linden knows.

And if he finds nothing at all, no never and no yes? Then the answer is **no**. That's the most important rule in the room, and it's nowhere on paper.

| Who comes | Never? | Harbor's yes | Linden's yes | Osei says |
|---|---|---|---|---|
| Ruth, front door, morphine | no | yes | yes | yes |
| Ruth, yard window, morphine | **yes** | yes | yes | no |
| Ruth, front door, Harbor's patient files | no | **none** | none | no |
| a trainee of Linden, front door, morphine | no | yes, "Linden's nurses" | **none** | no |

The last row is why two yeses are needed. Harbor can't know that the trainee may not fetch. Linden can't know what Harbor wants to give away. Each house speaks for its own side.

<a id="id-02"></a>
## `ID-02` The Stolen Badge
<!-- The Idea |  | What a copied badge can do, and why the honest nurses suffer from the cure -->
Osei reads badges and not faces. That makes him fair, and it has a price. At 09:12 somebody copies Ruth's badge.

![Four pictures. At 08:40 Ruth takes a badge that ends at 14:40. At 09:12 a thief has a copy. At 09:20 the desk swaps it for an archive badge that ends at 10:20. At 09:21 the thief reads the files](./figures/stolen.svg)
*Figure 3: The copy is as good as the original. The worst part is the swap: one badge opens the way to another.*

The thief tries the medicine room first, through the yard window, because at the front door somebody would ask questions. That's a never, so he gets nothing. But Linden has a desk that lends an **archive badge** to every ward nurse who needs one for an hour. The desk checks the copied badge, finds it fine, and at 09:21 the thief stands in Linden's archive, where nobody wrote a rule about windows.

At 09:30 somebody notices. What now? The badge can't be called back. The copy is in the thief's pocket, and it looks valid until 14:40. But Osei looks at his paper every single time. So the paper can change:

![Three pictures. A new never refuses all ward badges handed out before 09:41:30. The thief is refused, Ruth is refused too, and the thief's archive badge still works until 10:20](./figures/cutoff.svg)
*Figure 4: A new sheet stops the copy at once, and Ruth with it. The second badge needs a sheet of its own.*

- **The new never hits everybody with an older badge.** Osei can't tell the copy from Ruth's, so she and 11 other nurses stand at the door until they have fresh ones.
- **The swapped badge lives on.** It's an archive badge and not a ward badge, so the new sheet doesn't mention it.
- **The end time limits the worst case.** Had nobody noticed, the ward badge would have died at 14:40 by itself, and an archive badge borrowed just before that an hour later.

<a id="id-03"></a>
## `ID-03` Box 7
<!-- The Idea |  | How an honest courier brings your box to the wrong person -->
There's a second way to lose something, and in this one nobody steals a badge and nobody lies to Osei.

Harbor pays a courier. Every Friday Tom fetches box 7 with samples and drives it to a laboratory. So Tom is on Harbor's list. But Tom works for many customers.

![Four pictures. Harbor's list allows courier Tom to fetch box 7. Mr. Stone orders Harbor's box 7 from Tom. Osei finds Tom on the list. Tom hands the box to Stone](./figures/courier.svg)
*Figure 5: Osei was right to trust Tom, and Tom did what his customer asked. What nobody asked is for whom he came.*

Harbor's list says who may come. It doesn't say **on whose behalf**. The cure is one more word on the list. Tom's firm gives each customer a number, and Tom says the number of whoever sent him:

![Two pictures. For Harbor's own order Tom says customer 31 and gets the box. For Stone's order he says customer 88, and Osei refuses](./figures/number.svg)
*Figure 6: The number isn't a secret. It works because Tom's firm fills it in, and not the customer.*

If Stone could write the number himself, he'd write 31, and everything would be as before.

<a id="id-04"></a>
## `ID-04` From the Medicine Room to a Cloud
<!-- The Idea |  | Which part of a cloud is the guard, the badge, the list and the courier -->
A cloud is a huge building with computers and storage that companies rent by the hour. A ticket shop keeps its files there, a bank keeps its customers' forms there, often under the same roof. What keeps the ticket shop out of the bank's forms is an Osei at every door. He's a program, he's asked before **every single** action, and he has the same paper: nevers, lists and sheets that the customers wrote themselves.

![A program, labeled Ruth with her badge, asks the check, labeled Osei. The check reads the policies of the caller and of the files. Only after a yes it goes on to the files](./figures/cloud.svg)
*Figure 7: The same three steps as at the medicine room: ask, look into the paper of both sides, and only then open.*

| Word | In the hospital | In plain words |
|---|---|---|
| **Policy** | a sheet of paper | a short text that says who may do what with which thing |
| **Allow** | a yes on a list | a sentence that permits something |
| **Deny** | a never | a sentence that forbids something, and beats every yes |
| **Role** | "ward nurse" | a set of rights that isn't tied to a person. Whoever needs it wears it for a while |
| **Session** | the badge from 08:40 to 14:40 | a role that somebody borrowed, with an end time |
| **Account** | a house, Harbor or Linden | everything that belongs to one owner, with its own rules |
| **Condition** | "by the front door" | a fact that must be true for a sentence to count |
| **External ID** | customer number 31 | the word that says on whose behalf a helper comes |

**Where the picture stops being true.** Osei needs a minute per visitor. The program at the doors of Amazon's cloud decides more than a billion times in a second, as its chief of security said in 2025 [[13]](#r13). It also has a better badge: a program has a secret word that belongs to its badge. It never says the word, it only proves that it knows it, so nobody can copy it by listening. The word has to be stolen from the machine itself. And a real guard could simply take a borrowed badge away from the thief. In a cloud, a badge with an end can't be called back before its time. Only the paper can change.

**Where you've met it.** When a shared document says "You need access", a guard found no yes for you. When an app asks whether it may see your photos, you're writing one line of a policy. And in 2019 somebody read the credit card applications of about 100 million people in the USA, because the badge of one machine at a bank also opened the storerooms where they lay. [Capital One](#rc-33) tells that story.

**In one breath**: the guard knows nobody and starts from no. One fitting never ends the matter. Without one, somebody must say yes, and a visitor from another house needs a yes from both houses. Badges say what you are and not who you are, and they end after a few hours, because whoever copies one is you until then.

What does such a sheet look like when a computer has to read it, who writes it, and what does the refusal say?

# Level 2: How it works
The hospital becomes a ticket shop. Marola takes 50 million orders a month, and its doors are no longer visited once a minute but many times a second. The guard is **IAM**, short for Identity and Access Management, the part of Amazon's cloud (AWS) that decides about every action. Google and Microsoft have the same thing with other rules, which are [compared at the end of this level](#po-14).

These words are needed from here on:

| Word | Meaning |
|---|---|
| **API call** | one request from a program to the cloud, such as "give me this file" |
| **S3, bucket, object** | S3 is AWS's storage for files. A bucket is a named container in it, an object is one file |
| **Region** | one of the places in the world where AWS has its buildings, such as Virginia, Frankfurt or Tokyo |
| **Instance** | one rented computer. `i-0c4e` is the name of one. A *container* is a program packed with all it needs, a *function* a small program that AWS starts for you |
| **Access key** | an ID and a secret, with which a program proves who it is. The keys of a session end, those of a user don't |
| **Signature** | a number that's computed from the request and the secret. AWS computes it as well and compares, so the secret itself is never sent. [How that works](#pe-17) |
| **Principal** | whoever makes the call: a session of a role, a user, or a service of AWS |
| **ARN** | the full name of a thing in AWS, such as `arn:aws:s3:::marola-seatmaps`. It stands in policies |
| **KMS key** | encrypted files are scrambled, and only a key makes them readable again. KMS is AWS's service that keeps such keys, and it asks before each use whether the caller may |
| **VPC endpoint** | a private door from the shop's own network to S3. It's Harbor's front door, and the open internet is the yard window |
| **Organization** | all accounts of one company, under one roof. The **management account** founded it, pays, and stands above its rules. The others are member accounts |
| **Root user** | the login that an account is born with, with the mail address of whoever opened it. It may do nearly everything |
| **Pipeline** | the program that brings changes from the programmers into the running system, so that nobody does it by hand |
| **JSON** | a way to write data as text, with names in quotes, `{ }` for a record and `[ ]` for a list |

![Left the account mar-prod with instance i-0c4e and the role checkout. In the middle S3 and the decision. Right the account mar-venues with the bucket policy, the bucket marola-seatmaps and a KMS key](./figures/parts.svg)
*Figure 8: Two accounts, two yeses. The decision reads the paper of both and lies in front of the bucket, not in it.*

A customer opens a concert, and the program `checkout` needs the seat map of the hall. This is its way:

1. **The badge.** Instance `i-0c4e` has borrowed the role `checkout`. It holds temporary keys that end at 14:40.
2. **The request.** The program asks S3 for `venue-17.json` and signs the request with its key.
3. **Who is it?** AWS checks the signature and knows: this is the role `checkout` of the account `mar-prod`, on `i-0c4e`.
4. **May it?** All policies that concern this caller and this file are read. First the nevers, then the yeses of both accounts.
5. **The file is encrypted**, so the same question is asked once more for the KMS key: may `checkout` use it?
6. **The file, or a refusal** with the number 403, and in many cases with the kind of policy that refused.

## Reference estate
| Parameter | Value | Origin |
|---|---|---|
| Accounts, teams, roles | 60, 14 and 1,900 = 32 roles per account | set, calc |
| `mar-prod`, in the scene Linden Clinic | account 111122223333, runs `checkout` | set |
| `mar-venues`, in the scene Harbor Hospital | account 444455556666, owns the bucket `marola-seatmaps` and its KMS key | set |
| The vendor of venue data, in the scene the courier's firm | account 777788889999, outside the organization | set |
| Organization, endpoint of `mar-prod` | `o-marola`, `vpce-0a17c3` (names shortened) | set |
| Role `checkout`, the ward nurse | 12 instances. An order needs the seat map | set |
| Role `report`, the archive badge | trusts `checkout`, may read every bucket of `mar-prod` | set |
| Life of the keys that an instance gets | 6 h, and AWS sets it, not Marola [[62]](#r62) | typ |
| Sessions opened in all accounts | 40,000 per hour, each lives 1 h | set |
| Revenue in an average hour | $17,123 | [Regions & Zones](../../cloud-models/regions-availability-zones/README.md) |
| Replacing the 12 instances | 8 min | set |
| The theft | keys issued 08:40, copied 09:12, `report` borrowed 09:20, alarm 09:30, revoked 09:41 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="po-05"></a>
## `PO-05` Policy Statement
<!-- Policies | The sheets of paper | What one sentence of a policy says, field by field -->
A sheet at the medicine room says "ward nurses of Linden may fetch". A policy says the same with four fixed fields, and a fifth for the front door. This is Harbor's paper, the policy on the bucket of the seat maps:

```json
{"Version": "2012-10-17", "Statement": [
  {"Sid": "CheckoutReads", "Effect": "Allow", "Action": "s3:GetObject",
   "Principal": {"AWS": "arn:aws:iam::111122223333:role/checkout"},
   "Resource": "arn:aws:s3:::marola-seatmaps/*"},
  {"Sid": "VendorReads", "Effect": "Allow", "Action": "s3:GetObject",
   "Principal": {"AWS": "777788889999"}, "Resource": "arn:aws:s3:::marola-seatmaps/*"},
  {"Sid": "OnlyOurEndpoint", "Effect": "Deny", "Action": "s3:*", "Principal": "*",
   "Resource": ["arn:aws:s3:::marola-seatmaps", "arn:aws:s3:::marola-seatmaps/*"],
   "Condition": {"StringNotLike": {"aws:SourceVpce": "vpce-0a17*"}}}]}
```

| Field | In the first statement | What to know |
|---|---|---|
| `Version` | `2012-10-17` | the version of the language, not the date of your policy. It's always this one |
| `Sid` | `CheckoutReads` | a name that you choose |
| `Effect` | `Allow` | `Allow` or `Deny`, nothing else |
| `Principal` | the role `checkout` of `mar-prod` | only in policies that lie on a thing. On a role it's missing, because the wearer is meant |
| `Action` | `s3:GetObject` | service, colon, call. `*` stands for any text, so `s3:Get*` is a whole family |
| `Resource` | `marola-seatmaps/*` | every object in the bucket. The bucket itself is `marola-seatmaps` without the `/*` |
| `Condition` | in the third statement | an operator, a fact of the request, and a value |

Read the third statement aloud: "Deny everything in S3, to everybody, on this bucket and its objects, if the door isn't one whose name begins with `vpce-0a17`." That's "never through the yard window". `StringNotLike` means "the text doesn't look like this", and it's also true if there is no text at all. That's wanted here: a request without an endpoint came from the internet.

**Careful with this never.** It says `s3:*` and "everybody", so it also stops your own administrators, the web console and the pipeline, even when they want to change this very policy. From outside the endpoint nobody can repair it, except the root user of the account, whom S3 always lets change a bucket policy unless an endpoint or the organization forbids it [[65]](#r65). So leave a door for one role:

```json
"Condition": {"StringNotLike": {"aws:SourceVpce": "vpce-0a17*"},
              "ArnNotLike": {"aws:PrincipalArn": "arn:aws:iam::444455556666:role/bucket-admin"}}
```

Both lines must be true for the never to count, so `bucket-admin` gets past it. Try it on an empty bucket first. And write the full ID of your endpoint: the `*` is only here because the ID is shortened, and it would fit every endpoint that begins the same way.

- **A policy is data, not a program.** It has no order, no loop and no "else". Turn the statements around, and it means the same.
- **Bucket and object are two resources.** Listing a bucket needs the name without `/*`, and reading a file needs the one with it. Mixing them up is the most common first refusal.

Sources: [[65]](#r65)

<a id="po-06"></a>
## `PO-06` Kinds of Policies
<!-- Policies |  | Which kinds can give a right, and which can only take one away -->
Osei had three kinds of paper. AWS's manual counts ten [[70]](#r70), because more people want a word: the owner of the thing, the boss of the caller, the company as a whole, and the caller itself. This page follows six of them. The question to ask about each is whether it can give, or only limit.

| Kind | In the hospital | Lies on | Gives a right? |
|---|---|---|---|
| **Resource policy** | Harbor's list | a bucket, a key, a role | yes |
| **Identity policy** | Linden's sheet | a role or a user | yes |
| **Permissions boundary** | "whatever the sheet says, this badge never goes beyond the ward" | a role or a user | no, a ceiling |
| **Service control policy (SCP)** | rules for all staff of a house | accounts of the organization, for their callers | no, a ceiling |
| **Resource control policy (RCP)** | rules for all rooms of a house, for guests as well | accounts of the organization, for their things | no, a ceiling |
| **Session policy** | "today I only need the ward" | one session, handed over when it's opened | no, a ceiling |

A ceiling isn't a yes. It says what a yes may reach at most.

The other four on AWS's list: the policy of a VPC endpoint (one more ceiling, for whatever passes that door), the access control list (the only one that isn't written as JSON), the resource share (a thing lent to other accounts without a policy of its own), and the scope-down policy (a ceiling for keys that are made from other temporary keys).

![A table of six kinds of policy against four requests. Reading a seat map: everything allows, ALLOW. Deleting a receipt: the boundary doesn't contain it, DENY. Reading from a laptop: a deny fits, DENY. Borrowing report: the trust policy is enough, ALLOW](./figures/kinds.svg)
*Figure 9: Read each column from top to bottom. One red field is enough for a no, and green fields in the lower part are never enough for a yes. All four are decided by evaluate.py or step5.py.*

The second column is the surprise for most teams. The owner of the receipts allows `checkout` to delete one, and still it's refused, because the boundary of `checkout` doesn't contain deletions.

Marola's paper, shortened to the statements:

| Kind | Attached to | Statements |
|---|---|---|
| Identity policy | role `checkout` | `ReadSeatmaps`: allow `s3:GetObject` on `marola-seatmaps/*`. `Decrypt`: allow `kms:Decrypt` on the key in `mar-venues` |
| Permissions boundary | role `checkout` | `AppCeiling`: allow `s3:GetObject`, `kms:Decrypt`, `sts:AssumeRole` |
| Key policy | the KMS key | `KeyForCheckout`: allow `kms:Decrypt` to the role `checkout` |
| SCP | the whole organization | `FullAWSAccess`: allow everything |
| RCP | the whole organization | `RCPFullAWSAccess`: allow everything. `OnlyOurOrganization`: deny `s3:*` to callers outside `o-marola` |
| Trust policy | role `report` | allow `sts:AssumeRole` to the role `checkout` |

Sources: [[4]](#r4)[[46]](#r46)[[70]](#r70)

<a id="po-07"></a>
## `PO-07` Roles & Sessions
<!-- Policies |  | Who borrows a role, how it's opened, and why nobody logs in as one -->
Nobody is born a ward nurse. You take the badge, and it ends. A role in AWS has no password and no key of its own. It has two kinds of paper: what its wearer may do (the identity policy), and **who may wear it** (the trust policy). Borrowing is an API call named `AssumeRole`, and the service that lends is STS, the Security Token Service.

```mermaid
sequenceDiagram
    autonumber
    participant C as checkout<br/>on i-0c4e
    participant T as STS<br/>(the desk)
    participant S as S3
    C->>T: AssumeRole report,<br/>name i-0c4e, 1 hour
    Note over T: trust policy of report<br/>names checkout: yes
    T-->>C: three strings and<br/>an end time
    C->>S: GET receipts/7001.pdf<br/>signed with them
    Note over S: policies of report<br/>are read now
    S-->>C: the file
```
*Figure 10: The desk checks who may borrow. What the borrower may do with it is checked later, at every single door.*

| Who needs access | What to use | Why |
|---|---|---|
| a program on an instance, in a container or a function | the role of that machine | the keys come and go by themselves, nobody stores one |
| a program outside AWS, such as a build server | a role through [Workload Identity Federation](../workload-identity-federation/README.md) | its own provider vouches for it, no stored key |
| a person | a role through the company's [single sign-on](../../../security/authentication/single-sign-on/README.md) | one place to lock out somebody who leaves |
| another company | a role with an [external ID](#tc-24) | you can read and end it on your side |
| an old program that knows only keys | a user with an access key, as the last resort | such a key has no end, see [Uber](#rc-34) |

- **A role is worn by many at once.** All 12 instances wear `checkout`, each with its own session, and the session carries the name of the instance.
- **How long** a session opened with `AssumeRole` lives: 15 minutes at least, 1 hour if you don't say, 12 hours at most if the role allows it. A role that borrows a role gets 1 hour at most [[14]](#r14)[[16]](#r16).
- **Rights aren't stored in the session.** They're looked up at every call. That's why a changed policy also reaches sessions that are already open.

Sources: [[14]](#r14)[[16]](#r16)

<a id="po-08"></a>
## `PO-08` Cross-Account Access
<!-- Policies |  | Why a read across accounts needs two yeses, and four for an encrypted file -->
Harbor can't decide for Linden, and Linden can't for Harbor. In AWS an account is such a house. **Inside one account a single yes is enough**, from the caller's side or from the thing's. Across accounts AWS evaluates twice, once in each, and both must allow [[7]](#r7).

| For the seat map | Account of the caller, `mar-prod` | Account of the bucket, `mar-venues` |
|---|---|---|
| Must contain an allow | identity policy: `ReadSeatmaps` | bucket policy: `CheckoutReads` |
| Can take it away | SCP, boundary, session policy | RCP, deny statements of the bucket policy |
| For the encryption | identity policy: `Decrypt` | key policy: `KeyForCheckout` |

One encrypted file, two actions, two accounts: **four yeses**. Leave out the last line and the read fails although the bucket allows it. There's a second form of this surprise: a bucket that's encrypted with `aws/s3`, the key that AWS manages for you, can't be shared across accounts, because nobody can edit that key's policy. A bucket for other accounts needs a key of its own [[8]](#r8).

- **The exception inside one account**: the policy of a KMS key and the trust policy of a role must always say yes themselves [[4]](#r4). Most people never notice, because the key policy that AWS writes by default passes the decision on to the account.
- **The other way across**: `mar-venues` creates a role, and `checkout` borrows it. Then every later call happens inside `mar-venues`. That's the better way if a caller needs many things over there, and the bucket policy is the better one for a single bucket.

Sources: [[4]](#r4)[[7]](#r7)[[8]](#r8)

<a id="po-09"></a>
## `PO-09` Creating a Role
<!-- Policies |  | The four commands that make a role, and the two that test it -->
A badge exists when three things are settled: who may wear it, what it opens, and how far it can ever go. Each is one line for `aws`, the program with which you control AWS from a terminal. The text files hold policies like those above.

```bash
aws iam create-role --role-name report \
    --assume-role-policy-document file://trust-checkout.json \
    --permissions-boundary arn:aws:iam::111122223333:policy/AppCeiling \
    --max-session-duration 3600                                    # who may wear it, its ceiling, 1 h at most
aws iam put-role-policy --role-name report \
    --policy-name ReadProd --policy-document file://read-prod.json # what it opens

aws sts assume-role --role-arn arn:aws:iam::111122223333:role/report \
    --role-session-name i-0c4e --duration-seconds 3600             # borrow it
aws sts get-caller-identity                                        # who am I right now?

aws accessanalyzer validate-policy --policy-type IDENTITY_POLICY \
    --policy-document file://read-prod.json                        # spelling and risky patterns
aws iam simulate-principal-policy --action-names s3:GetObject \
    --policy-source-arn arn:aws:iam::111122223333:role/report \
    --resource-arns arn:aws:s3:::marola-receipts/7001.pdf          # would it be allowed?
```

- **`get-caller-identity` first.** Many refusals end there: the program runs as somebody else than you think.
- **The simulator isn't the guard.** It works on the paper that you give it and knows neither your network nor, by default, the policy of the bucket. The real call has the last word.
- **After `create-role`, wait for a success and not for a time.** A new role needs a moment until every region knows it ([Policy Propagation](#pe-21)).

Sources: [[14]](#r14)[[61]](#r61)

<a id="po-10"></a>
## `PO-10` Access Denied Messages
<!-- Policies |  | How the text of a refusal leads you to the policy that refused -->
Osei says no and mentions on which paper he found it. AWS does the same in many cases, at the end of the message:

```text
User: arn:aws:sts::111122223333:assumed-role/checkout/i-0c4e is not authorized to perform: s3:GetObject
on resource: "arn:aws:s3:::marola-seatmaps/venue-17.json" with an explicit deny in a resource-based policy
```

The first line says who you really are. The end says which paper to open [[5]](#r5):

| The message ends with | What it means | What to open |
|---|---|---|
| `with an explicit deny in a resource-based policy` | a never on the bucket | its deny statements, here `OnlyOurEndpoint` |
| `with an explicit deny in a resource control policy: arn:...` | a never of the company about its things | the RCP with that ARN |
| `because no service control policy allows the ... action` | a ceiling doesn't contain it | every level from the organization down to the account |
| `because no permissions boundary allows the ... action` | the role's own ceiling | the boundary of the role |
| `because no identity-based policy allows the ... action` | nobody on the caller's side said yes | the policies of the role |

- **"explicit deny" and "because no ... allows" need opposite repairs.** Explicit means that a sentence forbids it. In that case a sentence is in the way, and adding an allow never helps. In the second a sentence is missing.
- **Only one kind is named**, even if several refuse. Repair one, and the next one appears.
- **Strangers learn nothing.** S3 explains a refusal only within one account or one organization. The vendor reads `Access Denied` and has to ask. A refusal by the policy of a VPC endpoint isn't explained either [[6]](#r6).

Sources: [[5]](#r5)[[6]](#r6)

<a id="po-11"></a>
## `PO-11` Permissions Boundaries, SCPs & RCPs
<!-- Policies |  | How to let teams create roles without letting them create power -->
Every ward wants to make its own badges, and a central badge office would be the slowest place in the house. So you let them, with a rule: no badge goes beyond the ward. 14 teams at Marola create their own roles under three ceilings, and each covers another side.

| | Permissions boundary | Service control policy (SCP) | Resource control policy (RCP) |
|---|---|---|---|
| Limits | one role or user | all users and roles of the member accounts, and their root user | things in the member accounts, whoever calls |
| A stranger reaches your bucket | not covered | not covered | **covered** |
| Doesn't cover | one special case: a bucket policy that names one single session and not the role ([Principal Forms](#pe-19)) | the management account, service-linked roles (roles that a service of AWS made for itself) | things in the management account, service-linked roles, services not on AWS's list |
| Size, characters | 6,144 | 10,240 | 5,120 |

**A team may create roles only with the ceiling on**, and may not take it off:

```json
[{"Sid": "CreateOnlyWithCeiling", "Effect": "Allow",
  "Action": ["iam:CreateRole", "iam:AttachRolePolicy", "iam:PutRolePolicy"],
  "Resource": "arn:aws:iam::111122223333:role/app/*",
  "Condition": {"StringEquals": {"iam:PermissionsBoundary": "arn:aws:iam::111122223333:policy/AppCeiling"}}},
 {"Sid": "KeepTheCeiling", "Effect": "Deny",
  "Action": ["iam:DeleteRolePermissionsBoundary", "iam:CreatePolicyVersion", "iam:SetDefaultPolicyVersion"],
  "Resource": ["arn:aws:iam::111122223333:role/app/*", "arn:aws:iam::111122223333:policy/AppCeiling"]}]
```

The second statement is the one that gets forgotten. Without it, a team that may edit policies rewrites `AppCeiling` itself.

**The RCP covers what an SCP can't.** The bucket policy of the seat maps allows the vendor. The vendor's account isn't in the organization, so no SCP of Marola reaches it. This statement does:

```json
{"Sid": "OnlyOurOrganization", "Effect": "Deny", "Principal": "*", "Action": "s3:*", "Resource": "*",
 "Condition": {"StringNotEqualsIfExists": {"aws:PrincipalOrgID": "o-marola"},
               "BoolIfExists": {"aws:PrincipalIsAWSService": "false"}}}
```

Whether the vendor may read the seat maps is now a decision of the company and not of one team. By the way, `VendorReads` was a dead letter from the start: the vendor doesn't come through Marola's endpoint, so `OnlyOurEndpoint` refuses it as well. To let it in, **both** nevers need an exception for account 777788889999. An allow never repairs a deny.

- **An SCP needs an allow on every level**, from the organization down to the account [[27]](#r27). AWS attaches `FullAWSAccess` everywhere for that reason. The classic accident: somebody attaches a single deny to an account, removes `FullAWSAccess` because it looks too generous, and everything in that account stops.
- **No SCP protects the management account**, so nothing should run there ([Landing Zones & Account Structure](../landing-zones-account-structure/README.md)).
- **Older texts are out of date**: RCPs exist since November 13, 2024 [[26]](#r26), SCPs accept conditions and single resources in an allow since September 2025 [[29]](#r29), and hold 10,240 characters where 5,120 were the rule [[28]](#r28).

Sources: [[26]](#r26)[[27]](#r27)[[28]](#r28)[[29]](#r29)[[30]](#r30)[[46]](#r46)

<a id="po-12"></a>
## `PO-12` Tag-Based Access Control
<!-- Policies |  | One policy for 14 teams, and what must be true about the tags -->
Instead of one list per ward, the hospital could paint badges and cabinets: a blue badge opens blue cabinets. In AWS the paint is a **tag**, a small label with a name and a value, and one policy compares the label of the caller with the label of the thing. (The general idea is [Attribute-Based Access Control](../../../security/authorization/attribute-based-access-control/README.md).)

```json
{"Effect": "Allow", "Action": "secretsmanager:GetSecretValue", "Resource": "*",
 "Condition": {"StringEquals": {"aws:ResourceTag/team": "${aws:PrincipalTag/team}"}}}
```

`${aws:PrincipalTag/team}` is a blank that AWS fills in for each request with the tag `team` of the caller. `StringEquals` asks whether both texts are the same. So a caller with `team = seats` reads the secrets with `team = seats`, and no others.

- **The paint is now a key.** Whoever may repaint a badge or a cabinet may let themselves in. So the right to set or remove `team` belongs to the pipeline alone, with a deny for everybody else.
- **A new thing without a tag is closed to everybody**, because the fact is missing and `StringEquals` is false. That's the good direction.
- **Not every action knows tags.** For one that doesn't, this statement never allows anything. AWS lists it per action [[32]](#r32).
- **Who keeps 41,000 resources tagged** is the subject of [Resource Tagging](../resource-tagging/README.md).

Sources: [[32]](#r32)

<a id="po-13"></a>
## `PO-13` Cost & Quotas
<!-- Policies |  | What IAM costs, which limit a growing company meets first, and what 6,144 characters hold -->
Osei works for free: AWS charges nothing for roles, policies or decisions [[67]](#r67). What you pay with is space. A sheet has a last line, and for a policy it comes at 6,144 characters.

| Quota | Default | Maximum |
|---|---:|---:|
| Managed policy (one that several roles share), characters without white space | 6,144 | 6,144 |
| All inline policies (written into the role itself) of one role, characters | 10,240 | 10,240 |
| Session policy, characters | 2,048 | 2,048 |
| Trust policy, characters | 2,048 | 8,192 |
| Managed policies on one role | 20 | 25 |
| Roles in one account | 1,000 | 10,000 |

Marola's 1,900 roles are 32 per account and far from a limit. In a single account they'd be over it. The first limit that hurts is the length of one policy. One that lets a role read and list buckets names each twice, with and without `/*`:

```text
$ python3 costs.py size
buckets by name   characters of 6,144
       1              196
       2              280
      71            6,076
      72            6,160
```

Each bucket with a name like `marola-prod-017-documents` takes 84 characters, and the frame around them takes 112. So 112 + 71 × 84 = 6,076 fits, and the 72nd bucket makes 6,160.

- **Ways out, best first**: one name pattern (`marola-prod-*-documents`), tags instead of names, a second policy, a second role. A role that needs 100 buckets by name is usually two jobs.
- **The wrong way out** is `s3:*`. It saves a few characters and adds the right to delete.

Sources: [[15]](#r15)[[31]](#r31)[[67]](#r67)

<a id="po-14"></a>
## `PO-14` Google Cloud & Azure
<!-- Policies |  | What changes when rights hang on a tree of resources instead of the role -->
In AWS the sheet is pinned to the badge. [Google Cloud](../../providers/google-cloud/README.md) and Azure pin it to the door: "this person has this role **here**", and it counts for all rooms behind that door. So a yes high up in the building can't be taken back below by leaving something out. Both have a tree for this, from the whole company at the top, over its departments and projects, down to a single thing (Azure calls the levels management group, subscription and resource group, and the chosen place on the tree the *scope*). And both know *groups*, lists of people who get their rights together.

| | AWS | Google Cloud | Azure |
|---|---|---|---|
| Basic sentence | role `checkout` may do these actions on these things | principal P has role R on this project | principal P has role R at this scope |
| The word "role" means | an identity that's worn | a list of permissions | a list of permissions |
| Inheritance | none for allows. SCP and RCP limit from above | allows and denies flow from organization to folder to project | assignments flow from management group to subscription to resource group |
| Deny | in every policy, always wins | deny policies, checked before allow policies [[38]](#r38) | deny assignments, checked before role assignments [[39]](#r39) |
| A change works after | no number | typically 2 min, potentially 7 min or longer. Through a group: several minutes, potentially hours [[40]](#r40) | up to 10 min [[41]](#r41) |

- **The same word, another thing.** Google's "role" is what AWS calls a policy. What AWS calls a role is closest to Google's *service account*, an account for a program that somebody else may act as.
- **Groups are the slow path.** Google documents that removing somebody from a group usually spreads more slowly than adding them. In an emergency, change the binding and not the group.
- **On Azure it's worse for machines.** A managed identity is Azure's badge for machines. If it gets its rights through a group, Azure may remember the old membership for around 24 hours [[41]](#r41). Revoke at the role assignment.

Sources: [[38]](#r38)[[39]](#r39)[[40]](#r40)[[41]](#r41)

Now you can write the paper and read a refusal. But what exactly happens between the signed request and the yes? How does AWS know that it's really `checkout`, what if a fact is missing, and what can Marola still do at 09:41?

# Level 3: Under the hood
One read through eight checks, one signature down to its bytes, one theft on its clock, and four real cases.

What only this level needs:

| Parameter | Value | Origin |
|---|---|---|
| Time of the read that's followed | November 18, 2026, 09:05:12 UTC | set |
| Keys in all payloads | the example keys of AWS's documentation, no real ones | [[49]](#r49) |
| Requests to STS | 600 per second for each account and region, the default | [[15]](#r15) |
| STS in us-east-1 on October 20, 2025 | 88 min of errors, 11:51 PM to 1:19 AM local time | [[44]](#r44) |
| Machine of the measurement | Apple M1 Max, macOS, Python 3 | |

<a id="pe-15"></a>
## `PE-15` One Read, Check by Check
<!-- Policy Evaluation | One yes, many places to say no | What happens between a signed request and the file, in eight checks -->
Ruth stands at the front door at 09:05, and Osei goes through his paper. Here is the same moment as a request: `checkout` on `i-0c4e` reads `venue-17.json` from the other account. Then the same request comes from a laptop.

![Slow motion in ten steps. Signature valid, record written, none of the nevers fits, RCP and SCP contain the read, bucket policy says yes, identity policy says yes, the boundary contains it: ALLOW. The same request from a laptop stops at the third check, because one never fits: DENY](./figures/check.svg)
*Figure 11: The answer stays "no" until the last check. From the laptop, everything that says yes is still there, and nobody gets to it.*

| Check | What's read | From `i-0c4e` | From a laptop with the same keys |
|---:|---|---|---|
| 1 | the signature and the end time of the keys | valid, so the caller is `checkout/i-0c4e` | **valid as well** |
| 2 | the facts of the request, written into a record | endpoint `vpce-0a17c3`, organization `o-marola` | no endpoint |
| 3 | every `Deny` in every policy | two exist, `OnlyOurEndpoint` and `OnlyOurOrganization`. Neither fits | **`OnlyOurEndpoint` fits: DENY** |
| 4 | RCP over `mar-venues` | `RCPFullAWSAccess` contains it | |
| 5 | SCP over `mar-prod` | `FullAWSAccess` contains it | |
| 6 | bucket policy | `CheckoutReads`: the first yes | |
| 7 | identity policy of the role | `ReadSeatmaps`: the second yes | |
| 8 | boundary of the role | `AppCeiling` contains it: **ALLOW** | |

Then the KMS key asks the same questions for `kms:Decrypt`, and only after that second ALLOW does S3 hand out the file.

- **The numbers are an order and not a clock.** AWS documents the logic in this order [[4]](#r4) and publishes no time for a single check. For the result the order hardly matters: a deny wins wherever it's found.
- **The laptop passes check 1.** A signature proves that the caller has the key. It says nothing about who holds it. That's Ruth's copied badge.

Sources: [[4]](#r4)[[7]](#r7)

<a id="pe-16"></a>
## `PE-16` Request Context
<!-- Policy Evaluation |  | What the service writes down before anyone evaluates it -->
Osei never compares Ruth with his lists. He compares his note about Ruth. A policy is never compared with a program either, but with a record that the called service writes about the request [[1]](#r1). What isn't in the record can't be tested.

| Field for the read of 09:05 | Value | Where it comes from |
|---|---|---|
| Principal | `arn:aws:sts::111122223333:assumed-role/checkout/i-0c4e` | the signature |
| Action, resource | `s3:GetObject`, `arn:aws:s3:::marola-seatmaps/venue-17.json` | the call |
| `aws:PrincipalArn` | `arn:aws:iam::111122223333:role/checkout`, the role and not the session | the session |
| `aws:userid` | `AROA...:i-0c4e`, the inner ID of the role and the name of the session | the session |
| `aws:PrincipalOrgID` | `o-marola` | the caller's account |
| `aws:TokenIssueTime` | 08:40:00, only with temporary keys [[2]](#r2) | the session |
| `aws:SourceVpce` | `vpce-0a17c3`, only through a VPC endpoint | the network path |
| `aws:SourceIp` | missing here, because the request uses a VPC endpoint [[3]](#r3) | the network path |

**One caller has two names.** The principal is the session, with `sts` and `assumed-role` in it. Policies usually name the role, with `iam` and `role`. Most of the exceptions further down come from that difference.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="pe-17"></a>
## `PE-17` Signed Request (SigV4)
<!-- Policy Evaluation |  | How AWS knows who's calling, although the key is never sent -->
Ruth has to show her badge, and whoever stands near can copy it. A program does it better: it proves that it has the secret key, and never shows it. This is what leaves `i-0c4e` at 09:05:12:

```text
$ python3 sigv4.py request
GET /venue-17.json HTTP/1.1
host: marola-seatmaps.s3.us-east-1.amazonaws.com
x-amz-content-sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
x-amz-date: 20261118T090512Z
x-amz-security-token: IQoJb3JpZ2luX2VjEXAMPLE
authorization: AWS4-HMAC-SHA256
    Credential=ASIAIOSFODNN7EXAMPLE/20261118/us-east-1/s3/aws4_request,
    SignedHeaders=host;x-amz-content-sha256;x-amz-date;x-amz-security-token,
    Signature=4fa02d53da01bcf12f167d2bb4de37a51621e8dbb2f01c7330017dd5c8245a95
```

| Part | What it is |
|---|---|
| `Credential=ASIA...` | the ID of the key, not secret. `ASIA` marks temporary keys, `AKIA` the permanent keys of a user |
| `20261118/us-east-1/s3/aws4_request` | the scope: this signature counts on this day, in this region, for this service |
| `X-Amz-Security-Token` | the session token, often over 1,000 characters in reality. AWS finds the session with it |
| `SignedHeaders` | which headers the signature covers. Changing one of them breaks it |
| `Signature` | 32 bytes, computed from all of the above and the secret key |

The signature is an [HMAC](../../../security/cryptographic-primitives/message-authentication/README.md), a fingerprint of a text that only somebody with the key can make. The program writes the request in one fixed form, hashes it, and signs the hash. AWS has the same secret, does the same, and compares:

```text
$ python3 sigv4.py
--- canonical request
GET
/venue-17.json

host:marola-seatmaps.s3.us-east-1.amazonaws.com
x-amz-content-sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
x-amz-date:20261118T090512Z
x-amz-security-token:IQoJb3JpZ2luX2VjEXAMPLE

host;x-amz-content-sha256;x-amz-date;x-amz-security-token
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
--- string to sign
AWS4-HMAC-SHA256
20261118T090512Z
20261118/us-east-1/s3/aws4_request
9b9b700f9fe292d952c961324e28a6034c8061779c66a66d475d0d10fce52df8
--- signature
venue-17.json               4fa02d53da01bcf12f167d2bb4de37a51621e8dbb2f01c7330017dd5c8245a95
venue-18.json               30cbf8f7308b5c14279a932d2223cac601bcd4a134c7d8d0cc5617f5d11e87ad
signed for another region   58b33cbe51b30197d04d9f9ac3d8265fbca2944000d4cb747dc3e4f5ea251183
```

![The secret key goes through four steps: day, region, service and a fixed word. The result is the signing key. It signs the hash of the request, and out comes the signature](./figures/sign.svg)
*Figure 12: Five fingerprints in a row. Each arrow goes only one way, so nobody gets from a signature back to the secret key.*

The last three lines of the output are the point: another file or another region, and the signature is a different one. The program first signs the example that AWS prints in its manual and stops if the result isn't the same to the last digit [[49]](#r49).

**Why four steps before the signature?** They make a key that's good for one day, one region and one service. A server in Frankfurt that has to check requests for S3 never needs the secret itself. And the derived key can be kept, which saves more than half of the work:

```text
$ python3 sigv4.py bench
derive the signing key, 4 HMACs      7.4 µs
sign one request with a ready key    4.3 µs
```

Four HMACs with a few microseconds each are what's expected from Python, which spends most of the time around the hash and not in it.

- **A signed request ages.** In most cases it must reach AWS within five minutes of its time stamp [[48]](#r48). That's why a machine with a wrong clock is refused everywhere.
- **A signature also fits into a link.** Such a [presigned URL](../../../data-storage/object-storage-features/presigned-urls/README.md) works for whoever has it, for at most seven days, but never longer than the session that signed it [[62]](#r62).
- **The signature isn't the permission.** It answers who, and only after that begins the question whether.

Sources: [[48]](#r48)[[49]](#r49)[[60]](#r60)[[62]](#r62)

<a id="pe-18"></a>
## `PE-18` Policy Evaluation Order
<!-- Policy Evaluation |  | Which policy decides, from explicit deny to implicit deny -->
Everything starts as a no. One never that fits ends it, and after that each kind of paper has its turn. AWS describes the order like this for a request inside one account [[4]](#r4):

```text
request
  |
1 any policy with a matching Deny? ----- yes --> DENY, explicit
  | no
2 RCP of the thing's account ------- no allow --> DENY, implicit
  | allow, or no RCP
3 SCP of the caller's account ------ no allow --> DENY, implicit
  | allow, or no SCP
4 resource policy ---- allows this session or user by name --> ALLOW, done
  | allows the role: step 5 is satisfied. No allow: go on
  | (key policies and trust policies: no allow --> DENY)
5 identity policy ------------------ no allow --> DENY, implicit
  | allow
6 permissions boundary ------------- no allow --> DENY, implicit
  | allow, or no boundary
7 session policy ------------------- no allow --> DENY, implicit
  | allow, or no session policy
ALLOW
```

**Explicit** means that a sentence forbids it. **Implicit** means that no sentence allows it.

[`evaluate.py`](evaluate.py) decides 13 requests this way. The column `expected` was written from the documentation before the first run. The column `simple` is the picture that most people carry around: a matching deny wins, otherwise one allow in an identity or resource policy is enough, and a condition about a missing fact doesn't match.

```text
$ python3 evaluate.py
request                                         expected  decided  simple  decided by
 1 checkout reads a seat map in mar-venues      ALLOW     ALLOW    ALLOW   ident: ReadSeatmaps
 2 the same without the endpoint: no key vpce   DENY      DENY     ALLOW!  res: OnlyOurEndpoint
 3 role report, not named by the bucket         DENY      DENY     ALLOW!  res: no allow, other account
 4 vendor, named by the bucket policy           DENY      DENY     DENY    rcp: OnlyOurOrganization
 5 delete a receipt, bucket names the ROLE      DENY      DENY     ALLOW!  bound: no allow
 6 delete a receipt, bucket names the SESSION   ALLOW     ALLOW    ALLOW   res: DeleteReceipt names the session
 7 account whose only SCP is a deny             DENY      DENY     ALLOW!  scp: no allow
 8 session policy that allows only kms          DENY      DENY     ALLOW!  sess: no allow
 9 decrypt, key policy names checkout           ALLOW     ALLOW    ALLOW   ident: Decrypt
10 decrypt in one account, empty key policy     DENY      DENY     ALLOW!  res: key policy has no allow
11 revoked: session issued 08:40:00             DENY      DENY     DENY    ident: AWSRevokeOlderSessions
12 revoked: session issued 09:43:10             ALLOW     ALLOW    ALLOW   ident: ReadSeatmaps
13 revoked: access key of a user, no issue time ALLOW     ALLOW    ALLOW   ident: ReadSeatmaps
13 requests: evaluator wrong 0, simple picture wrong 6
```

The simple picture is wrong six times, and always in the same direction: **it promises access that AWS refuses.** So the mistake shows as a program that fails, and seldom as a hole.

| Rows | What they show | Where |
|---|---|---|
| 1, 2, 9 | the seat map, the laptop, and the decryption | [One Read](#pe-15) |
| 3, 4 | another role without a yes from the bucket, and the vendor, stopped by the RCP (`OnlyOurEndpoint` would refuse it too, but only the first never is named) | [Cross-Account Access](#po-08), [ceilings](#po-11) |
| 5, 6, 10 | what it changes whom the policy names, and the key that must say yes itself | [Principal Forms](#pe-19) |
| 7 | an account whose only SCP is a deny. Nothing works there any more | [ceilings](#po-11) |
| 8 | a session that was opened with a policy of its own, which can only shrink it | [Kinds of Policies](#po-06) |
| 11, 12, 13 | the revocation, and the kind of key that it doesn't reach | [Session Revocation](#tc-26) |

Sources: [[4]](#r4)

<a id="pe-19"></a>
## `PE-19` Principal Forms
<!-- Policy Evaluation |  | Whom a policy on a thing names decides how much its yes is worth -->
It makes a difference whether Harbor's list says "ward nurses" or "the badge that was handed out at 08:40 to the nurse at bed 4". The second one is so exact that Linden's ceiling isn't asked any more.

| `Principal` in the policy on the thing | Caller in the same account | Caller in another account |
|---|---|---|
| The session, `assumed-role/checkout/i-0c4e` | enough alone. A missing allow in identity policy, boundary or session policy doesn't matter | the caller's side must allow too |
| The role, `role/checkout` | no identity policy needed, but boundary and session policy still limit | the caller's side must allow too |
| `*` with a condition on `aws:PrincipalArn` | boundary and session policy don't limit | the caller's side must allow too |
| The account, `111122223333` or its `:root` | only passes the decision on: an identity policy must allow | the caller's side must allow too |

Rows 5 and 6 of the lab are this table. The boundary of `checkout` contains no `s3:DeleteObject`. The bucket for receipts lies in the same account and allows the deletion. Named as a role, `checkout` is refused by its boundary. Named as a session, it deletes. **A boundary is no wall against a policy that names the session.** Explicit denies always hold, and so do SCPs and RCPs.

- **`:root` isn't the root user.** It means the whole account, whose administrator then decides which of its roles may use the right [[9]](#r9).
- **A deleted role leaves a hole.** AWS stores the inner ID of the role behind the name in a trust policy. Delete `checkout`, create it again with the same name, and the old trust no longer fits. The policy then shows an ID with `AROA` at the front where the name was [[9]](#r9). A new nurse with the old name is a new nurse.

Sources: [[4]](#r4)[[9]](#r9)

<a id="pe-20"></a>
## `PE-20` Condition Keys
<!-- Policy Evaluation |  | How a missing fact turns a deny on, or turns it into nothing -->
What does Osei do if he can't tell through which door somebody came? "Never through the yard window" and "never, unless by the front door" sound alike, and they differ exactly here. AWS's rule: about a fact that's missing, a positive test is false and a negated test is true [[10]](#r10).

| Condition | Fact there and equal | There and different | Fact missing |
|---|---|---|---|
| `StringLike` | true | false | **false** |
| `StringNotLike` | false | true | **true** |
| `StringLikeIfExists` | true | false | **true** |
| `StringNotLikeIfExists` | false | true | **true** |
| `Null: "false"` (the fact must exist) | true | true | false |

Row 2 of the lab is the second line. `checkout` loses its route to the endpoint, the request goes out over the internet, `aws:SourceVpce` is missing, and `OnlyOurEndpoint` fits. Here that's wanted.

- **It isn't wanted for services of AWS that work for you.** They don't come through your endpoint either, and there are two kinds [[3]](#r3). A service that comes under its own name, such as CloudTrail when it writes logs, is exempted with `"BoolIfExists": {"aws:PrincipalIsAWSService": "false"}`. A service that goes on with **your** rights, such as a query tool that reads the bucket for you, isn't: for it that key is false. It needs `"BoolIfExists": {"aws:ViaAWSService": "false"}`.
- **The opposite mistake is silent.** A `Deny` with `StringLike` on a fact that's missing denies nothing, and no error says so. You'll cause it yourself in [Break It](#by-37).
- **`IfExists` rescues no negated deny.** The last column is true with and without it. A deny that should skip requests without the fact needs a second condition, `"Null": {"aws:SourceVpce": "false"}`.
- **`aws:SourceIp` knows only public addresses**, and it's missing for requests through an endpoint [[3]](#r3).

Sources: [[3]](#r3)[[10]](#r10)

<a id="pe-21"></a>
## `PE-21` Policy Propagation
<!-- Policy Evaluation |  | Why a change needs seconds, and why AWS gives no number for it -->
Harbor writes a new never. Until it hangs at every door of every house, a moment passes. A decision can't wait for a call across an ocean, so every region has its own read-only copy of all roles and policies, and one place takes the changes [[11]](#r11).

```mermaid
flowchart TB
    A["put-role-policy"] --> B["Control plane in us-east-1<br/>takes all changes"]
    B --> C["Copy in us-east-1"]
    B --> D["Copy in Frankfurt"]
    B --> E["Copy in Tokyo"]
    F["GET venue-17.json"] --> C
    G["a read in Frankfurt"] --> D
    H["a read in Tokyo"] --> E
```
*Figure 13: Changes go through one place, decisions don't. So a failure in us-east-1 can stop your new policy, but not the check in Tokyo.*

- **AWS documents no time.** It says "[eventual consistency](../../../distributed-systems/base/eventual-consistency/README.md)" and names caches as one cause [[12]](#r12). The only hint stands with the revocation of sessions: the cut-off is set about 30 seconds into the future, to take the delay into account [[2]](#r2).
- **What follows for a pipeline**: create the role, then try the real call in a loop until it works. A fixed `sleep 10` fails on the slow day.
- **How much it carries**: every call to AWS needs this check. In 2011 that was a couple of thousand per second, in 2021 more than 400 million, says AWS [[68]](#r68). In June 2025 its chief of security named 1.2 billion at a conference. That last number comes from journalists who were there [[13]](#r13).

Sources: [[2]](#r2)[[11]](#r11)[[12]](#r12)[[13]](#r13)[[68]](#r68)

<a id="tc-22"></a>
## `TC-22` AssumeRole Response
<!-- Temporary Credentials | Keys with an end | The three strings of a borrowed role, and what an old nursing badge lacks -->
At 09:20 the desk hands out a second badge. This is what it looks like, in the form that the command line prints (the shape is from AWS's manual, the values are the example's):

```json
{"Credentials": {
   "AccessKeyId": "ASIAI44QH8DHBEXAMPLE",
   "SecretAccessKey": "je7MtGbClwBF/2Zp9Utk/h3yCo8nvbEXAMPLEKEY",
   "SessionToken": "AQoDYXdzEPT//////////wEXAMPLEtc764bNrC9SAPBSM22wDOk4x4HIZ8j4FZTwdQW...",
   "Expiration": "2026-11-18T10:20:04Z"},
 "AssumedRoleUser": {
   "AssumedRoleId": "AROA3XFRBF535EXAMPLE:i-0c4e",
   "Arn": "arn:aws:sts::111122223333:assumed-role/report/i-0c4e"}}
```

| Field | Secret? | What it's for |
|---|---|---|
| `AccessKeyId` | no | names the key in every request and in every log. It's a new one, not the `ASIAIOSF...` of `checkout` |
| `SecretAccessKey` | **yes** | signs the requests, is never sent |
| `SessionToken` | yes, but sent each time | tells AWS which session this is. Its length isn't fixed, so don't store it in a field of 255 characters [[14]](#r14) |
| `Expiration` | no | after this moment, no signature with it counts |
| `AssumedRoleId` | no | role ID and session name. In a policy it's `aws:userid`, and it can cut off one single session |

![The back of a star-shaped metal badge with a pin. Engraved are a four-digit number, the name Monica C. Thomson and the year 1930](./figures/nursing-badge.jpg)
*Figure 14: The back of a nursing badge from New Zealand. The engraving gives a number, a name and the year 1930. (The white number at the top was added by the museum.) Photo: Auckland Museum, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Badge,_nursing_%28AM_2001.25.1033-2%29.jpg). Scaled down.*

The old badge has a number, a name and a date of issue, and **no end**. That's the access key of a user. The last field of the answer above is what a century of badges was missing.

**Short sessions are cheap.** 40,000 per hour are 11.1 per second. With 15 minutes instead of 1 hour they become 44.4. If a single account made them all, that would be 44.4 / 600 = 7.4 % of the default quota of STS (**calc**). Even a restart of everything at once is harmless if it's spread: 40,000 / 60 accounts = 667 requests in each, about 1.1 s of quota. Only a single account that asked for all 40,000 itself would need 40,000 / 600 = 67 s. Keys that a service of AWS fetches for your machines don't count at all [[15]](#r15).

**New in December 2026, as a preview**: the service that runs a program can add an identity to the role session. The role still says what's allowed, and the identity says which program or AI agent is wearing the role [[45]](#r45).

Sources: [[14]](#r14)[[15]](#r15)[[45]](#r45)

<a id="tc-23"></a>
## `TC-23` Instance Metadata Credentials (IMDSv2)
<!-- Temporary Credentials |  | How a machine gets its role, and why version 2 asks for a PUT -->
A nurse takes her badge from a cupboard that only staff can reach. A program on an instance has such a cupboard too: the address 169.254.169.254, which answers only the instance itself, and hands out the keys of its role.

```text
PUT /latest/api/token                                    X-aws-ec2-metadata-token-ttl-seconds: 21600
  <- a token, good for 1 s to 6 h, only from this instance
GET /latest/meta-data/iam/security-credentials/checkout  X-aws-ec2-metadata-token: <token>
  <- {"AccessKeyId": "ASIA...", "SecretAccessKey": "...", "Token": "...", "Expiration": "...T14:40:00Z"}
```

In version 1 the second request was enough, without a token. The trouble is a web server that fetches addresses for strangers, for example to show a preview of a link. Ask it for this address, and it reaches into its own cupboard for you. The attack is called [Server-Side Request Forgery](../../../security/web-vulnerabilities/server-side-request-forgery/README.md), and AWS believes that it was used at [Capital One](#rc-33) [[52]](#r52).

- **What version 2 adds**: a `PUT` that most open proxies won't send, a refusal of requests with `X-Forwarded-For`, and a limit on how many network hops the answer with the token survives [[17]](#r17). The limit at launch is 2 if the image is marked `ImdsSupport: v2.0`, otherwise 1. Containers behind a bridge need 2 [[18]](#r18).
- **What it doesn't add**: the keys behind it work from anywhere. New ones appear at least 5 minutes before the old ones end [[19]](#r19).
- **Bind them to the network.** A deny if `aws:SourceVpc` differs from `aws:Ec2InstanceSourceVpc` makes stolen keys useless outside. Its price follows from [Condition Keys](#pe-20): `aws:SourceVpc` exists only for requests through an endpoint [[3]](#r3), so a service without an endpoint is denied as well.
- **Who answers at that address** is a card in the host, see [Virtualization Offload (Nitro)](../../cloud-internals/virtualization-offload/README.md).

Sources: [[3]](#r3)[[17]](#r17)[[18]](#r18)[[19]](#r19)[[52]](#r52)

<a id="tc-24"></a>
## `TC-24` Confused Deputy & External IDs
<!-- Temporary Credentials |  | How a vendor's other customer reaches your account, and what stops it -->
Tom fetched box 7 for the wrong man, and nobody lied to Osei. The vendor of venue data is Tom. It serves many customers from one AWS account, and Marola's role `venue-sync` trusts that account. A role name isn't a secret. So another customer of the vendor types the name of **Marola's** role into the vendor's form.

```mermaid
sequenceDiagram
    autonumber
    participant G as another customer<br/>(Mr. Stone)
    participant V as vendor, 777788889999<br/>(Tom)
    participant T as STS<br/>(Osei)
    G->>V: my role is<br/>Marola's venue-sync
    V->>T: AssumeRole venue-sync
    Note over T: trust policy names<br/>the vendor: yes
    T-->>V: keys for Marola
    V-->>G: here is "your" data
    Note over V,T: with an external ID
    V->>T: AssumeRole venue-sync,<br/>ExternalId stone-91ab
    T--xV: AccessDenied
```
*Figure 15: The vendor has the right and doesn't notice for whom it acts. The external ID tells STS.*

Harbor's customer number 31 is `marola-7f3c` here, Stone's 88 is `stone-91ab`, and box 7 is Marola's venue data:

```json
{"Effect": "Allow", "Action": "sts:AssumeRole", "Principal": {"AWS": "777788889999"},
 "Condition": {"StringEquals": {"sts:ExternalId": "marola-7f3c"}}}
```

- **The vendor chooses it, one per customer, and sends it with every call.** If a customer may type it in, Stone types Marola's.
- **It isn't a secret.** Everybody who may look at the role can read it [[20]](#r20).
- **Vendors get it wrong.** Praetorian tested 90 of them in 2020. 37 % hadn't implemented the external ID correctly, and with another 15 % the form was right, but the program behind it didn't check the value [[58]](#r58). Test it before you sign: enter a made-up ID in the vendor's form. If it's accepted, it doesn't protect you.
- **The same problem inside AWS**: a policy that allows a service such as `cloudtrail.amazonaws.com` allows it on behalf of every customer. Add `aws:SourceArn`, `aws:SourceAccount` or `aws:SourceOrgID` [[21]](#r21).

Sources: [[20]](#r20)[[21]](#r21)[[58]](#r58)

<a id="tc-25"></a>
## `TC-25` PassRole & Privilege Escalation
<!-- Temporary Credentials |  | How harmless permissions add up to an administrator -->
Imagine a nurse who may not enter the archive, but may give any badge to a porter whom she commands. She's as strong as the strongest badge in the cupboard. In AWS, giving a role to a machine or a function is a right of its own, `iam:PassRole`.

| Rights together | The way up | What closes it |
|---|---|---|
| `iam:PassRole` + `ec2:RunInstances` | start a machine with the administrator's role, read its keys | `Resource` with the exact roles |
| `iam:PassRole` + `lambda:CreateFunction` + `lambda:InvokeFunction` | code that runs with that role | the same, plus `iam:PassedToService` |
| `iam:CreatePolicyVersion` | rewrite the policy that you already have | only for the pipeline |
| `iam:AttachRolePolicy` or `iam:PutRolePolicy` on your own role | attach administrator rights | a boundary that may not be removed ([ceilings](#po-11)) |
| `iam:UpdateAssumeRolePolicy` + `sts:AssumeRole` | write yourself into a trust policy | only for the pipeline |

- **It leaves no line in the log.** `PassRole` is a right and not a call. The trace is the call that received the role, for example `CreateFunction` [[22]](#r22).
- **How it goes wrong**: a deployment fails at night, and somebody grants `iam:PassRole` on `*`. From that moment every role in the account that trusts a service belongs to the pipeline.

Sources: [[22]](#r22)[[23]](#r23)

<a id="tc-26"></a>
## `TC-26` Session Revocation
<!-- Temporary Credentials |  | What a stolen session can still do, how to end it, and what each way costs -->
Ruth's copied badge couldn't be called back, and neither can temporary keys: AWS has no command that ends a single one. But rights are looked up at every request, so you can take everything away from them. This is Marola's theft, minute by minute, as `step5.py` in [Build your own](#by-36) decides it:

![Slow motion in nine steps from 08:40 to 10:20. The thief copies the keys, is refused at the seat maps, borrows the role report and reads receipts. After the revocation at 09:41 the honest machine is refused too, and the thief goes on reading with report until 10:20](./figures/theft.svg)
*Figure 16: The revocation hits the honest machine at once and the thief only by half. The borrowed session of `report` lives 39 minutes longer.*

| Time | What happens | Decided by |
|---|---|---|
| 08:40 | `i-0c4e` gets the keys of `checkout`, until 14:40 | |
| 09:12 | the thief copies them, and reads a seat map from a laptop: **refused** | `OnlyOurEndpoint` |
| 09:20 | the thief borrows `report`, until 10:20 | the trust policy names `checkout` |
| 09:21 | the thief reads receipts: **allowed** | `report` may read every bucket of `mar-prod`, from anywhere |
| 09:41 | Marola revokes `checkout`, cut-off 09:41:30 | |
| 09:42 | honest `i-0c4e` reads a seat map: **refused** | `AWSRevokeOlderSessions` |
| 09:42 | the thief goes on reading receipts: **allowed** | nothing was changed on `report` |
| 09:49 | new instances with new keys read seat maps: **allowed** | issued after the cut-off |
| 10:20 | the thief's session of `report` ends: **refused** | its end time |

Without the revocation, the thief could have borrowed `report` again and again until 14:40, and the last of these sessions would have lived until almost 15:40. That's 6 h 28 min after the theft, one hour more than the stolen keys themselves.

**The button "Revoke active sessions"** attaches one policy to the role [[2]](#r2):

```json
{"Version": "2012-10-17", "Statement": [{"Effect": "Deny", "Action": ["*"], "Resource": ["*"],
  "Condition": {"DateLessThan": {"aws:TokenIssueTime": "2026-11-18T09:41:30Z"}}}]}
```

The time lies about 30 seconds after the click. Sessions issued before it are denied, later ones aren't. There's a gap that people forget, row 13 of the lab: the permanent key of a user has no issue time, the fact is missing, `DateLessThan` is false, and the deny does nothing.

**The order that works**:

1. **Close the source.** Take `i-0c4e` off the network. Otherwise the thief fetches new keys after the cut-off.
2. **Cut the way on.** Remove `checkout` from the trust policy of `report`, and of every other role that it borrowed. [CloudTrail](#tc-27) lists them.
3. **Revoke all of these roles**, the first and the borrowed ones. If two roles trust each other, cut the trust first, or a session issued after the first cut-off revives the other role.
4. **Replace the machines** that hold old keys.

**What it costs.** The policy can't tell the thief from your own 12 instances. All of them are refused until they have new keys, and AWS promises these only 5 minutes before the old ones end. That's 14:35.

![Lost orders in thousand dollars over the hours after the revocation. Waiting for new keys climbs to 83,903 dollars at 14:35. Replacing the machines stops at 2,283 dollars after 8 minutes. Refusing one session costs nothing](./figures/revoke.svg)
*Figure 17: The expensive part of a revocation isn't the button. It's not knowing that your own machines wear the same badge. Computed by costs.py.*

| Answer | Orders lost at the average hour (**calc**) |
|---|---|
| Revoke, then wait for new keys | 4 h 54 min × $17,123 = $83,903 |
| Revoke, and replace 12 instances in 8 min | 8 / 60 × $17,123 = $2,283 |
| Deny one session: `StringLike` on `aws:userid` with `AROA...:i-0c4e` | nothing, 11 instances go on |

Take the smallest cut only if you know that one machine was hit. The name of an instance's session is the ID of the instance [[24]](#r24), so its `aws:userid` is known, and new keys of the same machine stay denied as well. If you aren't sure, $2,283 is the price of not having to be.

- **Not everything can be revoked like this.** Service-linked roles can't, and roles made by IAM Identity Center have their own procedure [[2]](#r2).
- **Don't delete the role** as a first reaction, and don't take it out of the instance profile. That can take up to an hour to work [[25]](#r25).

Sources: [[2]](#r2)[[24]](#r24)[[25]](#r25)

<a id="tc-27"></a>
## `TC-27` CloudTrail Records
<!-- Temporary Credentials |  | Which line in the log shows the theft of 09:20, and which reads never appear -->
Osei keeps a book of everybody who came. AWS's book is CloudTrail. This is the entry for the thief's swap at 09:20, shortened (the fields are from AWS's manual [[50]](#r50), the values are the example's):

```json
{"eventTime": "2026-11-18T09:20:04Z", "eventSource": "sts.amazonaws.com", "eventName": "AssumeRole",
 "userIdentity": {"type": "AssumedRole", "principalId": "AROA6QEXAMPLECHECKOUT:i-0c4e",
   "arn": "arn:aws:sts::111122223333:assumed-role/checkout/i-0c4e", "accessKeyId": "ASIAIOSFODNN7EXAMPLE",
   "sessionContext": {"sessionIssuer": {"type": "Role", "userName": "checkout"},
                      "attributes": {"creationDate": "2026-11-18T08:40:00Z"}}},
 "sourceIPAddress": "203.0.113.50",
 "requestParameters": {"roleArn": "arn:aws:iam::111122223333:role/report", "roleSessionName": "i-0c4e"},
 "responseElements": {"credentials": {"accessKeyId": "ASIAI44QH8DHBEXAMPLE", "expiration": "Nov 18, 2026, 10:20:04 AM"}}}
```

| Question | Field |
|---|---|
| Who? | `userIdentity.arn`: the session `i-0c4e` of `checkout` |
| Since when does it hold these keys? | `creationDate`: 08:40 |
| From where? | `sourceIPAddress`: an address that isn't one of Marola's. **That's the theft** |
| Where did it go on? | `roleArn` and the new `accessKeyId`. Search for that ID next, and you have the whole chain |

- **The best alarm costs one line of logic**: the session name is an instance, and the address isn't one of yours.
- **Reads of single objects aren't in the book by default.** `GetObject` is a *data event*, which has to be switched on for a bucket and is paid for [[63]](#r63). Without it, Marola knows at 09:41 that the thief borrowed `report`, and never learns which receipts were read.
- **A borrowing across accounts appears in both**, with the same `sharedEventID` [[50]](#r50).

Sources: [[50]](#r50)[[63]](#r63)

<a id="tc-28"></a>
## `TC-28` Session Length & IAM Outages
<!-- Temporary Credentials |  | How long a badge should live if the desk can fail and a thief can come -->
A badge that ends soon is bad for the thief. It's also bad for Ruth on the day when the desk is closed. Both happen, so the length of a session is a trade.

**The desk was closed.** On October 19 and 20, 2025, during the [outage of DynamoDB](../../../reliability-performance/outage-case-studies/aws-dynamodb-outage/README.md) in us-east-1, STS had errors and delays from 11:51 PM to 1:19 AM, 88 minutes, and again from 8:31 to 9:59 AM. Sign-in with an IAM user failed more often until 1:25 AM [[44]](#r44).

Who stops in 88 minutes without STS? If a program renews its keys only at the end, what's left on them is spread evenly between nothing and the full length. For 6 hours: 88 / 360 = 24 % stop. If it renews at half time, at least half is always left, and a session of 2 × 88 = 176 minutes survives every time.

![Share of programs that stop in 88 minutes without STS, against the length of a session. Renewed at the end it falls slowly, 24 percent at 6 hours. Renewed at half time it reaches zero at 2.93 hours](./figures/session.svg)
*Figure 18: Renewing early helps more than a longer session. Computed by costs.py.*

```text
$ python3 costs.py session
session   programs that stop in 88 min without STS     a stolen key still lives, on average
          renewed at the end   renewed at half time     renewed at the end   at half time
 0.25 h           100 %                  100 %                  0.12 h           0.19 h
 1.00 h           100 %                  100 %                  0.50 h           0.75 h
 2.00 h            73 %                   47 %                  1.00 h           1.50 h
 2.93 h            50 %                    0 %                  1.47 h           2.20 h
 3.00 h            49 %                    0 %                  1.50 h           2.25 h
 6.00 h            24 %                    0 %                  3.00 h           4.50 h
12.00 h            12 %                    0 %                  6.00 h           9.00 h
```

The two right columns are the thief's side: how long a key still lives when it's stolen at a random moment. Compare the rows of 3 and 6 hours. **3 hours, renewed at half time, is better on both sides than 6 hours renewed at the end**: nobody stops instead of 24 %, and the thief has 2.25 hours on average instead of 3. You can choose this only for sessions that you open with `AssumeRole`. The keys that an instance gets have a life that AWS sets, and the maximum session length of the role doesn't change it [[25]](#r25). With one hour, every program stops in such an outage, whatever it does.

| What fails | What still works | What it means for Marola |
|---|---|---|
| changes to IAM, in us-east-1 | every decision in every region, from the local copy | no new role and **no revocation** |
| sign-in to the console | programs with roles | the people who should repair it are outside |
| STS in the region | open sessions, until their end | programs stop one after the other |

- **For people**: one account that's used only in emergencies, outside the single sign-on. In it as few users as possible, each for one person, with a password and a second factor. From there they switch into a role that waits in every other account. It's one of the ways that AWS describes, and it asks for regular tests [[69]](#r69). A user in each of 60 accounts would be 60 badges without an end.
- **An emergency plan must not begin with a change to IAM.** Roles and trust for the failover exist before the outage. AWS gives the same advice [[12]](#r12).

Sources: [[11]](#r11)[[12]](#r12)[[44]](#r44)[[69]](#r69)

<a id="ar-29"></a>
## `AR-29` Unused Permissions
<!-- Access Reviews | From what may to what does | How much of what's granted is ever used, and why nobody complains -->
A nurse whose badge opens too many doors never complains. That's the whole problem: too little access makes a noise, too much is silent. So it grows.

![A hundred squares. Two are colored: used in 2023, about 1,020 permissions. 98 are gray: not used, about 49,980](./figures/unused.svg)
*Figure 19: Of 51,000 permissions granted, 2 % were used. Numbers from Microsoft's report of 2024 [[47]](#r47).*

Microsoft counted across the clouds of its customers: more than 51,000 permissions granted to people and programs in 2023, up from 40,000 in 2022, and 2 % of them used. By hand: 51,000 × 0.02 = 1,020. More than half of the 209 million identities could do **everything** [[47]](#r47). The company sold a product against this, so read it as a direction and not as a law. The direction fits the cases below.

- **The unused 98 % are the thief's part.** `checkout` never deletes anything and never lists buckets. With `s3:*` nobody at Marola would notice a difference, until 09:12.

Sources: [[47]](#r47)

<a id="ar-30"></a>
## `AR-30` Least-Privilege Policy Generation
<!-- Access Reviews |  | Shrinking a role without breaking the yearly job -->
Look into Osei's book, see what a badge really opened, and write a new sheet from that. It works, except for the door that's opened once a year.

| Tool | Looks back | Blind spot |
|---|---|---|
| Last accessed, per service | at least 400 days, in regions that have tracked that long | attempts that were refused count too, `iam:PassRole` never appears |
| Policy generation from CloudTrail | at most 90 days | no data events, such as `s3:GetObject`, and no `iam:PassRole` |
| Analyzer for unused access | set when you create it | costs $0.20 per role or user and month |

A job that runs on one day of the year lies inside a window of 90 days with a chance of 90 / 365 = 25 % (**calc**). Generation alone breaks it in three of four cases. The last 400 days always contain it, but they show management actions only: that the role used S3, and not that it needed `s3:GetObject`.

- **The safe order**: generate a policy, add what the last 400 days show, ask the owners of the yearly jobs which files they read, attach it, and keep the old one ready. Better still, switch on the [data events](#tc-27) before the yearly run. For a role that seems unused, first deny everything with one policy and wait. Deleting comes last, because a deleted role [loses its ID](#pe-19).
- **What Marola pays** for the analyzer: 1,900 × $0.20 = $380 a month.

Sources: [[33]](#r33)[[34]](#r34)[[35]](#r35)

<a id="ar-31"></a>
## `AR-31` Effective Access & Automated Reasoning (Zelkova)
<!-- Access Reviews |  | Who could read this bucket, answered for all requests and not for a sample -->
An auditor asks: who **could** get into the medicine room? Sending 13 visitors to Osei answers for 13 visitors. The number of possible requests has no end, because every condition can take any text. AWS turns the policy into a formula and lets a solver look for a request that breaks the rule.

```text
allowed(request)  =  ( CheckoutReads or VendorReads )  and not  OnlyOurEndpoint
question          =  is there a request with  allowed  and  account(caller) != 111122223333 ?
answer            =  yes, for example account 777788889999 through vpce-0a17c3
```

The answer surprises: the vendor has no such endpoint. But the policy doesn't say so. If somebody used the vendor's keys on a machine inside Marola's network, the bucket policy alone would let them read. A solver finds the case that nobody thought of.

- **The answer is a counterexample or a proof.** "None found" from the solver means that none exists, within the language of policies. "None found" from a scanner means that it didn't try.
- **Where you meet it**: IAM Access Analyzer uses logic to report things that somebody outside can reach [[36]](#r36). AWS described the engine, Zelkova, in 2022, when it answered a billion questions a day [[37]](#r37).
- **What it can't know**: whether the access is wanted, and what happens through a chain. The bucket never names whoever may borrow `checkout`. For that you need a map of who can become whom, and the first questions go to the trust policies.

Sources: [[36]](#r36)[[37]](#r37)

<a id="rc-32"></a>
## `RC-32` Published Access Keys
<!-- Real Cases | What it looked like | How fast a key on GitHub is used, and what AWS does about it -->
**What people saw.** A permanent access key works from anywhere until somebody turns it off, like the old badge without an end. Researchers of Unit 42 published such keys on purpose in 2023, in public code on GitHub, and watched [[42]](#r42).

**What happened inside.** Two programs race for such a key, the attacker's and the provider's:

| Time | What happened |
|---|---|
| 13:30:22 | GitHub had told AWS, and AWS attached its quarantine policy to the user |
| 13:34:15 | the attacker made the first call with the key, 3 min 53 s later |

**The value that decided it.** AWS was first, and it helped: with the quarantine on, the attacker could only look around, starting with the list of regions. Then the researchers took the quarantine off to see more. The attacker's program sent over 400 calls in seven minutes, in one region after the other, and started large machines to mine digital money. The quarantine would have prevented that, they write [[42]](#r42).

It's still a set of nevers and not a revocation. Today's version, `AWSCompromisedKeyQuarantineV3`, denies a list of actions, such as starting instances, creating users and reading objects from S3. What isn't on the list goes on [[43]](#r43).

**What to do**: deactivate the key, then look into CloudTrail for sessions, users and roles that it created. And it only helps where AWS sees the leak. In a private repository, a chat or a container image nobody rings, as the [Uber case](#rc-34) shows.

In the language of the scene: somebody pins a badge to a tree in the park. Osei gets a warning within minutes and bars the doors that matter most. Had the badge been lost in a house where nobody calls him, nobody would have barred anything.

Sources: [[42]](#r42)[[43]](#r43)

<a id="rc-33"></a>
## `RC-33` Capital One, March 2019
<!-- Real Cases |  | How the badge of a firewall opened the storerooms of a bank -->
**What people saw.** On July 17, 2019, a stranger wrote to the bank's address for security reports. Two days later Capital One knew that somebody had read its data [[55]](#r55): applications for credit cards of about 100 million people in the USA and 6 million in Canada, with about 140,000 social security numbers and 80,000 bank account numbers. It had happened on March 22 and 23, four months before [[55]](#r55).

**What happened inside.** The stranger's mail pointed to a file on GitHub. It held three commands and a list of more than 700 folders or buckets, says the criminal complaint [[66]](#r66):

![An attacker outside asks the misconfigured firewall machine. The machine wears a role called ***-WAF-Role. The role may list the names of over 700 folders or buckets, and copy from some of them, where the card applications lie](./figures/capital.svg)
*Figure 20: The hole was in the firewall. The size of the loss was in the role. After the criminal complaint [[66]](#r66).*

| Command | What it did | The check that let it pass |
|---|---|---|
| 1 | made the misconfigured machine give out the keys of its role, `***-WAF-Role` | none, as far as is known. The machine asked in its own cupboard |
| 2 | listed the names of the folders or buckets | the role was allowed to |
| 3 | copied from those that the role could read, nearly 30 GB [[53]](#r53) | the role was allowed to |

**The cause** has two halves. A firewall was set up so that commands from outside reached a machine and ran there. And the role of that machine could list the bank's storage and read the applications in it [[66]](#r66). Without the second half, the first is a small incident.

**The right that nobody needed** stood in the logs. In its normal work the role never lists buckets, the bank told the investigators, and on March 22 it did so several times [[66]](#r66). An alarm for calls outside a role's normal work could have rung that day, four months before the mail.

**What isn't known.** The 700 are the names on the list. How many of them the role could open isn't public: the complaint says "certain" of them, while the case study by researchers at MIT reads it as access to all [[53]](#r53). How the first command got the keys isn't in the complaint either. AWS believes that it was a request to the metadata address by way of the server [[52]](#r52), and the researchers read it the same way.

| Date | What followed |
|---|---|
| July 2019 | Capital One "immediately fixed the issue" [[55]](#r55). The attacker was arrested [[59]](#r59) |
| November 2019 | AWS released [version 2 of the metadata service](#tc-23) [[17]](#r17) |
| 2020 | the banking authority OCC fined the bank $80 million. It named missing risk assessment before the move to the cloud, and an internal audit that didn't see the gaps [[54]](#r54) |
| June 17, 2022 | a jury found the attacker guilty. The data of more than 30 organizations had been taken [[59]](#r59), through firewalls with the same kind of mistake, says the indictment [[51]](#r51) |

**What prevents it**: [version 2 of the metadata service](#tc-23) against the first command, and [a role that contains only what's used](#ar-29) against the other two. The stolen keys were used from addresses on the internet [[66]](#r66), so a deny like `OnlyOurEndpoint` would have made them worthless.

In the language of the scene: somebody asks the doorman through the letter slot for his badge, and he hands it out. The badge of a doorman should open the front door. With this one you could read the signs on 700 storerooms, and it opened the ones with the applications.

Sources: [[17]](#r17)[[51]](#r51)[[52]](#r52)[[53]](#r53)[[54]](#r54)[[55]](#r55)[[59]](#r59)[[66]](#r66)

<a id="rc-34"></a>
## `RC-34` Uber, October 2016
<!-- Real Cases |  | How a key without an end, kept in private code, opened a company's storage -->
**What people saw.** Nothing, for a year. On November 14, 2016, an attacker wrote to Uber, claimed to have its databases, and asked for a six-figure sum. Uber paid $100,000 through its program for honest finders. The public heard of it on November 21, 2017, a year later. The US authority FTC was investigating the security of this very storage at the time, and heard of it only in that same month [[56]](#r56).

**What happened inside**, as the FTC describes it:

```mermaid
flowchart LR
    A["Passwords from<br/>other companies' leaks"] --> B["Engineers' own<br/>GitHub accounts,<br/>no second factor"]
    B --> C["Uber's private code"]
    C --> D["AWS access key<br/>in plain text"]
    D --> E["16 files from S3,<br/>backups, unencrypted"]
```
*Figure 21: Five steps, and not one lock was broken. Every step used something that was valid. After the FTC's complaint [[56]](#r56).*

The files held 25.6 million names with email addresses, 22.1 million names with phone numbers, and 607,000 names with the numbers of driver's licenses. The copying ran from October 13 to November 15, 2016 (so by the FTC's dates it ended a day after the letter arrived).

**The cause** was a badge without an end that lay in a drawer. A session key copied from that code would have stopped working within hours. This permanent key still worked. And it wasn't the first time: in 2014 an intruder had used a key that an engineer had posted **publicly** on GitHub, and that key had full rights over everything in the storage.

**What was changed.** In 2018 the FTC widened its settlement: Uber has to hand over the reports of all outside audits of its privacy program, and can be fined if it doesn't report certain later incidents [[64]](#r64).

**What prevents it**: [roles instead of keys](#po-07) for programs, and a [secrets manager](../../../security/cryptography-in-practice/secrets-management/README.md) for the rest. "The repository is private" is no protection, because its door is somebody's password.

In the language of the scene: a badge without an end lay in a locked drawer, and the key of the drawer was the same as the one to an employee's garden shed.

Sources: [[56]](#r56)[[64]](#r64)

<a id="rc-35"></a>
## `RC-35` BeyondTrust, December 2024
<!-- Real Cases |  | How one key led from a vendor's account into another, and to 17 customers -->
**What people saw.** BeyondTrust sells software with which a company's helpers log in to its computers from afar. On December 5, 2024, it confirmed that somebody had reset passwords in the installations of customers. 17 were affected [[57]](#r57).

![An attacker gets into an online asset in AWS account 1 through a hole in a third party's app, finds an API key, and with it opens Remote Support in AWS account 2, where the passwords of 17 customers are reset](./figures/beyond.svg)
*Figure 22: Two accounts are a border only as long as no key for one lies in the other.*

**What happened inside.** The attacker used an unknown hole in an application of a third party and reached "an online asset in a BeyondTrust AWS account". There they obtained an [API key](../../../security/authentication/api-keys/README.md) for the infrastructure. It worked against a **separate** AWS account, the one that ran the product.

| Date | What happened |
|---|---|
| December 5, 2024 | strange behavior confirmed, key revoked, affected installations quarantined |
| December 8 | first public notice |
| December 13 to 16 | two holes in the product itself found, the hosted installations patched |
| January 17, 2025 | investigation closed, no further access found since early December |

**The cause** was one key that was enough. The report calls it an infrastructure API key for Remote Support. Whether it was a key of AWS or of the product itself, which rights it had, and whether it was tied to a network isn't in it, so those are not public.

**What prevents it** follows from what the key was. If it was a key of AWS: a role with an end instead, and [a condition on the network](#pe-20), so that it's worth nothing from outside. If it was the product's own: the same two things, an end and a fixed place of use, built into the product. In both cases, a border between two accounts helps only against somebody who has to cross it without a valid badge.

In the language of the scene: the courier's own office was robbed, and in the drawer lay a badge for his customers' houses. For you as a customer the question is what your vendor's badge opens, and [on whose word](#tc-24).

Sources: [[57]](#r57)

# Build your own
Osei as a program that you type yourself, first with one sheet, then with two houses, stolen badges and the courier.

<a id="by-36"></a>
## `BY-36` A Policy Engine in Six Steps
<!-- Build Your Own | Osei in Python | From 15 lines that know one list to a theft that you can replay -->
You need Python 3.9 or later. Save the files as `step1.py` to `step6.py` in one folder. Each step imports the one before and adds one idea.

**Step 1: a pile of sheets.** The guard compares the request with each sheet. The last line is the most important one: whoever finds nothing says no.

```python
# Osei in 15 lines: a pile of sheets, one request, and "no" if no sheet fits
SHEETS = [
    {"Sid": "NursesFetch",  "Effect": "Allow", "Principal": "ward-nurse", "Action": "fetch",  "Resource": "morphine"},
    {"Sid": "NursesReturn", "Effect": "Allow", "Principal": "ward-nurse", "Action": "return", "Resource": "morphine"},
]

def decide(request, sheets):
    for sheet in sheets:
        if all(sheet[k] == request[k] for k in ("Principal", "Action", "Resource")):
            return "yes, " + sheet["Sid"]
    return "no, nobody said yes"

if __name__ == "__main__":
    for who, do, what in [("ward-nurse", "fetch", "morphine"), ("ward-nurse", "fetch", "insulin"), ("Ruth", "fetch", "morphine")]:
        print(f"{who:11}{do:7}{what:10}->", decide({"Principal": who, "Action": do, "Resource": what}, SHEETS))
```

```text
$ python3 step1.py
ward-nurse fetch  morphine  -> yes, NursesFetch
ward-nurse fetch  insulin   -> no, nobody said yes
Ruth       fetch  morphine  -> no, nobody said yes
```

The third visitor is Ruth without her badge. Osei knows no Ruth.

**Step 2: never and star.** All nevers are read before the first yes. That's why the order of the sheets doesn't matter, and the output shows it: the pile was turned over, and nothing changed.

```python
# New: a "never" beats every "yes", and * stands for any text
from fnmatch import fnmatchcase as like            # like("medicine/morphine", "medicine/*") is True

def matches(sheet, request):                       # a field that the sheet doesn't have fits everything
    return all(like(request[k], sheet.get(k, "*")) for k in ("Principal", "Action", "Resource"))

def find(effect, request, sheets, matches=matches):
    return next((s["Sid"] for s in sheets if s["Effect"] == effect and matches(s, request)), None)

def decide(request, sheets, matches=matches):
    never = find("Deny", request, sheets, matches)
    if never: return "no, never: " + never
    yes = find("Allow", request, sheets, matches)
    return "yes, " + yes if yes else "no, nobody said yes"

SHEETS = [
    {"Sid": "NursesFetch", "Effect": "Allow", "Principal": "ward-nurse", "Action": "fetch", "Resource": "medicine/*"},
    {"Sid": "NoTrials",    "Effect": "Deny",  "Action": "*", "Resource": "medicine/trial-*"},
]

if __name__ == "__main__":
    for what in ("medicine/morphine", "medicine/trial-7", "files/room-12"):
        request = {"Principal": "ward-nurse", "Action": "fetch", "Resource": what}
        print(f"{what:18}->", decide(request, SHEETS), "| pile turned over:", decide(request, SHEETS[::-1]))
```

```text
$ python3 step2.py
medicine/morphine -> yes, NursesFetch | pile turned over: yes, NursesFetch
medicine/trial-7  -> no, never: NoTrials | pile turned over: no, never: NoTrials
files/room-12     -> no, nobody said yes | pile turned over: no, nobody said yes
```

**Step 3: conditions.** A request now carries facts. Look at the four tests, and there at `have is None`: that's the whole secret of [Condition Keys](#pe-20).

```python
# New: conditions about facts of the request, and what happens when a fact is missing
import step2
from fnmatch import fnmatchcase as like

TESTS = {
    "StringLike":    lambda have, want: have is not None and like(have, want),
    "StringNotLike": lambda have, want: have is None or not like(have, want),       # missing fact: true
    "DateLessThan":  lambda have, want: have is not None and have < want,
    "Null":          lambda have, want: (have is None) == (want == "true"),
}

def matches(sheet, request):
    if not step2.matches(sheet, request): return False
    for test, pairs in sheet.get("Condition", {}).items():      # every condition must hold
        holds = TESTS[test]
        if not all(holds(request["facts"].get(key), want) for key, want in pairs.items()): return False
    return True

def decide(request, sheets):
    return step2.decide(request, sheets, matches)

SHEETS = [
    {"Sid": "NursesFetch", "Effect": "Allow", "Principal": "ward-nurse", "Action": "fetch", "Resource": "medicine/*"},
    {"Sid": "OnlyTheFrontDoor", "Effect": "Deny", "Condition": {"StringNotLike": {"door": "front"}}},
]

if __name__ == "__main__":
    for facts in ({"door": "front"}, {"door": "yard window"}, {}):
        request = {"Principal": "ward-nurse", "Action": "fetch", "Resource": "medicine/morphine", "facts": facts}
        print(f"{str(facts):25}->", decide(request, SHEETS))
```

```text
$ python3 step3.py
{'door': 'front'}        -> yes, NursesFetch
{'door': 'yard window'}  -> no, never: OnlyTheFrontDoor
{}                       -> no, never: OnlyTheFrontDoor
```

The last line is a request that doesn't say which door. The never has a negated test, so it fits, and the answer is no.

**Step 4: two houses.** From here on the names are Marola's. New is the middle of `decide`: across accounts both must say yes, at home one is enough, and keys and roles always need their own list. After that come the ceilings.

```python
# New: the policies lie in two houses. From here on with the names of the ticket shop
from step2 import find
from step3 import matches

PROD, VENUES = "111122223333", "444455556666"                  # account numbers: Linden Clinic, Harbor Hospital
CHECKOUT = PROD + ":role/checkout"
POLICIES = {
    "resource": [{"Sid": "CheckoutReads", "Effect": "Allow", "Principal": CHECKOUT, "Action": "s3:GetObject", "Resource": "seatmaps/*"},
                 {"Sid": "OnlyOurEndpoint", "Effect": "Deny", "Action": "s3:*", "Condition": {"StringNotLike": {"aws:SourceVpce": "vpce-0a17*"}}}],
    "identity": [{"Sid": "ReadSeatmaps", "Effect": "Allow", "Action": "s3:GetObject", "Resource": "seatmaps/*"}],
    "boundary": [{"Sid": "AppCeiling", "Effect": "Allow", "Action": "s3:Get*"}, {"Sid": "AppCeiling", "Effect": "Allow", "Action": "sts:AssumeRole"}],
}

def decide(request, policies):
    says = lambda effect, kind: find(effect, request, policies.get(kind) or [], matches)
    for kind in policies:                                       # 1. one "never" anywhere ends it
        if says("Deny", kind): return f"no, never: {says('Deny', kind)} ({kind})"
    gives = [says("Allow", "resource"), says("Allow", "identity")]
    across = request["Principal"].split(":")[0] != request["owner"]
    strict = request["Action"].startswith(("kms:", "sts:AssumeRole"))      # keys and roles: their own list must say yes
    if across: enough = all(gives)                              # 2. two houses: both must say yes
    elif strict: enough = gives[0]                              #    a key or a role: its own list must
    else: enough = any(gives)                                   #    one house: one yes is enough
    if not enough:
        return "no, no yes from: " + " or ".join(k for k, g in zip(("resource", "identity"), gives) if not g)
    for ceiling in ("scp", "rcp", "boundary", "session"):       # 3. every ceiling that exists must contain it
        if ceiling in policies and not says("Allow", ceiling): return "no, above the ceiling: " + ceiling
    return "yes, " + " + ".join(g for g in gives if g)

def request(do="s3:GetObject", what="seatmaps/venue-17.json", who=CHECKOUT, owner=VENUES, **facts):
    facts = {"aws:SourceVpce": "vpce-0a17c3", "aws:TokenIssueTime": None, **{k.replace("_", ":"): v for k, v in facts.items()}}
    return {"Principal": who, "Action": do, "Resource": what, "owner": owner, "facts": facts}

if __name__ == "__main__":
    print("checkout reads a seat map     ", decide(request(), POLICIES))
    print("the same from a laptop        ", decide(request(aws_SourceVpce=None), POLICIES))
    print("Linden's sheet is missing     ", decide(request(), {**POLICIES, "identity": []}))
    print("Harbor's list is missing      ", decide(request(), {**POLICIES, "resource": []}))
    wide = {**POLICIES, "resource": POLICIES["resource"][1:] + [{"Sid": "All", "Effect": "Allow"}], "identity": [{"Sid": "All", "Effect": "Allow"}]}
    print("both say yes to a deletion    ", decide(request("s3:DeleteObject"), wide))
    print("no list, but in the same house", decide(request(owner=PROD), {**POLICIES, "resource": []}))
```

```text
$ python3 step4.py
checkout reads a seat map      yes, CheckoutReads + ReadSeatmaps
the same from a laptop         no, never: OnlyOurEndpoint (resource)
Linden's sheet is missing      no, no yes from: identity
Harbor's list is missing       no, no yes from: resource
both say yes to a deletion     no, above the ceiling: boundary
no list, but in the same house yes, ReadSeatmaps
```

Lines 3 and 4 miss one yes each and fail. Line 5 has both yeses for a deletion and fails at the ceiling. The last line is in the same house, and one yes is enough.

The engine leaves out one rule, to stay short: a policy that names the exact session passes the ceiling of its own account. [`evaluate.py`](evaluate.py) has it ([Principal Forms](#pe-19)).

**Step 5: badges with an end.** `lend` makes a session, `call` asks whether it's still alive before anything else, and `assume` swaps one for another. The rest is the morning of the theft.

```python
# New: roles that are borrowed for a time, and the morning on which a session is stolen
from step4 import CHECKOUT, PROD, POLICIES, decide, request

REPORT = PROD + ":role/report"
ROLES = {CHECKOUT: POLICIES["identity"] + [{"Sid": "MayBorrowReport", "Effect": "Allow", "Action": "sts:AssumeRole"}],
         REPORT: [{"Sid": "ReadAllOfProd", "Effect": "Allow", "Action": "s3:GetObject", "Resource": "receipts/*"}]}
TRUST = {REPORT: [{"Sid": "TrustsCheckout", "Effect": "Allow", "Principal": CHECKOUT, "Action": "sts:AssumeRole"}]}

def clock(text): return int(text[:2]) * 60 + int(text[3:5])    # "09:20" is minute 560
def hhmm(minute): return f"{minute // 60:02}:{minute % 60:02}"

def lend(role, now, minutes): return {"role": role, "issued": now, "ends": hhmm(clock(now) + minutes)}

def call(session, now, do="s3:GetObject", what="seatmaps/venue-17.json", lists=None, **facts):
    if now >= session["ends"]: return "no, the session ended at " + session["ends"]
    ask = request(do, what, session["role"], aws_TokenIssueTime=session["issued"], **facts)
    if lists is not None: ask["owner"] = PROD                  # receipts and roles lie at home, in mar-prod
    resource = POLICIES["resource"] if lists is None else lists
    return decide(ask, {"resource": resource, "identity": ROLES[session["role"]]})

def assume(session, role, now):                                 # a role that borrows a role gets 1 h at most
    answer = call(session, now, "sts:AssumeRole", role, TRUST[role])
    return lend(role, now, 60) if answer.startswith("yes") else answer

def revoke(role, before):
    ROLES[role] = ROLES[role] + [{"Sid": "AWSRevokeOlderSessions", "Effect": "Deny",
                                  "Condition": {"DateLessThan": {"aws:TokenIssueTime": before}}}]

if __name__ == "__main__":
    say = lambda now, what, answer: print(f"{now}  {what:46}{answer}")
    keys = lend(CHECKOUT, "08:40", 360)
    say("08:40", "i-0c4e gets keys for checkout", "until " + keys["ends"])
    say("09:12", "thief, laptop: read a seat map", call(keys, "09:12", aws_SourceVpce=None))
    chained = assume(keys, REPORT, "09:20")
    say("09:20", "thief: borrow the role report", "until " + chained["ends"])
    say("09:21", "thief, as report: read a receipt", call(chained, "09:21", what="receipts/7001.pdf", lists=[], aws_SourceVpce=None))
    revoke(CHECKOUT, "09:41:30")
    say("09:41", "Marola revokes checkout, cut-off 09:41:30", "")
    say("09:42", "thief: borrow report once more", assume(keys, REPORT, "09:42"))
    say("09:42", "honest i-0c4e: read a seat map", call(keys, "09:42"))
    say("09:42", "thief, as report: read a receipt", call(chained, "09:42", what="receipts/7001.pdf", lists=[], aws_SourceVpce=None))
    say("09:49", "new instance, keys of 09:45: read a seat map", call(lend(CHECKOUT, "09:45", 360), "09:49"))
    say("10:20", "thief, as report: read a receipt", call(chained, "10:20", what="receipts/7001.pdf", lists=[], aws_SourceVpce=None))
```

```text
$ python3 step5.py
08:40  i-0c4e gets keys for checkout                 until 14:40
09:12  thief, laptop: read a seat map                no, never: OnlyOurEndpoint (resource)
09:20  thief: borrow the role report                 until 10:20
09:21  thief, as report: read a receipt              yes, ReadAllOfProd
09:41  Marola revokes checkout, cut-off 09:41:30
09:42  thief: borrow report once more                no, never: AWSRevokeOlderSessions (identity)
09:42  honest i-0c4e: read a seat map                no, never: AWSRevokeOlderSessions (identity)
09:42  thief, as report: read a receipt              yes, ReadAllOfProd
09:49  new instance, keys of 09:45: read a seat map  yes, CheckoutReads + ReadSeatmaps
10:20  thief, as report: read a receipt              no, the session ended at 10:20
```

This is the table of [Session Revocation](#tc-26). The two lines at 09:42 that hurt are the honest machine with its "no" and the thief with his "yes".

**Step 6: the courier.** The vendor's program adds the number from its own customer file. Mr. Stone's file says `stone-91ab`, and there's nothing that he can do about it.

```python
# New: the courier. A vendor with two customers borrows a role of ours, without and with a customer number
from step4 import decide, request

VENDOR, SYNC = "777788889999", "111122223333:role/venue-sync"
WITHOUT = [{"Sid": "VendorMaySync", "Effect": "Allow", "Principal": VENDOR + ":*", "Action": "sts:AssumeRole"}]
WITH = [{**WITHOUT[0], "Condition": {"StringLike": {"sts:ExternalId": "marola-7f3c"}}}]
VENDORS_OWN = [{"Sid": "BorrowCustomerRoles", "Effect": "Allow", "Action": "sts:AssumeRole"}]

CUSTOMERS = {"marola": {"number": "marola-7f3c", "role": SYNC},
             "stone":  {"number": "stone-91ab",  "role": SYNC}}         # Mr. Stone typed in Marola's role

def vendor_syncs(customer, trust):                              # the vendor adds the number, not the customer
    c = CUSTOMERS[customer]
    ask = request("sts:AssumeRole", c["role"], VENDOR + ":role/sync", owner="111122223333", sts_ExternalId=c["number"])
    return decide(ask, {"resource": trust, "identity": VENDORS_OWN})

if __name__ == "__main__":
    for name, trust in (("without", WITHOUT), ("with", WITH)):
        for customer in CUSTOMERS:
            print(f"{name:8}number, order of {customer:7}->", vendor_syncs(customer, trust))
```

```text
$ python3 step6.py
without number, order of marola -> yes, VendorMaySync + BorrowCustomerRoles
without number, order of stone  -> yes, VendorMaySync + BorrowCustomerRoles
with    number, order of marola -> yes, VendorMaySync + BorrowCustomerRoles
with    number, order of stone  -> no, no yes from: resource
```

<a id="by-37"></a>
## `BY-37` Break It
<!-- Build Your Own |  | One word in a never, and requests without the fact pass -->
You now cause the silent mistake of [Condition Keys](#pe-20). Somebody rewrites the never of the bucket. Instead of "never, unless through our endpoint" it says "never through **their** endpoint". It's tested with their endpoint, and it's refused. Everybody is happy.

```python
# Break it: one word in a "never" decides whether a missing fact is refused or waved through
import copy
from step4 import POLICIES, decide, request

broken = copy.deepcopy(POLICIES)
broken["resource"][1]["Condition"] = {"StringLike": {"aws:SourceVpce": "vpce-9999*"}}      # "never through THAT endpoint"
for name, policies in (("StringNotLike ours", POLICIES), ("StringLike theirs", broken)):
    for path, vpce in (("our endpoint", "vpce-0a17c3"), ("their endpoint", "vpce-9999d1"), ("no endpoint", None)):
        print(f"{name:20}{path:16}->", decide(request(aws_SourceVpce=vpce), policies))
```

```text
$ python3 break.py
StringNotLike ours  our endpoint    -> yes, CheckoutReads + ReadSeatmaps
StringNotLike ours  their endpoint  -> no, never: OnlyOurEndpoint (resource)
StringNotLike ours  no endpoint     -> no, never: OnlyOurEndpoint (resource)
StringLike theirs   our endpoint    -> yes, CheckoutReads + ReadSeatmaps
StringLike theirs   their endpoint  -> no, never: OnlyOurEndpoint (resource)
StringLike theirs   no endpoint     -> yes, CheckoutReads + ReadSeatmaps
```

The last line is the hole. A laptop on the open internet has no endpoint at all, the fact is missing, `StringLike` is false, and the never doesn't fit. **A never that lists the bad ways forgets the one that has no name.** List the good ways and negate.

<a id="by-38"></a>
## `BY-38` Exercises
<!-- Build Your Own |  | Four tasks from one sheet to a search over all callers -->
**1. Easy.** Nurses may fetch everything in `medicine/`, except what lies in `medicine/locked/`. Write the sheets for step 2.

<details><summary>Answer</summary>

Two sheets: a wide yes and a narrow never. The other way around, a list of everything that's allowed, would have to be changed with every new medicine.

```python
# Nurses may fetch everything except what stands in the cabinet "locked"
from step2 import decide
SHEETS = [{"Sid": "NursesFetch", "Effect": "Allow", "Principal": "ward-nurse", "Action": "fetch", "Resource": "medicine/*"},
          {"Sid": "NotTheLockedOnes", "Effect": "Deny", "Principal": "ward-nurse", "Resource": "medicine/locked/*"}]
for what in ("medicine/aspirin", "medicine/locked/morphine"):
    print(what, "->", decide({"Principal": "ward-nurse", "Action": "fetch", "Resource": what}, SHEETS))
```

```text
$ python3 answer1.py
medicine/aspirin -> yes, NursesFetch
medicine/locked/morphine -> no, never: NotTheLockedOnes
```

</details>

**2. Medium.** A query tool of AWS reads the bucket for you, with your rights, and comes without an endpoint. Change the never of step 4 so that it refuses foreign endpoints and skips requests without one. What did you give up?

<details><summary>Answer</summary>

Two conditions in one statement must both be true. `Null` with `"false"` means "the fact exists".

```python
# A "never" that skips requests without the fact: both conditions must hold
import copy
from step4 import POLICIES, decide, request
mine = copy.deepcopy(POLICIES)
mine["resource"][1]["Condition"]["Null"] = {"aws:SourceVpce": "false"}                     # the fact must be there
for path, vpce in (("our endpoint", "vpce-0a17c3"), ("their endpoint", "vpce-9999d1"), ("no endpoint", None)):
    print(f"{path:16}->", decide(request(aws_SourceVpce=vpce), mine))
```

```text
$ python3 answer2.py
our endpoint    -> yes, CheckoutReads + ReadSeatmaps
their endpoint  -> no, never: OnlyOurEndpoint (resource)
no endpoint     -> yes, CheckoutReads + ReadSeatmaps
```

You gave up the protection against the laptop: it has no endpoint either. Better exempt only the services that go on with your rights, with a second condition on `aws:ViaAWSService` instead of `Null`.

</details>

**3. Medium.** In step 5 the thief reads receipts until 10:20. Which two changes at 09:41 would have ended it, and why isn't one enough?

<details><summary>Answer</summary>

Revoke `report` as well. That ends the open session. But the thief could borrow `report` again with any fresh keys of `checkout`, so the trust has to go too.

```python
# Cut the way on: take checkout out of report's trust policy, then revoke both roles
import step5 as s
keys = s.lend(s.CHECKOUT, "08:40", 360)
chained = s.assume(keys, s.REPORT, "09:20")
s.TRUST[s.REPORT] = []                                          # 1. nobody may borrow report any more
s.revoke(s.CHECKOUT, "09:41:30"); s.revoke(s.REPORT, "09:41:30")      # 2. and what was lent is worth nothing
print("09:42 checkout reads a seat map ->", s.call(keys, "09:42"))
print("09:42 report reads a receipt    ->", s.call(chained, "09:42", what="receipts/7001.pdf", lists=[]))
fresh = s.lend(s.CHECKOUT, "09:45", 360)
print("09:50 new keys borrow report    ->", s.assume(fresh, s.REPORT, "09:50"))
```

```text
$ python3 answer3.py
09:42 checkout reads a seat map -> no, never: AWSRevokeOlderSessions (identity)
09:42 report reads a receipt    -> no, never: AWSRevokeOlderSessions (identity)
09:50 new keys borrow report    -> no, no yes from: resource
```

The third line is the price: the honest `checkout` can't borrow `report` any more either, until somebody restores the trust.

</details>

**4. Hard.** The bucket policy of [Policy Statement](#po-05) also allows the vendor. Write a program that lists everybody who can read a seat map, whatever their own account allows. Is the vendor among them? What has to change if it should be?

<details><summary>Answer</summary>

Give every caller a yes at home, because you don't control other accounts. Then try each caller through each door that this caller can have.

```python
# Who can read the seat maps? Try every caller through every door that caller can have, instead of one request
from copy import deepcopy
from step4 import POLICIES, decide, request
VENDOR, MINE = "777788889999", {"identity": [{"Sid": "MyOwnSheet", "Effect": "Allow"}]}      # each house says yes to its own
DOORS = {"111122223333:role/checkout": ["vpce-0a17c3", None], "111122223333:role/report": ["vpce-0a17c3", None],
         VENDOR + ":role/sync": ["vpce-5e11d0", None]}          # the vendor has an endpoint of its own
as_is = POLICIES["resource"] + [{"Sid": "VendorReads", "Effect": "Allow", "Principal": VENDOR + ":*",
                                 "Action": "s3:GetObject", "Resource": "seatmaps/*"}]
excepted = deepcopy(as_is)                                      # the never now needs both: a foreign door AND a foreign house
excepted[1]["Condition"]["StringNotLike"]["aws:PrincipalAccount"] = VENDOR
for name, bucket in (("as it stands", as_is), ("vendor excepted", excepted)):
    for who, doors in DOORS.items():
        for door in doors:
            ask = request(who=who, aws_SourceVpce=door, aws_PrincipalAccount=who.split(":")[0])
            answer = decide(ask, {"resource": bucket, **MINE})
            if answer.startswith("yes"): print(f"{name:16}{who} through {door} -> {answer}")
```

```text
$ python3 answer4.py
as it stands    111122223333:role/checkout through vpce-0a17c3 -> yes, CheckoutReads + MyOwnSheet
vendor excepted 111122223333:role/checkout through vpce-0a17c3 -> yes, CheckoutReads + MyOwnSheet
vendor excepted 777788889999:role/sync through vpce-5e11d0 -> yes, VendorReads + MyOwnSheet
vendor excepted 777788889999:role/sync through None -> yes, VendorReads + MyOwnSheet
```

As it stands, only `checkout` gets in, through its own door. The vendor has its yes, `VendorReads`, and the never beats it. With the vendor's account excepted from the never, the vendor reads through any door. `report` is missing both times: no list names it. At Marola the RCP would need the same exception, and this program doesn't know RCPs unless you hand it one.

This is a search over six cases. [Zelkova](#ar-31) asks the same question for all cases that can exist.

</details>

The other programs of this page are [`evaluate.py`](evaluate.py) (13 requests), [`sigv4.py`](sigv4.py) (a signature, and `bench` for its cost) and [`costs.py`](costs.py) (`revoke`, `session`, `size`).

# Reference
Mistakes, sums, words and sources, to look things up.

<a id="rf-39"></a>
## `RF-39` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right and aren't -->
| What people say | What's true |
|---|---|
| "One allow is enough" | Only inside one account, and only under every ceiling. Across accounts it takes one on each side |
| "Our SCP allows S3, so the team has access" | An SCP gives nothing. It's a ceiling |
| "We revoked the session" | You denied it on one role. Sessions that it borrowed from other roles go on until their end |
| "The key is in a private repository" | Whoever has an engineer's password has the key |
| "The external ID has to stay secret" | It has to be chosen by the vendor. That's what protects |
| "The deny is tested, it works" | Test it with the fact missing, too |
| "`IfExists` makes a deny safe for requests without the key" | Not a negated one. It's true for a missing key with and without `IfExists` |
| "`:root` in a policy means the root user" | It means the whole account |
| "Temporary keys can't be misused" | Until they end, from anywhere, unless a condition ties them to a network |

<a id="rf-40"></a>
## `RF-40` Formulas
<!-- Reference |  | The sums of this page, to put your own numbers in -->
| Question | Formula | With Marola's numbers |
|---|---|---|
| Orders lost by a revocation | hours until new keys × revenue per hour | 4.9 × $17,123 = $83,903 |
| Longest use of stolen session keys | end of the session − time of the theft | 14:40 − 09:12 = 5 h 28 min |
| The same, if the role may borrow another one | end of the session + 1 h − time of the theft | 15:40 − 09:12 = 6 h 28 min |
| Programs that stop, renewed at the end | outage / length of the session | 88 / 360 = 24 % |
| Shortest session that survives, renewed at half time | 2 × outage | 2 × 88 = 176 min |
| Requests to STS | sessions opened per hour / 3,600 s | 40,000 / 3,600 s = 11.1 per second |
| Chance that a yearly job is in the window | window / 365 | 90 / 365 = 25 % |
| Length of a policy with n buckets | frame + n × characters per bucket | 112 + 71 × 84 = 6,076 |

<a id="rf-41"></a>
## `RF-41` Glossary
<!-- Reference |  | Terms with an everyday image -->
| Term | Meaning | Everyday image |
|---|---|---|
| Principal | whoever signed the request, a session most of the time | the person at the counter |
| Role | an identity without a password, with a list of who may borrow it | a uniform in a locker |
| Trust policy | the list on the role: who may borrow it | the name plate on the locker |
| Session | role plus name plus end time | the uniform with today's badge |
| Identity policy | what the caller may do | the job description |
| Resource policy | who may use this thing | the guest list at the door |
| Permissions boundary | the ceiling of one role | a speed limiter in one car |
| SCP | the ceiling for all callers of an account | the speed limit of the country |
| RCP | the ceiling for all things of an account, for any caller | the rules of the building, for guests as well |
| Explicit deny | a matching statement with `Deny` | a ban |
| Implicit deny | nobody allowed it | not on the list |
| Role chaining | a session that borrows the next role | a borrowed badge that borrows another badge |
| Confused deputy | a program with rights that acts for the wrong person | a porter who carries out any suitcase you point at |
| SigV4 | the way AWS requests are signed | a seal that only the owner of the ring can make |

<a id="rf-42"></a>
## `RF-42` Sources
<!-- Reference |  | Where every number comes from -->
All pages of AWS, Google and Microsoft were opened on December 22 and 23, 2026. They carry no version.

| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS, "Processing the request context", *IAM User Guide* [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-reqcontext.html) | `read` |
| <a id="r2"></a>2 | AWS, "Revoke IAM role temporary security credentials" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html) | `read` |
| <a id="r3"></a>3 | AWS, "AWS global condition context keys" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html) | `read` |
| <a id="r4"></a>4 | AWS, "How AWS enforcement code logic evaluates requests to allow or deny access" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html) | `read` |
| <a id="r5"></a>5 | AWS, "Troubleshoot access denied error messages" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_access-denied.html) | `read` |
| <a id="r6"></a>6 | AWS, "Troubleshoot access denied (403 Forbidden) errors in Amazon S3" [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshoot-403-errors.html) | `read` |
| <a id="r7"></a>7 | AWS, "Cross-account policy evaluation logic" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic-cross-account.html) | `read` |
| <a id="r8"></a>8 | AWS, "Setting default server-side encryption behavior for Amazon S3 buckets" [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html) | `read` |
| <a id="r9"></a>9 | AWS, "AWS JSON policy elements: Principal" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html) | `read` |
| <a id="r10"></a>10 | AWS, "IAM JSON policy elements: Condition operators" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html) | `read` |
| <a id="r11"></a>11 | AWS, "Resilience in AWS Identity and Access Management" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/disaster-recovery-resiliency.html) | `read` |
| <a id="r12"></a>12 | AWS, "Troubleshoot IAM" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot.html) | `read` |
| <a id="r13"></a>13 | IT Brew, "How AWS IAM stays busy behind the scenes", June 2025 [link](https://itbrew.com/stories/2025/06/25/how-aws-iam-stays-busy-behind-the-scenes) | `read` |
| <a id="r14"></a>14 | AWS, "AssumeRole", *STS API Reference* [link](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) | `read` |
| <a id="r15"></a>15 | AWS, "IAM and AWS STS quotas" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html) | `read` |
| <a id="r16"></a>16 | AWS, "IAM roles", part on role chaining [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) | `read` |
| <a id="r17"></a>17 | AWS Security Blog, "Add defense in depth against open firewalls, reverse proxies, and SSRF vulnerabilities with enhancements to the EC2 Instance Metadata Service", 2019 [link](https://aws.amazon.com/blogs/security/defense-in-depth-open-firewalls-reverse-proxies-ssrf-vulnerabilities-ec2-instance-metadata-service/) | `read` |
| <a id="r18"></a>18 | AWS, "Configure instance metadata options for new instances" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html) | `read` |
| <a id="r19"></a>19 | AWS, "Retrieve security credentials from instance metadata" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-metadata-security-credentials.html) | `read` |
| <a id="r20"></a>20 | AWS, "Access to AWS accounts owned by third parties" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user_externalid.html) | `read` |
| <a id="r21"></a>21 | AWS, "The confused deputy problem" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/confused-deputy.html) | `read` |
| <a id="r22"></a>22 | AWS, "Grant a user permissions to pass a role to an AWS service" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html) | `read` |
| <a id="r23"></a>23 | Rhino Security Labs, "AWS IAM Privilege Escalation: Methods and Mitigation" [link](https://rhinosecuritylabs.com/aws/aws-privilege-escalation-methods-mitigation/) | `read` |
| <a id="r24"></a>24 | AWS, "IAM policy elements: Variables and tags", table of principal key values [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html) | `read` |
| <a id="r25"></a>25 | AWS, "IAM roles for Amazon EC2" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) | `read` |
| <a id="r26"></a>26 | AWS, "Document history for AWS Organizations" [link](https://docs.aws.amazon.com/organizations/latest/userguide/document-history.html) | `read` |
| <a id="r27"></a>27 | AWS, "SCP evaluation" [link](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html) | `read` |
| <a id="r28"></a>28 | AWS, "Quotas and service limits for AWS Organizations" [link](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_reference_limits.html) | `read` |
| <a id="r29"></a>29 | AWS Security Blog, "Unlock new possibilities: AWS Organizations service control policy now supports full IAM language", 2025 [link](https://aws.amazon.com/blogs/security/unlock-new-possibilities-aws-organizations-service-control-policy-now-supports-full-iam-language) | `read` |
| <a id="r30"></a>30 | AWS, "Resource control policies (RCPs)" [link](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html) | `read` |
| <a id="r31"></a>31 | AWS, "AWS IAM increases quotas", May 2026 [link](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-iam-increased-quotas) | `read` |
| <a id="r32"></a>32 | AWS, "IAM tutorial: Define permissions to access AWS resources based on tags" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_attribute-based-access-control.html) | `read` |
| <a id="r33"></a>33 | AWS, "Refine permissions in AWS using last accessed information" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html) | `read` |
| <a id="r34"></a>34 | AWS, "IAM Access Analyzer policy generation" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html) | `read` |
| <a id="r35"></a>35 | AWS, "IAM Access Analyzer pricing" [link](https://aws.amazon.com/iam/access-analyzer/pricing/) | `read` |
| <a id="r36"></a>36 | AWS, "Using AWS Identity and Access Management Access Analyzer" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html) | `read` |
| <a id="r37"></a>37 | Rungta, "A billion SMT queries a day", *CAV* 2022, abstract [link](https://www.amazon.science/publications/a-billion-smt-queries-a-day) | `read` |
| <a id="r38"></a>38 | Google Cloud, "Deny policies" [link](https://docs.cloud.google.com/iam/docs/deny-overview) | `read` |
| <a id="r39"></a>39 | Microsoft, "What is Azure role-based access control (Azure RBAC)?" [link](https://learn.microsoft.com/en-us/azure/role-based-access-control/overview) | `read` |
| <a id="r40"></a>40 | Google Cloud, "Access change propagation" [link](https://docs.cloud.google.com/iam/docs/access-change-propagation) | `read` |
| <a id="r41"></a>41 | Microsoft, "Troubleshoot Azure RBAC" [link](https://learn.microsoft.com/en-us/azure/role-based-access-control/troubleshooting) | `read` |
| <a id="r42"></a>42 | Unit 42, "CloudKeys in the Air: Tracking Malicious Operations of Exposed IAM Keys", 2023 [link](https://unit42.paloaltonetworks.com/malicious-operations-of-exposed-iam-keys-cryptojacking/) | `read` |
| <a id="r43"></a>43 | AWS, "AWSCompromisedKeyQuarantineV3", version 4 of November 9, 2026 [link](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSCompromisedKeyQuarantineV3.html) | `read` |
| <a id="r44"></a>44 | AWS, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region", 2025 [link](https://aws.amazon.com/message/101925/) | `read` |
| <a id="r45"></a>45 | AWS, "Agent and workload identity (Preview)" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/agent-workload-identity.html) | `read` |
| <a id="r46"></a>46 | AWS, "Permissions boundaries for IAM entities" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) | `read` |
| <a id="r47"></a>47 | Microsoft, "2024 State of Multicloud Security Report", 2024 [link](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/final/en-us/microsoft-brand/documents/2024-State-of-Multicloud-Security-Risk-Report.pdf) | `read` |
| <a id="r48"></a>48 | AWS, "AWS Signature Version 4 for API requests" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html) | `read` |
| <a id="r49"></a>49 | AWS, "Signature Calculations for the Authorization Header", *S3 API Reference*, with the example that sigv4.py checks itself against [link](https://docs.aws.amazon.com/AmazonS3/latest/API/sig-v4-header-based-auth.html) | `read` |
| <a id="r50"></a>50 | AWS, "Logging IAM and AWS STS API calls with AWS CloudTrail" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html) | `read` |
| <a id="r51"></a>51 | US District Court, Western District of Washington, superseding indictment CR19-159RSL of June 17, 2021 [link](https://www.justice.gov/usao-wdwa/page/file/1405446/dl?inline) | `read` |
| <a id="r52"></a>52 | Snyk, "A Technical Analysis of the Capital One Cloud Misconfiguration Breach", 2019, with AWS's answer to a senator [link](https://snyk.io/blog/a-technical-analysis-of-the-capital-one-cloud-misconfiguration-breach/) | `read` |
| <a id="r53"></a>53 | Novaes Neto, Madnick, Moraes G. de Paula, Malara Borges, "A Case Study of the Capital One Data Breach", MIT working paper CISL 2020-07 [link](https://web.mit.edu/smadnick/www/wp/2020-07.pdf) | `read` |
| <a id="r54"></a>54 | Office of the Comptroller of the Currency, consent order 2020-036, Capital One [link](https://www.occ.gov/static/enforcement-actions/ea2020-036.pdf) | `read` |
| <a id="r55"></a>55 | Capital One, "Information on the Capital One cyber incident" [link](https://www.capitalone.com/digital/facts2019/) | `read` |
| <a id="r56"></a>56 | Federal Trade Commission, revised complaint against Uber Technologies, C-4662, 2018 [link](https://www.ftc.gov/system/files/documents/cases/152_3054_c-4662_uber_technologies_revised_complaint.pdf) | `read` |
| <a id="r57"></a>57 | BeyondTrust, "Remote Support SaaS Service Security Investigation", as of January 28, 2025 [link](https://www.beyondtrust.com/remote-support-saas-service-security-investigation) | `read` |
| <a id="r58"></a>58 | Praetorian, "AWS IAM Assume Role Vulnerabilities Found in Many Top Vendors", 2020 [link](https://www.praetorian.com/blog/aws-iam-assume-role-vulnerabilities/) | `read` |
| <a id="r59"></a>59 | US Attorney, Western District of Washington, "Former Seattle tech worker convicted of wire fraud and computer intrusions", June 17, 2022 [link](https://www.justice.gov/usao-wdwa/pr/former-seattle-tech-worker-convicted-wire-fraud-and-computer-intrusions) | `read` |
| <a id="r60"></a>60 | AWS, "Create a signed AWS API request" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv-create-signed-request.html) | `read` |
| <a id="r61"></a>61 | AWS, "simulate-principal-policy", *CLI Command Reference* 2.44.7 [link](https://docs.aws.amazon.com/cli/latest/reference/iam/simulate-principal-policy.html) | `read` |
| <a id="r62"></a>62 | AWS, "Download and upload objects with presigned URLs" [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html) | `read` |
| <a id="r63"></a>63 | AWS, "Amazon S3 CloudTrail events" [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-s3-info.html) | `read` |
| <a id="r64"></a>64 | Federal Trade Commission, "Uber Agrees to Expanded Settlement with FTC Related to Privacy, Security Claims", April 2018 [link](https://www.ftc.gov/news-events/news/press-releases/2018/04/uber-agrees-expanded-settlement-ftc-related-privacy-security-claims) | `read` |
| <a id="r65"></a>65 | AWS, "PutBucketPolicy", *S3 API Reference* [link](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketPolicy.html) | `read` |
| <a id="r66"></a>66 | US District Court, Western District of Washington, criminal complaint MJ19-344 of July 29, 2019, paragraphs 9 to 14 (a scan, read as pictures) [link](https://www.justice.gov/usao-wdwa/press-release/file/1188626/download) | `read` |
| <a id="r67"></a>67 | AWS, "What is IAM?", part on service costs [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html) | `read` |
| <a id="r68"></a>68 | AWS News Blog, "Happy 10th Birthday – AWS Identity and Access Management", 2021 [link](https://aws.amazon.com/blogs/aws/happy-10th-birthday-aws-identity-and-access-management/) | `read` |
| <a id="r69"></a>69 | AWS, "SEC03-BP03 Establish emergency access process", *Well-Architected Framework* [link](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/sec_permissions_emergency_process.html) | `read` |
| <a id="r70"></a>70 | AWS, "Policies and permissions in AWS Identity and Access Management" [link](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) | `read` |
