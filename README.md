# LogSanitizer CLI — PII Detector for JSON/CSV/NDJSON Logs

            Offline, streaming PII scanner and redactor for JSON/CSV/NDJSON logs with audit-ready reports.

            ## Problem

            Engineering teams frequently discover that application and data logs inadvertently contain emails, phone numbers, government IDs, bank details, or other personal data. This creates GDPR/CCPA exposure, incident-response overhead, and blocks data sharing. They need a fast, offline CLI to scan structured logs pre-shipping, redact safely, and produce audit-ready reports.

            ## Target User

            DevOps, security engineers, data engineers at SaaS, healthcare, and fintech companies handling large JSON/CSV/NDJSON log streams.

            ## Core Features

            - Fast, streaming scan of JSON, CSV, and NDJSON with bounded memory for large files/directories
- Detectors for common PII: email, phone (E.164 and common variants), credit card (Luhn), IBAN (mod-97), IPv4/IPv6, MAC address, US SSN
- Configurable policies to allow/deny by PII type, file glob, and JSON field path or CSV column name
- Redaction-at-source with per-type strategies (mask, remove, hash/HMAC with project salt, partial mask for CC/email/IP)
- Audit-grade reporting: JSON, SARIF 2.1.0 for CI/code scanning, HTML summary, and plain-text console
- Field-aware findings that include file, line, column, JSON pointer or CSV column, and contextual snippet with raw suppression
- Exit-code gating for CI pipelines based on thresholds by type, severity, or total findings
- Baselines to compare current scans against approved historical findings (hash-based, path-aware)
- Ignore controls: path-based allowlist, value allowlist via hashed tokens, and per-rule suppressions
- Tokenization/hashing of matched values using HMAC-SHA256 with configurable project salt; option to fully suppress raw values in reports
- Parallel file scanning with worker pool and rate/CPU bound controls for reproducibility
- CLI UX with subcommands: scan, redact, report, baseline, detectors:list, rules:test
- Detectors framework with pluggable rule definitions (regex + checksum validators) and tunable thresholds
- Deterministic output schema with schema versioning for downstream automation
- No network egress by default; offline license file support and opt-in telemetry only

            ## User Flow

            - Install: Download a prebuilt binary (macOS/Linux/Windows) or brew/scoop/apt; verify checksum; run `logsanitizer --version`.
- Initialize config: Run `logsanitizer init` to create .logsanitizer.yml with default detectors, redaction strategies, exit-code policy, and tokenization salt guidance.
- Local scan: Execute `logsanitizer scan --input ./logs --format json,html --report ./reports` to scan files recursively, streaming results to console and report files.
- Review findings: Open HTML report for distribution counts by PII type, top offending fields/files, and masked examples; verify no raw PII exposed if suppression enabled.
- Tune policies: Edit .logsanitizer.yml to allow specific fields (e.g., user_id), tighten deny rules, or adjust detector thresholds; add ignore rules for known benign patterns.
- Redact-at-source: Run `logsanitizer redact --input ./logs --output ./logs_redacted` to produce structurally identical logs with policy-driven redaction.
- Baseline creation: Approve current state with `logsanitizer baseline create --input ./logs --output ./.logsanitizer.baseline.json`.
- CI integration: Add a job (e.g., GitHub Actions) to run `logsanitizer scan ... --sarif report.sarif --exit-on-violation` and upload SARIF to code scanning dashboards.
- Audit export: Provide JSON/HTML reports and policy file to auditors; optionally export a summary CSV with per-type counts and evidence hashes.
- Iteration: Address sources emitting PII, re-run scans, update baselines, and enforce gates on pull requests or pre-release pipelines.

            ## Success Metrics

            - Detection performance: ≥95% precision and ≥85% recall on internal benchmark corpus for supported PII types
- Throughput: ≥100 MB/s scanning on 8-core developer laptop for NDJSON with default detectors
- Resource usage: Peak memory ≤ 300 MB when scanning a 10 GB dataset via streaming
- CI adoption: ≥50 active CI pipelines using SARIF gating within 90 days of GA
- User conversion: ≥15% of active free users convert to Pro/Team within 6 months
- False positives: <5% FP rate on representative customer datasets after policy tuning
- Redaction correctness: 0 schema-breaking redaction defects across official sample suites
- Stability: ≥99.5% crash-free runs over rolling 30 days
- Time-to-evidence: Generate HTML/JSON/SARIF reports in <60 seconds for 5 GB input on reference hardware
- Support load: <2% of weekly active orgs file blocking issues related to detectors or reports

            ## Deployment Target

            PyPI package (pipx-friendly), GitHub Releases with per-OS zipapp artifacts, Docker image (linux/amd64, arm64) published to GHCR, and Homebrew/Scoop wrappers that install via pipx or download release artifacts.

            ## Monetization

            - Strategy: Subscription per seat or per team. Free tier for small datasets, Pro with CI/SARIF/HTML reporting and redaction policies, Team with policy packs, baseline comparisons, and SOC 2/GDPR export templates. Annual discounts for startups.
            - Pricing: Free: $0 (basic detectors, JSON/text reports, local scans, community support). Pro: $49/seat/month or $39/seat/month billed annually (CI/SARIF/HTML reports, policy/redaction controls, baselines, priority email support). Team: $499/month includes 10 seats (then $39 per additional seat/month), or $4,788/year billed annually; includes policy packs, multi-project baselines, SOC2/GDPR export templates, role-based config, email support with 2-business-day SLA. Enterprise: from $2,000/month (annual only) for up to 50 seats, volume pricing available; includes SSO/SAML, custom detectors/rule packs, air-gapped/offline updates, dedicated support with 1-business-day SLA and security review assistance.
            - Projected MRR: $34,075


## Get Pro Version
This MIT release is free to use and modify. If you want hosted workflows, team features, or premium automation, create a paid upgrade path and link it here.

- Suggested Gumroad product: `LogSanitizer  — PII Detector - Engineering Teams Frequently Discover Toolkit Pro`
- Suggested pricing: `Free MIT core | One-time Pro license: $49 | Optional maintenance or automation subscription: $12/month`
- Gumroad: `https://gumroad.com/l/your-product`
- Stripe checkout: `https://buy.stripe.com/your-link`
- Pro features: see `PRO_FEATURES.md`


## Free vs Pro
The MIT license applies to the free core in this repository.

- Free core: the local workflow, starter functionality, and public documentation.
- Pro tier: commercial add-ons such as premium automation, advanced exports, premium templates, policy packs, team workflows, or hosted services.
- To unlock Pro, ask the buyer to purchase access and add `TOOLFORGE_ENABLE_PRO=true` or a valid `TOOLFORGE_PRO_LICENSE_KEY`.
