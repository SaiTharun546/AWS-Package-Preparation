# Infrastructure & Operations Complete Q&A - StockHubPortal Project

## Theoretical Concepts

### Q1: What is Infrastructure as Code (IaC) and why did you choose Terraform for StockHubPortal?

 It allows us  to  define, provision, update, and destroy cloud & on-premises resources (VMs, networks, storage, etc.) using human-readable configuration files (HCL). 
 
 It offers a consistent workflow across different providers (AWS, Azure, GCP, etc.).
 enabling efficient, repeatable, and version-controlled infrastructure management, strong state management,
 acting as a universal language for your entire IT stack. 

Managing infrastructure (servers, databases, networks) through code, not manual processes, for automation and consistency.

### Q3: What is the difference between horizontal and vertical scaling?
**A:** Horizontal scaling adds more instances to handle increased load, while vertical scaling increases resources (CPU, memory) of existing instances. We implemented horizontal scaling using EKS cluster autoscaler and HPA for pods, and vertical scaling using VPA for right-sizing containers. Horizontal scaling provided better fault tolerance and cost efficiency .

### Q4: How do you design for high availability and disaster recovery?
**A:** Designed multi-AZ deployments with load balancing, implemented automated failover mechanisms, and maintained cross-region backups. Used RDS Multi-AZ for database availability and EKS across multiple availability zones. Created disaster recovery runbooks with defined RTO/RPO targets and regularly tested recovery procedures to ensure business continuity. 

### Q5: What are the key principles of cloud cost optimization?

**A:** Right-sizing resources based on actual usage, using reserved instances for predictable workloads, implementing auto-scaling for variable loads, and leveraging spot instances for fault-tolerant workloads. We also implemented resource tagging for cost allocation, regular cost reviews, and automated cost alerts to maintain budget control.....

## Real-Time Scenarios:

### Q6: Your production environment is experiencing high latency. Walk me through your investigation process.

**A:** First, check application performance metrics and database query performance. Examine network latency between services and load balancer health. Review resource utilization (CPU, memory, disk I/O) and check for any recent deployments or configuration changes. Analyze traffic patterns and implement performance optimizations based on findings, such as scaling resources or optimizing queries.

### Q7: An entire availability zone went down. How do you ensure service continuity?
**A:** Verify that load balancers automatically route traffic away from affected AZ. Check that applications are properly distributed across remaining AZs and monitor resource utilization in healthy zones. Scale up resources if needed to handle redistributed load. Communicate with stakeholders about impact and recovery timeline. Conduct post-incident review to improve resilience.

### Q8: Your Terraform state file got corrupted. How do you recover?
**A:** First, restore from the latest state file backup stored in S3 versioning. If backup is unavailable, use terraform import to recreate state for existing resources. Compare current infrastructure with Terraform configuration to identify discrepancies. Use terraform plan to validate state consistency before applying any changes. Implement better state file protection and backup procedures. 

### Q9: AWS costs have suddenly spiked by 300%. How do you investigate and resolve this?
**A:** Immediately check AWS Cost Explorer and billing dashboard to identify cost drivers by service and resource. Review CloudTrail logs for unusual resource creation or configuration changes. Check for runaway auto-scaling or misconfigured resources. Implement immediate cost controls like scaling down non-critical resources. Set up cost alerts and implement resource governance policies.


### Q10: A critical database is running out of storage space during peak hours. What's your immediate response?
**A:** Immediately increase RDS storage if using gp2/gp3 volumes for automatic expansion. For other storage types, schedule maintenance window for storage increase. Implement temporary log cleanup and archival procedures. Monitor application performance during storage operations. Implement proactive storage monitoring and automated scaling policies to prevent future occurrences.

## Troubleshooting Scenarios

### Q11: Terraform apply is failing with resource conflicts. How do you resolve this?
**A:** Check for resources created outside Terraform that conflict with planned resources. Review Terraform state for orphaned resources and use terraform import for existing resources. Examine resource dependencies and ordering issues. Use terraform plan to identify specific conflicts and resolve naming or configuration conflicts. Implement resource naming conventions to prevent future conflicts.


### Q12: Your EKS nodes are frequently becoming unresponsive. What's your troubleshooting approach?
**A:** Check node resource utilization and examine kubelet logs for errors. Review pod resource requests and limits for proper allocation. Check for memory leaks or CPU-intensive processes. Examine network connectivity and security group configurations. Review node group configuration and consider instance type optimization. Implement node monitoring and automated replacement procedures.

