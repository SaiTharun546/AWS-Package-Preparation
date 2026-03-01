Yaml:

4. Technical Snippet: The "Advanced" YAML
This snippet demonstrates Rules, Includes, Needs, and Tags—everything an interviewer wants to see.
# Modularizing for clean code
include:
  - project: 'devops/templates'
    file: '/security/sast-template.yml'

stages:
  - build 
  - test
  - deploy

# Global variable for image tagging
variables:
  IMAGE_TAG: $CI_REGISTRY_IMAGE:$CI_COMMIT_REF_SLUG

build_job:
  stage: build 
  tags:
    - docker-runner # Only runs on runners with this tag
  script:
    - docker build -t $IMAGE_TAG .
    - docker push $IMAGE_TAG

unit_test:
  stage: test
  needs: ["build_job"] # Starts immediately after build_job finishes
  script:
    - echo "Running tests..."

deploy_prod:
  stage: deploy
  script:
    - echo "Deploying to Production..."
  rules:
    - if: $CI_COMMIT_BRANCH == "main"
      when: manual # Requires manual approval for safety
    - if: $CI_MERGE_REQUEST_IID # Only run in MR context

Would you like me to explain how to set up a "Self-Hosted GitLab Runner" on an Ubuntu EC2 instance, including the registration process?


==========================================================================================================

Ticket 1: Implementing Compliance & Environment Gates
The Task: "Enforce strict deployment rules where Feature branches only run Tests/Linting, while the develop branch allows full deployment to Staging, and main requires a manual approval gate."
Technical Implementation:
stages:
  - lint
  - test
  - deploy_staging 
  - deploy_prod

# High-level logic using 'rules'
variables:
  DEPLOY_ENV:
    value: "dev"
    description: "The target environment"

# 1. Linting runs for EVERY push
lint_code:
  stage: lint
  script:
    - npm run lint 
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH 

# 2. Deployment to Staging (Only for 'develop' branch)
deploy_staging:
  stage: deploy_staging
  script:
    - echo "Deploying to Staging..."
  rules:
    - if: $CI_COMMIT_BRANCH == "develop"
      when: on_success

# 3. Deployment to Production (Only for 'main' + Manual Approval Gate)
deploy_prod:
  stage: deploy_prod
  script:
    - echo "Deploying to Production..."
  environment: production
  rules:
    - if: $CI_COMMIT_BRANCH == "main"
      when: manual # This creates the 'Approval Gate' in the UI
      allow_failure: false

Interviewer Pitch: "I implemented environment-scoped rules. By using the when: manual attribute combined with Protected Environments in GitLab, I ensured that no code reaches Production without a senior engineer's sign-off, while keeping feature branch pipelines fast by skipping deployment stages."
================================================================================================

