# Backend & APIs
`ENG-14` [Engineering Archive](../README.md)

The subjects of Backend & APIs. `plan` pages have the structure, `base` pages the facts with their sources. `deep` pages are learning paths that start from zero: a scene from real life, how it works, the deep dive, and something to build.

## Start here
The pages that most others stand on, in the order to read them: [REST](request-response-styles/rest/README.md) → [JSON-RPC](request-response-styles/json-rpc/README.md) → [Headers](http-messages/headers/README.md) → [Externalized Configuration](request-handling/externalized-configuration/README.md) → [Money & Precision](correctness-patterns/money-precision/README.md) → [GET (Retrieve data, safe, idempotent)](http-methods/get/README.md) → [POST (Create data, not safe, not idempotent)](http-methods/post/README.md) → [Double-Entry Ledgers](correctness-patterns/double-entry-ledgers/README.md) → [Idempotency](correctness-patterns/idempotency/README.md).

```mermaid
flowchart LR
    nENG_14_01(["✓ REST"])
    nENG_14_05["JSON-RPC"]
    nENG_14_10(["✓ Headers"])
    nENG_14_62["Externalized Configuration"]
    nENG_14_66(["✓ Money #amp; Precision"])
    nENG_14_17(["✓ GET (Retrieve data, safe, idempotent)"])
    nENG_14_18(["✓ POST (Create data, not safe, not idempotent)"])
    nENG_14_67(["✓ Double-Entry Ledgers"])
    nENG_14_63(["✓ Idempotency"])
    nENG_14_01 --> nENG_14_17
    nENG_14_01 --> nENG_14_18
    nENG_14_66 --> nENG_14_67
    nENG_14_18 --> nENG_14_63
```
*Figure 1: The start pages. An arrow goes from what a page needs to the pages that build on it. A check mark and a rounded box mean a finished learning path.*

## Subjects
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Subject</th>
    <th>What it answers</th>
    <th>Depth</th>
