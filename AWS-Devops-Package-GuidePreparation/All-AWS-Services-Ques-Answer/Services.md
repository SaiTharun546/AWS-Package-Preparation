Here’s a simple, one-sentence explanation for each AWS service:

### Compute

*   **Amazon EC2**: Virtual servers in the cloud that you can rent to run applications.
*   **Auto Scaling Groups**: Automatically adds or removes EC2 servers based on traffic and demand.
*   **Amazon EKS**: A managed service to run Kubernetes, which helps you manage containerized applications.
*   **Amazon ECS / AWS Fargate**: A service to run Docker containers; Fargate is the "serverless" version where you don't manage the underlying servers.
*   **Amazon ECR**: A private Docker Hub, used to store, manage, and deploy your container images.
*   **AWS Lambda**: Lets you run code without thinking about servers; you just upload your code and it runs when needed.

### Storage

*   **Amazon S3**: An object storage service for storing and retrieving any amount of data, like files, images, and backups.
*   **Amazon EBS**: A virtual hard drive that you attach to a single EC2 server.
*   - **Amazon EFS**: A shared network file system that multiple EC2 servers can access at the same time.
*   **Amazon FSx for Lustre**: A super high-speed file system designed for heavy computing tasks like machine learning and big data processing.

### Databases

*   **Amazon RDS (PostgreSQL)**: A managed relational database service that handles tedious tasks like backups, patching, and scaling for databases like PostgreSQL.

### Monitoring & Observability

*   **Amazon CloudWatch**: The central monitoring service for AWS that collects logs, metrics, and lets you set alarms on your resources.
*   **AWS X-Ray**: Helps you trace and debug requests as they travel through different parts of your distributed application to find performance issues.
*   **AWS CloudTrail**: A logbook that records every single API call made in your AWS account for security auditing and compliance.
*   **AWS Config**: Tracks all changes made to your AWS resources and checks if they comply with your desired configurations.

### Security & Identity

*   **AWS IAM / STS / SSO**: The core security service for managing users, permissions, and roles to control who can do what in your AWS account.
*   **AWS KMS**: A service to create and manage the encryption keys used to protect your data.
*   **AWS Secrets Manager**: A secure place to store and automatically rotate secrets like database passwords and API keys.
*   **AWS Systems Manager (SSM)**: A unified tool to automate operational tasks like patching servers and securely accessing them without SSH keys.

### Networking

*   **Amazon VPC**: Your own private, isolated network in the AWS cloud where you can launch resources.
*   **AWS Transit Gateway / VPC Peering**: Tools to connect your different VPCs and on-premises networks together into a single, managed network.
*   **Route 53**: AWS's highly available DNS service that translates domain names (like `www.example.com`) into IP addresses.
*   **Elastic Load Balancing (ALB / NLB)**: Automatically distributes incoming application traffic across multiple targets, such as EC2 instances.
*   **Amazon API Gateway**: A service to create, publish, maintain, and secure APIs for your applications.

### Infrastructure as Code & Automation

*   **AWS CloudFormation**: Lets you define your entire AWS infrastructure in a text file (as code), so you can create, update, and delete resources in an automated and predictable way.
*   **AWS Batch / AWS ParallelCluster**: Services designed to help you run large-scale batch computing and high-performance computing (HPC) jobs efficiently.

=======================================================================================================
Here is a simple explanation of each AWS service, broken down by its purpose, architecture, usage, and key components.

### Compute

---

#### 1. Amazon EC2 (Elastic Compute Cloud)

*   **Use Cases**: Running virtually any application you would run on a normal server, such as websites, application backends, databases, or data processing tasks.
*   **Architecture**: EC2 provides virtual servers called **instances**. You rent these instances, which run in AWS's global data centers. You choose the operating system, CPU, memory, and storage, and it's connected to your private network (VPC).
*   **How to Create & Use**:
    1.  Go to the EC2 console and click "Launch Instance."
    2.  Choose an **Amazon Machine Image (AMI)**, which is a template (e.g., Ubuntu, Windows).
    3.  Select an **Instance Type** (e.g., `t2.micro`), which defines the CPU and memory.
    4.  Configure network settings (like which VPC and subnet to launch in).
    5.  Attach storage (**EBS volumes**).
    6.  Set up a **Security Group**, which acts as a firewall to control traffic.
    7.  Launch with a **Key Pair** so you can securely connect to it (e.g., via SSH).
