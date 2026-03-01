AWS X-Ray — 40+ Interview Questions & Model Answers

1) What is AWS X-Ray?
- Distributed tracing service to profile and visualize requests across distributed applications (services, Lambda, containers).

2) What are segments and subsegments?
- Segment = trace data for a request handled by a service instance. Subsegment = finer-grained operations within a segment (DB calls, downstream calls).

3) How does X-Ray trace requests?
- Instrument SDKs or agents add trace headers and emit segment documents to X-Ray which groups them into traces.

4) How to enable X-Ray for Lambda?
- Enable active tracing in function config and include X-Ray SDK to add custom annotations and subsegments.

5) What is the service map?
- Visual graph showing services and latency/error relationships between them for an application.

6) How to trace across microservices?
- Propagate the X-Amzn-Trace-Id header across services and use SDKs to record segments.

7) What are annotations and metadata?
- Annotations are indexed key-value pairs for filtering traces (e.g., user_id); metadata are non-indexed for detailed info.

8) How to sample traces?
- X-Ray uses a sampling policy to control data volume: fixed rate + reservoir sampling for new hosts.

9) How to analyze latency hotspots?
- Use traces and flame graphs to find slow segments (DB calls, external HTTP) and view timeline per request.

10) How to instrument custom code?
- Use X-Ray SDKs (Java, Node, Python, .NET) to create segments/subsegments and add annotations/metadata.

11) How to visualize errors and faults?
- X-Ray marks traces with error/fault/timeout and the service map surfaces nodes with high error rates.

12) How to integrate X-Ray with ELBs/ALB?
- ALB can inject trace headers for requests so backend services can continue tracing.

13) How to correlate traces with logs?
- Include trace ID in log entries (structured logs) so logs can be correlated with specific traces.

14) How to handle sampling in high-throughput apps?
- Tune sampling rules to capture representative traces; use more aggressive sampling for high-volume endpoints.

15) What is a trace ID format?
- X-Ray trace ID format: "1-<epoch>-<unique>" with 35 hex characters.

16) How to debug missing traces?
- Ensure trace header propagation, X-Ray agent/SDK is enabled, IAM permissions for sending data, and sampling isn’t dropping those requests.

17) How to use X-Ray with EKS/ECS?
- Run X-Ray daemon as sidecar or daemonset to aggregate and forward segments to X-Ray.

18) How to secure X-Ray data?
- Use IAM policies controlling PutTelemetryRecords and access to X-Ray console; encrypt stored data as per AWS defaults.

19) How to detect service-level bottlenecks?
- Use service map latency and traces to identify hotspots and slow downstream services.

20) What is a trace group?
- Logical grouping by service/route to analyze aggregated performance (e.g., all requests to /api/orders).

21) How to set up alerts from X-Ray data?
- Emit metrics from traces (e.g., fault rate) to CloudWatch via CloudWatch metrics or use X-Ray Insights and hook to alarms.

22) How to use X-Ray Insights?
- Automatic anomaly detection that surfaces service issues (spikes in error rates/latency) and provides root-cause trace examples.

23) How to instrument database calls?
- Create subsegments around DB queries, capture query time and annotate statement IDs, but avoid recording sensitive SQL.

24) How to control data retention?
- X-Ray stores trace data for a defined retention; use sampling and retention to manage cost and data volume.

25) How to correlate traces across accounts/services?
- Use trace header propagation; cross-account tracing may require header forwarding and consistent instrumentation.

26) How to use X-Ray with API Gateway?
- Enable X-Ray tracing on API Gateway stage; it will pass trace header to backend integrations.

27) How to troubleshoot missing subsegments?
- Check SDK usage for creating subsegments, ensure asynchronous code correctly manages context, and confirm agent connectivity.

28) How to implement custom sampling rules?
- Define sampling rules with priority, service name, host, HTTP method/path, and fixed-rate/reservoir settings.

29) How to optimize costs for X-Ray?
- Adjust sampling rates, sample only specific paths, and increase sampling only for endpoints needing deep investigation.

30) How to instrument asynchronous processing (SQS/Lambda)?
- Propagate trace ID in message attributes and use SDKs in consumers to create segments tied to original trace.

31) How to attach exceptions or stack traces to traces?
- SDKs capture exceptions and add them to subsegments; ensure sensitive data is redacted before recording.

32) How to use the X-Ray daemon?
- Daemon batches and forwards segment documents from apps to X-Ray service; runs as daemon/sidecar.

33) How to view traces for a particular user request?
- Use filter expressions by annotation or trace ID in the X-Ray console to find and inspect trace timeline.

34) How to integrate X-Ray with CloudWatch/CloudTrail?
- CloudTrail logs API calls to X-Ray; CloudWatch may receive custom metrics based on traces.

35) How to debug trace sampling anomalies?
- Check sampling rules, priority, reservoir exhaustion, and whether agents are reporting correctly.

36) How to use X-Ray in multi-region setups?
- X-Ray is region-specific; collect traces per region and aggregate in tooling if needed.

37) Scenario: traces show a long gap between subsegments—meaning?
- Likely waiting on external IO/blocking call, long GC pause, or missing instrumentation around async tasks.

38) Scenario: high fault rate in X-Ray but no CloudWatch alarms—what to do?
- Correlate X-Ray error traces, create CloudWatch metrics from X-Rayinsights or instrument error counters and set alarms.

39) How to use X-Ray with service meshes?
- Inject trace headers through sidecars and ensure mesh passes headers to backend services; combine mesh telemetry with X-Ray traces.

40) How to instrument third-party libraries?
- Wrap calls in subsegments manually or use auto-instrumentation hooks provided by the SDKs.

41) What are limitations of X-Ray?
- Sampling reduces visibility for all requests, custom SDK instrumentation needed for deep insights, and retention/sampling tradeoffs for cost.

42) How to trace across different protocols (gRPC, HTTP, MQ)?
- Propagate trace header via metadata/attributes for gRPC and MQ messages, and instrument handlers to continue trace.

43) How to extract useful metrics from traces?
- Create metrics for p95/p99 latency, error/fault rate, and request counts by extracting annotations and emitting to CloudWatch.

44) Best practices summary:
- Propagate trace headers, instrument key services & DB calls, add annotations for filtering, control sampling rules, correlate logs+traces, and use X-Ray Insights for anomalies.

