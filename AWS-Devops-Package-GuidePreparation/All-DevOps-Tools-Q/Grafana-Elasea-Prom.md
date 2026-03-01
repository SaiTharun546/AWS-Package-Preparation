Here’s a simple explanation of Prometheus.

### What is Prometheus?

Think of Prometheus as a detective that keeps a detailed logbook of everything happening with your software and systems. Instead of words, it writes down numbers (called **metrics**) over time. For example, it tracks your server's CPU usage, an application's error rate, or website response times.

### What Can You Do with It? 

1.  **Collect Metrics**: You can gather all sorts of performance data from your servers, containers, and applications.
    *   *Example*: How much memory is my database using? How many users are currently logged in?
2.  **Query with PromQL**: You can "ask questions" about the data you've collected using a powerful query language called PromQL.
    *   *Example*: "Show me the average CPU usage over the last hour."
3.  **Alerting**: Prometheus can warn you when something is wrong. It works with a tool called **Alertmanager** to send you notifications via Slack, email, or other services if a metric crosses a threshold you define.
    *   *Example*: "Alert me if my website's error rate is over 5% for more than 10 minutes."

### How Do You Use It? (Simple Integration)

1.  **Expose Metrics**: First, your applications or servers need to make their metrics available.
    *   **Instrumentation**: You add a Prometheus "client library" to your app's code, which creates a special webpage (an "endpoint") with all the metrics, like `/metrics`.
    *   **Exporters**: For things you can't modify (like a server's operating system or a database), you run a helper program called an **exporter**. For example, `node_exporter` exposes server-level metrics like CPU and disk space.
2.  **Scraping**: Prometheus is configured to automatically visit (or "scrape") these `/metrics` endpoints at regular intervals (e.g., every 30 seconds) to collect the latest numbers. This is known as a **pull model** because Prometheus pulls data from the targets.
3.  **Dashboards**: While Prometheus stores the data, it doesn't create fancy graphs itself. For that, you connect it to **Grafana**, a popular tool for building beautiful, interactive dashboards from Prometheus data.
4.  **Long-Term Storage**: For keeping data for a long time or for high-reliability setups, Prometheus can be connected to other systems like **Thanos** or **Cortex**.

================

Here’s a simple explanation of Grafana.

### What is Grafana?

Think of Grafana as a universal remote for all your data. It doesn’t store any data itself, but it can connect to many different systems where your data lives (like Prometheus, Elasticsearch, or databases), pull the data, and display it all in one place using beautiful graphs, charts, and dashboards.

### What Can You Do with It?

1.  **Create Dashboards**: Build visual dashboards that show the health and performance of your systems. You can combine data from different sources on a single dashboard.
2.  **Alerting**: Get notified when something goes wrong. Grafana can send alerts to services like Slack, PagerDuty, or email if a metric crosses a certain threshold.
3.  **Share Insights**: Easily share dashboards with your team as a live link or a snapshot in time. You can also save dashboards as code (JSON files) and store them in Git.

### How to Create a Dashboard (Simple Steps)

Creating a dashboard is like making a custom report with charts.

1.  **Step 1: Connect Your Data**: First, tell Grafana where your data is.
    *   Go to **Configuration > Data Sources** and click **"Add data source."**
    *   Choose your data source type (e.g., Prometheus) and enter its address (like `http://prometheus:9090`).
2.  **Step 2: Create a New Dashboard**:
    *   Click the **+** icon on the left menu and select **"Dashboard."**
3.  **Step 3: Add a Panel**: A panel is a single chart or graph on your dashboard.
    *   Click **"Add new panel."**
4.  **Step 4: Write a Query**:
    *   In the panel editor, select your data source at the top.
    *   Write a query to fetch the data you want to see. For Prometheus, this would be a PromQL query like `rate(http_requests_total[5m])`.
5.  **Step 5: Choose a Visualization**:
    *   On the right side, pick how you want to display the data (e.g., a "Time series" graph, a "Stat" panel for a single number, or a "Gauge").
6.  **Step 6: Save**:
    *   Click **"Apply"** to add the panel to your dashboard, then click the **Save** icon at the top to save your dashboard.

### How to Send Alerts (Simple Steps)

1.  **Step 1: Set Up a Notification Channel**: First, tell Grafana *where* to send alerts.
    *   Go to **Alerting > Notification channels** and click **"Add channel."**
    *   Configure the channel (e.g., provide your Slack webhook URL) and save it.
2.  **Step 2: Create an Alert Rule on a Panel**:
    *   Go to the dashboard panel you want to alert on and click **"Edit."**
    *   Navigate to the **"Alert"** tab.
    *   Click **"Create alert rule."**
3.  **Step 3: Define the Condition**:
    *   Set the rule. For example, you can configure it to fire when the **average** of your query is **above 90** for **5 minutes**.
4.  **Step 4: Link the Notification**:
    *   Under "Notifications," tell the alert to use the channel you created in Step 1.
    *   Save the panel and dashboard. Grafana will now watch your data and notify you if the condition is met.

### Top Interview Questions (Simple Answers)

