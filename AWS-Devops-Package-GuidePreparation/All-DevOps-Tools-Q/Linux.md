Linux546:
1.
What are 10 Linux commands you use daily? (Excluding basic ones like ls and cd)?

## Question  
What are 10 Linux commands you use daily? (Excluding basic ones like `ls` and `cd`)

## ✅ Answer  
Here are 10 Linux commands I use regularly, excluding the basics like `cd`, `ls`, and `pwd`:

---

### 1. `tail -f`  
```bash
tail -f /var/log/nginx/error.log
```
🔍 Monitor log files in real time — very useful for debugging issues as they happen.

---

### 2. `grep`  
```bash
grep -i "timeout" /var/log/app.log
```
🔎 Search through files, logs, or command outputs for specific patterns. I use this to quickly isolate errors.

---

### 3. `systemctl`  
```bash
systemctl restart nginx
```
🛠️ Control system services — starting, stopping, checking status of systemd services.

---

### 4. `journalctl`  
```bash
journalctl -u docker.service -f
```
🧾 View logs for systemd-managed services. Especially handy for debugging issues with services like Docker or Kubelet.

---

### 5. `ps aux | grep`  
```bash
ps aux | grep nginx
```
📋 List running processes. I use this to find rogue or resource-intensive processes.

---

### 6. `df -h` / `du -sh`  
```bash
df -h       # Check available disk space  
du -sh *    # See folder sizes in current directory 
```
💾 Essential for disk space monitoring and cleaning up large files or folders.

---

### 7. `chmod` / `chown`  
```bash
chmod +x deploy.sh  
chown ubuntu:ubuntu script.sh
```
🔐 Manage file permissions and ownership — very common in CI/CD and provisioning tasks.

---

### 8. `find`  
```bash
find /var/log -name "*.log" -mtime +7
```
🔍 Locate files based on name, date, type, etc. Great for automating cleanup or audits.

---

### 9. `curl`  
```bash
curl -I http://localhost:8080
```
🌐 Test web endpoints, APIs, or service availability from the command line.

---

### 10. `rsync`  
```bash
rsync -avz /app/ user@server:/backup/
```
📁 Efficient file syncing and backup — much faster and more reliable than `scp` for large directories.

==========================================================================================================
2.Can you restore a lost PEM file? If not, how can you still access the EC2 instance?

No, you cannot restore a lost PEM file — it’s not stored on AWS or recoverable.
However, you can regain access by using a workaround: create a new key pair, attach it to the instance via a temporary EC2 rescue process, and restore SSH access.

Let's break it down with Instance A and Instance B.

==========================================================================================================
Question
`/var` is almost 90% full. What will be your next steps?

## ✅ Answer 
My first step is to identify what’s consuming the space inside `/var`. Then I would clean up unnecessary files like rotated logs, caches, or orphaned packages — and put alerts or log rotation in place to avoid recurrence.

==========================================================================================================
4.

## Question
Linux Server is slow due to high CPU utilization How will you fix it?

## ✅ Answer 
I would begin by identifying which processes are consuming the most CPU using tools like `top`, `htop`, or `pidstat`, then analyze whether it's due to a misbehaving application, runaway process, or scheduled job Based on the findings, I’d take corrective action — either by killing the process, adjusting resource limits, or scaling the workload

### 🧠 Real-Life Examples:
- A cron script looping due to a bad condition
- A Java app stuck in infinite recursion
- Docker containers running unbounded scraping jobs
- Antivirus or audit daemon consuming CPU after log floods
==========================================================================================================
## Question  
Application deployed on NGINX returns "Connection Refused". How will you fix it?


## ✅ Answer  
I would first check whether NGINX itself is running and listening on the correct port, then verify that the application backend is also up and accessible. It could be a misconfiguration in the NGINX config or the application not listening on the expected socket or port.

### 🧠 Common Real-Life Causes:

- App crashed or not listening on correct port
- Wrong proxy_pass value in NGINX
- Port blocked by firewall
- NGINX service not restarted after config change
- App takes too long to start — NGINX proxies fail

> Summary:  
> Check if NGINX is running, verify app backend availability, inspect NGINX configs, and ensure network rules allow traffic. Fix any misalignment between proxy settings and actual service ports.


==========================================================================================================
## Question
Linux Server is slow due to high CPU utilization How will you fix it?

