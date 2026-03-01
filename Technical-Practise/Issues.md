Issues:
===================================
While Conternarizing the Services, fe and BE ,Applications  using Dockers where i have 
================================
encountered lot of issues and TroubleShooting them like :

1) Forgot to use the  .dockerignore files leading to oversized images
2) I observed that , While Pulling the Images and Building , It was taking too much time  to complete the building process , To optimize further ,I had Identified and removed the unused large files or directories , Used the Multi-Stage Docker files , Increase and attached the  EBS volume size on the spaceout issue on Host (ec2)
3) Moved Docker data to larger EBS volumes And  
4) Removing host OS caches and logs, such as apt caches and systemd journal logs using docker commands system prune - a 
5) Security Related Issues : ECR permissions , Running as NON-root user doen't have necssary permissions to run the application.
6) For our application , By default  its have the root permissionsfor running , So, We need to might check config or find workarounds by modifying the entry point command .

Advantages:

even attacker explots/vulnerbiality , They won't be escalate to root /host . Security .Fewer permissions only . DO not have all permissions on host 

NODE_ENV=production --> is for It is a configuration that tells the npm install command to skip development tools.It will acts and secirity and more perfomanc etc..
 Finally I have realised that It always better to create a dedicated user and group with in docker file by using the USER instruction and switch that user and  run as Non-root user.


 Sample for reference:

 # Stage 1: Build stage (install dependencies and compile if needed)
FROM node:20-alpine AS build
WORKDIR /usr/src/app 

# Copy package.json and lock files to leverage Docker cache
COPY package*.json ./ 

# Install all dependencies (including devDependencies if you have a build step like TypeScript compilation)
RUN npm ci 

# Copy the rest of the application code
COPY . . 

# If you have a build script (e.g., for TypeScript or a frontend framework), run it here
# Example: RUN npm run build

# Stage 2: Production stage (lean image for runtime)
FROM node:20-alpine AS production
WORKDIR /usr/src/app 

# Set production environment variables
ENV NODE_ENV=production

# Only install production dependencies
COPY package*.json ./
RUN npm ci --only=production

# Copy built artifacts from the 'build' stage to the 'production' stage
# Adjust the source path (e.g., /usr/src/app/dist) if you used a build step in Stage 1
COPY --from=build /usr/src/app .

# Expose the port your app listens on (e.g., 3000 for a real-time server)
EXPOSE 3000

# Use a non-root user for enhanced security
USER node

# Command to run the application (use exec form for proper signal handling)
CMD ["node", "index.js"]

=========================================================================================================

During deployment and Migration to ECR to ECS :
==================================================

I have encouterd lot of issues like :

1) Tasks are getting failed to start the application and After investigaion found that ECR doesnt have right permissions to the Task excutionRole and Assigned a Valid permissions to the CodePipeline,Deploy,Build li(ecr:GetAuthorizationToken, ecr:BatchGetImage, s3:GetObject if artifacts in S3).

2) After the post deployment , Deployment scuceeds , but app frequent crashes and restarts 
Validated the memory issues leaks or 
resource exhaustion 
profile the Application memory usage and Optimize resource utiloxzation
Recent code changes , dependecies amd bugs and Any big quieures 

Summary :
----------

- While Migrating and deployed to  infrastructure to AWS ECS (Fargate) behind an ALB, with blue/green deployments for zero downtime where I faced a lot of issues like :

Since our build artifacts are in S3, CodeBuild will need permissions to read and write to that S3 bucket (s3:GetObject, s3:PutObject, etc.). For CodeDeploy, it requires permissions to interact with ECS for deployments, like ecs:RegisterTaskDefinition, ecs:CreateService, and ecs:UpdateService. And CodePipeline needs permissions to orchestrate the entire process, including invoking CodeBuild and CodeDeploy, and accessing the S3 bucket.

