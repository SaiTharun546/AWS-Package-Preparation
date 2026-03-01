Production Jenkins File - Aiinternet - RealTime

pipeline {
  agent none
   // 1. Do not use a global agent; we assign agents per stage for more control.

  options {
    timestamps()
    skipStagesAfterUnstable()
    buildDiscarder(logRotator(numToKeepStr: '10'))
  }

  environment {
    DOCKER_REGISTRY = "docker.io/your-username"
    IMAGE_NAME = "my-awesome-app"
    SONAR_PROJECT_KEY = "my-maven-app"
    MAVEN_CLI_OPTS = "-B -U"
  }

  stages {
    stage('Checkout') {
      agent { label 'linux' }
      steps {
        // Use checkout scm to keep webhooks and multibranch behavior
        checkout scm
      }
    }

    stage('Maven Build & Unit Tests') {
      // Use a containerized Maven environment so builds are reproducible
      agent {
        docker {
          image 'maven:3.8.6-jdk-17'
          args "-v ${env.HOME}/.m2:/root/.m2" // simple local cache for deps
          reuseNode true
        }
      }
      steps {
        sh "mvn ${MAVEN_CLI_OPTS} clean package"
        junit 'target/surefire-reports/*.xml'
        stash includes: 'target/*.jar, target/libs/**', name: 'app-artifacts'
      }
      post {
        failure {
          echo "Maven build failed"
        }
      }
    }

    stage('SonarQube Analysis & Quality Gate') {
      agent {
        docker {
          image 'maven:3.8.6-jdk-17'
          args "-v ${env.HOME}/.m2:/root/.m2"
          reuseNode true
        }
      }
      environment {
        // sonar-token is a 'Secret text' credential in Jenkins
        SONAR_TOKEN = credentials('sonar-token')
      }
      steps {
        withSonarQubeEnv('SonarCloud') {
          sh "mvn ${MAVEN_CLI_OPTS} sonar:sonar -Dsonar.projectKey=${SONAR_PROJECT_KEY} -Dsonar.login=${SONAR_TOKEN}"
        }
      }
      post {
        always {
          // Wait for SonarQube quality gate result (requires SonarQube plugin)
          script {
            timeout(time: 5, unit: 'MINUTES') {
              def qg = waitForQualityGate(abortPipeline: true)
              echo "SonarQube quality gate status: ${qg.status}"
            }
          }
        }
      }
    }

    stage('Build & Push Docker Image') {
      // This stage assumes an agent with Docker available (or use Kaniko/BuildKit in k8s)
      agent { label 'docker' }
      environment {
        // docker-hub-creds configured as "Username with password" credential
        DOCKERHUB = credentials('docker-hub-creds')
      }
      steps {
        // Get artifact produced by Maven stage
        unstash 'app-artifacts'

        script {
          def imageTag = "${DOCKER_REGISTRY}/${IMAGE_NAME}:${BUILD_NUMBER}"
          sh "docker build -t ${imageTag} --build-arg JAR_FILE=target/*.jar ."
          sh "echo ${DOCKERHUB_PSW} | docker login -u ${DOCKERHUB_USR} --password-stdin"
          sh "docker push ${imageTag}"
          sh "docker tag ${imageTag} ${DOCKER_REGISTRY}/${IMAGE_NAME}:latest"
          sh "docker push ${DOCKER_REGISTRY}/${IMAGE_NAME}:latest"
        }
      }
      post {
        success {
          echo "Docker image pushed: ${DOCKER_REGISTRY}/${IMAGE_NAME}:${BUILD_NUMBER}"
        }
      }
    }

    stage('Deploy to Kubernetes via Helm') {
      agent { label 'kubectl' } // agent with Helm & kubectl configured
      steps {
        withCredentials([file(credentialsId: 'kube-config', variable: 'KUBECONFIG')]) {
          sh """
            helm upgrade --install ${IMAGE_NAME} ./charts/my-app \
              --set image.repository=${DOCKER_REGISTRY}/${IMAGE_NAME} \
              --set image.tag=${BUILD_NUMBER} \
              --kubeconfig ${KUBECONFIG}
          """
        }
      }
    }
  }

  post {
    always {
      cleanWs()
    }
    success {
      echo "Pipeline completed successfully!"
    }
    failure {
      echo "Pipeline failed. Notify team / create ticket as needed."
      // Optionally send email or Slack notification here
    }
  }
}


Why use agent none at the top?

In Jenkins Declarative Pipelines, the agent directive tells Jenkins where to execute the job.
The Reason: When you specify agent none at the top level, you are telling Jenkins not to allocate a global executor for the entire pipeline.
The Benefit: This is a Real-World Best Practice. It allows you to define different agents for different stages. For example, your Build stage might need a Maven container, while your Deploy stage needs a node with kubectl installed. If you had a global agent, you would waste resources and might not have all the necessary tools on a single machine.

