AWS KMS (Key Management Service) — 45 Interview Questions & Model Answers (concise)

https://www.geeksforgeeks.org/devops/aws-cloud-key-management-service-kms/


1) What is AWS KMS?
- Managed service to create, manage, and use cryptographic keys for data encryption and signing.

2) What key types exist in KMS? 
- Customer Managed Keys (CMKs) and AWS Managed Keys; CMKs can be symmetric or asymmetric.

3) What is envelope encryption?
- Data encrypted with a data key; data key is encrypted by KMS CMK—reduces direct KMS API calls and improves performance.

4) How to generate data keys?
- Use GenerateDataKey / GenerateDataKeyWithoutPlaintext to obtain encrypted data key and plaintext data key (use for immediate encryption).

5) How to control access to keys? 
- Use key policies (primary control), IAM policies, grants, and grants for temporary access.

6) What's the difference between key policy and IAM policy?
- Key policy is the authoritative permission for a CMK; IAM policies grant permissions but key policy must allow IAM principals.

7) How to rotate keys?
- Enable automatic rotation for CMKs (annually) or perform manual key rotation by creating a new CMK and re-encrypting data.

8) How to audit KMS usage?
- CloudTrail logs KMS API calls; use CloudWatch for operational metrics and Key usage metrics.

9) What is KMS grant?
- Temporary delegation mechanism to give a principal permissions to use a CMK for a limited time or purpose.

10) How to encrypt S3 objects using KMS?
- Use SSE-KMS server-side encryption by specifying aws:kms key or use client-side envelope encryption.

14) How does KMS pricing work?
- Charges for keys (customer-managed) and for API requests; factor in GenerateDataKey, Encrypt, Decrypt calls.

15) What is KMS key deletion?
- Schedule key deletion with a waiting period (7-30 days) to prevent accidental loss; immediate deletion not allowed.

16) How to protect keys from deletion?
- Use key policy to limit who can schedule deletion and enable multi-account safeguards.

17) What are asymmetric keys use cases?
- Digital signatures and asymmetric encryption (e.g., EC/RSA) for verifying or distributing secrets securely.


19) How to manage regional keys?
- KMS keys are regional; for cross-region replication of encrypted data, copy encrypted data and use cross-region keys or re-encrypt.