</tr></thead><tbody>
    <!-- Request-Response Styles -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Request-Response Styles</h3>
    <h8>API Contracts</h8></td>
    <td nowrap><code>ENG-14.01</code></td><td><a href="request-response-styles/rest/README.md">REST</a></td><td>What a client and every box between it and the server may assume without knowing your API</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.02</code></td><td><a href="request-response-styles/grpc/README.md">gRPC</a></td><td>How a function call becomes 5 bytes and a message, and what it carries besides its arguments</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.03</code></td><td><a href="request-response-styles/graphql/README.md">GraphQL</a></td><td>What happens when the client sends a small program instead of asking for a fixed response</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.04</code></td><td><a href="request-response-styles/soap/README.md">SOAP</a></td><td>Why banks still send XML envelopes, and how to talk to them without breaking a signature</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.05</code></td><td><a href="request-response-styles/json-rpc/README.md">JSON-RPC</a></td><td>How one id field turns any two-way pipe into a call system, from an editor to a blockchain node</td><td>base</td></tr>
    <!-- Push & Streaming Styles -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Push & Streaming Styles</h3>
    <h8>API Contracts</h8></td>
    <td nowrap><code>ENG-14.06</code></td><td><a href="push-streaming-styles/webhooks/README.md">Webhooks</a></td><td>How to deliver 10 million events a day to servers you don't control and can't trust to answer</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.07</code></td><td><a href="push-streaming-styles/websockets/README.md">WebSockets</a></td><td>How an HTTP request turns into an open two-way pipe, and what it costs to hold a million of them</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.08</code></td><td><a href="push-streaming-styles/server-sent-events/README.md">Server-Sent Events (SSE)</a></td><td>How a response that never ends became the way AI models show their words</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.09</code></td><td><a href="push-streaming-styles/long-polling/README.md">Long Polling</a></td><td>How a server pushes with nothing but a slow answer to an ordinary GET</td><td>plan</td></tr>
    <!-- HTTP Messages -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>HTTP Messages</h3>
    <h8>API Contracts</h8></td>
    <td nowrap><code>ENG-14.10</code></td><td><a href="http-messages/headers/README.md">Headers</a></td><td>Who may read, change, drop or forge each line that travels in front of a body</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.11</code></td><td><a href="http-messages/body/README.md">Body</a></td><td>Where a body ends, what its bytes mean, and how much of it you should ever accept</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.12</code></td><td><a href="http-messages/cookies/README.md">Cookies</a></td><td>Which requests carry a value back, decided by a browser that never asks you</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.13</code></td><td><a href="http-messages/content-negotiation/README.md">Content Negotiation</a></td><td>How one URL gives JSON to one client and CSV to another, and how a cache mixes them up</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.14</code></td><td><a href="http-messages/http-caching/README.md">HTTP Caching (ETag, Cache-Control)</a></td><td>How long a copy may be trusted, how it's checked for the price of a header, and who may keep it</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.15</code></td><td><a href="http-messages/response-compression/README.md">Response Compression (gzip, Brotli, zstd)</a></td><td>When spending CPU to send fewer bytes wins time, and when it leaks a secret</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.16</code></td><td><a href="http-messages/range-chunked-transfers/README.md">Range & Chunked Transfers</a></td><td>How to ask for only the missing bytes, and how to answer before you know the end</td><td>plan</td></tr>
    <!-- HTTP Methods -->
    <tr><td rowspan="8" align="left" valign="middle">
    <h3>HTTP Methods</h3>
    <h8>API Contracts</h8></td>
    <td nowrap><code>ENG-14.17</code></td><td><a href="http-methods/get/README.md">GET (Retrieve data, safe, idempotent)</a></td><td>What the word safe lets strangers do with your URL, without asking you</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.18</code></td><td><a href="http-methods/post/README.md">POST (Create data, not safe, not idempotent)</a></td><td>What a client knows after it sent an order and got no answer, which is nothing</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.19</code></td><td><a href="http-methods/put/README.md">PUT (Replace entire resource, idempotent)</a></td><td>What happens to a field that the client didn't know and therefore didn't send</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.20</code></td><td><a href="http-methods/patch/README.md">PATCH (Partially update resource, not idempotent)</a></td><td>How to say "set this to nothing" and "leave this alone" in the same document</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.21</code></td><td><a href="http-methods/delete/README.md">DELETE (Remove data, idempotent)</a></td><td>What the second delete should answer, and what is really gone after the first</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.22</code></td><td><a href="http-methods/head/README.md">HEAD (Like GET, but no response body)</a></td><td>What it costs a server to describe a body that it never sends</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.23</code></td><td><a href="http-methods/options/README.md">OPTIONS (Describe communication options)</a></td><td>Who asks what a URL allows, and what one extra round trip per call adds up to</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.24</code></td><td><a href="http-methods/query/README.md">QUERY (Read data with a request body, safe, idempotent; RFC 10008, June 2026)</a></td><td>How a question too large for a URL can still be retried and cached</td><td>plan</td></tr>
    <!-- HTTP Status Codes -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>HTTP Status Codes</h3>
    <h8>API Contracts</h8></td>
    <td nowrap><code>ENG-14.25</code></td><td><a href="http-status-codes/1xx-informational/README.md">1xx Informational</a></td><td>Why one request can get several answers, and which programs break when it does</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.26</code></td><td><a href="http-status-codes/2xx-success/README.md">2xx Success</a></td><td>What exactly has succeeded when a server says 200, 201, 202 or 204</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.27</code></td><td><a href="http-status-codes/3xx-redirection/README.md">3xx Redirection</a></td><td>What happens to the method, the body and the secrets when the answer is another address</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.28</code></td><td><a href="http-status-codes/4xx-client-errors/README.md">4xx Client Errors</a></td><td>Which of 20 codes tells the caller to log in, fix, wait, reload or give up</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.29</code></td><td><a href="http-status-codes/5xx-server-errors/README.md">5xx Server Errors</a></td><td>Which box on the path is speaking, and whether the order was made anyway</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.30</code></td><td><a href="http-status-codes/problem-details/README.md">Problem Details (RFC 9457)</a></td><td>How an error explains itself to a program, a developer and a customer in one body</td><td>plan</td></tr>
    <!-- Contract Design -->
    <tr><td rowspan="10" align="left" valign="middle">
    <h3>Contract Design</h3>
    <h8>API Contracts</h8></td>
    <td nowrap><code>ENG-14.31</code></td><td><a href="contract-design/resource-modeling-naming/README.md">Resource Modeling & Naming</a></td><td>Which nouns to publish, knowing that none of them can be renamed later</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.32</code></td><td><a href="contract-design/pagination/README.md">Pagination</a></td><td>How to walk through 40 million orders while new ones arrive, without a gap or a double</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.33</code></td><td><a href="contract-design/filtering-sorting/README.md">Filtering & Sorting</a></td><td>How much of a query language to give away, when each filter is an index you must keep</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.34</code></td><td><a href="contract-design/api-versioning/README.md">API Versioning (v1, v2, ...)</a></td><td>How a client from 2016 and one from today get different answers from the same code</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.35</code></td><td><a href="contract-design/api-docs/README.md">API Docs (OpenAPI, Swagger)</a></td><td>How one file describes every request so exactly that people and programs can both use it</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.36</code></td><td><a href="contract-design/contract-first-design/README.md">Contract-First Design</a></td><td>What it saves to argue about a file for two days before anyone writes a handler</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.37</code></td><td><a href="contract-design/backward-compatibility/README.md">Backward Compatibility</a></td><td>Which change breaks which reader, including readers who rely on what you never promised</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.38</code></td><td><a href="contract-design/bulk-operations/README.md">Bulk Operations</a></td><td>What to answer when 997 of 1,000 orders were fine</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.39</code></td><td><a href="contract-design/long-running-operations/README.md">Long-Running Operations</a></td><td>How to answer a request whose work outlives the connection, the process and maybe the customer</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.40</code></td><td><a href="contract-design/event-contracts/README.md">Event Contracts (AsyncAPI, CloudEvents)</a></td><td>How to describe a message to readers you don't know, when no reply can tell you it was wrong</td><td>plan</td></tr>
    <!-- Binary Contracts -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Binary Contracts</h3>
    <h8>API Contracts</h8></td>
    <td nowrap><code>ENG-14.41</code></td><td><a href="binary-contracts/field-numbers-the-wire-format/README.md">Field Numbers & the Wire Format</a></td><td>How the three bytes 20 be 65 say 12990 to a program that has never heard of the field</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.42</code></td><td><a href="binary-contracts/code-generation-from-contracts/README.md">Code Generation from Contracts</a></td><td>What a generator writes, what it can't know, and who repairs it when it is wrong</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.43</code></td><td><a href="binary-contracts/breaking-change-checks/README.md">Breaking-Change Checks</a></td><td>What a tool in the pipeline can prove about a changed contract, and what it lets through</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.44</code></td><td><a href="binary-contracts/streaming-rpcs/README.md">Streaming RPCs</a></td><td>What changes when a call has no single answer and may live for a week</td><td>plan</td></tr>
    <!-- Developer-Facing APIs -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Developer-Facing APIs</h3>
    <h8>API Contracts</h8></td>
    <td nowrap><code>ENG-14.45</code></td><td><a href="developer-facing-apis/sdk-design-generation/README.md">SDK Design & Generation</a></td><td>What a library decides for a developer who will never read your docs</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.46</code></td><td><a href="developer-facing-apis/test-modes-sandboxes/README.md">Test Modes & Sandboxes</a></td><td>How a developer makes a card fail on purpose without a bank, a cent or an email to a customer</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.47</code></td><td><a href="developer-facing-apis/webhook-signatures-retries/README.md">Webhook Signatures & Retries</a></td><td>How a shop knows that order.paid is real, new and not yet handled</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.48</code></td><td><a href="developer-facing-apis/quickstarts-upgrade-guides/README.md">Quickstarts & Upgrade Guides</a></td><td>How to lead a stranger to a first order in five minutes, and an old customer through a change</td><td>plan</td></tr>
    <!-- API Gateway -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>API Gateway</h3>
    <h8>Traffic Policy</h8></td>
    <td nowrap><code>ENG-14.49</code></td><td><a href="api-gateway/gateway-routing/README.md">Gateway Routing</a></td><td>How one table sends 10,000 requests/s to 40 services, and what one wrong line does</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.50</code></td><td><a href="api-gateway/gateway-aggregation/README.md">Gateway Aggregation</a></td><td>When one request should become five behind the door, and what the slowest of them does to it</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.51</code></td><td><a href="api-gateway/gateway-offloading/README.md">Gateway Offloading</a></td><td>Which checks belong at the door once, and which must be repeated inside</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.52</code></td><td><a href="api-gateway/backend-for-frontend/README.md">Backend for Frontend (BFF)</a></td><td>Why the phone app and the web page stop sharing one API, and who then owns the third copy</td><td>plan</td></tr>
    <!-- Rate Limiting -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Rate Limiting</h3>
    <h8>Traffic Policy</h8></td>
    <td nowrap><code>ENG-14.53</code></td><td><a href="rate-limiting/token-bucket/README.md">Token Bucket</a></td><td>How two numbers per customer allow a burst and still hold an average, on 8 machines at once</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.54</code></td><td><a href="rate-limiting/leaky-bucket/README.md">Leaky Bucket</a></td><td>How to turn a burst into an even flow, with a queue or with a single timestamp</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.55</code></td><td><a href="rate-limiting/fixed-window-counter/README.md">Fixed Window Counter</a></td><td>How one counter per minute lets twice the limit through in two seconds</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.56</code></td><td><a href="rate-limiting/sliding-window-counter/README.md">Sliding Window Counter</a></td><td>How two counters imitate a perfect log of requests, and how wrong they can be</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.57</code></td><td><a href="rate-limiting/429-retry-after/README.md">429 & Retry-After</a></td><td>What a server must say when it refuses, so that 1,000 clients don't all return in the same second</td><td>plan</td></tr>
    <!-- Request Handling -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Request Handling</h3>
    <h8>Server-Side Engineering</h8></td>
    <td nowrap><code>ENG-14.58</code></td><td><a href="request-handling/middleware-interceptors/README.md">Middleware & Interceptors</a></td><td>What runs before and after your handler, in which order, and what it can silently break</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.59</code></td><td><a href="request-handling/orms-query-builders-raw-sql/README.md">ORMs, Query Builders & Raw SQL</a></td><td>What order.items really sends to the database, and when to stop letting a library decide</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.60</code></td><td><a href="request-handling/background-scheduled-jobs/README.md">Background & Scheduled Jobs</a></td><td>How work gets done after the answer, once and on time, although the worker may die</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.61</code></td><td><a href="request-handling/file-uploads-streaming/README.md">File Uploads & Streaming</a></td><td>How 200 MB pass through a server that has 64 KiB to spare for them</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.62</code></td><td><a href="request-handling/externalized-configuration/README.md">Externalized Configuration</a></td><td>How the same build runs in four places, and how one changed value can stop all of them</td><td>base</td></tr>
    <!-- Correctness Patterns -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Correctness Patterns</h3>
    <h8>Server-Side Engineering</h8></td>
    <td nowrap><code>ENG-14.63</code></td><td><a href="correctness-patterns/idempotency/README.md">Idempotency</a></td><td>How a payment that is sent five times happens once, even when the server dies in the middle</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.64</code></td><td><a href="correctness-patterns/conditional-requests/README.md">Conditional Requests (If-Match)</a></td><td>How to change an order only if nobody else has changed it since you looked</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.65</code></td><td><a href="correctness-patterns/durable-execution/README.md">Durable Execution (Temporal, Step Functions)</a></td><td>How a function sleeps for 30 days, survives every crash and continues at the next line</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.66</code></td><td><a href="correctness-patterns/money-precision/README.md">Money & Precision</a></td><td>Where the missing cent goes when 10.00 EUR of discount is spread over three items</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.67</code></td><td><a href="correctness-patterns/double-entry-ledgers/README.md">Double-Entry Ledgers</a></td><td>How to know where every cent is, by never changing a row and always writing two sides</td><td>deep</td></tr>
    <tr><td nowrap><code>ENG-14.68</code></td><td><a href="correctness-patterns/audit-trails/README.md">Audit Trails</a></td><td>Who changed this order, on whose behalf, and how anyone can prove that the list is complete</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.69</code></td><td><a href="correctness-patterns/reconciliation/README.md">Reconciliation</a></td><td>How to find the 200 payments a day on which you and the bank disagree</td><td>plan</td></tr>
    <!-- Hosted Backends -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Hosted Backends</h3>
    <h8>Server-Side Engineering</h8></td>
    <td nowrap><code>ENG-14.70</code></td><td><a href="hosted-backends/auto-generated-apis/README.md">Auto-Generated APIs (PostgREST, Hasura)</a></td><td>What you get and what you give away when the database schema is the API</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.71</code></td><td><a href="hosted-backends/realtime-database-subscriptions/README.md">Realtime Database Subscriptions</a></td><td>How one UPDATE finds the 300 screens that show this row, and only those allowed to see it</td><td>plan</td></tr>
    <tr><td nowrap><code>ENG-14.72</code></td><td><a href="hosted-backends/backend-as-a-service/README.md">Backend as a Service (Supabase, Firebase)</a></td><td>What a product without its own server is made of, and what the day looks like when it needs one</td><td>plan</td></tr>
</tbody></table>
