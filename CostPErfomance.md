### Q20: How did you optimize infrastructure costs while maintaining performance?

**A:** Implemented right-sizing recommendations using AWS Trusted Advisor and Cost Explorer. Used reserved instances for predictable workloads and spot instances for batch processing. Implemented automated resource scheduling for non-production environments. Created cost allocation tags and regular cost reviews. Achieved 35% cost reduction while improving performance through optimization.

14) AWS Cost & Billing — quick overview for interviews  
Key concepts:
- Pricing models: On-demand, Reserved Instances, Savings Plans, Spot instances.
- Billing dimensions: compute (EC2, Lambda), storage (S3, EBS), data transfer (inter-region and internet), managed services (RDS, EKS), support plans.
- Cost allocation: tags, Cost Explorer, budgets, cost and usage reports.
- AWS Organizations: consolidated billing across accounts.

Common cost-saving techniques:
- Rightsize instances, use AutoScaling, use Spot for batch jobs, Reserved Instances and Savings Plans for steady-state, lifecycle policies for S3, use Glacier for archive, reduce data transfer via CDNs (CloudFront), turn off dev envs when idle, use serverless where appropriate.

What interviewers ask:
- "What causes unexpectedly high bills?" (EBS snapshots, idle ELBs, accidental provisioning in prod region, data transfer).
- "How to control costs?" (budgets, alerts, tagging, automation to shut down non-prod).
- "How are services priced differently?" — Compute and storage charge differently, some managed services charge per request/throughput (DynamoDB read/write capacity).

================================================================================================




