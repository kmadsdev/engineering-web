<!-- NW-13.38 | plan | S -->
# Budgets & Anomaly Alerts
`NW-13.38` [Cloud](../../README.md) › Cloud Cost › FinOps

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Billing data arrives hours late, and a budget in most clouds is an email and not a brake. The page starts at the delay of one usage record, tells expected growth from a loop that writes logs about its own logs, and ends at a rule for who may switch something off at night to save money.

**Needs**: [Cost Allocation & Showback](../cost-allocation-showback/README.md). **Leads to**: [Service Quotas](../../accounts-access/service-quotas/README.md), [Security Incident Response](../../../security/detection-response/security-incident-response/README.md), [Symptom-Based Alerts](../../../reliability-performance/monitoring-practice/symptom-based-alerts/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Billing Latency -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Billing Latency</h3></td>
    <td><code>BL-01</code></td><td>Detection Delay</td><td>From the debug flag to the first number that shows it</td></tr>
    <tr><td><code>BL-02</code></td><td>Usage Proxy Metrics</td><td>Counting log bytes and launches when the bill is still silent</td></tr>
    <!-- Anomaly Detection -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Anomaly Detection</h3></td>
    <td><code>AN-03</code></td><td>Weekly Seasonality</td><td>A baseline with a weekly shape, computed by hand</td></tr>
    <tr><td><code>AN-04</code></td><td>Absolute vs Relative Thresholds</td><td>Why 300 % of nothing shouldn't wake anyone</td></tr>
    <!-- Alert Response -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Alert Response</h3></td>
    <td><code>AR-05</code></td><td>Cost Root Cause Analysis</td><td>Narrowing $4,500 down to one flag</td></tr>
    <tr><td><code>AR-06</code></td><td>Budget Actions</td><td>What an automatic stop destroys, and the few places it fits</td></tr>
    <tr><td><code>AR-07</code></td><td>Cryptomining Detection</td><td>Why a cost alert is sometimes the first security alert</td></tr>
    <tr><td><code>AR-08</code></td><td>Month-End Forecast</td><td>Forecasting with growth, weekends and commitments</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Anomaly Detector Script</td><td>Median, deviation and dollar floor over 90 days of sample data</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Usage record**: True at 18:40, visible at breakfast
- [L1] **Daily series**: One per service and account, with a weekly shape
- [L2] **Alert**: A distance from the expected value, in dollars
- [L3] **Owner**: A person who knows what was deployed on Friday
- [L4] **Finance**: A forecast that changes less often

## Reference week
Marola's logging cost, $900 per day, $1,140 on Mondays, $5,400 last Saturday

## Running example
A debug flag left on, Friday 18:40, found on Saturday at 11:00