*   **Components**: Instance, AMI, Instance Type, EBS Volume, Security Group, Key Pair.

---

#### 2. Auto Scaling Groups (ASG)

*   **Use Cases**: Automatically adjusting the number of servers to match application traffic, ensuring high availability by replacing unhealthy servers, and optimizing costs by running only the servers you need.
*   **Architecture**: An ASG manages a collection of EC2 instances. It works with CloudWatch alarms to monitor metrics like CPU utilization. When a threshold is breached, it automatically adds (scales out) or removes (scales in) instances based on predefined scaling policies.
*   **How to Create & Use**:
    1.  First, create a **Launch Template** that defines what kind of EC2 instance to launch (AMI, instance type, etc.).
    2.  Create an Auto Scaling Group, linking it to your Launch Template.
    3.  Set the `min`, `max`, and `desired` number of instances.
    4.  Define **Scaling Policies** (e.g., "add 2 instances if average CPU exceeds 70% for 5 minutes").
*   **Components**: Launch Template, Auto Scaling Group, Scaling Policies, Health Checks.

---

#### 3. Amazon EKS (Elastic Kubernetes Service)

*   **Use Cases**: Running large-scale, containerized applications using Kubernetes without the headache of managing the Kubernetes control plane (the "brain" of Kubernetes).
*   **Architecture**: EKS provides a fully managed, highly available Kubernetes **control plane**. You are responsible for the **worker nodes** (where your application containers run), which can be EC2 instances or serverless Fargate profiles. EKS is deeply integrated with the AWS ecosystem (VPC, IAM, Load Balancers).
*   **How to Create & Use**:
    1.  Use the AWS console or a tool like `eksctl` to create an **EKS Cluster**.
    2.  Create a **Node Group** (a set of EC2 worker nodes) that will register with the cluster.
    3.  Configure your local `kubectl` (the Kubernetes command-line tool) to communicate with your EKS cluster.
    4.  Deploy your containerized applications using standard Kubernetes manifest files (`kubectl apply -f your-app.yaml`).
*   **Components**: EKS Cluster (Control Plane), Node Group (EC2 Worker Nodes), Fargate Profile, IAM Roles for Service Accounts.

---

#### 4. Amazon ECS (Elastic Container Service) & AWS Fargate

*   **Use Cases**: Running Docker containers in a simple, AWS-native way. It's great for microservices, web applications, and batch jobs.
*   **Architecture**:
    *   **ECS** is a container orchestrator. You define your application in a **Task Definition** (a JSON file describing your containers). ECS runs and manages these tasks for you.
    *   **AWS Fargate** is a "serverless" compute engine for ECS. With Fargate, you don't manage any EC2 servers at all—you just define your container and its resource needs, and AWS runs it for you.
*   **How to Create & Use**:
    1.  Create a **Task Definition**, specifying the Docker image, CPU/memory, and port mappings.
    2.  Create an **ECS Cluster**, which is a logical grouping of resources.
    3.  Create a **Service** by specifying the Task Definition, desired number of tasks, and the **Launch Type** (either Fargate or EC2). ECS then automatically deploys and maintains the desired number of tasks.
*   **Components**: Cluster, Task Definition, Task, Service, Container Agent (for EC2 launch type).

---

#### 5. Amazon ECR (Elastic Container Registry)

*   **Use Cases**: A private, secure place to store and manage your Docker container images, similar to Docker Hub but integrated with AWS security.
*   **Architecture**: A fully-managed, highly available Docker registry service. Access is controlled via AWS IAM policies. It's the standard place to store images that will be deployed on ECS or EKS.
*   **How to Create & Use**:
    1.  In the ECR console, create a **Repository**.
    2.  From your terminal, authenticate your Docker client with ECR.
    3.  Tag your local Docker image with the full ECR repository URI.
    4.  `docker push` your image to the repository.
