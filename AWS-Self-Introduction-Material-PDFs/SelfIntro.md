Hi, I’m Sai Tharun, I’ve been working at ValueLabs for over 3 years as a DevOps/DevSecOps engineer. 
I have completed my engineering at VITS, Kavali. I have extensive experinece and My skill set included jenkins , AWs cicd services like code build ,code pipeline ,Blue-Green & Canary deployment for build and automate CI/CD pipelines and Terraform for automating infra on  AWS with  EC2, ECS Fargate, EKS, RDS, VPC etc..and integrating the security automation with Trivy, AWS Secrets Manager, AWS KMS  and docker, k8s , eks for conternaizing the applications and for  ovservability  I have worked with Prometheus, Grafana,  AWS CloudWatch, Logging ..

My daily routine includes like :
simplifying onboarding applications, handling feature tickets, and monitoring services, while collaborating effectively with cross-functional teams , Modernizing the applications


This is basic info about me.

--------------------------------------------------------------------------------------

Hi, I’m SaiTharun. I’ve been at ValueLabs for over three years as a DevOps/DevSecOps engineer, 
primarily supporting the MedRevise WebMD HealthPlatform and helping modernize the 
StockHubPortal delivery pipeline. I build and automate CI/CD pipelines, provision infrastructure with 
Terraform, and deploy containerized applications to ECS/Fargate and EKS. I also integrate security 
scanning and secrets management into pipelines. On MedRevise I helped move a manually deployed 
EC2 app to containerized, automated deployments—reducing deployments from hours to minutes and 
improving reliability and observability. I focus on pipeline stability, incident response, and enabling 
teams with runbooks and access.

====================================================================================================
 This is SaiTharun. I’ve been working at ValueLabs for over 3 years as a DevOps/DevSecOps engineer. 
I have completed my engineering at VITS, Kavali. I have extensive experience and my day-to-day 
work includes building and automating CI/CD pipelines, managing cloud infrastructure on AWS using 
various services, and containerizing applications using Docker and Kubernetes, integrating security 
automation and mechanisms using Trivy and AWS Secrets Manager. We collaborate with dev and 
platform teams to simplify onboarding and limit access to what's necessary. This is basic info about me.

When coming to the project details:

Team context:
We work for Client : webMD project its is one of  large-scale project in my company  with over 400 members and multiple teams.Coming to my team , 
We are a team of 11 members.  We act as a centralized DevOps support team for multiple product/development teams including healthcare, logistics, and retail. We operate as a trusted partner for application onboarding, infrastructure provisioning, and release enablement.

 We handles 3 to 5  teams specifcally and Support others . We coordinate closely with the WebOps team (they manage sensitive data and permissions); several dependencies rely on them.

 We receive requests via Jira and UTrack for tasks such as:- 
 Setting up or troubleshooting CI/CD pipelines
 - Resolving deployment failures or URL issues
 - Creating/updating AWS resources via Terraform
 - Onboarding new microservices with full lifecycle support
 - Giving necessary permissions to the devs- Security and performance related issues and management

 Project model and ownership
 Our team follows a shared-ownership model where each member is the primary owner of one 
application and supports others. I own the Health-Review app — when incidents occur I take initiative 
first and then coordinate with the development team to identify root cause, and with my team members 
to diagnose and resolve issues.

Project Name: WebMD-HealthPlatform
About the MedRevise Application:

Our product is a premium healthcare review and appointment platform built with Next.js (frontend), 
Node.js (backend) and Amazon RDS (relational DB). It allows patients to book appointments with 
doctors and review everything related to healthcare — providers, services, products, insurance plans, 
apps, diet plans and health resources — only on a subscription basis. Some content is managed in
house and some is pulled from trusted third-party providers.

 When I joined the WebMD CDM team:
 They introduced the MedRevise App which was being onboarded at staging and prod levels and 
initially it was deployed manually on EC2 instances with:- No CI/CD, no monitoring, causing frequent outages- Each release required SSH and manual config changes- Poor observability, and recurring configuration issues 


 I got a chance to take initiative and actively worked along with the team for end-to-end modernization 
of the MedRevise App where we did a lot of things like:-

 We used GitHub for version control and implemented CI/CD with AWS CodePipeline/CodeBuild — 
the pipeline runs unit tests, executes Trivy image scans, and automates deployments.

- Containerized the Next.js frontend and Node.js backend using Docker (multi-stage) where i have 
encountered lot of issues and fixing them like I can say missing .dockerignore files leading to oversized images, Identifying and removing large files or directories. No Space Left on Host While building , faced spaced out issues errors and adressing those issues by using  multistage docker files , .dockerignore files, corrected health checks, increased EBS volume size, and updated Docker Hub credentials.
Cleaning up Docker cache with docker builder prune -a -f and docker system prune -f.
Removing host OS caches and logs, such as apt caches and systemd journal logs.
Identifying and removing large files or directories.
Aggressively cleaning up Docker with docker system prune -a --volumes -f.
Moving Docker data to a larger EBS volume.


