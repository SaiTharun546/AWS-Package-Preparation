How to create , Manage Autoscaling ?
Its techincal Terms:

Best Practices to Solve AWS Autoscaling Scenario-Based Interview Questions | by Mihir Popat | Medium https://share.google/kDgDWc6EG9wS1dmcc


Auto Scaling (Auto Scaling Groups) — 40+ Interview Questions & Model Answers
Here's an explanation of how Auto Scaling works and its components:

What is Auto Scaling?

Auto Scaling is a service that automatically adds or removes EC2 instances from a group based on demand.

Components of Auto Scaling:
===========================

Launch Configuration: A template that defines the configuration of the EC2 instances, such as the AMI, instance type, and security group.
Auto Scaling Group (ASG): A group of EC2 instances that are managed by Auto Scaling.
Scaling Policies: Rules that define when to add or remove instances from the ASG.
CloudWatch Alarms: Triggers that invoke the scaling policies. 

How Auto Scaling works:
You create a launch configuration and an ASG.
You define scaling policies, such as:
    - Desired Capacity: The number of instances you want to run at any given time.
    - Minimum Capacity: The minimum number of instances that must be running.
    - Maximum Capacity: The maximum number of instances that can be running.
3. You create CloudWatch alarms that trigger the scaling policies, such as:
    - CPU utilization: Add instances when CPU utilization exceeds 70%.
    - Request latency: Remove instances when request latency falls below 50ms.
4. Auto Scaling monitors the ASG and adjusts the number of instances based on the scaling policies and CloudWatch alarms. 

Key terms:
Desired Capacity: The number of instances you want to run at any given time.
Minimum Capacity: The minimum number of instances that must be running.
Maximum Capacity: The maximum number of instances that can be running.
Cooldown Period: A time period during which Auto Scaling will not launch or terminate additional instances, to prevent rapid scaling.
Scaling Adjustment: The number of instances to add or remove when a scaling policy is triggered.

Example:

Suppose you have an ASG with the following configuration:

- Desired Capacity: 5 instances 
- Minimum Capacity: 2 instances
- Maximum Capacity: 10 instances
- Cooldown Period: 300 seconds (5 minutes)

If the CPU utilization exceeds 70%, the scaling policy adds 2 instances to the ASG. If the CPU utilization remains high, Auto Scaling will add more instances, up to the maximum capacity of 10 instances. During the cooldown period, Auto Scaling will not add or remove instances, even if the CPU utilization changes.

For an interview, you can say something like:

"Auto Scaling allows us to automatically add or remove EC2 instances from a group based on demand. We define scaling policies, such as desired capacity, minimum capacity, and maximum capacity, and Auto Scaling adjusts the number of instances accordingly. The cooldown period prevents rapid scaling, and CloudWatch alarms trigger the scaling policies."

1) What is an Auto Scaling Group (ASG)?
- An ASG manages a set of EC2 instances with desired/min/max counts and scaling policies to maintain capacity and availability.

2) What types of scaling policies exist?

- Target tracking, step scaling, and simple (deprecated). Also scheduled scaling and predictive scaling.

3) How does target tracking scaling work?
- It adjusts capacity to maintain a specified metric target (e.g., keep average CPU at 50%) automatically.

4) What is a launch template vs launch configuration?
- Launch templates support versions and more features (IMDSv2, T2 Unlimited, credit specs); launch configs are legacy and immutable.

5) How do lifecycle hooks work?
- Lifecycle hooks pause instance launch/terminate events allowing custom actions (bootstrap, deregistration) via notifications to SQS/Lambda.

6) What is instance protection in ASG?
- Protects instances from scale-in termination, used during critical processing windows to avoid interruption.


9) How to implement blue/green with ASG?
- Use two ASGs behind same load balancer and cut traffic via ALB target group weights or DNS switch.


11) How does ASG handle health checks?

- ASG can use EC2 status checks and ELB target health checks; unhealthy instances are terminated & replaced.


12) What is scheduled scaling?
- Preplanned scaling actions at set times/dates (e.g., increase capacity during business hours).

==========================================================================================


