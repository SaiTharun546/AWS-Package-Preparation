Shared Libraries:
======================
The "Master" Declarative Jenkinsfile
This file would live in your Application Repo. It calls a Shared Library named my-global-lib.
@Library('my-global-lib@master') _  // 1. Calling Shared Library

pipeline {
    agent { label 'docker-node' }   // 2. Dynamic Agent Selection

    options {
        timeout(time: 1, unit: 'HOURS')      // 3. Global Timeout
        buildDiscarder(logRotator(numToKeepStr: '10')) // 4. Cleanup Strategy
        timestamps()                         // 5. Console Timestamps
        disableConcurrentBuilds()        // 6. Prevent Parallel Conflicts
    }

    parameters {
        booleanParam(name: 'SKIP_TESTS', defaultValue: false, description: 'Toggle Tests') // 7. Manual Toggle
        choice(name: 'ENV', choices: ['dev', 'qa', 'prod'], description: 'Deploy Target')
    }

    environment {
        APP_NAME = "my-microservice"
        IMAGE_TAG = getBuildTag()          // 8. Call Library Function for Versioning
        SONAR_CRED = "sonar-token-id"
    }

    stages {
        stage('Initialize') {
            steps {
                script {
                    // 9. Custom Console Output
                    ansiColor('xterm') {
                        echo "\033[32m >>> Starting Build for ${APP_NAME}:${IMAGE_TAG} \033[0m"
                    }
                }
            }
        }
        
        stage('Build & Test') {
            parallel {                     // 10. Parallel Execution
                stage('Maven Build') {
                    steps {
                        // 11. Injecting Maven Settings & Secrets
                        configFileProvider([configFile(fileId: 'mvn-settings', variable: 'MAVEN_SETTINGS')]) {
                            sh "mvn clean install -s $MAVEN_SETTINGS -DskipTests"
                        }
                    }
                }
                stage('Sonar Analysis') {
                    steps {
                        // 12. SonarQube Integration
                        withSonarQubeEnv('SonarServer') {
                            sh "mvn sonar:sonar -Dsonar.projectKey=${APP_NAME}"
                        }
                    }
                }
            }
        }

        stage("Quality Gate") {
            steps {
                waitForQualityGate abortPipeline: true // 13. Quality Gate Wait
            }
        }

        stage('Docker Push') {
            steps {
                script {
                    // 14. Docker Tooling & Registry Secret
                    docker.withRegistry('https://index.docker.io/v1/', 'docker-creds') {
                        def img = docker.build("${APP_NAME}:${IMAGE_TAG}")
                        img.push()
                    }
                }
            }
        }

        stage('Approve to Prod') {
            when { expression { return params.ENV == 'prod' } }
            steps {
                // 15. Manual Approval / Input
                input message: "Approve Prod Deployment?", ok: "Release!"
            }
        }

        stage('Deploy to EKS') {
            steps {
                // 16. Secret Injection & EKS Context
                withCredentials([file(credentialsId: 'kube-config', variable: 'KUBECONFIG')]) {
                    sh "kubectl --kubeconfig=${KUBECONFIG} apply -f k8s/deployment.yaml"
                }
            }
        }
    }

    post {                                 // 17. Post-Actions
        always {
            cleanWs()                      // 18. Workspace Cleanup
        }
        success {
            sendSlackNotification("SUCCESS") // 19. Shared Lib Call (Notification)
        }
        failure {
            mail to: 'dev-ops@company.com', 
                 subject: "Build Failed: ${env.JOB_NAME}", 
                 body: "Check: ${env.BUILD_URL}" // 20. Mail Notification
        }
    }
}

The Shared Library Functions (vars/ folder)
In your library repo, you would have these .groovy files.
vars/getBuildTag.groovy
def call() {
    // Generates a tag like: main-45-a1b2c3d
    def commitHash = sh(script: 'git rev-parse --short HEAD', returnStdout: true).trim()
    return "${env.BRANCH_NAME}-${env.BUILD_NUMBER}-${commitHash}"
}

vars/sendSlackNotification.groovy
def call(String status) {
    slackSend(color: (status == 'SUCCESS' ? 'good' : 'danger'), 
              message: "Job ${env.JOB_NAME} is ${status}")
}


When explaining this file, use these phrases to sound like an expert:

"Orchestration via Directives": I use the options directive to manage build hygiene, like buildDiscarder and timestamps.
"Declarative with Scripted Blocks": "While I follow Declarative syntax, I use script {} blocks for complex logic like Docker image tagging.
"Environment Parity via Agents": "I use the label attribute in the agent directive to ensure builds run on specialized K8s pods or Docker nodes."
"Fail-Fast with Quality Gates": "I implement waitForQualityGate to ensure the pipeline stops immediately if the code doesn't meet our SonarQube standards."
"Dry Principles with Shared Libraries": "I offload redundant tasks like Slack notifications and versioning logic to a Shared Library to keep my Jenkinsfile clean."

