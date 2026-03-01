Amazon EBS — 40+ Interview Questions & Model Answers (concise)


https://www.geeksforgeeks.org/devops/introduction-to-aws-elastic-block-storeebs/

ow can you increase the size of an EBS volume? Answer: You can increase the size of an EBS volume, but it requires creating a snapshot of the existing volume, then creating a larger volume from that snapshot, and finally attaching it to the instance.

1) What is Amazon EBS?
- Block-level storage volumes for use with EC2 instances; persistent and network-attached.

2) What EBS volume types exist?
- gp3/gp2 (general purpose SSD), io1/io2 (provisioned IOPS SSD), st1 (throughput-optimized HDD), sc1 (cold HDD), and Magnetic (legacy).

3) How does EBS performance differ by type?
- gp3 allows configurable baseline IOPS and throughput; io2 offers durable, high IOPS; st1/sc1 optimized for large sequential throughput.

4) What is EBS snapshot?
- Point-in-time incremental backup of an EBS volume stored in S3 (internal) which can be used to create new volumes.

5) How to increase EBS volume size or IOPS?
- Use Elastic Volumes: modify the volume, then resize filesystem (online or offline depending on OS) and adjust IOPS if applicable.

6) What is consistency of snapshots?
- Snapshots are crash-consistent. For application consistency, freeze or flush file system (use application quiesce or snapshots via AWS Backup/Volume Shadow Copy).

7) What is multi-attach?
- io1/io2 volumes can be attached to multiple Nitro-based EC2 instances in read/write mode for certain cluster-aware file systems.

8) How to encrypt EBS volumes?
- Use EBS encryption with AWS-managed CMKs or customer-managed KMS keys; snapshots inherit encryption.

9) How to restore from snapshot?
- Create volume from snapshot in same AZ and attach to instance; cross-region copy for DR.

10) How to back up multiple volumes consistently?
- Use AWS Backup or coordinate snapshot with application-level flush or use Volume Shadow Copy on Windows.

11) How to reduce EBS costs?
- Delete unattached volumes, use appropriate volume types (gp3 vs io2), leverage snapshot lifecycle and compression, and use root volumes of appropriate size.

12) What is NVMe device naming on Nitro instances?
- EBS appears as NVMe device names (e.g., /dev/nvme*n1); mapping can change across reboots; use volume-id to map.

13) How to troubleshoot slow disk I/O?
- Check CloudWatch metrics (VolumeReadOps/VolumeWriteOps, Throughput, Latency), instance EBS bandwidth limits, and I/O credit depletion for gp2.

14) How to monitor EBS metrics?
- Use CloudWatch metrics per volume and CloudWatch Logs or OS-level tools (iostat, sar).

15) What is EBS elastic volumes and why use?
- Modify volume size/type/IOPS without detaching; reduces downtime for scaling storage requirements.

16) How to move a volume between AZs/regions?
- Snapshot the volume and create new volume from snapshot in target AZ/region (copy snapshot across regions if needed).

17) What are best practices for root volumes?
- Keep root volume minimal, separate data volumes, snapshot root for AMI creation, and use encrypted volumes.

18) How to ensure high durability?
- EBS replicates within AZ; ensure cross-AZ redundancy by snapshot+restore to another AZ or use multi-Attach with cluster-aware FS.

19) How to use EBS with Kubernetes?
- Use AWS EBS CSI driver and dynamic provisioning via StorageClass and PersistentVolumeClaims.

20) What is EBS-backed AMI?
- AMI created from an EBS snapshot used to launch instances with preconfigured root volume.

21) How to protect snapshots?
- Use IAM controls, restrict copy/delete, and use S3 bucket policies for cross-account snapshot sharing (via share snapshot API).

22) How to handle filesystem resize after volume expansion?
- Extend partition, resize filesystem tools (resize2fs, xfs_growfs); ensure OS supports online resize.

23) How to speed up volume creation from snapshot?
- Initialize by reading data (warm-up) or use fast snapshot restore (FSR) feature for instant full performance.

24) What is Fast Snapshot Restore (FSR)?
- Enables instant volumes from snapshots with full performance and removes warmup time for frequently used snapshots.

25) How to troubleshoot EBS attachment failures?
- Ensure volume and instance are in same AZ, check for correct device name, ensure instance has capacity to attach ENIs, and check AWS service events.

26) How to handle EBS encryption KMS access issues?
- Verify KMS key policy allows the principal and the EC2 role to use the key; otherwise Get/Decrypt calls will fail.

27) What are snapshot lifecycle best practices?
- Automate snapshots via AWS Backup or Lambda; enforce retention, test restores, and tag snapshots for lifecycle management.

28) How to migrate from gp2 to gp3?
- Modify volume type to gp3 to gain lower cost and configurable IOPS/throughput.

29) What are Volume Attachment states and how to recover?
- States include attaching/attached/detaching/detached; stuck attachments may require detach force via console or API and instance reboot.

30) How to use EBS with RAID for performance?
- Software RAID (mdadm) can combine multiple EBS volumes for higher throughput or redundancy; consider cost and complexity.

31) How to safely snapshot a live transactional DB volume?
- Use application-aware backup: pause IO, flush buffers, or snapshot DB replicas; use AWS Backup to orchestrate.

32) What are common EBS gotchas?
- Forgetting AZ boundaries, misconfigured KMS policies, NVMe naming surprises, and not warming volumes leading to initial lower throughput.

33) How to limit EBS cost surprise?
- Monitor unattached volumes, snapshots growth, and ensure lifecycle policies to remove stale snapshots.

34) How to manage IOPS for database workloads?
- Use io2 provisioned IOPS volumes for consistent low-latency IOPS and throughput.

35) How to detect volume failure or degrading?
- Watch CloudWatch metrics for rising latency, and use CloudWatch alarms to trigger remediation.

36) Scenario: Volume shows as "in-use" but not attached — what to do?
- Check API for attachments, detach force if safe, or stop instance and detach; review CloudTrail for detachment events.

37) Scenario: After snapshot restore, filesystem fails to mount — why?
- Check filesystem UUID changes, device names mapping, fstab entries using UUID vs device name; repair fs if needed.

38) How to automate snapshot tagging and retention?
- Use Lambda or AWS Backup with tagging rules to manage snapshot lifecycle.

39) How to handle cross-account snapshot sharing securely?
- Share snapshot with specific account and encrypt with KMS key allowing that account; avoid public share.

40) How to recover data from corrupted root volume?
- Detach root volume, attach to rescue instance, mount and copy data, then create new AMI or replace volume.

41) How to create volume from snapshot in a different region?
- Copy snapshot to target region then create volume there.

42) How to test restore procedures?
- Regularly perform restores into test instances and validate application integrity and performance.

43) How to handle storage at scale for many volumes?
- Use tagging and inventory via AWS Config or SSM; automate snapshot and lifecycle via AWS Backup.

44) Best practices summary:
- Use correct volume type, encrypt volumes, automate snapshots and lifecycle, monitor CloudWatch metrics, and test restores.

45) How to provision high-throughput volumes for HPC?
- Use multiple volumes in RAID striped configuration or use io2 volumes with sufficient throughput; consider EFS/FSx for shared filesystems where appropriate.

