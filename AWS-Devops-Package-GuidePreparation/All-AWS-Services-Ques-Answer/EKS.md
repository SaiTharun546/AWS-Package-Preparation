Amazon EKS (Kubernetes on AWS) — 40+ Interview Questions & Model Answers

1) What is EKS?
EKS is AWS managed Kubernetes service providing control plane management, automatic updates, and high availability.
- EKS is AWS’s managed Kubernetes control plane; AWS runs the control plane and you manage worker nodes or Fargate profles.
StockHubPortal needed complex orchestration,
future scalability for microservices architecture.

2) How do you authenticate to an EKS cluster?
- Use aws eks get-token to obtain a kubeconfig token (IAM auth) or configure client certs; use aws-iam-authenticator or aws CLI built-in support.

### Q2: Explain IRSA (IAM Roles for Service Accounts) and its benefits.
**A:** IRSA allows Kubernetes pods to assume AWS IAM roles without storing credentials. It uses OIDC identity provider to map service accounts to IAM roles. Benefits include no hardcoded credentials, fine-grained permissions per pod, automatic credential rotation, and improved security posture. We used IRSA for ECR access, Secrets Manager integration, and S3 operations.

4) How do you provision an EKS cluster?
- Use eksctl, terraform aws_eks_module, or CloudFormation to create control plane, node groups, IAM roles, and OIDC provider.

5) What are node groups and Fargate profiles?
- Node groups are managed EC2 worker pools; Fargate profiles run pods serverless without EC2 nodes for supported workloads.

6) How to handle cluster autoscaling?
- Use Cluster Autoscaler (scales node groups based on pod requests) or Karpenter (more flexible provisioning) for autoscaling nodes.

7) How to manage networking in EKS?
- CNI: amazon-vpc-cni assigns ENIs/IPs per pod (awsvpc); configure ENI limits, secondary CIDRs, and VPC/subnet sizing.

8) How to debug pod image pull failures?
- Check ECR auth (imagePullSecrets or IRSA), registry policies, container runtime logs, and ensure network access (VPC endpoints) to the registry.

9) How to perform blue/green or canary deployments?
- Use Deployment with canary via tools like Argo Rollouts/Flagger, or split traffic via Service + ALB Ingress weighted routing or Istio/Service Mesh.

10) How to handle persistent storage?
- Use EBS CSI for block storage (single AZ) or EFS CSI for multi-AZ shared file systems; configure StorageClass and PVCs.

11) How to secure the cluster?
- Use RBAC for permissions, NetworkPolicies to restrict traffic, Pod Security Standards, and scan images; integrate with AWS IAM for node/auth.

12) What is kube-proxy and how does it work?
- kube-proxy manages service networking rules on nodes (iptables/ipvs) to route Service traffic to pods.

13) How to update EKS clusters and node pools?
- Upgrade control plane via console/eksctl, then drain and upgrade node groups; use managed node group rolling upgrade or replace with new AMIs.

14) How to monitor EKS?
- Export metrics via kube-state-metrics, node_exporter, cAdvisor; scrape with Prometheus and visualize in Grafana; collect logs with Fluentd/Fluent Bit to Elasticsearch.

15) What are Kubernetes taints & tolerations?
- Taints repel pods from nodes; tolerations allow pods to schedule onto tainted nodes (useful for dedicated workloads).

16) How to secure pod access to AWS services?
- Use IRSA to grant least-privilege and avoid node IAM roles being overly permissive.

17) How to troubleshoot pods stuck in Pending?
- Check events (kubectl describe pod) for insufficient resources, no matching node selector/taints, or PVC binding issues.

18) How to debug CrashLoopBackOff?
- Inspect pod logs (kubectl logs), check readiness/liveness probe misconfig, verify required secrets/configmaps are present.

19) What is an Admission Controller?
- Webhooks that validate or mutate objects on create/update (e.g., PodSecurityAdmission, OPA/Gatekeeper policies).

20) How to handle multi-tenancy?
- Use namespaces, RBAC, resource quotas, network policies, and consider cluster-per-team for strict isolation.

21) How to implement CI/CD to EKS?
- Use GitOps (ArgoCD/Flux) or pipeline tools (Jenkins/CodeBuild) that apply manifests/Helm charts to the cluster with image tag updates.

22) How to limit pod resource usage?
- Define requests & limits in pod specs; enforce with LimitRanges and VerticalPodAutoscaler for adjustments.

23) How to ensure cluster is secure from a supply-chain perspective?
- Scan images (Trivy), use signed images and admission controllers to prevent unapproved images.

24) What is kubelet and its role?
- Kubelet runs on each node, talks to the API server, manages pod lifecycle, and interacts with container runtime.

25) How to troubleshoot high API server latency?
- Check etcd health, control plane CPU/memory, or network issues; scale by using managed EKS control plane and placing worker nodes properly.

