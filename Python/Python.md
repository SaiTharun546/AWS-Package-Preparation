Examples (string = "abcdefghij")

s = "abcdefghij"

s[0::2]  -> "acegi"      (start at 0, every 2nd)

s[::2]   -> "acegi"      (omitting start — same as 0 when step positive)

s[1::2]  -> "bdfhj"      (start at 1, every 2nd)

s[:5]    -> "abcde"      (start at 0, stop before index 5)

s[5:]    -> "fghij"      (from index 5 to end)

s[2:8:3] -> "cf"         (indices 2 and 5)

s[::-1]  -> "jihgfedcba" (reverse the string)

s[3::-1] -> "dcba"       (start at index 3 and go backwards to start)

s[:-1]   -> "abcdefghi"  (all but last)

s[1:-1]  -> "bcdefghi"   (drop first and last)

s[::-2]  -> "jhfdb"      (every 2nd from the end)

Examples (lists)

L = list(range(10)) # [0,1,2,3,4,5,6,7,8,9]
L[::3] -> [0,3,6,9]
L[-3:] -> [7,8,9] # last three elements
L[::-1] -> [9,8,7,6,5,4,3,2,1,0]
Slice assignment and deletion (lists)

You can assign to slice targets: the right-hand side must match the slice length when step != 1.
lst = [0,1,2,3,4,5]
lst[::2] = [10,11,12] # result: [10,1,11,3,12,5]
You can delete a slice:
del lst[1:5:2] # removes elements at indices 1 and 3 of the original slice
Common useful slice patterns

sequence[:] -> shallow copy of the whole sequence
sequence[::n] -> every n-th element from start
sequence[::-1] -> reverse sequence
sequence[a:b] -> elements from a to b-1
sequence[a:] -> from a to end
sequence[:b] -> from start to b-1
sequence[-n:] -> last n elements
sequence[:-n] -> everything but the last n
sequence[a:b:-1] -> reverse slice when walking backwards (less common; be careful with start/stop order)

============
Below is a comprehensive summary of operations you can perform on Python lists, grouped by category with short examples and notes (including common time complexities).

1) Creating lists
- Empty and with values:
  my_list = []
  my_list = [1, 2, 3]
- From other iterables:
  my_list = list(range(5))  # [0,1,2,3,4]

2) Accessing elements
- Indexing (0-based, negative allowed):
  a = [10,20,30]
  a[0]   # 10
  a[-1]  # 30
- Slicing:
  a[1:3]   # [20, 30]
  a[:2]    # [10, 20]
  a[::2]   # [10, 30]

3) Adding elements
- append(item): add single item at end
  a.append(40)  # [10,20,30,40]
- extend(iterable) or +=: extend by elements of iterable
  a.extend([50,60])  # [10,20,30,40,50,60]
  a += [70, 80]
- insert(index, item): insert at position
  a.insert(1, 15)  # [10,15,20,...]

4) Removing elements
- remove(value): remove first occurrence (raises ValueError if missing)
  a.remove(15)
- pop([index]): remove and return element; default removes last
  x = a.pop()   # last element
  y = a.pop(0)  # first element
- del a[index] or del a[start:end] to delete by index or slice
  del a[0]
  del a[1:3]
- clear(): remove all elements
  a.clear()  # []

5) Modifying elements
- Direct assignment:
  a[1] = 99
- Slice assignment (can change length):
  a[1:3] = [7,8,9]

6) Searching and counting
- in / not in:
  20 in a   # True/False
- index(value[, start[, end]]): find first index (raises ValueError if missing)
  a.index(20)
- count(value): number of occurrences
  a.count(10)

7) Iteration
- for loop:
  for x in a: ...
- with index: enumerate:
  for i, x in enumerate(a): ...
- while loop with pop:
  while a: print(a.pop())
- comprehension (construct new list concisely):
  squares = [x*x for x in range(10)]
