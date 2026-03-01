Daily Activities or Daily Routine (answer when interview asks about):
I am Part of a centralized DevOps team ....

Handling , Supporting to the onboarding new applications and maintaining a set of managed applications. 
My day-to-day responsibilities include:

Troubleshooting and setting up CI/CD pipelines for seamless integration and deployment, 
implementing the  requested pipeline changes by dev teams and product teams 
Adding conditional gates and Improve logging and failure messages to pipeline console for clearer troubleshooting.

- Updating the EKS configurations, including replica counts and autoscaling policies, when team requests with all approvals 

- Handling the feature tickets.

- Helping developers to debug application failures in the cluster and Assisting Developers to provisioning, restores, parameter changes, env changes, new RDS instance or cluster (engine, version, size, storage type, Multi-AZ, subnet group) , providing test env ..
- Assist developers with DB connectivity, secrets, and IAM role issues.
- Manage security improvements (secrets migration, vulnerability scanning) and handle permission requests from teams
- Regular monitoring and Debugging Alerts via Grafana

DailyActivities on CICD:
Here’s a cleaned, de-duplicated and organized version of your tasks, grouped by responsibility:

1. Pipeline development & maintenance 
- Maintain CI/CD pipelines (build, test, package, deploy).
- Implement pipeline changes requested by development teams.
- Add or modify stages for branch types (feature, develop, release, main).
- Add approvals/manual gates (e.g., QA approval before production).
- Work on automation tasks, feature pipelines, and feature-ticket implementations.
- Improve logging and failure messages for clearer troubleshooting.

2. Troubleshooting & release support
- Troubleshoot pipeline failures, build errors, and flaky jobs.
- Support releases, rollbacks, and hotfix processes.
- Check CI server/runner status and capacity; inspect disk space, memory, and container runtime errors.

3. Monitoring, optimization & cost management
- Monitor pipeline health and CI metrics (success rate, queue time, job duration).
- Optimize slow jobs and reduce flaky-test rate.
- Review runner utilization and CI costs; perform weekly reviews of pipeline times and cleanup old artifacts/images.

4. Security, access & permissions
- Handle access requests (secrets, artifact repos, runner maintenance).
- Fix permission issues related to IAM/service accounts and enforce least privilege.

5. Documentation & runbooks
- Maintain documentation, runbooks, and access control procedures for common incidents and changes.

6. Collaboration & stakeholder communication
- Collaborate with developers, SRE, security, and QA.
- Triage requests, provide status/ETA, and escalate as needed.

Daily activities of k8s:
1) What are the daily activities of k8s ?

- Morning standup; sync with team on incidents, rollouts, and planned changes.
- Monitoring the Check cluster health and alerts via Monitoring dashboards (Grafana / Lens / K9s). 
- Pod crashloops / OOMKilled / Evicted pods. And Inspect and validate when pod restrts 
- Respond to developer requests (see types below) like Updating replicas count ,  Any configuration changes , providing to low stage env 
- Creating/modifying namespaces, quotas, and RBAC roles.
- Helping developers debug application failures in the cluster.
- Managing secrets (rotate, create, revoke) and config maps.
- Guding to the Dev to use readiness/liveness probes , Use logs and metrics 

Daily activities of DB:
What are the daily activities of DB?
Check backup/snapshot jobs and any failed automated tasks.
Handling  tickets from dev teams (provisioning, restores, parameter changes, env changes,new RDS instance or cluster (engine, version, size, storage type, Multi-AZ, subnet group).).
Assist developers with DB connectivity, secrets, and IAM role issues.
New environment / provisioning
Access and credentials 
Create DB user, grant permissions, rotate credentials, add IP/security-group access.
Backups & restores
Create snapshot, restore snapshot to new instance (dev/test), point-in-time restore.
Change instance class, increase storage, change IOPS, switch storage type.
Modify parameter groups (max_connections, work_mem, innodb_buffer_pool_size).
Investigate slow queries, enable Performance Insights, analyze query plans, add indexes.
Replicas & high availability

