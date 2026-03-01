https://medium.com/@nbkumar2103/-1e7747c3b4c3
https://cloudfoundation.com/blog/aws-ec2-interview-questions/
https://github.com/avizway1/aws-interview-questions/blob/main/ec2.md
https://mindmajix.com/aws-ec2-interview-questions
https://medium.com/@nbkumar2103/-1e7747c3b4c3
https://medium.com/@saileshRamesh/aws-scenario-based-interview-questions-on-ec2-iam-vpc-6ade5ee582ee
https://learncloud.medium.com/aws-interview-advance-aws-ec2-interview-question-and-answer-176f1fd8d251
https://mihirpopat.medium.com/aws-ec2-and-load-balancing-must-know-interview-scenarios-for-devops-engineers-0b1511cf1c57
https://medium.com/@saileshRamesh/aws-scenario-based-interview-questions-on-ec2-iam-vpc-6ade5ee582ee
https://learncloud.medium.com/aws-interview-advance-aws-ec2-interview-question-and-answer-176f1fd8d251


What is an EC2 instance? Answer: An EC2 instance is a virtual server in the Amazon Elastic Compute Cloud (EC2) service. It provides scalable computing capacity in the AWS cloud, allowing users to run applications and services.

It provides a virtual computing atmosphere.
The storage capacity of the system is erased when you stop and or dismiss a process a process.
Amazon EC2 delivers configurations like CPU, memory, storage, and networking capacity.
Using key pair, you can lock your data.


44. What steps are involved in setting up an AWS EC2 instance?

Setting up an EC2 instance involves creating an Amazon Mission Image (AMI), choosing a hardware type, configuring instances, adding storage, tagging, configuring the firewall, and launching the instance.

Amazon EC2 — 40+ Interview Questions & Model Answers (concise)

1) What is Amazon EC2?
- EC2 provides resizable compute capacity in the cloud via virtual machines called instances.

2) How do instance types differ?
- Instance types vary by vCPU, memory, storage type, network performance and specialized hardware (GPU, FPGA); choose by workload profile.

3) What is an AMI?
- An Amazon Machine Image is a template (OS + software) used to launch instances; you can use public or custom AMIs.

4) How do you troubleshoot SSH connectivity issues to an EC2 instance?
- Verify security group, NACLs, route table, correct key pair, instance state, public IP/Elastic IP, and check cloud-init/console logs for boot errors .

5) What is instance metadata and why is it important?
- Metadata (169.254.169.254) provides instance info and temporary credentials; IMDSv2 (session-based) improves security to avoid SSRF abuse.

6) What is the difference between instance store and EBS-backed volumes?
- Instance store is ephemeral and lost on stop/terminate; EBS is network-attached persistent storage that survives stops (unless configured otherwise).

7) How to resize an EC2 instance?
- Stop the instance (if required), change the instance type, ensure AMI/driver compatibility, then start. For Nitro instances some changes require stop/start.

8) How does EBS performance depend on volume type?
- io1/io2 provide provisioned IOPS, gp3/gp2 are general purpose with burst behavior, st1/ sc1 suited for throughput; pick based on IOPS and throughput needs.

9) What are placement groups and when to use them?
- Placement groups control instance placement: cluster (low latency), spread (isolation), partition (fault domain); use for HPC or high-availability requirements.

10) How to use user-data?
- Provide scripts or cloud-init config to bootstrap on first boot (install software, configure services). Keep sensitive data out of user-data.

11) What is an instance profile?
- An instance profile is the IAM role attached to an EC2 instance allowing applications on the instance to assume that role for AWS API access.

12) How to secure EC2 instances?
- Harden AMIs, use least-privilege IAM roles (instance profile), patch automatically, restrict SSH with bastion/SSO, enable IMDSv2, and monitor with CloudWatch/CloudTrail.

13) How to recover from a failed instance?
- Recreate from AMI or snapshot, restore EBS from snapshot, attach volume to a rescue instance to recover data, or use Auto Scaling to replace.

14) What is ENI and how is it used?
- Elastic Network Interface is a virtual NIC attached to an instance; useful for multiple IPs, failover, and multi-homing.

15) What is Nitro and why does it matter?
- Nitro is AWS's virtualization/hardware platform providing better performance, security, and features (enhanced networking, EBS performance).

16) How do you manage instance credentials securely?
- Use IAM instance profiles and IRSA-equivalents; avoid embedding keys; rotate roles and use STS tokens.

17) What are Spot Instances and main caveats?
- Spot uses spare capacity at lower cost but instances can be terminated with a 2-minute notice; suitable for fault-tolerant, interruptible workloads.

18) How to migrate an instance to another AZ or region?
- Create AMI or snapshot, copy AMI/snapshot to target region, and launch new instance; adjust networking and IAM as needed.

19) Explain EBS snapshots and best practices.
- Snapshots are incremental backups of volumes stored in S3; schedule snapshots, enable lifecycle policies, and test restores.

20) How to attach additional EBS volumes and mount them?
- Create EBS volume in same AZ, attach to instance, format and mount; persist in /etc/fstab carefully using UUIDs to avoid boot issues.

21) What is EC2 Instance Connect?
- EC2 Instance Connect provides secure, browser- or ssh-based ephemeral access using IAM policies without distributing SSH keys.

22) How do you monitor EC2 performance?
- Use CloudWatch metrics (CPU, disk, network), enhanced monitoring, OS-level metrics (node_exporter), and CloudWatch Logs/Agent.