*   **Q: What can Grafana connect to?**
    *   **A**: It supports many data sources like Prometheus, Elasticsearch, Loki (for logs), and cloud services like AWS CloudWatch, plus many more through plugins.
*   **Q: How do you manage many dashboards?**
    *   **A**: You save dashboards as code (JSON files) and store them in Git. This lets you track changes and automatically deploy them with CI/CD pipelines.
*   **Q: How do Grafana alerts work?**
    *   **A**: Grafana checks your data against rules you set. If a rule is broken, it sends a message to a notification channel (like Slack or email).
*   **Q: How can you see logs and metrics together?**
    *   **A**: By using the same labels in both your metrics (Prometheus) and logs (Loki). You can then build a dashboard that queries both and shows related information side-by-side.
*   **Q: How do you manage users in Grafana?**
    *   **A**: You can use its built-in user system or connect it to external systems like LDAP or Google OAuth for single sign-on (SSO).

    =========================================
    Here’s a simple explanation of Elasticsearch.

**One-liner:** "Elasticsearch indexes logs/documents for fast search and analytics; think of it as the searchable log store.

### What is Elasticsearch?  

Think of Elasticsearch as a super-fast, powerful search engine for all your system's data, not just websites. It takes unstructured data (like logs, metrics, or any JSON document), organizes it, and lets you search, sort, and analyze it in near real-time. It's like having a Google search bar for all your application and server logs.

### What Can You Do with It?

1.  **Log Analysis**: It's most famously used to store and search through huge volumes of logs. You can quickly find out why an application crashed or spot error trends.
2.  **Full-Text Search**: It can power the search bar in your application, providing fast and relevant results (like finding a product on an e-commerce site).
3.  **Analytics & Dashboards**: You can perform complex analysis on your data (e.g., "how many errors of type X happened in the last hour?") and visualize it using its companion tool, **Kibana**.
4.  **Application Performance Monitoring (APM)**: With the Elastic APM tool, you can trace requests through your services to find performance bottlenecks.

### How Do You Use It? (Simple Integration)