Daily Activities of Observibility:
1. Developing custom Prometheus alerts to proactively notify teams of potential issues. 
2. Designing and enhancing Grafana dashboards to provide clearer visibility into key metrics. 
3. Implementing tracing mechanisms to improve troubleshooting and performance optimization. These sound like valuable contributions you can confidently mention.
 1. Developed a custom Prometheus Exporter for monitoring a specific proprietary service, enabling comprehensive monitoring.
 2. Implemented distributed tracing capabilities across microservices architecture to improve performance visibility.
  3. Automated threshold-based alerting using Prometheus and PagerDuty, reducing mean time to resolution. 1. Regularly review metric dashboards for system health monitoring.
   2. Analyze log data for errors, exceptions, and performance bottlenecks. 
   3. Participate in regular monitoring and alerting refinement sessions.
    Unique Scenarios:
    1. Implemented predictive analytics to anticipate potential system failures before they occur. 
    2. Led a cross-functional team to troubleshoot and resolve complex, production-critical incidents using observability tools.
    3. Developed custom Grafana dashboards to provide clear visibility into key performance indicators.
 4. involving  continuous monitoring of systems using metrics, tracing, and logs. A unique scenario could be observing a gradual increase in system latency. By analyzing metric dashboards, you might identify a specific application issue. Then, utilizing tracing data, pinpoint the exact code block causing the performance degradation. Collaborating with developers to resolve the issue promptly is crucial.

StockHUb:
I handle frequent requests from developers to update Environment Variables and ConfigMaps across different stages (Dev, QA, Prod) without manual intervention.
- Parametrized 

I perform Troubleshooting for Pipeline breakages, such as fixing failed Maven dependencies, resolving Docker daemon issues, or updating outdated Jenkins plugins.

I manage IAM roles and Jenkins Credentials, ensuring developers have the right access while keeping our production secrets (like DB passwords and Sonar tokens) secure.

Secrets	Store in Credentials Plugin, scoped to folders, injected via withCredentials.
Cloud Access	Use Instance Roles/Assumed Roles (No static access keys).
Developer Access	Role-Based Authorization Plugin (view job = Yes, view secrets = No).
Logs	Mask secrets; audit logs for breaches.

I am responsible for Image Cleanup and Tagging policies to ensure our Docker Registry doesn't run out of storage and we always have clear versioning for rollbacks.

Identify Unused Images: Regularly scan the registry for images that are not associated with any active deployment or are older than a defined threshold.

adding and tuning Trivy scan stages in Jenkins,

granting and auditing access to Nexus/EKS resources

Handling EKS operational REq
stages as needed, assisting teams with Dockerfile and Helm chart improvements, granting and auditing 

responding to incidents via monitoring alerts ..

Daily Activities:
For Jenkins:
Pipeline Maintenance: Monitoring the Health of Jenkins Agents to ensure they have enough disk space (checking for Docker image buildup) and cleaning old build logs.

Security Patching: Updating Jenkins Plugins and ensuring Credential Rotation for Nexus and Git tokens.
Optimization: Reviewing build times. If a pipeline takes 20 minutes, I optimize it using Parallel Stages or Docker Layer Caching.

Troubleshooting: Analyzing Console Outputs for failed builds and helping developers fix issues with their Jenkinsfile.

For Terraform:
Infrastructure Drift Audit: Checking the daily terraform plan output to ensure no one made "out-of-band" (manual) changes in the AWS Console.

Module Versioning: Updating our Terraform Modules (e.g., updating the VPC module to include new CIDR ranges) and version-pinning them to avoid breaking changes.

State Management: Managing Terraform Workspaces and occasionally running terraform state rm or mv if resources were renamed or manually deleted.

Peer Review: Reviewing Pull Requests (PRs) for Infrastructure changes to ensure they follow Security Best Practices (e.g., no public S3 buckets).