========================================================================================================

Jenkins 20 Tasks :
=========================
Category A: Pipeline Flow & Control

Manual Approval Stage
Jenkinsfile Snippet:
stage('Approve Deployment') {
    steps {
        // Pauses and waits for a user with 'admin' role to click
        input message: "Deploy to Production?", ok: "Yes, Deploy!", submitter: "admin-user-group"
    }
}

2. Boolean Parameters (Toggles)
Jenkinsfile Snippet:
parameters {
    booleanParam(name: 'SKIP_TESTS', defaultValue: false, description: 'Check to skip unit tests')
}
stage('Test') {
    when { expression { return params.SKIP_TESTS == false } }
    steps { sh 'mvn test' }
}

3. Parallel Execution
Jenkinsfile Snippet:
stage('Quality Checks') {
    parallel {
        stage('Unit Tests') { steps { sh 'mvn test' } }
        stage('Security Scan') { steps { sh 'mvn sonar:sonar' } }
    }
}

4. Build Discarder (Cleanup)
Jenkinsfile Snippet:
options {
    // Keeps only the last 10 builds to save Master disk space
    buildDiscarder(logRotator(numToKeepStr: '10', artifactNumToKeepStr: '5'))
}

Category B: Maven & SonarQube
===================================
5. Maven with Managed Settings
Jenkinsfile Snippet:
stage('Build') {
    steps {
        // Uses Config File Provider plugin for secure settings.xml
        configFileProvider([configFile(fileId: 'maven-settings-id', variable: 'MAVEN_SETTINGS')]) {
            sh "mvn clean install -s $MAVEN_SETTINGS -DskipTests"
        }
    }
}

6. SonarQube & Quality Gate
Jenkinsfile Snippet:
stage('Sonar Analysis') {
    steps {
        withSonarQubeEnv('SonarServer') {
            sh 'mvn sonar:sonar'
        }
    }
}
stage("Quality Gate") {
    steps {
        // Pipeline pauses here until Sonar Webhook calls back
        timeout(time: 1, unit: 'HOURS') {
            waitForQualityGate abortPipeline: true
        }
    }
}

Category C: EKS, Docker & Cloud
=======================================
7. Dynamic Agent Selection
Jenkinsfile Snippet:
pipeline {
    agent { label 'docker-node-large' } // Specific node for heavy Docker builds
    // ... stages
}

8. Docker Build & Tag with Commit SHA
Jenkinsfile Snippet:
stage('Docker Build') {
    steps {
        script {
            def appImage = docker.build("my-repo/app:${env.GIT_COMMIT}")
            docker.withRegistry('https://index.docker.io/v1/', 'dockerhub-creds') {
                appImage.push()
                appImage.push("latest")
            }
        }
    }
}

9. EKS Context Setup
Jenkinsfile Snippet:
stage('K8s Deploy') {
    steps {
        withAWS(credentials: 'aws-creds', region: 'us-east-1') {
            sh "aws eks update-kubeconfig --name production-cluster"
            sh "kubectl apply -f deployment.yaml"
        }
    }
}

Category D: Shared Library Functions (vars/ folder)
========================================================================
Create these in your Shared Library repo under vars/.
10. vars/sendNotifications.groovy (Standardized Notifications)
def call(String buildStatus) {
    def color = (buildStatus == 'SUCCESS') ? 'good' : 'danger'
    slackSend(
        color: color,
        message: "Job: ${env.JOB_NAME} | Status: ${buildStatus} | Build: ${env.BUILD_NUMBER}"
    )
}

11. vars/getBuildTag.groovy (Custom Versioning)
def call() {
    return "${env.BRANCH_NAME}-${env.BUILD_NUMBER}-${sh(script: 'git rev-parse --short HEAD', returnStdout: true).trim()}"
}

12. vars/withK8sWrap.groovy (Reusable K8s Wrapper)
def call(String clusterName, Closure body) {
    sh "aws eks update-kubeconfig --name ${clusterName}"
    body()
}

Category E: Secrets & Env Management
======================================
13. Injecting Runtime Secrets
Jenkinsfile Snippet:
stage('DB Migration') {
    steps {
        withCredentials([usernamePassword(credentialsId: 'prod-db-creds', passwordVariable: 'DB_PASS', usernameVariable: 'DB_USER')]) {
            sh "./migrate.sh --user $DB_USER --password $DB_PASS"
        }
    }
}

14. Environment Scoping
Jenkinsfile Snippet:
environment {
    GLOBAL_VAR = "app-v1"
}
stages {
    stage('Internal') {
        environment { STAGE_VAR = "local-only" }
        steps { echo "${GLOBAL_VAR} and ${STAGE_VAR}" }
    }
}