1.  **Ship Data to It**: You need a way to send your data (especially logs) to Elasticsearch. This is usually done with lightweight tools called **Beats** (like `Filebeat`, which watches log files) or other log shippers like **Logstash** or **Fluentd**.
2.  **Structure Your Logs**: For best results, write your application logs in a structured format like **JSON**. This makes them much easier to search and filter. (e.g., `{"level": "error", "message": "database connection failed"}`).
3.  **Query and Visualize**: Once the data is in Elasticsearch, you use **Kibana** (Elasticsearch's version of Grafana) to explore the data, create visualizations, and build dashboards.
4.  **Backups**: You can take "snapshots" of your data and store them in a safe place like Amazon S3 for disaster recovery.

### Top Interview Questions (Simple Answers)

*   **Q: How do logs get into Elasticsearch?**
    *   **A**: Lightweight shippers like **Filebeat** or **Logstash** read logs from files and forward them to Elasticsearch.
*   **Q: What is an index and a shard?**
    *   **A**: An **index** is like a database (a collection of related documents). A **shard** is a piece of an index. Elasticsearch splits indexes into shards to distribute data and workload across multiple servers.
*   **Q: How do you manage data retention?**
    *   **A**: Using **Index Lifecycle Management (ILM)**. It automatically manages your data by moving older, less-needed data to cheaper storage ("warm" or "cold" tiers) and eventually deleting it.
*   **Q: How do you secure Elasticsearch?**
    *   **A**: By enabling security features like encryption (TLS), requiring username/password authentication, and setting up role-based access control (RBAC) to restrict what users can see and do.
*   **Q: How do you recover from a failure?**
    *   **A**: You restore the data from a previously taken **snapshot**. If you don't have snapshots, you might have to re-send the logs from their original source if they are still available.

    =================
    Here is a curated list of interview questions and answers for Trivy, Prometheus, Grafana, and Elasticsearch, designed for quick study.

### Trivy Interview Questions

**1. Q: What is Trivy and what is its primary purpose?**
**A:** Trivy is an open-source, simple, and comprehensive vulnerability scanner. Its primary purpose is to scan container images, filesystems, and Git repositories for security vulnerabilities (CVEs) and misconfigurations.                 

**2. Q: How would you integrate Trivy into a CI/CD pipeline?**
**A:** In a CI/CD pipeline (like GitHub Actions or Jenkins), you add a step after the container image is built and pushed to a registry. This step runs the command `trivy image your-repo/your-app:tag`. To enforce security, you can use the `--exit-code 1` flag to fail the build if vulnerabilities of a certain severity (e.g., `CRITICAL`, `HIGH`) are found.

**3. Q: How do you manage and ignore specific vulnerabilities in Trivy?**
**A:** You can create a file named `.trivyignore` in your repository. Inside this file, you list the vulnerability IDs (e.g., `CVE-2021-12345`) that you have reviewed and accepted as a risk. Trivy will then skip these vulnerabilities during the scan.

**4. Q: What is the difference between `trivy image` and the Trivy Operator for Kubernetes?**
**A:** `trivy image` is a command-line tool used for on-demand scanning, typically in a CI/CD pipeline to *prevent* vulnerable images from being deployed. The **Trivy Operator** is a Kubernetes-native tool that continuously monitors images *already running* inside a cluster, providing ongoing security visibility without manual intervention.
 
---

### Prometheus Interview Questions

**1. Q: What is Prometheus and what is its core function?**
**A:** Prometheus is an open-source monitoring and alerting system that collects and stores time-series data. Its core function is to scrape numerical metrics from services and infrastructure, store them, and allow you to query and alert on that data.

**2. Q: Explain Prometheus's pull model and how it differs from a push model.**
**A:** Prometheus primarily uses a **pull model**, where it periodically scrapes (pulls) metrics from configured endpoints on the services it monitors. This is different from a **push model**, where services actively push their metrics to a central collector. The pull model simplifies configuration and gives Prometheus control over the scrape interval.

**3. Q: What is a Prometheus exporter? Can you give an example?**
**A:** An exporter is a helper application that generates metrics for third-party systems that don't natively expose them in the Prometheus format. For example, `node_exporter` is used to expose hardware and OS metrics from a server, and `mysqld_exporter` exposes metrics from a MySQL database.

**4. Q: What is PromQL and what is it used for?**
**A:** PromQL is the powerful query language used by Prometheus. It's used to select and aggregate time-series data in real-time. A simple example is `rate(http_requests_total{job="api"}[5m])`, which calculates the average per-second rate of HTTP requests over the last 5 minutes for the job named "api".

**5. Q: How does Prometheus handle alerting?**
**A:** Prometheus evaluates alerting rules defined in PromQL at regular intervals. If an alert condition is met, it fires the alert and forwards it to the **Alertmanager**. Alertmanager then deduplicates, groups, and routes the alerts to the correct notification channel, like Slack, PagerDuty, or email.

---

### Grafana Interview Questions

**1. Q: What is Grafana and what is its relationship with Prometheus?**
**A:** Grafana is a visualization and analytics platform. It does not store data itself but connects to various data sources to query and visualize their data. Its relationship with Prometheus is that Grafana is the most popular tool for querying Prometheus and building interactive dashboards to display Prometheus metrics.

**2. Q: How do you manage Grafana dashboards at scale or as code?**
**A:** You use **dashboard provisioning**. Grafana dashboards can be defined as JSON files. These JSON models can be stored in a Git repository and automatically deployed to Grafana via a CI/CD pipeline, allowing for version control and collaboration.

**3. Q: How does alerting work in Grafana?**
**A:** In Grafana, you can create alert rules directly on dashboard panels. Grafana evaluates the query for that panel against a defined condition (e.g., if the value is above a threshold for 5 minutes). If the condition is met, it sends a notification to a configured **notification channel** (like email, Slack, etc.).

**4. Q: How can you correlate logs and metrics in Grafana?**
**A:** By using consistent **labels** across your metrics (from Prometheus) and your logs (from a source like Loki or Elasticsearch). You can then create a dashboard that includes panels for both metrics and logs. By using the same variables (e.g., `pod_name`) to filter both panels, you can see the logs for the exact same service you are viewing metrics for.

---

### Elasticsearch Interview Questions

**1. Q: What is Elasticsearch and what are its primary use cases?**
**A:** Elasticsearch is a distributed search and analytics engine. Its primary use cases are log aggregation and analysis, full-text search (powering search bars in applications), and business analytics. Think of it as a searchable store for logs and documents.

**2. Q: Explain what an index, a document, and a shard are in Elasticsearch.**
**A:**
*   A **document** is the basic unit of information, stored in JSON format.
*   An **index** is a collection of documents with a similar structure (like a table in a database).
*   A **shard** is a single partition of an index. Elasticsearch splits indices into shards to distribute them across multiple nodes for scalability and resilience.

**3. Q: How do you get logs into Elasticsearch?**
**A:** Logs are typically sent to Elasticsearch using log shippers. The most common tools are **Beats** (like `Filebeat` to read from files) and **Logstash** (for more complex parsing and enrichment). These tools read logs from a source and forward them to Elasticsearch's Bulk API.

**4. Q: What is ILM (Index Lifecycle Management) used for?**
**A:** ILM is used to automate the management of an index over its lifetime. It's primarily used for data retention. For example, you can create a policy to move data from expensive "hot" nodes to cheaper "warm" or "cold" nodes after 30 days, and then delete it entirely after 90 days.

**5. Q: What is Kibana?**
**A:** Kibana is the visualization layer for the Elastic Stack (often called the ELK stack). It's a web interface that allows you to search, view, and interact with the data stored in Elasticsearch, as well as create dashboards and visualizations. It is to Elasticsearch what Grafana is to Prometheus.

========

Interview Q&A: Prometheus, Grafana & Elasticsearch — 100+ questions with concise model answers
Notes: tailor these answers to your experience (MedRevise, MediaToolkit). Memorize the short soundbites and expand with examples during interviews.

SECTION A — BASICS (1–15)
1) What is Prometheus?
- Prometheus is an open-source monitoring system and time-series database that scrapes metrics from instrumented targets, stores samples, evaluates rules, and sends alerts via Alertmanager.

