AWS IAM / STS / SSO — 40+ Interview Questions & Model Answers


https://www.k9security.io/docs/aws-iam-interview-questions/

https://medium.com/@nbkumar2103/-621e74a451e8
https://dev.to/imsushant12/interview-questions-on-aws-identity-and-access-management-iam-5cb4
https://skphd.medium.com/aws-identity-and-access-management-iam-interview-questions-and-answers-39112e390922

What is an IAM role? Answer: An IAM role is an AWS identity with permissions policies that determine what tasks it can perform. It is used to grant permissions to resources within your AWS account.

How do you associate an IAM role with an EC2 instance? Answer: You associate an IAM role with an EC2 instance by attaching the role to the instance during launch or by stopping the instance, modifying the instance settings, and then attaching the role.

What are the advantages of using IAM roles with EC2 instances? Answer: Using IAM roles allows you to grant specific permissions to instances without having to share security credentials. This enhances security and simplifies management.


1) What is AWS IAM?
- Identity and Access Management (IAM) controls who (users/roles) can do what (policies) on which resources in AWS.

2) What are IAM users, groups, and roles?
- User: long-term credentials for person/service. Group: collection of users with shared policies. Role: assumable identity with temporary credentials for services or cross-account access.

3) What is STS?
- Security Token Service issues short-lived temporary credentials (AssumeRole) for cross-account access, federation, or service access.

4) What is IAM policy language?
- JSON statements with Effect, Action, Resource, and optional Condition to allow/deny actions.

5) What is the principle of least privilege?
- Grant only the minimum permissions necessary for a principal to perform its tasks.

6) How to grant cross-account access?
- Create role in target account with trust policy allowing principal from source account to assume it; use IAM policies for permissions.

7) What is IAM role chaining and how to avoid risks?
- AssumeRole can be chained; ensure MFA and session duration restrictions to prevent privilege escalation.

8) How to secure access keys?
- Avoid long-lived access keys; use IAM roles, rotate credentials, and use STS/assume-role or OIDC for CI.

9) What is IAM policy evaluation logic?
- Explicit Deny overrides Allow. If no Allow found, access is denied by default.

10) How to handle service principals in trust policies?
- Use "Service": "ec2.amazonaws.com" or appropriate service principal to allow services to assume roles.

11) What is AWS SSO / IAM Identity Center?
- Managed service for centralizing SSO access to AWS accounts and SaaS apps, integrating with external IdP (SAML/SCIM).

12) How to integrate OIDC with CI/CD?
- Use OIDC provider (e.g., GitHub Actions) to assume an IAM role without managing long-lived keys.

13) How to use IAM conditions for security?
- Conditions like aws:SourceIp, aws:RequestTag, aws:MultiFactorAuthPresent, or aws:PrincipalTag fine-tune access.

14) How to manage permissions for EC2 instances?
- Use IAM instance profiles (roles) so applications on instances get temporary credentials.

15) How to use session policies in STS?
- Limit temporary credentials via session policies attached during AssumeRole for finer control.

16) How to rotate credentials for human users?
- Enforce key rotation policies and use IAM Access Analyzer to find unused keys.

17) What are inline policies vs managed policies?
- Inline policies are embedded in a single principal; managed policies are reusable and versionable (AWS-managed or customer-managed).

18) How to audit IAM changes?
- Use CloudTrail to log IAM API calls, and Config rules to detect overly permissive policies or public S3.

19) How to avoid privilege escalation via policies?
- Avoid policy combinations that allow iam:PassRole plus admin actions; use IAM Access Analyzer to detect risky policies.

20) How to implement least privilege for Lambda functions?
- Attach minimal role to function with only required AWS actions; use resource-level permissions where possible.

21) What is permission boundary?
- Limits the maximum permissions an IAM entity can have, used to restrict what an admin can delegate.

22) How to handle temporary elevated access for admins?
- Use just-in-time access via SSO with approval workflows, or assume-role with MFA and time-bound permissions.

23) How to restrict S3 access to VPC endpoints?
- Use conditions in bucket policy (aws:sourceVpce or aws:sourceVpc) to restrict access via a specific VPC endpoint.

24) How to secure IAM roles for Kubernetes (IRSA)?
- Create IAM role with trust for OIDC provider and annotate service account; limit permissions to least privilege.

25) How to manage role trust policies securely?
- Use explicit principal ARNs, avoid wildcard principals, and use condition to restrict source accounts.

