----------------------------------
Document 1: Backend Deployment
----------------------------------
# Backend Deployment
apiVersion: apps/v1
kind: Deployment 
metadata:
  name: book-backend
  labels:
    app: book-backend
    tier: backend 
spec:
  replicas: 2 
  selector: 
    matchLabels:
      app: book-backend
  template:
    metadata:
      labels:
        app: book-backend 
    spec:
      containers:
      - name: backend-container
        image: gcr.io/google-samples/hello-app:1.0
        ports:
        - containerPort: 8080 
        resources:  # Production best practice: set limits
          requests:
            cpu: "250m"
            memory: "512Mi"
          limits:
            cpu: "500m"
            memory: "1Gi"

Explanation - line by line:
- "# Backend Deployment"
  - Comment in YAML. Not processed by Kubernetes. Just human-readable label.

- apiVersion: apps/v1 
  - Declares which API group and version this resource uses.
  - For Deployments the stable API is apps/v1. The server will validate and store using this schema.

- kind: Deployment
  - Type of resource. A Deployment manages ReplicaSets, which in turn manage Pods. It ensures desired number of Pod replicas and supports rolling updates.

- metadata:
  - Metadata block for the Deployment resource.

- name: book-backend
  - Unique name for this Deployment within the namespace (default namespace unless otherwise specified).
  - Used by kubectl and controllers to identify this object.

- labels:
    app: book-backend 
    tier: backend
  - Labels on the Deployment object itself (these are optional but useful for selection and organization).
  - Labels are simple key:value pairs used heavily for selection (selectors) and identification.

- spec:
  - Top-level spec for a Deployment describing desired state.

- replicas: 2 
  - The desired number of Pod replicas to run. The Deployment controller will create/maintain 2 Pod replicas via a ReplicaSet.
  - If a Pod dies, the ReplicaSet will create a replacement to keep count at 2.

- selector:
    matchLabels:
      app: book-backend
  - Selector tells the Deployment which Pods it "owns". It must match labels on the Pod template.
  - This should be an exact match to ensure the ReplicaSet associates only with the intended pods.

  Note:
  labels as name tags on Pods.
  The selector as the Deployment's “search filter” that looks for those name tags.
  Labels = flexible key:value "name tags" you stick on objects (Pods, Deployments, Services, etc.).
  Selectors = filters controllers and resources use to choose which objects they operate on. For example:
  Deployments use selectors to find the Pods they should manage.
  Services use selectors to find which Pods should receive traffic.
  kubectl and monitoring tools use labels to find and group resources.
  First selector will watch the pods that currently running with label name. If they are not running as expected, It will watch for labels with same label name and then it will create same no.of pod.

- template:
    metadata:
      labels:
        app: book-backend 
  Why two labels ? 
  Deployment.metadata.labels = sticker on the box (the Deployment object).
  template.metadata.labels = stickers on each item inside the box (the Pods). Kubernetes does not automatically put the box sticker on the items — you must stick both.
   That's how the Deployment finds and controls its Pods.
  The template.metadata.labels are the tags that get applied to each Pod created from the Pod template (i.e., every replica). So you usually add the same label in both places when you want the Deployment and its Pods to share the same identifying tag — but they are separate and must be declared twice.
Very short example
Deployment object label (top-level): metadata: labels: app: book-backend
Pod labels (applied to every replica): template: metadata: labels: app: book-backend
Why that matters (one-liners) 

The Deployment uses the pod-template labels (via its selector) to find and manage its Pods.
Services use Pod labels to decide which Pods receive traffic.
If selector and pod-template labels don’t match, the Deployment won’t manage the Pods correctly.

- spec:
  - Pod spec (inside template) describing container(s) for each Pod created.

- containers:
  - A list of containers to run inside the Pod (here just one).

- - name: backend-container
  - Logical name of the container inside the Pod. Used for logs, exec, probes, etc.

- image: gcr.io/google-samples/hello-app:1.0 
  - Container image to pull. Format: registry/path:tag
  - Kubelet asks container runtime (docker/containerd) to pull this image if not present.
  - If imagePullPolicy not provided, policy default rules apply (If tag is :latest then Always; otherwise IfNotPresent).

  3 Commonways to authenticate the docker / any registery:
  imagePullSecrets ,Node-level credential (container runtime config)
  ,Cloud-provider integrations (automatic auth):
  ECR requires an authentication token (short-lived). You can:
    Use a Kubernetes imagePullSecret that contains an ECR login token (but it expires).
    Use the ECR credential helper or the AWS EKS credential provider (aws-iam-authenticator derivatives) that automatically fetch tokens from AWS using the node's IAM role.
    Use IAM Roles for Service Accounts (IRSA) + ECR credential provider to allow pods to pull without static secrets in many setups.
    AWS offers the "ecr-credential-provider" which integrates with kubelet/containerd to auto-refresh credentials.

- ports:
  - Declares which container ports this container will listen on (informational for Kubernetes; useful for exposing container port in Services or for other metadata).

- - containerPort: 8080
  - The port the application inside the container uses. This doesn't open network on the node by itself; it's metadata that helps humans and some tooling.
  - Services can target this port via a targetPort value.