2. Common Agent Options & Approaches
In a production environment, you have several ways to define agents. Here are the most common ones:
| Option | What it does | Real-Time Use Case |
|---|---|---|
| agent any | Runs the pipeline on any available executor. | Good for simple tasks, but not recommended for complex CI/CD because you don't control the environment. |
| agent { label 'my-label' } | Runs on a specific machine (Node) tagged with that label. | Used when you have dedicated servers (e.g., a specific Windows server for .NET builds or a Linux server with high RAM). |
| agent { docker { ... } } | Starts a specific Docker container and runs the steps inside it. | Gold Standard for Production. Ensures the build environment is exactly the same every time (e.g., maven:3.8-jdk-11). |
| agent { kubernetes { ... } } | Spins up a temporary Pod in a K8s cluster to run the build. | Used in modern Cloud-Native companies to scale Jenkins dynamically. |



-------------------

No problem! Let’s simplify the options block. Think of options as the "Settings" menu for your pipeline. It defines how the entire job should behave, rather than what the code does.

In your Jenkinsfile, you have three specific settings. Let’s break them down for an interview context:
buildDiscarder(logRotator(numToKeepStr: '10'))
What it is: This is the "Housekeeping" setting.
Why we use it in Real-Time: If you run a build 100 times, Jenkins will store all 100 logs and artifacts. This will eventually crash your server by filling up the disk space.

The Result: By setting it to '10', Jenkins automatically deletes the oldest build history and only keeps the latest 10.

=================

Interview Tip: "I use buildDiscarder to manage disk quota and prevent the Jenkins controller from running out of storage."
timestamps()
What it is: This adds the exact time (hours, minutes, seconds) to every line in your console output.
Why we use it in Real-Time: Without this, if a build fails, you don't know exactly when it failed or how long a specific step (like a database migration) took.
The Result: It makes debugging much faster. You can see, "Oh, the Maven build took 20 minutes today, but usually it takes 5."
===========================

Interview Tip: "Timestamps are essential for monitoring performance and identifying bottlenecks in the pipeline stages."
skipStagesAfterUnstable()
What it is: This is a "Stop" signal.
Why we use it in Real-Time: If your Unit Tests fail or are "Unstable," there is no point in trying to Push a Docker image or Deploy to Production. You would just be deploying broken code.
The Result: Jenkins will stop the pipeline immediately if a stage becomes unstable, saving time and resources.
============================
Interview Tip: "I include skipStagesAfterUnstable to ensure we don't waste CI/CD resources on builds that have already failed quality checks."
Other Useful "Options" (For your Reference)
In a real-world production environment, you might also see these keywords:
timeout(time: 1, unit: 'HOURS'): If a build gets "stuck" (maybe a server is down), Jenkins will kill the job after 1 hour instead of letting it run forever.
retry(3): If a stage fails (maybe due to a temporary network glitch), Jenkins will automatically try to run it again 3 times before giving up.
disableConcurrentBuilds(): This prevents two people from building the same project at the exact same time, which avoids code conflicts.

========================================

Summary for Interview
When asked, "What is the purpose of the options block in your Jenkinsfile?", you can say:
> "The options block is used to configure pipeline-wide settings. In my project, I use it for log rotation to save disk space, timestamps for better debugging, and skipStagesAfterUnstable to stop the pipeline early if a failure occurs. This ensures our CI/CD process is efficient and doesn't waste resources on broken builds."
Does this make the "Options" section clearer? Would you like to move to the environment block or the stages next?

----------------------------------------------------------------

Here is the comprehensive English explanation of the environment block, structured specifically for your professional reference and interview preparation.
Definition & Core Concept

The environment block is used to define key-value pairs that act as variables throughout your pipeline. Instead of hard-coding values (like URLs or project names) multiple times, you define them once in this block and reference them wherever needed.

2. How it Works (The Mechanics)
Global Scope: If you define it at the very top of the pipeline { ... }, those variables are available to every stage.
Stage Scope: If you define it inside a specific stage { ... }, those variables are only available within that specific stage.
Syntax: You access these variables using the ${VARIABLE_NAME} or env.VARIABLE_NAME syntax.
3. Key Features & Real-Time Approaches
A. Security with credentials()
In production, you never type passwords or secret tokens directly into the Jenkinsfile.
The Approach: You store the secret in the Jenkins Credentials Store and use the credentials() helper method.
Example: SONAR_TOKEN = credentials('sonar-cloud-token'). Jenkins will automatically "mask" this (hide it with asterisks) in the console logs.
B. Reusability
By defining DOCKER_REGISTRY or IMAGE_NAME at the top, you make the script template-based. If you want to use this same Jenkinsfile for a different project, you only need to change the variables in the environment block rather than searching through 100 lines of code.
C. Built-in Jenkins Variables
Jenkins automatically provides several environment variables that you don't need to define, such as:
${BUILD_NUMBER}: The current build ID (e.g., 1, 2, 3).
${JOB_NAME}: The name of the project.
${WORKSPACE}: The directory path where the build is happening.
4. Interview Q&A (Preparation)
Question: "What is the purpose of the environment block in your Jenkinsfile?"
Answer: > "The environment block is used to manage configuration values and secrets globally or at a stage level. In my pipeline, I use it to define parameters like the Docker Registry URL, Maven CLI options, and Project Keys.
> Most importantly, I use it for Security. By using the credentials() helper within the environment block, I can securely inject API tokens and passwords into the pipeline. This ensures that sensitive information is never hard-coded and remains masked in the build logs, which is a critical security standard in production environments."
5. Breakdown of your specific code
MAVEN_CLI_OPTS = "-B -U": This ensures Maven runs in "Batch mode" (no interactive prompts) and "Update" mode (checks for latest dependencies).
DOCKER_REGISTRY: Centralizes where your images are pushed, making it easy to switch from Docker Hub to AWS ECR or Nexus in the future.
Would you like to move on to the first stage of the pipeline, which is the 'Checkout' stage?