### Q13: Load balancer health checks are failing but applications appear healthy. How do you diagnose this?
**A:** Verify health check endpoint configuration and response requirements. Check application startup time versus health check timeout settings. Examine security group rules allowing health check traffic. Review target group configuration and registration status. Test health check endpoints manually and adjust health check parameters based on application behavior.

### Q14: Your backup strategy failed during a critical data loss incident. How do you recover?
**A:** Assess available backup sources including automated snapshots, manual backups, and cross-region replicas. Determine the most recent recoverable point and estimate data loss impact. Implement point-in-time recovery procedures and coordinate with application teams for data validation. Communicate recovery timeline to stakeholders and conduct thorough testing before returning to service.


### Q15: Network connectivity between services is intermittent. What's your investigation process?
**A:** Check VPC route tables and security group configurations for proper traffic flow. Examine network ACLs and NAT gateway health. Review DNS resolution and service discovery configuration. Analyze VPC flow logs for dropped packets and check for network congestion or bandwidth limitations. Test connectivity from different sources to isolate the issue.

## Advanced Scenarios
 
### Q16: How did you implement multi-region disaster recovery for StockHubPortal?
**A:** Deployed infrastructure in primary and secondary regions using Terraform modules. Implemented RDS cross-region read replicas and S3 cross-region replication for data. Used Route 53 health checks for automatic DNS failover and maintained synchronized container images across regions. Created automated failover procedures with defined RTO of 15 minutes and RPO of 5 minutes.

### Q17: Describe your approach to infrastructure security and compliance.
**A:** Implemented security groups with least-privilege access and used VPC endpoints for private service communication. Enabled CloudTrail for audit logging and AWS Config for compliance monitoring. Used IAM roles with minimal permissions and implemented resource encryption at rest and in transit. Regular security assessments and penetration testing ensured ongoing compliance.

### Q18: How did you handle infrastructure scaling during traffic spikes?
**A:** Implemented predictive scaling based on historical patterns and business events. Used CloudWatch metrics and custom scaling policies for different traffic patterns. Created pre-scaling procedures for known events like product launches. Implemented circuit breakers and rate limiting to protect backend services. Maintained cost controls to prevent runaway scaling costs.

### Q19: Explain your backup and data retention strategy.
**A:** Implemented automated daily snapshots with 30-day retention for production databases. Used cross-region backup replication for disaster recovery and maintained point-in-time recovery capabilities. Created backup validation procedures and automated restore testing. Implemented data lifecycle policies for cost optimization and compliance with data retention requirements.


## Best Practices & Lessons Learned 

### Q21: What infrastructure best practices did you establish for StockHubPortal?
**A:** Implemented infrastructure as code for all resources with proper version control and testing. Used immutable infrastructure patterns and automated deployment procedures. Established monitoring and alerting for all critical components and implemented proper backup and disaster recovery procedures. Created comprehensive documentation and runbooks for operational procedures.

### Q22: How did you ensure infrastructure reliability and prevent outages?
**A:** Implemented redundancy across multiple availability zones and automated failover mechanisms. Used health checks and monitoring for proactive issue detection and implemented chaos engineering to test system resilience. Created automated recovery procedures and maintained comprehensive disaster recovery plans. Regular reliability testing ensured system robustness.

### Q23: Describe a complex infrastructure issue you resolved and lessons learned.
**A:** We experienced cascading failures during a major traffic spike when auto-scaling couldn't keep up with demand. Root cause was insufficient pre-scaling and resource limits. Resolved by implementing predictive scaling, increasing resource quotas, and adding circuit breakers. Learned the importance of load testing at scale and proactive capacity planning.


### Q24: How did you handle infrastructure maintenance and updates?
**A:** Implemented rolling updates with zero-downtime deployment strategies and automated patch management using AWS Systems Manager. Created maintenance windows with proper communication and rollback procedures. Used blue-green deployments for critical infrastructure updates and implemented automated testing for infrastructure changes. Regular maintenance schedules ensured system health.

### Q25: What advice would you give for building scalable infrastructure?
**A:** Design for failure from the beginning with proper redundancy and automation. Implement infrastructure as code and automated testing from day one. Focus on observability and monitoring for proactive issue detection. Plan for growth with scalable architecture patterns and implement proper security and compliance controls. Regular architecture reviews and continuous improvement are essential for long-term success.


