Elastic Load Balancing (ALB / NLB) — 40+ Interview Questions & Model Answers

1) What is Elastic Load Balancing?
- Managed load balancing service offering ALB, NLB and Classic (legacy) to distribute traffic across targets (EC2, IPs, Lambdas).

2) When to use ALB vs NLB?
- ALB: HTTP/HTTPS layer 7 features (host/path routing, WebSockets, WAF). NLB: L4 TCP/UDP, very low latency, preserves source IP, better for TLS pass-through, and high connection rates.

3) How does ALB do path-based routing?
- Create listener rules that match request path and forward to target groups accordingly.

4) What are target groups?
- Logical groups of targets (instances, IPs, Lambda) to which load balancer forwards traffic and performs health checks.

5) How do health checks work on load balancers?
- Load balancer periodically hits a configured health check endpoint on each target and marks them healthy/unhealthy based on thresholds.

6) How to preserve client IP address?
- NLB preserves source IP; ALB adds X-Forwarded-For header (source IP is the LB IP), but when using awsvpc mode tasks get their own IPs so source IP is preserved to target.

7) How to do SSL/TLS termination?
- Configure HTTPS listener with ACM certificate on ALB (or NLB TLS listener). ALB can terminate TLS and forward plain HTTP to backends.

8) How do sticky sessions (session affinity) work?
- ALB can enable sticky sessions via load balancer-generated cookies to route subsequent requests from the same client to the same target.

9) How to scale load balancer and target groups?
- ALBs/NLBs automatically scale horizontally; scale targets via Auto Scaling Groups or ECS/EKS autoscaling.

10) What metrics to monitor for ALB/NLB?
- RequestCount, HTTPCode_Target_2XX/3XX/4XX/5XX, TargetResponseTime, HealthyHostCount, UnHealthyHostCount, TargetConnectionError for NLB.

11) How to handle host-based routing for multiple domains?
- Use ALB listener rules with host header conditions and map to different target groups.

12) How to attach WAF to ALB?
- Associate AWS WAF web ACL with ALB to filter malicious requests and block top OWASP patterns.

13) What is cross-zone load balancing?
- Distributes traffic across targets in all AZs evenly; can be enabled/disabled for Classic ELB and default for ALB/NLB.

14) How to handle WebSocket connections on ALB?
- ALB supports WebSockets and long-lived connections; ensure target timeout settings are appropriate.

15) How to do health check tuning?
- Use appropriate path, interval, timeout, and healthy/unhealthy thresholds to prevent flapping or false positives.

16) How to set up HTTP to HTTPS redirection?
- Create HTTP listener that issues a redirect action to HTTPS listener with HSTS/redirect code.

17) How to debug 502/504 errors from ALB?
- 502 indicates bad gateway from target (app crashed or incorrect port); 504 indicates target didn't respond in time or idle timeout; check target logs, security groups, and target health.

18) What are Network Load Balancer static IPs and Elastic IP support?
- NLB provides static per-AZ IP addresses and supports attaching Elastic IPs for stable IP addresses.

19) How to use NLB for TLS passthrough and target termination?
- NLB TLS listener supports TLS termination at the NLB (with certs) or pass-through; for true passthrough use TCP listener forwarding encrypted traffic to backends.

20) How to integrate ALB with ECS/EKS with dynamic ports?
- Use target type 'instance' or 'ip' and let ECS register tasks with dynamic port mapping; ALB uses target groups and health checks to route to correct port.

21) How to support HTTP/2?
- ALB supports HTTP/2 between client and ALB; ALB forwards HTTP/1.x to backend by default.

22) What is target registration/deregistration delay?
- When updating target group, deregistration delay allows in-flight requests to complete before termination; tune for graceful shutdown.

23) How to secure ALB management?
- Use IAM to control modifications, use security groups to restrict access to ALB (for internal ALBs), and enable access logging to S3.

24) What is ALB access logging?
- Logs detailed request/response info to S3 for analysis (client IP, request path, target, response codes).

25) How to use ALB with Cognito or OIDC for authentication?
- ALB supports OIDC authentication action to authenticate users via Cognito or external IdP before forwarding requests.

26) How to route traffic for A/B tests with ALB?
- Use different target groups and weighted forwarding (via multiple rules or use separate ALBs) or route via DNS weighted records.

27) How to troubleshoot reachability issues?
- Check listener and rules, target group health, security groups (ALB and target), subnet mapping and route tables for internal/external ALBs.

28) What is internal vs internet-facing ALB?
- Internet-facing ALB has public IPs and can be accessed over internet; internal ALB only has internal IPs and is accessible within VPC.

29) How to handle high connection churn?
- Use NLB for extreme connection rates; tune deregistration/idle timeouts and use keepalives where appropriate.

30) How to do blue/green deployments with ALB?
- Use multiple target groups/services, create new target group for green and change listener weights or update which target group is the primary.

31) How to implement canary routing with ALB?
- Use weighted target groups or run parallel target groups and use traffic shifting tools (CodeDeploy) to incrementally move traffic.

32) What is the impact of wrong security group on ALB targets?
- ALB security group must allow inbound from client (internet) to ALB; target security group must allow traffic from ALB security group (or NLB source IPs).

33) How to set up IPv6 with ALB/NLB?
- ALB supports IPv6 when enabled at the load balancer level and when the VPC supports IPv6.

34) How to integrate ALB with Auto Scaling lifecycle hooks?
- Use lifecycle hooks to deregister instance from target group and wait for in-flight requests before termination.

35) How to achieve zero-downtime deployments using ALB?
- Register new targets, ensure health checks pass, and gradually shift traffic using listener rules or update target groups without deleting old targets.

36) How to control timeouts?
- ALB has idle timeout (default 60s); tune backend app timeouts and deregistration delays to avoid premature termination.

37) How to use NLB with private IP targets?
- NLB can forward to private IPs in VPC as target type 'ip', useful for hybrid architectures and cross-account setups.

38) How to enable connection draining?
- Managed by deregistration delay and connection termination settings to allow graceful draining.

39) How to test ALB performance?
- Use load testing tools targeting ALB DNS, monitor TargetResponseTime, Latency, and HTTP codes while ensuring health checks remain stable.

40) Scenario: ALB health checks succeed but user traffic gets 503 — why?
- 503 can be returned by ALB when no healthy targets are available in the target group for that listener rule; verify correct target group mapping and registration.

41) Scenario: sticky sessions lost after scaling out—what to check?
- Confirm cookies are enabled, LB-generated cookies present, and that new targets are properly registered and using same session store if needed.

42) Scenario: ALB shows high 5xx errors only for certain path — steps?
- Inspect application logs for that path, check WAF rules blocking certain payloads, verify routing rule target group, and test backend endpoints directly.

43) How to configure TLS policies on ALB/NLB?
- Choose TLS policy (cipher suites, versions) on HTTPS/TLS listeners; use latest policies for security compliance.

44) How to integrate ALB with AWS Global Accelerator?
- Global Accelerator provides fixed IP addresses and routes to ALBs or NLBs for improved global performance.

45) Best practices summary:
- Use ALB for HTTP/HTTPS routing, NLB for L4 performance, keep health checks tuned, secure with SG & WAF, enable access logs, use target groups for deployments, and monitor metrics+logs for troubleshooting.
