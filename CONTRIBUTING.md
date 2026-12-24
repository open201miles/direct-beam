# Contributing to direct-beam (MessageBeam)

Thank you for your interest in contributing to **direct-beam** (`open201miles/direct-beam`), the lightweight, local-first message envelope transport and distributed typed claim coordination engine for autonomous AI agents, multi-host systems, and developer machines.

[English](#english) | [Deutsch](#deutsch)

---

<a id="english"></a>
## English

### 1. Architectural Principles & Invariants

Every contribution must strictly preserve our 10 foundational system, runtime, and operational invariants:

- **100% Local-First & Zero-Egress (`INV-LOCAL-01`)**: Zero unauthorized network sockets, telemetry beacons, external analytics, or cloud relays. Network communication occurs exclusively over the operator-configured SFTP target (or local fallback spool directory). The engine operates completely air-gapped and offline-ready.
- **Unprivileged Non-Elevation Execution (`INV-UNPRIV-02`)**: Executes strictly in user mode (`RunAsInvoker`), never requiring administrative privileges, root elevation, sudo, or UAC prompts.
- **Bounded Envelopes & Subprocess Timeouts (`INV-BOUND-03`)**: Hard upper bounds on payload size (default 64 KB) and strict subprocess timeouts prevent runaway memory consumption, denial of service, and process hangs.
- **Atomic Delivery Semantics (`INV-ATOMIC-04`)**: File transport writes outbound payloads to temporary `.partial` staging files before executing atomic server-side or local file system renames (`rename`), guaranteeing all-or-nothing delivery without corrupt partial reads.
- **Idempotent Intake Ledger (`INV-IDEMP-05`)**: Deterministic deduplication by message UUID and SHA-256 payload digest in the inbox ledger. Duplicate deliveries are safely acknowledged and ignored; payload tampering triggers rejection.
- **Zero Credential Storage (`INV-SECRET-06`)**: Zero passwords, private keys, or API tokens stored in configuration files. Relies purely on the host's existing SSH agent or user-provided key paths.
- **Typed Claim Coordination (`INV-TYPED-07`)**: Native decentralized coordination protocol (`direct-beam.claim/v1` and `direct-beam.claim-ack/v1`) with resource scopes, actor IDs, and bounded UTC expiration timestamps to arbitrate multi-agent racing conditions safely.
- **Strict State Isolation (`INV-ISOL-08`)**: Local configuration, queue, and inbox stores reside safely in `%LOCALAPPDATA%` or the user home directory, strictly isolated from code repositories.
- **Pure Python Stdlib & Zero-Copyleft (`INV-AUDIT-09`)**: 100% Python Standard Library at runtime (`dependencies = []`). Permissive open-source licensing (MIT / PSF-2.0) with zero viral copyleft (GPL/AGPL) dependencies.
- **Cross-Platform Parity & 48h Security SLA (`INV-SLA-10`)**: Consistent behavior across Windows, Linux, and macOS validated via continuous integration, backed by a targeted 48-hour security response SLA under § 521 BGB.

### 2. Local Development & Setup (Plan D Workflow)

We adhere strictly to the **Plan D Local Development Standard**:
- **Source of Truth:** Canonical Git clones reside locally under `~/repos/direct-beam` (and remote GitHub `origin`).
- **Cloud Storage Role:** Cloud-synced folders serves strictly as a non-git multi-device projection/mirror, never as the primary working repository. Never initialize Git repos or commit directly inside cloud-synchronized folders.

1. **Clone the repository**:
   ```bash
   git clone https://github.com/open201miles/direct-beam.git
   cd direct-beam
   ```

2. **Create and activate a virtual environment**:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   # Linux / macOS: source .venv/bin/activate
   ```

3. **Install development dependencies**:
   ```bash
   pip install -e ".[dev]"
   ```

### 3. Testing & Verification Gates (4-Gate Protocol)

Before committing or submitting a Pull Request, verify that all four quality gates pass cleanly:

1. **Gate 1 - Full Automated Test Suite**:
   ```bash
   pytest
   ```
   All unit, contract, and metadata tests must pass (100% green).
2. **Gate 2 - Static Analysis & Linting**:
   ```bash
   ruff check .
   ```
   Zero lint warnings or errors.
3. **Gate 3 - Bytecode Compilation Verification**:
   ```bash
   python -m compileall -q src tests
   ```
   Zero syntax or compilation issues.
4. **Gate 4 - Git Diff & Formatting Cleanliness**:
   ```bash
   git diff --check
   ```
   Zero whitespace errors, untracked artifacts, or unapproved version diffs.

### 4. Version Freeze & Release Discipline

- **Strict Version Freeze (`Rule T-20260920-167562623`)**: Do not bump or increment the package version (`0.1.1`) in `pyproject.toml`, `src/direct_beam/__init__.py`, or manifests. Version bumps are strictly governed by formal release procedures. All additions must be documented under `## [Unreleased]` in `CHANGELOG.md`.
- **Conventional Commits**: Use conventional commit prefixes (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`).

### 5. Reporting Security Vulnerabilities

Please do not open public GitHub issues for security vulnerabilities. Instead, refer to our [Security Policy](SECURITY.md) and report via GitHub Private Vulnerability Reporting or, if that is not enabled for this repository, via a [detail-free security contact request](https://github.com/open201miles/direct-beam/issues/new?title=Security%20contact%20request) (only the words "Security contact request", no vulnerability details). There is no monitored security mailbox.

We aim to send an initial response within 48 hours and a technical triage assessment within 5 business days (best-effort targets, not a contractual guarantee).

### 6. Statutory Disclaimer (§ 521 BGB Gefälligkeitsrecht)

This software is provided free of charge under the MIT License. In accordance with § 521 of the German Civil Code (BGB - Schenkungs- und Gefälligkeitsrecht), liability for defects in quality and title is strictly limited to intent and gross negligence.

---

<a id="deutsch"></a>
## Deutsch

### 1. Architektonische Prinzipien & Invarianten

Jeder Beitrag muss unsere 10 grundlegenden System-, Laufzeit- und Betriebsinvarianten strikt wahren:

- **100% Local-First & Zero-Egress (`INV-LOCAL-01`)**: Keine unerlaubten ausgehenden Netzwerk-Sockets, Telemetrie, Analyse-Beacons oder Cloud-Relays. Netzwerkkommunikation findet ausschließlich mit dem vom Operator konfigurierten SFTP-Ziel (oder lokalen Fallback-Spool) statt. Die Engine arbeitet vollständig offline-fähig.
- **Nicht-privilegierte Ausführung (`INV-UNPRIV-02`)**: Strikter Benutzermodus (`RunAsInvoker`), niemals Administrator- oder Root-Rechte, Sudo oder UAC-Prompts erforderlich.
- **Begrenzte Envelopes & Subprozess-Timeouts (`INV-BOUND-03`)**: Feste Obergrenzen für Nutzlastgrößen (Standard 64 KB) und strikte Subprozess-Timeouts verhindern Speichererschöpfung, Denial of Service und hängende Prozesse.
- **Atomare Übermittlungssemantik (`INV-ATOMIC-04`)**: Dateitransport schreibt ausgehende Payloads in temporäre `.partial`-Dateien, bevor ein atomarer Dateisystem-Rename (`rename`) ausgeführt wird, was eine Alles-oder-Nichts-Zustellung ohne unvollständige Teildateien garantiert.
- **Idempotentes Eingangs-Ledger (`INV-IDEMP-05`)**: Deterministische Deduplizierung anhand von Nachrichten-UUID und SHA-256-Payload-Prüfsumme im Posteingangs-Ledger. Mehrfachübertragungen werden sicher bestätigt und ignoriert; Datenmanipulation führt zur Ablehnung.
- **Null Credential-Speicherung (`INV-SECRET-06`)**: Keine Speicherung von Passwörtern, privaten Schlüsseln oder API-Tokens in Konfigurationsdateien. Ausschließliche Nutzung bestehender SSH-Agenten oder benutzerkonfigurierter Schlüsselpfade.
- **Typisierte Claim-Koordination (`INV-TYPED-07`)**: Natives dezentrales Koordinationsprotokoll (`direct-beam.claim/v1` und `direct-beam.claim-ack/v1`) mit Ressourcen-Scopes, Akteur-IDs und begrenzten UTC-Ablaufzeitstempeln zur sicheren Auflösung von Multi-Agenten-Rennbedingungen.
- **Strikte Zustandstrennung (`INV-ISOL-08`)**: Lokale Konfiguration, Warteschlange und Posteingangsspeicher liegen isoliert in `%LOCALAPPDATA%` oder dem Nutzer-Home-Verzeichnis, vollständig getrennt von Code-Repositories.
- **Reine Python-Standardbibliothek & Zero-Copyleft (`INV-AUDIT-09`)**: 100% Python-Standardbibliothek zur Laufzeit (`dependencies = []`). Freie Open-Source-Lizenzierung (MIT / PSF-2.0) ohne virale Copyleft-Abhängigkeiten (GPL/AGPL).
- **Plattformunabhängigkeit & 48h-Sicherheits-SLA (`INV-SLA-10`)**: Einheitliches Verhalten unter Windows, Linux und macOS, kontinuierlich über CI verifiziert, abgesichert durch ein angestrebtes 48-Stunden-Sicherheits-Reaktions-SLA gemäß § 521 BGB.

### 2. Lokale Entwicklung & Setup (Plan D Workflow)

Wir befolgen strikt den **Plan D Entwicklungsstandard**:
- **Source of Truth:** Kanonische Git-Klone liegen lokal unter `~/repos/direct-beam` (und Remote GitHub `origin`).
- **Cloud-Speicher-Rolle:** Cloud-Synchronisierungsordner dient ausschließlich als gitloser Multi-Device-Spiegel, niemals als primärer Arbeitsordner. Niemals Git-Repositories direkt in Cloud-Synchronisationsordnern initialisieren oder committen.

1. **Repository klonen**:
   ```bash
   git clone https://github.com/open201miles/direct-beam.git
   cd direct-beam
   ```

2. **Virtuelle Umgebung anlegen und aktivieren**:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   # Linux / macOS: source .venv/bin/activate
   ```

3. **Entwicklungsabhängigkeiten installieren**:
   ```bash
   pip install -e ".[dev]"
   ```

### 3. Test- & Verifikations-Gates (4-Stufen-Protokoll)

Vor jedem Commit oder Pull Request muss die Einhaltung aller vier Qualitäts-Gates verifiziert werden:

1. **Gate 1 - Vollständige automatisierte Testsuite**:
   ```bash
   pytest
   ```
   Alle Unit-, Contract- und Metadaten-Tests müssen erfolgreich sein (100% grün).
2. **Gate 2 - Statische Codeanalyse & Linting**:
   ```bash
   ruff check .
   ```
   Keine Lint-Warnungen oder Fehler.
3. **Gate 3 - Bytecode-Kompilierung**:
   ```bash
   python -m compileall -q src tests
   ```
   Keine Syntax- oder Kompilierungsfehler.
4. **Gate 4 - Git-Diff- & Format-Prüfung**:
   ```bash
   git diff --check
   ```
   Keine Whitespace-Fehler, untrackten Artefakte oder unautorisierten Versionsänderungen.

### 4. Versions-Freeze & Release-Disziplin

- **Strikter Versions-Freeze (`Regel T-20260920-167562623`)**: Die Paketversion (`0.1.1`) in `pyproject.toml`, `src/direct_beam/__init__.py` oder Manifesten darf nicht verändert werden. Versionserhöhungen unterliegen formalen Release-Prozessen. Alle Änderungen müssen unter `## [Unreleased]` in `CHANGELOG.md` erfasst werden.
- **Conventional Commits**: Verwende standardisierte Commit-Präfixe (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`).

### 5. Sicherheitsmeldungen & SLA

Bitte eröffne keine öffentlichen GitHub-Issues für Sicherheitslücken. Nutze stattdessen GitHub Private Vulnerability Reporting oder, falls das für dieses Repository nicht aktiviert ist, eine [detailfreie Kontaktanfrage](https://github.com/open201miles/direct-beam/issues/new?title=Security%20contact%20request) (nur die Worte "Security contact request", keine Details zur Lücke). Es gibt kein überwachtes Security-Postfach.

Wir streben eine Eingangsbestätigung innerhalb von 48 Stunden sowie eine technische Ersteinstufung innerhalb von 5 Werktagen an (Bemühensziele, keine vertragliche Garantie).

### 6. Gesetzlicher Hinweis & Haftungsbeschränkung (§ 521 BGB Gefälligkeitsrecht)

Die Bereitstellung dieser Software erfolgt unentgeltlich unter den Bedingungen der MIT-Lizenz. Gemäß § 521 BGB (Haftung des Schenkers) ist die Haftung für Sach- und Rechtsmängel auf Vorsatz und grobe Fahrlässigkeit beschränkt.
