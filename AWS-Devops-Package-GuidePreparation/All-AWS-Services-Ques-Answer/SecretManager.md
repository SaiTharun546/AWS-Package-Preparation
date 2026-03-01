AWS Secrets Manager — 45 Interview Questions & Model Answers (concise)

https://medium.com/@nbkumar2103/-a4c27fdfe93c
https://mihirpopat.medium.com/mastering-aws-secrets-manager-10-scenario-based-interview-questions-answers-7efbed08453b
https://www.geeksforgeeks.org/devops/aws-secrets-manager/


1) What is AWS Secrets Manager?
- Managed service to securely store, rotate, and retrieve secrets (DB credentials, API keys) with integrated rotation capabilities.

2) How does Secrets Manager differ from SSM Parameter Store?
- Secrets Manager focuses on secrets with rotation and higher per-secret cost; Parameter Store Standard/Advanced stores config and secrets (no built-in rotation).

3) How to retrieve a secret securely?
- Use SDK/CLI/GetSecretValue with IAM permissions; avoid logging secrets; use encryption with KMS.

4) How to rotate secrets automatically?
- Attach a Lambda rotation function that performs create-test-set steps and updates the secret and target resource.

5) What permissions are required to read a secret?
- Secrets Manager GetSecretValue and decrypt permission on the KMS key used to encrypt the secret.

6) How to audit access to secrets?
- CloudTrail logs Secrets Manager API calls; monitor via CloudWatch and alert on unusual access patterns.

7) How to manage secret versions?
- Each rotation creates a new SecretVersion; retrieve AWSCURRENT, AWSPENDING, or AWSPREVIOUS version stages.

8) How to store arbitrary JSON secrets?
- Secrets can be JSON strings containing multiple values (username, password, endpoints).

9) How to use secrets in Lambda/ECS/EKS?
- Retrieve secrets via SDK at runtime, or use native integrations (ECS task secrets, EKS via external-secrets operator).

10) How to rotate database credentials?
- Use built-in rotation templates or custom Lambda to change DB password, update secret, and test access.

11) How to secure access from EC2/ECS without keys?
- Use IAM roles (instance/profile or task role) so code can call Secrets Manager with temporary credentials.

12) How to migrate secrets from file-based storage to Secrets Manager?
- Script uploading secrets via SDK/CLI, update applications to fetch secrets from Secrets Manager, and deprecate files.

13) How to protect against accidental deletion?
- Enable resource-based policies and tags; Secrets Manager supports recovery window for deletion.

14) How to use secrets with CloudFormation?
- Use dynamic references {{resolve:secretsmanager:secret-id:SecretString:json-key}} to fetch secret values during stack creation (note IAM permissions).

15) How to cache secrets in applications?
- Cache in-memory for TTL, but honor rotation by periodically refreshing or using version metadata.

16) How to secure rotation Lambda functions?
- Ensure rotation Lambda has least-privilege IAM, secure environment variables, and logs avoid printing secrets.

17) How to integrate Secrets Manager with CodeBuild/CodePipeline?
- Provide service role permission to retrieve secrets at build/deploy time and avoid exposing secrets in logs.

18) What is secret replication?
- Use Secrets Manager cross-region replication to replicate secrets across regions for DR and latency.

19) How to handle multi-account secret access?
- Use resource policies on secrets allowing principals from other accounts or replicate secrets.

20) How to avoid secrets sprawl?
- Centralize secrets into Secrets Manager and remove hard-coded secrets from code/repositories.

21) How to rotate API keys and third-party secrets?
- Implement rotation logic via Lambda that calls third-party API to create new key and update Secrets Manager.

22) How to encrypt secrets at rest?
- Secrets Manager uses KMS; you can specify a customer managed CMK for control/audit.

23) How to structure secrets for multiple environments?
- Use naming conventions or separate secret per environment (prod/stage) and manage via tags/permissions.

24) How to grant limited access to secrets?
- Use resource-based policies and IAM policies to allow specific actions and specify conditions (VPC, IP).

25) How to debug "AccessDenied" when retrieving secret?
- Check IAM permissions for GetSecretValue, KMS decrypt permissions, and resource policy on secret.

26) How to safely reference secret values in environment variables?
- Avoid storing plaintext; instead, fetch at startup using SDK or use platform-native secret injection mechanisms (ECS secrets).

27) How to rotate secrets with zero downtime?
- Use AWSPENDING/AWSCURRENT staging labels to stage new secret, update application to support both keys during transition, then finalize rotation.

28) How to secure secret audit trail?
- Use CloudTrail for API activity and SNS/EventBridge for alerts on secret access or changes.

29) Scenario: secret update fails to propagate — how to troubleshoot?
- Verify application refresh logic, secret version label, permissions on new secret version, and rotation function success logs.

30) How to import existing credentials into Secrets Manager?
- Use create-secret with SecretString, ensure no plain text in logs, and tag/categorize secrets.

31) How to enforce secret policies organization wide?
- Use IAM policies, Service Control Policies (SCPs), and tagging policies to restrict creation and sharing.

32) What are secret staging labels?
- AWSCURRENT/AWSPENDING/AWSPREVIOUS indicate lifecycle of secret versions for rotation and rollbacks.

33) How to use Secrets Manager with RDS for automatic rotation?
- Use built-in rotation templates for RDS engines to automatically manage DB credential rotation.

34) How to ensure high availability and DR for secrets?
- Use cross-region replication and store secrets in multiple regions; ensure CMK and policies replicated.

35) How to handle secrets in serverless?
- Fetch secrets at cold start and cache securely; use Lambda environment variables only for pointers, not plaintext.

36) How to manage secrets lifecycle via IaC?
- Create secrets via CloudFormation/Secrets Manager API, but avoid embedding secret values in templates; use dynamic references.

37) How to alert on secret access anomalies?
- Monitor CloudTrail for unusual GetSecretValue patterns and set CloudWatch/GuardDuty alerts.

38) Scenario: rotation Lambda cannot update DB password — causes?
- Lambda missing DB network access (VPC/subnet), missing DB credentials to authenticate, or insufficient DB privilege.

39) How to version secrets for rollback purposes?
- Use secret version stages; on failure you can set AWSCURRENT to previous version for quick rollback.

40) How to avoid exposing secrets in logs?
- Ensure Lambda/CI scripts do not echo secret values, and mask secrets in console logs where supported.

41) How to handle secret encryption context?
- Use encryption context with KMS if you require additional checks during decryption (optional in Secrets Manager).

42) How to enable secret rotation for custom service?
- Implement Lambda rotation with createSecret, setSecret, testSecret, and finishRotation steps following rotation workflow.

43) How to restrict who can create secrets?
- Use IAM policies and require certain tags/prefixes; audit creation via CloudTrail.

44) How to store binary secrets (certs)?
- Encode as base64 in SecretString or use SecretBinary supported by Secrets Manager.

45) Best practices summary:
- Centralize secrets in Secrets Manager, enable rotation for credentials, use least-privilege IAM, avoid embedding secrets in code or templates, monitor access via CloudTrail, and use cross-region replication for DR.
