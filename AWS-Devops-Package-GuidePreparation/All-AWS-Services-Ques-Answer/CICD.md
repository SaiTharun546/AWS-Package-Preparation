AWS CodeBuild — 40+ Interview Questions & Model Answers

1) What is AWS CodeBuild?
- Fully-managed build service that compiles source, runs tests, and produces artifacts as part of CI/CD pipelines.

2) How does CodeBuild scale?
- It runs builds in isolated containers and scales to run multiple builds in parallel with per-project concurrency limits.

3) What is a buildspec.yml?
- YAML file defining phases (install/pre_build/build/post_build), environment variables, artifacts, and reports for CodeBuild.

4) How to provide build environment and runtime?
- Choose a managed image (standard images) or supply a custom Docker image from ECR; choose compute type for CPU/memory.

5) How to store build artifacts?
- Push artifacts to S3, CodeArtifact, or ECR (for images); configure artifact settings in project or buildspec.

6) How to secure build credentials?
- Use IAM service role for CodeBuild with least privilege; use environment variables in buildspec from Parameter Store or Secrets Manager.

7) How to cache dependencies?
- Configure CodeBuild caching (S3 or local) to speed up builds by reusing dependency caches.

8) How to run tests and generate reports?

- Use buildspec to run test commands and configure test reports in supported formats (JUnit), which CodeBuild shows in console.

9) How to integrate CodeBuild with CodePipeline?
- Use CodeBuild action as Build/Deploy stage in CodePipeline; pipeline triggers builds and receives artifacts.

10) How to manage environment variables?
- Provide plaintext or encrypted variables in project settings or use Parameter Store/Secrets Manager.

11) How to debug failed builds?
- Check build logs in CloudWatch or CodeBuild console, enable verbose logs, and replicate locally using the same Docker image.

12) How to run parallel build phases?
- Buildspec supports running commands sequentially; use background jobs in commands to run parallel work, but ensure logs and exit codes are handled.

13) How to test locally with CodeBuild?
- Use the CodeBuild local agent Docker image to emulate build environment locally for faster iteration.

14) How to build Docker images in CodeBuild?
- Use privileged mode to run Docker-in-Docker (dind) or use buildx and ECR credentials to build and push images.

15) How to grant CodeBuild access to ECR/S3/Secrets Manager?
- IAM role attached to CodeBuild project's service role must have permissions for required actions (ecr:PutImage, s3:PutObject, secretsmanager:GetSecretValue).

16) How to speed up builds?
- Use caching, smaller base images, parallelize tests, use more powerful compute type, and avoid unnecessary steps.

17) How to set timeouts and retries?
- Configure build timeout in project settings; implement retries in pipeline orchestration if necessary.

18) How to implement artifact signing or verification?
- Use build steps to sign artifacts (gpg/signing services) and store signatures as build artifacts or push to attestations.

19) How to collect metrics for build performance?
- CloudWatch metrics: build duration, succeeded/failed builds, and build queue length; use logs for deeper analysis.

20) How to implement PR builds for pull requests?
- Integrate CodeBuild with GitHub/GitHub Enterprise or Bitbucket and use webhook triggers for PRs; show build status checks in PR UI.

21) How to secure build images?
- Use minimal base images, scan images with Trivy in build, and pull images from private ECR.

22) How to use custom build image with required tools?
- Create Dockerfile with required toolchain, push to ECR, and reference it in CodeBuild project.

23) How to handle secrets during builds safely?
- Use Secrets Manager or Parameter Store with KMS encryption and avoid echoing secrets; use environment variables but mark as immutable.

24) How to store build logs? 

- Send logs to CloudWatch Logs and optionally export to S3 for archival.


25) How to integrate CodeBuild with third-party CI like Jenkins?
- Jenkins can trigger CodeBuild via AWS CLI or API or Jenkins can run builds and use CodeBuild for specific tasks; vice versa is possible.


26) How to debug race conditions in builds?
- Reproduce locally, add logging, enforce locking for shared resources, and ensure build environment is isolated.

27) How to parallelize test suites in CodeBuild?
- Use test runner parallelization features and adequate compute sizing;拆split tests across multiple builds if needed.

28) How to use build badges and statuses?
- CodeBuild exposes build status badges and integration with GitHub/Bitbucket/status APIs for PR checks.

29) How to integrate with CodeDeploy for deployments?
- After successful build and artifact push, pipeline can trigger CodeDeploy action to deploy artifacts to targets.

30) How to set up environment caching across builds?
- Configure CodeBuild project with S3 cache or local cache paths (for Docker layer cache) to reuse between builds.

31) How to implement incremental builds? 
- Use caching and smart buildscripts to avoid rebuilding unchanged components; track changes via git.

32) How to manage multi-branch builds?
- Use source version variables and branch-based buildspec or multiple CodeBuild projects per branch; use environment variables for config.

33) How to set up build matrix for multiple runtimes?
- Use multiple CodeBuild projects or a single project that iterates through runtime matrix during build.

34) How to secure logs that may contain secrets?
- Avoid printing secrets, redact in logs, and restrict CloudWatch Logs access via IAM.

