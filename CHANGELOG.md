# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Security contact fallback - 2026-12-14
- `SECURITY.md` and `CONTRIBUTING.md` no longer name `security@open-bricks.org` and `lukas@open-bricks.org`, which do not accept mail. Reports go through the GitHub advisory form; if private reporting is not enabled, through a detail-free "Security contact request" issue. There is no monitored mailbox. The 48-hour / 5-business-day times are best-effort targets, not a contractual guarantee. `test_security_contact_email_and_slas` checks the links and the absence of the dead addresses (no new test function). README badges and SLA wording are unchanged.

### Added
- **Pfad A Repository Hygiene, Dependabot Ecosystem Security, Level 1 SBOM Re-Audit & Contract Test Expansion (Stand 2026-10-30):**
  - **Dependabot Ecosystem Security:** Deployed `.github/dependabot.yml` enforcing automated security-only vulnerability monitoring for pip (`open-pull-requests-limit: 0` with grouped security alerts) and weekly scheduled maintenance for GitHub Actions (`open-pull-requests-limit: 3`, Monday 06:00 Europe/Berlin).
  - **CI Workflow Quality Gate:** Hardened `.github/workflows/ci.yml` with automated `git diff --check` whitespace validation alongside existing multi-OS testing (Ubuntu, Windows, macOS x Python 3.10-3.13), concurrency control (`cancel-in-progress: true`), and 15-minute execution timeouts.
  - **PEP 621 Metadata Standards:** Registered `"Security Policy"` endpoint in `pyproject.toml` `[project.urls]` while strictly freezing package version `0.1.1` under rule T-20260920-167562623.
  - **Level 1 SBOM Re-Audit Stand 2026-10-30:** Conducted re-audit in `THIRD_PARTY_LICENSES.md` and plain-text companion `THIRD_PARTY_LICENSES.txt`, reaffirming all 10 governance invariants (`INV-LOCAL-01` through `INV-SLA-10`), unprivileged user-mode `RunAsInvoker` non-elevation (`INV-UNPRIV-02`), zero runtime dependencies (`dependencies = []`), and zero copyleft isolation.
  - **Shields.io Badges & LLM Context Parity:** Synchronized verification date stamps to `2026-10-30` and test suite badges to 61 passed (100% green) across `README.md`, `README_de.md`, and `llms.txt`.
  - **Automated Contract Test Suite:** Extended `tests/test_metadata.py` with 4 new contract tests validating Dependabot configuration, 2026-10-30 SBOM currency, CHANGELOG entry presence, and discoverability audit logging.
- **Pfad B Marketing, Discoverability, Statutory Badges & SBOM Re-Audit (Stand 2026-10-09):**
  - **Statutory § 521 BGB Badges Parity:** Synchronized formal German statutory liability disclaimer badges (§ 521 BGB Gefälligkeitsrecht) across `README.md` and `README_de.md`.
  - **Level 1 SBOM Re-Audit:** Conducted comprehensive re-audit Stand 2026-10-09 in `THIRD_PARTY_LICENSES.md` and `THIRD_PARTY_LICENSES.txt`, certifying all 10 invariants (`INV-LOCAL-01` through `INV-SLA-10`), unprivileged user-mode `RunAsInvoker` non-elevation (`INV-UNPRIV-02`), zero external runtime dependencies (`dependencies = []`), and zero viral copyleft.
  - **Shields.io Badges & RAG-Synchronisation:** Updated verification date stamps to `2026-10-09` and test suite badges to 57 passed (100% green) across `README.md`, `README_de.md`, and `llms.txt`.
  - **Live Traffic Review & Recommendations:** Added Section 1 to `discoverability log` Stand 2026-10-09 with live clone/view traffic audit and 3 actionable discoverability recommendations (`REC-20261009-01` through `REC-20261009-03`).
  - **Automated Contract Test Suite:** Extended `tests/test_metadata.py` with 4 new contract tests validating 2026-10-09 audit recency, statutory badges parity, CHANGELOG entry currency, and discoverability audit presence.