- resources:
    requests:
      cpu: "250m"
      memory: "512Mi"
    limits:
      cpu: "500m"
      memory: "1Gi"
  - Resource requests and limits:

    - requests: scheduler uses requests to decide which node can fit the Pod. 250m = 0.25 CPU.
    - limits: runtime enforces maximum. If a container attempts to use more CPU than limit, the CPU is throttled. Memory above limit typically causes OOMKill.
    - QoS class: because both request and limit are set, Pod gets Guaranteed/Burstable class depending on exact values; with different values it gets Burstable.
  - This is best practice to avoid noisy-neighbor issues and to allow the scheduler to bin-pack workloads.

Runtime consequences for Backend Deployment:
- Kubernetes creates a ReplicaSet matching the Pod template, which creates two Pods named like book-backend-xxxxx.
- Each Pod runs the container image that listens on port 8080.
- Pod scheduling uses resource requests to select a node.
- The container will be restarted per Pod restartPolicy (default Always).

--------------------------
Document 2: Backend Service (Internal only) [cluserIp,NodeIP,ALB]-3 types services
--------------------------
# Backend Service (Internal only)
apiVersion: v1
kind: Service 
metadata:
  name: backend-service
spec:
  selector:
    app: book-backend
  ports:
    - protocol: TCP
      port: 80         # Port exposed inside the cluster
      targetPort: 8080 # Port the container is listening on

Explanation - line by line: 
- "# Backend Service (Internal only)"
  - Comment. The manifest writer is that : By default , The service type is Cluster-ip : Means it will acesses with in the cluster internally . not exposed to the world.

- apiVersion: v1 
  - Core API group for Service objects is v1. 

- kind: Service 
  - A Service defines a stable DNS name and virtual IP for a set of Pods, and provides load balancing among them.  

- metadata: 
  - Metadata for the Service.

- name: backend-service 
  - Service name. This becomes resolvable in-cluster as backend-service.<namespace>.svc.cluster.local (default DNS suffix). 

- spec:
  - Service spec.

- selector:
    app: book-backend 
  - Matches Pod labels to know which Pods are endpoints for the Service.
  - All Pods with label app=book-backend will be part of this Service's endpoints (i.e., the backend Pods).
  - So, it will looks for the pod label names that having book-backend , So it will route to those specifc pods . The Service selector "app: book-backend" tells Kubernetes: "find all Pods that have the label app=book-backend and treat them as the backends for this Service." The Service will route traffic to those Pods.

- ports:
    - protocol: TCP
      port: 80
      targetPort: 8080 
  - ports is a list but here one port mapping:
    - protocol: TCP (default; explicit here).
    - port: 80 — the port exposed by the Service inside the cluster. ClusterIp:<portno>. So we can acess the service . So,Other pods use this port when contacting the service. For example http://backend-service:80.
    - targetPort: 8080 — traffic hitting service port 80 is forwarded to container port 8080 on the selected Pods.

 Service.targetPort: 8080 — tells the Service to forward incoming traffic to the Pod on port 8080 (where the container listens).
  To reach a Service inside the cluster you use its ClusterIP (or DNS name) and the Service.port (e.g., ClusterIP:80 or backend-service:80).
The Service.targetPort (8080) tells the Service to forward that incoming traffic to the selected Pod’s port 8080 (where the container actually listens).

-----------------------------------
Document 3: Frontend Deployment.yaml
------------------------------------
# Frontend Deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: book-frontend
  labels:
    app: book-frontend
spec:
  replicas: 2
  selector:
    matchLabels:
      app: book-frontend
  template:
    metadata:
      labels:
        app: book-frontend
    spec:
      containers: 
      - name: frontend-container
        image: nginx:stable-alpine 
        ports:
        - containerPort: 80
        env:
        - name: BACKEND_URL 
          value: "http://backend-service" # Connecting via K8s Service Name

Explanation - line by line:
- "# Frontend Deployment"
  - Comment.

- apiVersion: apps/v1
  - Using Deployment v1.

- kind: Deployment
  - Deployment resource to manage frontend Pods.

- metadata:
  - Metadata block.

- name: book-frontend
  - Name of the Deployment.

- labels:
    app: book-frontend
  - Labels on the Deployment.

- spec:
  - Deployment spec.

- replicas: 2
  - Desired number of frontend Pod replicas.

- selector:
    matchLabels:
      app: book-frontend
  - Selector to match Pods owned by this Deployment.

- template:
    metadata:
      labels:
        app: book-frontend
  - Pod template labels must match the selector.

- spec:
  - Pod spec.

- containers:
  - Container list (one container in this Pod).

- - name: frontend-container
  - Container name.

- image: nginx:stable-alpine
  - Using NGINX image. This image serves static content by default and does not automatically do client-side API calls unless configured. 

- ports:
    - containerPort: 80
  - Container metadata showing it listens on port 80 (HTTP).