-------------------

Here is the professional English breakdown of the Checkout Stage for your interview and technical reference.
What is the Checkout Stage?
The Checkout stage is the very first functional step in any CI/CD pipeline. Its job is to pull the source code from a Source Code Management (SCM) system (like GitHub, GitLab, or Bitbucket) and place it into the Jenkins Workspace so that subsequent stages (Build, Test, Scan) have files to work with.
2. Why use checkout scm? (Technical Depth)
In your Jenkinsfile, you used the command checkout scm. This is much more powerful than a simple git clone command.
SCM-Awareness: It automatically uses the repository URL, credentials, and branch information that you already configured in the Jenkins Job UI.
Multibranch Compatibility: In a production "Multibranch Pipeline," Jenkins creates a build for every branch (e.g., main, develop, feature-1). The checkout scm command is "smart"—it automatically detects which branch triggered the build and pulls only that specific branch.
Change Log Generation: This command allows Jenkins to compare the current build with the previous one to generate a "Changelog" (showing who made what changes), which is vital for debugging.
3. Key Interview Concepts
A. Webhooks vs. Polling
Polling: Jenkins checks the repo every few minutes to see if there is a change. This is inefficient.
Webhooks: The standard production approach. Your Git provider (GitHub/GitLab) "pushes" a notification to Jenkins the second code is committed. checkout scm works perfectly with webhooks to trigger builds instantly.
B. Agent Labeling
In your code, you have agent { label 'linux' }.
Why? In a large company, you might have 50 Jenkins nodes. Some are Windows, some are Linux. By labeling the agent, you ensure the code is only downloaded onto a machine that has the correct OS and Git tools installed.
4. How to Explain This in an Interview
Question: "How do you handle source code retrieval in your pipeline?"
Answer: > "I use the checkout scm step within a dedicated 'Checkout' stage. I prefer this over a manual git clone because it is SCM-agnostic and integrates with Jenkins' internal metadata.
> In our production environment, we use Multibranch Pipelines, and checkout scm ensures that the correct branch is checked out dynamically. I also apply an agent label (like 'linux') to this stage to ensure the checkout happens on a node with the proper Git configuration. This step is critical because it also enables Jenkins to capture the commit history and trigger builds via Webhooks for a true CI/CD experience."
Summary of the Script Logic
agent { label 'linux' }: Targets a specific type of machine.
checkout scm: Downloads the code using pre-configured Jenkins settings.
Would you like to move on to the "Maven Build & Unit Tests" stage next? This is where we discuss Docker containers and stashing artifacts!

-----------------------------------------

Here is the comprehensive English breakdown of the Maven Build & Unit Tests stage. This is a very technical stage, so focus on the Docker and Stashing aspects for your interview.
Stage Overview
The goal of this stage is to transform raw Java source code into a deployable artifact (a .jar file). It also ensures that the code is functional by running Unit Tests.
2. Key Technical Components
A. Dockerized Build Agent
What it is: Instead of installing Java and Maven directly on the Jenkins server, we use agent { docker { image 'maven:3.8.6-jdk-17' } }.
Why in Production: This ensures Environment Isolation. No matter which Jenkins node the build runs on, it will always use the exact same version of Java and Maven. It prevents the "it works on my machine" problem.
B. Local Repository Caching (M2 Volume)
The Command: args "-v ${env.HOME}/.m2:/root/.m2"
The Purpose: Maven needs to download many "dependencies" (libraries). If we don't mount this volume, Jenkins will download 500MB+ of data every single time you build.
Real-Time Benefit: By mapping the host's .m2 folder to the container, Maven reuses previously downloaded libraries, reducing build time from minutes to seconds.
C. Stashing Artifacts
The Command: stash includes: 'target/*.jar', name: 'app-artifacts'
The Purpose: Jenkins workspaces are temporary. The stash command saves the compiled JAR file in the Jenkins Controller's memory.
Why it's a Best Practice: In the next stage (Docker Build), we might be on a different server. unstash allows us to grab the JAR file we just built without having to run the Maven build all over again.
3. Reporting & Feedback
junit 'target/surefire-reports/*.xml': This is a post-build action. It reads the XML test results and creates a nice trend graph in the Jenkins UI. It tells you exactly which test case failed and why.
reuseNode true: This tells Jenkins to run the Docker container on the same workspace/node where the code was checked out, avoiding unnecessary file copying.
4. Interview Q&A (Preparation)
Question: "How do you ensure your builds are reproducible and fast?"
Answer: > "I use a containerized build approach by defining a Maven Docker image as the agent for the build stage. This guarantees that the build environment is consistent across the entire infrastructure.
> To optimize speed, I implement Volume Mounting for the Maven local repository (.m2 folder). This caches dependencies on the host machine so they aren't re-downloaded for every build.
> Finally, I use the stash command to store the generated JAR files. This is a key production practice because it allows me to pass the validated artifact to the Docker packaging stage securely, maintaining a strict 'Build Once, Deploy Anywhere' workflow."
Summary of Script Keywords
mvn clean package: Cleans old files, compiles code, runs tests, and creates the JAR.
post { failure { ... } }: Sends an alert only if the build or tests fail.
Does this help you understand the Build stage? Should we move on to the "SonarQube Analysis & Quality Gate" stage?