26) How to use ConfigMaps and Secrets?
- Use ConfigMaps for non-sensitive config and Secrets for sensitive data (store them encrypted at rest; use KMS). Prefer external secrets operator for Secrets Manager/SSM integration.

27) How to do node draining safely?
- kubectl drain with grace period, ensure PodDisruptionBudgets exist for critical apps to limit simultaneous disruptions.

28) How to deal with pod networking limits (IP exhaustion)?
- Monitor IP usage; increase node CIDR or use Secondary CIDRs, use smaller pod CIDR or use CNI alternatives like ENI trunking or Cilium with IPAM.

29) How to implement observability on EKS?
- Prometheus (metrics), Grafana (dashboards), Fluent Bit/Elastic for logs, and Jaeger/X-Ray for tracing.

30) How to set up Ingress?
- Use AWS Load Balancer Controller (ALB) or NGINX Ingress with an external load balancer; configure Ingress resources and annotations.

31) What is kube-proxy replacement like?
- Use Cilium/eBPF-based networking that can replace kube-proxy for better performance and security features.

32) How to handle sensitive data in manifests?
- Avoid embedding secrets; use external-secrets operator, sealed-secrets, or IRSA for access to Secrets Manager.

33) How to debug node NotReady status?
- Check kubelet logs, node disk pressure, network issues, kube-proxy, and ensure required daemons are running.

34) How to manage cluster costs?
- Use Fargate for small tasks, use spot instance node groups, autoscaling, right-size node types, and monitor idle resources.

35) How to manage container runtime differences?
- EKS uses containerd/CRI; ensure your images are compatible and multi-arch if needed.

36) How to do rollback to previous deployment?
- Use Deployment rollbacks (kubectl rollout undo) for Deployment objects or use GitOps to revert manifest commits.

37) What are DaemonSets and when to use them?
- DaemonSet schedules a pod on every eligible node, used for node-level agents like log collectors or monitoring exporters.

38) How to handle kubeconfig security?
- Limit kubeconfig distribution, use short-lived tokens via AWS CLI and enforce IAM policies.

39) How to scale control plane for high clusters?
- EKS control plane is managed; for high load, use Fargate/managed node groups and scale worker nodes, or use multiple clusters.

40) Scenario: Pod cannot access S3 from EKS — what to check?
- Verify IRSA/service account IAM permissions, VPC endpoints or NAT gateway for private subnets, and security group egress rules.

41) Scenario: Cluster upgrade fails—how to proceed?
- Investigate failure logs, ensure add-ons have compatible versions, upgrade nodegroups first in a rolling manner, test in staging.

42) Scenario: High pod eviction rates during scale-up—why?
- Slow node provisioning, insufficient ephemeral storage, or PodDisruptionBudgets causing scheduling pressure; adjust scaling and pre-warm nodes.

43) What are EKS add-ons?
- Managed components like kube-proxy, CoreDNS, and VPC CNI that can be updated via EKS add-on API to simplify management.

44) How to secure the kubelet endpoint?
- Use network policies and IAM/instance role restrictions; avoid exposing kubelet kubeconfig or insecure ports.

45) What troubleshooting tools are commonly used for EKS?
- kubectl, eksctl, aws-cli, CloudWatch Container Insights, Prometheus/Grafana, kube-state-metrics, and logs from Fluent Bit/CloudWatch/ES.

=========================================================================================

**Amazon EKS (Elastic Kubernetes Service):**

**What it is:** Managed Kubernetes service
**Best for:** Complex, multi-service applications requiring advanced orchestration

**Key Advantages:**
- **Industry Standard:** Kubernetes skills are transferable
- **Advanced Features:** Custom resources, operators, service mesh
- **Multi-Cloud:** Kubernetes runs anywhere
- **Ecosystem:** Huge ecosystem of tools and integrations

**When I use EKS:**
- Microservices architectures
- Need for advanced networking (Istio, Calico)
- Teams with Kubernetes expertise
- Multi-cloud or hybrid requirements

**Example Use Case:** My StocksPortal project used EKS because:
- Multiple microservices needed complex networking
- Required Helm for package management
- Team wanted to learn industry-standard Kubernetes
- Needed advanced monitoring with Prometheus

**Decision Matrix:**
| Factor | ECS | EKS |
|--------|-----|-----|
| Learning Curve | Easy | Steep |
| Cost | Lower | Higher |
| Flexibility | Limited | High |
| AWS Integration | Excellent | Good |
| Ecosystem | AWS-focused | Kubernetes-wide |

**My Recommendation:** Start with ECS for simplicity, migrate to EKS when you need Kubernetes-specific features or have complex orchestration requirements."

========================================================

### Q3: What are the key components of EKS architecture?
**A:** EKS consists of managed control plane (API server, etcd, scheduler), worker nodes (EC2 or Fargate), VPC networking with subnets, security groups, and add-ons like CoreDNS, kube-proxy. The control plane runs across multiple AZs for high availability. Worker nodes join the cluster using bootstrap scripts and communicate via ENIs. 
========================================================