35) How to enforce code quality gates?
- Run linters, unit tests, and vulnerability scans (Trivy) in build; fail build when thresholds not met.

36) How to use CodeBuild reports to show test trends?
- Configure reports with grouping and aggregation to view historical test results and flaky tests.

37) How to handle build artifacts versioning?
- Use semantic version tags, build numbers, or git sha; store artifacts in S3/ECR with unique names.

38) Scenario: build failing in CodeBuild but passing locally—common reasons?
- Missing environment variables/credentials, differences in Docker image/tool versions, lack of priviledged mode for Docker, or IAM permission issues.

39) Scenario: build trying to push to ECR getting access denied—fix?
- Ensure CodeBuild role has ecr:GetAuthorizationToken, ecr:PutImage, and ECR repository policy allows push from that account/role.

40) Scenario: slow build due to cold dependency downloads—mitigation?
- Use S3/local caching for dependencies, cache dependency directories, and pre-populate caches in base image.

41) How to run smoke tests after build?
- Execute integration or smoke test phase in buildspec after artifact upload and fail build based on results.

42) How to audit who triggered builds?
- CloudTrail logs CodeBuild StartBuild API calls and identity; use CloudTrail for auditing.

43) How to integrate with third-party artifact stores?
- CodeBuild can push artifacts to S3/ECR/CodeArtifact and call external APIs to publish to other artifact stores.

44) Best practices summary:
- Use least-privilege IAM roles, keep builds reproducible with Docker images, cache dependencies, scan artifacts, store logs, implement test/reporting, and automate via CodePipeline or GitHub Actions.
=====
AWS CodePipeline — 40+ Interview Questions & Model Answers

1) What is AWS CodePipeline?
- Fully-managed CI/CD service that models, visualizes, and automates the steps required to release software changes.

2) What are pipeline stages and actions?
- Stages represent logical phases (Source, Build, Test, Deploy); actions are tasks within stages (CodeBuild, CodeDeploy, Lambda, manual approvals).

3) How to trigger pipelines?
- Triggers: source changes (CodeCommit/GitHub/S3), CloudWatch Events, manual start, or API/CLI.

4) How to handle manual approvals?
- Use Manual Approval action to pause pipeline and require human review; notifications via SNS or integrated approval UI.

5) How to implement blue/green deployments in pipeline?
- Use CodeDeploy blue/green deployment action with ALB or Lambda deployment preferences; pipeline coordinates traffic shift.

6) How to handle rollback in CodePipeline?
- Use CodeDeploy automatic rollback on alarms or build pipeline logic to deploy previous artifact version upon failure.

7) How to pass artifacts between stages?
- Artifacts (ZIPs) are stored temporarily in S3 and passed as inputs/outputs between actions.

8) How to secure pipeline resources?
- Use IAM roles for pipeline and action service roles with least privilege, encrypt artifact bucket with KMS, and restrict pipeline modifications via IAM.

9) How to handle parallel actions?
- Parallel actions can be defined in a stage to run concurrently (e.g., run tests in parallel).

10) How to manage multi-branch pipelines?
- Use separate pipelines per branch or use dynamic source actions and conditional logic; use cross-account/action role pattern for multi-account deployments.

11) How to integrate third-party tools?
- Use webhook-based triggers, custom action types, or Lambda actions to call external services (Jenkins, Jira).

12) How to test pipelines locally?
- Use SAM/CloudFormation to model pipeline or mock actions locally; difficult to fully emulate AWS-managed service locally.

13) How to implement approvals and gates?
- Manual Approval action, Lambda-based automated gates (security scans or policy checks), and third-party integrations.

14) How to monitor pipeline executions?
- Use pipeline console, CloudWatch Events for state changes, and CloudTrail for API-level auditing.

15) How to use cross-account deployments?
- Use cross-account roles with proper trust policies and create a deploy role in target account assumed by pipeline.

16) How to orchestrate multi-region deployments?
- Define separate pipelines per region or create a centralized pipeline with cross-region deploy actions using cross-account roles.

17) How to integrate testing stages?
- Add CodeBuild/test action steps, integration tests, and use test reports to fail pipeline on test failures.

18) How to implement canary deployments in pipeline?
- Use CodeDeploy with traffic shifting configurations or coordinate weighted DNS changes with Route 53 in pipeline.

19) How to secure sensitive data in pipeline?
- Use KMS encryption, Parameter Store or Secrets Manager for sensitive variables, and limit log exposure of secrets.

20) How to pass dynamic variables between stages?
- Use parameter store, SSM, or write files into artifacts that are read by subsequent steps; use Lambda to inject variables.

21) How to reduce time for pipeline approvals?
- Use automated checks (static analysis, unit tests) to reduce manual review load, and use parallelization where possible.

22) How to handle pipeline versioning?
- Store pipeline as code (CloudFormation/Terraform) and deploy pipelines via IaC for reproducibility and version control.

23) How to retry failed actions?
- Some retries available via re-run of pipeline or re-run of individual actions; build actions may be retried automatically per provider.