------DNDNDn==
Moving forward with the Maven Build & Unit Test stage, let's look at the remaining technical steps that usually follow the mvn clean package command. These steps are crucial because they handle the results of the build.
Post-Build Action: junit (Test Reporting)
After the Maven command finishes, you will see a step like:
junit 'target/surefire-reports/*.xml'
What it is: Maven runs tests and generates XML files in the target/surefire-reports folder. This Jenkins step reads those files.
Why we use it: It transforms raw XML data into a visual dashboard in Jenkins. It shows a graph of passes/failures over time.
Real-time use: If a build fails, a developer doesn't have to scroll through 5,000 lines of logs. They can just click the "Test Result" link in Jenkins to see exactly which line of code caused the failure.
2. The stash Step (Preserving the Artifact)
In your script, you likely have:
stash includes: 'target/*.jar', name: 'app-artifacts'
What it is: This takes the created JAR file and "stashes" (saves) it on the Jenkins Controller.
Why we use it: Jenkins often uses different "Agents" or "Nodes" for different stages. If Stage 1 (Build) happens on Server A, but Stage 2 (Docker) happens on Server B, the JAR file won't be there!
Real-time use: stash ensures the artifact is available across the entire pipeline. It prevents us from having to rebuild the code in every stage, which saves a massive amount of time.
3. Interview Q&A (Preparation)
Question: "How do you handle test reporting and artifacts in your Jenkins pipeline?"
Answer: > "In the Maven stage, I use the junit step to capture and visualize test results. This provides the team with a clear trend report and makes it easy to identify failing test cases directly from the Jenkins UI.
> To ensure the 'Build Once' principle, I use the stash command. This allows me to save the generated JAR file from the build environment and pass it to later stages, such as Docker image creation or deployment. This approach is essential in distributed Jenkins environments where different stages might run on different worker nodes."
4. Other Approaches (Advanced Tips)
Artifact Archiving: Instead of stash, some use archiveArtifacts. The difference is that Archiving keeps the file forever (so you can download it later), while Stashing only keeps it until the pipeline finishes.
Performance Tuning: In real-time, we often use mvn -T 1C clean package. The -T 1C tells Maven to use Multiple CPU Cores to build faster.
Summary of the "Maven Stage" Flow
Environment: Set up using a Docker Maven image.
Execution: Run mvn clean package (Compile + Test + Package).
Analysis: Capture test results using junit.
Storage: Save the JAR file using stash for use in the next stage.
Would you like to move on to the "SonarQube Analysis" stage next? This is where we check for code quality and security vulnerabilities!
---------------------------------------------------------------------------------------------------
Since we have successfully built our application and verified it with Unit Tests, the next critical step in a professional production pipeline is Static Code Analysis using SonarQube.
Stage: SonarQube Analysis & Quality Gate
In a real-time environment, just because code "works" (passes tests) doesn't mean it is "good" code. We use SonarQube to check for Code Smells, Bugs, and Security Vulnerabilities.
How it Works (The Technical Flow)
Sonar Scanner: This is the tool that "reads" your source code. Since you are using Maven, we usually run this using the Maven plugin: mvn sonar:sonar.
Analysis: It checks your code against thousands of rules (e.g., "Are there hardcoded passwords?", "Is the code too complex?", "Are there duplicated blocks?").
The Report: The scanner sends the results to the SonarQube Server.
The "Quality Gate" Concept
This is the most important part for an interview.
What is it? A Quality Gate is a set of conditions that the code must meet to pass. For example: "New code must have at least 80% test coverage" and "Zero critical vulnerabilities."
The Pipeline Integration: We use a step called waitForQualityGate(). This tells Jenkins to pause and wait for the SonarQube server to send a "Pass" or "Fail" signal.
Result: If the Quality Gate fails, Jenkins kills the pipeline. This prevents "bad code" from ever reaching production.
3. Why we use this in Real-Time (Production Approach)
Security: It catches "SQL Injection" or "Cross-Site Scripting" (XSS) vulnerabilities before the code is even deployed.
Maintainability: It ensures that developers are writing clean code that other team members can easily understand.
Automation: Instead of a senior developer manually reviewing every single line of code, SonarQube automates 90% of the code review process.
4. Interview Q&A (Preparation)
Question: "Why do you integrate SonarQube into your CI/CD pipeline?"
Answer: > "We integrate SonarQube to automate Static Application Security Testing (SAST) and ensure high code quality standards. In my pipeline, after the Maven build, I trigger the sonar:sonar analysis.
> I specifically implement a Quality Gate check using the waitForQualityGate() step. This acts as a 'Go/No-Go' signal. If the code does not meet our organization's standards—such as minimum test coverage or maximum allowed technical debt—the pipeline fails automatically. This ensures that only secure, high-quality code moves forward to the Docker packaging and deployment stages."
5. Summary Table
| Component | Function | Why it matters |
|---|---|---|
| withSonarQubeEnv | Connects Jenkins to the Sonar server. | Handles authentication and URL settings automatically. |
| mvn sonar:sonar | Scans the code. | Finds bugs and security holes without running the code. |
| Quality Gate | A set of pass/fail criteria. | Acts as an automated "Police Officer" for code quality. |
Does the SonarQube stage make sense to you? Would you like to proceed to the next stage, which is "Docker Build & Push"? (This is where we turn the JAR into a Container!)

