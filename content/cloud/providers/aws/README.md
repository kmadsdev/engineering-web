<!-- NW-13.07 | plan | M -->
# AWS
`NW-13.07` [Cloud](../../README.md) › Cloud Fundamentals › Providers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

AWS is a set of regional services behind signed HTTP calls, each split into a part that changes things and a part that serves. The page follows a signature through an endpoint, a queue and a host, and ends at the habits of an organization that writes a public report each time a region stops. The company itself and its story are at SYS-20 and SYS-22.

**Needs**: [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md), [Message Authentication (HMAC)](../../../security/cryptographic-primitives/message-authentication/README.md), [Control Plane vs Data Plane](../../../system-design/core-trade-offs/control-plane-vs-data-plane/README.md). **Leads to**: [Virtual Machines (EC2, Compute Engine)](../../compute/virtual-machines/README.md), [Cloud IAM Roles & Policies](../../accounts-access/cloud-iam-roles-policies/README.md), [Amazon Web Services / AWS](../../../systems/amazon-web-services-aws/README.md), [AWS DynamoDB Outage (2025)](../../../reliability-performance/outage-case-studies/aws-dynamodb-outage/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- API Request Path -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>API Request Path</h3></td>
    <td><code>AR-01</code></td><td>Signature Version 4 (SigV4)</td><td>Which bytes are signed, and why the date and region are part of the key</td></tr>
    <tr><td><code>AR-02</code></td><td>Amazon Resource Names (ARNs)</td><td>What the six fields of an ARN say, and why some are empty</td></tr>
    <tr><td><code>AR-03</code></td><td>Idempotent Launches (Client Tokens)</td><td>How launching twice still gives one machine</td></tr>
    <!-- Service Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Service Architecture</h3></td>
    <td><code>SA-04</code></td><td>Service Dependencies</td><td>How a Lambda depends on EC2, S3, DynamoDB and IAM</td></tr>
    <tr><td><code>SA-05</code></td><td>Regional & Global Services</td><td>Which few things are global, and where those live</td></tr>
    <tr><td><code>SA-06</code></td><td>Control Plane Size</td><td>Why describe calls die before packets do</td></tr>
    <!-- Overlapping Services -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Overlapping Services</h3></td>
    <td><code>OS-07</code></td><td>Container Services Compared</td><td>A decision by control, price and startup time</td></tr>
    <tr><td><code>OS-08</code></td><td>SQS, SNS, EventBridge & Kinesis</td><td>Which of SQS, SNS, EventBridge and Kinesis keeps what for how long</td></tr>
    <!-- AWS Outages -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>AWS Outages</h3></td>
    <td><code>AO-09</code></td><td>December 7, 2021</td><td>How an automated scaling step congested an internal network for hours</td></tr>
    <tr><td><code>AO-10</code></td><td>us-east-1 Dependence</td><td>Why us-east-1 failures travel further than others</td></tr>
    <tr><td><code>AO-11</code></td><td>Post-Event Summaries</td><td>How to find the mechanism of an outage behind careful sentences</td></tr>
    <!-- Usage & Billing Records -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Usage & Billing Records</h3></td>
    <td><code>UB-12</code></td><td>Usage Types (BoxUsage)</td><td>How the launch turns into the words BoxUsage and an hourly price</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>AWS Product Decoder</td><td>30 product names and the thing inside each</td></tr>
    <tr><td><code>RF-14</code></td><td>Timeline</td><td>S3 and EC2 in 2006 to the present, by what changed for engineers</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Signature**: HMAC over a canonical request, valid for minutes
- [L1] **Request**: An action, a resource name and a set of conditions
- [L2] **Endpoint**: One DNS name per service and region
- [L3] **Control plane**: Queues and workflows that change state
- [L4] **Data plane**: Hosts that keep serving when nobody can change anything
- [L5] **Region**: The largest unit that is allowed to fail
- [L6] **Partition**: Accounts, IAM and billing shared by all commercial regions

## Reference account
One Marola production account in us-east-1, 600 instances, 40 services in use

## Running example
One RunInstances call, from HMAC to a machine that answers
