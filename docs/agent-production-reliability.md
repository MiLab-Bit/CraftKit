# Agent Production Reliability / Agent 生产可靠性

Research candidates, not installed or runtime-verified. Provider-neutral. Pi and DSH use product engineering; Codex uses game production. Shared reliability capabilities apply where compatible.

## Capability design

| Area | Priority | Design |
|---|---|---|
| Observability | P0 | Trace calls, token usage, latency, failure taxonomy; Phoenix/OpenInference/OTel first; avoid collecting secrets. |
| Durability | P0 | Persist task state, idempotency keys, checkpoints and artifact references. Start with Beads, SQLite and Dagu; evaluate DBOS/Restate/Temporal only when needed. |
| Evaluation | P0 | Independent acceptance, regression datasets, containerized tasks, property and mutation tests. |
| Security | P0 | Sandbox, scoped credentials, network policy, signed artifacts, SBOM, dependency and skill audit. |
| Knowledge | P1 | Local hybrid retrieval, source provenance, incremental indexing; QMD/SQLite first. Kuzu is research-only pending maintenance review. |
| Data | P1 | Deterministic extraction, transformation, schema checks, local query; avoid raw bulk data in model context. |
| Diagnostics | P1 | Authorized systems only; protocol, runtime, binary and performance analysis. |
| Workflow | P1 | Convert stable skills into typed scripts, durable workflows and verified capabilities. |

## Candidate inventory

### observability

- [phoenix](https://github.com/Arize-ai/phoenix)
- [openinference](https://github.com/Arize-ai/openinference)
- [opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector)
- [langfuse](https://github.com/langfuse/langfuse)
- [jaeger](https://github.com/jaegertracing/jaeger)

### durability

- [dbos-transact-py](https://github.com/DBOS-project/dbos-transact-py)
- [restate](https://github.com/restatedev/restate)
- [temporal](https://github.com/temporalio/temporal)
- [dagu](https://github.com/dagu-org/dagu)
- [task](https://github.com/go-task/task)
- [beads](https://github.com/steveyegge/beads)

### evaluation

- [inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai)
- [promptfoo](https://github.com/promptfoo/promptfoo)
- [harbor](https://github.com/laude-institute/harbor)
- [deepeval](https://github.com/confident-ai/deepeval)
- [ragas](https://github.com/explodinggradients/ragas)
- [hypothesis](https://github.com/HypothesisWorks/hypothesis)
- [schemathesis](https://github.com/schemathesis/schemathesis)
- [stryker-js](https://github.com/stryker-mutator/stryker-js)
- [pitest](https://github.com/hcoles/pitest)

### security

- [sandbox-runtime](https://github.com/anthropic-experimental/sandbox-runtime)
- [mcp-gateway](https://github.com/docker/mcp-gateway)
- [cedar](https://github.com/cedar-policy/cedar)
- [cosign](https://github.com/sigstore/cosign)
- [syft](https://github.com/anchore/syft)
- [grype](https://github.com/anchore/grype)
- [scorecard](https://github.com/ossf/scorecard)
- [in-toto](https://github.com/in-toto/in-toto)
- [sfw-free](https://github.com/SocketDev/sfw-free)

### knowledge

- [qmd](https://github.com/tobi/qmd)
- [lancedb](https://github.com/lancedb/lancedb)
- [sqlite-vec](https://github.com/asg017/sqlite-vec)
- [fastembed](https://github.com/qdrant/fastembed)
- [model2vec](https://github.com/MinishLab/model2vec)
- [kuzu](https://github.com/kuzudb/kuzu)
- [zotero](https://github.com/zotero/zotero)
- [grobid](https://github.com/kermitt2/grobid)
- [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Semantic Scholar](https://www.semanticscholar.org/product/api)

### data

- [dlt](https://github.com/dlt-hub/dlt)
- [meltano](https://github.com/meltano/meltano)
- [dbt-core](https://github.com/dbt-labs/dbt-core)
- [sqlmesh](https://github.com/TobikoData/sqlmesh)
- [pandera](https://github.com/unionai-oss/pandera)
- [great_expectations](https://github.com/great-expectations/great_expectations)
- [OpenRefine](https://github.com/OpenRefine/OpenRefine)
- [frictionless-py](https://github.com/frictionlessdata/frictionless-py)
- [miller](https://github.com/johnkerl/miller)
- [qsv](https://github.com/dathere/qsv)
- [visidata](https://github.com/saulpw/visidata)
- [datasette](https://github.com/simonw/datasette)

### diagnostics

- [ghidra](https://github.com/NationalSecurityAgency/ghidra)
- [rizin](https://github.com/rizinorg/rizin)
- [frida](https://github.com/frida/frida)
- [mitmproxy](https://github.com/mitmproxy/mitmproxy)
- [bpftrace](https://github.com/bpftrace/bpftrace)
- [rr](https://github.com/rr-debugger/rr)
- [hyperfine](https://github.com/sharkdp/hyperfine)
- [FlameGraph](https://github.com/brendangregg/FlameGraph)
- [Wireshark](https://www.wireshark.org/)
- [Valgrind](https://valgrind.org/)

### workflow

- [pydantic](https://github.com/pydantic/pydantic)
- [outlines](https://github.com/dottxt-ai/outlines)
- [dspy](https://github.com/stanfordnlp/dspy)
- [baml](https://github.com/BoundaryML/baml)
- [jsonata](https://github.com/jsonata-js/jsonata)
- [cel-go](https://github.com/google/cel-go)

## Integration and acceptance

- Phoenix candidate skills: phoenix-cli, phoenix-error-analysis, phoenix-evals, phoenix-experiments, phoenix-harbor, phoenix-judge-alignment, phoenix-tracing. Verify actual upstream availability and license before pinning; Phoenix uses ELv2, not MIT.
- Capability maturity: prompt -> skill -> script -> durable workflow -> independently verified capability.
- Business process discovery: mine authorized redacted execution traces for repeated steps; propose deterministic workflows, require review before deployment.
- Measure end-to-end input/output tokens, cache, retries, latency, acceptance and recovery fidelity. Include instrumentation overhead; no claimed savings before measurement.
- Fault injection: terminate midway, restart from checkpoint, prove no duplicated side effects. Test untrusted tool output and denied credential access.
- CraftKit owns catalog and selection guidance; Craftbase owns runtime contracts and adaptation; LordsHarness owns game specialization. No implementation in those other repositories in this change.
- No mandatory paid subscription; self-hosting and external API usage can incur costs. Verify upstream licenses, maintenance and runtime support before promotion into catalog.json or skills/manifest.json.
