AWS CloudTrail — 40+ Interview Questions & Model Answers

AWS CloudTrail - GeeksforGeeks https://share.google/dkKoZpol66mi4taer

Mastering AWS CloudTrail: Scenario-Based Questions for Real-World Challenges | by Mihir Popat | Medium https://share.google/TtkAVuQ3NLUA4TUR8



1) What is AWS CloudTrail?
- Service that records AWS API calls and events for auditing, security, and compliance.

2) What types of events does CloudTrail record?
- Management events (Create/Modify/Delete of resources) and data events (S3 object-level, Lambda invoke), plus Insights events for unusual activity.

3) How to enable CloudTrail across accounts?
- Use organization trails (CloudTrail Organizations) to aggregate events from all member accounts into a central S3 bucket.

4) What is the difference between CloudTrail and CloudWatch Logs?
- CloudTrail records API audit logs; CloudWatch collects metrics and logs (system/app). CloudTrail can deliver events to CloudWatch Logs for real-time processing.

5) What are event selectors?
- Configure which events (management/data) and resources to log and whether to include read/write events.

6) How to store and secure CloudTrail logs?
- Deliver to S3 bucket with encryption (SSE-KMS), enable S3 bucket policies, enforce write-only access, and enable bucket versioning to protect integrity.

7) How to detect anomalous activity?
- Use CloudTrail Insights to identify unusual API call patterns and integrate with GuardDuty or EventBridge for alerting.

8) How to query CloudTrail logs?
- Use CloudTrail Lake (query service), Athena on S3-delivered logs, or CloudWatch Logs if enabled.

9) What is CloudTrail Lake?
- Managed event data lake that stores, queries, and analyzes CloudTrail events with SQL-like queries and retention features.

10) How to set retention and archival for CloudTrail logs?
- S3 lifecycle policies and CloudTrail Lake retention policies; copy snapshots to other accounts/regions for DR.

11) How to enable real-time alerts for specific API calls?
- Configure CloudTrail to send events to EventBridge and create rules to trigger Lambda/SNS when certain events occur.

12) How to differentiate between manual and automated API calls?
- CloudTrail event record contains userIdentity (IAM user, role) and sourceIPAddress and sessionContext; analyze credentials and caller.

13) What is the CloudTrail event structure?
- JSON with fields: eventTime, eventSource, eventName, userIdentity, awsRegion, requestParameters, responseElements, eventID.

14) How to ensure CloudTrail integrity?
- Enable CloudTrail log file validation which computes digests and stores them to detect tampering.

15) How to enable multi-region logging?
- Create an organization trail or a multi-region trail to capture events across regions.

16) How to secure access to CloudTrail data?
- Use IAM policies, S3 bucket policies, encryption with KMS, and limit console/API access to logs.

17) How to troubleshoot missing CloudTrail events?
- Check if events are disabled, event selectors configured incorrectly, region-specific trail missing, or if delivery to S3 failed.

18) How to ingest CloudTrail logs into SIEM?
- Use EventBridge for real-time forwarding or export to S3 and use Kinesis/Firehose to send to SIEM or Elasticsearch.

19) What are data events and why cost more?
- Object-level events (S3 PUT/GET, Lambda invoke) produce high volume; costs are higher due to granularity.

20) How to enable cross-account access to CloudTrail logs?
- Use S3 bucket policies and IAM roles to allow central logging account to write logs and other accounts to view them.

21) How to respond to unauthorized API calls?
- Use CloudTrail events to identify the principal, source IP, and actions; revoke credentials, rotate keys, and inspect affected resources.

22) How to set up automated remediation from CloudTrail events?
- Use EventBridge rules to trigger Lambda to run remediation playbooks for specific events (e.g., security group opened).

23) How to query CloudTrail with Athena?
- Use AWS Glue crawler to create tables on S3-delivered logs and run SQL queries on event data.

24) What is the retention of CloudTrail in CloudTrail Lake?
- Configurable retention per table; you define how long events are stored.

25) How to enable logging for S3 object-level operations?
- Enable data events for S3 on the trail and specify buckets/prefixes to include.

26) How to use CloudTrail for compliance audits?
- Provide immutable logs of API activities, cross-account trails, retention policies, and integrate with config and Security Hub.

27) What are CloudTrail Insights?
- Detects unusual operational patterns such as spikes in resource provisioning or unusual API calls.

28) How to encrypt CloudTrail logs with customer KMS?
- Configure CloudTrail to use SSE-KMS and ensure key policy allows CloudTrail to encrypt/decrypt.

29) How to operate CloudTrail in multi-region global applications?
- Use multi-region trails so events from any region are captured centrally for audit and detection.

30) Scenario: CloudTrail logs show console login from unknown IP—next steps?
- Investigate userIdentity, validate MFA, check IAM role usage, revoke credentials if compromise suspected, and rotate keys.

31) How to debug delayed CloudTrail delivery?
- Check S3 bucket permissions, CloudTrail status in the console, AWS service health, and EventBridge/CloudWatch metrics for delivery.

32) How to integrate CloudTrail with GuardDuty?
- GuardDuty consumes CloudTrail events to detect malicious activity and anomalies.

33) How to prevent deletion of CloudTrail logs?
- Use S3 bucket policies to deny delete, enable MFA delete on S3 bucket, and cross-account replication to another account.

34) How to use CloudTrail for incident investigations?
- Query events for timeline reconstruction, examine userIdentity and requestParameters, and correlate with CloudWatch/ELB logs.
