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