--------------------------------------------
Now that we have validated the code quality with SonarQube, we move into the Containerization and Deployment phases. These stages are the "CD" (Continuous Deployment) part of your pipeline.
Stage: Docker Build & Push
In this stage, we take the JAR file we "stashed" earlier and wrap it into a Docker Image. This makes the application portable so it can run anywhere.
Unstash: First, we use unstash 'app-artifacts'. This brings the JAR file back into the current workspace.
Docker Build: We run docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} .. This creates an image using your Dockerfile.
Interview Tip: Always mention that you use the Build Number as a tag. This is called Image Versioning, and it allows you to roll back to a specific version if a deployment fails.
Docker Login & Push: We use docker.withRegistry (linked to your DOCKER_REGISTRY variable) to securely log in and push the image to a private or public repository (like Docker Hub, Nexus, or AWS ECR).
Why in Real-Time: Containerization ensures that the environment in "Test" is exactly the same as "Production."
Stage: Docker Run / Deploy (Local/Staging)
Once the image is in the Registry, we need to run it to see if the application actually starts.
Container Lifecycle: We usually stop and remove any old version of the container first: docker rm -f my-app || true.
Docker Run: We run the new image: docker run -d -p 8080:8080 --name my-app ${IMAGE_NAME}:${BUILD_NUMBER}.
Why in Real-Time: This is often a "Smoke Test." We deploy it to a staging environment automatically to verify the container starts correctly before sending it to Production (Kubernetes).
Stage: Cleanup (Post-Build Actions)
This isn't always a "stage" in the UI, but it is a block at the end of your Jenkinsfile.
Success: Send a notification (Slack/Email) saying the build passed.
Failure: Send an alert with the build log link so developers can fix it immediately.
Cleanup: We use cleanWs() to wipe the workspace.
Interview Tip: "I use cleanWs() to ensure that the Jenkins agent doesn't run out of disk space and that the next build starts with a completely empty directory."
Master Summary for Interview (All Stages)
If an interviewer asks, "Walk me through your end-to-end pipeline," use this structured response:
Checkout: "I start by dynamically pulling the source code using checkout scm, which supports our Webhook-based triggers."
Build & Test: "I use a Maven Docker agent to compile the code and run unit tests. I mount the .m2 directory for faster builds and stash the JAR file to ensure consistency in later stages."
Code Quality: "I run a SonarQube scan with a strict Quality Gate. If the code fails security or quality standards, the pipeline stops immediately."
Containerization: "I build a Docker image, tagging it with the Jenkins Build Number for traceability. I then push this to our private registry."
Deployment: "Finally, I pull the latest image and deploy it. On failure or success, the post block handles notifications and workspace cleanup to maintain server health."
Final Pro-Tip for You
Since you are new to Jenkins, the most important thing to remember is the "Shift Left" concept: We try to find errors as early as possible (in the Test or SonarQube stages) before the code ever reaches the "Deploy" stage.
This covers all your stages! Would you like me to explain the "Dockerfile" next, or perhaps how to troubleshoot when one of these stages fails?


--------------------------------------------

Deploying to Kubernetes (K8s) via Helm is the industry standard for production-grade CD (Continuous Deployment). In a Jenkins pipeline, this usually happens right after the "Docker Push" stage.
What is Helm? (The Concept)
Think of Helm as the Package Manager for Kubernetes (like apt for Ubuntu or pip for Python).
The Problem: Kubernetes requires many YAML files (Deployment, Service, Ingress, ConfigMaps). Managing these manually for different environments (Dev, QA, Prod) is hard.
The Solution: Helm uses Charts. A Chart is a collection of templates. You use a single values.yaml file to inject different settings (like image versions or replica counts) into those templates.
2. How Helm Works in a Jenkins Pipeline
In your Jenkinsfile, a Helm deployment stage typically looks like this:
A. Authentication
Before running Helm commands, Jenkins needs to talk to the K8s cluster. We usually use the KUBECONFIG file or a Jenkins plugin to set the context.
withKubeConfig([credentialsId: 'k8s-cluster-creds']) {
    // Helm commands go here
}