2) What is Grafana?
- Grafana is a dashboarding and visualization platform that queries many backends (Prometheus, Elasticsearch, Loki, CloudWatch) and provides dashboards, templating and alerting.

3) What is Elasticsearch?
- Elasticsearch is a distributed, JSON document store and search/analytics engine commonly used for log indexing, full-text search, and aggregated analytics.

4) When would you use Prometheus vs Elasticsearch?
- Use Prometheus for numeric time-series metrics and alerting (CPU, latency, rates). Use Elasticsearch for logs, text search, and complex aggregations on documents.

5) What are exporters in Prometheus?
- Exporters are binaries or endpoints that convert application/system metrics into Prometheus’ exposition format (e.g., node_exporter, postgres_exporter).

6) What is PromQL?
- PromQL is Prometheus' powerful query language for selecting and aggregating time-series data (e.g., rate(http_requests_total[5m])).

7) What is an index in Elasticsearch?
- An index is a collection of documents with similar structure; it's the primary unit for storage, search, and mapping.

8) What is a shard and replica in ES?
- A shard is a horizontal partition of an index; replicas are copies of shards for redundancy and read scalability.

9) How does Grafana connect to Prometheus/Elasticsearch?
- Grafana uses data source plugins: configure the Prometheus HTTP API or Elasticsearch endpoint and then create dashboards querying those sources.

10) What is Alertmanager?
- Alertmanager receives alerts from Prometheus, groups/silences them, and forwards notifications to receivers (Slack, PagerDuty, email).

11) What are common Grafana visualization types?
- Time series, gauge, bar chart, table, heatmap, singlestat, and worldmap panels.

12) What is a mapping in Elasticsearch?
- A mapping defines field types and analyzers for documents in an index (string, keyword, date, geo_point, etc.).

13) What is the typical use case for Grafana + Prometheus + Elasticsearch together?
- Prometheus for metrics, Elasticsearch for logs, Grafana for unified dashboards correlating metrics and logs.

14) What is Loki and how does it relate?
- Loki is a log aggregation system designed to pair with Prometheus/Grafana; it indexes labels (low-cost) and integrates with Grafana like Elasticsearch.

15) What is the pull model in Prometheus?
- Prometheus scrapes metrics from endpoints at intervals (pull) rather than having endpoints push metrics to it, which simplifies discovery and reliability.

SECTION B — ARCHITECTURE & COMPONENTS (16–35)
16) Describe a basic Prometheus architecture.
- Components: Prometheus server scrapes targets, stores TSDB locally, evaluates rules, and sends alerts to Alertmanager. Exporters expose metrics, and remote_write can stream to long-term stores (Thanos/Cortex).

17) How do you achieve long-term metrics storage with Prometheus?
- Use remote_write to Thanos, Cortex, or VictoriaMetrics which provide durable, long-retention stores and a global view across clusters.

18) Describe Grafana architecture.
- Grafana server provides UI, reads from data sources, stores dashboards/config in a DB, handles auth and alerting; plugins extend data sources and panels.

19) Describe Elasticsearch ingestion pipeline.
- Beats or Fluentd/Filebeat ship logs → optional Logstash for parsing/enrichment → ingest pipelines and processors in Elasticsearch → data indexed into indices.

20) What is ILM in Elasticsearch?
- Index Lifecycle Management automates index rollover, deletion, and tiering (hot/warm/cold) to manage disk and retention policies.

21) How can you scale Prometheus for many targets?
- Use multiple Prometheus instances (per-team or per-cluster), federation for hierarchy, or Thanos/Cortex for multi-instance aggregation and query federation.

22) What is Thanos?
- Thanos is a set of components that extend Prometheus with durable object storage for history, global query across Prometheus instances, and HA.

23) What roles exist in an Elasticsearch cluster?
- Master (cluster state), data (store/shard), ingest (preprocessing), coordinator/ingest nodes, and optional ML or transform node roles.

24) How does Grafana handle alerting across multiple datasources?
- Grafana Unified Alerting evaluates rules against different data sources and routes notifications through configured notification channels.

25) What is service discovery in Prometheus?
- Mechanism to automatically find scrape targets (Kubernetes, Consul, EC2 tags, DNS, file_sd) without static config.

26) How are metrics retained in Prometheus?
- Local TSDB stores data with configurable retention (--storage.tsdb.retention.time); beyond that use remote storage.

27) What is a recording rule?
- Prometheus recording rules precompute frequently used or expensive queries and store the results as new series for faster access.

28) Explain the difference between metrics and logs.
- Metrics are numeric time-series suitable for aggregation and alerting. Logs are unstructured/semi-structured text events for debugging and root-cause analysis.

29) What is a Kibana equivalent in the Elastic ecosystem for Grafana?
- Kibana is Elasticsearch’s native visualization and exploration UI; Grafana is often preferred for metrics and cross-datasource dashboards.

30) How to deploy Prometheus & Grafana securely in Kubernetes?
- Use TLS for endpoints, RBAC for access, network policies, secure service accounts/IRSA, and limit scraping to authorized endpoints.