- generator expression for lazy iteration:
  gen = (x*x for x in range(10))

8) Sorting / reversing
- list.sort(key=None, reverse=False): in-place sort
  a.sort()         # modifies a
  a.sort(reverse=True)
  a.sort(key=lambda x: abs(x))
- sorted(iterable, ...): returns new sorted list
  b = sorted(a)
- reverse(): in-place reversal
  a.reverse()
- reversed(iterable): returns iterator of reversed sequence
  for x in reversed(a): ...

9) Copying lists
- shallow copy:
  b = a.copy()
  b = list(a)
  b = a[:]   # slicing copy
- deep copy (for nested/mutable inner objects):
  import copy
  b = copy.deepcopy(a)

10) Conversions and joining
- to tuple:
  t = tuple(a)
- to set:
  s = set(a)
- from map/filter:
  new = list(map(fn, iterable))
  filtered = list(filter(pred, iterable))
- join strings (list of strings):
  ','.join(['a','b','c'])  # "a,b,c"

11) Aggregation & built-ins
- len(a), sum(a), min(a), max(a), any(a), all(a)
  len(a)
  total = sum(a)
  smallest = min(a)

12) Concatenation and repetition
- Concatenate:
  c = a + [4,5]
- Repeat:
  r = [0] * 3  # [0,0,0]
Note: [ [0] ] * 3 duplicates the same inner list object (watch mutability).

13) Unpacking
- Basic unpack:
  x, y, z = [1,2,3]
- Extended unpacking:
  head, *rest = [1,2,3,4]  # head=1, rest=[2,3,4]

14) Nested lists
- lists of lists used for matrices:
  m = [[1,2],[3,4]]
- access m[0][1] -> 2
- use list comprehensions for flattening:
  flat = [v for row in m for v in row]

15) Slicing assignment and in-place edits
- You can assign to slices to insert/remove elements:
  a[1:2] = [11,12]  # replaces that slice
- Replace all:
  a[:] = [1,2,3]    # modifies list in-place (useful if other references exist)

16) Performance notes (common complexities)
- Indexing by position (a[i]): O(1)
- append/pop from end: O(1) amortized
- pop(0), insert(0), remove(value): O(n)
- slicing, concatenation, extend: O(k) where k is number of items copied
- search (x in list) and index: O(n)
- sort: O(n log n)

17) Useful idioms
- Remove duplicates preserving order:
  seen = set()
  uniq = [x for x in a if not (x in seen or seen.add(x))]
- Build list from condition:
  evens = [x for x in a if x % 2 == 0]
- Transpose matrix:
  transposed = list(map(list, zip(*m)))

18) List methods quick reference
- append(x), extend(iterable), insert(i, x), remove(x), pop([i]), clear(), index(x[, start[, end]]), count(x), sort(key=None, reverse=False), reverse(), copy()

If you want, I can:
- provide a one-page reference cheat-sheet as a downloadable snippet,
- show examples for specific operations you care about (e.g., slicing assignment, nested list pitfalls), or
- explain time complexity for particular operations in more depth. Which would help you most?

=======
Python on AWS: Automation Roadmap for DevOps Engineers
-----------------------------------------------------
Goal: Learn to design, build, test, and operate automation using Python (boto3, aws-sdk, AWS CDK/Pulumi, Lambda, etc.) for real-world DevOps tasks.

1) Core knowledge & tooling (prerequisites)
   - Python skills: virtualenv, packaging, logging, exception handling, async basics.
   - boto3 fundamentals: clients vs resources, paginators, waiters, exceptions, retries/backoff.
   - AWS CLI & profiles, AWS SDK configuration, environment variables, IAM roles and STS assume-role.
   - Infrastructure-as-Code basics: CloudFormation, AWS CDK (Python), Terraform (optional), Pulumi (Python).
   - Serverless: Lambda, SAM, AWS Lambda Powertools for Python.
   - Testing frameworks: pytest, moto (mock AWS), localstack (optional).
   - CI/CD basics: GitHub Actions, CodePipeline, CodeBuild integration with Python scripts.
   - Observability: CloudWatch Logs/metrics, structured logging, X-Ray basics.
   - Security basics: IAM least privilege, Secrets Manager, Parameter Store, KMS.

