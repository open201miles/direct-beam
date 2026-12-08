![direct-beam banner](assets/banner.png)
<!-- alternate banner: assets/banner-b.png (swap on occasion) -->

[English](README.md) · [Deutsch](README_de.md)

# direct-beam (MessageBeam)

> Bounded, atomic peer message envelopes and typed claim coordination over an existing SFTP/SSH path

[![Version 0.1.1](https://img.shields.io/badge/Version-0.1.1-orange.svg)](https://github.com/open201miles/direct-beam/releases)
[![CI](https://img.shields.io/badge/CI-passing-brightgreen.svg)](https://github.com/open201miles/direct-beam/actions)
[![Pytest](https://img.shields.io/badge/Pytest-61%20passed%20%7C%20100%25-brightgreen.svg)](https://github.com/open201miles/direct-beam)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![Platforms](https://img.shields.io/badge/Platforms-Linux%20%7C%20Windows%20%7C%20macOS-blue.svg)](https://github.com/open201miles/direct-beam)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Transport: SFTP / Spool](https://img.shields.io/badge/Transport-SFTP%20%7C%20Fallback%20Spool-blueviolet.svg)](https://github.com/open201miles/direct-beam)
[![Third-Party Licenses: Audited](https://img.shields.io/badge/Third--Party%20Licenses-Audited-brightgreen.svg)](THIRD_PARTY_LICENSES.md)
[![Level 1 SBOM: Plain Text](https://img.shields.io/badge/Level%201%20SBOM-Plain%20Text-blue.svg)](THIRD_PARTY_LICENSES.txt)
[![Security SLA: 48h](https://img.shields.io/badge/Security%20SLA-48h%20Response%20%7C%205d%20Triage-blue.svg)](SECURITY.md)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Security: Local-First](https://img.shields.io/badge/Security-Local--First-green.svg)](SECURITY.md)
[![Privacy: Zero-Egress](https://img.shields.io/badge/Privacy-Zero--Egress-success.svg)](SECURITY.md)
[![Non-Elevation](https://img.shields.io/badge/Elevation-User--Mode%20(RunAsInvoker)-informational.svg)](SECURITY.md)
[![Ecosystem: open201miles](https://img.shields.io/badge/Ecosystem-open201miles-blue.svg)](https://github.com/open201miles)
[![Umbrella: open-bricks](https://img.shields.io/badge/Umbrella-open--bricks-purple.svg)](https://github.com/open-bricks)
[![Discovery: llms.txt](https://img.shields.io/badge/Discovery-llms.txt-blue.svg)](llms.txt)
[![Attribution: NOTICE](https://img.shields.io/badge/Attribution-NOTICE-blue.svg)](NOTICE)
[![Contributing: Guidelines](https://img.shields.io/badge/Contributing-Guidelines-blue.svg)](CONTRIBUTING.md)
[![Statutory Notice: § 521 BGB](https://img.shields.io/badge/Statutory%20Notice-%C2%A7%20521%20BGB-informational.svg)](SECURITY.md)
[![Verified: 2026-10-30](https://img.shields.io/badge/Verified-2026--10--30-brightgreen.svg)](https://github.com/open201miles/direct-beam)

**direct-beam** (user-facing product name: **MessageBeam**) is a lightweight, local-first, zero-egress message transport and distributed claim coordination tool. It enables autonomous AI agents, automated multi-host systems, and developer machines to exchange bounded, atomic message envelopes over an existing SFTP, SSH, or Tailscale path without hosted servers, cloud message queues, remote shell commands, or credential persistence.

> [!NOTE]
> For AI agents, crawlers, and automated indexers, machine-readable summary metadata and discovery context are available in [llms.txt](llms.txt).

---

## Quick Navigation

1. [Features & Highlights](#1-features)
2. [Architecture & Core Concepts](#2-architecture)
3. [Target Personas & Discoverability](#3-target-personas--discoverability)
4. [Comparative Matrix vs. Alternatives](#4-comparative-matrix-vs-alternatives)
5. [Dual Mermaid Diagrams](#5-dual-mermaid-diagrams)
6. [Governance & Runtime Invariants](#6-governance--runtime-invariants)
7. [Envelope Protocol & Claim Coordination](#7-envelope-protocol--claim-coordination)
8. [Installation & Requirements](#8-installation)
9. [Quick Start](#9-quick-start)
10. [Command-Line Interface](#10-command-line-interface)
11. [Configuration & Transport Settings](#11-configuration)
12. [Python API & SDK Integration](#12-python-api--sdk-integration)
13. [State Management & Offline Fallback Spool](#13-state-management)
14. [Security Model & Threat Mitigation](#14-security-model)
15. [Ecosystem & Sibling Tools](#15-ecosystem--sibling-tools)
16. [Third-Party Licenses & Transparency](#16-third-party-licenses--transparency)
17. [Security Policy & Liability](#17-security-policy--liability)
18. [Verification & Test Suite](#18-verification--test-suite)

---

<a id="sec-01"></a><a id="1-features"></a>
<a id="features"></a>
## 1. Features & Highlights

- **Zero External Runtime Dependencies:** Built strictly using the Python Standard Library (`dependencies = []`). Zero package bloat, zero transitive supply-chain attack surface.
- **Atomic Delivery Semantics:** Envelopes are written locally and uploaded remotely as temporary files (`*.partial`) before committing via atomic file system renames (`rename`).
- **Zero Shell Command Injections:** Operates purely through SFTP batch mode (`sftp -b`). Never calls `ssh host cmd`, never spawns remote interactive shells, and never passes user text to shell interpreters.
- **Typed Claim & ACK Coordination:** Built-in protocol for decentralized coordination (`direct-beam.claim/v1` and `direct-beam.claim-ack/v1`) with bounded TTL and UTC expiration timestamps to resolve multi-agent racing edits.
- **Idempotent Inbox Store:** Deterministic deduplication by message ID and SHA-256 payload digest. Duplicate deliveries are safely ignored; payload tampering triggers rejection.
- **Zero Credential Persistence:** Relies exclusively on the host's existing SSH agent or key configuration. No passwords, private keys, or tokens are ever stored in configuration files.
- **Unprivileged User Mode (`RunAsInvoker`):** Runs entirely within user space without administrative, root, or sudo elevation.
- **Bounded Envelopes & Timeouts:** Strict 64 KB default payload limit and configurable subprocess timeouts prevent runaway memory consumption and process hangs.
- **Dual CLI Names:** Canonical `direct-beam` command and user-friendly `message-beam` alias for developer ergonomics.

---

<a id="sec-02"></a><a id="2-architecture"></a>
<a id="architecture"></a>
## 2. Architecture & Core Concepts

```
+-------------------------------------------------------------------------+
|                              LOCAL HOST                                 |
|                                                                         |
|   +---------------------+             +-----------------------------+   |
|   |  Agent Worker / CLI |             |    InboxStore Ledger        |   |
|   +----------+----------+             +--------------^--------------+   |
|              |                                       |                  |
|              | build_message()                       | import_file()    |
|              v                                       |                  |
|   +---------------------+             +--------------+--------------+   |
|   | Local Outbox Queue  |             |      Local Inbox Spool      |   |
|   |   (atomic .partial) |             |     (idempotent SHA-256)    |   |
|   +----------+----------+             +--------------^--------------+   |
+--------------|---------------------------------------|------------------+
               |                                       |
     SFTP Batch Mode (put -> rename)                   |
               v                                       |
+------------------------------------------------------|------------------+
|                              REMOTE PEER             |                  |
|                                                      |                  |
|   +--------------------------------------------------+--------------+   |
|   |                Remote Inbox Directory                           |   |
|   |  1. Upload:  remote_inbox/msg-uuid.json.partial                 |   |
|   |  2. Atomic:  rename .partial -> remote_inbox/msg-uuid.json      |   |
|   +-----------------------------------------------------------------+   |
+-------------------------------------------------------------------------+
```

`direct-beam` isolates message preparation, transport delivery, and receiver ingestion:
1. **Sender Construction:** The caller packages text or external payload locators into a versioned JSON envelope (`direct-beam.message/v1`) with cryptographic SHA-256 digests.
2. **Outbox Staging:** The envelope is written atomically to the local outbox directory (`state_dir/queue`).
3. **Transport Dispatch:** When direct transport is enabled, an SFTP batch script uploads the envelope to `remote_inbox/<id>.json.partial` and executes an atomic server-side `rename` to `<id>.json`.
4. **Receiver Ingestion:** The recipient's agent or cron imports the envelope via `InboxStore.import_file()`, validating integrity, enforcing body limits, deduplicating against the intake ledger, and notifying consumer routines.

### ASCII Architectural Topology (Four-View Projection)

```text
========================================================================================
                      direct-beam: Four-View Architectural Topology
========================================================================================

[VIEW 1: ENVELOPE SCHEMA & PAYLOAD DIGEST ANATOMY]
  +----------------------------------------------------------------------------------+
  | direct-beam Envelope Protocol (direct-beam.message/v1 / .claim/v1 / .claim-ack)  |
  | - Explicit Fields: id (UUIDv4), timestamp (ISO UTC), sender, recipient, type     |
  | - Bounded Payload: inline body (max 64 KB) OR typed locator (scheme, digest)     |
  | - SHA-256 Digest: deterministic hash validation over canonical payload           |
  | - Pure Python Stdlib: zero third-party JSON/crypto dependencies (json, hashlib)  |
  +----------------------------------------------------------------------------------+
                                           |
                                           | (build_message / build_claim_message)
                                           v
[VIEW 2: ATOMIC STAGING & SFTP BATCH TRANSPORT BOUNDARY]
  +----------------------------------------------------------------------------------+
  | Transport Execution Engine (SftpTransport / FallbackSpoolTransport)              |
  | - Local Staging: outbox_dir/msg-<uuid>.json.partial (atomic local write)         |
  | - Transport Dispatch: SFTP non-interactive batch script (sftp -b <batch_file>)   |
  | - Zero Shell Execution: NO 'ssh host cmd' / NO remote interactive bash/sh calls  |
  | - Server-Side Atomic Commit: put to *.partial -> rename to final *.json          |
  +----------------------------------------------------------------------------------+
                                           |
                                           | (Point-to-point remote filesystem drop)
                                           v
[VIEW 3: DECENTRALIZED TYPED CLAIM & RACING-CONDITION RESOLUTION]
  +----------------------------------------------------------------------------------+
  | Claim Coordination Engine (direct-beam.claim/v1 & claim-ack/v1)                  |
  | - Resource Scope Binding: specifies resource identifier, actor, host, and TTL    |
  | - Bounded Lease TTL: automatic UTC expiration (fails closed on expired claims)   |
  | - Deterministic Decision ACK: granted / denied / conflict with structured reason  |
  | - Multi-Agent Race Defense: prevents parallel conflicting writes across hosts     |
  +----------------------------------------------------------------------------------+
                                           |
                                           | (import_file / InboxStore intake)
                                           v
[VIEW 4: RECEIVER INGESTION & ZERO-EGRESS SECURITY PERIMETER]
  +----------------------------------------------------------------------------------+
  | InboxStore & Intake Ledger Engine (%LOCALAPPDATA% / state_dir/inbox)             |
  | - Deterministic Deduplication: message ID & SHA-256 digest tracked in ledger     |
  | - Tamper Defense: payload mismatch raises ValueError; malformed envelopes fail   |
  | - RunAsInvoker User Mode: 100% unprivileged execution without root/admin rights  |
  | - Zero External Egress: traffic strictly bounded to pre-configured SSH/SFTP path |
  +----------------------------------------------------------------------------------+
========================================================================================
```

---

<a id="sec-03"></a><a id="3-target-personas--discoverability"></a>
<a id="target-personas--discoverability"></a>
## 3. Target Personas & Discoverability

### Target Personas

- **[PERSONA-01] Autonomous AI Agent Framework & Multi-Agent Swarm Engineers:**
  * **Context:** Operating distributed AI agents across heterogeneous machines (e.g., Workstation, Laptop, Cloud VM) requiring coordination.
  * **Pain Point:** Heavy message brokers (RabbitMQ, Kafka) require central cluster management and open ports; ad-hoc SSH commands (`ssh host 'echo ...'`) create race conditions and shell injection hazards.
  * **How direct-beam Solves It:** Provides clean Python SDK and CLI primitives for atomic file drop, typed claims with TTLs, and idempotent inbox intake over existing SSH tunnels.

- **[PERSONA-02] Multi-Host & Edge Infrastructure Systems Engineers:**
  * **Context:** Managing synchronized workflows across private edge nodes, local development rigs, and lab servers.
  * **Pain Point:** Cloud storage sync solutions (Dropbox, cloud sync) generate unpredictable conflict copies (`*-conflict-*`) during simultaneous writes.
  * **How direct-beam Solves It:** Delivers atomic, point-to-point batch files without intermediate cloud synchronization layers or file collisions.

- **[PERSONA-03] Solo Developers & Tool Builders:**
  * **Context:** Writing automated nightly pipelines and maintenance scripts that report status back to a central workstation.
  * **Pain Point:** Cloud SaaS queues (AWS SQS, Google PubSub) require account credentials, credit cards, vendor SDKs, and network egress outside local LANs.
  * **How direct-beam Solves It:** Installs with zero external dependencies (`pip install direct-beam`), leverages existing SSH key pairs, and runs locally.

- **[PERSONA-04] Privacy, Security & Compliance Officers:**
  * **Context:** Reviewing autonomous tooling for corporate or air-gapped environments.
  * **Pain Point:** Hidden telemetry, cloud relays, and scripts requesting root/admin privileges violate security policies.
  * **How direct-beam Solves It:** Guarantees 100% local-first and zero-egress execution, unprivileged `RunAsInvoker` user mode, zero credential storage, and a complete SPDX license audit.

### High-Intent Search Queries

- *"python sftp message transport local-first"*
- *"atomic peer message envelope ssh sftp python"*
- *"distributed agent claim coordination ttl python"*
- *"zero egress peer to peer messaging sftp"*
- *"lightweight message queue over existing ssh route"*
- *"python atomic file exchange without cloud broker"*
- *"open201miles direct-beam message-beam"*

---

<a id="sec-04"></a><a id="4-comparative-matrix-vs-alternatives"></a>
<a id="comparative-matrix-vs-alternatives"></a>
## 4. Comparative Matrix vs. Alternatives

| Technical Dimension / Invariant | direct-beam (`MessageBeam`) | Cloud SaaS Queues (AWS SQS / PubSub) | Heavy Message Brokers (Kafka / RabbitMQ) | Ad-Hoc SSH Shell Scripts (`ssh "echo ..."`) | Shared Cloud Folders (Cloud Sync / Dropbox) |
|---|---|---|---|---|---|
| **INV-LOCAL-01 Local-First & Zero Egress** | **100% Local / Direct Peer** | Cloud Only (Mandatory Egress) | Host-dependent / Heavyweight | Local / Direct Peer | Cloud Sync Relay Required |
| **INV-UNPRIV-02 RunAsInvoker User Mode** | **Strictly Unprivileged** | IAM / Cloud Tokens | Often requires Daemons/Root | Risk of elevated shell commands | Unprivileged Client Daemon |
| **INV-BOUND-03 Bounded Envelopes & Timeouts** | **Strict Bounds (64 KB / Timeouts)** | Configurable / SaaS Caps | High Memory / Buffer limits | Unbounded / Process hangs | File-size bounded |
| **INV-ATOMIC-04 Atomic Delivery Semantics** | **Verified (`.partial` + rename)** | At-least-once / Deduplication | Partition Offset Semantics | Non-atomic (Partial writes) | Eventual Consistency / Conflicts |
| **INV-IDEMP-05 Idempotent Intake Ledger** | **Built-in SHA-256 Digest Ledger** | Message Deduplication ID | Consumer-managed Offsets | None (Duplicate appends) | Conflict Copies Created |
| **INV-SECRET-06 Zero Credential Storage** | **Zero (Reuses SSH Agent/Keys)** | Cloud Secret Storage | SASL / TLS / Passwords | Hardcoded keys in scripts | OAuth Token Storage |
| **INV-TYPED-07 Typed Claim Coordination** | **Native (`claim` + `claim-ack` + TTL)** | Custom Application Logic | Zookeeper / Raft required | None (Fragile lockfiles) | None (Generates file conflicts) |
| **INV-ISOL-08 Strict State Isolation** | **`%LOCALAPPDATA%` / Home Directory** | Cloud Infrastructure | Broker Disk Spool | Working directory pollution | Synced Working Tree |
| **INV-AUDIT-09 Pure Stdlib & Zero Copyleft** | **100% Python Stdlib (0 Deps)** | Multi-MB Vendor SDKs | Heavy Runtimes / JVM / Erlang | Shell utilities (bash/ssh) | Proprietary Client Daemons |
| **INV-SLA-10 Cross-Platform Multi-OS Parity** | **Windows, Linux, macOS (48h SLA)** | Cloud API Agnostic | Platform specific setup | Bash / Linux specific | Windows / macOS focused |

---

<a id="sec-05"></a><a id="5-dual-mermaid-diagrams"></a>
<a id="dual-mermaid-diagrams"></a>
## 5. Dual Mermaid Diagrams

### System Architecture Topology (`flowchart TD`)

```mermaid
flowchart TD
    subgraph CLIENTS["1. Clients & Autonomous Agents"]
        AgentA["Agent Worker A (WORKSTATION)"]
        AgentB["Agent Worker B (LAPTOP / Edge)"]
        CLI["direct-beam / message-beam CLI"]
        PythonAPI["Python SDK (InboxStore, build_message)"]
        AgentA --> PythonAPI
        AgentB --> CLI
    end

    subgraph SECURITY["2. Validation & Security Boundaries"]
        Val["Schema & Bounds Validator"]
        Hash["SHA-256 Digest Generator"]
        Sanitize["POSIX Path & Shell Injection Guard"]
        PythonAPI --> Val
        CLI --> Val
        Val --> Hash
        Val --> Sanitize
    end

    subgraph STATE["3. Local Storage & State Engine (%LOCALAPPDATA%)"]
        Outbox["Outbox Queue (/queue)"]
        Inbox["Inbox Store (/inbox)"]
        Ledger["Deterministic Intake Ledger"]
        Claims["Active Claims & Expiration Registry"]
        Hash --> Outbox
        Inbox --> Ledger
        Ledger --> Claims
    end

    subgraph TRANSPORT["4. Transport Layer (Non-Elevation / RunAsInvoker)"]
        SFTP["SftpTransport (Batch-Mode Only)"]
        Spool["FallbackSpoolTransport (Local Dir)"]
        Outbox --> SFTP
        Outbox --> Spool
    end

    subgraph REMOTE["5. Remote Peer Inbox & Atomic Placement"]
        Partial["1. Stage Upload (message.json.partial)"]
        AtomicRename["2. Atomic Rename (message.json)"]
        PeerInbox["Peer Inbox Directory"]
        SFTP --> Partial
        Spool --> Partial
        Partial --> AtomicRename
        AtomicRename --> PeerInbox
        PeerInbox --> Inbox
    end
```

### End-to-End Delivery & Claim-ACK Lifecycle (`sequenceDiagram`)

```mermaid
sequenceDiagram
    autonumber
    actor Alice as Agent Alice (Claimant)
    participant OutStore as Alice Local Store
    participant Transport as SFTP Batch Transport
    participant TargetFS as Remote Peer Filesystem
    participant InStore as Bob Inbox Store
    actor Bob as Agent Bob (Responder)

    Alice->>OutStore: build_claim_message(resource="repo", ttl=300s)
    OutStore->>OutStore: Validate schema, compute SHA-256, save outbound
    OutStore->>Transport: deliver(outbound_path, message_id)
    Transport->>TargetFS: Upload to remote_inbox/msg.json.partial
    Transport->>TargetFS: Atomic SFTP rename to msg.json
    Note over TargetFS,InStore: Zero SSH remote-command execution - pure batch rename
    InStore->>TargetFS: Scan & import_file(remote_path)
    InStore->>InStore: Verify integrity digest & check duplicate ledger
    InStore->>Bob: Deliver parsed claim envelope
    Bob->>Bob: Evaluate resource availability & lock state
    Bob->>InStore: build_claim_ack_message(accepted=True, request_id)
    InStore->>Transport: deliver(ack_path, ack_id)
    Transport->>TargetFS: Upload ack.json.partial -> rename ack.json
    TargetFS->>OutStore: import_file(ack_path)
    OutStore->>Alice: Claim confirmed with UTC expiry timestamp
```

---

<a id="sec-06"></a><a id="6-governance--runtime-invariants"></a>
<a id="governance--runtime-invariants"></a>
## 6. Governance & Runtime Invariants

| Invariant | Category | Description | Verification Method |
|---|---|---|---|
| `INV-LOCAL-01` | Local-First & Zero-Egress | 100% offline-ready; network communication exists solely with the user-specified SFTP peer. | Zero cloud endpoints in source; offline test suite passes. |
| `INV-UNPRIV-02` | Unprivileged User Mode (`RunAsInvoker`) | All CLI commands and background routines operate strictly in unprivileged user space. | Runs in standard user context without admin/root tokens. |
| `INV-BOUND-03` | Bounded Envelopes & Timeouts | Hard upper bounds on envelope size (default 64 KB) and strict subprocess timeouts prevent resource exhaustion. | Enforced in `validate_message()` and subprocess execution. |
| `INV-ATOMIC-04` | Atomic Delivery Semantics | Reliable file transport through `.partial` upload staging and server-side atomic `rename`. | Verified via atomic unit tests in `test_direct_beam.py`. |
| `INV-IDEMP-05` | Idempotent Intake Ledger | Deterministic deduplication by message ID and SHA-256 digest in the inbox ledger. | Validated in `test_inbox_import_is_idempotent`. |
| `INV-SECRET-06` | Zero Credential Storage | No password or private key persistence in configuration; relies purely on existing SSH agent/system keys. | Validated via `test_default_config_is_secret_free`. |
| `INV-TYPED-07` | Typed Claim Coordination | Structured claim and claim-ack envelopes with TTL and UTC expiration for multi-agent contention management. | Tested in `test_typed_claim_*` test cases. |
| `INV-ISOL-08` | Strict State Isolation | Local state, queue, and inbox stores reside safely in `%LOCALAPPDATA%` or user home, isolated from repositories. | Isolated under `config_path().parent / "state"`. |
| `INV-AUDIT-09` | Complete SPDX Audit Transparency | 100% Python standard library at runtime; zero external runtime dependencies and zero copyleft risks. | Audited in `THIRD_PARTY_LICENSES.md` (`dependencies = []`). |
| `INV-SLA-10` | Cross-Platform Parity & SLA | Consistent behavior across Windows, Linux, and macOS with committed 48h response SLA. | Multi-OS CI matrix and bilingual `SECURITY.md`. |

---

<a id="sec-07"></a><a id="7-envelope-protocol--claim-coordination"></a>
<a id="envelope-protocol--claim-coordination"></a>
## 7. Envelope Protocol & Claim Coordination

### Envelope Schema (`direct-beam.message/v1`)

```json
{
  "schema": "direct-beam.message/v1",
  "id": "e0b8e6a2-6f29-4b6e-a342-8e3d64c1b9a1",
  "sender": "host-alpha",
  "recipient": "host-beta",
  "sent_at": "2026-09-16T04:45:00Z",
  "content_type": "text/plain; charset=utf-8",
  "body": "Synchronization routine completed successfully.",
  "payload_locator": null,
  "sha256": "4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a"
}
```

### Claim Envelope (`direct-beam.claim/v1`)

Claims reserve a resource or path scope for a bounded duration:

```json
{
  "claim_id": "c1a2b3c4-0000-4000-8000-000000000001",
  "request_id": "r1a2b3c4-0000-4000-8000-000000000002",
  "resource": "skills-library",
  "path_scope": "skills/dev",
  "claimant": {
    "actor": "codex",
    "host": "host-alpha"
  },
  "issued_at": "2026-09-16T04:45:00Z",
  "ttl_seconds": 300,
  "expires_at": "2026-09-16T04:50:00Z"
}
```

### Claim Acknowledgement Envelope (`direct-beam.claim-ack/v1`)

```json
{
  "ack_id": "a1b2c3d4-0000-4000-8000-000000000003",
  "claim_id": "c1a2b3c4-0000-4000-8000-000000000001",
  "request_id": "r1a2b3c4-0000-4000-8000-000000000002",
  "responder": {
    "actor": "claude",
    "host": "host-beta"
  },
  "accepted": true,
  "reason": "resource scope granted without contention",
  "responded_at": "2026-09-16T04:45:05Z"
}
```

---

<a id="sec-08"></a><a id="8-installation"></a>
<a id="installation"></a>
## 8. Installation & Requirements

### System Requirements
- Python 3.10, 3.11, 3.12, or 3.13
- Operating System: Windows 10/11, Linux (Ubuntu, Debian, Fedora, Arch), macOS 12+
- OpenSSH client (`sftp`) configured in system PATH (for live peer transport)

### Installation

```bash
# Standard installation
pip install direct-beam

# Editable development mode
git clone https://github.com/open201miles/direct-beam.git
cd direct-beam
pip install -e ".[dev]"
```

---

<a id="sec-09"></a><a id="9-quick-start"></a>
<a id="quick-start"></a>
## 9. Quick Start

### 1. Initialize Configuration
```bash
# Windows (PowerShell)
$env:PYTHONIOENCODING = 'utf-8'
direct-beam init --sender host-alpha

# Linux / macOS
direct-beam init --sender LAPTOP-DEV
```

### 2. Validate Configuration
```bash
direct-beam config validate
```

### 3. Check Status
```bash
message-beam status
```

---

<a id="sec-10"></a><a id="10-command-line-interface"></a>
<a id="command-line-interface"></a>
## 10. Command-Line Interface

`direct-beam` and `message-beam` provide an intuitive set of subcommands:

```text
direct-beam init --sender <NAME>
    Initialize configuration template under %LOCALAPPDATA%\direct-beam\config.json.

direct-beam config validate
    Verify configuration integrity, path safety, and timeout bounds.

direct-beam status
    Display sender identity, transport status, and inbox/outbox counts.

direct-beam send --to <PEER> --text <MESSAGE>
    Stage and deliver an atomic text envelope.

direct-beam send --to <PEER> --payload-locator <LOCATOR> --payload-sha256 <HASH>
    Stage an envelope referencing a pre-shared payload locator with verified hash.

direct-beam claim --to <PEER> --resource <NAME> --path-scope <SCOPE> --claimant-actor <ACTOR> --claimant-host <HOST> --ttl-seconds <SEC>
    Issue a structured resource contention claim.

direct-beam claim-ack --to <PEER> --claim-id <UUID> --request-id <UUID> --responder-actor <ACTOR> --responder-host <HOST> [--decline] --reason <REASON>
    Acknowledge or decline a resource claim.

direct-beam inbox list
    List received envelopes in the local inbox.

direct-beam read <MESSAGE_ID>
    Read and display the verified content of an envelope.

direct-beam ack <MESSAGE_ID>
    Acknowledge an imported envelope, moving it to the processed state.
```

---

<a id="sec-11"></a><a id="11-configuration"></a>
<a id="configuration"></a>
## 11. Configuration & Transport Settings

The active configuration file is stored outside the Git repository in user space:
- Windows: `%LOCALAPPDATA%\direct-beam\config.json`
- Linux / macOS: `~/.config/direct-beam/config.json` (or via `DIRECT_BEAM_CONFIG` environment variable)

```json
{
  "schema": "direct-beam.config/v1",
  "sender": "host-alpha",
  "state_dir": "<LOCALAPPDATA>\\direct-beam\\state",
  "transport": {
    "enabled": false,
    "target": "remote-peer-alias",
    "remote_inbox": "direct-beam/inbox",
    "sftp_command": ["sftp", "-b", "{batch_path}", "{target}"],
    "timeout_seconds": 20
  },
  "fallback_spool": {
    "enabled": false,
    "directory": ""
  },
  "limits": {
    "max_body_bytes": 65536
  }
}
```

> [!IMPORTANT]
> Keep `transport.enabled: false` until your SFTP peer route has been verified independently via SSH/SFTP CLI. Do not put private keys or passwords in `config.json`; use your established SSH agent or SSH config aliases.

---

<a id="sec-12"></a><a id="12-python-api--sdk-integration"></a>
<a id="python-api--sdk-integration"></a>
## 12. Python API & SDK Integration

`direct-beam` can be seamlessly embedded into Python agent frameworks:

```python
from pathlib import Path
from direct_beam.core import InboxStore, build_message, build_claim_message, parse_claim_message
from direct_beam.transport import SftpTransport

# 1. Initialize local store
store = InboxStore(Path("~/.direct-beam/state").expanduser(), max_body_bytes=65536)

# 2. Build a message envelope
msg = build_message(
    sender="host-alpha",
    recipient="host-beta",
    text="Task complete: data synced."
)
outbound_file = store.save_outbound(msg)

# 3. Deliver via configured transport
# transport = SftpTransport(config)
# transport.deliver(outbound_file, msg.id)

# 4. Import on the receiver side
imported_msg, is_new = store.import_file(outbound_file)
if is_new:
    print(f"Received new message: {imported_msg.envelope['body']}")
```

---

<a id="sec-13"></a><a id="13-state-management"></a>
<a id="state-management"></a>
## 13. State Management & Offline Fallback Spool

All persistent state is maintained strictly within local file directories under `state_dir`:
- `state_dir/queue/`: Outbound envelopes waiting for transport delivery.
- `state_dir/inbox/`: Successfully imported and verified inbound envelopes.
- `state_dir/archive/`: Processed or acknowledged historical envelopes.

When direct SFTP connectivity is unavailable, the `fallback_spool` option allows atomic staging into an alternate shared or local directory via `FallbackSpoolTransport`.

---

<a id="sec-14"></a><a id="14-security-model"></a>
<a id="security-model"></a>
## 14. Security Model & Threat Mitigation

- **No Remote Shells:** Unlike ad-hoc SSH automation, `direct-beam` never executes commands on the remote machine. It strictly executes SFTP batch directives (`put`, `rename`).
- **Path Sanitization:** Remote inbox paths are checked against shell escape characters, quotes, and directory traversal (`..`).
- **Integrity Digest:** All messages include an absolute SHA-256 digest calculated over the UTF-8 body. In-flight modifications cause immediate import rejection.
- **Fail-Closed Delivery:** Network disconnects or SFTP errors leave messages safely queued in the local outbox without data loss.

---

<a id="sec-15"></a><a id="15-ecosystem--sibling-tools"></a>
<a id="ecosystem--sibling-tools"></a>
## 15. Ecosystem & Sibling Tools

`direct-beam` integrates into the broader **open201miles** and **open-bricks** tooling family:

| Repository | Focus | Synergy with direct-beam |
|---|---|---|
| [open201miles/clutch](https://github.com/open201miles/clutch) | Provider-Neutral LLM Router | Multi-agent task dispatch and model routing |
| [open201miles/lock-master](https://github.com/open201miles/lock-master) | Canonical Lock Governance | Local-first lock enforcement and claim verification |
| [open201miles/ticket-master](https://github.com/open201miles/ticket-master) | Queue & Task Coordination | Persistent queue ticketing across autonomous agents |
| [open201miles/system-gap-master](https://github.com/open201miles/system-gap-master) | Multi-Host Gap Reconciliation | Cross-system synchronization and drift detection |
| [open201miles/compare-race](https://github.com/open201miles/compare-race) | Race Detection & Analysis | Concurrent distributed race analysis |
| [open201miles/clirec](https://github.com/open201miles/clirec) | CLI Terminal Session Recorder | Auditing agent operations and delivery runs |
| [open-bricks](https://github.com/open-bricks) | Umbrella Collective | Open-source ecosystem governance and standards |

---

<a id="sec-16"></a><a id="16-third-party-licenses--transparency"></a>
<a id="third-party-licenses--transparency"></a>
## 16. Third-Party Licenses & Transparency

`direct-beam` maintains a **zero external runtime dependency footprint** (`dependencies = []`). The runtime execution relies 100% on the Python Standard Library (PSF License 2.0).

- **Canonical Notice:** Formal copyright attribution and open-bricks ecosystem alignment documented in [NOTICE](NOTICE).
- **Level 1 SBOM Invariant Cross-Reference Matrix:** Comprehensive compliance mapping for `INV-LOCAL-01` through `INV-SLA-10` in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) and plain-text companion [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt).
- **Zero-Copyleft Guarantee:** No GPL, AGPL, or viral copyleft licenses are utilized.
- **Unprivileged Execution:** Runs strictly in user mode (`RunAsInvoker`).
- **Comprehensive Audit:** Full SPDX inventory available in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

---

<a id="sec-17"></a><a id="17-security-policy--liability"></a>
<a id="security-policy--liability"></a>
## 17. Security Policy & Liability

- **Vulnerability Reporting:** Use [GitHub Security Advisories](https://github.com/open201miles/direct-beam/security/advisories/new) or contact `security@open-bricks.org` / `lukas@open-bricks.org`.
- **Response Commitment & SLA:** 48 hours (48h) initial response SLA / 5 business days triage SLA.
- **German Statutory Notice & Liability Limitation (§ 521 BGB Gefälligkeitsrecht):** The provision of this software and its associated documentation is gratuitous (unentgeltliche Bereitstellung). In accordance with the statutory liability regime under German Civil Law governing gratuitous services (**§ 521 BGB** — *Haftung des Schenkers*), liability for any defects of quality or title (Sach- und Rechtsmängel) is strictly limited to cases of intentional misconduct (**Vorsatz**) and gross negligence (**grobe Fahrlässigkeit**). Any broader statutory warranty or tortious liability for slight negligence is expressly excluded to the fullest extent permitted by applicable law.
- **Security Policy:** Full guidelines in [SECURITY.md](SECURITY.md).

---

<a id="sec-18"></a><a id="18-verification--test-suite"></a>
<a id="verification--test-suite"></a>
## 18. Verification & Test Suite

The test suite enforces 100% test pass rates across core operations, SFTP batch injection guards, atomic operations, and metadata contracts:

```bash
# Run complete test suite
pytest -ra -v --basetemp=.pytest_temp

# Run linting checks
ruff check .

# Run bytecode compilation
python -m compileall -q src tests
```

For detailed contributor instructions, operational invariants, and local development setup, refer to [CONTRIBUTING.md](CONTRIBUTING.md).
