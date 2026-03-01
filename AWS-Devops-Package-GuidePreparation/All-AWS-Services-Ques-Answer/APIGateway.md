Amazon API Gateway — 40+ Interview Questions & Model Answers
https://mindmajix.com/aws-api-gateway-interview-questions


Daily ACtivties , One Example :
================================================
1) What is Amazon API Gateway?
Amazon API Gateway is a fully managed AWS service that acts as a "front door" for applications to access data, business logic, or functionality from backend services, such as AWS Lambda, EC2, or any web application. It handles the heavy lifting involved in running APIs at scale, including traffic management, security, monitoring, and version management. 

Key Features and Benefits
=============================
API Types: Supports building three types of APIs:
HTTP APIs: Optimized for serverless workloads and low latency/cost RESTful APIs.
REST APIs: A feature-rich option offering API management features like usage plans, API keys, and caching in a single solution.
WebSocket APIs: Enables real-time, two-way communication applications such as chat apps or streaming dashboards.
================================

AWS API Gateway is a fully managed service that enables developers to create, publish, maintain, monitor, and secure APIs at any scale. It acts as a "front door" for applications to access data, business logic, or functionality from various backend services, including: 

AWS Lambda functions: Serverless compute functions.
Applications on Amazon EC2, ECS, or Elastic Beanstalk: Virtual servers, containerized applications, or web applications. 
Any web application or external web service 

2) What are API types supported?
- REST APIs (full-featured), HTTP APIs (lower latency, cheaper), and WebSocket APIs (real-time two-way communication).

3) When to choose HTTP API over REST API?

- Use HTTP APIs for simple, low-latency routing with JWT authorizers and Lambda integrations; use REST APIs for advanced features like API keys, usage plans, or more complex mapping.

4) How does throttling work in API Gateway?
- API Gateway enforces soft limits and per-client throttles (requests/sec and burst capacity) at API and stage levels; integrated with usage plans for throttle per API key.

5) How to secure APIs?

- Use IAM auth, Lambda authorizers (custom), Cognito user pools, JWT/OIDC for HTTP APIs, TLS, WAF, and resource policies to restrict by IP or VPC.


6) How to integrate API Gateway with Lambda?
- Configure integration type to Lambda proxy or non-proxy; proxy passes request as event to Lambda, simpler mapping. 


What are the main advantages of using an API Gateway?

Security: Centralized authentication, authorization, and SSL termination.
Rate Limiting/Throttling: Prevents backend overloading by limiting request rates.
Routing & Proxying: Directs requests to appropriate services.
Load Balancing & Caching: Improves performance.

What are the potential drawbacks or disadvantages?
Single Point of Failure: If the gateway goes down, the entire system can fail.
Increased Latency: An extra network hop is added to every request.
Complexity: Requires management, configuration, and monitoring.
================================================================================

How do you handle authentication in API Gateway?

By validating JWT tokens, integrating with OAuth/OIDC providers, or using custom authorizers (e.g., AWS Lambda authorizers) to verify user permissions for each request.
What is the difference between an API Gateway and a Load Balancer?
A load balancer operates at a lower level (layer 4) focusing on distributing traffic based on IP/port, whereas an API Gateway operates at a higher level (layer 7) understanding HTTP requests, routes, and API logic.

What is API Throttling?

Throttling is the practice of limiting the number of requests a user or service can send to an API within a specific timeframe, preventing DDOS attacks or service overloading.

What are API Gateway Mapping Templates?
These allow you to transform the incoming request body from the client to the format required by the backend service (e.g., converting JSON to XML or modifying JSON structure).

How can you improve API Gateway performance?
Caching: Enabling API caching to store responses from backend services.
Async Processing: Using asynchronous calls for non-blocking operations.
Geographic Optimization: Using regional endpoints or Content Delivery Networks (CDNs).

============================================

Scenario-Based Questions

How would you handle a 5XX error in the API Gateway?
Check cloud logs (like CloudWatch), verify backend service health, check timeout settings, and ensure the API Gateway has proper permissions to invoke the backend.

How can an API Gateway enforce zero-trust security?

By implementing Mutual TLS (mTLS), requiring OAuth2/JWT validation for every request, and using dynamic access control to check user permissions at runtime.

How do you handle API versioning?

Versioning can be handled through URL paths (e.g., /v1/users), query parameters (e.g., ?version=1), or request headers.

==============================================================

How then can you cache an API endpoint's responses?

Using a content delivery network is one way to store reactions from an API endpoint in a cache (CDN). Your API endpoint's static content can be cached by a CDN, which will speed up delivery to users. The use of a reverse proxy server is another method for caching responses. Without repeatedly making requests to the API endpoint, a reverse proxy server can store API responses and come back to users.

======================================================