B. The Upgrade/Install Command
The most common command used in pipelines is helm upgrade --install.
upgrade --install: This is "Idempotent." If the app doesn't exist, it installs it. If it already exists, it updates it.
--set image.tag=${BUILD_NUMBER}: This is the "magic" part. It tells Helm to grab the specific Docker image we just built and pushed in the previous stage.
C. Helm Chart Structure
A standard Helm chart contains:
Chart.yaml: Metadata about the chart.
values.yaml: Default configuration values.
templates/: The actual K8s YAML files (Deployment.yaml, etc.) with placeholders like {{ .Values.image.repository }}.
3. Why use Helm instead of kubectl apply?
| Feature | kubectl apply -f | Helm |
|---|---|---|
| Versioning | No built-in versioning of the release. | Each deployment creates a Release Version. |
| Rollbacks | Manual and difficult. | helm rollback <name> <version> (One command). |
| Dry Run | Limited. | helm install --dry-run --debug (Tests before deploying). |
| Variables | Hardcoded or requires sed hacks. | Dynamic variables using values.yaml. |
4. Interview Explanation (The Professional Way)
Question: "How do you deploy your application to Kubernetes in your pipeline?"
Answer: > "I use Helm to manage our Kubernetes deployments. Instead of using static YAML files, I maintain a Helm Chart for the application.
> In the Deployment stage of my Jenkinsfile, I use the helm upgrade --install command. I dynamically pass the Jenkins Build Number as the image tag using the --set flag. This ensures that the exact image validated in previous stages is what gets deployed.
> The biggest advantage of this approach is Atomic Rollbacks. If a deployment fails health checks, I can instantly roll back to the previous stable release using helm rollback, which significantly reduces downtime in production."
5. Summary of the Flow
Package: Jenkins prepares the Helm Chart.
Auth: Jenkins connects to the K8s cluster (via KUBECONFIG).
Deploy: Jenkins runs helm upgrade --install.
Verify: Helm waits for the pods to be "Ready." If the pods crash, the pipeline fails.
This is the final piece of the DevOps puzzle! Would you like me to show you a sample "Helm Deployment" code block for your Jenkinsfile, or move on to Rollback strategies?
====================================================================================================

**Example Directory Structure:**
```
my-web-app/
├── src/
│   └── main/
│       ├── java/
│       └── resources/
├── pom.xml
└── Dockerfile
```

#### 2. DevOps (Creating Dockerfiles)
The DevOps team creates a `Dockerfile` to containerize the application.

**Dockerfile Example:**
```Dockerfile
# Use an official OpenJDK runtime as a parent image
FROM openjdk:11-jre-slim

# Set the working directory in the container
WORKDIR /app

# Copy the JAR file from the local machine to the container
COPY target/my-web-app.war /app/my-web-app.war

# Expose port 8080
EXPOSE 8080

# Run the application
CMD ["java", "-jar", "my-web-app.war"]
```

#### 3. Build (Using Jenkins and Maven)
Jenkins or another CI/CD tool is used to build the application and create the Docker image.

**Jenkins Pipeline Example:**
```groovy
pipeline {
    agent any
    
    environment {
        DOCKER_IMAGE = 'nexus.example.com/my-web-app:latest'
    }
    
    stages {
        stage('Checkout Code') {
            steps {
                git branch: 'main', url: 'https://github.com/example/my-web-app.git'
            }
        }
        
        stage('Build and Push Docker Image') {
            steps {
                sh 'mvn clean package'
                sh 'docker build -t $DOCKER_IMAGE .'
                sh 'docker push $DOCKER_IMAGE'
            }
        }
    }
}
```
#### 4. Store (Pushing Docker Image to Nexus)
The Docker image is pushed to Nexus using the `docker-maven-plugin`.

**pom.xml Configuration:**
```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.codehaus.mojo</groupId>
            <artifactId>docker-maven-plugin</artifactId>
            <version>1.2.0</version>
            <configuration>
                <images>
                    <image>
                        <name>$DOCKER_IMAGE</name>
                        <build>
                            <from>openjdk:11-jre-slim</from>
                            <assembly>
                                <descriptorRef>artifact</descriptorRef>
                            </assembly>
                            <entryPoint>["java", "-jar", "/app/${project.build.finalName}.war"]</entryPoint>
                        </build>
                    </image>
                </images>
                <serverId>nexus</serverId>
                <url>${nexus.url}</url>
            </configuration>
        </plugin>
    </plugins>
</build>
```
#### 5. Fetch (Retrieving Docker Image from Nexus Using GitOps-ArgoCD-Helm)

