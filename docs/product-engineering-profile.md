# Product & Engineering — research profile / 产品与工程研究配置

Status: candidate inventory, not installed or runtime-verified. / 候选目录，非已安装或运行验收清单。

## Runtime allocation / 运行时分工

- Pi and DSH (DeepSeek Harness): Product & Engineering.
- Codex: Game & 3D Production; preserve existing game-production profile.
- Hermes: personal assistant; FastToken: model provider.
- Exclude consumer shopping accounts (Taobao, JD), game engines and 3D production from this profile.
- CLI first, lazy MCP discovery, skills on demand. No mandatory paid software subscription. Cloud usage, API quotas and hosting may incur costs.

## Developer cloud / 开发者云平台

| Provider | Candidate upstreams | Scope |
|---|---|---|
| Alibaba Cloud | [Agent Toolkit](https://github.com/aliyun/alibabacloud-agent-toolkit), [CLI](https://github.com/aliyun/aliyun-cli), [Ops MCP](https://github.com/aliyun/alibaba-cloud-ops-mcp-server), [Monitor MCP](https://help.aliyun.com/en/cms/cloudmonitor-2-0/cloud-monitor-mcp), [OSSUtil](https://github.com/aliyun/ossutil), [Serverless Devs](https://github.com/Serverless-Devs/Serverless-Devs), [Python SDK](https://github.com/aliyun/alibabacloud-python-sdk), [IaC](https://github.com/aliyun/terraform-provider-alicloud) | ECS, RDS, OSS, VPC, DNS, RAM, monitoring, deployment, billing |
| Tencent Cloud | [CLI](https://github.com/TencentCloud/tencentcloud-cli), [CloudBase Toolkit](https://github.com/TencentCloudBase/CloudBase-AI-Toolkit), [Skills](https://github.com/TencentCloudBase/cloudbase-skills), [CloudBase CLI](https://github.com/TencentCloudBase/cloudbase-cli), [COSCLI](https://github.com/tencentyun/coscli), [SDK](https://github.com/TencentCloud/tencentcloud-sdk-python), [IaC](https://github.com/tencentcloudstack/terraform-provider-tencentcloud) | CVM, COS, TDSQL, CAM, DNSPod, CloudBase, mini-programs |
| Huawei Cloud | [KooCLI documentation](https://support.huaweicloud.com/cli/), [SDK](https://github.com/huaweicloud/huaweicloud-sdk-python-v3) | ECS, OBS, RDS, IAM |
| Volcengine | [SDK](https://github.com/volcengine/volcengine-python-sdk), [IaC](https://github.com/volcengine/terraform-provider-volcengine) | ECS, TOS, CDN, Ark |
| Baidu Cloud | [SDK](https://github.com/baidubce/bce-sdk-python) | BCE resources |
| Global | [AWS CLI](https://github.com/aws/aws-cli), [Azure CLI](https://github.com/Azure/azure-cli), [gcloud](https://cloud.google.com/sdk/docs), [Wrangler](https://github.com/cloudflare/workers-sdk), [Cloudflare MCP](https://github.com/cloudflare/mcp-server-cloudflare), [Vercel CLI](https://github.com/vercel/vercel), [Supabase CLI](https://github.com/supabase/cli), [Supabase MCP](https://github.com/supabase-community/supabase-mcp) | cloud, DNS, hosting, databases |
| Application distribution | [WeChat miniprogram-ci](https://www.npmjs.com/package/miniprogram-ci), [fastlane](https://github.com/fastlane/fastlane) | mini-program and mobile release; account eligibility and signing required |

Alibaba CLI and CloudBase official documentation reviewed 2026-12-25; other links are candidates pending upstream and license verification. CloudBase documents DSH support; Pi integration requires validation.

## Developer accounts and operations / 开发者账户与运维

- [Agent Browser](https://github.com/vercel-labs/agent-browser), [Playwright MCP](https://github.com/microsoft/playwright-mcp), [MCPorter](https://github.com/steipete/mcporter), [Scrapling](https://github.com/D4Vinci/Scrapling), [SearXNG](https://github.com/searxng/searxng), [Crawl4AI](https://github.com/unclecode/crawl4ai).
- [GitHub CLI](https://github.com/cli/cli), [GitHub MCP](https://github.com/github/github-mcp-server), [GLab](https://gitlab.com/gitlab-org/cli), [Google Workspace MCP](https://github.com/taylorwilsdon/google_workspace_mcp), [Gog](https://github.com/steipete/gogcli), [Notion MCP](https://github.com/makenotion/notion-mcp-server), [Slack MCP](https://github.com/korotovsky/slack-mcp-server), [Feishu Open Platform](https://open.feishu.cn/), [DingTalk Open Platform](https://open.dingtalk.com/).
- [Rclone](https://github.com/rclone/rclone), [Restic](https://github.com/restic/restic), [Uptime Kuma](https://github.com/louislam/uptime-kuma), [Beszel](https://github.com/henrygd/beszel), [Prometheus](https://github.com/prometheus/prometheus), [Grafana](https://github.com/grafana/grafana), [OpenTofu](https://github.com/opentofu/opentofu), [Docker CLI](https://github.com/docker/cli), [kubectl](https://kubernetes.io/docs/reference/kubectl/), [Helm](https://github.com/helm/helm), [SOPS](https://github.com/getsops/sops), [OpenBao](https://github.com/openbao/openbao), [OPA](https://github.com/open-policy-agent/opa), [Bubblewrap](https://github.com/containers/bubblewrap).
- Proposed local skills: account inventory, access audit, cloud inventory, billing audit, DNS/TLS, deployment/rollback, incident response, backup/restore, release verification, credential rotation, inbox triage, calendar and knowledge ingestion.

## Language execution / 语言执行规范

Reuse existing catalog Ruff, ShellCheck, shfmt, EditorConfig, ast-grep, difftastic, gitleaks, osv-scanner, Hurl, actionlint, hadolint. Candidate additions:
- [Google Style Guides](https://google.github.io/styleguide/), [lang-guidelines](https://github.com/youssef-tharwat/lang-guidelines), [Agent Skills Standard](https://github.com/HoangNguyen0403/agent-skills-standard), [Trail of Bits Skills](https://github.com/trailofbits/skills), [Sentry Skills](https://github.com/getsentry/skills).
- Python: Pyright, pytest; TS/JS: Biome or ESLint/Prettier, Oxc, tsc, Vitest; Rust: rustfmt, Clippy, nextest; Go: gofmt, golangci-lint; C/C++: clang-format, clang-tidy, Cppcheck; C#: dotnet format, xUnit; Java: Checkstyle, SpotBugs, JUnit; Kotlin: ktlint, Detekt; Swift: SwiftLint, swift-format; Ruby: RuboCop, RSpec; PHP: PHPStan, PHP-CS-Fixer; SQL: SQLFluff, Squawk; HTML/CSS: Stylelint; YAML/JSON: yamllint, Ajv; API: Spectral; docs: Vale, markdownlint.
- Cross-language candidates: Lefthook or pre-commit, Semgrep community engine, Trivy, jscpd, Lizard, Knip, Vulture.
- Existing project conventions take precedence. Run formatter, lint, type checks, tests, security and independent review; use exit codes and concise machine-readable evidence.

## Product operations / 产品工作

Skills candidates: [PM Skills](https://github.com/phuryn/pm-skills), [Product Manager Skills](https://github.com/deanpeters/Product-Manager-Skills), [Marketing Skills](https://github.com/coreyhaines31/marketingskills), [GStack](https://github.com/garrytan/gstack), [Anthropic Skills](https://github.com/anthropics/skills), [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills). Deduplicate against existing manifest before pinning.
Tools: [Penpot](https://github.com/penpot/penpot), [Excalidraw](https://github.com/excalidraw/excalidraw), [Mermaid CLI](https://github.com/mermaid-js/mermaid-cli), [Storybook](https://github.com/storybookjs/storybook), [axe-core](https://github.com/dequelabs/axe-core), [Lighthouse](https://github.com/GoogleChrome/lighthouse), [PostHog](https://github.com/PostHog/posthog), [Umami](https://github.com/umami-software/umami), [Metabase](https://github.com/metabase/metabase), [DuckDB](https://github.com/duckdb/duckdb), [Formbricks](https://github.com/formbricks/formbricks), [Plane](https://github.com/makeplane/plane), [Twenty](https://github.com/twentyhq/twenty), [Mautic](https://github.com/mautic/mautic), [Activepieces](https://github.com/activepieces/activepieces).
Coverage: market research, competitor analysis, JTBD, user interviews, PRD, roadmap, UX, accessibility, QA, analytics, experimentation, pricing, growth, CRM.

## Office / 办公交付

[MarkItDown](https://github.com/microsoft/markitdown), [Docling](https://github.com/docling-project/docling), [Pandoc](https://github.com/jgm/pandoc), [Typst](https://github.com/typst/typst), [LibreOffice](https://www.libreoffice.org/), [Polars](https://github.com/pola-rs/polars), [Quarto](https://github.com/quarto-dev/quarto-cli), python-docx, openpyxl, python-pptx. Check individual licenses before adoption.

## Acceptance / 验收

1. Audit upstream, license, versions, existing catalog and skills; no bulk installation.
2. Pi and DSH separately validate CLI, lazy MCP discovery, tool execution and output budget; use sandbox and read-only cloud identities first.
3. Validate real resource inventory, logs and cost queries without leaking credentials or private payloads to FastToken.
4. Sandbox deployment, health check, rollback, and restore test; production writes require scoped authorization; deletion, payments, IAM changes require explicit confirmation.
5. Product test: cited competitor research, PRD, prototype, accessibility check and analytics report.
6. Record observed versions and evidence; only then promote into catalog.json and skills/manifest.json and regenerate tables using existing build/check workflow. No change to generated inventory counts in this research stage.
