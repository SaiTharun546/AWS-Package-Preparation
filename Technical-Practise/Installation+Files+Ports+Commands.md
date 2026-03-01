Overview:
---------
In real-time production environments, we use Infrastructure as Code (IaC) to automate the setup and Plugin/API integrations to link the tools.
Setting Up the Foundation (Terraform & EKS)
In a real-world company, you don't install Jenkins first. You build the infrastructure using Terraform.
Setup: You write HCL modules to provision a VPC, IAM Roles, and an EKS Cluster.
Real-Time Tip: Companies use Remote Backends (S3 + DynamoDB) so the team can collaborate on the same state file.
Integration: Terraform outputs the cluster_endpoint and ca_certificate, which are used to configure kubectl and Jenkins.  

Terraform:
----------
Default Directory: No specific "home" directory. It works in whatever folder contains .tf files. It creates a hidden .terraform/ folder for plugins. 
Version Check: terraform version.
Access via Ubuntu: A standalone binary placed in /usr/local/bin.
Functionality: Infrastructure as Code (IaC) tool to provision cloud resources.
Mounting Volumes: Not applicable, but it manages the "creation" of volumes in AWS.
Ports: N/A (Uses HTTPS to talk to cloud APIs). 
Basic Commands: terraform init, terraform plan, terraform apply, terraform destroy.

Terraform (The Architect):
--------------------------
Setup: We don't "install" a server for Terraform; we use a binary. We manage versions using tfenv.
Folder Structure:
   terraform-project/
├── main.tf        # Root logic (calls modules)
├── variables.tf   # Variable definitions
├── outputs.tf     # Outputs (e.g., Load Balancer DNS)
├── providers.tf   # AWS, K8s provider config
├── terraform.tfvars # Actual values (Secret - don't commit)
└── modules/       # Reusable code (VPC, EKS, RDS) 

State Management: Never local. Always stored in S3 with DynamoDB Locking.

Terraform (The Architect)
=========================== 
Where/How: Running in the CI/CD Pipeline (Jenkins). We do not run terraform apply from local machines.
Version: v1.7.x or v1.8.x. 
File Structure:

main.tf: Core logic.
variables.tf: Input declarations.
outputs.tf: Exported values (e.g., VPC ID).
backend.tf: S3 and DynamoDB config.
terraform.tfvars: Environment-specific values (Dev/Prod).

Technical Vocabulary:
State Locking: Using DynamoDB to prevent concurrent execution.
Plan/Apply Cycle: The standard workflow.
Modules: We use a Centralized Module Registry for standardizing VPCs and S3 buckets.
Deep Question: "How do you handle secrets in Terraform?"
Answer: "We use sensitive = true in variables and fetch the actual values from AWS Secrets Manager using a data source.

Installing Jenkins (The CI Controller):
-----------------------------------------------
Companies host Jenkins on a dedicated Ubuntu EC2 instance or as a Pod in K8s.

Installation Steps (Ubuntu):
Java: sudo apt install openjdk-17-jdk (Jenkins requires Java).
Repo: Add the Jenkins Debian repo and key. 
Install: sudo apt install jenkins.
Initial Setup: Access port 8080, get the password from /var/lib/jenkins/secrets/initialAdminPassword, and install "Suggested Plugins."
Integration:
With Docker: Install the "Docker Pipeline" plugin. Add the jenkins user to the docker group (sudo usermod -aG docker jenkins).
With Git: Configure a Webhook in GitHub/GitLab to hit http://jenkins-url/github-webhook/ to trigger builds automatically on every commit.

Jenkins (The Engine):
==================================================================
Installation: In production, we run Jenkins on Ubuntu 22.04 as a Systemd service or as a StatefulSet in EKS.
Main Directory (JENKINS_HOME): Usually /var/lib/jenkins.
jobs/: Contains all job configurations and build history.
plugins/: Where .hpi or .jpi plugin files live.
nodes/: Configurations for your build agents/slaves.
workspace/: Where the code is actually cloned and built (this gets wiped often).
Target Folder: This is inside your code directory after a build (e.g., target/ for Maven, dist/ for Node.js).

Maintenance: Regularly cleaning the workspace and rotating logs using the Discard Old Builds strategy.

Jenkins: Hosting, Login, and Storage
-----------------------------------
How to Launch: Usually run as a Systemd service on Ubuntu or a StatefulSet in EKS.
Where it hosts: The master lives on an EC2/Server; builds run on Dynamic Build Agents (Slaves).
Manual Access: SSH into the Master node and use sudo su - jenkins.
Interview Answer:
> "Our Jenkins Master is hosted on an Ubuntu 22.04 LTS instance. If I need to access it manually, I SSH into the server and navigate to $JENKINS_HOME (usually /var/lib/jenkins).
> If the Disk is Full, I don't just delete files. I first identify the largest directories using du -sh * | sort -h. Usually, it's the jobs/ or workspace/ folder. I then expand the EBS Volume via the AWS Console, and then run sudo resize2fs /dev/xvda1 to extend the file system at the OS level without stopping the Jenkins service."