24) How to implement environment-specific deployments?
- Use separate pipelines per environment or use parameterized actions/approvals to configure target environment.

25) How to integrate security scans in pipeline?
- Add a security scan action (SAST/Trivy) in build stage and fail pipeline if critical issues found; use automated remediation or block promotion.

26) How to trigger pipelines from GitHub pull requests?
- Use webhook events and source actions configured with GitHub, enabling PR build and status checks.

27) How to ensure pipeline artifacts are immutable?
- Use unique artifact names (git sha) and store artifacts in S3 with versioning or ECR for containers to ensure immutability.

28) How to monitor performance and bottlenecks?
- Track stage durations, action durations, and queue times; optimize slow stages, parallelize tests and use caching.

29) How to deploy to ECS/EKS via pipeline?
- Use ECS deploy action with imagedefinitions.json or use CodeBuild to run kubectl/helm to update EKS.

30) How to use pipeline for Terraform workflows?
- Execute terraform plan in a build stage and require manual approval, then run terraform apply in a secure deploy stage (be mindful of state locking).

31) How to integrate manual rollback runbooks?
- Provide links in manual approval step or automatically trigger remediation playbooks (Lambda/SSM) upon pipeline failures.

32) How to manage pipeline secrets and keys?
- Use IAM roles and temporary credentials (assume-role), store secrets in Secrets Manager/SSM and reference them in actions.

33) How to implement audit trail for pipeline?
- CloudTrail logs API activity; CloudWatch Events can forward execution events to logging systems.

34) How to orchestrate cross-account resource creation?
- Pipeline in central account invokes CloudFormation StackSet or assumes roles in target accounts to create resources.

35) How to handle artifact retention and cleanup?
- Configure artifact S3 lifecycle and set pipeline artifact retention to avoid storage bloat.

36) How to do blue/green with minimal cost?
- Use lightweight canary target groups and traffic shifting; ensure idle resources are scaled down during validation.

37) Scenario: pipeline stuck in "Waiting for approval" — how to investigate?
- Check manual approval action pending approver, notification delivery (SNS), and that approver has proper console access.

38) Scenario: cross-account role denied during deploy — troubleshooting steps?
- Validate trust policy, role ARN used, pipeline role’s assume-role permission, and correct external ID if required.

39) How to handle artifact integrity?
- Use checksums, sign artifacts in build stage, and verify before deploy.

40) How to use conditionals (run step only on tag) in pipeline?
- Use separate pipelines or use Lambda/CodeBuild logic to check source ref and decide whether to proceed.

41) How to test pipeline templates before applying to prod?
- Deploy in dev account, run synthetic executions, and validate artifacts and permissions; use IaC to manage pipelines.

42) Best practices summary:
- Use pipelines-as-code, least-privilege IAM, modular stages (source/build/deploy), automated tests & security scans, artifact immutability, cross-account roles for deploys, and monitoring/alerting on pipeline failures.

===============

AWS CodeDeploy — 40+ Interview Questions & Model Answers

1) What is AWS CodeDeploy?
- Deployment service for automating application deployments to EC2/On-Prem, ECS, Lambda and Amazon Lightsail.

2) What deployment types are supported?
- EC2/On-Prem: in-place (rolling) or blue/green. ECS: blue/green via task sets. Lambda: traffic shifting between versions.

3) How does a blue/green deployment work in CodeDeploy?
- CodeDeploy provisions new environment (green) or task set, shifts traffic gradually (weights) to green and can rollback if alarms trigger.

4) What is an AppSpec file?
- YAML/JSON file that specifies deployment hooks and artifact locations for EC2/On-Prem and Lambda deployments.

5) What lifecycle hooks are available?
- BeforeInstall, AfterInstall, ApplicationStart, ValidateService, and others allowing custom scripts to run at stages.

6) How to implement health checks and automatic rollback?
- Configure alarms in CloudWatch and associate with deployment group to trigger automatic rollback if thresholds breached during traffic shift.


7) How to deploy to ECS with CodeDeploy?
- Use ECS deployment controller set to CODE_DEPLOY, create Application and Deployment Group that reference ECS service and target groups.

8) How to manage deployment configurations?
- Use built-in configs (e.g., CodeDeployDefault.OneAtATime) or custom configurations specifying how many instances to take offline at a time.

9) How to perform in-place deployments safely?
- Use ASG with health checks, lifecycle hooks, and ensure app handles graceful shutdown; use minor batch sizes to limit blast radius.

10) How to rollback a failed deployment?
- CodeDeploy can automatically rollback on alarms or you can manually revert to previous revision via console/API.


11) How to integrate CodeDeploy in pipeline?
- Use CodePipeline with CodeDeploy action, or trigger CodeDeploy via CLI or SDK after uploading artifacts to S3/ECR.

12) How to secure deployment artifacts?
- Store artifacts in S3 with restricted access and KMS encryption; use IAM roles for CodeDeploy and instances.

13) How to instrument deployments for observability?
- Emit deployment events to CloudWatch Events/EventBridge, log hook outputs to CloudWatch Logs, and monitor deployment metrics.

