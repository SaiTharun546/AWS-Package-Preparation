K8S: https://github.com/iam-veeramalla/devops-cloud-interview-guide/tree/main/08-kubernetes

"A cluster has control‑plane and worker nodes; nodes host many Pods; Pods (the smallest schedulable unit) provide the network, storage, and lifecycle context for one or more tightly coupled containers."

"A Kubernetes cluster can have multiple control‑plane (master) nodes for high availability, plus many worker nodes."
"Each node can host many Pods."
"A Pod can contain one or more containers.
==========================================================================

As a Junior DevOps Engineer, your role during an EKS upgrade isn't necessarily to design the entire architecture, but to be the "Execution Specialist" who ensures the environment is safe, monitored, and documented.

Here is a breakdown of daily activities and the specific tasks you would handle during an EKS upgrade.
Daily Activities (General DevOps Routine)

These are the tasks you perform consistently to keep the cluster healthy:

Cluster Health Monitoring: Checking CloudWatch or Grafana dashboards to ensure node CPU/Memory utilization is within limits and no pods are in a CrashLoopBackOff state.
Security Patching: Regularly updating AMI IDs in Terraform to ensure Worker Nodes have the latest security patches.

Resource Optimization: Reviewing Horizontal Pod Autoscaler (HPA) metrics to ensure applications are scaling up and down correctly based on traffic.

Ticket Resolution: Assisting developers with kubectl issues, such as troubleshooting why a pod cannot connect to an RDS database (Security Group/IAM Role issues).

Cost Management: Checking for "Orphaned" resources like unattached EBS volumes or Load Balancers that are no longer in use.

2. Specific Tasks for EKS Upgrading (The "Junior" Checklist)

During an upgrade, a Senior Engineer might write the high-level plan, but you will likely execute these critical technical steps:

Task A: The "Pre-Flight" Compatibility Check:
Before the upgrade, you are responsible for identifying what will break.
Command: Run Pluto to check for deprecated APIs.
pluto detect-files -d ./k8s-manifests/
Action: If Pluto finds an old version (e.g., networking.k8s.io/v1beta1), your task is to update the YAML files to networking.k8s.io/v1.

Task B: Backup Execution
You ensure that if the upgrade fails, the team has a "Save Point."
Command: Trigger a manual backup using Velero.
velero backup create upgrade-safety-snapshot --include-namespaces="default,production"
Action: Verify that the backup status is Completed and the logs show no errors.

Task C: Add-on Version Management
Once the Senior Engineer updates the Control Plane, you handle the supporting software (Add-ons).
Task: Check the AWS documentation for the compatible versions of CoreDNS, Kube-Proxy, and VPC-CNI for the new Kubernetes version.
Command: aws eks describe-addon-versions --kubernetes-version 1.34 --addon-name vpc-cni

Task D: Monitoring the Node Rollout
While the nodes are being replaced (Data Plane upgrade), you are the "Eyes and Ears."
Command: Monitor the "Cordon and Drain" process.
   kubectl get nodes -w
Task: Watch for pods that get stuck in Pending. This usually means the new nodes don't have enough CPU/Memory or the Pod Disruption Budget (PDB) is too strict.

3. How to Frame This in an Interview
If asked what you did as a Junior/Mid-level Engineer, say:

> "I was responsible for the operational readiness of the upgrade. I managed the API deprecation scans using Pluto, handled the Velero state backups, and monitored the rolling update of the Node Groups to ensure that Pod Disruption Budgets were respected and no application downtime occurred.


===========


"In my current role, we treat EKS upgrades not as a single event, but as a structured three-week lifecycle to ensure zero production impact. We never upgrade directly in Production; we follow a path from Sandbox to Staging, and finally to Prod.

Phase 1: The Audit & Assessment (Pre-Upgrade)  

"First, we identify potential breaking changes. I use a tool called Pluto to scan our Helm charts and manifests for deprecated APIs. 
For example, when moving toward version 1.34, I run:
pluto detect-files -d ./kubernetes-manifests/
If Pluto identifies a version like autoscaling/v2beta1 as deprecated, we update it to autoscaling/v2 in our Git repository first."

Phase 2: Disaster Recovery Preparation
"Before touching the cluster, we take a full state backup. We use Velero to back up our cluster metadata and persistent volumes:
velero backup create eks-upgrade-backup-v1.33
This gives us a safety net to restore the entire environment if the control plane upgrade behaves unexpectedly.


Phase 3: The Upgrade Sequence
"We follow a strict 'Top-Down' approach:

Control Plane: We update the version via Terraform by modifying the cluster_version variable and running terraform apply. This updates the AWS-managed API server.
Add-ons: Once the control plane is 'Active,' we update the VPC CNI, CoreDNS, and Kube-proxy. This is critical because an old kube-proxy version can cause networking issues on new nodes.
Command: aws eks update-addon --cluster-name my-prod --addon-name vpc-cni

Data Plane (Worker Nodes): We use Managed Node Groups with a rolling update strategy. To ensure high availability, we ensure Pod Disruption Budgets (PDBs) are defined for all microservices. This prevents the upgrade process from draining too many pods at once."

Phase 4: Monitoring & Validation
"During the node rollout, I monitor the pod migration using:
kubectl get nodes -w and kubectl get pods -A

We look for any pods stuck in Pending state. Once all nodes are updated, we run a post-upgrade smoke test suite to verify that the Load Balancers, External-DNS, and TLS certificates are still functioning correctly."

===================================================================================

- 