To be specific, for CodeBuild, you'll need permissions to s3:GetObject, s3:PutObject, and other related actions to access the S3 bucket for artifacts. CodeDeploy requires permissions such as ecs:RegisterTaskDefinition, ecs:CreateService, and ecs:UpdateService for deployment management. Lastly, CodePipeline needs permissions to tie everything together, including accessing S3 and invoking the other tools. Does that cover what you needed?


3) One of channge I faced like Services marked as health But App is not reachble Throwing the 503 error , It took time for me to investigate on this : 

Where I have validate the Network path , ContainerPorts in taskDef , Checked by login to container using CURL and Finaly found that Container app listening only on localhost (127.0.0.1) instead of 0.0.0.0. , App startup time longer than health check / deregistration delay causing intermittent errors.,CORS, application-level auth, or routing misconfiguration (e.g., expecting a different Host header).


4) Issue: Blue/green deployment failed to shift traffic (new targets shown unhealthy)
How I fixed and validated:
- Cleared the browser cache Fixed with Corrected ALB health-check path/port, increased health-check timeout/grace period, and fixed listener rules to point to the correct target group used by CodeDeploy.

- Automated provisioning with Terraform (VPC, subnets, ECS, RDS, Route53, ECR). 
====================================================================================================
Terraform Issues :
===================
Since While We are working with Team for the updating the Infra using terraform , 

We sustained that there is a need of state file which should be used on backed as s3 and DynamoDB state for locking . Then We have moved to  s3 backend  
 
Moved state to an S3 backend and enabled DynamoDB state locking; updated CI to use the backend credentials.

4) - Secured secrets using AWS Secrets Manager and enforced least-privilege IAM roles.|
========================================================================================================
Removed  All Secrets from code,repositories or config files into AWS Secrets Manager. Rewrote apps to fetch secrets via the Secrets Manager API (or AWS SDK/SecretCache). at runtime .
Issue: Secrets hard-coded in repositories or config files 

And Faced that I am not able to rotate the secrets And Where I have enebled the seceret manager automatic rotation for DB password , secrets , api keys , and collbrated with developers to change the handling of secrets at application level. 

5) Set up CloudWatch alarms and used the Grafana dashboards for observability and completed production 
=========================================================================================================
hardening with team support ..

While working on observaibility , we observed that some of the Missing application/custom metrics in CloudWatch (no business / custom telemetry) where we colabrated with developers and provided a few inputs and Instrumented the Applications to emit to the cloudWatch metrics via SDK , Apis and then added a dashboard panel per new metric. 

And  Missing few alerts related to false positives and Routed critical alerts to pager and informational ones to Mail and while integrating with Grafan :
dashboards blank and permission issues so where i observed that an IAM role for Grafana with least-privilege CloudWatch read permissions and ensured Grafana’s data source used that role (or correct credentials). Ensured region selection matched metrics/logs region and enabled CloudWatch metrics insights as needed. Rebuilt dashboards with templated variables and query time ranges. 

Result: deployments reduced from hours to minutes; improved reliability and observability.Where we have able to reduce the build times , optimizations, reucing deployments and for high avalibiality and roll back strtgys used blue green deploymmet , and high avaliabilty and Autoscaling and then we able to improved security and improvide realiability and observability .
===================================================================================================

Q1:Why S3 env-file 403?

Throwing 403 error when accessing s3 object/buckets  indicates a permissions issue. Here are some possible reasonthat throws a  403 error due to lack of correct access

First we need to debug/validate/check/look /inspect/confirm:

Bucket Policy: The bucket policy may be denying access to the bucket or object.
IAM Policy: The IAM policy associated with the user or role trying to access the bucket or object may not have the necessary permissions.
ACLs (Access Control Lists): The ACLs on the bucket or object may be restricting access.
Object Ownership: The object may be owned by a different AWS account, and the current account does not have access to it.
KMS Encryption: The object may be encrypted with a KMS key, and the current user or role does not have access to the key.
S3 Bucket Versioning: The bucket may have versioning enabled, and the current user or role does not have access to the specific version of the object.
Request Signature: The request signature may be invalid or missing, causing the request to be denied.