*   **Components**: Registry, Repository, Repository Policy (permissions).

---

#### 6. AWS Lambda

*   **Use Cases**: Running small, event-driven pieces of code without managing any servers. Perfect for API backends (with API Gateway), data processing (e.g., reacting to S3 file uploads), and chatbots.
*   **Architecture**: A "serverless" compute service. You upload your code as a **Lambda function**. AWS automatically handles everything needed to run and scale your code in response to events (called **triggers**). You only pay for the compute time you consume.
*   **How to Create & Use**:
    1.  In the Lambda console, click "Create function."
    2.  Write or upload your code (e.g., in Python, Node.js, Go).
    3.  Configure memory, timeout, and an IAM role for permissions.
    4.  Set up a **trigger**, such as an API Gateway endpoint or an S3 bucket event. When the trigger event occurs, Lambda executes your function.
*   **Components**: Function, Trigger, Event, IAM Role, Layers (for shared code/dependencies).

### Storage

---

#### 7. Amazon S3 (Simple Storage Service)

*   **Use Cases**: Storing virtually any type of file: images and videos for websites, data for analytics, application backups, and archives. It's incredibly durable and scalable.
*   **Architecture**: An object storage service. You store files as **objects** inside containers called **buckets**. Each object has a unique key (its name/path). It's not a file system; you access objects via an API or URL.
*   **How to Create & Use**:
    1.  Create a **Bucket** with a globally unique name.
    2.  Upload files (objects) to the bucket via the console, command line (AWS CLI), or an SDK.
    3.  Set permissions on the bucket or individual objects to control access.
*   **Components**: Bucket, Object, Key, Bucket Policy, Access Control List (ACL).

---

#### 8. Amazon EBS (Elastic Block Store)

*   **Use Cases**: Provides persistent block storage (like a hard drive) for use with a single EC2 instance. It's where you'd install an operating system, applications, or a database.
*   **Architecture**: A virtual disk that you attach to an EC2 instance. It exists independently of the instance, so the data persists even if the instance is terminated. You can take **snapshots** (backups) of EBS volumes and store them in S3.
*   **How to Create & Use**:
    *   EBS volumes are typically created and attached automatically when you launch an EC2 instance.
    *   You can also create a volume independently and attach it to a running instance.
*   **Components**: Volume, Snapshot, Volume Type (e.g., `gp3` for general purpose, `io2` for high performance).

---

#### 9. Amazon EFS (Elastic File System)

*   **Use Cases**: A shared file system for applications that need to be accessed by multiple EC2 instances at the same time. Ideal for content management systems, web serving, and shared code repositories.
*   **Architecture**: A fully managed NFS (Network File System) service. You create a file system and then **mount targets** (access points) in your VPC subnets. EC2 instances can then mount the file system just like a local network drive.
*   **How to Create & Use**:
    1.  Create an EFS file system.
    2.  Ensure the file system's security group allows inbound traffic on the NFS port from the security group of your EC2 instances.
    3.  On your EC2 instances, install the EFS mount helper and run the `mount` command to attach the file system.
*   **Components**: File System, Mount Target, Access Point.

---

#### 10. Amazon FSx for Lustre

*   **Use Cases**: High-performance computing (HPC) workloads like financial modeling, video rendering, and machine learning training that require extremely fast access to large datasets.
*   **Architecture**: A fully managed file system optimized for speed. It links directly to an S3 bucket, presenting the objects in S3 as files that can be processed at very high speeds. After processing, results can be written back to the S3 bucket.
*   **How to Create & Use**:
    1.  Create an FSx for Lustre file system, linking it to your S3 bucket.
    2.  From your EC2 instances, install the Lustre client.
    3.  Mount the file system to your instances and access the data as if it were on a local high-speed drive.
*   **Components**: File System, Data Repository (the linked S3 bucket), Mount Name.

### Databases

---

#### 11. Amazon RDS (Relational Database Service)