pipeline {
  agent any

  // Optional: make IMAGE_TAG a pipeline parameter
  parameters {
    string(name: 'IMAGE_TAG', defaultValue: '', description: 'Image tag to deploy (e.g. 1.2.3). If empty, pipeline should fail earlier or be set by previous stage.')
  }

  environment {
    // GitOps repo containing Helm chart and values.yaml
    GITOPS_REPO = 'git@github.com:your-org/your-gitops-repo.git'
    GITOPS_BRANCH = 'main'
    GITOPS_PATH = 'charts/myapp'         // path inside repo where values.yaml lives
    GIT_CRED_ID = 'git-ssh-creds'        // Jenkins SSH credential id with push access
    // Optional commit identity
    GIT_USER_NAME = 'jenkins-ci'
    GIT_USER_EMAIL = 'jenkins@example.com'
  }

  stages {
    stage('Deploy - update GitOps values and push') {
      steps {
        script {
          if (!params.IMAGE_TAG) {
            error "IMAGE_TAG is not set. Set the pipeline parameter or ensure previous stage exports it."
          }
        }

        // Use Jenkins SSH credentials to push back to GitOps repo
        sshagent (credentials: [env.GIT_CRED_ID]) {
          sh '''
            set -euo pipefail

            # prepare workspace
            rm -rf gitops
            git clone --branch ${GITOPS_BRANCH} ${GITOPS_REPO} gitops
            cd gitops/${GITOPS_PATH}

            echo "Updating image.tag to ${IMAGE_TAG} in values.yaml"

            # Prefer yq (v4+). Use strenv to read Jenkins env var into yq.
            if command -v yq >/dev/null 2>&1; then
              yq eval -i '.image.tag = strenv(IMAGE_TAG)' values.yaml
            else
              # Fallback: simple sed. Ensure values.yaml contains a line like: tag: "1.0.0" or tag: 1.0.0
              sed -i -E "s/^(\\s*tag:\\s*\\\")[^\"]*(\\\")/\\1${IMAGE_TAG}\\2/" values.yaml || \
              sed -i -E "s/^(\\s*tag:\\s*)[^\\s].*/\\1${IMAGE_TAG}/" values.yaml || true
            fi

            # Show diff for CI logs
            git --no-pager diff --name-only --relative || true
            git status --porcelain

            git config user.email "${GIT_USER_EMAIL}"
            git config user.name "${GIT_USER_NAME}"

            git add values.yaml
            # commit only if there are changes
            if git diff --cached --quiet; then
              echo "No changes to commit"
            else
              git commit -m "ci(deploy): bump image tag to ${IMAGE_TAG} [skip ci]"
              git push origin ${GITOPS_BRANCH}
              echo "Pushed updated values.yaml with image.tag=${IMAGE_TAG}"
            fi
          '''
        }
      }
    }
  }

  post {
    success {
      echo "Deploy stage completed: GitOps repo updated with image tag ${params.IMAGE_TAG}."
      echo "ArgoCD (auto-sync) will detect the change and apply the Helm upgrade to EKS."
    }
    failure {
      echo "Deploy stage failed."
    }
  }
}

#### 7. Monitor (Monitoring the Application)
Monitoring tools like Prometheus, Grafana, or AWS CloudWatch can be used to monitor the application's performance and health.

**Prometheus Example:**
```yaml
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: my-web-app-monitor
spec:
  selector:
    matchLabels:
      app: my-web-app
  endpoints:
  - port: http
    path: /actuator/prometheus
```
#### 8. Backup (Regular Backups)
Regular backups of the application data should be performed using tools like AWS S3, RDS snapshots, or custom scripts.

**Example Backup Script:**
```bash
#!/bin/bash

BACKUP_DIR="/backup"
DATE=$(date +%Y%m%d%H%M%S)

# Create backup directory
mkdir -p $BACKUP_DIR/$DATE

# Copy application data
cp -R /var/lib/my-web-app $BACKUP_DIR/$DATE/

# Compress backup
tar -czvf $BACKUP_DIR/$DATE.tar.gz $BACKUP_DIR/$DATE

# Remove uncompressed backup
rm -rf $BACKUP_DIR/$DATE
```

===========================================================

pipeline {
  agent { kubernetes { label 'jenkins-agent' /* podTemplate yaml omitted for brevity */ } }
  environment {
    AWS_ACCOUNT = '123456789012'
    ECR_REG = "${AWS_ACCOUNT}.dkr.ecr.us-east-1.amazonaws.com"
    IMAGE = "${ECR_REG}/myapp-backend"
    TAG = "${env.GIT_COMMIT.take(7)}"
  }
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Build') {
      steps {
        container('maven') { sh 'mvn -B -DskipTests clean package' }
      }
    }
    stage('Unit Tests') {
      steps {
        container('maven') {
          sh 'mvn test'
          junit '**/target/surefire-reports/*.xml'
        }
      }
    }
    stage('SonarQube Analysis') {
      steps {
        withSonarQubeEnv('SonarQube') {
          container('maven') { sh 'mvn -DskipTests sonar:sonar' }
        }
      }
    }
    stage('Build & Push Image') {
      steps {
        // Example using Kaniko container:
        container('kaniko') {
          sh 'executor --dockerfile=Dockerfile --context=dir:///workspace --destination=${IMAGE}:${TAG}'
        }
      }
    }
    stage('Deploy to Staging') {
      steps {
        sh "helm upgrade --install myapp ./charts/myapp -n staging --set image.repository=${IMAGE} --set image.tag=${TAG}"
        sh "kubectl rollout status deployment/myapp -n staging"
      }
    }
    stage('Smoke Tests') {
      steps {
        sh "curl -f https://staging.myapp.example.com/health || exit 1"
      }
    }
    stage('Promote to Prod (manual)') {
      when { branch 'main' }
      steps {
        input message: 'Approve deploy to production?'
        sh "helm upgrade --install myapp ./charts/myapp -n production --set image.repository=${IMAGE} --set image.tag=${TAG}"
      }
    }
  }
  post {
    success { echo 'Pipeline succeeded' }
    failure { echo 'Pipeline failed' }
  }
}