Roles & Responsibilities — DevSecOps / AWS Engineer (interview-ready)
"I am a DevSecOps / AWS Engineer responsible for building ,  securing , and automating the deployments  

Which includes like :

- Design, maintain and troubleshoot CI/CD pipelines (Jenkins, GitHub Actions, GitLab CI, AWS CodePipeline) to enable automated builds, tests, image creation and deployments.
- Implement requested pipeline changes from development/product teams, add conditional gates, and improve console logging and failure messages for faster troubleshooting.
- Integrate security gates in pipelines (Trivy/image scanning, policy enforcement) to block high-severity CVEs before production.
- Build and maintain infrastructure-as-code modules (Terraform, Ansible, Helm) for VPC, EKS, ECS, RDS, ALB, Route53 to provision multi-environment infrastructure consistently.
- Deploy and operate containerized workloads on EKS and ECS Fargate using Helm charts and Kubernetes best practices.
- Manage EKS runtime configurations (replica counts, HPA/Cluster Autoscaler, resource requests/limits) and apply approved changes to scaling policies and node groups.
- Provision and manage databases (RDS instances/clusters): engine/version selection, sizing, storage type, Multi-AZ, subnet groups, backups and restores.
- Assist developers with runtime debugging in clusters — log analysis, pod/container troubleshooting, configmaps, secrets, and application-level failures.
- Support developers with DB connectivity, IAM role configuration, and secrets management (AWS Secrets Manager / KMS).
- Migrate secrets securely, enforce IAM best practices and handle permission requests with least-privilege controls.
- Implement and operationalize observability: CloudWatch, Prometheus, Grafana dashboards, alerts, and playbooks for incident response.
- Respond to and debug alerts, investigate failures, and work cross-functionally to restore service SLAs.
- Manage artifact and build repositories (Nexus, Maven) and integrate unit testing & SonarQube policies in pipelines.
- Drive automation to reduce toil: reusable Terraform modules, pipeline templates, Jenkins administration and distributed build maintenance.
- Maintain runbooks, onboarding documentation, environment request processes, and provide test environments for teams.
- Partner with multiple development teams to standardize release practices, run blue/green & canary deployments, and improve deployment safety.
- Lead POCs and tooling improvements (e.g., developer productivity or GenAI tooling) to accelerate onboarding and developer workflows.

Quick Rem:
TroubleShooting , maintainingg, implement, designing pipelines ..
customize the pipelines based on team req 
conternizing the services and applications using dockers and k8s ..
handling the EKS operataional req like updating the replicas , req, res , limits for HPA
Supoorting the release 
updating run books 
modernization the process
security enchammnets 
monitoring the Services and Applications 
providng test env for developers
Modifying the existing modules acc to project specifcations using terraform 
Automat9ing the backups 
Assiting with Developers

==============================================================================================

Daily Routine (interview-ready short answer)
I’m part of a centralized DevOps team that onboards and supports multiple applications. Day-to-day I troubleshoot and build CI/CD pipelines, implement requested pipeline changes, add conditional gates, and improve pipeline logging for faster debugging. I update EKS configs (replicas, autoscaling) with approvals, handle feature tickets, help developers debug cluster and DB issues, assist with provisioning/restores/parameter changes for RDS, manage secrets and IAM issues, and monitor & resolve alerts via Grafana.

CI/CD (daily activities)
- Maintain pipelines: builds, tests, packaging, image creation, and deployments.
- Implement pipeline changes requested by teams (branch-stage logic, approvals/gates).
- Improve pipeline logging and failure messages for clearer troubleshooting.
- Troubleshoot pipeline failures, flaky tests, and runner/agent issues.
- Monitor CI metrics (success rate, queue time, job duration) and optimize slow jobs.
- Clean up old artifacts/images and review runner utilization to control costs.
- Integrate security checks (Trivy/image scanning, Sonar policies) in pipelines.
- Support releases, rollbacks, hotfixes, and coordinate release windows with teams.