2) Patterns & best practices for automation
   - Idempotency and safe operations.
   - Retries, exponential backoff, circuit breakers.
   - Pagination handling and rate-limit awareness.
   - Logging, metrics, and structured error reporting.
   - Use IAM roles (service roles) rather than long-lived keys.
   - Secrets handling: use Secrets Manager or Parameter Store + KMS.
   - Testing: unit tests with moto, integration tests in sandbox account.
   - Packaging: Lambda layers, container images, or deployment bundles.
   - Observability: emit metrics and structured logs for every automation.
   - Cost awareness: tag resources, monitor budgets before mass changes.

3) Service-wise automation tasks (common, real-world)
   - Identity & Access Management (IAM)
     - Create/rotate/delete IAM users, groups, policies.
     - Generate and rotate IAM access keys; enforce MFA policies.
     - Create and maintain IAM roles for services and cross-account access.
     - Audit IAM policies (unused policies, overly permissive rules).
     - Automate onboarding/offboarding: create users, attach policies, provision resources.

   - S3 (object storage)
     - Upload/download/sync objects; multi-part uploads.
     - Lifecycle rules management; automate transitions to IA/Glacier.
     - Clean-up stale or temporary files; delete by prefix/age.
     - Bucket policy and ACL audit; enforce encryption and public access block.
     - Generate presigned URLs; archive and restore workflows.
     - Event-driven processing: trigger Lambda on object creation or deletion.

   - EC2 & compute
     - Provision/terminate EC2 instances; AMI creation and cleanup.
     - Automate snapshots (EBS) and AMI lifecycle; periodic snapshot schedules.
     - Start/stop instances by schedule (cost saving).
     - Autoscaling Group (ASG) scaling adjustments; manage launch templates.
     - Patch management triggers (via SSM); instance health checks and replacement.
     - Manage Elastic IPs, security groups, network interfaces.

   - EBS, EFS, FSx
     - Create/manage volume snapshots and backups.
     - Clean up unattached volumes; monitor throughput and storage usage.

   - Elastic Load Balancing (ALB/NLB/CLB)
     - Register/deregister targets, update listeners and rules.
     - Automate certificate association and listener rule changes.

   - RDS & Databases (Aurora, MySQL, PostgreSQL, DynamoDB)
     - Create automated snapshots and manual exports; restore testing automation.
     - Manage read replicas and failover testing.
     - DynamoDB: backups, TTL-based cleanup, table capacity scaling, global table management.
     - Automate backups to S3 (export), point-in-time restore tests.

   - Lambda & Serverless
     - Package and deploy Lambda functions, manage aliases and versions.
     - Automate deployment pipelines (CI/CD), warm-up, concurrency control.
     - Schedule and invoke Lambdas (EventBridge) for periodic tasks.
     - Monitor errors, set up automatic retries or dead-letter queue (DLQ) handling.

   - IAM and Secrets
     - Rotate Secrets Manager secrets (databases, API keys) on schedule.
     - Migrate secrets between stores and enforce encryption.
     - Audit secrets usage and alert on unusual accesses.

   - Systems Manager (SSM)
     - Run RunCommand scripts across fleets (patching, configuration).
     - Automate patch baselines and maintenance windows.
     - Use Parameter Store for configuration management and automate lookups.

   - CloudWatch, Events (EventBridge), Logs, Alarms
     - Create and update alarms programmatically; set alarm actions to SNS/Lambda.
     - Export and analyze logs; create subscription filters to Lambda/Kinesis.
     - EventBridge: create scheduled rules, cross-account event buses, event patterns.

   - SNS, SQS, EventBridge
     - Publish notifications to SNS; subscribe endpoints.
     - Create/manage SQS queues, purge dead-letter queues, requeue messages.
     - Build event-driven workflows: route events, fan-out processing.

   - Route53 (DNS)
     - Programmatic record creation, health checks, failover and routing policy changes.
     - Automate TTL updates and zone management.

   - CloudFormation / CDK / Deployment
     - Automate stack creation/update/delete; drift detection, change sets, stack policies.
     - Write CDK scripts in Python for predictable infra deployment.
     - Integrate IaC with CI/CD pipelines; automated blue/green or canary deployments.

   - CodeBuild / CodePipeline / CodeDeploy
     - Trigger builds/deploys from Python scripts; manage pipelines, approvals.
     - Automate rollback and artifact promotions.

   - ECS / ECR / EKS / Kubernetes
     - Push images to ECR, manage image lifecycles and cleanup.
     - Update ECS services, task definitions, and perform rolling updates.
     - EKS: automate cluster scaling, nodegroup management, Kubernetes objects via kubernetes-python-client.
     - Automate backup/restore of Kubernetes manifests and persistent volumes.

   - CloudTrail, Config, Security Services
     - Query CloudTrail logs for anomalies, automate alerting for suspicious API calls.
     - Automate AWS Config rule remediation and recording setup.
     - Integrate GuardDuty, Security Hub findings into ticketing/notification systems.

   - KMS & Certificate Manager (ACM)
     - Manage keys, rotate CMKs according to policies, automate grants.
     - Request/renew certificates, automate validation and association.

   - Cost & Billing
     - Query Cost Explorer API for reports, set budgets and alerts.
     - Identify untagged/underutilized resources; generate cleanup recommendations.
     - Automate monthly cost-report generation and delivery.

   - Data & Analytics (Glue, Athena, EMR, Kinesis)
     - Trigger ETL jobs, manage Glue crawlers, automate partitioning in Athena.
     - Automate Kinesis stream provisioning, shard scaling, and consumer management.
     - Automate EMR cluster provisioning and job submissions.

   - Backup & Archive (AWS Backup, Glacier)
     - Centralize backup policies across services; automate restores and compliance reports.
     - Automate lifecycle transition to Glacier/Deep Archive and verify restores.

   - Application & Runtime tasks
     - App config updates, feature toggles, deploy configuration changes via Parameter Store.
     - Manage application secrets, rotate API keys.
     - Automate database migrations, schema updates, and seeding.