=================================================================================================

##  ✅ Minimal Working `Jenkinsfile` (with Full Explanation)\n
```groovy
pipeline {\n  agent any  // Runs on any available Jenkins agent (slave)\n
  environment {\n  // Optional: Set build number as version
  VERSION = "${BUILD_NUMBER}"\n  // Optional: Set image tag
  IMAGE_TAG = "myapp:${VERSION}"\n  }\n
  stages {\n
  // ===================================================================\n  // STAGE 1: Checkout Code
  // ===================================================================\n  stage('Checkout') {\n  steps {\n  // This pulls code from GitHub into the Jenkins workspace
  // It runs on the Jenkins agent host (not in Docker)\n  checkout scm

  // Optional: Print current working directory
  sh 'pwd'\n  sh 'ls -la'\n  }\n  }\n

  // ===================================================================\n  // STAGE 2: Build Java App with Maven (in Docker Agent)\n  // ===================================================================\n  stage('Build with Maven') {\n  // This runs in a Docker container (maven:3.8.4-jdk-11)\n  // The container is temporary and destroyed after the stage
  agent {\n  docker {\n  image 'maven:3.8.4-jdk-11'\n  // Optional: Run with privileged mode if needed for Docker-in-Docker
  // privileged true
  }\n  }\n
  steps {\n  // This runs inside the Maven Docker container
  // Code is already copied into this container via `checkout`\n  sh 'mvn clean install package'\n
  //  ✅ The JAR is created here: target/myapp.jar
  // But: This container will be destroyed after this stage
  // So: Jenkins **preserves the JAR on the Jenkins agent host**\n  // Why? Because Jenkins stores the workspace on the host
  sh 'ls -la target/'\n  }\n  }\n

  // ===================================================================\n  // STAGE 3: Run Unit Tests (JUnit/Mockito)\n  // ===================================================================\n  stage('Run Unit Tests') {\n  // Runs in the same Maven container (no new container)\n  // Tests are run during `mvn test` (already included in `mvn install`)\n  steps {\n  sh 'mvn test'\n  }\n  }\n

  // ===================================================================\n  // STAGE 4: SonarQube Analysis
  // ===================================================================\n  stage('SonarQube Analysis') {\n  steps {\n  // Requires SonarQube server configured in Jenkins
  withSonarQubeEnv('SonarQube') {\n  sh 'mvn sonar:sonar'\n  }\n  }\n  }\n

  // ===================================================================\n  // STAGE 5: Build Docker Image (on Jenkins Host)\n  // ===================================================================\n  stage('Build Docker Image') {\n  steps {\n  //  ✅ This runs on the **Jenkins agent host**, NOT inside the Maven container
  // The Docker daemon must be available on the agent host

  //  ✅ Dockerfile must be in the root of your repo (same level as Jenkinsfile)\n  //  ✅ JAR file is in the Jenkins workspace (on the host) — not in the Maven container

  // This command:\n  // - Reads Dockerfile
  // - Copies target/myapp.jar from the host (Jenkins workspace)\n  // - Builds the image
  sh 'docker build -t ${IMAGE_TAG} .'\n
  // Optional: Check if image was built
  sh 'docker images | grep myapp'\n  }\n  }\n

  // ===================================================================\n  // STAGE 6: Deploy to Test via Helm
  // ===================================================================\n  stage('Deploy to Test') {\n  steps {\n  // Requires Helm installed on Jenkins agent
  // Assumes Helm chart is in ./charts/myapp
  sh 'helm upgrade --install myapp-test ./charts/myapp --set image.tag=${IMAGE_TAG}'\n  }\n  }\n

  // ===================================================================\n  // STAGE 7: Run UAT (User Acceptance Tests)\n  // ===================================================================\n  stage('Run UAT') {\n  steps {\n  // Example: Run REST Assured or Selenium tests against deployed app
  sh 'echo "Running UAT against http://myapp-test.example.com"\n  // Add actual UAT test commands here
  }\n  }\n

  // ===================================================================\n  // STAGE 8: Promote to Production via Argo CD (GitOps)\n  // ===================================================================\n  stage('Promote to Prod') {\n  steps {\n  // Argo CD is GitOps — so we don't deploy directly
  // Instead, we push Helm chart with image tag to a Git repo
  // Argo CD will sync it to production

  sh 'git config --global user.email "jenkins@valuelabs.com"\n  sh 'git config --global user.name "Jenkins Agent"\n  sh 'git add .\n  sh 'git commit -m "Deploy ${IMAGE_TAG} to production"\n  sh 'git push origin main'\n
  //  ✅ Argo CD will detect the change and sync to prod
  sh 'echo "Production promotion triggered via GitOps (Argo CD)"'\n  }\n  }\n  }\n
  // ===================================================================\n  // POST-BUILD: Optional cleanup or notification
  // ===================================================================\n  post {\n  success {\n  echo 'Pipeline succeeded!'\n  }\n  failure {\n  echo 'Pipeline failed!'\n  }\n  }\n}\n```\n
---\n

======================================================================================================