23) What is Elastic IP?
- A static, public IPv4 address that can be associated with an instance or ENI; limited quota—release when not needed to avoid charges.

24) How to troubleshoot instance boot failures?
- Check console output, system logs via SSM if available, verify AMI compatibility (drivers), and try booting in rescue mode with attached root volume.

25) What is instance hibernation?
- Hibernation saves RAM to EBS and resumes later preserving OS state; supported on specific instance types and AMI configurations.

26) How to apply patches and maintain AMIs?
- Use automation (SSM Patch Manager, Packer) to bake new AMIs and roll them out via Auto Scaling orImage-based deployments.

27) How to do blue/green deployments with EC2?
- Maintain two auto scaling groups or target groups and switch traffic via load balancer or DNS after smoke tests.

28) How to troubleshoot high network latency on EC2?
- Check instance type network performance, ENA drivers, placement group, VPC route tables, security groups, and cross-AZ traffic patterns.

29) What is Dedicated Host vs Dedicated Instance?
- Dedicated Host reserves physical server for your use; dedicated instance simply runs on single-tenant hardware without host-level visibility.

30) How are EC2 costs optimized?
- Use Savings Plans/Reserved Instances for steady usage, Spot for fault-tolerant tasks, right-size instances and use auto scaling to avoid over-provisioning.

31) How to use SSM to manage instances?
- Use AWS Systems Manager agent (SSM) to run commands, patch, collect inventory and access instances without SSH (Session Manager).

32) What is the difference between stop and terminate?
- Stop preserves the EBS volume (if not ephemeral), releases ephemeral storage; terminate deletes the instance and attached instance-store data, and may delete EBS depending on delete-on-termination flag.

33) How to attach an ENI from one instance to another?
- Detach the ENI and attach to target instance in same AZ; use for failover scenarios (must be same AZ).

34) How to debug disk I/O slowness?
- Check EBS volume type, IOPS limits, bursting, instance EBS bandwidth, CloudWatch EBS metrics, and OS-level I/O stats (iostat).

35) What are common kernel/driver issues on EC2?
- Missing ENA or NVMe drivers can block networking or EBS; ensure AMI supports Nitro and driver versions match kernel.

36) How to handle instance metadata exposure risks?
- Enforce IMDSv2, block metadata access from containers, and avoid placing sensitive data in user-data.

37) Explain instance recovery and status checks.
- Two checks: system status (hypervisor) and instance status (OS). For system issues, AWS may recover instance; for instance checks, you must repair the OS.

38) How to use CloudWatch Agent on EC2?
- Install and configure to collect additional metrics and logs; push to CloudWatch Metrics/Logs.

39) How to create a golden AMI pipeline?
- Use Packer + CI (Jenkins/CodeBuild) to bake AMIs, run tests, scan images, publish AMI and update launch templates.

40) How to debug if an instance cannot reach S3?
- Check route table, NAT gateway for private subnets, VPC endpoints for S3, security groups, and IAM role/policy allowing S3 access.

41) How to handle kernel panic or boot hang remotely?
- Check EC2 console output screenshots, attach root volume to rescue instance, inspect logs (/var/log/messages), and rebuild if needed.

42) What are the gotchas for IPv6 on EC2?
- IPv6 is enabled at subnet level; route tables and security groups behave differently; some services may not support IPv6 fully.

43) How to automate instance lifecycle in infra-as-code?
- Use Launch Templates, Auto Scaling Groups, and Terraform/CloudFormation to define desired instance properties and AMI ID substitutions.

44) Scenario: ELB health checks failing for a group of instances—what to check?
- Verify health check path & port, security groups allowing health probe, instance app listening, app logs for errors, and target group registration.

45) Scenario: EBS volume shows degraded I/O after snapshot restore—what steps?
- Check volume type, size, IOPS settings, ensure it's in same AZ, check for IO credit depletion (gp2), and adjust to gp3 or provisioned IOPS if needed.

===============================


EC2 priving varies is based on the :

Region that we are in    
Instance type we are using 
on demand vs Spot vs reserved vs dedicated 
OS like linux or redhat 
Also for Such as storge , datatransfer , fixed IP publick adress ,LoadBalancing 

CheckAmazon EC2 priving Doc - On DemandPlans 

AMI :

EC2 Images 

AWs Generally comeup with Base Images like Ubuntu,Fedora,RedHat , windows ..But these images cannot be customised at runtime using Ec2 userData 

So, To create Our own customised image - :
AMI --> An Image Used to create our instances

How to create AMI :

First Launch One ec2 instance and 
Install All neccesary Dependecies , Java , Tools , Toolkits , sdk etc..
Select Instance and Create Images and Templates And Select Images  

Creating Image :

Provide Images Name 
Increase the Volume  if needed 
Create AMI 
 And then 
 Launch Instance FRom AMI 
 
============================================

AMI STortage :

It will store in the s3 

And Amazon s3 will be durable and cheap where most of the backups will be store here (But we cannot see them in console)

==============================================

ec2 will have diff variants and Pricing and choosing based on below :

RAM : Hot Memory 
It is diff from Disk 

=================
Q452: Can you increase the size of an EBS volume while an instance is running?
A: Yes, you can increase the size of an EBS volume while an instance is running, but you 
need to make sure that the instance supports the increased volume size and that the volume 
is not already attached to another instance.

Can you increase the size of an EBS volume?
76
AWS INTERVIEW QUESTIONS
A: Yes, you can increase the size of an EBS volume, but the instance must be stopped to do 
so