4) Daily / Weekly / Monthly operational scripts (typical)
   - Daily:
     - Health-check all critical services, report anomalies.
     - Monitor alarms and send digest to Slack/email.
     - Purge stale temporary S3 objects and old logs.
   - Weekly:
     - Snapshot important volumes and enforce retention policy.
     - Run vulnerability scans and patch-reporting.
     - Reconcile resources and tags; generate cost summary.
   - Monthly:
     - Rotate credentials/secrets that require monthly rotation.
     - Test restore from backups (DR drills).
     - Clean up old AMIs, unattached EBS, stale snapshots.

5) Security & compliance automation scenarios
   - Enforce public-access-block on S3 buckets lacking encryption.
   - Detect and remediate overly permissive security groups.
   - Automate turning off unused resources across dev accounts.
   - Auto-remediate non-compliant Config rule findings.
   - Automate onboarding audit: ensure baseline resources & permissions.

6) Observability & alerting automation
   - Auto-create CloudWatch dashboards and metrics for new services.
   - Convert CloudWatch Logs queries into scheduled reports.
   - Auto-scale based on custom app metrics (via Lambda/SSM).
   - Integrate alerts with PagerDuty/Slack/Jira via SNS or webhooks.

7) CI/CD & deployment automation
   - Build pipelines that run unit/integration tests, linting, IaC validation.
   - Automate blue/green or canary deployments with traffic shifting.
   - Automate artifact promotions across environments and rollback.

