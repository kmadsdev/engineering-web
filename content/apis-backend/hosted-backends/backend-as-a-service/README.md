<!-- ENG-14.72 | plan | M -->
# Backend as a Service (Supabase, Firebase)
`ENG-14.72` [Backend & APIs](../../README.md) › Server-Side Engineering › Hosted Backends

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Login, database, files and push come from one provider, and the phone talks to the database directly, guarded by rules instead of code. The page goes from one rule in front of one document to the bill, the breach or the growth that ends the arrangement.

**Needs**: [Auto-Generated APIs (PostgREST, Hasura)](../auto-generated-apis/README.md). **Leads to**: [Realtime Database Subscriptions](../realtime-database-subscriptions/README.md), [Serverless](../../../system-design/distributed-styles/serverless/README.md), [Broken Access Control](../../../security/web-vulnerabilities/broken-access-control/README.md), [Push Notifications (APNs, FCM)](../../../client-engineering/app-architecture/push-notifications/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Client-Direct Access -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Client-Direct Access</h3></td>
    <td><code>CD-01</code></td><td>Request Path</td><td>Every step of one read, from the tap to the policy and back</td></tr>
    <tr><td><code>CD-02</code></td><td>Public API Keys</td><td>Why the public key is safe, and only as long as the rules are</td></tr>
    <tr><td><code>CD-03</code></td><td>Document vs Relational Model</td><td>The same shop in documents and in tables, with reads per screen</td></tr>
    <tr><td><code>CD-04</code></td><td>Shared Auth Tokens</td><td>How login, files and rows trust the same signature</td></tr>
    <!-- Security & Logic -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Security & Logic</h3></td>
    <td><code>SL-05</code></td><td>Security Rule Tests</td><td>The missing condition, how it's found and how it's tested</td></tr>
    <tr><td><code>SL-06</code></td><td>Server-Side Price Calculation</td><td>Why a total can't be written by the client, and where it is computed</td></tr>
    <tr><td><code>SL-07</code></td><td>Serverless Functions</td><td>What still needs a small server, and what a cold one costs</td></tr>
    <tr><td><code>SL-08</code></td><td>Client Transactions</td><td>How to sell the last teapot once without a backend</td></tr>
    <!-- Pricing -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Pricing</h3></td>
    <td><code>PR-09</code></td><td>Per-Read Billing</td><td>What one screen, 50,000 users and one careless listener cost</td></tr>
    <tr><td><code>PR-10</code></td><td>Compute-Based Billing</td><td>Which limit of a small database is reached first</td></tr>
    <!-- Growth & Exit -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Growth & Exit</h3></td>
    <td><code>GE-11</code></td><td>Scaling Limits</td><td>What breaks at 10 times the users, for each of the two</td></tr>
    <tr><td><code>GE-12</code></td><td>Provider Migration</td><td>What moves in a day, in a month and never</td></tr>
    <tr><td><code>GE-13</code></td><td>Self-Hosting</td><td>What open source parts give, and who is then on call</td></tr>
    <tr><td><code>GE-14</code></td><td>Adoption Criteria</td><td>A decision by team, data, rules and years</td></tr>
    <tr><td><code>GE-15</code></td><td>Failures</td><td>Open databases found by scanners, a loop that wrote a bill overnight</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Rule**: A condition that stands where a server used to be
- [L1] **Public key**: A key that everyone can read in the app
- [L2] **Client SDK**: Queries written on the phone
- [L3] **Services**: Login, rows, files, functions and push under one token
- [L4] **Bill**: Reads, seats or megabytes, depending on the provider
- [L5] **Exit**: Data, users and rules that must move
- [L6] **Company**: Two people who ship like ten, until they don't

## Reference app
A small shop app by 2 people with 50,000 users, built on Supabase and on Firebase

## Running example
A user reads their own order from the phone, then changes one id and tries a stranger's