26) How to use Access Advisor / IAM Access Analyzer?
- Access Advisor shows recent service access; Access Analyzer evaluates resource-based policies for external access.

27) What are common mistakes in IAM?
- Overuse of wildcard "*", granting iam:PassRole broadly, long-lived root access keys, and lack of MFA on privileged accounts.

28) How to protect the root user?
- Remove root access keys, enable MFA, and use root only for limited account-level tasks.

29) How to enforce MFA for sensitive operations?
- Use IAM policy conditions (aws:MultiFactorAuthPresent) to require MFA for critical actions.

30) How to handle cross-account S3 access with roles?
- Create role in S3 account trusted by external account and grant s3:GetObject, with bucket policy allowing the role ARN.

31) How to debug AccessDenied errors?
- Check IAM policy evaluation with policy simulator, review CloudTrail for who/what tried, and ensure resource ARNs match.

32) What is service-linked role?
- Role predefined by an AWS service that grants the service permissions to manage resources on your behalf.

33) How to limit session duration?
- Set MaxSessionDuration on roles so assumed credentials expire sooner if needed.

34) How to use tags with IAM for attribute-based access control?
- Include aws:RequestTag or aws:PrincipalTag conditions in policies to enforce tag-based permissions.

35) How to revoke temporary credentials?
- STS credentials cannot be directly revoked; reduce role trust or change role policy, or rotate role permissions. Use session revocation with IAM Identity Center sessions where supported.

36) How to detect unused IAM entities?
- Use IAM Access Advisor and access logs; delete unused users/keys and consolidate with SSO.

37) What is the relationship between IAM and Organizations SCPs?
- SCPs limit the maximum permissions for accounts under an Organization; they do not grant permissions by themselves.

38) How to allow third-party SaaS to assume a role?
- Use role with trust policy granting external AWS account or use SAML/OAuth federation as appropriate with tight conditions.

39) How to secure CI/CD pipelines (Jenkins/GitHub Actions)?
- Use OIDC-based trust where supported, assume-role with scoped policies, minimize permissions in CI agents.

40) Scenario: cross-account assume-role fails—what to check?
- Verify trust policy principal, role ARN used, external ID if required, STS region endpoints, and MFA requirements.

41) How to grant temporary database credentials?
- Use AWS RDS IAM authentication or Secrets Manager with rotation and appropriate IAM access.

42) How to handle service principal changes (like new AWS service)? 
- Update trust policies and managed policies; monitor AWS announcements for service principal changes.

43) Best practices summary:
- Use IAM roles (no long-lived keys), enforce least privilege, use SSO/Identity Center for human access, enable MFA, audit with CloudTrail and Access Analyzer, and automate IAM with IaC templates.

44) One-liner for interviews:
- "IAM/STS/SSO provide identity, temporary credentials, and centralized SSO—use roles, OIDC and least-privilege with strong auditing to secure AWS access."

==============================================================================================
Here’s a concise, structured breakdown of AWS IAM “building blocks,” how they relate, some real-world scenarios, plus a quick-reference mapping and best-practice notes.

1. Concepts & Definitions
-------------------------
• IAM Policy  
  – A JSON document that defines permissions (Effect, Action, Resource, Condition).  
  – Two kinds: Identity-based (attach to users/groups/roles) and Resource-based (attach to resources).

• Permissions  
  – The “verbs” you allow or deny: e.g. `s3:GetObject`, `ec2:StartInstances`.  
  – Evaluated at request time: implicit deny → explicit allow → explicit deny.

• IAM Role  
  – An identity you can assume (by a user, service, or external principal).  
  – Has a trust policy (who can assume) and permission policies (what they can do).  
  – No long-term credentials—ideal for services, cross-account access, federated users.

• Resource Policy  
  – A policy directly attached to a resource (e.g. S3 bucket, SNS topic, SQS queue, KMS key).  
  – Controls who (which principal) can perform specified actions on that resource.

2. Quick-Reference Mapping
---------------------------
Type            | Attach-to                    | Purpose                      | Example snippet  
--------------- | -----------------------------|------------------------------|-------------------
Identity policy | User / Group / Role          | Grant permissions to principal |  
```json
{
  "Version":"2012-10-17",
  "Statement":[{
    "Effect":"Allow",
    "Action":["s3:ListBucket","s3:GetObject"],
    "Resource":["arn:aws:s3:::my-bucket","arn:aws:s3:::my-bucket/*"]
  }]
}
```  
Resource policy | S3 bucket / SNS topic / KMS key | Grant/restrict by resource  |  
```json
{
  "Version":"2012-10-17",
  "Statement":[{
    "Effect":"Allow",
    "Principal":{"AWS":"123456789012"},
    "Action":"kms:Decrypt",
    "Resource":"*"
  }]
}
```  
Trust policy   | IAM Role                       | Who can assume the role      |  
```json
{
  "Version":"2012-10-17",
  "Statement":[{
    "Effect":"Allow",
    "Principal":{"Service":"ec2.amazonaws.com"},
    "Action":"sts:AssumeRole"
  }]
}
```

