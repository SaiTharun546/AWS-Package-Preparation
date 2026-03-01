Questions & answers

1) What is Trivy and what does it scan?
- Trivy scans container images, filesystem directories, Git repos, Dockerfiles, Kubernetes manifests, Terraform/CloudFormation, and generates SBOMs. It detects OS/package vulnerabilities, application dependency vulnerabilities, IaC misconfigurations, and secrets.

2) How does Trivy find vulnerabilities?
- Trivy downloads vulnerability data (multiple sources like NVD, distro advisories, GitHub Advisory) into a local DB. It inspects image layers / package metadata and matches package versions to known CVEs in the DB.

3) What is the difference between the Trivy client and Trivy server?
- Client mode runs scans locally and downloads DB to local cache. Server mode runs a central DB/scan server; clients query it, improving speed in CI and sharing a single DB instance.

4) How do you install and update Trivy’s vulnerability DB?
- Install Trivy binary (brew, apt, release tarball). Update DB with: trivy db update. In CI you can run trivy --download-db-only ahead of scans.

5) How do you scan a Docker image locally?
- Command: trivy image <image:tag> (e.g., trivy image myrepo/app:1234)

6) How do you scan an image in a remote registry?
- trivy image <registry>/repo/image:tag — Trivy will pull the manifest and layers; ensure registry auth (docker login or DOCKER_CONFIG) is configured.

7) How does Trivy authenticate to private registries?
- Trivy reads Docker credential helpers / ~/.docker/config.json (docker login) or environment variables for registries. You can also provide creds via CI secrets.

8) How to scan a running container? 
- First commit or export container as an image, or use trivy filesystem by mounting the container filesystem. Trivy primarily targets images rather than runtime containers.

9) How do you scan a project repository (SCA for language deps)?
- Use trivy repo <path or git-url>. It supports scanning language manifest files (package.json, pom.xml, go.mod, requirements.txt) and reports vulnerabilities in dependencies.

10) How to scan Kubernetes manifests and Terraform files?
- trivy config <path> scans K8s manifests and IaC for misconfigurations and policy issues. It reports severity and rule identifiers.

11) What are Trivy’s major output formats?
- table (default), json, template, sarif, cyclonedx. Example: trivy image -f json -o report.json myimage:tag 

12) How do you fail a CI build on HIGH vulnerabilities only?
- Use exit options: trivy image --exit-code 1 --severity HIGH,CRITICAL myimage:tag. Or use --exit-on-fixable to fail on fixable vulnerabilities.

13) What is a “fixable” vulnerability in Trivy?
- Vulnerabilities that have a known available fixed version — Trivy marks them as fixable so CI can block actionable issues.

14) How to ignore known/accepted vulnerabilities?
- Use .trivyignore file: list vulnerability IDs (CVE-xxxx-xxxx) or use --ignorefile and --skip-update where needed.

15) How to reduce noise / severities reported?
- Use --severity to filter, create .trivyignore for accepted CVEs, tune CI policies to fail only on HIGH/CRITICAL or fixable ones.

16) How to integrate Trivy in Jenkins/GitHub Actions/CodeBuild?
- Jenkins: run a shell step with trivy image ... and check exit codes. GitHub Actions: use aquasecurity/trivy-action. CodeBuild: add trivy in buildspec and run as step after image build/push.

17) What is Trivy Operator?
- A Kubernetes-native operator that runs Trivy scans in-cluster, integrates with admission controllers, and posts results as Kubernetes resources (VulnerabilityReports). Good for continuous cluster scanning and GitOps flows.

18) How to generate an SBOM (Software Bill of Materials) with Trivy?
- Use trivy sbom <image> -f cyclonedx-json -o sbom.json or -f spdx-json.

19) How to scan Dockerfile and find issues?
- trivy fs or trivy image can analyze Dockerfile patterns, but specialized linters (hadolint) complement Trivy. Trivy’s IaC scanner checks Dockerfile best practices in some contexts.

20) What’s the difference between trivy image and trivy fs?
- trivy image inspects container images (registry or local). trivy fs scans local filesystem directories for packages, Dockerfiles, config and repo files. 

21) How does Trivy handle multi‑arch images or manifest lists?
- Trivy pulls the relevant manifest and layers for the specified platform or works with manifest lists; ensure the image:tag is available for the target platform. 

22) What is the cache and how to control it? 
- Trivy caches downloaded DB in ~/.cache/trivy/db or specified --cache-dir to avoid re-downloading. Use --clear-cache to clear.

23) How to run Trivy in offline environments?
- Use trivy db export on an online machine, transfer DB files to offline machine, and import or point Trivy to local DB (trivy --skip-update uses cached DB). Trivy also supports --download-db-only for CI prep.

24) How does Trivy determine severity and CVSS scores?
- Severity is mapped from vulnerability sources (NVD, distro advisories); Trivy shows CVSS v3 scores when available and maps to LOW/MEDIUM/HIGH/CRITICAL.

25) What are common false positives and how to handle them?
- Old distro package metadata, patched backports, or mismatched package versions can cause false positives. Use .trivyignore, verify vendor advisories, or update base images/OS patches.

26) Which vulnerability DB sources does Trivy use?
- NVD, distro security advisories (Debian, Ubuntu, Alpine, RHEL), GitHub Security Advisory, and other vendor feeds aggregated by Trivy.

27) How often should you update Trivy’s database?
- Update regularly (daily preferred) — CI/servers should run trivy db update often or run trivy server to centralize updates.

28) How to speed up Trivy scans in CI for many images?
- Use Trivy server, shared cache, run trivy db update once per pipeline, or scan only layers changed via layer caching. Use concurrency flags and cache in build agents.

