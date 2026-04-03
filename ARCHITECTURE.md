# Architecture

            ## Summary

            LogSanitizer CLI is an offline, high-performance command-line tool to scan JSON/CSV/NDJSON logs for PII, redact safely at-source, and generate audit-ready reports (JSON, SARIF, HTML) with CI gating and policy controls.

            ## Mermaid

            ```mermaid
            flowchart TD
  subgraph CLI
    A[User CLI args] --> B[Config Loader (.logsanitizer.yml + CLI flags)]
  end
  B --> C{Input Type}
  C -->|JSON/NDJSON| D1[JSON/NDJSON Reader (streaming)]
  C -->|CSV| D2[CSV Reader (headers + rows)]
  D1 --> E[Field Extractor (JSON Pointer/Path)]
  D2 --> E
  E --> F[Detector Engine (regex + validators)]
  B --> J[Policy & Redaction Rules]
  J --> F
  F --> G[Findings Aggregator / De-duplicator]
  G --> H{Mode}
  H -->|scan| I1[Reporters (JSON, SARIF, HTML, text)]
  H -->|redact| I2[Redactor -> Writer]
  H -->|baseline| I3[Baseline Manager]
  B --> K[Tokenization Salt/Secrets]
  K --> I2
  F --> L[(Metrics/Stats in-memory)]
  B --> M[Exit Code Policy]
  I1 --> M
  I3 --> M
            ```

            ## Decisions

            - Implementation language: Go 1.22+ for cross-platform static binaries, fast concurrency, and RE2-based safe regex engine
- Streaming-first pipeline with O(1) memory per file: line-by-line NDJSON, token-by-token streaming for JSON, row-by-row for CSV
- Parsing: NDJSON via bufio + fast JSON tokenizer; JSON via simdjson-go (fallback to standard json when unsupported); CSV via encoding/csv with BOM and delimiter auto-detect
- Concurrency model: Work queue per file with bounded goroutine pool; CPU/memory controls exposed via flags
- Detectors: Deterministic rules combining RE2 regex patterns and validators (Luhn for credit cards, mod-97 for IBAN, IPv4/IPv6/MAC canonicalization); confidence scoring and thresholds per detector
- Policy engine: Field- and file-aware evaluation with precedence: explicit allow > explicit deny > default; JSON Pointers for structured logs and header-based mapping for CSV
- Redaction strategies: Mask, remove, HMAC-SHA256(hash) using project salt; partial masking strategies per type (e.g., email keep domain, credit card keep last4, IPv4 mask last octet, IPv6 truncate to /64)
- Security and privacy: No network egress by default; raw values never persisted when suppression enabled; secrets (salt) loaded from env/file; secure temp management
- Reporters: JSON (machine-readable), SARIF 2.1.0 (static analysis ecosystems), HTML (embedded assets, no external calls), and text; stable output schemas with semantic versioning
- CI integration: Exit codes derived from policy thresholds; SARIF compatible with GitHub/GitLab/ADO; examples and templates shipped
- Baselines: Store hashed findings keyed by pii_type + normalized field path + normalized value; compare to suppress unchanged approved items
- Distribution: Single static binaries for macOS (x64/arm64), Linux (x64/arm64, musl+glibc), Windows (x64/arm64); optional Docker image
- Config UX: YAML-based .logsanitizer.yml with environment variable expansion; CLI flags override config; dry-run and verbose/debug modes
- Extensibility: Detector registry with JSON/YAML rule packs; future plugin hook for WASI or Go plugins (disabled by default in v1 for portability)
- Licensing: Signed offline license file validation using embedded public key; functionality degrades gracefully to Free tier without network checks