3. Real-World Scenarios
------------------------
Scenario A – Grant Lambda read-only access to S3  
  1. Create an IAM role with a trust policy trusting `lambda.amazonaws.com`.  
  2. Attach an identity policy that allows `s3:GetObject` on the target bucket.  
  3. Configure your function to assume this role.

Scenario B – Cross-account S3 access  
  1. In Account A (bucket owner), attach a resource policy on the bucket specifying Principal = Account B’s root or specific IAM role.  
  2. In Account B, grant the role a matching identity policy to call `s3:GetObject` on `arn:aws:s3:::bucket-A/*`.

Scenario C – User federation (corporate IdP → AWS)  
  1. Configure AWS as a SAML/OIDC provider.  
  2. Define IAM roles with trust policies allowing that OIDC/SAML provider, scoped by attributes (e.g. `StringEquals`: `groups=DevTeam`).  
  3. Map IdP assertions to roles—users get temporary credentials with permissions defined by the role’s policies.

Scenario D – KMS key shared across accounts  
  1. KMS resource policy in Account A grants `kms:Decrypt`/`kms:Encrypt` to a role/ARN in Account B.  
  2. Account B role has identity policy permitting use of that key ID.

4. Best-Practice Notes
-----------------------
– Least Privilege: Start closed, then explicitly open only needed actions/resources.  
– Managed vs Inline Policies: Prefer AWS- or customer-managed policies for reusability. Use inline only for tightly-scoped, one-off cases.  
– Permission Boundaries: Limit the maximum permissions an IAM entity can obtain (useful for delegated admins).  
– Role Chaining & Session Duration: Mind the max session limits—default 1 h, up to 12 h for roles.  
– Tag-based Access Control: Tag IAM resources and use condition keys (e.g. `aws:ResourceTag`) for dynamic scoping.  
– Audit & Monitor: Enable CloudTrail for all regions; use Access Advisor to review unused permissions; regularly rotate keys.  
– Resource Policies vs Identity Policies: Resource policies can grant cross-account access without touching the grantee’s IAM account. Identity policies only affect principals in your account.

5. Summary
----------
• IAM policies define “who can do what” on which resources.  
• Permissions are evaluated by merging identity-based + resource-based policies.  
• Roles are “assumable” identities—use them for services, cross-account, and federation.  
• Resource policies live on the resource itself—ideal for sharing/access control at the resource boundary.  
• Always apply least privilege, audit frequently, and leverage AWS managed constructs where possible.





========================

IAM:


Consists of • Version: policy language version, always include “2012-1017” • Id: an identifier for the policy (optional) • Statement: one or more individual statements (required) • Statements consists of • Sid: an identifier for the statement (optional) • Effect: whether the statement allows or denies access (Allow, Deny) • Principal: account/user/role to which this policy applied to

Action = the operation you want to perform

• File‐system example: read a file, write to a file, delete a file, list a folder

• IAM equivalent: s3:GetObject, s3:PutObject, s3:DeleteObject, s3:ListBucket

Resource = the specific file or folder you’re targeting

• File‐system example: /home/alice/docs/report.pdf or /home/alice/photos/

• IAM equivalent: arn:aws:s3:::my-bucket/documents/report.pdf

arn:aws:s3:::my-bucket/photos/*

IAM roles:


Putting that together, a policy that lets you read any document but only write into a “drafts” folder might look like
Scenario overview

• You have images uploaded to an S3 bucket (“incoming-images”).

• A Lambda function picks up each new image, resizes it, and writes the result to another S3 bucket (“processed-images”).

• You also have an EC2 instance running a cron job that periodically archives old “processed” images into Glacier.

• You manage all of these resources using a CloudFormation stack.

Yes—any time one AWS service needs to call another on your behalf, you give it an IAM role rather than embedding credentials or calling things “manually.”  Attaching a role automatically supplies short-lived credentials and scopes exactly what that service can do.

====================================================================================================

