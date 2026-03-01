Amazon EFS — 45 Interview Questions & Model Answers

https://www.geeksforgeeks.org/cloud-computing/introduction-to-aws-elastic-file-systemefs/


1) What is Amazon EFS?
- Fully-managed, scalable NFS file system for use with EC2 and some container services; provides shared file storage accessible from multiple instances.

2) EFS performance modes?
- General Purpose (default, lower latency) and Max I/O (higher throughput and parallelism for hundreds/thousands of clients).

3) EFS throughput modes?
- Bursting and Provisioned Throughput (pay for guaranteed throughput independent of storage size).

4) When to use EFS vs EBS?
- Use EFS for shared file access across multiple instances; EBS for single-instance block storage with lower latency.

5) How to mount EFS on EC2?
- Mount using NFSv4 endpoint DNS name (e.g., fs-xxx.efs.region.amazonaws.com) with proper security group and mount options.

6) What are Access Points?
- Simplify access management by providing application-specific entry points with POSIX user mapping and root directory enforcement.

7) How to secure EFS?
- Use security groups, VPC access controls, IAM for management, and encryption at rest (KMS) and in transit (TLS support via mount options in some clients).

8) How to backup EFS?
- Use AWS Backup or EFS-to-EFS replication (when available) or snapshot-based solutions.

9) How to monitor EFS?
- CloudWatch metrics (BurstCreditBalance, DataReadIOBytes, DataWriteIOBytes), performance counters, and EFS Access Logs if enabled via CloudWatch Logs.

10) How to handle file locking and POSIX semantics?
- EFS supports POSIX file semantics including file locks, important for traditional applications.

11) What is lifecycle policy for EFS?
- Move files to Infrequent Access (EFS IA) storage class to reduce cost for rarely accessed files.

12) How to use EFS with ECS Fargate?
- Fargate supports mounting EFS file systems for persistent/shared storage in task definitions.

13) What are throughput considerations for many small files?
- Small file workloads can be throughput constrained; consider Provisioned Throughput or re-architect to aggregate files.

14) How to handle cross-AZ access?
- EFS is regional and accessible across AZs within a region with high availability.

15) How to ensure performance for HPC workloads?
- Use Max I/O mode and tune application for parallel IO; consider EFS performance and NFS client tuning.

16) What mount targets are required?
- EFS creates mount targets in subnets/AZs; ensure one mount target per AZ for low-latency access.

17) How to restrict EFS access to specific clients?
- Use security groups on mount targets and control network access; Access Points can control POSIX creds.

18) How to migrate data to EFS?
- Use rsync/scp from EC2, AWS DataSync, or lifecycle replication tools.

19) How does EFS scale?
- Automatically scales storage capacity as files are added and removed, no provisioning required.

20) How to troubleshoot permission errors?
- POSIX permissions matter; ensure UID/GID mapping matches, Access Points configured with correct owner & permissions, and check NFS mount options.

21) How to perform disaster recovery for EFS?
- Use Amazon DataSync to copy data to a secondary EFS or S3, or use AWS Backup for EFS.

22) How to handle bursting behavior?
- Bursting offers credits based on stored data; workloads with sustained high throughput may need Provisioned Throughput.

23) What are common EFS gotchas?
- Latency sensitive apps may see higher latency than EBS; using general purpose vs max I/O tradeoffs; ensuring subnets and security groups correct.

24) How to tune NFS client for EFS?
- Adjust rsize/wsize, use noatime, enable caching where appropriate, and ensure kernel NFS client versions support desired features.

25) How to use EFS for container workloads?
- Mount EFS via CSI driver for Kubernetes, configure PVC and StorageClass, and use Access Points for per-app isolation.

26) How to manage file ownership across clients?
- Use consistent UID/GID across clients or use access points to map POSIX IDs for applications.

27) How to measure EFS costs?
- Costs = storage used (Standard + IA) + provisioned throughput if used; enable lifecycle to manage costs.

28) How to enable encryption in transit?
- Use TLS for NFSv4.1 when supported, and use EFS mount helper to enable encryption in transit to the file system.

29) How to handle latency-sensitive databases?
- Prefer EBS for DBs; EFS may not provide required IO or latency for many RDBMS workloads.

30) How to handle backups of millions of small files?
- Use DataSync for efficient transfer and incremental backups; consider archiving to S3.

31) Scenario: Files created by one instance invisible to another — why?
- Check mount points, file system paths, NFS caching, or inconsistent UID/GID mapping; ensure clients mount the same file system and path.

32) Scenario: EFS throughput limits observed — how to proceed?
- Check BurstCreditBalance, switch to Provisioned Throughput, or use Max I/O mode and parallelize IO.

33) How to automate EFS creation with Terraform?
- Use aws_efs_file_system, aws_efs_mount_target, and optionally aws_efs_access_point resources.

34) How to secure EFS API actions?
- Use IAM policies to restrict create/delete and tag-based controls; Access Points control data-plane.

35) What is EFS replication?
- Allows copying file systems across regions for DR (availability depends on features in region).

36) How to use EFS with Lambda?
- Lambda can mount EFS to access larger, persistent file storage for functions.

37) How to check which clients are connected?
- Use CloudWatch metrics and EFS client tooling; NFS tools on clients (like showmount) give mount info.

38) How to set lifecycle for moving to IA?
- Use lifecycle policies by age to move files not accessed for X days to EFS IA.

39) How to test performance of EFS?
- Use fio benchmarks with appropriate concurrency, use DataSync for bulk transfer tests, and monitor CloudWatch metrics.

40) How to handle file locking across multiple clients?
- Use POSIX locks and design application for concurrency; ensure clients honor advisory locks.

41) How to handle quotas?
- EFS does not provide per-directory quotas; manage via OS-level controls or use separate file systems per tenant.

42) How to monitor and troubleshoot NFS errors?
- Check kernel logs, NFS client mount options, network path, and DNS resolution of mount targets.

43) How to use EFS for container logs?
- Consider storing logs in EFS for aggregation, but ensure retention and performance requirements; better to use centralized log system (ELK).

44) How does EFS handle consistency?
- EFS provides strong consistency for file operations across clients.

45) Best practices summary:
- Use EFS for shared file access, choose appropriate performance mode, use Access Points for isolation, secure via SGs and mount targets, and manage costs with lifecycle to IA.