31) What is the role of node_exporter and cAdvisor?
- node_exporter exposes host-level OS metrics; cAdvisor exposes container-level metrics like CPU/memory per container.

32) How can you use Elasticsearch for metrics if needed?
- Metricbeat can send metrics to ES; ES supports time-based indices but Prometheus is optimized for high-cardinality numeric metrics.

33) What is a query node in ES?
- A coordinating node that accepts queries, distributes to relevant shards, and aggregates results, useful to separate query load.

34) How does Grafana handle authentication?
- Grafana supports LDAP, OAuth (Google, GitHub), SSO, and built-in users; it can integrate with enterprise auth providers.

35) How do you connect Grafana to Elasticsearch for logs?
- Add Elasticsearch as a data source, choose the index pattern, timestamp field, and data source settings; then use Explore or dashboard panels with ES queries.

SECTION C — QUERIES & DASHBOARDS (36–55)
36) Give an example PromQL query to get 95th percentile latency.
- sum(rate(request_duration_seconds_bucket[5m])) by (le) used with histogram_quantile(0.95, sum(rate(...)) by (le, job)) to compute p95.

37) How to query total requests per second in PromQL?
- sum(rate(http_requests_total[1m])) without label or grouped by service.

38) What Grafana feature helps reuse dashboards across services?
- Dashboard variables and templating allow a single dashboard to be reused for multiple services/environments.

39) How to correlate an alert from Prometheus with logs in Elasticsearch?
- Add service/trace IDs as labels in metrics and logs; use Grafana's Explore to jump from a metric panel to logs filtered by those labels.

40) Give an Elasticsearch aggregation to compute avg response time per service.
- Use a terms aggregation on "service.keyword" and a nested avg aggregation on "response_time_ms".

41) How do you display logs alongside metrics in Grafana?
- Configure both Prometheus and Elasticsearch (or Loki) datasources and create panels for metrics and a logs panel using ES queries in the same dashboard.

42) What is a Grafana annotation?
- Annotations mark events on graphs (deployments, incidents) to help correlate metric changes with events.

43) How to create alert thresholds in Grafana for Prometheus metrics?
- Create an alert rule in Grafana using a PromQL query, set evaluation intervals and thresholds, and map notification channels.

44) How can you visualize Elasticsearch queries in Grafana?
- Use the Elasticsearch datasource and build queries with Lucene/ES DSL or use Grafana’s query builder to form aggregations and metrics.

45) How to tune PromQL performance in dashboards?
- Use recording rules to precompute heavy queries, reduce query range or step, and avoid high-cardinality label filters in dashboard queries.

46) How to paginate log results from ES queries?
- Use ES "from" and "size" parameters or a scroll API for large result sets; in Grafana use time/limit controls for Explore.

47) How to use dashboard provisioning?
- Store dashboards as JSON files and use Grafana provisioning to load them on startup for reproducible dashboards-as-code.

48) How to display percentiles in Grafana from Elasticsearch?
- Use scripted aggregations or ingest summary metrics; ES supports percentiles aggregation but be mindful of accuracy and resource use.

49) How to implement a cost dashboard for metrics/logs?
- Aggregate resource usage metrics (cpu_hours, storage_gb) from Prometheus or Metricbeat and combine with pricing data in Grafana.

50) How do you show alert history in Grafana?
- Use Grafana’s Alerting UI or query Alertmanager's API and create panels showing fired alerts and durations.

SECTION D — ALERTING & INCIDENTS (56–70)
51) How do alerts flow from Prometheus to users?
- Prometheus evaluates alerting rules and sends alerts to Alertmanager, which de-duplicates/groups them and forwards to receivers (Slack, PagerDuty) with routing.

52) How to avoid alert fatigue?
- Group similar alerts, use routing/labels in Alertmanager, apply silence windows, and set meaningful thresholds (use rate() and sustained-window checks).

53) What is Alertmanager routing?
- Routes evaluate alert labels and send alerts to specific receivers or child routes (teams, escalations) with different notification configs.

54) How to implement on-call escalation?
- Use Alertmanager + PagerDuty integration to escalate alerts per defined schedules and escalation chains.

55) How to test alerts safely?
- Create synthetic alerts with test metrics or use Prometheus’ "ALERTS" metric to generate a test alert and ensure routing works.

56) How to set multi-condition alert (e.g., high errors + high latency)?
- Create a PromQL expression that combines conditions (e.g., rate(errors[5m]) > X and histogram_quantile(0.95, rate(latency_bucket[5m])) > Y).

57) How do you automatically investigate an alert?
- Use runbooks linked in alert annotations, include logs link (Elasticsearch) and recent traces, and auto-run diagnostics scripts if appropriate.

58) How to suppress noisy alerts during deploys?
- Use Alertmanager silences for deployment windows or set a "maintenance mode" flag that suppresses certain alerts.

59) What is deduplication in Alertmanager?
- Alertmanager collapses identical alerts (same labels) into a single notification to avoid spam.

60) How to handle flapping alerts?
- Use longer evaluation windows, avoid instantaneous thresholds, and use 'for' in Prometheus alert rules to require a condition to be true for X seconds.