*   **Use Cases**: Running traditional relational databases like PostgreSQL, MySQL, or SQL Server without managing the underlying hardware or administrative tasks.
*   **Architecture**: A managed database service. AWS handles provisioning, patching, backups, and failover. You get an endpoint to connect your application to. It can be deployed in a highly available **Multi-AZ** configuration where a standby replica exists in another Availability Zone.
*   **How to Create & Use**:
    1.  In the RDS console, choose "Create database."
    2.  Select the database engine (e.g., PostgreSQL).
    3.  Choose an instance size and storage.
    4.  Set a master username and password.
    5.  Configure networking and security to allow your application servers to connect.
*   **Components**: DB Instance, DB Engine, Multi-AZ Deployment, Read Replicas (for scaling read traffic).

---

#### 12. Amazon Aurora

*   **Use Cases**: High-performance, large-scale relational database workloads that require higher availability and throughput than standard RDS. It's often used for critical enterprise applications.
*   **Architecture**: A cloud-native relational database compatible with MySQL and PostgreSQL. Its key feature is a distributed, self-healing storage layer that automatically replicates data across 3 Availability Zones, making it extremely durable and fast to recover from failures.
*   **How to Create & Use**:
    *   The creation process is nearly identical to RDS. You choose "Amazon Aurora" as the engine type. You connect your application to a **cluster endpoint**.
*   **Components**: DB Cluster, Cluster Endpoint (for writing), Reader Endpoint (for reading), Serverless v2 (auto-scales compute).

---

#### 13. Amazon OpenSearch Service (formerly Elasticsearch Service)

*   **Use Cases**: The same use cases as self-hosted Elasticsearch: log analytics, application monitoring, full-text search, and observability dashboards.
*   **Architecture**: A managed service that deploys, operates, and scales OpenSearch (or older Elasticsearch) clusters. It integrates with **OpenSearch Dashboards** (formerly Kibana) for visualization and is often paired with log shippers like Filebeat or AWS services like Kinesis Firehose.
*   **How to Create & Use**:
    1.  Create an OpenSearch **Domain** (which is a cluster).
    2.  Configure the number of nodes, storage, and access policies.
    3.  Set up a log shipping pipeline to send data to the domain's endpoint.
    4.  Access OpenSearch Dashboards via its URL to query and visualize the data.
*   **Components**: Domain, Node, Index, Shard, OpenSearch Dashboards.

### Monitoring & Observability

---

#### 14. Amazon CloudWatch

*   **Use Cases**: The central monitoring hub for all of AWS. It's used for collecting logs, tracking metrics (like EC2 CPU usage), and setting alarms to trigger automated actions.
*   **Architecture**: CloudWatch is a repository for metrics and logs. AWS services automatically send metrics to it. You can send custom metrics or application logs using the **CloudWatch Agent**. You can then create **Alarms** based on metric thresholds and visualize data in **Dashboards**.
*   **How to Create & Use**:
    1.  Metrics are collected automatically. For logs, install the CloudWatch Agent on EC2.
    2.  Go to the CloudWatch console to view metrics or search logs in **Log Groups**.
    3.  Create an **Alarm** by selecting a metric (e.g., `CPUUtilization`), setting a threshold, and defining an action (e.g., send a notification or trigger an Auto Scaling policy).
*   **Components**: Metrics, Logs, Alarms, Dashboards, Events (for triggering actions).

---

#### 15. AWS X-Ray

*   **Use Cases**: Debugging performance issues in distributed applications (like microservices). It helps you identify bottlenecks and errors by tracing a single request as it travels through multiple services.
*   **Architecture**: Your application uses the X-Ray SDK to send trace data to the X-Ray service. X-Ray collects these pieces of data (**segments**) and assembles them into a complete **trace**, which you can view as a **Service Map** that visualizes the path of the request.
*   **How to Create & Use**:
    1.  Integrate the X-Ray SDK into your application code.
    2.  Give your application's IAM role permission to send data to X-Ray.
    3.  In the X-Ray console, view the Service Map to see how services are connected and drill down into individual traces to analyze latency.
*   **Components**: SDK, Segment, Trace, Service Map, Annotations (for filtering traces).

---

#### 16. AWS CloudTrail

