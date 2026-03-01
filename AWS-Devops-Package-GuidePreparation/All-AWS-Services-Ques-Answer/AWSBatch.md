AWS Batch & AWS ParallelCluster — 45 Interview Questions & Model Answers (concise)
https://medium.com/@sujathamudadla1213/aws-batch-9d609f3164ca

1) What is AWS Batch?
- Managed service to run batch computing workloads on AWS, dynamically provisioning resources based on job queues and compute environments.

2) What is AWS ParallelCluster?
- Open-source cluster management tool to deploy and manage HPC clusters (e.g., Slurm, AWS Batch, Torque) on AWS using CloudFormation.

3) Key components of AWS Batch?
- Job Definitions, Job Queues, Compute Environments (managed/unmanaged with EC2/Spot), and Job Scheduler.

4) How does AWS Batch schedule jobs?
- Jobs are submitted to queues; scheduler picks jobs based on priority and available compute resources, launching instances as needed.

5) What compute resources does Batch support?
- EC2 instances (On-Demand, Spot), and integration with ECS to run containerized jobs.

6) How to define a job?
- Create a Job Definition that specifies container image, vCPU, memory, environment variables, IAM role, and retry strategy.

7) How to handle job retries and dependencies?
- Specify retryStrategy in job definition and set dependsOn when submitting to manage job ordering.

8) How to scale compute with Batch?
- Define managed compute environment with min/max/desired vCPUs; Batch scales EC2 instances based on queued jobs.

9) How to use Spot instances safely with Batch?
- Use diversified instance types, set bid strategies, and design jobs to be fault-tolerant to interruptions.

10) How to monitor jobs?
- Use CloudWatch metrics/logs, Batch console for job states, and CloudWatch Events/EventBridge for notifications.

11) How to pass data to jobs?
- Use S3 for input/output, EFS for shared storage, or mount EBS/EFS depending on job needs.

12) How to handle large-scale parallel jobs?
- Use array jobs, array size parameter, or MPI-enabled containers and appropriate instance networking.

13) What is the benefit of containerizing batch jobs?
- Reproducible runtime, dependency encapsulation, easier scaling and registry usage (ECR).

14) How to secure Batch jobs?
- Use IAM roles for tasks, security groups for compute instances, least privilege for S3 access, and scan images (Trivy).

15) How to use AWS Batch with job arrays?
- Submit an array job which spawns multiple child jobs with index environment variables to parallelize work.

16) How to integrate Batch into CI/CD?
- Trigger batch jobs via EventBridge, Lambda, or CLI as part of data pipelines or scheduled runs.

17) How to handle job failures?
- Analyze CloudWatch logs for container exit codes, increase retryStrategy, implement checkpointing for restart capability.

18) How to connect container jobs to private resources?
- Launch Batch compute in a VPC with appropriate subnets and security groups and provide IAM role to access resources.

19) What monitoring metrics are critical for Batch?
- JobRunTime, PendingJobs, RunningJobs, and EC2 resource allocation (vCPU usage).

20) How to use AWS ParallelCluster for HPC?
- Define cluster config (scheduler, instance types, networking, storage) and use pcluster create to provision CloudFormation-based cluster.

21) How to choose scheduler for ParallelCluster?
- Options include Slurm, Torque, SGE; pick based on community, features, and workload patterns.

22) What storage options for HPC clusters?
- EBS, EFS, FSx for Lustre (high-performance), and S3 for object storage; FSx for Lustre is preferred for parallel IO.

23) How to handle MPI jobs?
- Use instances with enhanced networking, placement groups for low latency, and an HPC-aware scheduler (Slurm).

24) How to manage shared filesystem mounts?
- Use FSx for Lustre or EFS; configure mount targets and ensure security groups/permissions are correct.

25) How to optimize cost for batch/HPC?
- Use Spot for non-critical jobs, right-size instances, use instance families matching CPU/memory, and auto-scale nodes down.

26) How to use parallelism in Batch?
- Use array jobs, job attempts, and specify vCPU/memory per container to parallelize per-node tasks.

27) How to track job provenance and outputs?
- Tag jobs, store artifacts in S3 with structured naming, and log job metadata (start/stop, exit codes) to a DB or S3.

28) How to handle long-running jobs and interruptions?
- Implement checkpointing to resume work, store intermediate state in S3, and use Spot interruption notices to trigger safe shutdown.

29) How to configure networking for low-latency HPC?
- Use placement groups (cluster), enhanced networking (ENA), and ensure instances run in same AZ or use cluster placement.

30) How to manage IAM for Batch/ParallelCluster?
- Give compute instances least privilege for S3, ECR, CloudWatch; use instance profiles for node-level access.

31) How to debug failed container runs?
- Inspect container logs (CloudWatch), exit codes, and job definition commands; test image locally.

32) How to integrate Batch with AWS Step Functions?
- Use Step Functions to orchestrate multi-step workflows that include Batch job submissions and status checks.

33) What are Compute Environment types?
- MANAGED (AWS manages instances) and UNMANAGED (you manage instances/ASG); prefer MANAGED for simplicity.

34) How to enforce quotas/safeguards?
- Set max vCPUs and IAM policies to avoid runaway cost; implement budget alerts and cost controls.

35) How to use instance types for GPU workloads?
- Select GPU instance families (p3/p4/g4) and ensure container has CUDA/cuDNN dependencies.

36) How to schedule periodic batch jobs?
- Use EventBridge scheduled rules to submit jobs on cron schedules.

37) How to integrate logging for debugging and auditing?
- Send container stdout/stderr to CloudWatch Logs, and aggregate logs in Elasticsearch or third-party tools.

38) How to test performance and scalability?
- Run synthetic loads, tune array sizes, measure startup times and data transfer bottlenecks, and iterate on instance types.

39) How to manage user access/control in HPC clusters?
- Use SSH access via bastion host or SSM Session Manager, manage user accounts, and use scheduler-level access controls.

40) Scenario: jobs stuck in RUNNABLE state — what to check?
- Check compute environment capacity, vCPU limit/quota, instance launch errors, and IAM permissions for launching instances.

41) Scenario: heavy IO causing slowdowns — solutions?
- Use FSx for Lustre for high-performance IO, increase instance EBS throughput, or change data layout and striping.

42) Scenario: Spot interruptions causing job failures — mitigation?
- Use Spot fleets with multiple instance types, checkpoint frequently, and use interruption notices to persist state.

43) How to secure data movement in/out of cluster?
- Use VPC endpoints (S3), encryption at rest, TLS for transfers, and IAM policies to protect S3 buckets.

44) How to optimize container images for batch?
- Keep images small, use multi-stage builds, include only runtime deps, and pre-pull images on nodes if possible.

45) Best practices summary:
- Containerize batch jobs, use managed compute environments, checkpoint long jobs, use scalable storage (FSx), diversify instance types for Spot, monitor via CloudWatch, and automate via pipelines or Step Functions.