## ✅ Answer 
I would begin by identifying which processes are consuming the most CPU using tools like `top`, `htop`, or `pidstat`, then analyze whether it's due to a misbehaving application, runaway process, or scheduled job Based on the findings, I’d take corrective action — either by killing the process, adjusting resource limits, or scaling the workload

 Implement Preventive Measures
- Set CPU/memory limits in containerized apps
- Use monitoring tools like `Prometheus + Grafana`
- Configure alerts for high CPU (e.g., above 80% for 5 mins)
- Refactor long-running or expensive tasks

### 🧠 Real-Life Examples:
- A cron script looping due to a bad condition
- A Java app stuck in infinite recursion
- Docker containers running unbounded scraping jobs
- Antivirus or audit daemon consuming CPU after log floods

> Summary
> Use `top`, `htop`, `ps`, and `pidstat` to identify heavy processes Fix the root cause and add monitoring to avoid similar issues in the future

==========================================================================================================
How do you find and list the log files older than 7 days in the /var/log folder?

✅ Answer
You can use the find command with the -mtime option to locate files older than 7 days:

find /var/log -type f -mtime +7 

==========================================================================================================
How do you find and delete files larger than 100MB from a given directory?

✅ Answer
🖥️ Command (Using find and -exec)
find /path/to/directory -type f -size +100M -exec rm -f {} \;
==========================================================================================================
Web-Scale Automation & Scripting (Bash/Python):
Log Rotation & Housekeeping: Writing Idempotent Bash scripts to prune application logs or old Docker images to prevent Disk Pressure 
System Hardening: Using ufw (Uncomplicated Firewall) or iptables to restrict access to specific Ports (e.g., closing 8080 to the public and only allowing your Load Balancer's CIDR).
User Management: Implementing RBAC (Role-Based Access Control) via /etc/sudoers to ensure developers have "Least Privilege" access.
Infrastructure & Storage Management 
EBS Volume Mounting: * Task: Attaching an AWS EBS volume to an EC2 instance.
Workflow: Identifying the device using lsblk, creating a file system with mkfs.ext4, and ensuring it persists after a reboot by adding an entry to the /etc/fstab file.
Resource Monitoring: Using top, htop, or iostat to identify Bottlenecks in CPU or Disk I/O.
Zombie Processes: Identifying and killing Defunct/Zombie processes that are consuming the Process ID (PID) table.
Service Orchestration (Jenkins & Systemd)
Systemd Unit Files: Instead of just "running Jenkins," you manage it as a Systemd Service.
Task: Writing a .service file in /etc/systemd/system/ to ensure Jenkins starts automatically on boot and restarts on failure. 
Vocabulary: systemctl daemon-reload, journalctl -u jenkins (to check service-specific logs).
Proxy Configuration: Setting up Nginx as a Reverse Proxy on Ubuntu to handle SSL termination for Jenkins on port 443.
Networking & Connectivity Troubleshooting
Connectivity Checks: Using netstat -tulpn or ss to verify which services are listening on which ports.
DNS Debugging: Using dig or nslookup to troubleshoot why an EKS service endpoint isn't resolving from the local Ubuntu instance.
Packet Inspection: Using tcpdump or curl -v to debug handshake failures between your Ubuntu server and an external API.
Docker & Container Operations 
Docker Daemon Maintenance: Managing the /var/lib/docker directory and configuring the daemon.json to use specific log drivers (like awslogs or json-file with size limits).
Building in Headless Mode: Running docker build via a Jenkins Agent (slave) running on Ubuntu, ensuring the Docker Build Context is optimized to use Layer Caching.
Summary Table: "The Pro Toolset"
| Task | Command / Tool | Why? (The DevOps Reason) |
|---|---|---|
| Disk Space | df -h & du -sh | To identify which directory is causing Disk Full errors. |
| Log Tailing | tail -f /var/log/syslog | To monitor real-time system events during a crash. |
| Permissions | chmod 600 / chown | To secure SSH Keys (.pem files) so they aren't globally readable. |
| Process ID | lsof -i :8080 | To find which process is "hogging" the Jenkins port. |
| Package Management | apt-cache policy | To verify which version of a package is installed (Version Pinning). |
==========================================================================================================


==========================================================================================================


==========================================================================================================