- **Pfad B Marketing, Discoverability, Bilingual Contributing Guidelines & SBOM Re-Audit (Stand 2026-10-03):**
  - **Bilingual Contributing Guidelines:** Deployed comprehensive `CONTRIBUTING.md` detailing the 10 foundational system invariants (`INV-LOCAL-01` through `INV-SLA-10`), unprivileged user-mode `RunAsInvoker` non-elevation (`INV-UNPRIV-02`), Plan D local development workflow, 4-gate verification protocol, version freeze discipline, statutory disclaimer (§ 521 BGB), and 48-hour security response SLA.
  - **PEP 621 Standardisierung:** Registered `Contributing` endpoint in `[project.urls]` within `pyproject.toml`, preserving strict version freeze `0.1.1` under rule T-20260920-167562623.
  - **Level 1 SBOM Re-Audit:** Conducted comprehensive re-audit Stand 2026-10-03 in `THIRD_PARTY_LICENSES.md` and `THIRD_PARTY_LICENSES.txt`, certifying zero external runtime dependencies (`dependencies = []`), 100% Python standard library execution, and zero viral copyleft.
  - **Shields.io Badges & RAG-Synchronisation:** Added `Contributing: Guidelines` (EN) and `Mitwirken: Leitfaden` (DE) badges, updated verification date to `2026-10-03`, cross-referenced `CONTRIBUTING.md` in Section 18 of both READMEs and in `llms.txt`.
  - **Automated Contract Test Suite:** Extended `tests/test_metadata.py` with contract tests verifying bilingual contributing guidelines parity, contributing URLs in manifests, Level 1 SBOM recency Stand 2026-10-03, and strict version freeze discipline.
- **Pfad B Marketing, Discoverability, Visual Architecture & SBOM Text Companion Overhaul (Stand 2026-09-30):**
  - **Four-View Architectural Topology:** Integrated dual-language ASCII Four-View Topology (View 1: Envelope Schema & Payload Digest Anatomy; View 2: Atomic Staging & SFTP Batch Transport Boundary; View 3: Decentralized Typed Claim & Racing-Condition Resolution; View 4: Receiver Ingestion & Zero-Egress Security Perimeter) in `README.md` and `README_de.md` Section 2.
  - **PEP 621 SBOM Metadata Standards:** Added standard URLs for `Level 1 SBOM` and `Level 1 SBOM (Text)` to `[project.urls]` in `pyproject.toml`.
  - **Level 1 SBOM Currency:** Re-audited runtime and development dependencies Stand 2026-09-30 in `THIRD_PARTY_LICENSES.md` and `THIRD_PARTY_LICENSES.txt`, reaffirming all 10 governance invariants `INV-LOCAL-01` through `INV-SLA-10`, unprivileged user-mode `RunAsInvoker`, and 0% copyleft runtime isolation.
  - **Shields.io Badges & LLM Context Parity:** Updated Pytest test badge (48 passed | 100% green), added Level 1 SBOM text companion badge, and bumped verification stamps to `Verified-2026-09-30` across `README.md`, `README_de.md`, and `llms.txt`.
  - **Contract Test Suite Expansion:** Extended `tests/test_metadata.py` with 5 new contract tests covering the ASCII Four-View Topology parity, PEP 621 Level 1 SBOM URLs, 2026-09-30 audit date currency, and marketing ledger recency.