Kubernetes (daily activities) 
- Morning standup and sync on incidents, rollouts, and planned changes.
- Monitor cluster health and alerts (Grafana, Prometheus, Lens, k9s).
- Investigate pod issues: CrashLoopBackOff, OOMKilled, Evicted pods, restart patterns.
- Apply approved runtime changes: replica counts, resource requests/limits, HPA settings.
- Create/modify namespaces, quotas, and RBAC roles as needed.
- Manage secrets and ConfigMaps (rotate, create, revoke); advise on readiness/liveness probes.
- Help developers debug application failures (logs, traces, config, networking).
- Assist with Helm chart or Dockerfile improvements for stability and performance.

Databases (daily activities)
- Check backups/snapshots and resolve failed automated jobs.
- Handle DB requests: new instances/clusters, restores, parameter changes, storage/IOPS adjustments.
- Provision new environments and manage access (users, permissions, IP/security groups).
- Rotate DB credentials and manage secrets integration.
- Perform restores to dev/test environments and point-in-time restores when required.
- Tune parameter groups (max_connections, buffer sizes) and investigate slow queries.
- Enable/interpret Performance Insights and add indexes where needed.
- Manage replicas & high-availability configuration and failover procedures.

Observability (daily activities)
- Maintain and improve Prometheus alerts and Grafana dashboards for key metrics.
- Review dashboards regularly to detect anomalies and reduce noisy alerts.
- Implement and maintain tracing to speed root-cause analysis.
- Create alert runbooks and refine alert thresholds to reduce false positives.
- On incidents, correlate metrics, logs, and traces and work with teams to resolve issues.
- Add exporters or custom metrics where needed for better visibility.

Jenkins / StockHub (project-specific) (daily activities)
- Monitor Jenkins agents (disk, memory) and clean up old build logs/images.
- Update Jenkins plugins, rotate credentials (Nexus, Git tokens), and patch security issues.
- Troubleshoot build failures (console logs, Maven deps, Docker daemon issues).
- Manage Jenkins credentials (scoped to folders), enforce folder-based access controls.
- Add/tune Trivy scanning stages and enforce image tagging/cleanup policies.
- Audit and grant access to Nexus/EKS resources; mask secrets in logs and audit access.

Terraform (daily activities)
- Run daily/regular terraform plan checks to detect drift and out-of-band changes.
- Maintain and version Terraform modules; pin versions to prevent breaking changes.
- Manage state (workspaces, state rm/mv) when resources are changed manually.
- Review infra PRs for security best practices (no public S3, least privilege).
- Automate common infra changes and create reusable modules.

Security & Access (daily activities)
- Migrate secrets securely (Secrets Manager/KMS) and enforce least-privilege IAM roles.
- Handle permission requests and perform access audits.
- Run vulnerability scans and act on high-severity findings.
- Ensure CI/CD and infra follow security policies and compliance controls.

Collaboration, Documentation & Runbooks
- Participate in standups, triage requests, provide ETAs, and escalate when needed.
- Keep runbooks and onboarding docs up-to-date for common incidents and tasks.
- Provide test environments for teams and assist with deployment strategies (canary, blue/green).

Extras (real-time/on-call)
- Be on-call or respond to pager alerts during rotation.
- Support production incidents, coordinate rollbacks, and perform post-incident reviews.
- Continuously look for automation to reduce manual toil.

Roles & Responsibilities (mapped to activities)

1. CI/CD Engineer (role)
- Design, maintain and troubleshoot CI/CD pipelines.
- Implement requested pipeline changes and approvals.
- Improve pipeline observability and integrate security checks.
- Optimize CI costs and runner utilization.

2. Kubernetes/EKS Operator (role)
- Monitor and maintain cluster health and runtime configs.
- Apply approved scaling and resource changes; manage namespaces and RBAC.
- Assist developers with pod-level debugging and Helm/Dockerfile guidance.