*   **Use Cases**: Answering the question "Who did what in my AWS account?". It's essential for security auditing, compliance, and troubleshooting operational issues by providing a log of all API activity.
*   **Architecture**: CloudTrail is a service that records every API call made in your account. These events are logged to a **Trail**, which can be configured to deliver the log files to an S3 bucket for long-term storage and analysis.
*   **How to Create & Use**:
    1.  A Trail is enabled by default for recent events. For a permanent record, create a new Trail.
    2.  Specify an S3 bucket where the log files will be delivered.
    3.  Go to **Event History** to view recent activity or query the log files in S3 (often using Amazon Athena) for detailed analysis.
*   **Components**: Trail, Event, Event History, S3 Bucket for log delivery.

---

#### 17. AWS Config

*   **Use Cases**: Continuously monitoring and recording the configuration of your AWS resources and evaluating them against desired rules. It helps with compliance, security analysis, and change management.
*   **Architecture**: AWS Config discovers your AWS resources and records their configuration as **Configuration Items**. It can track every change to a resource over time. You can define **Config Rules** (e.g., "EBS volumes must be encrypted") and the service will flag any non-compliant resources.
*   **How to Create & Use**:
    1.  Enable AWS Config and tell it which resource types to record.
    2.  Enable or create **Rules** to check for compliance.
    3.  View the dashboard to see compliant vs. non-compliant resources and explore the configuration history of any resource.
*   **Components**: Configuration Item, Configuration Recorder, Rule, Conformance Pack (a collection of rules).

### Security & Identity

---

#### 18. AWS IAM (Identity and Access Management)

*   **Use Cases**: The foundation of AWS security. It's used to control who (users, groups) or what (roles) can access which AWS resources.
*   **Architecture**: IAM revolves around four main concepts:
    *   **Users**: People or applications.
    *   **Groups**: Collections of users.
    *   **Policies**: JSON documents that define permissions (e.g., "Allow access to S3").
    *   **Roles**: Identities that applications or services can assume temporarily to get permissions.
*   **How to Create & Use**:
    1.  Create **Users** for people and **Roles** for applications (e.g., for an EC2 instance).
    2.  Create **Policies** that grant the minimum required permissions (principle of least privilege).
    3.  Attach policies to users, groups, or roles.
*   **Components**: User, Group, Role, Policy.

---

#### 19. AWS KMS (Key Management Service)

*   **Use Cases**: Creating, managing, and controlling the use of cryptographic keys that encrypt your data across AWS services (like S3, EBS, and RDS).
*   **Architecture**: A highly available and durable key management system. You create and manage **Customer Master Keys (CMKs)**. You don't get direct access to the keys; instead, you ask KMS to perform cryptographic operations on your behalf, and KMS logs every single use of a key.
*   **How to Create & Use**:
    1.  Create a CMK.
    2.  Define a **Key Policy** that controls who can manage and use the key.
    3.  When configuring an AWS service (like S3), select your CMK to encrypt the data.
*   **Components**: Customer Master Key (CMK), Key Policy, Data Keys.

---

#### 20. AWS Secrets Manager

*   **Use Cases**: Securely storing, retrieving, and automatically rotating secrets like database credentials, API keys, and passwords.
*   **Architecture**: A secure vault for your secrets. Your application, instead of having a password hardcoded, queries the Secrets Manager API to retrieve the secret at runtime. The service can also automatically rotate secrets (e.g., change a database password) without requiring a code change or restart.
*   **How to Create & Use**:
    1.  Store a new secret (e.g., a database password) in Secrets Manager.
    2.  Configure automatic rotation if the target service is supported.
    3.  Give your application's IAM role permission to read the secret.
    4.  In your application code, use the AWS SDK to fetch the secret by its name.
*   **Components**: Secret, Rotation Schedule.

---

#### 21. AWS Systems Manager (SSM)

*   **Use Cases**: A unified operational tool for managing your fleet of servers (both EC2 and on-premises). It's used for patching, running commands, and securely connecting to instances without needing SSH.
*   **Architecture**: A suite of tools that work via an **SSM Agent** installed on your managed instances. Key tools include:
    *   **Session Manager**: Provides secure shell access via the browser or CLI.
    *   **Run Command**: Executes commands or scripts across many instances at once.
    *   **Patch Manager**: Automates patching of operating systems.
    *   **Parameter Store**: Stores configuration data and secrets.