- env:
    - name: BACKEND_URL
      value: "http://backend-service"
  - Environment variable defined inside the container.

  Yes: you put BACKEND_URL="http://backend-service" in the frontend Deployment. The frontend process connects to the Service (ClusterIP) on port 80. The Service forwards that traffic to the backend Pods on their targetPort (8080), where the backend container must be listening.


  - The value "http://backend-service" is the in-cluster DNS name for the backend Service under default DNS; often you'd use the full FQDN (http://backend-service.default.svc.cluster.local:80) or include port if needed (here default service port 80).
  - Caveat: plain nginx image won't automatically use process env vars to change the served HTML or JS. For a real frontend app (React, Vue, Node)

  Developer writes code that reads environment variables at runtime; the Deployment YAML sets those env vars for each Pod; when Kubernetes starts the container it injects the env vars into the process  environment, and the app reads them. 
  Developer code expects a variable, e.g. Node: process.env.BACKEND_URL or Python: os.getenv("BACKEND_URL").
You put that same name/value into the Pod spec under env in the Deployment YAML. 
When the Pod starts, Kubernetes injects BACKEND_URL into the container’s environment.
The running app reads the env var and uses it (e.g., to call the backend service) . 

-----------------------------
Document 4: Frontend Service
--------------------------
apiVersion: v1
kind: Service
metadata:
  name: frontend-service
spec:
  selector:
    app: book-frontend
  ports:
    - protocol: TCP
      port: 80
      targetPort: 80

Explanation - line by line:
- apiVersion: v1
  - Core API.

- kind: Service
  - Service object.

- metadata:
  - Metadata block.

- name: frontend-service
  - Name of the Service.

- spec:
  - Service specification.

- selector:
    app: book-frontend
  - Matches frontend Pods for endpoints.

- ports:
    - protocol: TCP
      port: 80
      targetPort: 80
  - Exposes service port 80 (internal kube cluster port) and forwards to Pod container port 80.
  - Default service type ClusterIP (internal).

Usage note:
- This Service gives a stable DNS name frontend-service that can be used by other Pods.
- The Ingress (next doc) will send traffic to this service; Ingress controllers typically create a mapping to a Service of type ClusterIP.

--------------------------
Document 5: Ingress
--------------------------
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: book-app-ingress 
  annotations:
    # Use ALB for AWS EKS or NGINX for general K8s
    kubernetes.io/ingress.class: alb
    alb.ingress.kubernetes.io/scheme: internet-facing
spec:
  rules:
  - host: www.mybookreviewapp.com  # Your Route 53 domain
    http:
      paths:
      - path: /api
        pathType: Prefix
        backend:
          service:
            name: backend-service
            port:
              number: 80
      - path: /
        pathType: Prefix
        backend:
          service:
            name: frontend-service
            port:
              number: 80

Explanation - line by line:
- apiVersion: networking.k8s.io/v1
  - Ingress API group and version. networking.k8s.io/v1 is the stable Ingress API.

- kind: Ingress
  - Ingress resource declares HTTP routing rules to Services.

- metadata:
  - Metadata block.

- name: book-app-ingress
  - Name of the Ingress resource.

- annotations:
    kubernetes.io/ingress.class: alb
    alb.ingress.kubernetes.io/scheme: internet-facing
  - Annotations are controller-specific configuration.

  - kubernetes.io/ingress.class: alb — indicates that the AWS ALB Ingress Controller (AWS Load Balancer Controller) should act on this Ingress object. If you use ingress-nginx, you'd set this to "nginx".
  - alb.ingress.kubernetes.io/scheme: internet-facing — instructs the ALB Controller to create an internet-facing ALB (public Internet reachable). Other options: internal for internal-only.
  - Important: these annotations are meaningful only if the relevant Ingress controller is installed and has permission to reconcile Ingress resources.

- spec:
  - Ingress spec block with routing rules.

- rules:
  - List of host-based rules.

- - host: www.mybookreviewapp.com
  - Hostname to match on incoming HTTP Host header. The Ingress routes for this host will be applied when requests arrive with that Host header.
  - For public access, in Route 53 (or your DNS), you point the domain to the ALB DNS name created by the controller (or use an alias record). The ALB will receive traffic for that host.

- http:
    paths:
    - path: /api 
      pathType: Prefix
      backend:
        service:
          name: backend-service
          port:
            number: 80
    - path: /
      pathType: Prefix
      backend:
        service:
          name: frontend-service
          port:
            number: 80
  - These are path-based routing rules:
    First it will validate the request and Host and headers etc..Then 
    Ingress will checks for paths first . When ever it will see /api or by default it will starts the backend by using prefix /api in the host URL.
    If there is /api, it will route the traffic to backend service otherwise frontend service.

    So, When ever it will selects the BE service , It will route to the port : 80 where backend service is listening and The service listening actively looks for requests and then it will forward to the backend-container port : 8080 .
    Similar for frontend .

    Summary:
    =========
    Ingress sees incoming HTTP request and uses Host + path rules.
    If the path starts with /api it routes to backend-service; otherwise it routes to frontend-service.
    The Ingress forwards to the Service on the Service.port (80 in your manifest).
    The Service then forwards to one of the backend Pod IPs on the Service.targetPort (8080), where the container must be listening.
    The same pattern applies for the frontend-service (service port 80 → pod container port 80).
    Ingress vs Ingress controller:
    The Ingress resource is just the rule. An Ingress controller (nginx, ALB controller, Traefik, etc.) actually implements the routing. Behavior like ordering, exact matching, or whether the controller targets NodePorts or Pod IPs is controller-specific.
    Host header matters:
    The rule is applied only when the Host header matches the Ingress host (www.mybookreviewapp.com). If Host doesn’t match, another rule may 
