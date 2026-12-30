<!-- ENG-14.57 | plan | S -->
# 429 & Retry-After
`ENG-14.57` [Backend & APIs](../../README.md) › Traffic Policy › Rate Limiting

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A refusal is also an instruction. A bare 429 makes a client guess, and a careless number sends all of its siblings back at once. The page goes from one header with the value 30 to a fleet of polite clients that together form an attack.

**Needs**: [Token Bucket](../token-bucket/README.md). **Leads to**: [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md), [Retry Storms](../../../reliability-performance/failure-modes/retry-storms/README.md), [Problem Details (RFC 9457)](../../http-status-codes/problem-details/README.md), [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Refusal Response -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Refusal Response</h3></td>
    <td><code>RR-01</code></td><td>Retry-After Formats</td><td>Why one form survives a wrong clock</td></tr>
    <tr><td><code>RR-02</code></td><td>429 vs 503 vs 403</td><td>You are too fast, I am too busy, or your plan is used up</td></tr>
    <tr><td><code>RR-03</code></td><td>RateLimit Header Fields</td><td>What today's X-RateLimit fields and the RateLimit draft disagree on</td></tr>
    <tr><td><code>RR-04</code></td><td>Error Body</td><td>Which limit was hit, by which key, and what to do</td></tr>
    <!-- Client Behavior -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Client Behavior</h3></td>
    <td><code>CB-05</code></td><td>Synchronized Retries</td><td>How a random addition spreads one second over thirty</td></tr>
    <tr><td><code>CB-06</code></td><td>Proactive Throttling</td><td>How to use the remaining count without oscillating</td></tr>
    <tr><td><code>CB-07</code></td><td>Abandoned Requests</td><td>When a user has left and the job is worthless</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-08</code></td><td>Rejection Cost</td><td>How refusals alone can fill a server</td></tr>
    <tr><td><code>PR-09</code></td><td>Failures</td><td>Clients that treat 429 as fatal, resets in the wrong unit</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Header value**: Seconds or a date
- [L1] **Body**: Which limit, how much of it and where to ask for more
- [L2] **Client**: A loop that waits, slows down or gives up
- [L3] **Siblings**: 1,000 workers behind one key
- [L4] **Contract**: Names and numbers that programs read for years
- [L5] **Customer**: A person who learns of the limit from their own users

## Reference refusal
429 for one key that runs on 1,000 workers, with Retry-After 30

## Running example
1,000 workers read the number 30 and come back in the same second