29) How to scan images pushed to ECR in CI before deploy?
- After build and push, run trivy image <account>.dkr.ecr.region.amazonaws.com/repo:tag (ensure CI has ECR credentials).

30) What IAM permissions does Trivy need to pull images from ECR?
- ecr:GetAuthorizationToken, ecr:BatchGetImage, ecr:GetDownloadUrlForLayer, and ecr:DescribeImages as needed — typically supplied by node instance role or CI role.

31) How to configure Trivy to fail builds only on fixable vulnerabilities?
- Use --exit-on-fixable together with --exit-code to fail only when fixable vulnerabilities are found.

32) How do you scan Git repos for secrets with Trivy?
- trivy repo <git-url> includes secret detection for common patterns; it returns secret findings with file and line numbers.

33) What is the Trivy ignorefile format?
- A text file listing vulnerability IDs (one per line), optionally with comments and expiration date syntax in advanced versions.

34) How to parse Trivy JSON output in automation?
- Use -f json -o report.json and parse fields like Results[].Vulnerabilities[].VulnerabilityID and Severity to enforce policy.

35) How to compare vulnerability reports across builds?
- Save JSON reports and diff key metrics (new/removed CVEs, counts per severity) or use a vulnerability management tool that ingests Trivy outputs.

36) How to integrate Trivy with PRs for early feedback?
- Run trivy repo or trivy image in PR checks, post plan or summary with counts, or use Trivy GitHub Action to fail PRs based on thresholds.

37) How do you remediate vulnerabilities discovered by Trivy?
- Update base image to patched version, upgrade package or language dependency, backport patches, or containerize with minimal base images to reduce attack surface.

38) What are best practices for scanning Docker images with Trivy?
- Scan base images, scan final images, run scans in CI post-push, use immutable tags/digests, enforce severity thresholds, and automate patching workflows.

39) How does Trivy handle licensing and license scanning?
- Trivy can report licenses as part of SBOM outputs (CycloneDX) and warn on certain license types if needed.

40) How to scan multi-stage Docker builds to ensure both build and runtime stages are clean?
- Build each stage as intermediate images (or use buildkit export), then run trivy image on the stage images or on final artifact; some CI flow builds and scans each stage explicitly.

41) What is trivy operator’s role in admission control / cluster security?
- Trivy Operator can generate VulnerabilityReports and integrate with admission controllers to block deployments with critical vulnerabilities or misconfigurations.

42) How do you handle stale CVE data or newly published CVEs?
- Keep DB updated frequently; run nightly scans to catch new CVEs; track feeds from vendors and subscribe to advisories for critical components.

43) What are common error messages and troubleshooting tips?
- “Failed to download DB” -> check network/proxy and run trivy db update. “Unauthorized” pulling image -> configure docker login/credentials. “No such image” -> ensure tag exists and CI pushes image before scanning.

44) How to integrate Trivy into GitOps (ArgoCD/Flux) pipelines?
- CI updates the image tag in the manifests repo; a Trivy scan step in CI or pre-sync hook (Trivy Operator) can validate images before letting GitOps deploy it.

45) What are the limits of Trivy (what it doesn’t do)?
- Not a runtime protection tool (doesn’t block running exploits), may miss business-logic vulnerabilities, and depends on quality of upstream vulnerability feeds. It’s primarily for detection, not automatic runtime mitigation.

46) How to set up Trivy in a microservices pipeline for multiple images?
- Run parallel scan jobs after each image push, aggregate results in a dashboard or artifact store, enforce project-level thresholds, and schedule nightly full scans.

47) How do you use Trivy with SBOM-driven compliance?
- Generate CycloneDX/SPDX SBOMs with trivy sbom and feed them to compliance tools or for license & vulnerability tracing during audits.

48) What is a practical CI command snippet to scan and fail on CRITICAL/HIGH?
- Example:
  trivy image --exit-code 1 --severity CRITICAL,HIGH -f json -o trivy-report.json myrepo/app:${GIT_SHA}

49) How to reduce scan time for incremental builds?
- Use Trivy server, shared DB, and only scan images whose base layers have changed; use cached results keyed by image digest.

50) How do you handle third-party dependencies with high CVEs in production-critical libs?
- Prioritize fixes, use dependency pinning and backport patches, apply compensating controls (WAF, runtime policies), or replace vulnerable libraries.

Study tips / practical tasks to prepare
- Run trivy image on a sample public image and interpret the JSON output.
- Configure a simple GitHub Action with aquasecurity/trivy-action that fails on HIGH/Critical.
- Try trivy config on a Kubernetes manifest or Terraform repo to see misconfiguration results.
- Set up trivy db update and run in offline mode via exported DB.

Short troubleshooting cheat-sheet (commands)
- Update DB: trivy db update
- Scan image: trivy image myrepo/app:tag
- Scan dir/repo: trivy repo .
- Scan IaC: trivy config ./manifests
- SBOM: trivy sbom myrepo/app:tag -f cyclonedx-json -o sbom.json
- Use ignorefile: trivy image --ignorefile .trivyignore myimage:tag
- Fail CI on severity: trivy image --exit-code 1 --severity HIGH,CRITICAL myimage:tag

Wrap-up (what to say in interview)
- Explain what Trivy scans, how the DB works, and how you integrate it into CI (fail-on-severity, ignorefile, SBOM generation). Give a short example CI step and an example remediation path (update base image / upgrade dependency / pin digest). Mention Trivy Operator for Kubernetes and Trivy server for performance in CI.

If you want, I can:
- Produce a one-page Trivy cheat sheet (commands + CI snippet + .trivyignore example).
- Create sample Jenkins/GitHub Actions pipeline snippets that integrate Trivy and fail on HIGH/Critical vulnerabilities.
Which do you prefer?