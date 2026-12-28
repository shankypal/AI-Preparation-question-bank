# Cloud and infrastructure for generative AI

112 answered questions · 28 topics · 5 reference deployments · 2 Dockerfiles

For a 45-minute interview, choose a deployment and draw its request and recovery paths. Spend ten minutes explaining the bottleneck, ten on configuration, fifteen diagnosing an incident and ten defending a scaling or cost decision. Score the candidate on explicit assumptions, measurable signals, safe recovery and trade-offs.

All capacity figures and dollar amounts are illustrative interview inputs. Benchmark the actual model, workload and failure domains. The lab runs a deterministic retrieval and decision policy with a small HTTP model stand-in. It exercises infrastructure and failure behavior without calling a paid model. Cloud account permissions, hosted CI, GPU performance and live Kubernetes deployment are outside the local tests.

## Chapter index

1. [Docker](#topic1)
2. [Kubernetes](#topic2)
3. [Container orchestration](#topic3)
4. [Microservices](#topic4)
5. [API gateways](#topic5)
6. [Load balancing](#topic6)
7. [Horizontal and vertical scaling](#topic7)
8. [GPU infrastructure](#topic8)
9. [CPU versus GPU inference](#topic9)
10. [Model serving](#topic10)
11. [AWS Bedrock](#topic11)
12. [AWS SageMaker](#topic12)
13. [Azure AI Foundry](#topic13)
14. [Google Vertex AI](#topic14)
15. [Object storage](#topic15)
16. [Redis](#topic16)
17. [Kafka](#topic17)
18. [RabbitMQ](#topic18)
19. [CI/CD](#topic19)
20. [GitHub Actions](#topic20)
21. [Terraform](#topic21)
22. [Secrets management](#topic22)
23. [Cloud monitoring](#topic23)
24. [Distributed systems](#topic24)
25. [High availability](#topic25)
26. [Disaster recovery](#topic26)
27. [Autoscaling](#topic27)
28. [Cost optimization](#topic28)

## Deployment design reviews

### 1. FastAPI service

```mermaid
flowchart LR
    A["Web app"]
    B["TLS gateway"]
    C["API replicas"]
    D["Model adapter"]
    E["Event outbox"]
    F["Usage worker"]
    A --> B --> C --> D
    C --> E --> F
```

**Request and data flow**

An authenticated client posts a question to a versioned route. The gateway validates the access token and request size. A stateless FastAPI replica resolves tenant access, checks the token budget and calls an approved model adapter through a pooled HTTP client. Commit terminal usage events to an outbox for independent accounting.

**Capacity exercise**

At 80 requests/s with 2.5 seconds mean duration, expect about 200 in flight in steady state. If tests show 40 safe concurrent requests per pod, five busy pods are the minimum. Seven allow two unavailable pods at that load. Size upstream provider quota separately.

**Cloud placement and alternatives**

On AWS, use a managed load balancer before ECS Fargate for a small stateless service or EKS for mixed CPU and GPU workloads. Put replicas in private subnets and use a scoped workload role for Bedrock. The local model service is an HTTP contract fixture.

**Failure drill**

Force the model to return an error. Expect a bounded 503 from the question route while the process health check remains responsive. Cancel a long request during rollout and verify that requests drain within the termination budget.

**Lab files** · api.py · Dockerfile · compose.yaml · k8s/lab.yaml

[Docker builds](https://docs.docker.com/build/building/best-practices/) · [Kubernetes probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) · [FastAPI containers](https://fastapi.tiangolo.com/deployment/docker/) · [GitHub Actions OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect)

### 2. Retrieval-augmented generation

```mermaid
flowchart LR
    A["Employee"]
    B["Policy gateway"]
    C["Hybrid retriever"]
    D["Grounded answer"]
    E["Ingestion queue"]
    F["Index builder"]
    A --> B --> C --> D
    E --> F --> C
```

**Request and data flow**

Use a separate write path from object storage through scan, parse, chunk and embedding workers to a versioned index. A read request carries verified tenant and group scope. Apply permissions in retrieval, recheck source revisions and include only authorized evidence in generation. Return source IDs or abstain on weak evidence.

**Capacity exercise**

At 15 uploads/s and 20 chunks per upload, the indexer must absorb 300 chunks/s. Six workers at 50 chunks/s leave no headroom. Nine at 70% utilization supply 315 chunks/s. Reserve a priority lane for deletes and permission revocations.

**Cloud placement and alternatives**

On Azure, combine Blob Storage, a queue, containerized index workers, Azure AI Search and a Microsoft Foundry model deployment. Use separate managed identities for ingestion and querying. On AWS, S3, SQS, OpenSearch and Bedrock fill comparable roles with different filtering and quota semantics.

**Failure drill**

Invalidate one document while keeping a cached result. Ensure the gateway checks its current ACL before any model call or citation display. If the index is stale, suppress the passage and investigate consumer lag and tombstone propagation.

**Lab files** · api.py · model.py · terraform/main.tf

[Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) · [S3 versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html) · [Terraform AWS SQS resource](https://registry.terraform.io/providers/hashicorp/aws/6.20.0/docs/resources/sqs_queue) · [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry)

### 3. MCP server

```mermaid
flowchart LR
    A["Host client"]
    B["Protected ingress"]
    C["MCP server"]
    D["Tool adapter"]
    E["Approval queue"]
    F["Receipt ledger"]
    A --> B --> C --> D
    C --> E --> F
```

**Request and data flow**

The host manages an MCP client. For MCP 2026-07-28, send version and client capabilities per request. The host can call server/discover before tool discovery. Only the legacy 2025-11-25 path uses initialize followed by notifications/initialized. [Profile rules](https://modelcontextprotocol.io/specification/latest/basic/lifecycle) A remote server verifies each protected request, validates arguments and delegates a scoped read. A business approval and receipt path is required for sensitive writes. That path is an application choice. The included container runs a local read-only stdio server.

**Capacity exercise**

A vendor allows 600 reads/minute. At 30 incoming calls/s with half targeting that vendor, demand is 15/s against 10/s sustained. Over 120 seconds an unbounded queue accumulates 600 calls. Use bounded admission, deadlines and a vendor-specific limiter.

**Cloud placement and alternatives**

Deploy a remote Streamable HTTP implementation behind an ingress that supports the negotiated MCP transport. Validate authorized origins and tokens for the MCP resource. Keep downstream credentials separate. If the chosen protocol and SDK retain session state, provide compatible routing and recovery. A stdio container instead communicates via the parent process with no exposed web port.

**Failure drill**

Change a tool definition in staging and confirm the host requires review. Simulate an ambiguous downstream write and reconcile by business operation ID. Neither a JSON-RPC request ID nor a session identifier proves authorization or guarantees deduplication.

**Lab files** · mcp_service.py · Dockerfile.mcp

[MCP transports](https://modelcontextprotocol.io/specification/latest/basic/transports) · [MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization) · [Gateway API](https://gateway-api.sigs.k8s.io/docs/concepts/api-overview/)

### 4. Durable AI agent

```mermaid
flowchart LR
    A["User task"]
    B["Run controller"]
    C["State store"]
    D["Approval desk"]
    E["Work queue"]
    F["Agent workers"]
    A --> B --> C --> D
    C --> E --> F
```

**Request and data flow**

Persist a task, owner, budget and outbox event before returning an operation ID. Workers retrieve evidence, select a bounded action, recheck permissions, persist a receipt and acknowledge the queue. Suspend sensitive operations for independent approval. Store long waits in durable state instead of keeping processes active.

**Capacity exercise**

At 12 tasks/s with four activities each and two seconds per activity, expect 96 busy activity slots. Targeting 75% utilization requires 128 slots. Limit global attempts across descendants. A model quota or connector limit may cap useful parallelism first.

**Cloud placement and alternatives**

On Google Cloud use Cloud Run for intake, Pub/Sub for delivery and a durable database for run state. Use authenticated push delivery or a suitable continuously running worker for pull loops. On Kubernetes the lab uses Redis Streams with a single consumer group and a deterministic read-only decision policy.

**Failure drill**

Stop a worker after delivery and before acknowledgment. Another worker must reclaim the pending entry after the idle threshold. Verify one stored result per logical job. For external effects add a downstream idempotency key and reconciliation. A Redis transaction cannot make an external API call atomic.

**Lab files** · worker.py · api.py · compose.yaml · k8s/lab.yaml

[AWS transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) · [Redis eviction](https://redis.io/docs/latest/develop/reference/eviction/) · [AWS retries and jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [Vertex AI online inference](https://cloud.google.com/vertex-ai/docs/predictions/get-online-predictions)

### 5. GPU model inference

```mermaid
flowchart LR
    A["Chat clients"]
    B["Quota gate"]
    C["Model router"]
    D["GPU replicas"]
    E["Batch queue"]
    F["Capacity planner"]
    A --> B --> C --> D
    E --> F --> C
```

**Request and data flow**

Validate model entitlement and token limits at the gateway. Route to a warm compatible revision. The serving engine handles prefill, active sequence batching and decoding. Export queue delay and cache pressure. Use a separate batch priority and track request cancellation until memory is released.

**Capacity exercise**

At 50 requests/s with 180 tokens generated per request, demand is 9,000 decode tokens/s. At 1,500 measured tokens/s per replica and 75% target utilization, eight replicas meet demand before redundancy. Check simultaneous prefill and KV capacity. For three equal zones deploy four per zone to retain eight after a zone loss.

**Cloud placement and alternatives**

Use GPU-enabled EKS, AKS or GKE nodes with a compatible device plugin, a reviewed vLLM image and pre-staged weights. A managed endpoint reduces fleet management. Select by measured quality, tail latency, memory fit and cost at realistic utilization.

**Failure drill**

Remove a warm replica in staging. Watch first-token delay, queue age and KV allocation while the replacement loads. If warm-up exceeds the burst duration, retain headroom and reject excess requests early. Verify cache separation by model and adapter revision.

**Lab files** · k8s/gpu-template.yaml · model.py

[GPU scheduling](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/) · [vLLM serving](https://docs.vllm.ai/en/stable/deployment/docker/) · [vLLM metrics](https://docs.vllm.ai/en/latest/design/metrics/) · [NVIDIA device plugin](https://github.com/NVIDIA/k8s-device-plugin)

## Interview rounds

<a id="topic1"></a>

## 1. Docker

### 1.1 · Architecture

**Why separate application code, dependencies and model weights?**

Dependencies change less often than code. Copy a lock file first and build wheels in a separate stage. Keep large weights in an immutable artifact store or a prewarmed volume so code releases do not redistribute the model. A bundled model can simplify an offline appliance at the cost of larger rollouts.

### 1.2 · Implementation

**How would you package FastAPI for Kubernetes?**

Use a minimal supported base, a numeric non-root user, an exec-form command and one server process per pod as a starting point. Build once and promote the tested digest. Verify that imports, temporary files and shutdown work with a read-only root filesystem.

### 1.3 · Troubleshooting

**The image works locally but starts slowly on every new node. What do you measure?**

Split scheduling, image transfer, unpacking, weight download, deserialization and warm-up. Compare image digests and node cache hits. Pre-pull heavy layers or stage weights on local disks only after measuring which stage dominates.

### 1.4 · Advanced follow-up

**Can a small final image still leak build credentials?**

Yes. Credentials may survive in build logs, intermediate layers or exported caches. Use build secret mounts, a narrow build context and short-lived registry identities. Inspect the build history and rotate any exposed credential.

**Official references** · [Docker builds](https://docs.docker.com/build/building/best-practices/) · [FastAPI containers](https://fastapi.tiangolo.com/deployment/docker/)

<a id="topic2"></a>

## 2. Kubernetes

### 2.1 · Architecture

**What changes when a model server runs under a Deployment?**

A Deployment reconciles replicas through ReplicaSets. The scheduler places pods using resource requests and constraints. A Service gives stable discovery over ready endpoints. In-memory sessions and GPU caches disappear when a pod is replaced.

### 2.2 · Implementation

**How would you design startup, readiness and liveness probes?**

Startup protects slow initialization. Readiness decides whether new traffic should arrive. Liveness checks whether restarting the process is useful. A dependency outage should rarely trigger liveness failures on every replica. Use a bounded warm-up request before declaring a model ready.

### 2.3 · Troubleshooting

**A new GPU pod stays Pending. Where do you start?**

Read scheduling events with kubectl describe pod. Compare requested GPU resource names with node allocatable values, then inspect taints, affinity, quota, zone-bound volumes and device plugin health. If scheduled but waiting, inspect image and volume events instead.

### 2.4 · Advanced follow-up

**Why can a rollout stall with one GPU per replica?**

A surge pod needs a spare GPU. If maxUnavailable is zero and no spare exists, the old pods keep all devices. Add temporary capacity or deliberately drain a replica after checking the remaining service budget.

**Official references** · [Kubernetes probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) · [Kubernetes topology](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/)

<a id="topic3"></a>

## 3. Container orchestration

### 3.1 · Architecture

**Which controller fits an API, a nightly embedding rebuild and a node-local exporter?**

Use a Deployment for replaceable API replicas, a CronJob creating Jobs for scheduled finite work and a DaemonSet for the node exporter. Use a StatefulSet only when stable per-replica identity or storage matters. It does not implement database replication by itself.

### 3.2 · Implementation

**How would you publish a new embedding index safely?**

Build into a versioned shadow index, partition work by stable document ranges and keep a completion manifest. Verify counts, deletion replay and retrieval quality. Atomically switch the serving alias and retain the previous encoder and index together.

### 3.3 · Troubleshooting

**Why did a completed batch run twice?**

A controller retry or overlapping schedule can repeat work after a lost completion signal. Inspect job UIDs and partition receipts. Use an immutable input revision and a unique partition key. A concurrency policy alone cannot prevent all duplicate effects.

### 3.4 · Advanced follow-up

**Would you run a durable agent as a long-lived container per user?**

Usually I would persist run state and dispatch bounded activities to pooled workers. This releases resources during approval waits. A dedicated sandbox is justified for strong isolation or stateful execution, with explicit lifetime and cleanup limits.

**Official references** · [Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) · [GPU scheduling](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/)

<a id="topic4"></a>

## 4. Microservices

### 4.1 · Architecture

**Where should you split a RAG application?**

Separate ingestion, online retrieval and generation when they have distinct scaling, release or trust requirements. Keep related request logic together until a split provides measurable benefit. Each boundary adds serialization, latency and another failure mode.

### 4.2 · Implementation

**How do you publish an indexing event after a database update?**

Commit the source revision and an outbox record in one database transaction. A relay publishes the event, and the consumer deduplicates by tenant, document and revision. Mark publication only after broker acknowledgment and tolerate relay retries.

### 4.3 · Troubleshooting

**Retrieval succeeds but the end-to-end request times out. What do you inspect?**

Trace queue wait, DNS and connection setup, reranking, model prefill and response transfer. Look for serial fan-out and nested retries. Propagate one absolute deadline and skip optional work when remaining time is insufficient.

### 4.4 · Advanced follow-up

**Four mandatory services each achieve 99.9% availability. What is the theoretical combined value?**

With independent failures and no fallback, 0.999 to the fourth power is about 99.60%. Correlated outages change that estimate. Remove nonessential dependencies from the request path and validate the full user journey.

**Official references** · [AWS transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

<a id="topic5"></a>

## 5. API gateways

### 5.1 · Architecture

**What belongs at an AI gateway and what stays in the application?**

The gateway terminates TLS, checks token audience and scope, enforces payload limits, routes versions and applies coarse quotas. The application checks object access, current policy and action semantics. A valid gateway token alone cannot authorize every document.

### 5.2 · Implementation

**How would you expose a streaming route?**

Define a host and path through a Gateway and HTTPRoute on a compatible controller. Configure upstream timeouts and response buffering for that implementation. Emit sequenced events and propagate cancellation. Compare time to first byte at the gateway and upstream.

### 5.3 · Troubleshooting

**Users receive the entire answer at once. Why?**

Compare direct and proxied stream timing using a synthetic request. Inspect proxy buffering, compression, CDN behavior and client line handling. Change only the affected route and test slow clients and disconnects before rollout.

### 5.4 · Advanced follow-up

**Why use a separate policy for the MCP endpoint?**

Long-lived transport, discovery and sensitive tool calls have different costs. Apply authenticated request limits and body bounds at the edge. Let the MCP server validate the intended resource and each operation. Do not rely on a session identifier for authentication.

**Official references** · [Gateway API](https://gateway-api.sigs.k8s.io/docs/concepts/api-overview/) · [MCP transports](https://modelcontextprotocol.io/specification/latest/basic/transports) · [MCP authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization)

<a id="topic6"></a>

## 6. Load balancing

### 6.1 · Architecture

**Why can round-robin overload one inference server?**

Request counts ignore prompt length, output length, KV cache pressure and batching. A backend with two long requests can have more work than one with ten short requests. Compare queue delay and outstanding token estimates before routing.

### 6.2 · Implementation

**How do you balance cache affinity and queue depth?**

Route within the approved model and tenant pool. Prefer a replica with a matching prefix only while its predicted wait remains below the saved prefill time. Fall back to a less loaded replica and measure tail latency with and without affinity.

### 6.3 · Troubleshooting

**One pod handles most traffic behind a Kubernetes Service. Why?**

Long-lived HTTP connections can concentrate many requests on one backend. Inspect per-pod connections, HTTP/2 multiplexing and client connection pools. Evaluate request-aware L7 balancing or multiple upstream connections without interrupting active streams.

### 6.4 · Advanced follow-up

**What happens to a 90-second stream during rollout?**

Stop new admissions, allow endpoint changes to propagate and drain active work within the termination window. Support reconnect and event replay where possible. If generation cannot resume, expose an interrupted state and prevent duplicate charges.

**Official references** · [Kubernetes Services](https://kubernetes.io/docs/concepts/services-networking/service/) · [Gateway API](https://gateway-api.sigs.k8s.io/docs/concepts/api-overview/)

<a id="topic7"></a>

## 7. Horizontal and vertical scaling

### 7.1 · Architecture

**When should you scale up before scaling out?**

Scale up when a single working set cannot fit or an individual request needs more memory. Scale out when independent requests saturate an otherwise healthy replica. Tensor parallelism can span devices for a large model but adds communication overhead.

### 7.2 · Implementation

**How do you size a pool for 240 requests/s if each replica sustains 30/s?**

At a 70% target each replica contributes 21/s. Round 240 divided by 21 up to 12 replicas. Validate latency under the actual request mix and add separate failure capacity. This estimate assumes no shared bottleneck.

### 7.3 · Troubleshooting

**The HPA keeps adding pods but throughput is flat. What next?**

Inspect downstream model quotas, database pool limits, queue partition count and pending pods. A saturated shared service can make extra frontends amplify retries. Bound admission and scale the limiting stage first.

### 7.4 · Advanced follow-up

**Can vertical and horizontal autoscalers coexist?**

They can if their control signals do not fight. CPU utilization is relative to requests, so a vertical change affects the HPA denominator. Start with recommendations for resource sizes and use an independent queue or throughput signal for replicas.

**Official references** · [Scaling workloads](https://kubernetes.io/docs/concepts/workloads/autoscaling/)

<a id="topic8"></a>

## 8. GPU infrastructure

### 8.1 · Architecture

**What has to exist before a pod can use an NVIDIA GPU?**

The node needs compatible hardware, drivers, container runtime support and a device plugin exposing schedulable resources. Request the advertised resource, check labels and tolerations and verify the framework can actually run a small inference in the container.

### 8.2 · Implementation

**How much memory does a 7B model need at two bytes per weight?**

About 14 decimal GB for weights alone, roughly 13 GiB. Add KV cache, runtime workspaces, allocator overhead and temporary buffers. At 512 MiB of KV per sequence, 16 active sequences add 8 GiB before other overhead.

### 8.3 · Troubleshooting

**The scheduler assigned a GPU, but the model fails during warm-up. What do you inspect?**

Check device visibility, driver and runtime compatibility, the first failing kernel, peak allocated memory, maximum context and batch settings. Compare a tiny health inference with the full warm-up and change one variable at a time.

### 8.4 · Advanced follow-up

**How would you share accelerators among small workloads?**

Compare dedicated GPUs, hardware partitioning where supported and time-sharing. Hardware partitions impose fixed resource shapes. Time-sharing can raise utilization but offers weaker isolation. Validate tail latency, memory pressure and security requirements before pooling tenants.

**Official references** · [GPU scheduling](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/) · [NVIDIA device plugin](https://github.com/NVIDIA/k8s-device-plugin)

<a id="topic9"></a>

## 9. CPU versus GPU inference

### 9.1 · Architecture

**When is CPU inference a rational choice?**

Small classifiers, low-rate embedding jobs, edge workloads and short quantized models may meet targets on CPU. GPUs benefit dense parallel work and batching. Choose on measured latency, accepted throughput, memory fit and total cost including idle time.

### 9.2 · Implementation

**What is a fair CPU versus GPU benchmark?**

Freeze model quality criteria, precision, tokenizer, prompt distribution and output lengths. Warm both systems, sweep concurrency and record p50, p95, throughput and successful tasks per dollar. Show cold starts separately. Verify operator placement when using execution providers.

### 9.3 · Troubleshooting

**Why is a GPU slower for batch size one?**

Kernel launches, transfers and CPU tokenization may dominate a small graph. Inspect a timeline for host gaps, unsupported operations falling back to CPU and repeated memory copies. Test batching only within the user latency budget.

### 9.4 · Advanced follow-up

**A CPU host costs $0.60/h at 10 requests/s and a GPU $3/h at 100/s. Which is cheaper?**

At full useful throughput the costs per million are about $16.67 and $8.33. At a steady 5/s on dedicated hosts, costs become $33.33 and $166.67. The GPU wins the saturated test but loses at low utilization.

**Official references** · [ONNX Runtime execution providers](https://onnxruntime.ai/docs/execution-providers/)

<a id="topic10"></a>

## 10. Model serving

### 10.1 · Architecture

**What happens between receiving a prompt and returning the final token?**

A frontend validates and tokenizes input. Admission reserves capacity, prefill computes the initial attention state and the scheduler interleaves decoding across active sequences. Tokens stream back until a stop condition. Release cached blocks and record actual usage on every terminal path.

### 10.2 · Implementation

**How do you separate online and batch serving?**

Run latency-sensitive requests through bounded queues and warm replicas. Send offline jobs to a different pool or explicitly preemptible lane. Use a job manifest with resumable item IDs. Reserve minimum interactive capacity even when batch backlog is large.

### 10.3 · Troubleshooting

**Time to first token rises while token streaming speed remains stable. Why?**

Separate queue waiting from uncached prefill. Look at input lengths, prefix reuse, admission pressure and cache exhaustion. Replay the same arrival trace with different prompt buckets and chunked prefill before purchasing more GPUs.

### 10.4 · Advanced follow-up

**How do you roll back an adapter release?**

Resolve requests to a manifest containing base revision, tokenizer, chat template, adapter and runtime. Canary the full combination, isolate prefix caches by revision and drain the candidate on regression. Verify the actual served revision in traces.

**Official references** · [vLLM serving](https://docs.vllm.ai/en/stable/deployment/docker/) · [vLLM metrics](https://docs.vllm.ai/en/latest/design/metrics/)

<a id="topic11"></a>

## 11. AWS Bedrock

### 11.1 · Architecture

**When would you select Amazon Bedrock over a custom endpoint?**

Choose managed foundation model access when a supported model meets quality, residency and throughput requirements and you want less infrastructure work. Prefer a custom SageMaker AI endpoint when you need control of model artifacts, runtime behavior or GPU topology.

### 11.2 · Implementation

**How would you integrate a multi-turn support bot?**

Use a workload role with least-privilege inference permissions. Call Converse or ConverseStream for supported models through the Bedrock Runtime SDK. Send the authorized conversation context, set output bounds and map provider events into your own client contract. Persist conversation state in the application.

### 11.3 · Troubleshooting

**Bedrock throttles at a modest request rate. What do you check?**

Group throttles by model, region and inference profile. Compare both request rate and token demand with applicable quotas. Inspect retries that magnify bursts. Use bounded jittered backoff and token-aware admission. Confirm any fallback is approved for that data class.

### 11.4 · Advanced follow-up

**Can cross-region inference be enabled as a transparent reliability fix?**

Review every possible destination in the selected profile against residency and organization policy. Check regional permissions, latency and model availability. If the destination set is unsuitable, retain an approved regional path and shed excess load.

**Official references** · [Bedrock Converse](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html) · [Bedrock cross-region](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html)

<a id="topic12"></a>

## 12. AWS SageMaker

### 12.1 · Architecture

**Which SageMaker AI inference option fits each workload?**

Real-time endpoints suit sustained low-latency requests. Asynchronous inference suits queued large or slow jobs. Batch Transform fits datasets without a live endpoint. Evaluate serverless inference for compatible intermittent workloads after checking model size, hardware and cold-start constraints.

### 12.2 · Implementation

**How do you deploy a custom model container?**

Publish a reviewed image to ECR and versioned artifacts to S3. Configure the execution role, model, endpoint configuration and endpoint. For a standard custom inference container implement the expected health and invocation routes. Test artifact loading and response serialization before traffic shifting.

### 12.3 · Troubleshooting

**An endpoint reports successful deployment but produces invalid answers. Why?**

Infrastructure health does not verify prompt templates or model quality. Compare the model artifact, tokenizer, preprocessing code and request content type against a golden request. Route traffic back to the previous variant while investigating semantic regression.

### 12.4 · Advanced follow-up

**How would you choose between Bedrock and SageMaker for a private fine-tune?**

Check whether the model and customization workflow are supported in the required region. Compare data handling, export requirements, endpoint utilization and responsibility for updates. Choose custom serving when the required weights or kernels cannot be accommodated through the managed model API.

**Official references** · [SageMaker AI deployment](https://docs.aws.amazon.com/sagemaker/latest/dg/deploy-model.html)

<a id="topic13"></a>

## 13. Azure AI Foundry

### 13.1 · Architecture

**How would you explain Azure AI Foundry to a platform team?**

Microsoft documentation uses Microsoft Foundry for the newer platform. Map the actual resource and project type before selecting an SDK. The platform supports managing model access, projects and evaluation. Applications still own user authorization and data policy.

### 13.2 · Implementation

**How would you deploy an enterprise assistant on Azure?**

Use a scoped managed identity from the workload to the approved model deployment. Keep documents in Blob Storage, retrieve authorized evidence from Azure AI Search and emit redacted telemetry to Azure Monitor. Choose private connectivity where required and verify DNS from the workload network.

### 13.3 · Troubleshooting

**The application works with a developer login but fails in AKS. What do you inspect?**

Confirm which workload identity is selected, its federation binding, token audience, data-plane role and assignment scope. Compare the actual project or deployment endpoint with configuration. Separate 403 authorization failures from DNS or private network failures.

### 13.4 · Advanced follow-up

**How would you shift traffic between deployments without changing every client?**

Use an application model alias mapped to approved deployment names and endpoints. Test version-specific schemas, filters, quotas and streaming events. Canary by stable tenant cohort, then roll back the alias if safety or latency degrades.

**Official references** · [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry)

<a id="topic14"></a>

## 14. Google Vertex AI

### 14.1 · Architecture

**What is the difference between a publisher model call and a custom endpoint?**

A managed publisher model uses the supported generation interface and model identifier. A custom trained model is deployed to an endpoint with a serving contract. Match the SDK, region and payload to that contract. Google documentation also uses newer Gemini platform names for former Vertex AI offerings.

### 14.2 · Implementation

**Design an event-driven document enrichment deployment on Google Cloud.**

Write immutable inputs to Cloud Storage. Publish object-version events through Pub/Sub. A Cloud Run worker validates the event, checks a processing ledger, calls the approved model and stores the versioned result. Acknowledge only after durable completion or handoff.

### 14.3 · Troubleshooting

**A custom endpoint accepts HTTP requests but returns invalid prediction errors. What do you compare?**

Check the deployed model ID, location, content type, expected instances shape and preprocess schema. Test one minimal approved example. Distinguish an endpoint predict request from a publisher-model content generation call and inspect sanitized container logs.

### 14.4 · Advanced follow-up

**How would you reduce cold starts without hiding cost?**

Measure worker startup and model endpoint startup separately. Use minimum warm instances on the limiting tier when supported, stagger rollout warm-up and compare standby spend with the business cost of missed latency targets.

**Official references** · [Vertex AI online inference](https://cloud.google.com/vertex-ai/docs/predictions/get-online-predictions) · [Google Cloud naming changes](https://docs.cloud.google.com/gemini/platform/name-changes)

<a id="topic15"></a>

## 15. Object storage

### 15.1 · Architecture

**Why keep source documents in object storage and metadata in a database?**

Large immutable blobs are inexpensive to retain and distribute through object storage. A relational catalog supports authorization, provenance and atomic pointers to approved revisions. Use immutable object versions so the indexer reads exactly what was reviewed.

### 15.2 · Implementation

**How do you ingest a large upload without proxying bytes through FastAPI?**

Authorize the user, reserve an object key and issue a short-lived upload grant with enforced constraints. After upload verify ownership, size, checksum and actual type. Scan in quarantine before publishing a versioned processing event.

### 15.3 · Troubleshooting

**A deleted document still appears in answers. Which systems need repair?**

Trace the current catalog revision, object versions, derived chunks, cache entries, chat history and search snapshots. Apply an authoritative denial immediately, then remove eligible derived copies. In versioned storage a delete marker alone does not erase previous versions.

### 15.4 · Advanced follow-up

**A corpus contains two million 5 MB files and retains three full revisions. How much storage is that?**

Thirty decimal TB for the objects before replication, OCR, embeddings and backups. Estimate actual version churn and retrieval fees before choosing archival tiers. Keep critical restore inputs within the recovery time target.

**Official references** · [S3 versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html)

<a id="topic16"></a>

## 16. Redis

### 16.1 · Architecture

**Where does Redis belong in an AI platform?**

Use it for low-latency cache entries, atomic counters and short-lived coordination. Streams can distribute work with consumer groups. Do not assume an evictable response cache provides the durability required for a financial ledger or agent approvals.

### 16.2 · Implementation

**What belongs in a RAG cache key?**

Include tenant, principal or entitlement fingerprint, authorization epoch, normalized query, index revision, encoder, model and prompt version. Use a protected opaque key for sensitive inputs. Reauthorize current sources on a hit and expire entries on revocation.

### 16.3 · Troubleshooting

**Why did a cache outage cause a provider outage?**

A miss storm overwhelmed the model tier. Compare misses, evictions, provider concurrency and retry volume. Coalesce identical work within an authorization boundary, jitter expiration and limit concurrent rebuilds. Serve stale data only when freshness and permission rules allow it.

### 16.4 · Advanced follow-up

**How does a worker recover abandoned Redis Stream items?**

Inspect the pending entries list, reclaim entries past a safe idle threshold and deduplicate by logical job ID. Acknowledge after durable work. Choose the threshold above normal execution time or renew ownership. The lab deletes acknowledged entries only because it uses one consumer group.

**Official references** · [Redis eviction](https://redis.io/docs/latest/develop/reference/eviction/)

<a id="topic17"></a>

## 17. Kafka

### 17.1 · Architecture

**When would you choose Kafka for AI workloads?**

Choose a retained partitioned log for document changes, usage attribution or feedback that multiple independent consumers must replay. A work queue is usually simpler for one job that one worker should complete. Ordering is local to a partition.

### 17.2 · Implementation

**What partition key preserves document updates?**

Use a stable tenant and document identifier so revisions for one document reach the same partition. Include a monotonic source revision because late producers can still publish older edits. Reject stale writes at the index boundary.

### 17.3 · Troubleshooting

**Consumer lag rises after scaling from 12 workers to 24. Why?**

If the group has only 12 assigned partitions, extra consumers may remain idle. Inspect partition skew, rebalances, downstream bulk-write latency and per-record processing time. Increasing partitions changes key placement, so plan replay and ordering carefully.

### 17.4 · Advanced follow-up

**Does Kafka exactly-once processing guarantee a single vector database update?**

No. Broker transactions can coordinate Kafka records and offsets within their supported scope. An external vector database needs deterministic point IDs and a revision check or a separate effects ledger. Simulate a crash after upsert and before offset commit.

**Official references** · [Kafka design](https://kafka.apache.org/41/design/design/)

<a id="topic18"></a>

## 18. RabbitMQ

### 18.1 · Architecture

**How do acknowledgments and publisher confirms differ?**

Publisher confirms report the broker’s handling of a publish. Consumer acknowledgments signal completion of delivered work. A publisher confirm does not prove a consumer finished or that an unroutable message reached the intended queue. Monitor returns and bindings.

### 18.2 · Implementation

**How would you configure a reliable OCR queue?**

Use a durable queue with appropriate replication, persistent messages, publisher confirms and unroutable-message handling. Set bounded prefetch based on page memory. Acknowledge only after storing the result and route exhausted attempts to a reviewed dead-letter path.

### 18.3 · Troubleshooting

**Why are workers idle while messages appear stuck?**

Distinguish ready from unacknowledged messages. High prefetch may park many jobs on a slow consumer. Check blocked connections, acknowledgment timing, consumer health and page-size skew. Lower prefetch and isolate long documents.

### 18.4 · Advanced follow-up

**How do you avoid endless redelivery of bad input?**

Classify permanent parse errors separately from transient service failures. Record attempt count, delay eligible retries and send exhausted jobs to quarantine with a reason. Replay only after fixing the cause and verifying idempotency.

**Official references** · [RabbitMQ confirms](https://www.rabbitmq.com/docs/confirms)

<a id="topic19"></a>

## 19. CI/CD

### 19.1 · Architecture

**What must an AI release identify beyond an image digest?**

Record model, tokenizer, prompt revision, tool schemas, embedding encoder, index snapshot, evaluation dataset, policy configuration and feature flags. A rollback must restore compatible artifacts together. Verify resolved versions in live telemetry.

### 19.2 · Implementation

**Design a release pipeline for a retrieval assistant.**

Run unit, schema, authorization and integration tests. Evaluate retrieval and generation on fixed slices. Build and scan the immutable image, deploy a canary and compare latency, citation support and spend. Promote only with adequate sample size and a tested rollback path.

### 19.3 · Troubleshooting

**The deployment is green but users receive worse answers. What failed?**

Infrastructure gates checked availability only. Compare model and source revisions, retrieval recall and groundedness against control traffic. Freeze expansion, restore the last compatible release and add the failed examples to a controlled regression suite.

### 19.4 · Advanced follow-up

**How do you roll back after changing embedding dimensions?**

Keep old and new indexes separate. Backfill, replay source edits and shadow the new retriever with its matching encoder. Switch an atomic alias for the full pair. Retain the previous pipeline until rollback risk is accepted.

**Official references** · [Kubernetes rollout](https://kubernetes.io/docs/tutorials/kubernetes-basics/update/update-intro/) · [Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)

<a id="topic20"></a>

## 20. GitHub Actions

### 20.1 · Architecture

**How should a build authenticate to a cloud deployment target?**

Prefer OIDC federation and short-lived credentials. Restrict the cloud trust policy to the correct repository, environment, ref and audience. Give only the deployment job permission to request an identity token. Keep untrusted pull requests outside privileged jobs.

### 20.2 · Implementation

**What does a useful container smoke test include?**

Build the actual image, start disposable dependencies, wait for readiness and exercise a valid request, invalid input, retrieval miss and asynchronous completion. Stop the isolated stack even if an assertion fails. The included workflow uses this pattern without cloud credentials.

### 20.3 · Troubleshooting

**A workflow passes locally but fails in CI before serving traffic. What do you inspect?**

Compare runner architecture, build context, ignored files, image tag resolution, dependency versions and readiness output. Verify the job runs from the intended directory. Reproduce from a clean checkout and preserve sanitized logs.

### 20.4 · Advanced follow-up

**How do you reduce risk from third-party actions?**

Pin reviewed actions to full commit hashes, minimize token permissions and automate reviewed updates. Separate artifact production from privileged promotion. Do not run untrusted contribution code with deployment credentials or production network access.

**Official references** · [GitHub Actions security](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) · [GitHub Actions OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect)

<a id="topic21"></a>

## 21. Terraform

### 21.1 · Architecture

**What should Terraform own for a production RAG platform?**

Manage stable infrastructure such as networks, clusters, identities, queues, buckets and alert policies. Keep high-frequency document records and runtime jobs out of Terraform state. Separate state by environment and ownership to limit the impact of changes.

### 21.2 · Implementation

**How would you structure a safe change workflow?**

Format and validate, initialize approved providers, generate a reviewed plan in the correct workspace and apply that saved plan with narrowly scoped identity. Encrypt remote state, enable supported locking and keep plans in restricted storage. Commit provider lock selections.

### 21.3 · Troubleshooting

**A plan wants to replace a production vector index. What do you do?**

Stop before apply. Identify the replacement-triggering field, provider version and resource address changes. Use a moved block for a true address refactor. For unavoidable replacement create a parallel index, backfill, compare retrieval and switch only after validation.

### 21.4 · Advanced follow-up

**Does sensitive = true prevent a secret entering state?**

It primarily controls display. Sensitive values can still exist in plans and state. Prefer secret references or supported ephemeral and write-only patterns, restrict state access and rotate anything exposed. Inspect provider-specific persistence behavior.

**Official references** · [Terraform state](https://developer.hashicorp.com/terraform/language/state/sensitive-data) · [Terraform AWS SQS resource](https://registry.terraform.io/providers/hashicorp/aws/6.20.0/docs/resources/sqs_queue)

<a id="topic22"></a>

## 22. Secrets management

### 22.1 · Architecture

**Why is a Kubernetes Secret insufficient by itself?**

Base64 represents bytes and offers no confidentiality. Protect API and datastore access, configure encryption at rest and restrict who can create pods that mount a secret. Prefer short-lived workload identities and scoped external secret stores where available.

### 22.2 · Implementation

**How do you rotate a provider key without an outage?**

Introduce a second credential, roll or refresh a small worker cohort and verify successful requests by secret version. Move remaining clients, check old-key usage and revoke the old value. For confirmed compromise prioritize containment even if availability suffers.

### 22.3 · Troubleshooting

**Workers still use the old token after a secret update. What happened?**

Environment variables are read at process startup. Projected volumes update differently and subPath mounts do not receive automatic updates. Check application credential caching, file watching and client reuse. Trigger a controlled restart if hot reload is unsupported.

### 22.4 · Advanced follow-up

**How do you keep secrets out of LLM traces?**

Keep credential resolution inside the trusted connector. Log an operation ID and error code instead of raw headers, tool arguments or exceptions. Test provider and retry paths with a synthetic marker and inspect exported spans and dead letters.

**Official references** · [Kubernetes Secrets](https://kubernetes.io/docs/concepts/security/secrets-good-practices/)

<a id="topic23"></a>

## 23. Cloud monitoring

### 23.1 · Architecture

**Which signals reveal whether a generative application is healthy?**

Combine request outcomes, queue age, first-token and inter-token delay, resource saturation, cost per successful task and sampled quality signals. Distinguish transport success from useful completion. A stream can return HTTP 200 and still terminate early.

### 23.2 · Implementation

**How would you instrument a RAG request across services?**

Create spans for gateway, policy evaluation, retrieval, reranking, model queue, prefill and response completion. Propagate trace context through queues. Record bounded model and release identifiers and keep raw prompts, PII and high-cardinality user identifiers out of metrics.

### 23.3 · Troubleshooting

**Daily averages look healthy while enterprise users report outages. Why?**

Break down tail distributions and errors by region, service tier and model. Inspect time windows around reported incidents and compare client-side and server-side timing. A low-volume group can disappear in global averages. Use per-tier objectives and synthetic probes.

### 23.4 · Advanced follow-up

**A 99.9% success objective sees 2% failures during a short incident. What is the burn rate?**

The allowed failure fraction is 0.1%. Two percent divided by 0.1% gives a 20× burn rate for that window. Confirm the eligible denominator and use paired short and long windows to avoid paging on tiny samples.

**Official references** · [OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/)

<a id="topic24"></a>

## 24. Distributed systems

### 24.1 · Architecture

**Why is a timed-out tool call an ambiguous outcome?**

The request may have failed before delivery or succeeded before the response was lost. Distinguish accepted intent from confirmed completion. Persist an operation ID and use downstream receipts or status lookup before deciding whether to retry.

### 24.2 · Implementation

**How do you process a task idempotently across crashes?**

Validate a stable business key and a request fingerprint, claim the task transactionally and store a terminal result. Use the same key at an idempotent downstream service. On recovery reconcile any pending effect before returning a stored result or retrying.

### 24.3 · Troubleshooting

**Three layers retry three times each. What is the worst-case attempt count?**

If each layer allows three retries after its initial attempt, there are four attempts per layer and up to 64 downstream attempts. With three total attempts per layer the answer is 27. Assign one retry owner and propagate deadlines.

### 24.4 · Advanced follow-up

**How do you protect an index from a worker that resumes after losing its lease?**

Use a monotonically increasing fencing token or source revision accepted conditionally by the write target. A stale worker can still run after its lease expires. The storage layer must reject its old write even if the worker thinks it owns the task.

**Official references** · [AWS retries and jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) · [AWS transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

<a id="topic25"></a>

## 25. High availability

### 25.1 · Architecture

**How would you survive a zone failure for a model service?**

Spread replicas, routing, state and dependencies across zones. Provision enough warm capacity to serve the target after losing the largest zone. Test actual failover, including model artifact access, regional provider quotas and shared identity services.

### 25.2 · Implementation

**If 14 replicas must survive one failure across three equal zones, how many do you deploy?**

Seven per zone leaves 14 after losing any one zone, for 21 total. This assumes equal throughput and supported routing. Include maintenance overlap, spare GPU availability and surge time if the service cannot tolerate degraded capacity.

### 25.3 · Troubleshooting

**Why did a PodDisruptionBudget fail to prevent an outage?**

A PDB limits supported voluntary evictions. It cannot keep a failed machine alive, and workload rollout behavior also depends on the controller update strategy. Verify topology placement, replicas, maxUnavailable and whether the operation used the eviction API.

### 25.4 · Advanced follow-up

**Does multi-region always improve availability?**

Only when traffic can fail over to authorized, sufficiently provisioned regions with usable state. Replication lag, split ownership and shared control planes add risk. Compare added failure modes and cost with a tested multi-zone design.

**Official references** · [Kubernetes disruptions](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/) · [Kubernetes topology](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/)

<a id="topic26"></a>

## 26. Disaster recovery

### 26.1 · Architecture

**What do RTO and RPO mean for a RAG platform?**

Recovery time objective is the target time to restore a defined service. Recovery point objective is tolerable data loss expressed in time. Original documents, action receipts and rebuildable indexes can have different targets. Set them per user journey.

### 26.2 · Implementation

**What would you back up besides vectors?**

Protect originals, source ACLs and tombstones, metadata, chunking and embedding versions, model artifacts, manifests, queue offsets, audit evidence and the key recovery path. Keep infrastructure definitions and restoration instructions accessible outside the failed environment.

### 26.3 · Troubleshooting

**A restored index answers questions using revoked files. What recovery step was missed?**

The snapshot predates a permission change. Keep serving disabled until current access rules and deletion logs have replayed. Test formerly authorized identities, verify revision watermarks and enable a restricted fallback only if it enforces present policy.

### 26.4 · Advanced follow-up

**Can six million chunks be rebuilt within a two-hour RTO at 500 chunks/s?**

The rebuild alone takes 12,000 seconds or 200 minutes. At least 834 chunks/s would be needed with no overhead. Reserve time for infrastructure and validation, or use periodic verified snapshots plus incremental replay.

**Official references** · [AWS disaster recovery](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/plan-for-disaster-recovery-dr.html)

<a id="topic27"></a>

## 27. Autoscaling

### 27.1 · Architecture

**Which metric should drive an AI worker autoscaler?**

Use a signal tied to the limiting resource. GPU serving may need queue delay and waiting tokens. Document workers benefit from oldest job age and weighted backlog. CPU utilization can work for CPU-bound parsing but misses many I/O-bound bottlenecks.

### 27.2 · Implementation

**How would you configure HPA for a FastAPI service?**

Define realistic CPU requests, set min and max replicas and supply a functioning metrics API. Add a stabilization window to avoid rapid scale-down. For request concurrency or queue metrics install an appropriate adapter and test the metric semantics before production.

### 27.3 · Troubleshooting

**Pods scale out but miss a five-minute burst. Why?**

Measure metric delay, controller reconciliation, node provisioning, image pull and model warm-up. A seven-minute cold start cannot catch a five-minute burst. Keep warm capacity or pre-scale predictable events and reject excess with a clear retry policy.

### 27.4 · Advanced follow-up

**Six replicas average 90% CPU against a 60% target. What count does the basic HPA formula suggest?**

Ceiling of 6 × 90 / 60 is 9 replicas. Real behavior also depends on missing metrics, readiness, tolerance, stabilization and configured limits. Node autoscaling must supply enough schedulable capacity.

**Official references** · [Kubernetes HPA](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) · [Scaling workloads](https://kubernetes.io/docs/concepts/workloads/autoscaling/)

<a id="topic28"></a>

## 28. Cost optimization

### 28.1 · Architecture

**What unit of cost should an AI product optimize?**

Start with cost per successful, policy-compliant outcome. Include input and output tokens, GPU standby, retrieval, storage, networking, failed retries and human review. A cheaper model that causes more escalations can increase total cost.

### 28.2 · Implementation

**How would you compare a hosted API to a dedicated GPU pool?**

Benchmark identical quality and latency constraints. Divide fixed pool cost by the difference between hosted per-request cost and self-hosted variable cost. Then check that the implied traffic fits peak capacity and the redundancy requirement. Include on-call and maintenance cost.

### 28.3 · Troubleshooting

**A release cut input tokens by 30% but spend increased. Why?**

Break cost down by model route, generated tokens, repeated calls, cache misses, compute idle time and fallback usage. Compare total billed attempts per successful task. Check whether a shorter context reduced accuracy and triggered retries or longer responses.

### 28.4 · Advanced follow-up

**At $6,000 monthly fixed cost, $0.001 variable cost and $0.004 hosted cost per task, where is break-even?**

At two million comparable tasks per month, both options cost $8,000. Below that volume the hosted option is cheaper under these assumptions. Above it, verify the existing fleet can absorb demand without another capacity step.

**Official references** · [FinOps framework](https://www.finops.org/framework/)

---

# Cloud engineering deployment lab

Run commands from cloud_lab after extraction. Docker Desktop or Docker Engine with Compose v2 or newer is required. Initial builds download base images and Python packages. No model key or cloud account is needed for the local lab. The API is deliberately limited to localhost and synthetic data. Use a disposable test environment. No authentication is implemented in the lab.

## 1. Start the FastAPI, retrieval, inference and worker stack

```sh
docker compose config --quiet
docker compose build api
docker compose up --wait --no-build --wait-timeout 90
docker compose exec -T api python smoke.py
docker compose ps
```

Open http://127.0.0.1:18080/docs or use the following PowerShell examples.

```powershell
$base = 'http://127.0.0.1:18080'
Invoke-RestMethod -Uri "$base/ask" -Method Post -ContentType application/json -Body '{"question":"receipt"}'
$run = Invoke-RestMethod -Uri "$base/jobs" -Method Post -ContentType application/json -Body '{"question":"delivery"}'
Invoke-RestMethod -Uri "$base/jobs/$($run.job)"
```

The retrieval route returns source p1 and “Refunds require a receipt.” A finished worker job returns “Delivery takes three days.” Retry the status request if it is still pending. The two-document lexical search, deterministic decision policy and extractive HTTP model are local fixtures. To connect vLLM, implement an adapter that converts evidence to a supported model chat template and maps the provider response to the API contract. Simply changing MODEL_URL will not match the vLLM route or schema.

## 2. Exercise failure and recovery

```sh
docker compose stop model
docker compose exec -T api python -c "import httpx; c=httpx.Client(base_url='http://api:8000'); print(c.get('/live').status_code,c.post('/ask',json={'question':'delivery'}).status_code)"
docker compose up -d --wait --no-build model
docker compose exec -T api python smoke.py
docker compose down
```

Expect 200 and 503 while the model is stopped. The job API can still function because the demo worker uses a local tool. Readiness indicates initialization of the API process and local corpus. A shared provider failure should not restart every API replica. Monitor route-level success separately. Compose uses disposable Redis data. The optional down --volumes flag removes this project's data. Use it only for a disposable stack.

## 3. MCP server

```sh
docker build -f Dockerfile.mcp -t cloud-interview-mcp:demo .
docker run --rm --network none cloud-interview-mcp:demo python mcp_service.py --check
```

Expect “MCP tool passed”. The test uses a real Python MCP client with in-process transport. To launch the read-only server via stdio in a compatible host, use the following process definition inside the host's server configuration. Keep stdin attached without a pseudo-terminal.

```json
{"command":"docker","args":["run","--rm","-i","--network","none","cloud-interview-mcp:demo"]}
```

## 4. Disposable Kubernetes lab

Use only an isolated local test cluster. Confirm the active context first. The cluster must see cloud-interview-api:demo on its nodes. With kind, run the load command after building the image. On other clusters load the image through the appropriate mechanism or replace the image field with a registry digest. kubectl needs namespace permissions. The HPA also needs the resource metrics API.

```sh
kubectl config current-context
kind load docker-image cloud-interview-api:demo
kubectl create namespace cloud-interview
kubectl -n cloud-interview apply -f k8s/lab.yaml
kubectl -n cloud-interview rollout status deployment/api
kubectl -n cloud-interview get pods,services,hpa,pdb
kubectl -n cloud-interview exec deployment/api -- python smoke.py
kubectl -n cloud-interview port-forward service/api 18080:8000
```

Stop port forwarding before cleanup. Only in your disposable lab namespace, use `kubectl -n cloud-interview delete -f k8s/lab.yaml` to remove the listed lab resources. The temporary Redis Deployment uses emptyDir and deliberately disables persistence. Production needs authenticated storage, recovery, tenant-aware authorization, quotas, deduplication, dead-letter handling and network isolation. A single consumer group in worker.py deletes completed stream entries. Other consumer groups would require a different retention policy.

## 5. GPU inference template

k8s/gpu-template.yaml is separate. Select a compatible, approved vLLM image and pin the tested digest. Provide a GPU node, drivers, matching runtime and device plugin. Supply an approved-model-weights PVC containing a compatible model and tokenizer at the root. Adjust memory, context, GPU count and security context for the chosen model. Recreate avoids needing an extra GPU but interrupts this single-replica demo. Use multiple warm replicas and surge capacity for production. The internal endpoint requires an authenticated policy layer before exposure.

```sh
kubectl -n cloud-interview apply --dry-run=server -f k8s/gpu-template.yaml
```

## 6. CI and infrastructure

To use ci/verify.yml, make cloud_lab the repository root and copy the workflow to .github/workflows/verify.yml. If the lab is a subdirectory, set defaults.run.working-directory accordingly. Review and update the pinned checkout action, pin base image digests and lock transitive dependencies before promotion. The example tests containers without granting deployment permissions.

terraform/main.tf demonstrates an encrypted AWS SQS ingestion queue and dead-letter queue. It is a separate alternative to the lab's Redis worker and requires an SQS consumer. Its 180-second visibility timeout assumes work completes sooner or ownership is renewed. Keep plans and state in access-controlled storage. These commands install providers and validate configuration without applying changes.

```sh
terraform -chdir=terraform fmt -check
terraform -chdir=terraform init -backend=false
terraform -chdir=terraform validate
```

## 7. First-response checklist

| Observation | First check | Safe response |
|---|---|---|
| Pending GPU pod | kubectl describe pod and allocatable devices | Resolve placement or capacity before changing probes |
| Failing rollout | kubectl rollout status and previous container logs | Pause expansion and examine the new revision |
| Queue backlog | Pending entries, oldest age and actual throughput | Protect intake and scale the bottleneck within downstream quota |
| Slow generation | Queue wait, prefill, token gaps and current input lengths | Bound admission and compare against a fixed replay |
| Stale answers | Source revision, index watermark and ACL epoch | Suppress revoked evidence immediately and replay changes |
| Rising spend | Attempts per successful task and billed token mix | Bound retries and compare per-route cost and quality |


## Configuration and code appendix

### [.dockerignore](cloud_lab/.dockerignore)

```text
*
!requirements.txt
!api.py
!worker.py
!model.py
!smoke.py
!mcp_service.py
```

### [Dockerfile](cloud_lab/Dockerfile)

```dockerfile
FROM python:3.13-slim AS build
WORKDIR /build
COPY requirements.txt .
RUN python -m pip wheel --no-cache-dir -w /wheels -r requirements.txt

FROM python:3.13-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=bind,from=build,source=/wheels,target=/wheels python -m pip install --no-cache-dir --no-index --find-links=/wheels -r requirements.txt
COPY api.py worker.py model.py smoke.py ./
USER 10001:10001
EXPOSE 8000
CMD ["uvicorn","api:app","--host","0.0.0.0","--port","8000","--timeout-graceful-shutdown","20"]
```

### [Dockerfile.mcp](cloud_lab/Dockerfile.mcp)

```dockerfile
FROM python:3.13-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
RUN python -m pip install --no-cache-dir mcp==2.4.1
COPY mcp_service.py ./
USER 10001:10001
CMD ["python","mcp_service.py"]
```

### [api.py](cloud_lab/api.py)

```python
"""Single-tenant localhost lab. No user authentication. Do not expose publicly."""
import os
import re
from uuid import uuid4
from contextlib import asynccontextmanager
import httpx
from redis.asyncio import Redis
from redis.exceptions import RedisError
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

DOCS = {"p1":"Refunds require a receipt.", "p2":"Delivery takes three days."}

def retrieve(question):
    terms = set(re.findall(r"[a-z]+", question.lower()))
    hits = [(len(terms.intersection(re.findall(r"[a-z]+", text.lower()))), key)
            for key, text in DOCS.items()]
    score, key = max(hits)
    return key if score else None

@asynccontextmanager
async def lifespan(app):
    async with Redis.from_url(os.getenv("REDIS_URL","redis://redis:6379"),
                              decode_responses=True, socket_timeout=2,
                              socket_connect_timeout=2) as store, httpx.AsyncClient(
            base_url=os.getenv("MODEL_URL","http://model:8000"), timeout=3,
            trust_env=False) as model:
        app.state.store, app.state.model = store, model
        yield

app = FastAPI(lifespan=lifespan)

class Question(BaseModel):
    question: str = Field(min_length=1, max_length=400)

@app.get("/live")
def live():
    return {"live": True}

@app.get("/ready")
def ready():
    return {"ready": bool(DOCS)}

@app.post("/ask")
async def ask(body: Question):
    source = retrieve(body.question)
    try:
        result = await app.state.model.post("/generate", json={"evidence":DOCS.get(source,"")})
        result.raise_for_status()
        return {"source":source, "answer":result.json()["answer"]}
    except (httpx.HTTPError, ValueError, KeyError, TypeError) as exc:
        raise HTTPException(503, "model unavailable") from exc

@app.post("/jobs", status_code=202)
async def enqueue(body: Question):
    job = uuid4().hex
    try:
        await app.state.store.xadd("jobs", {"job":job, "question":body.question})
    except RedisError as exc:
        raise HTTPException(503,"queue unavailable") from exc
    return {"job":job}

@app.get("/jobs/{job}")
async def poll(job: str):
    try:
        result = await app.state.store.get("result:"+job)
    except RedisError as exc:
        raise HTTPException(503,"queue unavailable") from exc
    return {"state":"done","result":result} if result else {"state":"pending-or-unknown"}
```

### [ci/verify.yml](cloud_lab/ci/verify.yml)

```yaml
name: Cloud interview lab
on: [push, pull_request]
permissions:
  contents: read
jobs:
  smoke:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683
        with:
          persist-credentials: false
      - run: docker compose config --quiet
      - run: docker compose build api
      - run: docker compose up --wait --wait-timeout 90 --no-build
      - run: docker compose exec -T api python smoke.py
      - run: docker build -f Dockerfile.mcp -t interview-mcp:test .
      - run: docker run --rm --network none interview-mcp:test python mcp_service.py --check
      - if: always()
        run: docker compose down --volumes
```

### [compose.yaml](cloud_lab/compose.yaml)

```yaml
x-runtime: &runtime
  image: cloud-interview-api:demo
  read_only: true
  cap_drop: [ALL]
  security_opt: ["no-new-privileges:true"]
  tmpfs: [/tmp]
services:
  api:
    <<: *runtime
    build: .
    ports: ["127.0.0.1:18080:8000"]
    depends_on:
      model: {condition: service_healthy}
      redis: {condition: service_healthy}
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request as u; u.urlopen('http://localhost:8000/ready')"]
      interval: 3s
      timeout: 2s
      retries: 15
  model:
    <<: *runtime
    command: ["uvicorn","model:app","--host","0.0.0.0","--port","8000"]
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request as u; u.urlopen('http://localhost:8000/health')"]
      interval: 3s
      timeout: 2s
      retries: 15
  worker:
    <<: *runtime
    command: ["python","worker.py"]
    depends_on:
      redis: {condition: service_healthy}
    restart: on-failure
  redis:
    image: redis:7-alpine
    command: ["redis-server","--appendonly","yes"]
    healthcheck:
      test: ["CMD","redis-cli","ping"]
      interval: 3s
      timeout: 2s
      retries: 10
```

### [k8s/gpu-template.yaml](cloud_lab/k8s/gpu-template.yaml)

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: inference
spec:
  replicas: 1
  strategy:
    type: Recreate
  selector:
    matchLabels: {app: inference}
  template:
    metadata:
      labels: {app: inference}
    spec:
      automountServiceAccountToken: false
      terminationGracePeriodSeconds: 120
      containers:
        - name: vllm
          image: vllm/vllm-openai:REPLACE_WITH_TESTED_TAG
          args: ["--model", "/weights", "--served-model-name", "demo", "--max-model-len", "2048"]
          ports:
            - containerPort: 8000
          resources:
            requests: {cpu: "2", memory: 8Gi, nvidia.com/gpu: "1"}
            limits: {memory: 16Gi, nvidia.com/gpu: "1"}
          securityContext:
            allowPrivilegeEscalation: false
            capabilities: {drop: ["ALL"]}
          volumeMounts:
            - {name: weights, mountPath: /weights, readOnly: true}
            - {name: shm, mountPath: /dev/shm}
          startupProbe:
            httpGet: {path: /health, port: 8000}
            periodSeconds: 10
            failureThreshold: 90
          readinessProbe:
            httpGet: {path: /health, port: 8000}
            periodSeconds: 5
      volumes:
        - name: weights
          persistentVolumeClaim:
            claimName: approved-model-weights
        - name: shm
          emptyDir: {medium: Memory, sizeLimit: 2Gi}
---
apiVersion: v1
kind: Service
metadata:
  name: inference
spec:
  selector: {app: inference}
  ports:
    - {port: 8000, targetPort: 8000}
```

### [k8s/lab.yaml](cloud_lab/k8s/lab.yaml)

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api
spec:
  replicas: 2
  selector:
    matchLabels:
      app: api
  template:
    metadata:
      labels:
        app: api
    spec:
      automountServiceAccountToken: false
      terminationGracePeriodSeconds: 35
      securityContext:
        runAsNonRoot: true
        runAsUser: 10001
        runAsGroup: 10001
        fsGroup: 10001
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: api
        image: cloud-interview-api:demo
        imagePullPolicy: IfNotPresent
        ports:
        - containerPort: 8000
        resources:
          requests:
            cpu: 100m
            memory: 128Mi
          limits:
            cpu: '1'
            memory: 384Mi
        securityContext:
          allowPrivilegeEscalation: false
          readOnlyRootFilesystem: true
          capabilities:
            drop:
            - ALL
        volumeMounts:
        - name: tmp
          mountPath: /tmp
        startupProbe:
          httpGet:
            path: /ready
            port: 8000
          periodSeconds: 5
          timeoutSeconds: 2
          failureThreshold: 24
        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          periodSeconds: 5
          timeoutSeconds: 2
          failureThreshold: 3
        livenessProbe:
          httpGet:
            path: /live
            port: 8000
          periodSeconds: 5
          timeoutSeconds: 2
          failureThreshold: 3
      volumes:
      - name: tmp
        emptyDir: {}
---
apiVersion: v1
kind: Service
metadata:
  name: api
spec:
  selector:
    app: api
  ports:
  - port: 8000
    targetPort: 8000
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: model
spec:
  replicas: 2
  selector:
    matchLabels:
      app: model
  template:
    metadata:
      labels:
        app: model
    spec:
      automountServiceAccountToken: false
      terminationGracePeriodSeconds: 35
      securityContext:
        runAsNonRoot: true
        runAsUser: 10001
        runAsGroup: 10001
        fsGroup: 10001
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: model
        image: cloud-interview-api:demo
        imagePullPolicy: IfNotPresent
        command:
        - uvicorn
        - model:app
        - --host
        - 0.0.0.0
        - --port
        - '8000'
        ports:
        - containerPort: 8000
        resources:
          requests:
            cpu: 100m
            memory: 128Mi
          limits:
            cpu: '1'
            memory: 384Mi
        securityContext:
          allowPrivilegeEscalation: false
          readOnlyRootFilesystem: true
          capabilities:
            drop:
            - ALL
        volumeMounts:
        - name: tmp
          mountPath: /tmp
        startupProbe:
          httpGet:
            path: /health
            port: 8000
          periodSeconds: 5
          timeoutSeconds: 2
          failureThreshold: 24
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          periodSeconds: 5
          timeoutSeconds: 2
          failureThreshold: 3
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          periodSeconds: 5
          timeoutSeconds: 2
          failureThreshold: 3
      volumes:
      - name: tmp
        emptyDir: {}
---
apiVersion: v1
kind: Service
metadata:
  name: model
spec:
  selector:
    app: model
  ports:
  - port: 8000
    targetPort: 8000
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: worker
spec:
  replicas: 1
  selector:
    matchLabels:
      app: worker
  template:
    metadata:
      labels:
        app: worker
    spec:
      automountServiceAccountToken: false
      terminationGracePeriodSeconds: 35
      securityContext:
        runAsNonRoot: true
        runAsUser: 10001
        runAsGroup: 10001
        fsGroup: 10001
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: worker
        image: cloud-interview-api:demo
        imagePullPolicy: IfNotPresent
        command:
        - python
        - worker.py
        resources:
          requests:
            cpu: 100m
            memory: 128Mi
          limits:
            cpu: '1'
            memory: 384Mi
        securityContext:
          allowPrivilegeEscalation: false
          readOnlyRootFilesystem: true
          capabilities:
            drop:
            - ALL
        volumeMounts:
        - name: tmp
          mountPath: /tmp
      volumes:
      - name: tmp
        emptyDir: {}
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: redis
spec:
  replicas: 1
  strategy:
    type: Recreate
  selector:
    matchLabels:
      app: redis
  template:
    metadata:
      labels:
        app: redis
    spec:
      automountServiceAccountToken: false
      terminationGracePeriodSeconds: 35
      securityContext:
        runAsNonRoot: true
        runAsUser: 999
        runAsGroup: 999
        fsGroup: 999
        seccompProfile:
          type: RuntimeDefault
      containers:
      - name: redis
        image: redis:7-alpine
        imagePullPolicy: IfNotPresent
        command:
        - redis-server
        - --save
        - ''
        - --appendonly
        - 'no'
        ports:
        - containerPort: 6379
        resources:
          requests:
            cpu: 100m
            memory: 128Mi
          limits:
            cpu: '1'
            memory: 384Mi
        securityContext:
          allowPrivilegeEscalation: false
          readOnlyRootFilesystem: true
          capabilities:
            drop:
            - ALL
        volumeMounts:
        - name: tmp
          mountPath: /tmp
        - name: data
          mountPath: /data
        readinessProbe:
          tcpSocket:
            port: 6379
          periodSeconds: 5
      volumes:
      - name: tmp
        emptyDir: {}
      - name: data
        emptyDir: {}
---
apiVersion: v1
kind: Service
metadata:
  name: redis
spec:
  selector:
    app: redis
  ports:
  - port: 6379
    targetPort: 6379
---
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: api
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: api
  minReplicas: 2
  maxReplicas: 8
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 65
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 300
---
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: api
spec:
  minAvailable: 1
  selector:
    matchLabels:
      app: api
```

### [mcp_service.py](cloud_lab/mcp_service.py)

```python
import asyncio
import sys
from mcp import Client
from mcp.server import MCPServer

server = MCPServer("cloud-lab")

@server.tool()
def health_target(service: str) -> str:
    """Return the documented readiness endpoint for a demo service."""
    return {"api":"/ready", "model":"/health"}.get(service, "unknown")

async def check():
    async with Client(server) as client:
        result = await client.call_tool("health_target", {"service":"api"})
        assert not result.is_error and "/ready" in result.content[0].text
        print("MCP tool passed")

if __name__ == "__main__":
    if "--check" in sys.argv:
        asyncio.run(check())
    else:
        server.run()
```

### [model.py](cloud_lab/model.py)

```python
"""Deterministic extractive stand-in for the model tier. No learned weights."""
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Request(BaseModel):
    evidence: str = Field(max_length=500)

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/generate")
def generate(body: Request):
    return {"answer": body.evidence or "Insufficient evidence."}
```

### [requirements.txt](cloud_lab/requirements.txt)

```text
fastapi==0.135.2
uvicorn==0.42.0
redis==6.4.0
httpx==0.28.1
```

### [smoke.py](cloud_lab/smoke.py)

```python
import time
import httpx

with httpx.Client(base_url="http://api:8000", timeout=5, trust_env=False) as c:
    assert c.get("/ready").json()["ready"]
    assert c.post("/ask",json={"question":"receipt"}).json()["source"]=="p1"
    assert c.post("/ask",json={"question":"unknown"}).json()["source"] is None
    assert c.post("/ask",json={"question":""}).status_code==422
    j = c.post("/jobs",json={"question":"delivery"}).raise_for_status().json()["job"]
    for _ in range(40):
        row = c.get("/jobs/"+j).raise_for_status().json()
        if row["state"]=="done":
            break
        time.sleep(0.25)
    assert row.get("result")=="Delivery takes three days.", row
    print("API, retrieval, model, validation, queue and worker passed")
```

### [terraform/main.tf](cloud_lab/terraform/main.tf)

```hcl
terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.20"
    }
  }
}

variable "region" {
  type = string
}

variable "prefix" {
  type    = string
  default = "interview-demo"
}

provider "aws" {
  region = var.region
}

resource "aws_sqs_queue" "failed" {
  name                      = "${var.prefix}-failed"
  message_retention_seconds = 1209600
  sqs_managed_sse_enabled   = true
}

resource "aws_sqs_queue" "ingestion" {
  name                       = "${var.prefix}-ingestion"
  visibility_timeout_seconds = 180
  receive_wait_time_seconds  = 20
  message_retention_seconds  = 345600
  sqs_managed_sse_enabled    = true
  redrive_policy = jsonencode({
    deadLetterTargetArn = aws_sqs_queue.failed.arn
    maxReceiveCount     = 5
  })
}

output "ingestion_url" {
  value = aws_sqs_queue.ingestion.url
}
```

### [worker.py](cloud_lab/worker.py)

```python
"""Bounded, read-only agent with deterministic policy and Redis Streams recovery."""
import os
from socket import gethostname
from redis import Redis
from redis.exceptions import ResponseError
from api import DOCS, retrieve

def run(question):
    source = retrieve(question)
    if not source:
        return "review"
    return DOCS[source]

def main():
    db = Redis.from_url(os.getenv("REDIS_URL","redis://redis:6379"),decode_responses=True)
    try:
        db.xgroup_create("jobs","workers",id="0",mkstream=True)
    except ResponseError as exc:
        if "BUSYGROUP" not in str(exc):
            raise
    name = gethostname()
    cursor = "0-0"
    while True:
        claimed = db.xautoclaim("jobs","workers",name,60000,cursor,count=5)
        cursor, tasks = claimed[:2]
        if not tasks:
            rows = db.xreadgroup("workers",name,{"jobs":">"},count=5,block=2000)
            tasks = rows[0][1] if rows else []
        for entry, data in tasks:
            result = run(data["question"])
            with db.pipeline(transaction=True) as pipe:
                pipe.set("result:"+data["job"],result,ex=3600,nx=True)
                pipe.xack("jobs","workers",entry)
                pipe.xdel("jobs",entry)
                pipe.execute()

if __name__ == "__main__":
    main()
```