Ticket 2: Runner Scaling & Hardware Targeting (Tags)
The Task: "The build team complained that Java builds were slow. I migrated heavy build jobs to high-performance, self-hosted runners using GitLab Tags.
Technical Implementation:
build_app:
  stage: build
  image: maven:3.8-openjdk-11
  # Using Tags to target specific infrastructure
  tags:
    - high-perf-cpu  # This job will only run on runners with 16vCPU/32GB RAM
  variables:
    MAVEN_OPTS: "-Dmaven.repo.local=.m2/repository"
  cache:
    key: ${CI_COMMIT_REF_SLUG}
    paths:
      - .m2/repository
  script:
    - mvn clean install -DskipTests
  artifacts:
    paths:
      - target/*.jar

Interviewer Pitch: "To optimize our CI costs and speed, I configured a fleet of Self-hosted Runners on EC2 instances. I used Tags to route resource-intensive Maven builds to high-compute runners while leaving lightweight Linting jobs to the Shared Runners. This reduced our build time by 40%."
=================================================================================================
Ticket 3: Modularizing Security (The include Keyword)
The Task: "Standardize security scanning across 50+ microservices without duplicating code in every repository."
Technical Implementation:
.gitlab-ci.yml (Application Repo):
# Including a centrally managed security template
include:
  - project: 'org-devops/global-templates'
    file: '/security/trivy-scan.yml'
  - template: Jobs/Secret-Detection.gitlab-ci.yml

variables:
  SCAN_TARGET: $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA

# Local job overrides global logic if needed
container_scan:
  extends: .trivy_scan_template # Using 'extends' to inherit template logic
  variables:
    SEVERITY: "CRITICAL"

trivy-scan.yml (Central DevOps Repo):
.trivy_scan_template:
  stage: test
  image: aquasec/trivy:latest
  script:
    - trivy image --exit-code 1 --severity $SEVERITY $SCAN_TARGET

Interviewer Pitch: "I led the 'Security Centralization' initiative. I moved our scan logic into a Global Template Repository and utilized the include attribute. This allows our DevOps team to update security policies (like changing Trivy to Snyk) in one place, and it automatically applies to all 50+ application pipelines."
================================================================================================
Technical Questions the Interviewer might ask based on these:
"What is the difference between extends and include?"
Answer: "include pulls the external file content into my YAML. extends allows a specific job to inherit or override configurations from a hidden job (starting with a dot, like .template) to keep the file clean."
"How do you handle 'Docker-in-Docker' (DinD) for building images?"
Answer: "When using Docker executors on our runners, I include services: [docker:dind] and ensure the runner is configured with privileged = true in its config.toml so it has the necessary permissions to run the Docker daemon."

"What happens if a runner tag doesn't match any available runner?"
Answer: "The job will remain in a 'stuck' state indefinitely. As a DevOps engineer, I monitor for stuck jobs and ensure our runner fleet has the correct tags registered via the gitlab-runner register command."
Would you like me to provide the "config.toml" file content for a self-hosted runner to show you know how the runner itself is configured?

=====================================================================================================

Here are short, easy-to-remember descriptions for each keyword used in your GitLab CI snippets.

- job name (e.g., container_scanning, generate_reports, build_hotfix_master_rancher)
  - What: Identifier for a job block.
  - Memory: "Job = what to run."

- extends
  - What: Inherit settings from another job/template.
  - Memory: "Extends = reuse config."

- stage
  - What: The pipeline phase (build, test, deploy) the job belongs to.
  - Memory: "Stage = pipeline step group."

- needs 
  - What: Declare job-level dependency so the job can run earlier and access upstream artifacts; creates a DAG.
  - Memory: "Needs = run after but can start sooner (fast, artifact access)."

- dependencies 
  - What: List jobs whose artifacts this job should download (older artifact-download mechanism).
  - Memory: "Dependencies = grab artifacts from these jobs."

- allow_failure
  - What: If true, job failures won’t fail the whole pipeline.
  - Memory: "Allow failure = non-blocking job."

- when: manual
  - What: Job runs only when someone clicks the manual play button.
  - Memory: "When manual = human-triggered."

- image
  - What: Docker image used to run the job’s commands.
  - Memory: "Image = runtime container."

- before_script 
  - What: Commands run before the main script for that job (setup tasks).
  - Memory: "Before_script = prep steps."

- script
  - What: The main commands the job executes.
  - Memory: "Script = do the work."

- tags
  - What: Runner tags to select which CI runner will execute the job.
  - Memory: "Tags = pick the right runner."

- only
  - What: (Legacy) Restrict job to run only on listed refs/branches or matches (e.g., master, regex).
  - Memory: "Only = run only on these branches/events."

- rules
  - What: Flexible conditional logic for when to run a job (supports if expressions).
  - Memory: "Rules = advanced when/where conditions."

- artifacts
  - What: Files to save after a job finishes for later stages or download.
  - Memory: "Artifacts = keep job outputs."

  - artifacts: paths
    - What: Which file(s)/folder(s) to store.
    - Memory: "Paths = what to save."

  - artifacts: expire_in
    - What: How long to keep the artifacts.
    - Memory: "Expire_in = artifact TTL."

- include
  - What: Pull in external CI config or templates.
  - Memory: "Include = import other CI files."

  - include: project
    - What: The project path containing the included file.
    - Memory: "Project = where the file lives."

  - include: ref
    - What: Which branch/tag/commit of the include project to use.
    - Memory: "Ref = which version of the file."

  - include: file
    - What: Path to the CI file in the included project.
    - Memory: "File = which file to import."

- rules: if (example: $CI_PIPELINE_SOURCE == "push" && $CI_COMMIT_MESSAGE =~ /renovate\//)
  - What: Conditional expression using predefined CI variables to decide execution.
  - Memory: "If = condition using CI variables."

- only: /^.*hotfix.*$/
  - What: Regex to match branch names (run job for branches containing “hotfix”).
  - Memory: "Regex = pattern match branches."

- tags: (runner tag e.g., dlvp, centos_prod)
  - What: Label that matches job to specific runner groups.
  - Memory: "Runner tags = run on matching runners."

- allow_failure: false
  - What: Explicitly makes the job required (failures block pipeline).
  - Memory: "False = job must pass."

- ARG CI_PROJECT_ID
  - What: ARG is a Dockerfile keyword (not a GitLab CI keyword) — used to pass a build-time argument into Docker builds; CI_PROJECT_ID is a predefined GitLab CI variable containing the project ID.
  - Memory: "ARG = Docker build param; CI_PROJECT_ID = project identifier."

- common predefined CI variables used (examples in your script)
  - CI_PIPELINE_ID, CI_JOB_ID, CI_PROJECT_ID, CI_COMMIT_SHA, CI_COMMIT_REF_NAME, CI_COMMIT_TAG, CI_REGISTRY, CI_PROJECT_URL, CI_PIPELINE_SOURCE, CI_COMMIT_MESSAGE
  - What: Environment variables GitLab auto-populates for context and routing.
  - Memory: "CI_* = auto values about pipeline, job, commit, and project."

========================================================