3. Database Support Engineer (role)
- Manage RDS provisioning, restores, parameter tuning, and backups.
- Handle access, credential rotation, and connectivity issues.
- Diagnose performance problems and implement fixes (indexes, params).

4. Observability Engineer (role)
- Build and refine Prometheus alerts and Grafana dashboards.
- Implement tracing and correlate telemetry during incidents.
- Maintain alert runbooks and reduce noise.

5. Jenkins / Build Platform Admin (role)
- Maintain Jenkins agents/plugins/credentials and troubleshoot builds.
- Enforce image tagging, cleanup policies, and pipeline security scans.
- Audit access to artifact repositories and cloud resources.

6. Infrastructure as Code (Terraform) Engineer (role)
- Maintain Terraform modules and state hygiene.
- Detect drift, review infra PRs, and automate reusable infra patterns.
- Ensure infra changes adhere to security best practices.

7. Security & Access Steward (role)
- Migrate and protect secrets, enforce IAM least privilege, and perform audits.
- Run vulnerability scanning and integrate fixes into pipelines.

8. Collaboration & Documentation Lead (role)
- Maintain runbooks, document procedures, onboard new apps, and coordinate releases.
- Act as liaison across dev, QA, SRE, and security teams during incidents.

========================================================================================================
Bridging the Gap: The "Day in the Life"
If they ask, "What did you do yesterday?" have a story ready:
"I spent most of my day debugging a CrashLoopBackOff in our EKS staging environment. It turned out to be an OOM (Out of Memory) kill because the Resource Limits weren't configured correctly in the Helm chart. I adjusted the limits and updated our Prometheus alerts."
==============================================================================================


> "On a daily basis, I manage our Ubuntu-based EC2 fleet focusing on Performance Tuning and Security Hardening. For example, I manage services using Systemd Unit files to ensure high availability of our Jenkins masters and agents.
> I frequently handle Storage Orchestration, such as mounting EBS volumes and configuring /etc/fstab for persistence. When it comes to automation, I write Idempotent Shell scripts for system maintenance, which are triggered via CronJobs or Jenkins pipelines. For troubleshooting, I rely on tools like journalctl for log aggregation and netstat or tcpdump for resolving Network Latency or connectivity issues between our microservices. I also ensure that all our production instances follow the Principle of Least Privilege by managing sudoers and SSH access." 

==========================

I am responsible for Image Cleanup and Tagging policies to ensure our Docker Registry doesn't run out of storage and we always have clear versioning for rollbacks.

adding and tuning Trivy scan stages in Jenkins,

Trouble Shooting and Designing cicd pipelines according to project specifications and requested by team

Pipeline Maintenance: Monitoring the Health of Jenkins Agents to ensure they have enough disk space (checking for Docker image buildup) and cleaning old build logs.

Security Patching: Updating Jenkins Plugins and ensuring Credential Rotation for Nexus and Git tokens.
Optimization: Reviewing build times. If a pipeline takes 20 minutes, I optimize it using Parallel Stages or Docker Layer Caching.

Troubleshooting: Analyzing Console Outputs for failed builds and helping developers fix issues with their Jenkinsfile.

====================================================================================================


Infrastructure Drift Audit: Checking the daily terraform plan output to ensure no one made "out-of-band" (manual) changes in the AWS Console.

Module Versioning: Updating our Terraform Modules (e.g., updating the VPC module to include new CIDR ranges) and version-pinning them to avoid breaking changes.

State Management: Managing Terraform Workspaces and occasionally running terraform state rm or mv if resources were renamed or manually deleted.

Peer Review: Reviewing Pull Requests (PRs) for Infrastructure changes to ensure they follow Security Best Practices (e.g., no public S3 buckets).

Handling EKS operational req
  
Monitoring 

Add approval Gates etc..