-----------------------------------------
Accessing the application (step-by-step user journey)
-----------------------------------------
1) DNS: Create DNS A record or alias www.mybookreviewapp.com that points to the ALB's DNS name (the ALB is created by the ALB ingress controller).For AWS, Route53 alias record is common.
2) HTTP request: User's browser sends request to ALB.
3) Ingress routing: ALB routes /api traffic to backend-service and / (root) to frontend-service.
4) Service to Pod: Service forwards to a Pod chosen by kube-proxy.
5) Pod responds: Backend or frontend returns content; ALB sends response back to client.

Example URL mapping:
- GET https://www.mybookreviewapp.com/ -> routes to frontend-service -> nginx serves static website (or proxy to a built app)
- GET https://www.mybookreviewapp.com/api/books -> routes to backend-service -> hello-app responds (since it's sample, adapt to actual backend).

-----------------------------------------
Notes, common pitfalls, and improvements
-----------------------------------------
1) Backend declared as "Internal only" but Ingress exposes /api externally:
   - With the Ingress configured as internet-facing (alb.ingress.kubernetes.io/scheme: internet-facing), /api becomes externally reachable. If you truly want backend internal-only, either:
     - Remove the /api path from public Ingress and have frontend call backend via cluster DNS, or
     - Use ALB annotation to restrict access, or
     - Use an internal ALB (scheme: internal) and a separate public frontend.

2) Env var BACKEND_URL in nginx image:
   - Static nginx won't read this. For environment-driven configuration, use a build step that injects the URL into a JS file at Pod startup, or use a small entrypoint script that templates config files.

3) Add liveness/readiness probes:
   - Example readinessProbe: httpGet path /health on port 8080. This ensures Service endpoints only include Pods ready to serve traffic.

4) Add resource requests/limits for frontend:
   - Frontend currently has none. Add requests/limits similar to backend to help scheduler.

5) Use TLS:
   - Add spec.tls in Ingress and a TLS secret, or let ALB handle TLS with certificates via ACM and proper annotations.

6) Autoscaling:
   - Consider HorizontalPodAutoscaler (HPA) based on CPU or custom metrics for frontend & backend.

7) Observability:
   - Add metrics, logging (stackdriver, prometheus), distributed tracing.

8) Security:
   - Use NetworkPolicy to restrict access.
   - Use RBAC & service accounts with least privilege.
   - Use Secrets for sensitive config—not environment variables in some cases—especially for DB credentials.

9) Readiness and deployments:
   - Default Deployment strategy is RollingUpdate. You can tune maxSurge and maxUnavailable.

10) Pod identity and DNS:
   - Services are accessible via short name (backend-service) only within same namespace. For cross-namespace access use fully qualified domain names (FQDN).

11) Namespaces:
   - These manifests assume the default namespace. In production use dedicated namespaces to isolate resources.

12) Health checks for ALB:
   - ALB will configure target group health checks. Ensure your backend responds to health check path and port.

-----------------------------------------
Quick glossary (terms used above)
-----------------------------------------
- Pod: The smallest deployable unit; can contain one or more containers sharing network and storage.
- Deployment: Controller for ReplicaSets and rolling updates.
- ReplicaSet: Ensures a set of identical Pods are running.
- Service: Stable network endpoint for a set of Pods.
- ClusterIP: Internal-only Service type.
- Ingress: HTTP(S) routing rules for external access to Services.
- Ingress Controller: The component that turns Ingress resources into concrete load balancer / proxy behavior (ALB controller, nginx, etc.).
- kube-proxy: Handles correspondence between Service IPs and Pod endpoints.
- CoreDNS: DNS service inside the cluster for service discovery.
- ALB: AWS Application Load Balancer (when using AWS Load Balancer Controller).
-----------------------------------------
Concise end-to-end summary
-----------------------------------------
- Deployment(book-backend) runs two backend Pods (containers listening on 8080).
- Service(backend-service) gives a stable name and port 80 inside cluster, forwarding to Pods:8080.
- Deployment(book-frontend) runs two nginx Pods (listening on 80). The env var points to backend service name but nginx won't use it unless you wire it in.
- Service(frontend-service) exposes nginx Pods on ClusterIP:80.
- Ingress(book-app-ingress) creates host/path-based rules that an Ingress controller (here configured for ALB) will use to create an external load balancer and route:
  - /api -> backend-service:80
  - /    -> frontend-service:80 
- User requests go: Browser -> DNS -> ALB -> Ingress controller -> Service -> Pod -> Container -> response back.
===============================================================================================================================================