14) How to minimize downtime during deploy?
- Use blue/green strategies, minimize startup time, use health checks and readiness probes, and use rolling updates with small batch sizes.

15) How to set up pre-traffic and post-traffic validations?
- Use CodeDeploy lifecycle hooks (e.g., ValidateService) to run smoke tests before full traffic cutover.

16) How to use Lambda deployments with traffic shifting?
- Configure CodeDeploy application with Lambda deployment type and define traffic shifting parameters (linear, canary).

17) How to handle database migrations in deployments?
- Run migration scripts in hooks with transaction-safe operations, run in a separate step or use a deployment pipeline that runs migrations before traffic is switched.

18) How to support multi-region deployments?
- Use CodeDeploy in each region or orchestrate multi-region deployments with pipeline orchestration and cross-region roles.

19) How to ensure idempotence in lifecycle hooks?
- Write hooks so they can be safely retried (idempotent) and log outcomes to CloudWatch.

20) How to monitor deployment progress?
- Use CodeDeploy console, CloudWatch metrics, and Deployment events to track status and failures.

21) How to handle deployment to on-prem servers?
- Install CodeDeploy agent on servers, register them with deployment group, and ensure network access to S3 and CodeDeploy endpoints.

22) How to troubleshoot agent issues?
- Check CodeDeploy agent logs, verify IAM instance profile, ensure S3 access, and validate agent version compatibility.

23) How to manage revision history?
- CodeDeploy keeps revision history; artifacts pushed to S3/ECR and referenced by deployments.

24) How to do canary deployments?
- Configure traffic shifting strategy to move small percentages over intervals (canary) via CodeDeploy settings.

25) How to coordinate application start/stop across multiple instances?
- Use lifecycle hooks and ASG settings to gracefully stop services and restart with new code.

26) How to deal with immutable infrastructure pattern?
- Use blue/green with new ASG and ALB target switching or create new ECS task set and swap.

27) How to troubleshoot deployment validation failures?
- Inspect hook logs, validate environment variables/configuration, and ensure health check endpoints respond correctly.

28) How to configure alarm-based rollback criteria?
- Add CloudWatch alarms for latency, error rate, or custom metrics and attach them to deployment group for automatic rollback.

29) How to deploy container images with CodeDeploy?
- For ECS, provide new task definition with updated image and CodeDeploy handles task set shift; for EC2, deploy artifacts that start containers via Docker.

30) How to implement gradual rollback plan?
- Use traffic shifting policies and monitor metrics; reverse weights progressively back to previous version if issues arise.

31) How to use AppSpec to run scripts conditionally?
- Use hooks and test environment variables or instance tags within scripts to conditionally execute steps.

32) How to deploy to multiple environments (dev/stage/prod)?
- Use separate deployment groups per environment with distinct target sets and apply stricter approval gates for prod.

33) How to ensure artifact integrity during deploy?
- Sign artifacts and verify signatures in deployment hooks or use S3 object versioning and checksums.

34) Scenario: CodeDeploy deployment stuck in "InProgress" — what to check?
- Check hook scripts for long-running commands, agent connectivity, CloudWatch logs for hook outputs, and if any lifecycle hooks are hanging.

35) Scenario: Deployment succeeded but app has runtime errors—actions?
- Roll back, inspect logs, run smoke tests in hooks to catch such issues earlier, and implement better pre-traffic validation.

36) How to integrate automated tests into deployment lifecycle?
- Run tests in pre-traffic hooks (ValidateService) and fail deployment if tests fail; use staging group to run acceptance tests before prod.

37) How to limit blast radius using tags or instance selection?
- Use deployment group filters by EC2 tags or Auto Scaling Group to limit which instances receive the deploy.

38) How to manage permissions for CodeDeploy?
- Use service role for CodeDeploy with least privilege policies and instance role for CodeDeploy agent with S3/CloudWatch access.

39) How to handle long-running database migrations during traffic shifting?
- Run migrations separately before traffic shifting; ensure backward-compatible schema changes or use blue-green DB strategies.

40) How to automate clean-up after blue/green?
- Post-traffic validation hook can trigger automation to decommission old resources (terminate old ASG) after successful cutover.

41) Best practices summary:
- Use blue/green for zero-downtime, implement pre/post-traffic validations, instrument hooks & logs, ensure idempotence in scripts, secure artifacts, and configure automatic rollback on meaningful alarms.

================================================================================================
CICD:

Based on my understading :
When ever we commit the code to github , The source stage will pull latest code as a listner and It will produce an artifact and It will send to build stage and The build stage look for yml file and exceute and produce artifact and 
That artifact will deploy to s3 as in deploy section . And then hit end point
You’ve got the big picture exactly right. Here’s a slightly more detailed confirmation of each step:  

1. Commit & Source Stage  
   • You push (commit) your code + buildspec.yml up to GitHub.  
   • GitHub fires a webhook (or CodePipeline polls) and Source “grabs” the very latest commit.  
   • CodePipeline packages that snapshot of your repo into a Source artifact (a ZIP of your files) and hands it off to the next stage.  

