Amazon ECS / AWS Fargate — 40+ Interview Questions & Model Answers

1) What is ECS and what is Fargate?
- ECS is AWS’s container orchestration service; Fargate is a serverless compute engine for containers where you don't manage EC2 instances.

2) What comprises a task definition?
- Task definitions declare container images, CPU/memory, environment variables, port mappings, log configuration, volumes, IAM roles, and other container-level settings.

3) What is the difference between task role and execution role?
- Task role is assumed by application containers to call AWS APIs; execution role is used by ECS agent to pull images and send logs to CloudWatch.

4) How are services and tasks different?
- A Service maintains a desired count of tasks and integrates with load balancers; tasks are individual running containers.

5) How do you update containers in ECS?
- Register a new task definition revision with new image and update the service to use that revision; ECS triggers deployment replacing tasks.

6) How does ECS integrate with ALB?
- Use service load balancer configuration pointing container name/port to target group; ALB health checks determine task readiness.

7) What is awsvpc networking mode?
- Each task gets its own ENI and IP address, enabling VPC-level networking and security groups per task (used by Fargate).

8) How to troubleshoot ImagePullBackOff in Fargate?
- Check ECR permissions, execution role policies, image tag/digest, and registry network access (VPC endpoints).

9) How to debug task startup failures?
- Review CloudWatch Logs for container logs, task events (describe-tasks), check exit codes and health check failure reasons.

10) What is service discovery in ECS?
- AWS Cloud Map integration provides DNS-based discovery with service names resolving to task IPs.

11) How to implement blue/green deployments?
- Use CodeDeploy ECS deployment type or run two services and shift traffic via ALB target group weights.

12) What are capacity providers?
- Capacity providers abstract compute capacity (Fargate, EC2) and allow mixing capacity types with ASG for EC2 mode.

13) How to scale ECS services?
- Use Service Auto Scaling with target tracking (CPU/memory), CloudWatch alarms on custom metrics, or step policies.

14) How to run cron-like tasks?
- Use Scheduled Tasks (EventBridge) to run ECS tasks on schedule.

15) How to manage secrets in ECS?
- Reference Secrets Manager or SSM Parameter Store in task definition so containers receive secrets via environment or secrets files.

16) What are common Fargate limitations?
- Limits on ephemeral storage by default (can be increased), ENI per task considerations, and supported platforms/CPU-memory combinations.

17) How to enable ECS Exec?
- Enable ECS Exec in task definition and service, give execution role permissions, and use aws ecs execute-command to run commands in container.

18) How to log container output?
- Configure awslogs log driver to send logs to CloudWatch Logs, or use FireLens to route to Elasticsearch/Datadog.

19) How to do health checks properly?
- Use both container health checks and ALB target health checks; configure grace periods so start-up latency doesn't cause failure.

20) How to perform a rolling update with minimal downtime?
- Configure deployment minimum and maximum healthy percent to control concurrency and ensure enough healthy tasks remain.

21) How to handle service discovery when tasks move IPs?
- Use Cloud Map DNS records updated by ECS or use ALB to route traffic to target groups.

22) How to troubleshoot sudden task restarts?
- Check for OOMKilled status, container exit reasons, or failing health checks; inspect CloudWatch metrics and logs.

23) How to optimize startup time?
- Reduce image size with multistage builds, use ECR in same region, enable registry VPC endpoint, and use smaller base images.

24) How to allow containers access to ECR?
- Grant execution role ecr:GetAuthorizationToken and image permissions; for private registries use imagePullSecrets or registry auth.

25) What is task placement strategy?
- For EC2 mode, strategies include binpack, random, spread; for Fargate placement is platform-managed but you can set constraints.

26) How to secure ECS tasks and services?
- Use task IAM roles, security groups for awsvpc mode, use private subnets and proper NSGs, and scan images before push.

27) How to handle logging and tracing correlation?
- Inject trace IDs into app logs, enable X-Ray (with daemon or SDK) for tracing, and index logs into Elasticsearch for correlation.

28) How to scale out when ALB request count increases?
- Use target tracking scaling policy based on ALB RequestCountPerTarget metric or custom application metric.

29) How to migrate from ECS EC2 to Fargate?
- Replace EC2 capacity with Fargate capacity providers or create new Fargate services, ensure task networking (awsvpc), and update task defs for Fargate supported settings.

30) How to perform blue/green with minimal downtime?
- Use CodeDeploy ECS blue/green deployments with traffic shifting and validation hooks.

31) What CloudWatch metrics are critical for ECS?
- CPUUtilization, MemoryUtilization, TaskCount, RunningTaskCount, Service errors, ALB target group HealthyHostCount.

32) How to troubleshoot when a task cannot write to disk?
- Check container permissions, mount points (EFS for persistent storage), and task role IAM for S3 access if writing to S3.

33) How to use EFS with ECS Fargate?
- Configure EFS access point, mount in task definition with correct security group and EFS CSI/ENI support for Fargate.

34) What are differences between ECS and EKS?
- ECS is AWS-native, simpler; EKS is Kubernetes offering more flexibility, ecosystem and complexity.

35) How to handle multi-container task with sidecar?
- Define multiple containers within the same task definition and configure container dependencies and shared volumes.

36) How to roll back a failed deployment?
- Revert service to previous task definition revision or use CodeDeploy automatic rollback settings on alarms.

37) Why might tasks be stuck in PROVISIONING?
- Subnet/ENI capacity issues, insufficient ENI quotas, or Fargate platform resource constraints in the AZ.

38) How to update environment variables for a running service?
- Create a new task definition revision with updated env vars and update the service to use it.

39) How to debug ENI exhaustion for Fargate?
- Check ENI quota per instance type and number of tasks per subnet; use different subnets or increase capacity.

40) How to secure image pull and push operations?
- Use fine-grained IAM for ECR, encryption at rest, VPC endpoints, and pull using private registry credentials with minimal permissions.

41) Scenario: Tasks repeatedly fail with "RESOURCE:CPU" - what to do?
- Increase CPU in task definition, tune app concurrency, or scale service out; ensure CPU/memory reservation matches app behavior.

42) Scenario: Health checks succeed but ALB returns 502/504 - why?
- Check container listening port mapping, app responsiveness under load, reverse proxy config, and target group timeouts.

43) Scenario: Deployment slows because images are large—solutions?
- Optimize Dockerfile (multi-stage), use smaller base images, enable layer caching in CI, and use ECR lifecycle policies to retain needed tags.

44) Scenario: ECR image not found during task start—what to check?
- Verify image tag/digest exists, correct repository/URI in task definition, and ECR replication/region if cross-region.

45) Best practices checklist for ECS/Fargate?
- Scan images, use least-privilege roles, use health checks & graceful shutdown, monitor metrics & logs, automate CI/CD and version task defs.

Q: What roles and permissions are required for ECS tasks?
A: Two roles:
- executionRoleArn (instance profile): ecr:GetAuthorizationToken, ecr:BatchGetImage, logs:CreateLogStream, logs:PutLogEvents, s3:GetObject, kms:Decrypt (if KMS).
- taskRoleArn: least-privilege policies the app needs at runtime (DynamoDB, S3 read/write, Secrets Manager access). Avoid reusing execution role for app permissions.