# ---------------------------------------------------------------------
# Production-style manifests for the Book app
# - Adds Namespace, ConfigMap, Secrets placeholders, ServiceAccounts, RBAC Role/Binding
# - Adds liveness/readiness probes, resources, imagePullSecrets, PVC, NetworkPolicy, HPA
# - Does NOT change original images/ports/selectors; augments the YAML for production.
# - Replace placeholders (secrets, TLS certs, registry creds) with real values in your environment.
# ---------------------------------------------------------------------
New KVPs added (short explanations)

Namespace (kind: Namespace)

Why added: isolates the app in its own namespace (book-app). All resources above are created inside this namespace to separate from other clusters/workloads.
ConfigMap (frontend-config, backend-config) 

Why: store non-sensitive configuration (like BACKEND_URL for runtime templating or log level) so you don't hardcode values in images. ConfigMaps can be mounted as files or injected via envFrom.
Secret (db-credentials)

Why: store sensitive values (DB credentials) securely. Use Secret type Opaque and provide values via stringData or data (base64). In production avoid hardcoding; use automation or external secret managers.
Secret (regcred)

Why: imagePullSecrets allow kubelet/container runtime to authenticate to private registries. Referenced by imagePullSecrets in Pod spec or attached to ServiceAccount.
ServiceAccount (book-backend-sa, book-frontend-sa)

Why: run pods with a dedicated service account for least privilege and to attach imagePullSecrets. Use ServiceAccount to bind RBAC roles.
Role & RoleBinding (config-reader + bind-config-reader)

Why: grant the ServiceAccounts permission to read ConfigMaps/Secrets if your app fetches them via the Kubernetes API (not needed if you use envFrom/volume mounts, but useful for some apps). Scope is namespace-local.
PersistentVolumeClaim (backend-pvc)

Why: request durable storage for backend data (logs, DB files, etc.). PVC binds to a PV or dynamically provisioned storage class.
serviceAccountName (in Deployment spec)

Why: ensures the pod runs with the given ServiceAccount and inherits imagePullSecrets and RBAC permissions.
imagePullSecrets (in Deployment spec & ServiceAccount)

Why: reference registry credentials so kubelet can pull private images.
readinessProbe (httpGet path /healthz)

Why: controls when a Pod is marked Ready and can receive traffic. Ensures Service endpoints only include healthy pods.
livenessProbe (httpGet path /healthz)

Why: Kubernetes will restart the container if the liveness check fails; protects from stuck processes.
volumeMounts + volumes (persistentVolumeClaim)

Why: mount PVC into container to provide persistent storage.
securityContext (runAsNonRoot / runAsUser)

Why: restrict privileges inside the container and enforce non-root processes for security.
envFrom (configMapRef and secretRef)

Why: inject ConfigMap and Secret values into container environment without hardcoding them in YAML.
PodDisruptionBudget (backend-pdb and frontend-pdb)

Why: ensures at least a minimum number of pods remain available during voluntary disruptions (drains, upgrades).
NetworkPolicy (allow-frontend-to-backend)

Why: restrict network traffic to only allowed sources (here only frontend pods can connect to backend on 8080). Without NetworkPolicy, pods can talk to each other freely.
HorizontalPodAutoscaler (backend-hpa)

Why: autoscale backend deployment between min and max replicas based on CPU (or other metrics). Requires metrics-server or an external metrics provider.
Ingress.spec.tls and secretName

Why: enable TLS termination for the host with a referenced secret (created by cert-manager or created manually). In production always serve over HTTPS.
resources.requests/limits for frontend

Why: same rationale as backend — give scheduler accurate placement data and prevent noisy neighbor issues.
---
# 0) Namespace
apiVersion: v1 
kind: Namespace
metadata:
  name: book-app
  labels:
    name: book-app
    environment: production
A Namespace is a logical container: most Kubernetes resources (Pods, Deployments, Services, ConfigMaps, Secrets, PVCs, RoleBindings, etc.) live “inside” a namespace. When you create those resources with namespace: book-app (or while your kubectl context is set to that namespace), they are grouped there.
-----
# 1) ConfigMap for frontend runtime configuration (can be referenced by envFrom)
apiVersion: v1
kind: ConfigMap
metadata:
  name: frontend-config 
  namespace: book-app 
data:
  # You can add additional runtime keys here. Use this rather than baking values into images.
  BACKEND_URL: "http://backend-service"         # used by frontend apps that read env at runtime
  APP_NAME: "book-review-app"

---
# 2) Placeholder Secret for image registry credentials (create real secret per your registry)
# Note: Recommended to create with `kubectl create secret docker-registry ...` or cloud provider integration.
apiVersion: v1
kind: Secret
metadata:
  name: regcred
  namespace: book-app 
type: kubernetes.io/dockerconfigjson
data:
  # Replace the value below by the base64 of a valid .docker/config.json content or create via kubectl
  .dockerconfigjson: eyJhdXRocyI6IHt9fQ==

--> k8s automaticalls manages their acess via env var at runtime or mounted files in pod .To acess these values , we can give the secret name in other yaml files. e file anedhi manam cluster lo kanu valut lo store chestham secret ga , k8s automatic ga acess chesthadhi vatini , manam just name isthey saripodhi , no need to give the path.

---
# 3) Placeholder TLS Secret for Ingress (replace with cert-manager / ACM / real cert)
apiVersion: v1
kind: Secret
metadata:
  name: mybook-tls
  namespace: book-app