61) How to notify teams per service?
- Use labels like team/service in alert labels and configure Alertmanager routes to send to team-specific receivers.

62) How to include runbook links in alerts?
- Add annotations (runbook_url) in Prometheus alert rules; Alertmanager includes them in notifications.

63) How to archive alerts and incidents?
- Push alert events to a central incident database or ticketing integration (PagerDuty/Jira) for audit and postmortems.

64) How to correlate an Elasticsearch log spike with an alert?
- Use Grafana to filter logs by labels present in alert, or include trace IDs in both metrics and logs to jump directly to context.

SECTION E — SCALING, HA & OPERATIONS (71–90)
65) How to make Prometheus highly available?
- Run multiple Prometheus replicas scraping the same targets and use Thanos or Cortex for deduplication and global query.

66) How to scale Elasticsearch for ingestion-heavy workloads?
- Add data nodes with appropriate CPU/RAM/disk, increase shard count carefully, tune refresh interval and bulk indexing settings.

67) How to avoid Prometheus high-cardinality issues?
- Limit label cardinality, relabel at scrape, drop noisy labels, and use aggregations/recording rules for slices.

68) How to size Elasticsearch JVM heap?
- Heap should be <=50% of RAM and not exceed ~30–31 GB for compressed pointers; monitor GC and adjust nodes accordingly.

69) How to backup Elasticsearch?
- Use snapshot and restore to S3-compatible storage via the snapshot API and automate snapshots with lifecycle policies.

70) How to do disaster recovery for Prometheus?
- Use remote_write to durable storage, keep TSDB backups (snapshots), and provision new Prometheus instances that replay remote data.

71) How to scale Grafana for many users?
- Run Grafana in HA mode with multiple replicas, use a shared DB for dashboard storage, and enable a load balancer with sticky sessions or stateless auth.

72) How to upgrade Elasticsearch safely?
- Use rolling upgrades across nodes, ensure index compatibility, and take snapshots before major version changes.

73) How to shard Elasticsearch appropriately?
- Choose shards based on expected index size (target 10–50 GB per shard historically), avoid too many small shards, and use index templates.

74) How to monitor Prometheus itself?
- Scrape Prometheus metrics (scrape_duration_seconds, rule_evaluation_duration_seconds), alert on high memory, WAL growth, or dropped samples.

75) What is vertical vs horizontal scaling for these systems?
- Vertical: increase resources on a node; Horizontal: add more nodes/replicas. Prometheus often needs horizontal approaches (federation/Thanos) for scale.

76) How to tune index refresh interval in ES for heavy ingest?
- Increase refresh_interval (e.g., 30s, -1 during bulk ingest) to optimize throughput and reduce I/O, then roll back for near-real-time search.

77) How to handle retention for logs & metrics?
- Use ILM for ES; for Prometheus use remote storage and retention policies, and purge older indices/snapshots.

78) How to reduce ES storage costs?
- Use warm/cold nodes, shrink/merge indices, compress fields, set appropriate mapping types and retention.

79) How to secure cross-cluster search or cross-region replication?
- Use encrypted transport, authentication, and snapshot/restore for cross-region disaster recovery.

80) How to tune query performance in ES?
- Use appropriate mapping, pre-aggregations, filters instead of full-text queries for structured fields, and optimize shard layout.

SECTION F — SECURITY & ACCESS (91–105)
81) How do you secure Prometheus endpoints?
- Use network controls, TLS if exposed, basic auth or proxy auth, and restrict targets to internal networks or VPNs.

82) How to secure Elasticsearch and restrict access?
- Enable TLS, enable native auth or proxy, configure role-based access control, and restrict API access via firewall or IAM proxy.

83) How to store secrets for Grafana and Prometheus in Kubernetes?
- Use Kubernetes Secrets backed by KMS, or external secret managers (AWS Secrets Manager) and IRSA for pods to fetch secrets.

84) How to restrict who can edit dashboards?
- Use Grafana roles and LDAP/SSO integration; use provisioning for controlled dashboard deployment and limit editors.

85) How to avoid exposing logs with sensitive PII?
- Mask or redact sensitive fields in ingestion pipeline (Logstash/ingest processors) and implement access controls on ES indices.

86) How to handle compliance/audit for monitoring data?
- Maintain audit logs for access, use retention policies, and encrypt data at rest and in transit; restrict access with RBAC.

87) What permissions are required for APM/Beats writing to ES?
- Allow index creation/write for beats indices; use least privilege service accounts and rotate credentials.

88) How to authenticate Prometheus to scrape a target with auth?
- Configure basic_auth or bearer_token in scrape config or use TLS client certs depending on target support.

89) How to secure Alertmanager webhooks and receivers?
- Use HTTPS endpoints with auth tokens, signing, and validate sources; keep secrets in secure stores.

90) How to handle multi-tenant Grafana safely?
- Use organizations in Grafana, limit datasource permissions, and use separate teams/namespaces for dashboards & datasources.

