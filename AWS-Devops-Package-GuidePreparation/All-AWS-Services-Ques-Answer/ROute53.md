Amazon Route 53 — 40+ Interview Questions & Model Answers
33. Name the types of Routing policies in Route53.
Answer: The various types of Routing policies in Route53 are as follows 

Failover routing
Geolocation routing
Weighted routing
Multivalue answer 
Simple routing 
Latency routing

1) What is Amazon Route 53?
- A highly available, scalable DNS and domain registration service that also provides health checks, traffic routing, and DNS-based routing policies.

2) What are the main features of Route 53?
- DNS hosting, domain registration, health checks & DNS failover, routing policies (simple, weighted, latency, geolocation, geoproximity, multivalue), and DNSSEC support.

3) How does Route 53 health checking work?
- Route 53 periodically sends HTTP/TCP/HTTPS checks to endpoints; based on results it can mark endpoints unhealthy and route traffic elsewhere.

4) What is latency-based routing?
- Routes traffic to the region/endpoint that provides the lowest latency for the end user, based on Amazon’s latency measurements.

5) How does weighted routing work?
- Allows distributing traffic across multiple resources by weight values (e.g., 70/30 split) for A/B testing or canary.

6) What is geolocation routing?
- Routes traffic based on the requester’s geographic location (country or continent) to comply with locality requirements or direct users to local content.

7) What is multivalue answer routing?
- Returns multiple healthy IP addresses in response to DNS queries, similar to a simple form of client-side load balancing.

8) What is alias record and when to use it?
- AWS-specific record type that maps a name to AWS resources (ELB, CloudFront, S3 website, API Gateway, etc.) and supports zone apex without extra cost.

9) How to use Route 53 for failover?
- Combine health checks and failover routing to direct traffic to a standby resource when the primary fails.

10) What is a hosted zone?
- Container for DNS records for a domain; each domain has a hosted zone in Route 53.

11) What are public vs private hosted zones?
- Public zones are accessible over the internet; private zones are only resolvable within specified VPCs.

12) How to manage DNS for multi-account/multi-region setups?
- Use central hosted zones and cross-account delegation, or use private hosted zones per VPC and Route 53 resolver endpoints for hybrid setups.

13) What is Route 53 Resolver?
- DNS service for hybrid cloud allowing inbound and outbound DNS queries between on-prem and AWS via Resolver endpoints and rules.

14) How to implement split-horizon DNS with Route 53?
- Use public hosted zone for internet and private hosted zone associated with VPCs for internal names; same name can exist in both with resolution behavior depending on origin.

15) What is DNS TTL and its impact?
- Time-To-Live config for DNS records; lower TTL allows faster changes but increases query rate/cost.

16) How to migrate registrar or DNS to Route 53?
- Transfer domain registration (if desired) and/or import DNS records into a hosted zone; plan TTL reductions for cutover.

17) How to secure DNS and guard against DNS hijacking?
- Enable access controls via IAM, use DNSSEC for domain signing, enforce registrar protection, and limit who can change hosted zones/records.

18) What is DNSSEC and Route 53 support?
- DNS Security Extensions provide data origin authentication and integrity; Route 53 supports DNSSEC for domain signing and validation.

19) How to create private DNS for service discovery?
- Create private hosted zones per service or per environment and associate with relevant VPCs; integrate with Cloud Map for service discovery.

20) How to troubleshoot DNS resolution failures?
- Check NS records at registrar, verify hosted zone exists and records are correct, check TTL/propagation, VPC association for private zones, and use dig/nslookup.

21) How to use alias records at the zone apex?
- Alias records allow using ALB/CloudFront at the root domain (example.com) without CNAME restrictions.

22) How to implement blue/green using Route 53?
- Use weighted routing and gradually shift weight from blue to green, or use failover routing after validation.

23) What is geoproximity (traffic flow) routing?
- Route 53 traffic flow's geoproximity policy can bias traffic to resources based on geographical proximity and optional bias values — useful for moving traffic nearer to users.

24) How to audit Route 53 changes?
- Use CloudTrail to log API calls for hosted zone and record set changes.

25) How to monitor Route 53 health checks?
- CloudWatch metrics and alarms for health check state changes and status.

26) What are common Route 53 gotchas?
- Forgetting to update registrar NS records, mixing public/private hosted zones unintentionally, high TTL causing slow failover, and not accounting for DNS caching on clients/ISPs.

27) How to handle cross-region latency testing for routing decisions?
- Use latency-based routing built into Route 53 or measure with synthetic tests from various regions to decide routing.

28) How to configure Route 53 for internal-only resources in hybrid cloud?
- Use private hosted zones associated with VPCs and Route 53 Resolver endpoints for DNS resolution across on-prem networks via inbound/outbound endpoints.

29) How to secure access to modify DNS records in Route 53?
- Use IAM roles/policies restricting changeRecordSets permissions and enforce MFA for sensitive operations.

30) How to implement weighted A/B testing for features via DNS?
- Create multiple records with weights and monitor traffic & metrics; ensure TTL is low for quick adjustments.

31) How to roll back DNS changes quickly?
- Keep previous records ready and set low TTL beforehand; revert record sets and wait for TTL propagation (cached TTL may delay rollback).

32) How to use Route 53 for API endpoints with API Gateway?
- Use alias records pointing to the API Gateway regional or edge-optimized endpoint (via CloudFront) as appropriate.

33) How to use health checks with multiple endpoints?
- Configure health checks for primary & secondary endpoints and set failover routing so traffic goes to healthy endpoints.

34) What is Route 53 Traffic Flow?
- Visual editor to create complex routing policies combining weights, latency, geolocation and multivalue answers.

35) How to implement canary releases using Route 53 and CodeDeploy?
- Use weighted routing and automation via CodeDeploy/CI to change weights progressively while monitoring.

36) How to use Route 53 with CloudFront?
- Create alias record pointing to CloudFront distribution domain; CloudFront handles edge caching.

37) What metrics are useful to monitor for Route 53?
- Health check status, latency of responses, DNS query volume (CloudWatch), and change/API call activity via CloudTrail.

38) How to debug intermittent DNS failures?
- Trace from client (dig +trace), check resolver chains, ensure NS delegation correct and health checks not flapping.

39) How to enable geo-fencing or regional restrictions via DNS?
- Use geolocation routing to send specific countries to custom endpoints or block access by directing them to an error page.

40) How to manage many records programmatically?
- Use Terraform/CloudFormation/Route53 APIs to create change batches (ChangeResourceRecordSets) or use hosted zone import/export automation.

41) Scenario: After failover test, traffic still hits failed endpoint — why?
- DNS caching at client/ISP level due to TTLs, health check not marking endpoint unhealthy or alias misconfiguration; check CloudWatch health check logs and TTLs.

42) Scenario: Private hosted zone not resolving - what to check?
- Ensure VPC-hosted zone association, correct VPC region, and that the resolver inbound/outbound endpoints exist for cross-VPC resolution.

43) How to set up split-horizon for staging/prod with same domain name?
- Use private hosted zones (VPC-scoped) for staging and public hosted zone for production; ensure proper VPC associations.

44) How to avoid downtime during DNS zone ownership transfer?
- Reduce TTL well before transfer, replicate records in target registrar, and change delegation quickly.

45) Best practices summary:
- Use low TTL during cutovers, use health checks for failover, prefer alias records for AWS resources, secure changes with IAM, log with CloudTrail, and automate record management with IaC.