Jenkins
-----------------------------
Default Directory: /var/lib/jenkins (This is $JENKINS_HOME where all jobs, builds, and plugins are stored).
Version Check: jenkins --version or check the footer of the UI.
Access via Ubuntu: Accessed as a systemd service: systemctl status jenkins. Config file is at /etc/default/jenkins or /lib/systemd/system/jenkins.service.
Functionality: An automation server for CI/CD pipelines.
Mounting/Storage: Usually mounted on a dedicated high-performance EBS volume at /var/lib/jenkins to prevent the root partition from filling up.

Ports: Default is 8080. Agent communication usually happens on port 50000.
Basic Commands: systemctl restart jenkins, tail -f /var/log/jenkins/jenkins.log.

Useful diagnostic commands (run from the failing Jenkins agent)
---------------------------------------------------------------
- Test network connectivity:
  - curl -I -v http://nexus-host:8081/service/rest/v1/status
  - nc -vz nexus-host 8081
  - telnet nexus-host 8081 
- Test auth:
  - curl -u username:token http://nexus-host:8081/service/rest/v1/status
  - Use the exact credentials Jenkins uses (see credentials ID in the pipeline)
- Check disk on Nexus host:
  - ssh nexus-host
  - df -h 
  - du -sh /path/to/nexus/data/*  (or blobstore location)
- If running Nexus in k8s:
  - kubectl exec -it nexus-pod -- curl -I http://localhost:8081/service/rest/v1/status
  - kubectl logs nexus-pod 

Setting Up Nexus & SonarQube (Quality & Storage)
-----------------------------------------------
These are typically installed on separate Ubuntu instances or as specialized containers.
SonarQube Setup: Requires a PostgreSQL database. You unzip the distribution and run ./sonar.sh start.
Nexus Setup: Requires a large EBS volume mounted at /sonatype-work. Run as a service using systemctl.
Integration with Jenkins:
SonarQube: In Jenkins Manage Plugins, install "SonarQube Scanner." Under Configure System, add the SonarQube Server URL and a Security Token.
Nexus: In your Maven settings.xml or Jenkins Managed Files, define the Nexus Repository URL and credentials using withCredentials blocks in your pipeline. 

SonarQube:
==========
Default Directory: /opt/sonarqube.
Version Check: Found in the UI footer or sonar.properties file.
Access via Ubuntu: Accessed via browser. Logs are located in /opt/sonarqube/logs.
Functionality: Static Application Security Testing (SAST) and code quality analysis.
Mounting Volumes: Requires a persistent PostgreSQL database and a volume for data/extensions.
Ports: Default is 9000.
Basic Commands: ./sonar.sh start, tail -f logs/sonar.log.

Nexus (Sonatype Repository):
===========================
Default Directory: /opt/nexus (App files) and /sonatype-work/nexus3 (Data/Blob stores).
Version Check: Check the "About" section in the UI or look at the folder name in /opt.
Access via Ubuntu: Usually runs as a service. You can check the process using ps -ef | grep nexus.
Functionality: Artifact repository for storing Docker images, Maven JARs, and Helm charts.
Mounting Volumes: The /sonatype-work directory must be on a large, persistent volume because it holds all your binaries.
Ports: Default is 8081.
Basic Commands: ./nexus run or systemctl start nexus.

Deploying with Helm & Maven
---------------------------
Once the app is built and scanned, it needs to be packaged and deployed.
Maven: Used inside the Jenkinsfile (mvn clean package). It pulls dependencies from Nexus and creates a .war or .jar.
Helm: You create a "Chart" (a folder with YAML templates). Jenkins runs helm upgrade --install to deploy the app to EKS.

Helm:
=====
Default Directory: Configs and repositories are stored in ~/.config/helm and ~/.cache/helm.
Version Check: helm version.
Access via Ubuntu: Standalone binary in /usr/local/bin.
Functionality: The "Package Manager" for Kubernetes (templates for YAML).
Mounting Volumes: It manages the volumeMounts configuration inside Kubernetes templates.
Ports: N/A.
Basic Commands: helm install, helm list, helm repo add, helm upgrade.

Maven:
======
Default Directory: Local repository (Cache) is at ~/.m2/repository.
Version Check: mvn -version.
Access via Ubuntu: Installed via apt or manually. Used in Jenkins pipelines via sh 'mvn clean install'.
Functionality: Build automation tool primarily for Java projects.
Purpose: Resolves dependencies, compiles code, and packages it into JAR/WAR files.
Basic Commands: mvn clean compile, mvn package, mvn test.

ArgoCD (The GitOps Tool)
-----------------------
Setup: Installed as a set of deployments in the argocd namespace in EKS.
Maintenance: Syncing the Git repo with the Cluster.

Folder Structure in Git:
   gitops-repo/
├── apps/
│   ├── dev/
│   └── prod/
└── clusters/
    └── production-cluster.yaml 

Ubuntu (The Host OS)
--------------------
Default Directories: /etc (Configs), /var/log (Logs), /home (User data), /root (Superuser data).
Version Check: cat /etc/os-release or lsb_release -a.
Functionality: The base Linux distribution used to host DevOps tools and containers.
Mounting Volumes: Handled via /etc/fstab for persistence. Commands: lsblk (view disks), mount /dev/sdb1 /mnt (attach disk).
Ports: SSH default is 22.
Basic Commands: df -h (Disk space), top or htop (CPU/RAM), sudo apt update.

Ubuntu: System Access and Disk Management
----------------------------------------
Login: SSH using PEM keys (never passwords).
Manual Steps for Full Disk: Identify -> Expand -> Resize.
Interview Answer:
> "When an Ubuntu server hits 100% disk usage, the first thing I do is run df -h to see which partition is impacted and lsblk to see the physical block device mapping.
> If I need to create a new volume because the existing one can't be expanded, I attach a new EBS volume, find it using lsblk, and format it: sudo mkfs -t ext4 /dev/xvdf. Then, I create a mount point and update the /etc/fstab file to ensure the volume persists after a reboot."

Docker:
-------
Default Directory: /var/lib/docker (Stores images, containers, and local volumes).
Version Check: docker version or docker info.
Access via Ubuntu: Via the Docker CLI. Ensure your user is in the docker group to avoid using sudo.
Functionality: Containerization platform to package apps with dependencies.
Mounting Volumes: Done via the -v flag (e.g., -v /host/path:/container/path).
Ports: No default port for the engine itself, but containers map ports like -p 80:80.
Basic Commands: docker ps, docker images, docker logs -f <container_id>, docker system prune.

Docker (The Container)
======================
Where/How: Images are built in the Jenkins pipeline using Docker-in-Docker (DinD) and pushed to AWS ECR.
File: Dockerfile.
Key Directives:
FROM: Always use a specific version (e.g., python:3.9-slim), never latest.
COPY vs ADD: COPY is preferred for local files; ADD is for remote URLs/Tar extraction.
RUN: Used to install dependencies. We chain commands (&&) to reduce Layer Count.
USER: We switch to a non-root user for security.
Vocabulary: Multi-stage builds, Layer caching, Base Image, Container Registry.

Docker: Launch, Host, and Manual Access
--------------------------------------
How to Launch: We use docker-compose for local dev/testing and docker run with specific flags for isolation.
Where it hosts: On the Docker Engine (Host OS).
Technical Terms: Detached mode, Port mapping, Interactive TTY.
Interview Answer:
> "To launch a containerized app manually, I use docker run -d --name app-v1 -p 8080:80 --restart always my-image:latest. To troubleshoot an application crash inside the container, I use docker exec -it <container_id> /bin/bash. This gives me an interactive shell where I can check the application logs in /var/log or verify environment variables using the env command. If the container doesn't have bash, I use sh."

Python:
-------
Default Directory: System python is in /usr/bin/python3. Virtual environments can be anywhere.
Version Check: python3 --version.
Access via Ubuntu: Default shell access. Scripts are run as python3 script.py.
Functionality: Scripting language for automation, API calls (Boto3), and data processing.
Purpose: Used in DevOps for AWS Lambda, custom Jenkins scripts, and infrastructure auditing.
Basic Commands: pip install <package>, python3 -m venv venv, pip freeze > requirements.txt.

EKS (Elastic Kubernetes Service)
--------------------------------
Default Directory: Kubernetes doesn't have a "directory" on your laptop besides ~/.kube/config (Kubeconfig). On worker nodes, kubelet files are in /var/lib/kubelet.
Version Check: kubectl version --short.
Access via Ubuntu: Using the kubectl binary after configuring AWS CLI credentials.
Functionality: Managed Kubernetes service for orchestrating containers.
Mounting Volumes: Uses Persistent Volume Claims (PVC) which dynamically provision EBS/EFS.
Ports: API Server uses 443. Pods use whatever ports are defined in their Service (e.g., 80, 443, 3000).
Basic Commands: kubectl get pods, kubectl describe node, kubectl logs <pod_name>.

EKS (Kubernetes): Application Hosting and Access
-----------------------------------------------
How to Launch: kubectl apply -f deployment.yaml or helm install.
Where it hosts: On Worker Nodes (EC2 instances).
Manual Access: Use kubectl exec.
Interview Answer:
> "Apps in EKS are hosted as Pods across a distributed cluster of worker nodes. To launch, we trigger our Jenkins pipeline which uses Helm to deploy the manifests.
> If I need to login to a pod to debug a database connection, I use:
> kubectl exec -it <pod_name> -n <namespace> -- /bin/sh.
> If a Pod is failing due to storage issues (Pending state with 'failed to attach volume'), I check the Persistent Volume Claim (PVC). If the volume is full, I update the spec.resources.requests.storage in the PVC YAML. Since we use the AWS EBS CSI Driver, it supports dynamic volume expansion, so the underlying EBS volume grows automatically when I apply the change." 

Kubernetes / EKS (The Orchestrator):
-----------------------------------
Setup: Provisioned via Terraform.
Maintenance:
Node Groups: Patching AMIs monthly.
Add-ons: Keeping vpc-cni, kube-proxy, and CoreDNS updated via the AWS Console or CLI.
Key Files:
~/.kube/config: Your local "passport" to the cluster.
Manifests: YAML files for Deployments, Services, and HPA.

Helm (The Package Manager)
--------------------------
Folder Structure:
   my-chart/
├── Chart.yaml          # Metadata (Version name)
├── values.yaml         # Default variables (The most important file)
├── templates/          # K8s YAMLs with {{ .Values }} placeholders
└── charts/             # Sub-dependencies

Usage: helm upgrade --install <name> ./my-chart -f values-prod.yaml

Ingress (The Gatekeeper):
-------------------------
Setup: Installed via Helm (usually Nginx Ingress Controller).
Configuration: * Ingress Class: Tells K8s which controller to use.
Annotations: Very important. (e.g., kubernetes.io/ingress.class: nginx or alb.ingress.kubernetes.io/scheme: internet-facing).
Maintenance: Monitoring SSL certificate expiry in AWS Certificate Manager (ACM).

Kubernetes / EKS (The Engine)
-----------------------------
Where/How: AWS EKS (Managed Control Plane) with Managed Node Groups (Data Plane).
Version: 1.29 or 1.30.
Port Map: * 443: K8s API Server.
10250: Kubelet.
30000-32767: NodePort range (though we use ALBs instead).

File Structure (Helm):
Chart.yaml: Metadata.
values.yaml: The file you actually update to change replicas/images.
templates/: The YAML manifests (Deployment, Service, HPA).
Directives/Attributes:
imagePullPolicy: IfNotPresent: To save bandwidth.
nodeSelector: To pin pods to specific instance types.
livenessProbe / readinessProbe: To handle self-healing.

Git/GitLab (The Source)
-----------------------
Where/How: SaaS (GitLab.com) or Self-managed on an EC2.
Workflow: GitFlow or GitHub Flow (Feature branching).
Technical Terms:
Merge Request (MR) / Pull Request (PR): For code review.
Webhooks: To trigger Jenkins when code is pushed.
Squash and Merge: To keep the commit history clean.
Protection Rules: Preventing direct pushes to the main branch.

Prometheus & Grafana (The Eyes)
-------------------------------
Prometheus Setup: Usually installed via kube-prometheus-stack Helm chart.
Storage: Needs a Persistent Volume (PV) to keep historical metrics.
Grafana: Connected to Prometheus as a "Data Source."
Main Files:
prometheus.yml: Configures "Scrape Jobs" (who to monitor).
Dashboards: Exported as .json files.

Real-Time Integration Flow (The "Golden Pipeline")
--------------------------------------------------
Developer pushes code to Git.
Git Webhook triggers Jenkins.
Jenkins uses Maven to build and SonarQube to scan code.
Docker builds the image and pushes it to Nexus (as a Docker Registry).
Jenkins uses Helm to deploy that image to EKS.
Python Scripts run at the end to send a Slack notification or perform a health check on the EKS endpoint.
Technical "Must-Know" for Interviews:
Authentication: All integrations use API Tokens or SSH Keys, never plain passwords.
Security Groups: Jenkins (Port 8080) must have permission to talk to SonarQube (Port 9000) and Nexus (Port 8081).
State: Terraform manages the Servers, Helm manages the Applications.

Summary Cheat Sheet (Technical Actions)
---------------------------------------
| Task | Tool | Technical Command / Action |
|---|---|---|
| Manual Login | Docker | docker exec -it <id> /bin/bash |
| Manual Login | EKS/K8s | kubectl exec -it <pod> -- /bin/sh |
| Check Logs | Linux | tail -f /var/log/syslog or journalctl -u jenkins |
| Full Disk | AWS/Linux | lsblk -> growpart -> resize2fs (Ext4) or xfs_growfs (XFS) |
| Check Connectivity | Any | telnet <ip> <port> or curl -Iv <url> |