8) Advanced automations & integrations
   - Cross-account automation using STS assume-role patterns.
   - Orchestration with Step Functions triggered from events.
   - Implement operator-like behaviors for custom resource controllers (CRDs) in EKS.
   - Automated chaos testing: stop instances, detach volumes, simulate AZ failure and validate resilience.
   - Automated cost optimization: rightsizing instances, scheduling non-prod down times, reserved instance / savings plan checks.

9) Developer productivity & helper scripts
   - Create CLI tools for internal workflows (bastion access, credential bootstrapping).
   - Shortcuts for retrieving logs, initiating debug sessions, or collecting incident artifacts.
   - Local dev tools to simulate environment variables and secrets.

10) Learning path & suggested projects (by stage)
    - Beginner (1–2 weeks)
      - Setup AWS account and Python environment.
      - Script: list S3 buckets, list EC2 instances, describe RDS instances using boto3.
      - Project: Scheduled Lambda that archives files older than X days in S3.
    - Intermediate (3–6 weeks)
      - Learn IAM roles and STS; write scripts to create roles and policies safely.
      - Project: Automated EBS snapshot manager: take snapshots, tag them, prune by retention policy, and report.
      - Project: Deploy a simple Flask app to ECS/Fargate using Python CDK and automate image builds to ECR.
    - Advanced (2–3 months)
      - Build end-to-end automation: CI/CD pipeline that deploys infra (CDK), backs up DBs, runs integration tests, and promotes to prod.
      - Project: Automated incident responder: CloudWatch alarm triggers Lambda which runs remediation (e.g., scale up X, restart service), logs/creates ticket, and runs post-mortem checks.
      - Project: Multi-account automation using an aggregator account that runs compliance scans and auto-remediates via assumed roles.
    - Expert / Scale (ongoing)
      - Implement Event-driven, multi-account, multi-region orchestration with Step Functions, EventBridge, and cross-account event buses.
      - Implement secure secrets lifecycle and automated rotation across many services.
      - Build cost optimization engine that recommends and applies right-sizing.

11) Testing, CI, and packaging for production scripts
    - Unit test AWS calls with mocks (moto) and isolate logic.
    - Integration tests in sandbox account with tear-down automation.
    - Use CI (GitHub Actions/CodeBuild) to run tests, linters, and packaging.
    - Package Lambdas as containers if dependencies are large.

12) Common pitfalls & tips
    - Beware of destructive scripts — always include a dry-run mode.
    - Use tags and resource naming conventions to scope operations.
    - Rate limits: implement exponential backoff and handle throttling.
    - Permissions: start with minimal permissions and expand as needed.
    - Use cross-account roles for central automation rather than long-lived keys.

13) Helpful libraries & resources
    - boto3, botocore, aiobotocore (async)
    - awscli, aws-sam-cli, aws-lambda-powertools (Python)
    - AWS CDK (Python), Troposphere (CloudFormation in Python), Pulumi (Python)
    - moto (testing), localstack (local integration)
    - python-dateutil, requests, pydantic (data validation), logging libraries
    - AWS docs: boto3 docs, Service API references, Well-Architected Framework

14) Example checklist to get started (first 2 weeks)
    - Install Python, boto3, AWS CLI, configure profiles with MFA.
    - Write and run scripts to list and tag resources in one account.
    - Create a scheduled Lambda (via EventBridge) to perform a simple automation (e.g., stop dev EC2 instances nightly).
    - Add structured logging and push logs to CloudWatch.
    - Write unit tests using moto for one script.

15) Next steps & how I can help
    - I can provide step-by-step tutorials for any item above (example: EBS snapshot manager, S3 lifecycle enforcer, secrets rotation script).
    - I can generate sample code templates, CDK stacks, CI pipelines, or test harnesses on request.

End of roadmap. Use this as a guided checklist: pick a service and one project, implement, test in sandbox, then extend to cross-account / scale.