type: kubernetes.io/tls
data:
  # Replace with base64 encoded tls.crt and tls.key or provision via cert-manager
  tls.crt: LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCg==
  tls.key: LS0tLS1CRUdJTiBSU0EgUFJJVkFURSBLRVktLS0tLQo=

---
# 4) ServiceAccounts for frontend and backend (use for attaching imagePullSecrets, RBAC, IRSA, etc)
apiVersion: v1
kind: ServiceAccount
metadata:
  name: book-backend-sa 
  namespace: book-app
imagePullSecrets:
  - name: regcred

---
apiVersion: v1
kind: ServiceAccount
metadata:
  name: book-frontend-sa
  namespace: book-app 
imagePullSecrets:
  - name: regcred 

it is about all security and access control. idhi enty ante manam koni rules rastham service account lo like vitilo ney pull cheskovali , e cluster ey access cheyali ani ..
So, manam aa service accout anedhi pod ki attach chestham anamata , So, example ga .. 4 pods lo manam 3 pods ki icham , inko daniki ivvaledhu ..one pod will fail in deployment anamata.
---
# 5) RBAC Role: allow reading ConfigMaps/Secrets/Services/Endpoints (namespace-scoped)
#    Bind this Role to the service accounts so pods can read their config (optional and scoped)
section1 : imagine - ikkada rules ani define chestham like verbs, resources, apigroups 
apiVersion: rbac.authorization.k8s.io/v1 
kind: Role 
metadata:
  name: app-config-reader
  namespace: book-app
rules:
  - apiGroups: [""]
    resources: ["configmaps", "secrets", "services", "endpoints"]
    verbs: ["get", "list", "watch"]

---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding 
metadata:
  name: bind-app-config-reader
  namespace: book-app
subjects:
  - kind: ServiceAccount or users 
    name: book-backend-sa
    namespace: book-app
  - kind: ServiceAccount
    name: book-frontend-sa
    namespace: book-app
roleRef:(for binding role with SA) 
  kind: Role or clusterRole 
  name: app-config-reader
  apiGroup: rbac.authorization.k8s.io

Role: We will define the rules for objects like pods, configmaps ,secrets,services etc.. 
aa role anedhi service account ki attach cheyali anamata . So indirect ga manam pod ki serviceaccount name attach chestham ..instead of role and rules . So, role lo rules unavi ani manam service account ki attch cheyali ante ..manam rolebinding use chestham.

So, Role: rules unatay
rolebinding lo : two main concepts : okati - service account or any user ki attach cheyali aa?
rendu - Role anedhi service account or user ki binding  chesthundi using role name 

Certainly! What I explained was that 'RoleBinding' is where the binding actually happens. The 'subjects' section defines who gets the access, like users or service accounts, and the 'roleRef' specifies which 'Role' or 'ClusterRole' is being bound. These two elements together complete the binding process.

------------------------------------
# 6) PersistentVolumeClaim for backend persistent data (will be bound to a StorageClass)
apiVersion: v1
kind: PersistentVolumeClaim 
metadata:
  name: backend-data-pvc
  namespace: book-app
spec:
  accessModes:
    - ReadWriteOnce 
  resources:
    requests:
      storage: 5Gi
  # Uncomment and set if you have a specific StorageClass
  # storageClassName: gp2

  - creating pvc 
  - reading and writing access to the volume
  - entha storage kavali oo chepadam 

   how 'Kind: PersistentVolumeClaim' is used to create a PVC, and 'namespace' specifies the context. 'Access Modes' include 'ReadWriteOnce', allowing one node to read and write, 'ReadOnlyMany', for multiple nodes to read only, and 'ReadWriteMany', for multiple nodes to do both. 'Resources' 'storage' requests a specific amount, like 5Gi. Also, we discussed how exceeding this limit can cause errors. Is that correct? 

---
# 7) Backend Deployment (augmented with ServiceAccount, probes, resources, PVC mount)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: book-backend
  namespace: book-app
  labels:
    app: book-backend
    tier: backend
spec:
  replicas: 2
  selector:
    matchLabels:
      app: book-backend
  template:
    metadata:
      labels:
        app: book-backend
    spec:
      serviceAccountName: book-backend-sa
      imagePullSecrets:
        - name: regcred --> Store in k8s secrets - so it will automatically fecth at run time. 
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
        fsGroup: 2000
      containers:
      - name: backend-container
        image: gcr.io/google-samples/hello-app:1.0
        ports:
        - containerPort: 8080
        livenessProbe:
          httpGet:
            path: /healthz
            port: 8080
          initialDelaySeconds: 10  -> after container start , it will check its status after 10sec
          periodSeconds: 10 --> after 10 sec , it will check every time .
          timeoutSeconds: 3  --> oka single probe complete cheydaniki tiskuna time . so it should respons with in 3 seconds . otherwise it will treat as fail.
          failureThreshold: 3 --> 3 times fail iyna tarbatha, pod will crash and it will stop to resatrt.
        readinessProbe:
          httpGet:
            path: /healthz
            port: 8080
          initialDelaySeconds: 5
          periodSeconds: 10
          timeoutSeconds: 3
        resources:
          requests:
            cpu: "250m"
            memory: "512Mi"
          limits:
            cpu: "500m"
            memory: "1Gi"
        volumeMounts:
          - name: backend-storage
            mountPath: /data      # application should use this path for persistent data if necessary
      volumes:
        - name: backend-storage
          persistentVolumeClaim:
            claimName: backend-data-pvc