=====================================================================================================

Q2: KMS is failed.

First we need to validate the container logs for AccessDenied errors.And then 

Check container logs for AccessDenied errors.And check in CloudTrail Who is called GetSecretValue? Did KMS return AccessDenied? Verify the  KMS Key Status- Is it enable or deleted and Check KMS Service Status and Check IAM Policy that who is associated with the user or role and Having neccesary permissions for KMS?And Check KMS Key Policy - Is it accesible or not and Monitor KMS Metrics to detect issues before they become critical .Fix the key policy or role, then redeploy.

==========================================================================================================

Prod Outage:*** 
===============

Here's the incident rephrased in simple English:

The Problem:

One day, our website stopped working, and users were getting error messages (503s). While investigating 
I Have validated the cloudwatch metrics, service metrics etc.. found that a service (ECS) wasn't working properly, and the load balancer (ALB) was showing errors.

What We Did:

I quickly checked the system and found that the service was trying to load a static website file  from Amazon S3, but was getting "Access Denied" errors. I checked the logs and found that the service was using the wrong security key (KMS key) to access the file.


The Fix:

I updated the security key to allow the service to access the file, and then restarted the service. This fixed the problem, and the website started working again.

What We Learned:

We learned that we need to make sure our services have the right security keys to access the files they need. We also added some new checks and alerts to catch similar problems in the future.


Next Steps:

We'll keep an eye on the system to make sure it's working properly, and we'll update our procedures to handle similar problems more quickly in the future.


For interview purposes, you can mention:

"I helped resolve a production outage by identifying the root cause (KMS key issue) and applying a fix. I also improved our monitoring and procedures to prevent similar issues in the future.

==========================================================================================================

Q4:About CORS:?
As a DevOps engineer, handling CORS errors involves configuring the necessary settings on AWS resources, such as S3, API Gateway, and CloudFront, to allow cross-origin requests.

=========================================================================================================

Issue,TroubleShoot,Fixing  of k8s , CICd :
=============================================

k8s:
========================

CrashLoopBackOff :
-------------------------

Means the pod is repeatedly failing to start and restarting, often due to application errors or resource issues.
To troubleshoot, I would first use kubectl get / describe pod to examine the events and exit codes. Then, I would use kubectl logs to find the exact error,  Where I observed that there is a mismatch of  environment variable . After discussing the valid environment variables with the team, I would apply the necessary changes using kubectl apply to resolve the issue....

ImagePullbackoff:
------------------------

Imagetag it self doesn't exist in the registry . Used other avaliable image or run the CI again

------------------------

No pod created even after hitting apply command:

1) Check Kind - It should be pod 
2) Check Spec - All should be configured correctly - containers, Ports 
3) Kubectl get All--> Which Shows all services created or not present in pod.yml
4) Dry run .. It will remove format issues 

-----------------------------------
Pod stucked in pending State

Where I found that there are no erros , no logs , containers  but still its stopping the scheduling the pod

What the blocking pod ?

Use kubectl describe pod 
Check for resource issue / try to increase resource , and update the yaml and apply after apprvals
check node affinity, node selctor ... And May be pod is not able to sutiable to run on Node

=========================================

Python App:OOM killed 

Container is using more memory than the Alllocated memory

1) check events and reason by describe 
2) Since its issue related to the OOM , We can use by kubectl top podname and Apply the changes in deployment.yaml under resources: requests, limits  and again monitor the pod 

---------------------------------------- 

pod restarts frequently:

Main reason is application fails before it can produce the output 

1) Checks kubectl get pods and validate status and restarts are how many ?
2) checks logs from previous run --> Means last caused error 
3) Check the services using kubectl get svc svc name and se helathy or not ?