- Migrated infrastructure to AWS ECS (Fargate) behind an ALB, with blue/green deployments for zero 
downtime where I feel wiered bcoz, even the health checks and Tasks are healthy , 

- Automated provisioning with Terraform (VPC, subnets, ECS, RDS, Route53, ECR). , where we faced the issues with Configuration drifts while team is working paraellely at same time , So we integrated the s3 as backend and deadloack 
- Secured secrets using AWS Secrets Manager and enforced least-privilege IAM roles.
- Set up CloudWatch alarms and Grafana dashboards for observability and completed production 
hardening. 
Result: deployments reduced from hours to minutes; improved reliability and observability.


StockHubPortal:

 StockHubPortal  , It is one of micro service application that we handled , where it centralizes all admin data related to products and inventory — such as analysis, supplementary details, supply details, delivery details, and expiry date tracking. This service is only for admin users.
Inventory Service: This service manages the inventory levels, tracks stock movements, and provides APIs for other services to consume.
Order Service: This service handles all order-related functionality, such as placing orders, canceling orders, and tracking order status. product tracking. It provides alerts, compliance checks, reporting, and analytics so administrators can optimize replenishment, monitor product health, and make data-driven decisions.


When coming to the StockHub project: 
 I was involved and supported this project along with my primary MedRevise project. In this project, we 
introduced Nexus for centralized artifacts, containerized microservices with multi-stage Dockerfiles, 
and automated builds and releases with Jenkins. Images were scanned with Trivy and pushed to 
Nexus/ECR, Helm charts were used to deploy to EKS, and Terraform provisioned the infrastructure — 
which made releases faster, more reliable, and more secure. Automated Jenkins backup/restore was 
implemented using AWS EBS snapshots for disaster recovery.

My primary role involves handling feature tickets and working closely with the development team: 
adding and tuning Trivy scan stages in Jenkins, troubleshooting pipeline failures and modifying/adding 
stages as needed, assisting teams with Dockerfile and Helm chart improvements, granting and auditing 
access to Nexus/EKS resources, handling EKS operational requests (replica/HPA changes), responding 
to incidents via monitoring alerts, and producing onboarding docs and runbooks so teams could adopt 
the new pipeline easily — ensuring seamless integration, automated delivery, and reliable deployments 
of StockHubPortal. 

 Key activities:- 
 - Managed Nexus for Java dependencies- Containerized services with Docker and Dockerfiles
 - Implemented Trivy scanning in CI/CD- Provisioned AWS infrastructure using Terraform (VPC, EKS, IAM, ECR)
- Deployed to EKS using Helm charts with versioned releases
- Automated Jenkins backup/restore using AWS EBS snapshots for disaster recovery
 Along with that, I have been involved in handling/supporting other teams.

 AI & Innovation contributions:

Apart from these, I also contributed to AI innovation at ValueLabs, like building an AI-powered 
Dockerfile generator internally for a team and a VS Code extension globally, and actively participating 
in GenAI initiatives that help automate DevOps tasks.
 Achievements:- Built a conversational AI assistant that generates production-ready Dockerfiles based on runtime- Developed a VS Code extension using vanilla JavaScript that provides contextual code suggestions 
and workflow automation- Implemented data indexing for LLMs to enable natural language queries on DevOps documentation- Contributed to the Aide-Agent platform, earning the Aide-Agent-Certified Engineer badge
-----------------------------------------------------------------------------------------------------
Releasing Process: 

We follow a two-week sprint cycle, and our release process is tightly integrated with our Agile methodology. At the end of each sprint, we have a release window where we deploy our changes to production.


To ensure a smooth release process, we maintain a release document in Confluence, which serves as a single source of truth for all release-related information. Our release engineer is responsible for maintaining this document and ensuring that all necessary steps are followed.


Before each release, we schedule a release review call with all  developers, QA engineers, and project managers. During this call, we review all pending merge requests (MRs) to ensure that they are properly tested, reviewed, and approved. This helps us catch any potential deployment issues or broken functionality before they reach production. 

We also use a release tracking tool to monitor the progress of our releases and ensure that all necessary steps are completed. This includes verifying that all MRs are properly deployed, and that all necessary testing has been completed.


In terms of best practices, we follow a set of guidelines to ensure that our releases are stable, reliable, and meet our quality standards. This includes:

