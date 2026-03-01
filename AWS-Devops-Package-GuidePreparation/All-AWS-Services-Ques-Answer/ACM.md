https://mindmajix.com/aws-sns
https://www.geeksforgeeks.org/cloud-computing/aws-amazon-web-services-sns-vs-sqs/

https://nidhiashtikar.medium.com/aws-interview-question-part-2-10bab4c34de7
https://intellipaat.com/blog/aws-certificate-manager/


Imagine a user in New York accessing your website hosted in an S3 Bucket in Mumbai.
The Request: User types https://www.myapp.com.
DNS Lookup: Route 53 tells the browser, "Go to this CloudFront URL.
The SSL Handshake (ACM's Role): Before the page loads, the browser asks, "Is this site safe?" CloudFront presents the ACM Certificate. Because the certificate is attached to CloudFront, the "Handshake" happens at the Edge Location in New York,  not in Mumbai. This makes the connection extremely fast.
Content Delivery: If the Edge Location has the image/file cached, it serves it immediately. If not, it fetches it from the Mumbai S3 bucket, caches it for the next user, and serves it.

Daily Activities :
==================
Monitoring Certificate Status: Checking the AWS Management Console or using CLI commands to confirm that all ACM-issued certificates are in the ISSUED state and not pending validation.


Checking Expiration Dates: Using Amazon CloudWatch metrics to monitor certificates that are nearing expiration, particularly for certificates not automatically managed.

Reviewing CloudTrail Logs: Reviewing AWS CloudTrail logs to track API activity related to ACM, such as RequestCertificate, DeleteCertificate, or ImportCertificate calls, to detect unauthorized changes.

Validating DNS Records: Ensuring that CNAME records (created for DNS validation) are still present and valid in Amazon Route 53 or other DNS providers to ensure automatic renewal.

Tagging Certificates: Applying tags to certificates to manage ownership, identify applications, and track renewal responsibility (e.g., Env: Prod, Team: DevOps).

Importing Third-Party Certificates: Manually importing certificates into ACM for services that cannot use Amazon-issued certificates, ensuring the certificate chain and private key are securely uploaded.

Requesting New Certificates: Provisioning new public/private certificates for new application domains or microservices using Infrastructure as Code (IaC) templates (Terraform/CloudFormation).

Deploying Certificates to Services: Associating validated ACM certificates with Elastic Load Balancers (ALB/NLB), CloudFront distributions, or API Gateways.
