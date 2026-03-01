Amazon ECR — 40+ Interview Questions & Model Answers

1) What is Amazon ECR?
- ECR is a managed Docker container registry for storing, scanning, and distributing container images.

2) How do you authenticate to ECR?
- Use aws ecr get-login-password piped to docker login or rely on credential helpers and IAM auth (GetAuthorizationToken).

3) What is image scanning in ECR?
- ECR can scan pushed images for vulnerabilities via Amazon Inspector (image scanning); it reports findings by layer/package.

4) How do you implement lifecycle policies?
- Define rules (tag prefixes, time-based) that keep or expire images to manage storage and costs.

5) What is cross-region replication?
- ECR can replicate images across regions for low-latency pulls and redundancy; configure replication rules and roles.

6) How to make images immutable?
- Use image tag immutability to prevent overwriting tags (force using digests for immutable deployments).

7) How do you handle large push/pull rates?
- Use ECR in same region, enable VPC endpoints, and ensure adequate network throughput; consider caching layers.

8) How are images addressed for deployment?
- Use image URIs like <account>.dkr.ecr.<region>.amazonaws.com/<repo>:<tag> or image@sha256:<digest> for immutable reference.

9) What IAM permissions are required to pull/push?
- ecr:GetAuthorizationToken, ecr:BatchGetImage, ecr:GetDownloadUrlForLayer, ecr:PutImage, and ecr:InitiateLayerUpload depending on action.

10) How to secure a private registry?
- Use IAM policies, resource policies on repository, VPC endpoints and encryption with KMS.

11) What is the recommended way to deploy a specific image version?
- Use the image digest (sha) to ensure immutability and reproducible deployments.

12) How to clean up unused images?
- Use lifecycle policies or a scheduled job to remove untagged images or those older than retention policy.

13) How to enable replication across accounts?
- Configure replication to push images to a registry in another account/region and ensure trust/IAM roles.

14) How to scan images in CI with Trivy and ECR?
- Scan images locally with Trivy before push or scan ECR pushed images by enabling ECR image scanning; parse results in CI.

15) How to use ECR with Kubernetes/EKS?
- Use IRSA or node role with ecr:GetAuthorizationToken or configure imagePullSecrets for non-ECR private registries.

16) What is ECR Public?
- A public, globally accessible registry for open-source images with public URIs and optional scanning.

17) How to reduce cold start for image pulls?
- Use smaller images, store image in same region, pre-pull images on nodes, and use a local registry cache.

18) How to troubleshoot "access denied" on docker push?
- Verify credentials (aws ecr get-login), IAM policy grants PutImage, check repository policy and encryption settings.

19) How to handle multi-arch images?
- Use manifest lists and build multi-arch images (buildx) and push as a single OCI manifest to ECR supporting multiple platforms.

20) What is ECR lifecycle policy syntax?
- JSON rules specifying tag prefixes, count retention or age-based expiration; test policy in a lower environment.

21) How to monitor ECR usage?
- Use CloudWatch metrics (containerRegistry/UnusedBlobSize) and set alarms for storage growth; audit events in CloudTrail.

22) How to restrict who can delete images?
- Use IAM policies to restrict ecr:BatchDeleteImage and ecr:DeleteRepository to authorized roles only.

23) How to secure cross-account pull access?
- Use resource-based repository policies granting another account's role permission to BatchGetImage and GetDownloadUrlForLayer.

24) Why use image digests instead of tags?
- Digests are immutable references to a specific image content and avoid surprises from tag mutation.

25) How to integrate ECR with CI (GitHub Actions/CodeBuild)?
- CI pushes image to ECR using aws credentials; enable scanning and use lifecycle policies; set proper push perms.

26) How to reduce ECR storage costs?
- Use lifecycle policies, clean up old tags, and replicate only necessary repos across regions.

27) How to handle large images and layer caching in CI?
- Use build cache, push intermediate cache layers to ECR (if supported) or use buildkit cache exporter to speed builds.

28) How to implement a CI step to fail on critical CVEs for images stored in ECR?
- After push, trigger image scan and parse scan findings via DescribeImageScanFindings and fail based on severity.

29) How to use repository policies to limit access by IP or VPC?
- Attach resource policies to repository to allow principal and condition-based access (e.g., aws:SourceIp or aws:VpcEndpoint).

30) How to migrate images between registries?
- Pull from source, tag for destination, and push to target, or use registry replication features if supported.

31) How to allow ECR access from within a private subnet without NAT?
- Use ECR interface VPC endpoints (com.amazonaws.<region>.ecr.api and ecr.dkr) and S3 gateway endpoint for layer pulls that read from S3.

32) How to troubleshoot slow pulls from ECR?
- Check network bandwidth, region mismatch, large image size, ECR throttling, or missing VPC endpoints causing cross-AZ traffic.

33) What are best practices for tagging images?
- Use semantic versioning or git sha, have `latest` for development only, and prefer digests for production.

34) How to protect images against accidental deletion?
- Use tag immutability and IAM-based restrictions on delete operations.

35) How to use image scanning lifecycle in production?
- Scan images on push, notify teams on new critical vulnerabilities, block promotion to prod until fixed or accepted.

36) How to handle CI credentials security for ECR push?
- Use short-lived credentials (OIDC, assume-role) in CI, avoid storing long-lived keys in pipelines.

37) How to enable cross-region replication latency considerations?
- Understand replication is asynchronous and plan for eventual consistency; test failover pull scenarios.

38) How to configure encryption for images at rest?
- ECR uses SSE-S3 by default; you can use SSE-KMS to encrypt with a KMS key under your control.

39) How to integrate ECR with EKS for private image pulling in a multi-account setup?
- Create IAM role in target account, grant cross-account GetAuthorizationToken and BatchGetImage, and assume role from cluster nodes or use IRSA.

40) Scenario: CI pipeline reports image scan errors from ECR—how to handle in practice?
- Parse findings, triage by severity/fixability, update base image/dependencies, rebuild and rescan, and block promotion if required.

41) Scenario: Unexpected image overwrite due to same tag—mitigation?
- Use tag immutability policies or use unique tags (git-sha) to avoid tag mutation.

42) Scenario: ECR push fails with "insufficient scope"—what is the fix?
- Ensure the IAM principal has ecr:PutImage and related permissions and check token expiry for auth.

43) What monitoring and auditing is available for ECR?
- CloudTrail logs API calls (push/pull/delete), CloudWatch metrics for storage, and image scan logs via events/notifications.

44) Best practices summary for ECR?
- Use immutable references (digests), enable image scanning, lifecycle policies, use least-privilege IAM, and replicate as needed for performance.