init containers means --> Its will runs first before the main container runs to prepare env . (Yml error )
 

 common reasns for podrestart

 Kubernetes Pod Restart Reasons ExplainedCommon reasons for Kubernetes pod restarts include 
  application crashes (OOMKilled, errors),
  misconfigurations (missing secrets, env vars), 
  resource constraints (CPU/Memory limits hit), 
  node issues (unavailability, eviction), configuration changes (rolling updates), and liveness/readiness probe failures, often indicated by a CrashLoopBackOff state, 
  requiring checks of events and logs for specifics. 

Application & Container Issues
Application Crashes: Uncaught exceptions, segmentation faults, or incorrect application logic cause containers to exit with non-zero codes.

OOMKilled (Out of Memory): The container uses more memory than its defined limit, leading the Kubelet to kill it.

Missing Dependencies/Config: Errors like missing files, secrets, config maps, or incorrect entrypoints prevent startup.

Port Conflicts: Application tries to bind to a port already in use. 

Kubernetes & Environment Issues:

Resource Constraints: Insufficient CPU/memory requests can lead to instability or evictions.
Node Problems: The node hosting the pod becomes unavailable or is drained/evicted, causing rescheduling.
Configuration Updates: Rolling updates or manual restarts apply new image versions or settings.
Probe Failures: Liveness probes fail, telling Kubernetes the app is unhealthy and needs restarting.
Scheduling Issues: Pods might get rescheduled due to node taints or resource pressure. 

=====================================================================================================
Jenkins Issues:
==================

One Day during a our release, our Jenkins pipeline was got stucked. Actually  It did not fail; it just stopped at the 'Deploy' step in middle . Because of this , it blocked all other teams from using Jenkins. No one could deploy their code.

I got chance and I checked the system and found that the Security Token(Kubeconfig) that using by jenkins was the wrong Key and Caused  by Mismatch of Env Var (the password used to talk to AWS/Kubernetes) had expired.

The kubectl tool was trying to connect Jenkins , but because the password was wrong, it just kept waiting and waiting.


Quick Fix: For Quick Fix , I manually Updated the Correct Key and  stopped the stuck jobs and  I updated the password (token) so the release could finish.

Permanent Fix: I stopped using "manual passwords." We Faced Frequen Outages due these issues . So Where We have used a systematic Approach and  I switched to IRSA (IAM Roles for Service Accounts).
 Now, AWS and Kubernetes talk to each other  So, No need to Store the Manual Passwords . So, We have Just Created the IAM role and Created the Service Account for EKs and We have used the Same Service Account in Jenkins tO comminucate .


Safety Net: I added a Time Limit (Timeout). Now, if a job takes more than 10 minutes, Jenkins will automatically stop it instead of freezing.


4. The Result (What was the gain?)

"Everything started working in 5 minutes. Now, we don't have to worry about passwords expiring anymore. I also set up an Alarm to tell me if any job is taking too much time.

📖 Simple Vocabulary to Remember:
Hung / Frozen: The job is stuck and not moving.
Expired: Like old milk; the password is no longer good.
Executor: A "slot" or "seat" in Jenkins where a job runs.
Timeout: A rule that says "If this takes too long, stop it."
Automated: The system does it by itself (no human needed).

==================================================================================================
Interviewer Question: "Tell me about a time you integrated security into your CI/CD pipeline."

Your Answer:

> "I integrated Trivy for container image scanning to 'Shift Security Left.' Initially, the pipeline was too aggressive, failing builds for even low-severity vulnerabilities, which caused developer friction.
> The Implementation: I tuned the scan logic using a logic-gate approach in the Jenkinsfile. I used the --exit-code 1 flag combined with --severity HIGH,CRITICAL so the pipeline only breaks if severe threats are detected. 

> Technical Detail: I used the publishHTML plugin to archive the scan results.