SECTION G — TROUBLESHOOTING & REAL-TIME SCENARIOS (106–130)
91) Scenario: Sudden spike in 5xx errors after deployment. What steps?
- Check deployment annotations and timing (use Grafana annotations), inspect Prometheus metrics for error rates and latency, query ES logs for stack traces and correlated request IDs, and roll back if necessary.

92) Scenario: Prometheus scraping shows "Dropped targets" — why?
- Service discovery changed, network issues, scrape timeout, TLS/auth failure or the exporter crashed. Check Prometheus /targets page and exporter logs.

93) Scenario: High memory usage in ES nodes. What to do?
- Check JVM GC logs, increase heap if necessary, add nodes, reduce shard count, or freeze indices via ILM to move to cold tier.

94) Scenario: Grafana panels are slow loading.
- Check datasource query performance, optimize PromQL or ES queries, add recording rules, or increase data source timeouts.

95) Scenario: Alertmanager notifications not received.
- Check Alertmanager logs, verify route/receiver config, test webhook endpoints, and ensure network connectivity and credentials are valid.

96) Scenario: Cardinatlity explosion in Prometheus after new labels added.
- Identify the new label, relabel/drop labels at scrape, and undo code changes that caused high cardinality.

97) Scenario: Elasticsearch cluster turned red after node failure.
- Check master election, unassigned shards, disk space, and restore from snapshots if corruption occurred; reallocate shards if safe.

98) Scenario: Missing logs for a service in ES.
- Verify Beats/Fluentd pipeline, check file paths and permissions, confirm service is producing logs, and inspect ingest pipeline errors.

99) Scenario: Prometheus runs out of disk.
- Increase disk, shorten retention, or enable remote_write to durable store; restart Prometheus after cleanup.

100) Scenario: You need to find user requests that correlate with an error spike.
- Use request IDs in metrics/logs, query Prometheus for affected metrics, then search ES logs filtered by request IDs or timestamps.

101) Scenario: Memory-leak detection in MediaToolkit (you saw rising RSS over time). How to monitor?
- Instrument long-running processes with memory metrics, alert on sustained increase in memory RSS per instance, create dashboards of heap size vs restarts, and correlate with GC or request patterns in logs.

102) Scenario: After migrating MedRevise to ECS/EKS, some metrics changed shape. Why?
- Differences in instrumentation, scrape intervals, or container restart patterns can change metric behavior; validate instrumentation and scraping config.

103) Scenario: CI pipeline fails due to ES auth.
- Ensure CI service account creds are rotated and available, test from CI agent with curl, and ensure network (VPC/subnet) allows connection.

104) Scenario: Large ES query causes cluster slowdown.
- Kill or throttle heavy queries, optimize indices/mappings, and limit user query timeouts; consider a read-only replica for heavy dashboards.

105) Scenario: Grafana alerts trigger duplicate notifications.
- Check for multiple alert sources, duplicated rules, or Alertmanager route overlap; use grouping and deduplication in Alertmanager.

SECTION H — INTEGRATIONS & CI/CD (131–150)
106) How to integrate monitoring into CI/CD pipeline for MedRevise?
- Add Prometheus metric smoke tests post-deploy, run health checks (ALB/HC), run synthetic transactions and check metrics and logs in ES via API before promoting.

107) How to automatically create dashboards for new services?
- Use Grafana provisioning and templated dashboards populated with service variables; CI can deploy dashboards JSON on service creation.

108) How to integrate Trivy/CI results with monitoring?
- Expose vulnerability scan metrics (vuln_count) to Prometheus and create dashboards/alerts for new critical findings.

109) How to use ES logs as part of deployment verification?
- After deploy, run queries for errors in the service index for the deployment time window; fail pipeline on error thresholds.

110) How to instrument an app to support both Prometheus metrics and structured logs for ES?
- Use client libraries to expose /metrics and use structured JSON logging (with trace/request IDs) for log shipping to ES.

111) How to implement canary analysis with Prometheus?
- Deploy canary instances, compare metric series between baseline and canary using PromQL, and automate promotion/rollback based on statistical checks.

112) Explain using Grafana with Alertmanager in a pipeline.
- CI can create annotations and dashboard links in Alertmanager notifications; Grafana queries Prometheus while Alertmanager handles routing.

113) How to show deployment information in dashboards?
- Use annotations for deploy timestamps or expose build_info metric; dashboard panels can show current version and last deploy status.

114) How to annotate Grafana panels from CI?
- Use Grafana API to post annotations noting deploy start/stop and build IDs for later correlation.

115) How to monitor EKS/ECS performance with Prometheus?
- Use kube-state-metrics, kubelet cAdvisor metrics, node_exporter, and cloud exporter for AWS metrics; create cluster and pod-level dashboards.

SECTION I — ADVANCED TOPICS & BEST PRACTICES (151–170)
116) Best practices for metric naming?
- Use clear, consistent snake_case names, include units, avoid punctuation, and follow semantic conventions (e.g., http_requests_total).

117) How to manage metric cardinality?
- Limit label values, avoid using high-cardinality values as labels (user IDs, UIDs), and use histograms for distributions.

118) When to use histograms vs summaries?
- Use histograms when you need aggregation across instances and quantiles (histogram_quantile); summaries are local and not aggregatable across instances.