2. Build Stage  
   • CodePipeline invokes your CodeBuild project, passing in the Source artifact.  
   • CodeBuild spins up a fresh container, unzips your files, then looks for buildspec.yml in the root.  
   • buildspec.yml tells CodeBuild what to do in each phase (for example:  
       – install: `npm install`  
       – pre_build: `npm test`  
       – build: `npm run build`  
       – post_build: package the `dist/` or `public/` folder into an artifact)  
   • When those commands complete successfully, CodeBuild bundles up the generated static-site files into a second artifact and returns it to CodePipeline.  

3. Deploy Stage  
   • CodePipeline picks up that build artifact and hands it to the S3-deploy action.  
   • The S3 deploy action “syncs” all files in the artifact into your target S3 bucket (overwriting old versions or creating new ones).  
   • Because you’ve enabled static-website hosting on that bucket, once the sync is finished your site is instantly live at the bucket’s website endpoint URL.  

End-to-End Flow  
   1) You push → 2) Source pulls → 3) Build runs buildspec → 4) Build outputs site files → 5) Deploy copies them to S3 → 6) Users browse the S3 website URL  

Every git commit becomes a fully automated CI/CD run: build + test (if you add tests) + deploy—no manual steps needed once it’s wired up.

=====================================================================================================
CICD  STages :
In AWS CodePipeline each stage is made up of one or more “actions.”  Below is a breakdown of the actions you commonly see in a simple GitHub→CodeBuild→S3 pipeline:

1) SOURCE stage  
   • Action name: Source  
   • Action provider: GitHub (via CodeStar Connection or OAuth)  
   • Trigger:  
     – Webhook (GitHub pushes generate events) or  
     – Polling (CodePipeline checks every few minutes)  
   • Configuration:  
     – GitHub repository owner/name  
     – Branch (e.g. main or master)  
     – Connection ARN (if using CodeStar Connection) or OAuth token  
   • Input artifacts: none  
   • Output artifact: SourceArtifact (a ZIP of your repo at that commit)  
   • What it does:  
     – Listens for commits or polls GitHub  
     – When a change is detected, it pulls down the latest code+buildspec.yml  
     – Packages that snapshot into an artifact and passes it on  

2) BUILD stage  
   • Action name: Build  
   • Action provider: AWS CodeBuild  
   • Configuration:  
     – CodeBuild project name  
     – Compute type / runtime image (Linux standard with Node.js, etc.)  
     – Environment variables (if any)  
   • Input artifact: SourceArtifact  
   • Output artifact: BuildArtifact (your compiled/static files)  
   • What it does:  
     – Spins up a fresh build container with the specified runtimes (e.g. Node.js 20)  
     – Unzips SourceArtifact into the build environment  
     – Reads buildspec.yml to run your install, pre_build, build, post_build commands  
     – Packages everything under the declared `artifacts.base-directory` into BuildArtifact  

3) DEPLOY stage  
   • Action name: Deploy  
   • Action provider: Amazon S3 (or “S3 Deploy”)  
   • Configuration:  
     – Target S3 bucket name (your static‐website bucket)  
     – Extraction flag (extract files from the artifact archive)  
   • Input artifact: BuildArtifact  
   • Output artifacts: none (end of pipeline)  
   • What it does:  
     – Pulls in BuildArtifact from the previous stage  
     – Performs an S3 “sync”/“copy” of every file in that artifact into your bucket  
     – If you enabled static-website hosting, your files immediately become publicly available at the S3 website endpoint  

Flow summary:  
  1. GitHub push → GitHub webhook fires → Source action runs → SourceArtifact  
  2. CodePipeline passes SourceArtifact to CodeBuild → Build action runs buildspec → BuildArtifact  
  3. BuildArtifact flows into S3 Deploy action → your files sync into the website bucket → you hit the bucket’s URL and see your updated site  

That’s all the actions involved in your three-stage pipeline. Each action has a provider (GitHub, CodeBuild, or S3), consumes zero or more input artifacts, and (in the case of Source & Build) produces an artifact that is handed to the next stage.


======================================================================================================

You’ve got it exactly right—your pipeline needs two separate CodeBuild actions (one for tests, one for build), each pointing at its own YAML, and the “Test” action must come before the “Build” action so that failures in your tests block the build. Here’s how you wire it up step-by-step:

1) Split your specs in your repo  
   • unit-test-yml (runs `ng test`)  
   • build-spec-yml (runs `ng build`)  
   Place both files at the root of your GitHub repo.