Category F: Error Handling & Post-Actions
==========================================
15. Global Error Handling (Try-Catch)
Jenkinsfile Snippet:
script {
    try {
        sh './risky-script.sh'
    } catch (Exception e) {
        echo "Failed but continuing cleanup..."
        currentBuild.result = 'UNSTABLE'
    }
}

16. Post-Action Emails
Jenkinsfile Snippet:
post {
    failure {
        mail to: 'dev-team@company.com',
             subject: "FAILED: ${env.JOB_NAME}",
             body: "Check logs at ${env.BUILD_URL}"
    }
}

17. Archive Artifacts
Jenkinsfile Snippet:
stage('Package') {
    steps {
        sh 'mvn package'
        archiveArtifacts artifacts: 'target/*.jar', fingerprint: true
    }
}

18. Custom Console Colors (ANSI)
Jenkinsfile Snippet:
steps {
    ansiColor('xterm') {
        echo "\033[32m SUCCESS: Deployment Completed \033[0m"
    }
}

19. Using Global Variables from Library
Jenkinsfile Snippet:
@Library('my-shared-lib') _
stage('Call Lib') {
    steps {
        script {
            def myTag = getBuildTag() // Calling function from vars/
            echo "Current Tag: ${myTag}"
        }
    }
}

20. Conditional Stage (Branch Specific)
Jenkinsfile Snippet:
stage('Deploy to Prod') {
    when { branch 'main' }
    steps { sh './deploy-prod.sh' }
}

=====================================================================================
Jenkins Shared Libraries:
=============================================================================================

### ⚙️ How Do They Work?

1. **Create a Git repo** with a specific structure (`vars/`, `src/`, etc.).
2. Configure the library in Jenkins:
   - Go to **Manage Jenkins → Global Pipeline Libraries**.
   - Add your library by name and Git URL.
3. In your Jenkinsfile, you load the library:
   ```groovy
   @Library('my-shared-library') _
   ```
4. Use global functions or classes defined in `vars/` or `src/`.


### 🔍 Example

**vars/sayHello.groovy**
```groovy
def call(String name = 'world') {
    echo "Hello, ${name}!"
}
```

**Jenkinsfile**
```groovy
@Library('my-shared-library') _

pipeline {
    agent any
    stages {
        stage('Greet') {
            steps {
                sayHello('Abhishek')
            }
        }
    }
}
```
===================================================================================================

Terraform CICD With Jenkins :
============================
The Strategy: Jenkins Parameters + Workspaces
Parameters: When you click "Build with Parameters" in Jenkins, it asks you which environment (Dev/QA/Prod) you want to deploy to.
Workspaces: Terraform uses these to keep the state files separate (e.g., terraform.tfstate.d/dev/ vs terraform.tfstate.d/prod/).
The Professional Jenkinsfile (Multi-Environment)
pipeline {
    agent any

    parameters {
        // This creates a dropdown menu in Jenkins
        choice(name: 'ENVIRONMENT', choices: ['dev', 'staging', 'prod'], description: 'Select the environment to deploy')
        choice(name: 'ACTION', choices: ['plan', 'apply', 'destroy'], description: 'Choose Terraform Action')
    }

    environment {
        AWS_REGION = "us-east-1"
    }

    stages {
        stage('Initialize & Select Workspace') {
            steps {
                sh 'terraform init'
                // This command checks if workspace exists, if not it creates it, then switches to it
                sh "terraform workspace select ${params.ENVIRONMENT} || terraform workspace new ${params.ENVIRONMENT}"
            }
        }

        stage('Terraform Plan') {
            steps {
                // We use -var-file to pull environment specific values (dev.tfvars, prod.tfvars)
                sh "terraform plan -var-file=${params.ENVIRONMENT}.tfvars -out=tfplan"
            }
        }

        stage('Approval') {
            // Only ask for approval if we are doing an Apply or Destroy
            when { expression { params.ACTION != 'plan' } }
            steps {
                input message: "Review the plan for ${params.ENVIRONMENT}. Proceed?"
            }
        }

        stage('Execute') {
            steps {
                script {
                    if (params.ACTION == 'apply') {
                        sh 'terraform apply -auto-approve tfplan'
                    } else if (params.ACTION == 'destroy') {
                        sh "terraform destroy -var-file=${params.ENVIRONMENT}.tfvars -auto-approve"
                    }
                }
            }
        }
    }
}

> "In my project, we don't use separate pipelines for different environments. We use a Parameterised Jenkins Pipeline combined with Terraform Workspaces.
> When the pipeline starts, it switches to the specific workspace (Dev or Prod) and pulls the corresponding variable file (like prod.tfvars). This ensures that the infrastructure logic remains identical across environments, but the scale (like instance size or count) changes based on the variables. This approach makes our deployments predictable and significantly reduces the risk of environment drift."

=================================================================================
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

