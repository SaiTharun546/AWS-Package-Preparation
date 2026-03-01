AWS Config — 40+ Interview Questions & Model Answers
https://www.geeksforgeeks.org/cloud-computing/what-is-aws-config/
https://k21academy.com/aws-cloud/aws-config/

1) What is AWS Config?
- Service that records and evaluates AWS resource configurations over time for compliance, auditing, and change tracking.

2) What resources does Config support?
- Wide range: EC2, VPC, S3, IAM, RDS, Lambda, and many more; check current supported resource types per region.

3) How does AWS Config record changes?
- It captures configuration snapshots and configuration items when resources are created, modified or deleted.

4) What is a Config rule?
- A policy (managed or custom Lambda-backed) that evaluates resource configurations for compliance and can trigger remediation.

5) What is remediation in Config?
- Automated remediation uses runbooks (SSM Automation or Lambda) to fix non-compliant resources based on rules.