- Ensuring that all code changes are properly reviewed and tested before deployment
- Verifying that all dependencies are up-to-date and compatible with our codebase
- Conducting thorough testing, including automated tests and manual QA 
- Monitoring production logs and metrics to identify any issues 
- Priority Based , Adding Labels , Tags , Detailed Steps for each ticket. 
- Having a rollback plan in place in case of any issues 
- Necessary Approavals  
By following these best practices and maintaining a rigorous release process, we're able to ensure that our releases are reliable, stable, and meet the needs of our users.

----------------------------------------------------------------------------------------------------------
Is it micro service?

Our team works with a hybrid setup I can say : Bcoz, See our team mainly act as CentralisedDevOpsTeamSupport.
some components were modernized into microservices And  worked on a mix of monolithic and microservices-based applications. 

One of the project I  Primarly owned and worked on was a single, monolithic application, a health review app that allowed users to book appointments with doctors.

On the other hand, I've also worked on a with micro service application -  a stock hub Portal  application that was built using a microservices architecture. 
The application had multiple services, including an Admin Service, Inventory Service, and Order Service, each responsible for a specific business capability.

These services are independently deployable and scalable, and they communicate with each other using RESTful APIs.

Here's an example of how they work together:

- When an admin user updates the inventory levels, the Admin Service calls the Inventory Service to update the stock levels.
- When a customer places an order, the Order Service calls the Inventory Service to check the availability of the product and update the stock levels.
- The Order Service also calls the Admin Service to notify the admin about the new order.

As A DevOps Enginner:
We followed a dependency management and semantic versioning approach  where we manage dependencies between services.

The Admin Service has a version number of 1.2.3.
- The Inventory Service depends on the Admin Service version 1.2.3.
- The Order Service depends on the Admin Service version 1.2.3.
- When a developer makes a change to the Admin Service, they update the version number to 1.2.4.
- The CI/CD pipeline triggers a build and deployment of the Admin Service, Inventory Service, and Order Service.
- The Inventory Service and Order Service are updated to depend on the Admin Service version 1.2.4.

 For example,  used a tool like Maven manage dependencies between services. And Automated in Jenkins CICD pipelines  manage the dependencies between services.When a change is made to one service, the pipeline can trigger a build and deployment of the affected services.

---------------------------------------------------------------------------------------------------------
Who is your customers ? What about Agile metholodoly ? StakeHolders ? Is servvce Based company?

 We work for webMD project  a large-scale project with over 400 members and multiple teams. Our customers are the stakeholders who have intrested in this project, and they are typically includes the clients, projectManager, business analysts and other team memmbers 


As a developer, I don't typically communicate directly with the end-users, but I do work closely with the Client  and the business team to understand their requirements and provide updates on the project's progress.

We follow an Agile methodology, and we have regular stand-ups , MonthlyCalls wth stakeHolders with the team to discuss the project's progress, address any blockers, and plan our next sprint.
 We also have regular meetings with the Clients , InternalCalls to demonstrate the progress, gather feedback, and prioritize the requirements.

In terms of communication, we use tools like Slack, JIRA, and Confluence to stay connected with the team and the stakeholders. We also have a dedicated business analyst who acts as a liaison between the development team and the stakeholders, ensuring that everyone is on the same page.

As a developer, I also participate in  sprint planning, and retrospectives to ensure that I'm aligned with the team's goals and objectives.

====================================================================================================
handling DB:

 The MySQL container initializes itself using MYSQL_* environment variables and creates the 
database and user. The backend is configured with matching DB_HOST/DB_USER/DB_PASS and 
simply connects to the running database and uses ORM methods to create tables and insert rows. If we 
point the backend at RDS instead, the behavior is the same — the backend connects to the remote DB
--------------------------------------------------------------------------------------------------------

--------------------------------------------------------------------------------------------------------
 Thanks to previous organization 

Share your reason for job change, Relate to your career goals

Example:

I am thankful to my previous organization, because i have learnt a lot of things from there. According to me changes are necessary for everyone to enchance your skills , Seeking new challanges, I desire to work on different projects , technologies ,for different roles.

Knowledge & personal growth & financial growth. Your organization is a good platform where I can learn more.

--------------------------------------------------------------------------------------------------------

Thank you for the time. I am very exited about the opprtunity to bring my devOps exp for contibuting to the team . Thanks!

======================================================================================================

======================================================================================================
My daily routine starts with :

checking for alerts and notifications in my Mail, which trigger from monitoring tools. I then proceed to validate these alerts by analyzing logs in Kibana. I apply specific queries and filters to the relevant time frame to pinpoint the issue. Next, I use Grafana to examine dashboards and metrics, identifying the root cause, whether it's a pod issue, application-level error, or memory concern. I then collaborate with development and performance teams to ensure timely resolution. Additionally, I actively contribute to improving monitoring systems by adding necessary metrics, optimizing logging for cost efficiency, and creating comprehensive dashboards.

====================================================================================================