119) How to handle multi-cluster monitoring?
- Use Prometheus per cluster with Thanos or Cortex for global querying and a unified Grafana to query aggregated sources.

120) How to design dashboards for on-call?
- Keep a concise "service health" dashboard showing errors, latency, saturation and recent deploys; have drill-down dashboards for deeper troubleshooting.

121) How to label metrics for multi-tenant apps?
- Use tenant label carefully but avoid user-level labels; prefer tenant_id for high-level multi-tenant metrics but consider cardinality.

122) How to archive old logs from ES?
- Use ILM to move indices to cold storage or snapshot and delete to free hot storage.

123) How to test alerting rules before production?
- Use staging Prometheus, synthetic data generators, or record rule replay to simulate conditions.

124) How to version dashboards and alert rules?
- Store them in Git as code (Grafana provisioning and Prometheus rule files) and gate changes via PRs.

125) Performance tips for ES ingest pipelines?
- Use processors efficiently, use bulk API, tune refresh interval and use appropriate node roles to separate ingestion and query load.

SECTION J — SAMPLE QUESTIONS SPECIFIC TO YOUR PROJECTS (MEDVISE & MEDIATOOLKIT) (171–190)
126) How did you monitor MedRevise after containerizing and moving to ECS/Fargate?
- I set up CloudWatch metrics for Fargate, exported to Prometheus (or used CloudWatch exporter), created Grafana dashboards for request rates, latencies, task counts, and used ES for application logs; set CloudWatch/Grafana alerts for failures.

127) How did you detect and mitigate the memory-leak issues in MediaToolkit?
- We instrumented processes to expose memory metrics, created Grafana alerts for sustained RSS growth and OOMs, correlated with heap dumps from logs indexed into ES, and automated restarts with remediation scripts while investigating root cause.

128) How did you correlate ad-call telemetry (MediaToolkit) between metrics and logs?
- We included request/ad IDs in metrics as labels and in structured logs, allowing Grafana to link metrics panels with ES log queries by ID and timestamp for root-cause.

129) What dashboards did you create for ad performance (eCPM, CTR)?
- Dashboards aggregated vendor metrics (impressions, fill rate, CPC), time-series charts for eCPM/CTR, and anomaly detection alerts when fill rate or CTR deviated beyond thresholds.

130) How did Trivy scan results feed into monitoring or CI gating?
- Trivy generated CI artifacts and metrics; we failed builds on critical findings and emitted vulnerability counts as metrics to Prometheus so dashboards and alerts could be created.

131) How did you backup Jenkins, and how does monitoring tie in?
- Jenkins master data was snapshotted (EBS/PVC); we monitored backup success metrics and ES logs for snapshot errors; Grafana dashboards tracked backup age and failure counts.

132) How did you monitor Kubernetes (EKS) workloads for MediaToolkit?
- We used kube-state-metrics, node_exporter, and pod-level metrics, with Grafana dashboards for node/pod CPU, memory, restarts, and HPA behavior; ES stored application-level logs.

133) How to instrument ad latency tracking?
- Record ad-call latency as a histogram metric; export vendor response statuses as counters and index detailed vendor responses in ES for per-request analysis.

SECTION K — PRACTICAL PREP & ANSWER TEMPLATES (191–200)
134) Give a 20–30 second answer: "Why use Prometheus + Grafana + Elasticsearch?"
- Prometheus provides fast, dimensional metrics and alerting; Grafana unifies visualization across metrics and logs; Elasticsearch stores, indexes and enables deep log search and analytics — together they provide comprehensive observability.

135) What to say if asked, "How did you improve reliability?"
- I automated CI/CD, added metrics and logs, implemented alerting and runbooks, and moved to Fargate/EKS with health checks and blue/green deploys so we could detect and recover faster.

136) Quick answer for "How do you identify root cause?"
- Correlate metric anomalies (Prometheus) with logs (Elasticsearch) using shared request/trace IDs, then drill down using Grafana dashboards to identify the failing component.

137) How to explain retention & cost tradeoffs succinctly?
- Keep high-resolution recent metrics/logs for fast debugging and downsample/roll up or move older data to cheaper cold storage to control cost.

138) One-liner: "What is your approach to dashboards?"
- Provide a short service overview for on-call, and detailed drill-down dashboards for SRE/dev teams, all stored as code and reviewed via PRs.

139) One-liner: "How to prevent noisy monitoring?"
- Tune thresholds, group alerts, use 'for' windows, and apply silences during planned maintenance.

140) Final tip for interviewers: provide a real example
- Prepare a 2-minute story: problem (manual deployments), action (containerize, CI/CD, Prometheus+Grafana+ES), and result (deploy time reduced, reliable alerts, resolved memory leak).

---

If you want, I can:
- Export this as a printable one‑page cheat sheet.
- Generate 50 more advanced scenario-based questions.
- Produce PromQL + ES-DSL cheat examples and dashboard JSON templates tailored to MedRevise/MediaToolkit.

Good luck — tell me which follow-up you want (cheat sheet, PromQL examples, or dashboard templates).