> sh "trivy image --format template --template '@/contrib/html.tpl' -o report.html --exit-code 1 --severity HIGH,CRITICAL ${IMAGE_NAME}" 

> archiveArtifacts artifacts: 'report.html', fingerprint: true 

These are Jenkins pipeline steps. The first runs Trivy to scan a container image and write an HTML report; it will return a non‑zero exit code if any HIGH or CRITICAL vulnerabilities are found. The second archives the generated report (and records a fingerprint) as a Jenkins build artifact.

Where It will serach for its templates ,, We will mention the path and Details to download the artifact 
as html 

> This allowed developers to view detailed vulnerability reports via the Build Artifacts link, balancing high security with developer velocity.

================================================================================================

Question: "How did you implement the cleanup strategy to solve the 'No space left on device' issue?"
Answer:

> "We follow a implemented a layered cleanup strategy. Where we have mainting a Seperate Job for the CleanUp And We maintining The Library functions in a central GitHub Repository , Where  First, I have  modified our Shared Library  in cleanWs() functional  call and I have included it in  the Jenkins File  in the post-always block of all pipelines; this ensured that transient build data was deleted immediately.

> Second, I addressed the Docker cache, which was the biggest culprit. I created a Scheduled Jenkins Job using a cron trigger that executes docker system prune -af every night on all build agents. This specifically targets dangling images and stopped containers older than 24 hours And Where We have filtered and Pointed to to the lower Env By reffering the Git_Branch , Feature Branches and Env etc..

> Finally, to prevent the Linux OS from crashing when disks got full, I separated the Jenkins Home directory and Mounted it on the dedicated EBS volume. This isolated the application data from the system logs and binaries, ensuring that even if a build filled the workspace, the agent remained reachable via SSH for troubleshooting.

Snippet: Jenkinsfile Post-Action 
pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                sh 'mvn clean package'
            }
        }
    }
    /* REAL-TIME FIX: Ensures the workspace is wiped 
       regardless of whether the build succeeded or failed. */
    post {
        always {
            cleanWs(
                deleteDirs: true,
                notFailBuild: true
            )
        }
    }
}

2. The Maintenance Automation (Nightly Prune):

Individual pipelines cannot clean up Docker Images or Build Cache efficiently. For that, you need a dedicated "System Maintenance" job.

Snippet: Jenkins System Cleanup Pipeline (Cron Job)
======================================================================

This pipeline is configured to run on a schedule (e.g., H H(0-5)   *) across all agents.

pipeline {
    agent { label 'linux-nodes' } // Run on all nodes with this label

    triggers {
        cron('0 2   *') // Runs every night at 2:00 AM
    }

    stages {
        stage('Docker Cleanup') {
            steps {
                script {
                    echo "Cleaning up dangling images and stopped containers..."
                    // -f forces it without a 'y/n' prompt
                    // --volumes removes anonymous volumes attached to containers
                    sh 'docker system prune -af --volumes --filter "until=24h"'
                }
            }
        }

        stage('Deep OS Cleanup') {
            steps {
                sh '''
                sudo find /tmp -type f -atime +2 -delete
                sudo apt-get autoremove -y
                sudo apt-get clean
                '''
            }
        }
    }
}

3. The Scripted Solution (Python/Bash)

If you want to be more sophisticated, you can use a Python script to check the disk percentage first and only trigger a cleanup if it exceeds a threshold (e.g., 80%).

Snippet: cleanup_agent.py 
import shutil
import os 
import subprocess

THRESHOLD = 80 

def get_disk_usage():
    # Checks the partition where Jenkins works
    total, used, free = shutil.disk_usage("/var/lib/jenkins")
    percent = (used / total) * 100
    return percent

def run_cleanup():
    print("Disk usage critical! Running Docker Prune...")
    # Prune images older than 2 days
    subprocess.run(["docker", "image", "prune", "-af", "--filter", "until=48h"])
    # Clear Jenkins temp folders
    subprocess.run(["rm", "-rf", "/var/lib/jenkins/tmp/*"])