*   **How to Create & Use**:
    1.  Ensure the SSM Agent is installed and running on your instances and they have the correct IAM role.
    2.  The instances will appear in the **Managed Instances** list.
    3.  Use tools like **Session Manager** to start a secure session or **Run Command** to execute a script.
*   **Components**: Managed Instance, SSM Agent, Session Manager, Run Command, Patch Manager, Parameter Store.

### Networking

---

#### 22. Amazon VPC (Virtual Private Cloud)

*   **Use Cases**: The foundational networking service. It creates a logically isolated section of the AWS cloud where you can launch resources in a private network that you define.
*   **Architecture**: A virtual network that closely resembles a traditional on-premises network. Key components are:
    *   **Subnets**: Partitions of your VPC's IP address range, tied to a specific Availability Zone. Can be public (internet-accessible) or private.
    *   **Route Tables**: A set of rules that determine where network traffic is directed.
    *   **Internet Gateway (IGW)**: Allows public subnets to access the internet.
    *   **NAT Gateway**: Allows instances in private subnets to access the internet without being reachable from it.
*   **How to Create & Use**:
    1.  Create a VPC and specify its IP address range.
    2.  Create public and private subnets within the VPC.
    3.  Create an Internet Gateway and attach it to the VPC.
    4.  Create Route Tables to direct public traffic to the IGW and private traffic as needed.
*   **Components**: VPC, Subnet, Route Table, Internet Gateway, NAT Gateway, Security Group, Network ACL.

---

#### 23. AWS Transit Gateway / VPC Peering

*   **Use Cases**: Connecting multiple VPCs and on-premises networks together.
*   **Architecture**:
    *   **VPC Peering**: A direct, one-to-one connection between two VPCs. It's simple but becomes complex to manage at scale (a "mesh" of connections).
    *   **Transit Gateway (TGW)**: A central hub that acts as a cloud router. You connect all your VPCs and on-premises networks to the TGW, which simplifies network management by using a hub-and-spoke model.
*   **How to Create & Use**:
    *   **For Peering**: Create a peering connection request from one VPC to another, and the other VPC must accept it. Then, update route tables in both VPCs to direct traffic across the connection.
    *   **For TGW**: Create a Transit Gateway. Attach your VPCs to it. The TGW's route table then manages how traffic flows between the attachments.
*   **Components**: VPC Peering Connection, Transit Gateway, TGW Attachment, TGW Route Table.

---

#### 24. Route 53

*   **Use Cases**: AWS's Domain Name System (DNS) web service. It's used to translate human-friendly domain names (like `www.amazon.com`) into IP addresses. It also provides health checking and advanced routing policies.
*   **Architecture**: A globally distributed, highly available DNS service. You create a **Hosted Zone** for your domain and then create **Record Sets** within it (e.g., an 'A' record to point your domain to an IP address). It supports various routing policies like weighted, latency-based, and failover.
*   **How to Create & Use**:
    1.  Register a domain or transfer an existing one to Route 53.
    2.  Create a Hosted Zone for your domain.
    3.  Create records, such as an 'A' record pointing to your load balancer's DNS name or a 'CNAME' record.
*   **Components**: Hosted Zone, Record Set, Routing Policy, Health Check.

---

#### 25. Elastic Load Balancing (ALB / NLB)

*   **Use Cases**: Distributing incoming traffic across multiple backend targets (like EC2 instances) to improve scalability and availability.
*   **Architecture**:
    *   **Application Load Balancer (ALB)**: Works at the application layer (Layer 7). It's "content-aware," meaning it can route traffic based on the URL path or hostname (e.g., `/api` goes to one set of servers, `/images` to another). Ideal for web applications and microservices.
    *   **Network Load Balancer (NLB)**: Works at the transport layer (Layer 4). It's extremely fast and can handle millions of requests per second with very low latency. Ideal for TCP traffic and high-performance workloads.