===================
Your understanding of the Backend Deployment YAML is very solid! You correctly identified the hierarchy: Deployment Metadata → Spec (Replicas/Selector) → Pod Template → Container Details → Volumes.
Here is the structured breakdown in English, following your explanation flow, perfect for notes or interview preparation.
Kubernetes Backend Deployment Breakdown
Deployment Metadata
Kind: We define this as a Deployment. Its job is to manage the lifecycle of Pods.
Name & Namespace: The deployment is named book-backend and resides in the book-app namespace. This keeps our resources organized and isolated.
Labels: We apply labels like app: book-backend. These act as "tags" so other components (like Services) can find these Pods later.
Deployment Specification (The "Plan")
Replicas: Set to 2. This ensures high availability. If one Pod crashes, Kubernetes automatically starts another to maintain the count of two.
Selector (matchLabels): This is the "glue." The Deployment uses this to know which Pods it is responsible for. It looks for Pods with the label app: book-backend.
Pod Template (The "Blueprints")
The template section describes what every Pod created by this deployment should look like.
ServiceAccountName: This attaches a specific identity to the Pod. It allows the Pod to have specific permissions (via Roles/RoleBindings) to interact with the Kubernetes API.
ImagePullSecrets: These are credentials (like a username/password) used to pull the container image from a private registry (like Docker Hub or GitHub Container Registry).
SecurityContext: (As per your doubt) This defines security settings. It can set the User ID that runs the process, prevent the container from running as root, or manage file permissions.
4. Container Specification
Image & Port: We pull the hello-app image and expose port 8080 where the application is listening.
Probes:
LivenessProbe: Checks if the app is still alive. If /healthz fails, Kubernetes restarts the container.
ReadinessProbe: Checks if the app is ready to handle traffic. If this fails, the Pod is removed from the Service's load balancer until it recovers.
Resources: * Requests: The minimum CPU/Memory the container is guaranteed to get.
Limits: The maximum CPU/Memory the container is allowed to consume to prevent it from crashing the entire Node.
5. Volumes & Storage
Volumes: This is the storage definition for the Pod.
PersistentVolumeClaim (PVC): Instead of using temporary storage that disappears when a Pod restarts, we use a persistentVolumeClaim. By referencing the name backend-data-pvc, the Pod "claims" the specific storage amount and type we defined earlier in the PVC section.
The Logical Flow (Interview Summary)
The Deployment creates a ReplicaSet.
The ReplicaSet ensures 2 replicas are always running.
Each Pod is created using the Template, which includes the Container (image, ports, probes) and Volumes.
The Service Account gives the Pod permission to act, and Resources ensure it doesn't over-consume memory.
Labels and Selectors keep everything connected so traffic can reach the app.
Would you like me to clarify the specific seconds/timing parameters in the Liveness/Readiness probes now?

---
# 8) Backend Service (ClusterIP, unchanged semantics but explicitly namespaced)
apiVersion: v1
kind: Service
metadata:
  name: backend-service
  namespace: book-app
  labels:
    app: book-backend
spec:
  selector:
    app: book-backend
  ports:
    - protocol: TCP
      port: 80         # Service front-door (clients inside cluster call this port)
      targetPort: 8080 # forwarded to container port where backend listens

---
# 9) Frontend Deployment (augmented: ServiceAccount, envFrom ConfigMap, probes, resources)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: book-frontend
  namespace: book-app
  labels:
    app: book-frontend
spec:
  replicas: 2
  selector:
    matchLabels:
      app: book-frontend
  template:
    metadata:
      labels:
        app: book-frontend
    spec:
      serviceAccountName: book-frontend-sa
      imagePullSecrets:
        - name: regcred
      securityContext:
        runAsNonRoot: true
        runAsUser: 1001
        fsGroup: 2000
      containers:
      - name: frontend-container
        image: nginx:stable-alpine
        ports:
        - containerPort: 80
        envFrom:
          - configMapRef:
              name: frontend-config
        # keep original explicit env for clarity (the value will come from configmap as well)
        env:
        - name: BACKEND_URL
          value: "http://backend-service"
        livenessProbe:
          httpGet:
            path: /
            port: 80
          initialDelaySeconds: 10
          periodSeconds: 10
          timeoutSeconds: 3
          failureThreshold: 3
        readinessProbe:
          httpGet:
            path: /
            port: 80
          initialDelaySeconds: 5
          periodSeconds: 5
          timeoutSeconds: 2
          failureThreshold: 3
        resources:
          requests:
            cpu: "100m"
            memory: "128Mi"
          limits:
            cpu: "250m"
            memory: "256Mi"

---
# 10) Frontend Service (ClusterIP)
apiVersion: v1
kind: Service
metadata:
  name: frontend-service
  namespace: book-app
  labels:
    app: book-frontend