if name == "main":
    current_usage = get_disk_usage()
    if current_usage > THRESHOLD:
        run_cleanup()
    else:
        print(f"Disk usage is healthy at {current_usage:.2f}%")

================================================================================

Issue 1: Build Passed Locally, Fails in CI (Environment Parity) 

The Theoretical Why: This usually happens due to Configuration Drift. Your local machine has "memory" (old files, global variables, specific OS versions) that the fresh, ephemeral CI environment does not have. 


Common Debugging Steps (The Initial Triage) 

Log Analysis: Scour the Jenkins "Console Output" for the first ERROR or FATAL line.
Environment Comparison: Check env output in Jenkins vs. your local terminal.
Tool Version Check: Run mvn -v, node -v, or python --version as the first step in the pipeline.
Workspace Inspection: Use ls -al in the Jenkins shell to see if hidden files (like .npmrc or .mvn/settings.xml) are missing. 

The STAR Interview Answer 

Situation: We had a Java Spring Boot microservice that built perfectly on developer laptops but failed in the Jenkins pipeline with a PropertyNotFoundException during the test phase.
Task: I needed to identify why the CI environment couldn't see configuration properties that were clearly present in the source code.

Action: * Technical Investigation: I logged into the Jenkins Agent and compared the java -version. I realized the dev was using Java 17 features, but the Jenkins Agent was stuck on Java 11.

The Fix: Instead of relying on the host's Java, I containerized the build. I modified the Jenkinsfile to use a specific Docker image for the build stage.

Scripting: I implemented an agent { docker { ... } } block to ensure every build runs in an identical environment.

Result: Reduced "It works on my machine" tickets by 90% and ensured that tool upgrades are now handled via code (Jenkinsfile) rather than manual server updates.

Technical Snippet (Jenkinsfile)
pipeline {
    agent {
        docker { 
            image 'maven:3.8.6-eclipse-temurin-17' // Ensures exact version parity
            args '-v /tmp/.m2:/root/.m2' // Reuse cache for speed
        }
    }
    stages {
        stage('Build') {
            steps {
                // Debugging step: Print environment info
                sh 'mvn -version' 
                sh 'mvn clean package -DskipTests'
            }
        }
    }
}
======================================================================
Interview Ready Answer 

Question: "How do you handle a disk space exhaustion issue on a running EC2 Ubuntu instance? Can you do it without downtime?"

Answer:
> "Yes, I handle disk exhaustion using a Zero Downtime approach by modifying the EBS volume on-the-fly.
> First, I increase the volume size in the AWS Management Console. Once the volume state is 'optimizing' or 'completed,' I SSH into the Ubuntu instance. I use lsblk to confirm that the OS sees the new physical capacity.

> To make this space usable, I first use the growpart utility to extend the specific partition. Then, I use resize2fs for ext4 filesystems (or xfs_growfs for XFS) to expand the filesystem to the new boundaries.

> If I am attaching a completely new volume, I ensure that I create a filesystem using mkfs and, most importantly, I update the /etc/fstab file with the disk's UUID to ensure the mount persists after a reboot. This entire process allows the application to continue running while the storage scales in the background."
or
"I follow a three-step online resizing process.
AWS Level: I immediately go to the AWS Console, find the EBS volume attached to that instance, and modify its size (e.g., from 50GB to 100GB).

Partition Level: I SSH into the server and run lsblk. Even though the disk shows 100GB, the partition (usually partition 1) still shows 50GB. I run sudo growpart /dev/nvme0n1 1 to expand the partition.
Filesystem Level: Finally, I expand the filesystem. For Ubuntu (ext4), I run sudo resize2fs /dev/nvme0n1p1. This makes the space available to the application immediately without a reboot."
=====================================================================================================