- **Repository-Hygiene, CI Lifecycle Workflows, Lock Defense & NOTICE Attribution (Pfad A) (2026-09-28):**
  - **CI/CD Lifecycle Workflows:** Deployed `.github/workflows/auto-assign.yml` (automated PR assignment with 5min timeout and concurrency cancel) and `.github/workflows/label-sync.yml` with `.github/labels.yml` containing the 11 standard governance labels.
  - **Multi-Host Sync-, Lock- & Cache-Defense:** Hardened `.gitignore` with canonical lock patterns (`LOCK.user.*`, `LOCK.until.*`, `LOCK.condition.*`, `.automation-lock`), host tokens (`*-IDEAPAD*`, `*-WORKSTATION.*`, `*-host-alpha.*`), and test scratch caches (`.pytest_temp/`, `.pytest_tmp*/`).
  - **PEP 621 Standardisierung:** Updated `pyproject.toml` to register `THIRD_PARTY_LICENSES.txt` in `license-files` and `[project.urls]`, and configured `[tool.pytest.ini_options]` with `addopts = "-ra -v --basetemp=.pytest_temp"` and extended `norecursedirs`.
  - **Level 1 SBOM & Transparency Audit:** Re-audited runtime and development dependencies Stand 2026-09-28 in `THIRD_PARTY_LICENSES.md` and created plain-text companion `THIRD_PARTY_LICENSES.txt`.
  - **Documentation & Badges Parity:** Synchronized `README.md`, `README_de.md`, and `llms.txt` with Stand 2026-09-28, updated verification badges and test counts.
  - **Contract Test Suite:** Expanded `tests/test_metadata.py` with tests for CI lifecycle workflows, labels manifest, plain-text license companion, `--basetemp` cache defense, and canonical lock patterns.
- **Pfad B Marketing, Discoverability & Governance Harmonization (Stand 2026-09-24):**
  - Added canonical root `NOTICE` attributing copyright to Lukas Geiger, open201miles, and open-bricks umbrella under MIT License.
  - Saturated package keywords to exactly 20 terms in `pyproject.toml` and registered `Notice` in `[project.urls]` and `license-files`.
  - Added dual reciprocal HTML anchors (`<a id="sec-01"></a>` through `<a id="sec-18"></a>`) across all 18 top-level sections in both `README.md` and `README_de.md`.
  - Added `Attribution-NOTICE` and `Verified-2026-09-24` badges to English and German README documentation.
  - Added Level 1 SBOM Invariant Cross-Reference Matrix table to `THIRD_PARTY_LICENSES.md` mapping `INV-LOCAL-01` through `INV-SLA-10` with zero external runtime dependency confirmation.
  - Added German statutory disclaimer and liability limitation notice (§ 521 BGB Gefälligkeitsrecht) in both Deutsch and English sections of `SECURITY.md`, `README.md`, `README_de.md`, and `llms.txt`.
  - Synchronized `llms.txt` with Stand 2026-09-24, referencing `NOTICE`, Level 1 SBOM, and expanded contract test suite.
  - Expanded automated contract test suite in `tests/test_metadata.py` verifying all Stand 2026-09-24 discoverability and governance invariants.

## [0.1.1] - 2026-09-18

### Added
- **CI Workflow Automation & Hardening:**
  - Deployed `.github/workflows/stale.yml` implementing automated 30-day stale issue/PR lifecycle management with `actions/stale@v9`, daily cron `30 1 * * *`, `timeout-minutes: 10`, concurrency cancel-in-progress, and least-privilege permissions (`issues: write`, `pull-requests: write`).
  - Deployed `.github/workflows/welcome.yml` implementing first-interaction greetings for new contributors with `actions/first-interaction@v3`, `timeout-minutes: 5`, concurrency cancel-in-progress, and least-privilege permissions.
- **Multi-Host Cloud-Sync & Gitignore Hardening:**
  - Hardened `.gitignore` against cloud sync conflict copies (`*conflicted copy*`, `* (Kopie)*`, `* (Copy)*`, `*-ASUS*`, `*-host-beta*`, `*-WORKSTATION*`, `*-host-alpha*`, `*-LAPTOP*`, `*-Mac Studio*`, `*-MacBook*`), canonical locks (`uv.lock`, strict preservation of `!package-lock.json`), and test caches (`.hypothesis/`, `.nyc_output/`, `node_modules/`).
