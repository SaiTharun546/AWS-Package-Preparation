Amazon CloudWatch — 40+ Interview Questions & Model Answers


https://medium.com/@nbkumar2103/-f7789348d4f7
https://www.acte.in/aws-cloudwatch-interview-questions-and-answers
https://www.geeksforgeeks.org/cloud-computing/introduction-to-amazon-cloudwatch/
https://www.geeksforgeeks.org/cloud-computing/how-to-setup-a-cloud-watch/?utm_source=copilot.com
https://www.geeksforgeeks.org/devops/collect-metrics-and-logs-with-the-cloudwatch-agent/



1) What is Amazon CloudWatch?
- Monitoring and observability service collecting metrics, logs, and events from AWS and custom sources, enabling dashboards and alarms.

2) What are CloudWatch metrics?
- Time-series data points (CPU, network, custom app metrics) stored at one-second or higher resolution for analysis.   

3) How to send custom metrics to CloudWatch?
- Use PutMetricData API, CloudWatch agent, StatsD, or SDKs to publish application metrics.

4) What is CloudWatch Logs?
- Centralized log ingestion service for application and OS logs with retention, filter, and subscription features.

5) What is CloudWatch Events / EventBridge?
- Event-driven service to route system events to targets (Lambda, SNS, SQS); EventBridge is evolved version with rules and schema registry.

6) How to create useful dashboards?
- Combine widgets (metrics/logs/alarms) for logical service views and team-focused dashboards; use variables for reuse.

7) What is a CloudWatch Alarm?
- Evaluates a metric or math expression and triggers actions (SNS, Auto Scaling, Systems Manager) when threshold breached.

8) How to set up anomaly detection?
- CloudWatch Anomaly Detection models metric patterns and alerts on sudden deviations without static thresholds.

9) What are metric math expressions?
- Combine multiple metrics with arithmetic and functions (SUM, AVG, RATE) for composite alarms and dashboards.

10) How to monitor logs in CloudWatch?
- Install CloudWatch Agent or push logs via SDK/FireLens; use filter patterns, metric filters, and subscription filters to route to Lambda/Kinesis.

11) How to export logs? 
- Use subscription filters to send logs to Kinesis Data Firehose, Lambda, or third-party destinations (S3, ES).

12) What retention policies are available? 
- CloudWatch Logs supports configurable retention per log group (e.g., 1 day to never).

13) How to query logs?
- Use CloudWatch Logs Insights with a SQL-like query language for fast ad-hoc analysis and dashboards.

14) How to troubleshoot missing metrics?
- Ensure proper namespace, metric publishing frequency, permissions, agent configuration, and metric retention settings.

15) How to use CloudWatch for billing/usage monitoring?
- Collect service-level metrics (S3/EC2 usage), create cost alarms, and visualize trends.

16) How to set up alarm notifications?
- Use SNS topics as alarm actions to notify email, SMS, or invoke Lambda/PagerDuty.

17) How to instrument applications for high-cardinality metrics?
- Avoid extremely high cardinality in CloudWatch metrics (costly); design aggregations or tag usage carefully.

18) What is Contributor Insights?
- Analyzes log data to identify top contributors (e.g., top 10 hosts by error count) for operational insights.

19) How to handle cross-account CloudWatch access?
- Use cross-account roles, EventBridge cross-account event bus, or resource policies to forward logs/metrics.

20) How to monitor Lambda functions?
- CloudWatch provides invocation count, duration, errors, and throttles; use Logs Insights for stack trace analysis.

21) What is CloudWatch Synthetics?
- Canaries for synthetic monitoring to run scripted tests simulating user behavior and verify endpoints.

22) How to integrate CloudWatch with Grafana?
- Use CloudWatch datasource plugin in Grafana or query Metric Streams to push to external systems.

23) What are metric streams?
- Real-time streaming of metrics to destinations like Kinesis Data Firehose for analytics or third-party systems.

24) How to troubleshoot alarm flapping?
- Increase evaluation periods, use composite alarms or anomaly detection, and tune thresholds to reduce noise.

25) How to get high-resolution metrics?
- Publish custom metrics with 1-second resolution or use AWS integrated services that provide high-res metrics.

26) How to set up dashboards as code?
- Use CloudFormation or Terraform to provision dashboards, alarms, and metric widgets.

27) How to correlate logs and metrics?
- Use consistent request/trace IDs in logs and metrics, and use Logs Insights links from metric alarms to correlated logs.

28) How to manage log costs?
- Use ingestion filters, set retention to delete old logs, route to cheaper S3 via Firehose, and sample logs if needed.

29) How to use CloudWatch for EKS/ECS?
- Use Container Insights for ECS/EKS which publishes pod/node metrics and logs to CloudWatch and creates prebuilt dashboards.

30) What is CloudWatch Agent?
- Collects system-level metrics and logs (CPU, memory, disk) from EC2/On-prem and publishes to CloudWatch.

31) How to set up metric filters from logs?
- Define filter patterns in log groups to extract numeric metrics and create CloudWatch alarms based on them.

32) What are composite alarms?
- Combine multiple alarms with AND/OR logic to create higher-level alerts reducing noise.

33) How to secure CloudWatch logs?
- Use IAM policies, encryption with KMS, and resource policies for cross-account delivery.

34) How to debug high CloudWatch costs?
- Identify high-cardinality metrics, high retention logs, frequent PutMetricData calls, and metrics with many dimensions.

35) How to perform retrospective analysis with CloudWatch?
- Use Logs Insights queries across time windows and export logs to S3 for long-term forensic analysis.

36) How to set up dashboards for SRE on-call?
- Create a concise “service health” dashboard: errors, latency, traffic, resource saturation, and recent deploy annotations.

37) How to use CloudWatch with Auto Scaling?
- Trigger scaling policies based on CloudWatch Alarms tied to metrics (CPU, RequestCountPerTarget).

38) How to send CloudWatch logs to ElasticSearch?
- Use subscription filter to send logs via Firehose to OpenSearch Service or custom Lambda.

39) How to handle retention & compliance requirements?
- Maintain required logs in CloudWatch or archive to S3 with appropriate retention and access controls.

40) Scenario: alarm not firing though threshold reached—what to check?
- Check metric period/evaluation periods, alarm state history, metric namespace/dimensions, and if metric data is arriving.

41) Scenario: sudden spike in PutMetricData costs—what happened?
- Likely increased cardinality, many custom metrics or high-frequency publishing; mitigate by aggregating metrics and reducing dimension usage.

42) How to export CloudWatch dashboard snapshots for sharing?
- Use console snapshot feature or use AWS APIs to retrieve dashboard JSON to share or import elsewhere.

43) How to integrate CloudWatch with incident management?
- Send alarms to SNS which integrates with PagerDuty, Opsgenie, Slack, or use EventBridge rules to trigger runbooks.

44) What are best practices for CloudWatch?
- Use sensible retention, limit metric cardinality, use Logs Insights for queries, instrument meaningful custom metrics, and use dashboards-as-code.

45) How to monitor CloudWatch itself?
- Monitor quota and API throttling metrics, and set alarms on PutMetricData error rates and logs delivery failures.

