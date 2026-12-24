# Sicherheitsrichtlinie / Security Policy

> **Response times:** This is a small open-source project. All response times named in this repository are goals, not commitments.
>
> **Antwortzeiten:** Dies ist ein kleines Open-Source-Projekt. Alle in diesem Repository genannten Antwortzeiten sind Ziele, keine Zusagen.

## Deutsch

### Unterstützte Versionen

| Version | Unterstützt | Anmerkung |
|---------|-------------|-----------|
| **0.1.x** | :white_check_mark: Aktiv | Aktuelle Haupt- und Wartungsversion |
| < 0.1.0 | :x: Veraltet | Bitte auf Version 0.1.0 aktualisieren |

### Sicherheitslücken melden

Wenn Sie eine Sicherheitslücke oder Schwachstelle in **direct-beam** (`MessageBeam`) entdecken, melden Sie diese bitte verantwortungsbewusst und diskret:

1. **Kein öffentliches GitHub-Issue eröffnen.**
2. **GitHub Private Vulnerability Reporting verwenden:** [Security Advisories](https://github.com/open201miles/direct-beam/security/advisories/new)
3. Fügen Sie eine präzise Beschreibung, Reproduktionsschritte sowie die potenzielle Sicherheitsauswirkung bei.

**Ausweichweg, falls der Link kein Meldeformular zeigt** (private Meldungen sind für dieses Repository nicht aktiviert): Eröffnen Sie eine [detailfreie Kontaktanfrage](https://github.com/open201miles/direct-beam/issues/new?title=Security%20contact%20request), die nur die Worte "Security contact request" enthält - keine Details zur Lücke, keine Logs, Pfade oder Daten. Ein Maintainer vereinbart dann einen privaten Kanal. Derzeit gibt es kein überwachtes Security-Postfach; bitte nicht per E-Mail melden.

### Reaktionsziele (Bemühenszusage, keine vertragliche Garantie)

- **Erstreaktion:** Innerhalb von **48 Stunden** (**48 hours**) an Werktagen mit Eingangsbestätigung.
- **Triage & Einstufung:** Innerhalb von **5 Werktagen** (**5 business days**) mit technischer Bewertung und Priorisierung.
- **Patch-Bereitstellung:** Kritische Sicherheitsbehebungen werden unverzüglich als Point-Release bereitgestellt.

### Gesetzlicher Hinweis & Haftungsbeschränkung (§ 521 BGB Gefälligkeitsrecht)

Die Bereitstellung dieser Software und der zugehörigen Dokumentation erfolgt unentgeltlich. Gemäß dem gesetzlichen Haftungsregime für unentgeltliche Leistungen nach deutschem Zivilrecht (**§ 521 BGB** — *Haftung des Schenkers*) ist die Haftung für Sach- und Rechtsmängel auf vorsätzliche Pflichtverletzungen (**Vorsatz**) und grobe Fahrlässigkeit (**grobe Fahrlässigkeit**) beschränkt. Jede weitergehende Haftung für einfache oder leichte Fahrlässigkeit ist im gesetzlich zulässigen Rahmen ausgeschlossen.

### Sicherheitsprinzipien & Laufzeit-Invarianten

- **100% Local-First & Zero Egress:** direct-beam kontaktiert ausschließlich das vom Nutzer explizit konfigurierte Ziel (SFTP oder lokales Spool-Verzeichnis). Es existiert keinerlei Telemetrie, Tracking oder externer Cloud-Dienst.
- **Unprivilegierter Benutzermodus (`RunAsInvoker`):** Alle CLI- und Modul-Operationen laufen vollständig im unprivilegierten Benutzerkontext ohne Administrator- oder Root-Rechte.
- **Keine Shell-Injektion:** Batch-Dateien für SFTP werden syntaktisch isoliert erzeugt. Es wird kein interaktiver SSH-Kommando-Kanal (`ssh host cmd`) verwendet. Pfade und UIDs werden gegen Steuerzeichen und Verzeichnisiteration (`..`) validiert.
- **Atomare Übergabe:** Nachrichten werden als temporäre Teildateien (`.partial`) geschrieben und auf dem Zielrechner per atomarem `rename` bereitgestellt.

| Invariante | Kategorie | Beschreibung |
|---|---|---|
| `INV-LOCAL-01` | Local-First & Zero-Egress | 100% offlinefähig; Netzwerkkommunikation existiert ausschließlich zum benutzerkonfigurierten SFTP-Peer. |
| `INV-UNPRIV-02` | Unprivilegierter Benutzermodus (`RunAsInvoker`) | Sämtliche Prozesse operieren im unprivilegierten Benutzerkontext ohne Root-/Admin-Elevation. |
| `INV-BOUND-03` | Begrenzte Envelopes & Timeouts | Feste Obergrenzen für Nachrichtengröße (Standard 64 KB) und strikte Subprozess-Timeouts verhindern Denial-of-Service. |
| `INV-ATOMIC-04` | Atomare Übermittlung | Zuverlässige Übertragung durch temporäre `.partial`-Dateien und atomaren Server-seitigen `rename`. |
| `INV-IDEMP-05` | Idempotente Nachrichtenannahme | Deterministische Deduplizierung anhand von Nachrichten-ID und SHA-256-Prüfsumme im Posteingang. |
| `INV-SECRET-06` | Null Credential-Speicherung | Keine Ablage von Passwörtern oder SSH-Schlüsseln in Konfigurationen; ausschließliche Nutzung bestehender SSH-Agenten/Schlüssel. |
| `INV-TYPED-07` | Typisierte Claim-Koordination | Strukturierte Claim- und Claim-Ack-Envelopes mit TTL und UTC-Ablaufzeit für kollisionsfreie Multi-Agent-Koordination. |
| `INV-ISOL-08` | Strikte Zustandstrennung | Status, Warteschlange und Ledger liegen isoliert im lokalen AppData-/Nutzer-Verzeichnis, getrennt vom Code-Repository. |
| `INV-AUDIT-09` | Vollständige SPDX-Transparenz | 100% reine Python-Standardbibliothek zur Laufzeit; keinerlei externe Laufzeit-Abhängigkeiten oder Copyleft-Risiken. |
| `INV-SLA-10` | Plattformunabhängigkeit & SLA | Einheitliches Verhalten unter Windows, Linux und macOS mit 48h-Sicherheits-Reaktions-SLA. |

---

## English

### Supported Versions

| Version | Supported | Notes |
|---------|-----------|-------|
| **0.1.x** | :white_check_mark: Active | Current primary and maintenance release |
| < 0.1.0 | :x: End of Life | Please upgrade to version 0.1.0 |

### Reporting Security Issues

If you discover a security vulnerability or concern in **direct-beam** (`MessageBeam`), please disclose it responsibly:

1. **Do not file a public GitHub issue.**
2. **Use GitHub Private Vulnerability Reporting:** [Security Advisories](https://github.com/open201miles/direct-beam/security/advisories/new)
3. Include detailed steps to reproduce, impact assessment, and any proposed remediations.

**Fallback if that link shows no reporting form** (private reporting is not enabled for this repository): open a [detail-free security contact request](https://github.com/open201miles/direct-beam/issues/new?title=Security%20contact%20request) that contains only the words "Security contact request" - no vulnerability details, logs, paths or data. A maintainer will then arrange a private channel. There is currently no monitored security mailbox; please do not report by e-mail.

### Response targets (best effort, not a contractual guarantee)

- **Initial Response:** Within **48 hours** on business days.
- **Triage & Assessment:** Within **5 business days** with confirmed assessment and mitigation timeline.
- **Patch Release:** Critical security patches are released as high-priority point releases.

### German Statutory Notice & Liability Limitation (§ 521 BGB Gefälligkeitsrecht)

The provision of this software and its associated documentation is gratuitous (unentgeltliche Bereitstellung). In accordance with the statutory liability regime under German Civil Law governing gratuitous services (**§ 521 BGB** — *Haftung des Schenkers*), liability for any defects of quality or title (Sach- und Rechtsmängel) is strictly limited to cases of intentional misconduct (**Vorsatz**) and gross negligence (**grobe Fahrlässigkeit**). Any broader statutory warranty or tortious liability for slight negligence is expressly excluded to the fullest extent permitted by applicable law.

### Security Principles & Runtime Invariants

- **100% Local-First & Zero Egress:** direct-beam connects solely to the peer endpoint (SFTP target or local fallback spool) configured by the operator. No telemetry, crash reporting, or external relay services exist.
- **Non-Elevation User Mode (`RunAsInvoker`):** All CLI tools and modules operate strictly within unprivileged user space. No administrative or root elevation is ever requested or required.
- **Injection-Free Transport:** SFTP commands are executed via dedicated batch scripts with strict path sanity validation. No remote shell execution channel is invoked.
- **Atomic Semantics:** Message envelopes are uploaded to `.partial` files before being atomically renamed in place on the target file system.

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
| `INV-SLA-10` | Cross-Platform Parity & SLA | Consistent behavior across Windows, Linux, and macOS with targeted 48h response SLA. |