spec:
  selector:
    app: book-frontend
  ports:
    - protocol: TCP
      port: 80
      targetPort: 80

---
# 11) Ingress (with TLS example). Note: your cluster must have the appropriate Ingress controller (ALB controller here).
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: book-app-ingress
  namespace: book-app
  annotations:
    kubernetes.io/ingress.class: alb 
    alb.ingress.kubernetes.io/scheme: internet-facing
    # Optional: alb.ingress.kubernetes.io/listen-ports: '[{"HTTP":80},{"HTTPS":443}]'
    # Optional: TLS certificates with AWS ACM can be referenced via ALB annotations (controller docs).
spec:
  tls:
    - hosts:
        - www.mybookreviewapp.com
      secretName: mybook-tls    # replace with cert-manager or cloud-provisioned TLS
  rules:
    - host: www.mybookreviewapp.com
      http:
        paths:
        - path: /api
          pathType: Prefix
          backend:
            service:
              name: backend-service
              port:
                number: 80
        - path: /
          pathType: Prefix
          backend:
            service:
              name: frontend-service
              port:
                number: 80

Definition:
Kubernetes Ingress is an API object that manages external access to the services in a cluster, typically HTTP/HTTPS. It acts as a Smart Router or a Reverse Proxy that sits in front of your services.  
Key Components Explained:
Annotations: These are "Metadata" instructions for the Ingress Controller (like Nginx or ALB). They define specific behaviors like:
kubernetes.io/ingress.class: Tells which controller should handle this Ingress.
nginx.ingress.kubernetes.io/rewrite-target: Used to redirect paths.  
alb.ingress.kubernetes.io/scheme: Specifies if the load balancer is internal or internet-facing.  
TLS (Transport Layer Security):
Hosts: The domain names (e.g., api.example.com).
SecretName: This refers to a Kubernetes Secret containing your SSL certificate and private key. It ensures your site runs on HTTPS.
Rules & Paths:
This is the core logic. You define that if a request comes for /api, it should go to the Backend Service. If it comes for /, it should go to the Frontend Service.
It maps the incoming URL path to a specific Service Name and Port.
Why use Ingress instead of LoadBalancer Service?
Cost Efficiency: Instead of creating multiple cloud load balancers (one for each service), you can use one Ingress with a single Load Balancer to route to multiple services.
Path-based Routing: You can easily route traffic based on URL paths (e.g., /users -> user-service, /orders -> order-service).

===
---
# 12) Horizontal Pod Autoscaler examples (optional; requires metrics-server)
apiVersion: autoscaling/v2 
kind: HorizontalPodAutoscaler
metadata: 
  name: backend-hpa
  namespace: book-app
spec:
  scaleTargetRef: 
    apiVersion: apps/v1
    kind: Deployment
    name: book-backend
  minReplicas: 2
  maxReplicas: 10
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 60
-----
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: frontend-hpa
  namespace: book-app
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: book-frontend
  minReplicas: 2
  maxReplicas: 6
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 50

manam pod lo just replicaset 2 istham but 2 kana ..load akuva avthey pod crash avthundi . So, hpa use chestham automatic ga scla avthundi anamata.

Scaling apudu avvali anesi ..manam metrics raskuntam .

---
# 13) NetworkPolicy example (restrict traffic so only nginx/ingress and frontend can talk to backend)
#   Requires a CNI that supports NetworkPolicy (Calico/Cilium/etc.)
apiVersion: networking.k8s.io/v1 
kind: NetworkPolicy
metadata:
  name: backend-allow-from-frontend-and-ingress
  namespace: book-app
spec: 
  podSelector:
    matchLabels:
      app: book-backend 
  policyTypes:
    - Ingress
    - Egress
  ingress:
    - from:
        - podSelector:
            matchLabels:
              app: book-frontend
        - namespaceSelector:          # allow ingress controller namespace (commonly 'kube-system' or 'ingress-nginx')
            matchLabels:
              # change this selector to match your ingress controller namespace labels if needed
              name: kube-system
      ports:
        - protocol: TCP
          port: 8080
  egress:
    - to:
        - podSelector:
            matchLabels:
              app: book-frontend
      ports:
        - protocol: TCP
          port: 80

Sure, for interview purposes, here is the explanation in English.
This YAML file defines a Kubernetes NetworkPolicy.

Key Components and Interview Points:
Objective: The primary goal is to secure book-backend Pods within the book-app namespace by controlling both Ingress and Egress traffic.

Pod Selector: The podSelector (app: book-backend) ensures that these rules only apply to the targeted pods.

Policy Types: By specifying Ingress and Egress, we're enforcing comprehensive traffic control.
Ingress Rules:
Source: It allows traffic from pods with app: book-frontend label, as well as from the kube-system namespace, which is typical for ingress controllers.
Port: Ingress is restricted to TCP 8080.
Egress Rules:
Destination: Egress traffic is permitted towards the book-frontend pods.
Port: Egress is limited to TCP 80.
In essence, this policy creates a secure boundary, ensuring that backend pods communicate only with authorized sources and destinations. 

 