# Third-Party Licenses & Software Inventory

**Project:** `direct-beam` (`MessageBeam`)
**License:** [MIT License](LICENSE)
**Attribution Notice:** [NOTICE](NOTICE)
**Contributing Guidelines:** [CONTRIBUTING.md](CONTRIBUTING.md)
**Audit Date:** 2026-10-30 (Previous Audits: 2026-10-09, 2026-10-03, 2026-09-30)
**Repository:** [open201miles/direct-beam](https://github.com/open201miles/direct-beam)
**Umbrella Collective:** [open-bricks](https://github.com/open-bricks)
**Plain-Text License Companion:** [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt)

---

## Runtime Architecture & Dependencies

`direct-beam` is engineered as a **bounded, atomic, local-first message envelope transport and typed claim coordination tool**. It facilitates lightweight, robust peer-to-peer message exchanges across distributed systems, multi-agent frameworks, and edge environments over an existing SFTP/SSH/Tailscale route without hosted message brokers, background daemons, or remote shell execution channels.

### Mandatory Runtime Dependencies

`direct-beam` maintains a **zero external runtime dependency footprint** (`dependencies = []`). The entire runtime execution relies strictly on the official Python Standard Library:

| Package / Module | Version Spec | License | Type | Purpose |
|---|---|---|---|---|
| *Python Standard Library* | `>=3.10` | PSF-2.0 | Built-in | Core runtime: `dataclasses`, `datetime`, `hashlib`, `json`, `os`, `pathlib`, `re`, `shutil`, `subprocess`, `sys`, `tempfile`, `time`, `typing`, `uuid` |

Network communication occurs exclusively over the operator-configured SFTP target (or local fallback spool directory). Zero third-party telemetry, tracking, or cloud relay services are included or contacted.

### Development & Test Tooling

The following tools are utilized exclusively for offline automated testing, code quality auditing, packaging, and linting:

| Package / Tool | Version Spec | License | Scope | Purpose |
|---|---|---|---|---|
| [pytest](https://pytest.org/) | `>=7.0` | MIT | `[dev]` | Automated unit, contract, and metadata test runner |
| [ruff](https://github.com/astral-sh/ruff) | `>=0.6` | MIT OR Apache-2.0 | `[dev]` | High-performance Python code style and lint enforcement |
| [setuptools](https://github.com/pypa/setuptools) | `>=68.0` | MIT | `[build-system]` | Standard packaging and build backend |
| [wheel](https://github.com/pypa/wheel) | `>=0.40` | MIT | `[build-system]` | Standard built-package distribution format |

---

## Zero-Copyleft Guarantee & Unprivileged Execution

- **Zero-Copyleft Guarantee:** All runtime code and development dependencies are governed strictly by permissive, business-friendly open-source licenses (MIT, Apache-2.0, PSF-2.0). The codebase contains **zero** GPL, AGPL, or viral copyleft components.
- **Unprivileged User-Mode Operation (`RunAsInvoker`):** All CLI commands, message deliveries, state directories, and inbox processing execute purely within unprivileged user space. No administrative rights, root elevation, sudo, or UAC prompts are ever required.
- **Attribution & Origin Transparency:** Canonical copyright and open-bricks umbrella origins are maintained in [NOTICE](NOTICE).

---

## Level 1 SBOM Invariant Cross-Reference Matrix

| Invariant Code | Core Requirement | Implementation Mechanism | License / Dependency Impact | Compliance Status |
|:---|:---|:---|:---|:---:|
| `INV-LOCAL-01` | 100% Local-First & Zero-Egress | Python Standard Library (`hashlib`, `json`, `pathlib`) | Zero external runtime network dependencies | **PASS (100% Offline)** |
| `INV-UNPRIV-02` | Unprivileged User Execution (`RunAsInvoker`) | Operates under standard OS user token | Zero root, administrator, or sudo elevation required | **PASS (User-Mode)** |
| `INV-BOUND-03` | Bounded Envelopes & Timeouts | Hard upper bounds on payload size (64 KB) & process timeouts | Built-in standard library validation | **PASS (Bounded)** |
| `INV-ATOMIC-04` | Atomic Delivery Semantics | Temporary `.partial` upload staging and atomic `rename` | Inherent file system atomic rename guarantees | **PASS (Atomic)** |
| `INV-IDEMP-05` | Idempotent Intake Ledger | Deterministic deduplication by message ID and SHA-256 digest | Standard library `hashlib.sha256` | **PASS (Idempotent)** |
| `INV-SECRET-06` | Zero Credential Storage | Relies strictly on SSH agent or key files; no saved secrets | Zero secret exposure in config files | **PASS (Stateless Auth)** |
| `INV-TYPED-07` | Typed Claim Coordination | Structured `direct-beam.claim/v1` & `claim-ack/v1` with UTC TTL | Safe decentralized multi-agent lock arbitration | **PASS (Typed Claims)** |
| `INV-ISOL-08` | Strict State Isolation | Local spool and queue stores isolated in `%LOCALAPPDATA%` | Zero repository mutation or contamination | **PASS (Isolated)** |
| `INV-AUDIT-09` | Complete SPDX Audit Transparency | 100% Python standard library at runtime; zero external packages | Zero viral copyleft risk (permissive MIT / PSF-2.0) | **PASS (Audited)** |
| `INV-SLA-10` | 48h Security SLA & CI Parity | Binding 48h response SLA / 5d triage & 3-OS CI matrix | Public disclosure and responsible disclosure SLA | **PASS (Contractual)** |

---

## Governance & Runtime Invariants

`direct-beam` strictly enforces ten foundational governance and runtime invariants:

| Invariant | Category | Description |
|---|---|---|
| `INV-LOCAL-01` | Local-First & Zero-Egress | 100% offline-ready; network communication exists solely with the user-specified SFTP peer. |
| `INV-UNPRIV-02` | Unprivileged User Mode (`RunAsInvoker`) | All CLI commands and background routines operate strictly in unprivileged user space. |
| `INV-BOUND-03` | Bounded Envelopes & Timeouts | Hard upper bounds on envelope size (default 64 KB) and strict subprocess timeouts prevent resource exhaustion. |
| `INV-ATOMIC-04` | Atomic Delivery Semantics | Reliable file transport through `.partial` upload staging and server-side atomic `rename`. |
| `INV-IDEMP-05` | Idempotent Intake Ledger | Deterministic deduplication by message ID and SHA-256 digest in the inbox ledger. |
| `INV-SECRET-06` | Zero Credential Storage | No password or private key persistence in configuration; relies purely on existing SSH agent/system keys. |
| `INV-TYPED-07` | Typed Claim Coordination | Structured claim and claim-ack envelopes with TTL and UTC expiration for multi-agent contention management. |
| `INV-ISOL-08` | Strict State Isolation | Local state, queue, and inbox stores reside safely in `%LOCALAPPDATA%` or user home, isolated from repositories. |
| `INV-AUDIT-09` | Complete SPDX Audit Transparency | 100% Python standard library at runtime; zero external runtime dependencies and zero copyleft risks. |
| `INV-SLA-10` | Cross-Platform Parity & SLA | Consistent behavior across Windows, Linux, and macOS with committed 48h response SLA. |

---

## License Texts & Attribution

### MIT License (`direct-beam`, `pytest`, `ruff`, `setuptools`, `wheel`)

```
MIT License

Copyright (c) 2026 Lukas Geiger / open201miles

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### Python Software Foundation License Version 2 (`Python Standard Library`)

```
1. This LICENSE AGREEMENT is between the Python Software Foundation ("PSF"), and
the Individual or Organization ("Licensee") accessing and otherwise using this
software ("Python") in source or binary form and its associated documentation.

2. Subject to the terms and conditions of this License Agreement, PSF hereby
grants Licensee a nonexclusive, royalty-free, world-wide license to reproduce,
analyze, test, perform and/or display publicly, prepare derivative works, distribute,
and otherwise use Python alone or in any derivative version, provided, however, that
PSF's License Agreement and PSF's notice of copyright, i.e., "Copyright (c) 2001-2026
Python Software Foundation; All Rights Reserved" are included in Python alone or in
any derivative version prepared by Licensee.
```

### Apache License Version 2.0 (`ruff`)

```
Copyright (c) Astral Software Inc.

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
```