- **Pytest Guardrails & Packaging Standard:**
  - Standardized `pyproject.toml` with `minversion = "7.0"` and `norecursedirs = [".git", ".pytest_cache", "__pycache__", "build", "dist"]`.
  - Added `THIRD_PARTY_LICENSES.md` to `license-files` metadata.
- **Automated Contract Tests:**
  - Expanded automated contract test suite in `tests/test_metadata.py` covering CI workflow timeouts and lifecycle automations, extended multi-host gitignore patterns, and Pytest configuration guardrails.

## [0.1.0] - 2026-09-16

### Added
- **Pfad B Discoverability & Design Overhaul:**
  - 18-point bilingual Quick Navigation anchor index across `README.md` and `README_de.md` with 100% mutual anchor parity (`<a id="..."></a>`).
  - Comprehensive Shields.io badges covering Version (0.1.0), CI status, Pytest verification, Python 3.10-3.13, Multi-OS, MIT License, SFTP/Spool transport, Third-Party Licenses (Audited), Marketing Log (Active), 48h Security SLA, Ruff style, Local-First, Zero-Egress, RunAsInvoker non-elevation, open201miles ecosystem, open-bricks umbrella, and LLM-Ready context.
  - 4 Target Developer Personas (`[PERSONA-01]` to `[PERSONA-04]`) mapping autonomous agent engineers, edge infrastructure developers, solo tool builders, and privacy/compliance officers.
  - High-Intent SEO & AI Discoverability Search Queries in English and German.
  - 10-Dimension Comparative Matrix vs. 4 Alternatives (Cloud SaaS Queues, Heavy Message Brokers, Ad-Hoc SSH Shell Scripts, Shared Cloud Folders), directly mapped to Governance Invariants `INV-LOCAL-01` through `INV-SLA-10`.
  - Dual interactive Mermaid diagrams: System Architecture Topology (`flowchart TD`) and End-to-End Delivery & Claim-ACK Lifecycle (`sequenceDiagram` with autonumbering).
  - Formal Table of 10 Governance & Runtime Invariants (`INV-LOCAL-01` to `INV-SLA-10`).
  - Sibling Tools & Ecosystem Partner Matrix linking 12 partner repositories across open201miles and open-bricks.
  - Complete Third-Party License Audit (`THIRD_PARTY_LICENSES.md`) certifying zero external runtime dependencies (`dependencies = []`), 100% pure Python standard library, Zero-Copyleft guarantee, and unprivileged user-mode execution (`RunAsInvoker`).
  - Hardened bilingual Security Policy (`SECURITY.md`) with 48h response SLA, 5-day triage SLA, private vulnerability reporting, and runtime invariants.
  - Local marketing and discoverability audit trail (`discoverability log`).
  - Machine-readable discovery context (`llms.txt`) with 2026-09-16 timestamp and test verification.
  - Multi-OS GitHub Actions CI workflow (`.github/workflows/ci.yml`) covering Linux, Windows, and macOS across Python 3.10-3.13 with ruff linting, bytecode compilation checks, and concurrency control.
  - Standard multi-host and cloud sync hygiene patterns in `.gitignore`.
  - Automated contract test suite in `tests/test_metadata.py` verifying all documentation anchors, personas, matrices, invariants, and package URLs.
- **Core Capabilities:**
  - Bounded, atomic message envelopes (`direct-beam.message/v1`) with cryptographic SHA-256 integrity digests.
  - Non-interactive batch SFTP transport with atomic staging (`.partial` -> `rename`).
  - Offline local fallback spooling mechanism.
  - Typed claim coordination (`direct-beam.claim/v1`) with resource names, path scopes, actor IDs, hostnames, and UTC expiration timestamps.
  - Typed claim acknowledgements (`direct-beam.claim-ack/v1`) binding request IDs to deterministic accept/reject decisions and human/agent readable reasons.
  - Idempotent inbox store with duplicate suppression and integrity validation.
  - Zero credential storage model relying on existing SSH agent/system keys.
  - Unprivileged user-mode operation (`RunAsInvoker`) under `%LOCALAPPDATA%` or user home directory.