2) CodePipeline stages & actions  
   Your pipeline will now have four stages instead of three:

   a) SOURCE  
     – Provider: GitHub (CodeStar Connection or OAuth)  
     – Pulls your repo, produces **SourceArtifact**  

   b) TEST  
     – Provider: AWS CodeBuild  
     – CodeBuild project: e.g. *angular-unit-tests*  
     – Buildspec override: `unit-test-yml`  
     – Input artifact: **SourceArtifact**  
     – Output artifact: (none)  
     – If any test fails or the container exits non-zero, the pipeline stops here

   c) BUILD  
     – Provider: AWS CodeBuild  
     – CodeBuild project: e.g. *angular-build-prod*  
     – Buildspec override: `build-spec-yml` (or leave blank if that’s your default `buildspec.yml`)  
     – Input artifact: **SourceArtifact**  
     – Output artifact: **BuildArtifact** (this is the contents of `dist/my-angular-project`)  

   d) DEPLOY  
     – Provider: Amazon S3  
     – Input artifact: **BuildArtifact**  
     – Target bucket: your static-website S3 bucket  
     – Action: extract & sync files into the bucket  

3) How to point each action at the right YAML  
   In the CodePipeline console (or in your CloudFormation/CDK):  
     • When you “Add action” in the TEST stage, choose your *angular-unit-tests* CodeBuild project and set “Buildspec name” (or Buildspec override) to `unit-test-yml`.  
     • When you “Add action” in the BUILD stage, choose your *angular-build-prod* CodeBuild project and set its Buildspec name to `build-spec-yml` (or rely on the default if you named it `buildspec.yml`).  

4) Execution flow  
   1. You git-push → Source fetches your commit → **SourceArtifact**  
   2. **TEST** runs `unit-test-yml` → if it passes →  
   3. **BUILD** runs `build-spec-yml` → produces **BuildArtifact** →  
   4. **DEPLOY** syncs **BuildArtifact** into S3 → new site live  

This way, any test failures immediately halt the pipeline before you even compile or deploy, keeping your releases safe and predictable.



Here’s a breakdown of what you need in place before each stage in your GitHub → CodePipeline → CodeBuild → S3 pipeline will actually work. Think of each stage as having its own “inputs” (code, artifacts, credentials) and “environment” requirements.

1. Global Prerequisites (for the entire pipeline)  
   • AWS account with permissions to create & run CodePipeline, CodeBuild, S3, IAM, CodeStar Connections.  
   • An S3 bucket to store intermediate artifacts (CodePipeline’s artifact store).  
   • IAM service role for CodePipeline (with at least `codepipeline:*`, `s3:GetObject`, `s3:PutObject` on the artifact bucket).  
   • A CodeStar Connection (or OAuth token) so CodePipeline can pull from GitHub.  
   • Your GitHub repo with:  
      – Your application source code  
      – `build-spec.yml` at repo root  
      – `unit-test.yml` (or similarly named) at repo root

2. SOURCE Stage Prerequisites  
   – Provider: GitHub (via CodeStar Connection or OAuth)  
   – Inputs needed:  
      • Connection ARN (CodeStar) or GitHub token  
      • Repo name & branch  
   – AWS resources/config:  
      • CodePipeline must be allowed to “Listen for webhook” (or be configured to poll).  
      • The artifact store S3 bucket must exist and be writable by CodePipeline.  
   – Outcome: on each git-push, CodePipeline creates a SourceArtifact (a ZIP of your repo) and moves it to the TEST stage.

3. TEST Stage Prerequisites  
   – Provider: CodeBuild  
   – CodeBuild project settings:  
      • Environment image: Linux Standard (Amazon Linux 2) which supports Docker under the hood  
      • Compute size: at least `BUILD_GENERAL1_SMALL` (or larger for faster runs)  
      • IAM role: CodeBuild service role with permissions to read the SourceArtifact (S3) and write build logs (CloudWatch)  
      • Buildspec override: point to `unit-test.yml` (instead of the default `buildspec.yml`)  
      • (Optional) VPC/subnet settings if your tests need internal resources  
   – What `unit-test.yml` typically does:  
      a) install phase  
         – Chooses Node.js runtime (e.g. 20)  
         – Installs global CLIs (e.g. `@angular/cli`) and any OS deps (e.g. Chrome for headless tests)  
      b) pre_build  
         – `npm ci` or `npm install` to fetch dependencies  
      c) build  
         – Runs `ng test --watch=false --browsers=ChromeHeadlessCI` or `npm test`  
      d) (Optional) reports: grabs JUnit XML or coverage reports for CodeBuild’s report viewer  
   – Outcome:  
      • If tests pass (exit code 0), CodePipeline proceeds to the BUILD stage  
      • If tests fail (non-zero), pipeline halts and you fix the errors first

4. BUILD Stage Prerequisites  
   – Provider: CodeBuild  
   – CodeBuild project settings:  
      • Environment image: Linux Standard (Node.js runtime—you can also use a custom Docker image)  
      • Compute size: pick based on your build time needs  
      • IAM role: same pattern—must read SourceArtifact, write BuildArtifact back into S3  
      • Buildspec: either default `build-spec.yml` or override to your production spec  
      • (Optional) enable CodeBuild caching to speed up `npm install` or Docker pulls  
   – What `build-spec.yml` typically does:  
      a) install phase  
         – Picks Node 20, installs Angular CLI globally  
      b) pre_build  
         – `npm install` for app-level dependencies  
      c) build  
         – `ng build -c production` → outputs to `dist/<project>`  
      d) artifacts  
         – Points to `dist/<project>` as the base directory and zips up everything under it  
   – Outcome: you get a BuildArtifact (your compiled static site) back into the pipeline