*   **How to Create & Use**:
    1.  Create a load balancer (ALB or NLB).
    2.  Create a **Target Group** and register your backend targets (e.g., EC2 instances) with it.
    3.  Create a **Listener** that checks for incoming connection requests and defines a rule to forward traffic to your target group.
*   **Components**: Load Balancer, Listener, Rule, Target Group.

---

#### 26. Amazon API Gateway

*   **Use Cases**: Creating a secure and scalable "front door" for your application's backend. It's used to build and manage RESTful and WebSocket APIs that can be integrated with AWS Lambda, EC2, or any other web service.
*   **Architecture**: A fully managed service that handles traffic management, authorization, throttling, and monitoring for your APIs. You define **resources** (URL paths) and **methods** (like GET, POST). Each method is then integrated with a backend.
*   **How to Create & Use**:
    1.  Create a new API (e.g., REST API).
    2.  Define resources (like `/users`) and methods (like `GET`).
    3.  For each method, set up the **integration**, pointing it to your backend (e.g., a Lambda function).
    4.  Deploy the API to a **stage** (like `dev` or `prod`) to get an invocable URL.
*   **Components**: API, Resource, Method, Stage, Integration, Authorizer.

### CI/CD & Infrastructure as Code

---

#### 27. AWS CodePipeline, CodeBuild, CodeDeploy

*   **Use Cases**: A suite of tools to build a complete CI/CD pipeline on AWS for automatically building, testing, and deploying your application.
*   **Architecture**:
    *   **CodePipeline**: The orchestrator. It defines the stages of your pipeline (e.g., Source -> Build -> Deploy).
    *   **CodeBuild**: A managed build service. It compiles your source code, runs tests, and produces artifacts like a Docker image or a JAR file.
    *   **CodeDeploy**: A deployment service that automates deploying your application to EC2, ECS, or Lambda.
*   **How to Create & Use**:
    1.  Create a **CodePipeline** pipeline.
    2.  Configure the **Source** stage to pull code from a repository (e.g., GitHub).
    3.  Configure the **Build** stage using CodeBuild, pointing it to your source and defining build commands in a `buildspec.yml` file.
    4.  Configure the **Deploy** stage using CodeDeploy to push the built artifact to your servers.
*   **Components**: Pipeline, Stage, Action, `buildspec.yml` (for CodeBuild), `appspec.yml` (for CodeDeploy).

---

#### 28. AWS CloudFormation

*   **Use Cases**: The primary Infrastructure as Code (IaC) service on AWS. It allows you to model your entire infrastructure (VPCs, EC2 instances, databases, etc.) in a text file and provision it in an automated and repeatable way.
*   **Architecture**: You write a **template** (in YAML or JSON) that describes all the resources you want to create. You then upload this template to CloudFormation to create a **stack**, which is the set of provisioned resources. To update your infrastructure, you update the template and update the stack.
*   **How to Create & Use**:
    1.  Write a CloudFormation template file.
    2.  In the CloudFormation console, choose "Create stack" and upload your template.
    3.  CloudFormation will show you a preview of the changes and then provision the resources.
*   **Components**: Template, Stack, Change Set, Resource.

---

#### 29. AWS Batch / AWS ParallelCluster

*   **Use Cases**: Running large-scale batch computing and high-performance computing (HPC) jobs without managing complex infrastructure.
*   **Architecture**:
    *   **AWS Batch**: A managed service for running batch jobs. You submit a job, and Batch dynamically provisions the optimal quantity and type of compute resources (like EC2 or Spot Instances) needed to run it.
    *   **AWS ParallelCluster**: An open-source cluster management tool that makes it easy to deploy and manage HPC clusters on AWS. It sets up the scheduler (like Slurm) and the compute fleet for you.
*   **How to Create & Use**:
    *   **For Batch**: Define a Compute Environment, a Job Queue, and a Job Definition. Then, submit jobs to the queue.
    *   **For ParallelCluster**: Use the `pcluster` command-line tool with a config file to create, manage, and delete HPC clusters.
*   **Components**: Job, Job Queue, Job Definition, Compute Environment.

================================================================================================
