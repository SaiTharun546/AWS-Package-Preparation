# EKS Complete Interview Guide - StockHubPortal Project

## Theoretical Concepts

### Q1: What is EKS and why did you choose it over ECS for StockHubPortal?
**A:** EKS is AWS managed Kubernetes service providing control plane management, automatic updates, and high availability. We chose EKS over ECS because StockHubPortal needed complex orchestration, Helm ecosystem for deployments, and future scalability for microservices architecture. EKS also provided better integration with our existing Kubernetes tooling and allowed for service mesh implementation later.

### Q2: Explain IRSA (IAM Roles for Service Accounts) and its benefits.
**A:** IRSA allows Kubernetes pods to assume AWS IAM roles without storing credentials. It uses OIDC identity provider to map service accounts to IAM roles. Benefits include no hardcoded credentials, fine-grained permissions per pod, automatic credential rotation, and improved security posture. We used IRSA for ECR access, Secrets Manager integration, and S3 operations.

### Q3: What are the key components of EKS architecture? 
**A:** EKS consists of managed control plane (API server, etcd, scheduler), worker nodes (EC2 or Fargate), VPC networking with subnets, security groups, and add-ons like CoreDNS, kube-proxy. The control plane runs across multiple AZs for high availabilitzy. Worker nodes join the cluster using bootstrap scripts and communicate via ENIs.xsa `C  DSAr`fv 

### Q4: Difference between managed node groups and self-managed nodes?

**A:** Managed node groups are AWS-managed EC2 instances with automatic updates, scaling, and lifecycle management. Self-managed nodes require manual AMI updates and configuration. We used managed node groups for easier operations, automatic security patching, and simplified scaling. They integrate better with cluster autoscaler and provide consistent node configurations. 

### Q5: What is cluster autoscaler and how does it work?
**A:** Cluster autoscaler automatically adjusts the number of nodes based on pod resource requests. It scales up when pods are pending due to insufficient resources and scales down when nodes are underutilized. We configured it with appropriate scale-up/down policies, node group min/max limits, and proper resource requests on pods to ensure efficient scaling. 

## Real-Time Scenarios

### Q6: During peak traffic, your EKS nodes started failing. Walk me through your investigation process.
**A:** First, I checked CloudWatch metrics for node CPU/memory utilization and pod status. Then examined cluster autoscaler logs for scaling events and node group health. Investigated kubelet logs on failing nodes and checked for resource exhaustion. Found nodes hitting memory limits, so I increased node instance types and adjusted HPA settings to prevent future occurrences.

### Q7: A critical production pod is stuck in ImagePullBackOff. How do you troubleshoot this?
**A:** I describe the pod to check the exact error message, then verify ECR repository permissions and IRSA configuration. Check if the image tag exists in ECR and validate network connectivity from nodes to ECR. If it's a private registry, ensure imagePullSecrets are configured correctly. Finally, test image pull manually on the node to confirm resolution. 

### Q8: Your EKS cluster suddenly became unresponsive during a deployment. What's your immediate response?
**A:** First, check AWS Service Health Dashboard for EKS issues, then examine control plane logs in CloudWatch. Verify node status and network connectivity between nodes and control plane. Check if it's a resource exhaustion issue by reviewing cluster metrics. If needed, create a new node group and drain problematic nodes while maintaining application availability. 

### Q9: Developers report intermittent 503 errors from applications running on EKS. How do you investigate?
**A:** I start by checking ALB/ingress controller logs and target group health in AWS console. Then examine pod readiness/liveness probe failures and HPA scaling events. Review application logs for errors and check if it's related to resource limits or network policies. Monitor service mesh metrics if applicable and correlate with deployment timings.

### Q10: A node in your EKS cluster is showing "NotReady" status. What are your troubleshooting steps?
**A:** Check node conditions using kubectl describe node to identify the specific issue. Examine kubelet logs on the affected node and verify network connectivity. Check if it's a disk pressure, memory pressure, or PID pressure issue. Verify security group rules and subnet routing. If unrecoverable, cordon and drain the node, then terminate it to let autoscaler replace it.

## Troubleshooting  

### Q11: Pods are getting OOMKilled frequently in your cluster. How do you resolve this?
**A:** Analyze pod resource usage patterns using metrics server and Prometheus data. Review memory requests/limits configuration and adjust based on actual usage. Implement vertical pod autoscaler for automatic resource adjustment. Check for memory leaks in applications and optimize code if necessary. Set appropriate QoS classes to prioritize critical workloads.

### Q12: Your EKS cluster is experiencing DNS resolution issues. What's your approach?
**A:** First, test DNS resolution from within pods using nslookup or dig commands. Check CoreDNS pod status and logs for errors. Verify service discovery is working for internal services. Examine network policies that might block DNS traffic. Check if it's related to VPC DNS settings or security group rules blocking port 53.

### Q13: Persistent volumes are failing to attach to pods. How do you diagnose this?
**A:** Check PVC status and events for specific error messages. Verify storage class configuration and CSI driver status. Examine node capacity and available EBS volume limits per instance type. Check IAM permissions for EBS operations and ensure proper tagging. Review pod scheduling constraints and node selectors that might prevent attachment.

### Q14: Your cluster is running out of IP addresses. What's your solution?
**A:** Implement secondary CIDR blocks for the VPC to expand IP space. Consider using custom networking with ENI trunking for better IP utilization. Evaluate pod density per node and adjust max-pods setting. Implement network policies to optimize IP usage and consider using Fargate for certain workloads to reduce IP consumption.

### Q15: A security scan revealed vulnerabilities in your EKS cluster. How do you respond?
**A:** Immediately assess the severity and impact of vulnerabilities. Update worker node AMIs and control plane version if needed. Review and update security groups, network policies, and RBAC configurations. Scan container images for vulnerabilities and update base images. Implement admission controllers to prevent vulnerable images from being deployed.

## Advanced Scenarios

### Q16: How did you handle a complete EKS cluster failure and recovery?
**A:** We had automated backups of etcd via AWS managed service and persistent volume snapshots. Restored the cluster using Terraform with the same configuration, restored PVs from snapshots, and redeployed applications using GitOps. The entire recovery took 45 minutes with minimal data loss due to our disaster recovery procedures and documentation.

### Q17: Describe a time when you had to optimize EKS costs without impacting performance.
**A:** Implemented cluster autoscaler with spot instances for non-critical workloads, rightsized node instances based on actual usage patterns, and used Fargate for batch jobs. Set up resource quotas and limits, implemented pod disruption budgets, and scheduled non-production workloads during off-peak hours. Achieved 40% cost reduction while maintaining SLA.

### Q18: How did you implement zero-downtime deployments on EKS?
**A:** Used rolling deployments with proper readiness probes and pod disruption budgets. Implemented blue-green deployments using separate services and ingress switching. For critical services, used canary deployments with Argo Rollouts and automated rollback based on error rate metrics. Ensured proper resource allocation and health checks throughout the process.   
 

### Q20: How did you secure multi-tenant workloads on the same EKS cluster?
**A:** Implemented namespace isolation with network policies, resource quotas, and RBAC. Used Pod Security Standards to enforce security contexts and prevent privilege escalation. Implemented admission controllers to validate deployments and used service mesh for encrypted inter-service communication. Regular security audits and compliance checks ensured ongoing security posture.