5. DEPLOY Stage Prerequisites  
   – Provider: Amazon S3 (Deploy action)  
   – Requirements on your S3 hosting bucket:  
      • Bucket exists and is configured for static-website hosting (index.html, error.html)  
      • Bucket policy or ACLs allow public read on the `index.html` and assets  
   – IAM role for CodePipeline: must have `s3:PutObject`, `s3:DeleteObject` (if you’re syncing) on that bucket  
   – Configuration in CodePipeline:  
      • Input artifact: BuildArtifact from the BUILD stage  
      • Action: “Extract” = true (so it unzips the artifact) and syncs to the bucket root or a prefix  
   – Outcome: your freshly built site files land in S3, and anyone hitting the bucket’s website URL sees the new version

==========================================================================================================
End-to-end, each stage needs:  
  • A source of truth (GitHub, CodeBuild project, S3 bucket)  
  • IAM roles with the right permissions (read/write to artifacts, logs, S3 objects)  
  • Runtime environment (CodeBuild container image with Node, Chrome, CLI tools)  
  • Buildspec files in your repo so CodeBuild knows exactly which commands to run  

With these in place, your pipeline will reliably fetch code, run tests in isolation, build a clean artifact, and deploy it as a static website—all fully automated.



In AWS CodeBuild’s buildspec (version 0.2), your steps are divided into four *phases* that run strictly in this order:

  1. install  
  2. pre_build  
  3. build  
  4. post_build  

Splitting your commands this way gives you a clear, repeatable structure: you prepare the environment, fetch any dependencies, do the actual compile/test, then wrap up or publish results. Here’s what each phase is for, why it exists, and what you’ll typically do inside it.

=========================================================================================================

1. install  
  • *Purpose:* Provision your toolchain and machine‐level dependencies.  
  • *When it runs:* Very first, on a brand‐new container.  
  • *Typical tasks:*  
     – Specify language/runtime versions (Node, Python, Java, etc.)  
     – Globally install CLI tools (Angular CLI, AWS SAM CLI, etc.)  
     – Install OS packages if you need them (Chrome for headless tests, image libraries, ffmpeg…)  
  • *Example snippet:*  
    ```yaml
    install:
      runtime-versions:
        nodejs: 20                # pick the Node version you need
      commands:
        - npm install -g @angular/cli@17
        - apt-get update
        - apt-get install -y google-chrome-stable
    ```
  • *Why separate?*  
     You only need to choose your runtime and machine‐wide tools once. Keeping them in “install” avoids re-declaring them later, and makes caching easier.

––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––  
2. pre_build  
  • *Purpose:* Bring in your project’s dependencies and do any setup that must happen before compilation.  
  • *When it runs:* After install, before your actual build commands.  
  • *Typical tasks:*  
     – `npm ci` or `npm install` for Node projects  
     – `pip install -r requirements.txt` for Python projects  
     – Logging into a container registry (`docker login …`) if you’re about to `docker pull` images  
     – Setting environment variables or exporting secrets  
  • *Example snippet:*  
    ```yaml
    pre_build:
      commands:
        - npm ci
        - export API_URL=https://api.example.com
    ```
  • *Why separate?*  
     You want to guarantee that *all* project dependencies are in place before you run your build or tests. Splitting it out helps isolate dependency‐related failures from real “build” logic.

––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––  
3. build  
  • *Purpose:* The core of your pipeline—compile, transpile, bundle, or run your tests.  
  • *When it runs:* After pre_build, on the fully prepared environment.  
  • *Typical tasks:*  
     – `ng build --configuration=production` for Angular  
     – `npm test` or `ng test` to run unit tests  
     – `mvn package` for a Java Maven build  
     – `dotnet build` for a .NET project  
  • *Example snippet:*  
    ```yaml
    build:
      commands:
        - ng build --configuration=production
    ```
  • *Why separate?*  
     Keeping your actual build commands in their own phase makes it very clear what steps transform source into artifacts. It’s also where you’d fail fast if compilation errors occur.

––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––  
4. post_build  
  • *Purpose:* Cleanup, package up results, or trigger downstream processes.  
  • *When it runs:* Only if the build phase completes successfully.  
  • *Typical tasks:*  
     – Copy or move built files into an “artifacts” folder (if your build tool didn’t already do it)  
     – Run integration tests or smoke tests against the built output  
     – Publish code coverage or JUnit XML reports  
     – Notify other systems (send Slack messages, call APIs)  
     – `aws s3 sync …` or `aws cloudformation deploy …` if you want to push directly from CodeBuild  
  • *Example snippet:*  
    ```yaml
    post_build:
      commands:
        - echo "Build completed on `date`"
        - aws s3 sync ./dist s3://my-static-website-bucket
    ```
  • *Why separate?*  
     You only want to package or publish *after* a successful build. This phase neatly holds your “release” steps without cluttering your compile logic.

––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––––  
Putting it all together, a full buildspec might look like this:

```yaml
version: 0.2

phases:
  install:
    runtime-versions:
      nodejs: 20
    commands:
      - npm install -g @angular/cli@17

  pre_build:
    commands:
      - npm ci

  build:
    commands:
      - ng build --configuration=production

  post_build:
    commands:
      - echo "Packaging artifacts"
      - aws s3 sync dist/my-angular-project s3://my-static-website-bucket

artifacts:
  base-directory: dist/my-angular-project
  files:
    - '**/*'
```

Why this separation matters—especially for a fresher:

  • **Clarity**: You can quickly see which step fails (install vs. pre_build vs. build vs. post_build).  
  • **Modularity**: If you later need to add tests or code coverage, you know exactly where to put them.  
  • **Reusability**: Caching dependencies, or swapping runtimes, only touches the “install” block.  
  • **Fail‐fast behavior**: CodeBuild stops at the first non-zero exit code, so errors in the install phase won’t accidentally run build commands.  

By understanding these four phases, you get full control over your CI/CD workflow’s ordering and can diagnose issues more quickly.



=========================================================================================================
Overview od CICD stages :
Here’s a breakdown of those pieces and how they fit together:

1. What are “artifacts”?  
   • In CodePipeline (and CodeBuild) an **artifact** is simply a bundle of files (your source code, built output, config files, etc.) that get passed from one stage to the next.  
   • Each stage in CodePipeline has:  
     – **Input artifacts**: what it receives from the previous stage  
     – **Output artifacts**: what it hands off to the next stage  
   • Examples in our static-site pipeline:  
     – **SourceOutput**: your raw HTML/CSS/JS from GitHub  
     – **BuildOutput**: the same files (or transformed files) after CodeBuild runs  
     – The Deploy stage then takes **BuildOutput** and writes those files into your S3 bucket.  
   • Artifact stores: you point CodePipeline at an S3 bucket (or use the default) as the central place to keep these bundles.

2. Why do we need a buildspec.yml?  
   • `buildspec.yml` is CodeBuild’s recipe for “how to build.” It tells CodeBuild:  
     – What runtime to install (e.g. `nodejs:16`)  
     – What commands to run in each phase (`install`, `pre_build`, `build`, `post_build`)  
     – Which files to treat as “artifacts” when it finishes  
   • Without a buildspec, CodeBuild wouldn’t know which shell commands to run or which folder to capture as its output.

3. Why create a *CodeBuild Project*, and what does it contain?  
   A CodeBuild project is essentially a configuration that bundles together:  
   • **Source** (GitHub, S3, CodeCommit, etc.)  
   • **Environment** (Docker image, compute size, environment variables)  
   • **Build instructions** (the `buildspec.yml`)  
   • **Artifact settings** (where to upload output, zip vs raw, path)  
   • **Service role** (IAM role that grants CodeBuild permission to pull source and push artifacts)  
   When you “run” or “trigger” this project, AWS spins up a container with your specified image, checks out the source, runs your buildspec, then uploads the results.

4. How do CodePipeline and CodeBuild interlink?  
   • CodePipeline is the **orchestrator**—it defines the sequence of stages (Source → Build → Deploy).  
   • In the **Build** stage, you choose **CodeBuild** as the provider and point to your CodeBuild project.  
   • When CodePipeline runs that stage, it:  
     1. Grabs the **SourceOutput** artifact from GitHub.  
     2. Starts your CodeBuild project, handing it SourceOutput as its **Input artifact**.  
     3. CodeBuild runs the buildspec, produces **BuildOutput** (e.g. your static files) and writes that back into the artifact store.  
     4. CodePipeline picks up BuildOutput and passes it to the next stage (Deploy).  
   • In the **Deploy** stage, you choose **Amazon S3**, point at your website bucket, and tell it which artifact to deploy.

5. In your CodeBuild project’s **Artifacts** settings you chose:  
   • Type = S3 → so CodeBuild pushes its output into an S3 location (the pipeline’s artifact bucket)  
   • Artifacts packaging = **No zip** → meaning CodeBuild will drop the files in raw form rather than wrapping them in a ZIP. This makes it easier for the S3-deploy action to copy them straight into your website bucket without an unzip step.  
   • Path left blank → means “take everything from the build’s root directory (per `base-directory`) and push all files up one level”  

Putting it all together:  
 1. **CodePipeline Source** stage fetches code from GitHub → bundles it as `SourceOutput`.  
 2. **Pipeline Build** stage kicks off your **CodeBuild project**, hands it `SourceOutput`.  
 3. **CodeBuild** spins up a container, reads your `buildspec.yml`, runs any commands you listed (in our case “nothing to build”), then collects every file into `BuildOutput` and writes them as raw files to the artifact S3 bucket.  
 4. **Pipeline Deploy** stage takes `BuildOutput`, uses the S3 deploy action to copy files into your static-hosting bucket (extracting them because they’re not zipped), making your site live and updated.  

That end-to-end artifact flow is what makes the pipeline fully automated: every git push flows through Source → Build → Deploy without any manual steps.

