![direct-beam banner](assets/banner.png)
<!-- alternate banner: assets/banner-b.png (swap on occasion) -->

[English](README.md) · [Deutsch](README_de.md)

# direct-beam (MessageBeam) – Deutsche Dokumentation

> Begrenzte, atomare Peer-Nachrichten-Envelopes und typisierte Claim-Koordination über bestehende SFTP/SSH-Pfade

[![Version 0.1.1](https://img.shields.io/badge/Version-0.1.1-orange.svg)](https://github.com/open201miles/direct-beam/releases)
[![CI](https://img.shields.io/badge/CI-bestanden-brightgreen.svg)](https://github.com/open201miles/direct-beam/actions)
[![Pytest](https://img.shields.io/badge/Pytest-61%20bestanden%20%7C%20100%25-brightgreen.svg)](https://github.com/open201miles/direct-beam)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](https://www.python.org/)
[![Plattformen](https://img.shields.io/badge/Plattformen-Linux%20%7C%20Windows%20%7C%20macOS-blue.svg)](https://github.com/open201miles/direct-beam)
[![Lizenz: MIT](https://img.shields.io/badge/Lizenz-MIT-green.svg)](LICENSE)
[![Transport: SFTP / Spool](https://img.shields.io/badge/Transport-SFTP%20%7C%20Fallback%20Spool-blueviolet.svg)](https://github.com/open201miles/direct-beam)
[![Drittanbieter-Lizenzen: Geprüft](https://img.shields.io/badge/Drittanbieter--Lizenzen-Gepr%C3%BCft-brightgreen.svg)](THIRD_PARTY_LICENSES.md)
[![Level 1 SBOM: Textdatei](https://img.shields.io/badge/Level%201%20SBOM-Textdatei-blue.svg)](THIRD_PARTY_LICENSES.txt)
[![Sicherheits-SLA: 48h](https://img.shields.io/badge/Sicherheits--SLA-48h%20Reaktion%20%7C%205d%20Triage-blue.svg)](SECURITY.md)
[![Code-Style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Sicherheit: Local-First](https://img.shields.io/badge/Sicherheit-Local--First-green.svg)](SECURITY.md)
[![Datenschutz: Zero-Egress](https://img.shields.io/badge/Datenschutz-Zero--Egress-success.svg)](SECURITY.md)
[![Non-Elevation](https://img.shields.io/badge/Elevation-Benutzermodus%20(RunAsInvoker)-informational.svg)](SECURITY.md)
[![Ökosystem: open201miles](https://img.shields.io/badge/%C3%96kosystem-open201miles-blue.svg)](https://github.com/open201miles)
[![Dachverband: open-bricks](https://img.shields.io/badge/Dachverband-open--bricks-purple.svg)](https://github.com/open-bricks)
[![Discovery: llms.txt](https://img.shields.io/badge/Discovery-llms.txt-blue.svg)](llms.txt)
[![Attribution: NOTICE](https://img.shields.io/badge/Attribution-NOTICE-blue.svg)](NOTICE)
[![Mitwirken: Leitfaden](https://img.shields.io/badge/Mitwirken-Leitfaden-blue.svg)](CONTRIBUTING.md)
[![Gesetzlicher Hinweis: § 521 BGB](https://img.shields.io/badge/Gesetzlicher%20Hinweis-%C2%A7%20521%20BGB-informational.svg)](SECURITY.md)
[![Verifiziert: 2026-10-30](https://img.shields.io/badge/Verifiziert-2026--10--30-brightgreen.svg)](https://github.com/open201miles/direct-beam)

**direct-beam** (Produktname für Anwender: **MessageBeam**) ist ein leichtgewichtiges, lokales ("Local-First") und abflussfreies ("Zero-Egress") Werkzeug für den sicheren Nachrichtenaustausch und die dezentrale Koordinierung typisierter Ressourcenansprüche (Claims). Es ermöglicht autonomen KI-Agenten, automatisierten Multi-Host-Umgebungen und Entwicklungsrechnern, begrenzte, atomare Nachrichten über bestehende SFTP-, SSH- oder Tailscale-Routen auszutauschen – ganz ohne Cloud-Server, zentrale Message-Broker, Remote-Shell-Befehle oder dauerhafte Speicherung von Zugangsdaten.

> [!NOTE]
> Für KI-Agenten, Crawler und automatisierte Indexierungsdienste stehen maschinenlesbare Zusammenfassungen und Discovery-Metadaten in [llms.txt](llms.txt) bereit.

---

## Schnellnavigation

1. [Funktionen & Highlights](#1-features)
2. [Architektur & Kernkonzepte](#2-architecture)
3. [Zielgruppen & Discoverability](#3-target-personas--discoverability)
4. [Vergleichsmatrix gegenüber Alternativen](#4-comparative-matrix-vs-alternatives)
5. [Duale Mermaid-Diagramme](#5-dual-mermaid-diagrams)
6. [Governance- & Laufzeit-Invarianten](#6-governance--runtime-invariants)
7. [Envelope-Protokoll & Claim-Koordination](#7-envelope-protocol--claim-coordination)
8. [Installation & Systemanforderungen](#8-installation)
9. [Schnellstart](#9-quick-start)
10. [Kommandozeilen-Schnittstelle (CLI)](#10-command-line-interface)
11. [Konfiguration & Transport-Optionen](#11-configuration)
12. [Python API & SDK-Integration](#12-python-api--sdk-integration)
13. [Zustandsverwaltung & Offline-Fallback-Spool](#13-state-management)
14. [Sicherheitsmodell & Bedrohungsabwehr](#14-security-model)
15. [Verwandte Tools & Ökosystem](#15-ecosystem--sibling-tools)
16. [Drittanbieter-Lizenzen & Transparenz](#16-third-party-licenses--transparency)
17. [Sicherheitsrichtlinie & Haftung](#17-security-policy--liability)
18. [Verifikation & Testsuite](#18-verification--test-suite)

---

<a id="sec-01"></a><a id="1-features"></a>
<a id="funktionen"></a>
## 1. Funktionen & Highlights

- **Null externe Laufzeit-Abhängigkeiten:** Ausschließlich auf Basis der Python-Standardbibliothek entwickelt (`dependencies = []`). Kein Paket-Ballast, keine transitive Supply-Chain-Angriffsfläche.
- **Atomare Übergabesemantik:** Nachrichten werden lokal und remote zunächst als temporäre Dateien (`*.partial`) abgelegt, bevor sie über atomare Dateisystem-Renames (`rename`) scharf geschaltet werden.
- **Vollständiger Schutz vor Shell-Injection:** Arbeitet ausschließlich im nicht-interaktiven SFTP-Batch-Modus (`sftp -b`). Ruft niemals `ssh host cmd` auf, öffnet keine interaktiven Remote-Shells und übergibt keinen Text an Shell-Interpreter.
- **Typisierte Claim- & ACK-Koordination:** Integriertes Protokoll für dezentrale Kollisionsvermeidung (`direct-beam.claim/v1` und `direct-beam.claim-ack/v1`) mit TTL und UTC-Ablaufzeitstempeln zur Koordination paralleler Agenten-Zugriffe.
- **Idempotenter Posteingangsspeicher (Inbox):** Deterministische Deduplizierung anhand von Nachrichten-ID und SHA-256-Payload-Prüfsumme. Mehrfache Zustellungen werden sicher ignoriert; manipulierte Inhalte werden abgewiesen.
- **Keine Speicherung von Zugangsdaten:** Nutzt bestehende SSH-Agenten oder Systemschlüssel. Keine Passwörter, Tokens oder Private Keys in Konfigurationsdateien.
- **Unprivilegierter Benutzermodus (`RunAsInvoker`):** Läuft vollständig im unprivilegierten Benutzerkontext ohne Root-, Administrator- oder Sudo-Rechte.
- **Begrenzte Dateigrößen & Timeouts:** Strikte 64-KB-Standardgrenze und konfigurierbare Timeouts schützen vor Ressourcenerschöpfung und Prozessblockaden.
- **Doppelter CLI-Aufruf:** Kanonischer Befehl `direct-beam` und intuitiver Alias `message-beam`.

---

<a id="sec-02"></a><a id="2-architecture"></a>
<a id="architektur"></a>
## 2. Architektur & Kernkonzepte

```
+-------------------------------------------------------------------------+
|                              LOKALER HOST                               |
|                                                                         |
|   +---------------------+             +-----------------------------+   |
|   |  Agent Worker / CLI |             |    InboxStore Ledger        |   |
|   +----------+----------+             +--------------^--------------+   |
|              |                                       |                  |
|              | build_message()                       | import_file()    |
|              v                                       |                  |
|   +---------------------+             +--------------+--------------+   |
|   | Lokale Outbox Queue |             |     Lokale Inbox Spool      |   |
|   |   (atomar .partial) |             |     (idempotent SHA-256)    |   |
|   +----------+----------+             +--------------^--------------+   |
+--------------|---------------------------------------|------------------+
               |                                       |
     SFTP Batch Mode (put -> rename)                   |
               v                                       |
+------------------------------------------------------|------------------+
|                              REMOTE PEER             |                  |
|                                                      |                  |
|   +--------------------------------------------------+--------------+   |
|   |                Remote Inbox Verzeichnis                         |   |
|   |  1. Upload:  remote_inbox/msg-uuid.json.partial                 |   |
|   |  2. Atomar:  rename .partial -> remote_inbox/msg-uuid.json      |   |
|   +-----------------------------------------------------------------+   |
+-------------------------------------------------------------------------+
```

`direct-beam` trennt Nachrichtenvorbereitung, Transportübertragung und Empfängerverarbeitung sauber:
1. **Nachrichtenerstellung (Sender):** Der Aufrufer verpackt Text oder externe Payload-Locators in eine versionierte JSON-Envelope (`direct-beam.message/v1`) mit kryptographischer SHA-256-Prüfsumme.
2. **Outbox-Bereitstellung:** Die Nachricht wird atomar in das lokale Warteschlangenverzeichnis geschrieben (`state_dir/queue`).
3. **Transportversand:** Bei aktiviertem Transport lädt ein SFTP-Batch-Skript die Envelope nach `remote_inbox/<id>.json.partial` hoch und führt serverseitig ein atomares `rename` nach `<id>.json` durch.
4. **Posteingangsverarbeitung (Empfänger):** Der Agent oder Cron-Job des Empfängers importiert die Datei über `InboxStore.import_file()`, validiert die Integrität, prüft Größenbeschränkungen und trägt die ID in das idempotente Ledger ein.

### ASCII Architektur-Topologie (Vier-Sichten-Projektion)

```text
========================================================================================
                 direct-beam: Architektur-Topologie in vier Sichten
========================================================================================

[SICHT 1: ENVELOPE-SCHEMA & PAYLOAD-DIGEST-ANATOMIE]
  +----------------------------------------------------------------------------------+
  | direct-beam Envelope-Protokoll (direct-beam.message/v1 / .claim/v1 / .claim-ack) |
  | - Explizite Felder: id (UUIDv4), timestamp (ISO UTC), sender, recipient, type    |
  | - Begrenzte Nutzlast: Inline-Body (max 64 KB) ODER typisierter Locator (Digest)  |
  | - SHA-256-Digest: Deterministische Hash-Validierung über kanonische Nutzlast     |
  | - Reine Python-Standardbibliothek: 0 externe JSON-/Krypto-Abhängigkeiten         |
  +----------------------------------------------------------------------------------+
                                           |
                                           | (build_message / build_claim_message)
                                           v
[SICHT 2: ATOMARE BEREITSTELLUNG & SFTP-BATCH-TRANSPORTGRENZE]
  +----------------------------------------------------------------------------------+
  | Transport-Ausführungs-Engine (SftpTransport / FallbackSpoolTransport)            |
  | - Lokale Bereitstellung: outbox_dir/msg-<uuid>.json.partial (atomares Schreiben) |
  | - Transport-Versand: SFTP nicht-interaktives Batch-Skript (sftp -b <batch_file>) |
  | - Keine Remote-Shell-Ausführung: KEIN 'ssh host cmd' / KEINE Bash-/Sh-Befehle    |
  | - Server-seitiger atomarer Commit: put nach *.partial -> rename nach final *.json|
  +----------------------------------------------------------------------------------+
                                           |
                                           | (Punkt-zu-Punkt Dateitransfer auf Zielsystem)
                                           v
[SICHT 3: DEZENTRALE TYPISIERTE CLAIM-KOORDINATION & KONFLIKTAUFLÖSUNG]
  +----------------------------------------------------------------------------------+
  | Claim-Koordinations-Engine (direct-beam.claim/v1 & claim-ack/v1)                 |
  | - Ressourcen-Bindung: Spezifiziert Ressourcen-ID, Akteur, Host und TTL           |
  | - Begrenzte Lease-Gültigkeit: Automatische UTC-Ablaufzeit (Fail-Closed)          |
  | - Deterministische Entscheidungs-ACK: granted / denied / conflict mit Begründung |
  | - Multi-Agenten-Rennschutz: Verhindert kollidierende Schreibzugriffe über Hosts  |
  +----------------------------------------------------------------------------------+
                                           |
                                           | (import_file / InboxStore Aufnahme)
                                           v
[SICHT 4: EMPFÄNGER-AUFNAHME & ZERO-EGRESS SICHERHEITSPERIMETER]
  +----------------------------------------------------------------------------------+
  | InboxStore & Intake-Ledger-Engine (%LOCALAPPDATA% / state_dir/inbox)             |
  | - Deterministische Deduplizierung: Message-ID & SHA-256-Digest im Ledger erfasst |
  | - Manipulationsschutz: Digest-Abweichungen werfen ValueError; ungültige verwerfen|
  | - RunAsInvoker Benutzermodus: 100% unprivilegiert ohne Root-/Admin-Rechte        |
  | - Zero-Egress Perimeter: Datenverkehr strikt auf konfigurierte SSH/SFTP begrenzt |
  +----------------------------------------------------------------------------------+
========================================================================================
```

---

<a id="sec-03"></a><a id="3-target-personas--discoverability"></a>
<a id="zielgruppen--discoverability"></a>
## 3. Zielgruppen & Discoverability

### Zielgruppen (Target Personas)

- **[PERSONA-01] Entwickler autonomer KI-Agenten-Frameworks & Multi-Agenten-Schwärme:**
  * **Kontext:** Betrieb verteilter KI-Agenten über heterogene Systeme hinweg (Workstation, Laptop, Cloud-VM), die Aufgaben und Freigaben austauschen.
  * **Herausforderung:** Schwere Message-Broker (RabbitMQ, Kafka) erfordern zentrale Server und offene Ports; ad-hoc Shell-Skripte (`ssh host 'echo ...'`) verursachen Race Conditions und Shell-Injection-Risiken.
  * **Lösung durch direct-beam:** Bereitstellung atomarer Dateiübergaben, typisierter Claims mit TTL und idempotenter Posteingangsprüfung über bestehende SSH-Verbindungen.

- **[PERSONA-02] Multi-Host- & Edge-Infrastruktur-Systemingenieure:**
  * **Kontext:** Synchronisierung verteilter Arbeitsabläufe zwischen Edge-Gateways, Entwicklungsrechnern und isolierten Laborknoten via Tailscale/VPN.
  * **Herausforderung:** Cloud-Ordner-Synchronisierungen (Dropbox, cloud sync) erzeugen bei gleichzeitigen Schreibzugriffen unvorhersehbare Konfliktdateien (`*-conflict-*`).
  * **Lösung durch direct-beam:** Direkte Punkt-zu-Punkt-Stapelübertragung per SFTP ohne zwischengeschaltete Cloud-Synchronisationsdienste.

- **[PERSONA-03] Solo-Entwickler & Tool-Builder:**
  * **Kontext:** Erstellung nächtlicher Automatisierungs-Pipelines und Wartungsskripte, die Statusmeldungen an einen Hauptrechner senden.
  * **Herausforderung:** Cloud-SaaS-Warteschlangen (AWS SQS, Google PubSub) verlangen Konten, Kreditkarten, externe SDKs und Egress ins öffentliche Internet.
  * **Lösung durch direct-beam:** Installation ohne externe Abhängigkeiten (`pip install direct-beam`), Weiternutzung vorhandener SSH-Schlüssel und lokaler Fallback-Spool bei Offline-Zustand.

- **[PERSONA-04] Datenschutz-, Sicherheits- & Compliance-Verantwortliche:**
  * **Kontext:** Sicherheitsaudits autonomer Tools in sensiblen oder isolierten Unternehmensnetzwerken.
  * **Herausforderung:** Versteckte Telemetrie, Cloud-Relays und Skripte mit Root-/Admin-Rechten verletzen Sicherheitsrichtlinien.
  * **Lösung durch direct-beam:** 100% Local-First und Zero-Egress, unprivilegierter `RunAsInvoker`-Benutzermodus, Verzicht auf Speicherung von Passwörtern und vollständiges SPDX-Lizenzaudit.

### Suchbegriffe mit hoher Absicht (High-Intent SEO)

- *"python lokaler nachrichtenaustausch sftp ssh"*
- *"atomare nachrichtenuebertragung peer to peer python"*
- *"verteilte agenten koordinierung claim lock sftp"*
- *"zero egress datenaustausch sftp nachrichten python"*
- *"schlanker nachrichtentransport ohne cloud broker"*
- *"open201miles direct-beam message-beam"*

---

<a id="sec-04"></a><a id="4-comparative-matrix-vs-alternatives"></a>
<a id="vergleichsmatrix"></a>
## 4. Vergleichsmatrix gegenüber Alternativen

| Technische Dimension / Invariante | direct-beam (`MessageBeam`) | Cloud SaaS Queues (AWS SQS / PubSub) | Schwere Broker (Kafka / RabbitMQ) | Ad-Hoc SSH Shell-Skripte (`ssh "echo ..."`) | Geteilte Cloud-Ordner (Cloud-Sync / Dropbox) |
|---|---|---|---|---|---|
| **INV-LOCAL-01 Local-First & Zero Egress** | **100% Lokal / Direkter Peer** | Nur Cloud (Mandatorischer Egress) | Host-abhängig / Schwergewichtig | Lokal / Direkter Peer | Cloud-Relay zwingend erforderlich |
| **INV-UNPRIV-02 RunAsInvoker Benutzermodus** | **Strikter User-Space** | IAM / Cloud-Tokens | Oft Daemon/Root-Rechte nötig | Risiko erhöhter Shell-Befehle | Unprivilegierter Client-Daemon |
| **INV-BOUND-03 Begrenzte Envelopes & Timeouts** | **Feste Obergrenzen (64 KB / Timeouts)** | Konfigurierbar / SaaS-Limits | Hoher Speicher-/Pufferbedarf | Unbegrenzt / Hängende Prozesse | Dateigrößen-basiert |
| **INV-ATOMIC-04 Atomare Übergabesemantik** | **Verifiziert (`.partial` + rename)** | Mindestens-einmal / Deduplizierung | Partitions-Offset-Semantik | Nicht-atomar (Teilschreibungen) | Eventual Consistency / Konflikte |
| **INV-IDEMP-05 Idempotentes Inbox-Ledger** | **Integriertes SHA-256 Digest Ledger** | Nachrichten-Deduplizierungs-ID | Konsumenten-verwaltete Offsets | Keine (Doppelte Anhänge) | Erzeugt Konfliktkopien |
| **INV-SECRET-06 Null Credential-Speicherung** | **Null (Nutzt SSH Agent/Keys)** | Cloud Secrets erforderlich | SASL / TLS / Passwörter | Schlüsselpfade in Skripten | OAuth Token-Speicherung |
| **INV-TYPED-07 Typisierte Claim-Koordination** | **Nativ (`claim` + `claim-ack` + TTL)** | Eigene Anwendungslogik | Zookeeper / Raft erforderlich | Keine (Fragile Lockfiles) | Keine (Erzeugt Dateikonflikte) |
| **INV-ISOL-08 Strikte Zustandstrennung** | **`%LOCALAPPDATA%` / Home-Verzeichnis** | Cloud-Infrastruktur | Broker-Platten-Spool | Verschmutzung des Arbeitsordners | Synchronisierter Arbeitsbaum |
| **INV-AUDIT-09 Pure Stdlib & Zero Copyleft** | **100% Python Stdlib (0 Deps)** | Multi-MB Vendor-SDKs | Schwere Runtimes / JVM / Erlang | Shell-Werkzeuge (bash/ssh) | Proprietäre Client-Daemons |
| **INV-SLA-10 Plattformübergreifende Parität** | **Windows, Linux, macOS (48h SLA)** | Cloud-API-agnostisch | Plattformspezifisches Setup | Unix-/Bash-spezifisch | Windows- / macOS-Fokus |

---

<a id="sec-05"></a><a id="5-dual-mermaid-diagrams"></a>
<a id="duale-mermaid-diagramme"></a>
## 5. Duale Mermaid-Diagramme

### Systemarchitektur-Topologie (`flowchart TD`)

```mermaid
flowchart TD
    subgraph CLIENTS["1. Clients & Autonome Agenten"]
        AgentA["Agent Worker A (WORKSTATION)"]
        AgentB["Agent Worker B (LAPTOP / Edge)"]
        CLI["direct-beam / message-beam CLI"]
        PythonAPI["Python SDK (InboxStore, build_message)"]
        AgentA --> PythonAPI
        AgentB --> CLI
    end

    subgraph SECURITY["2. Validierungs- & Sicherheitsgrenzen"]
        Val["Schema- & Grenzwerte-Validator"]
        Hash["SHA-256 Prüfsummen-Generator"]
        Sanitize["POSIX-Pfad- & Shell-Injektions-Wächter"]
        PythonAPI --> Val
        CLI --> Val
        Val --> Hash
        Val --> Sanitize
    end

    subgraph STATE["3. Lokaler Speicher & Status-Engine (%LOCALAPPDATA%)"]
        Outbox["Outbox Warteschlange (/queue)"]
        Inbox["Inbox Speicher (/inbox)"]
        Ledger["Deterministisches Empfangs-Ledger"]
        Claims["Aktive Claims & Ablauf-Register"]
        Hash --> Outbox
        Inbox --> Ledger
        Ledger --> Claims
    end

    subgraph TRANSPORT["4. Transportschicht (Non-Elevation / RunAsInvoker)"]
        SFTP["SftpTransport (Ausschließlich Batch-Modus)"]
        Spool["FallbackSpoolTransport (Lokales Verzeichnis)"]
        Outbox --> SFTP
        Outbox --> Spool
    end

    subgraph REMOTE["5. Remote Peer Inbox & Atomare Platzierung"]
        Partial["1. Upload Staging (message.json.partial)"]
        AtomicRename["2. Atomares Rename (message.json)"]
        PeerInbox["Peer Inbox Verzeichnis"]
        SFTP --> Partial
        Spool --> Partial
        Partial --> AtomicRename
        AtomicRename --> PeerInbox
        PeerInbox --> Inbox
    end
```

### Lebenszyklus der Zustellung & Claim-Koordination (`sequenceDiagram`)

```mermaid
sequenceDiagram
    autonumber
    actor Alice as Agent Alice (Claimant)
    participant OutStore as Alice Lokaler Store
    participant Transport as SFTP Batch Transport
    participant TargetFS as Remote Peer Dateisystem
    participant InStore as Bob Inbox Store
    actor Bob as Agent Bob (Responder)

    Alice->>OutStore: build_claim_message(resource="repo", ttl=300s)
    OutStore->>OutStore: Schema validieren, SHA-256 berechnen, outbound speichern
    OutStore->>Transport: deliver(outbound_path, message_id)
    Transport->>TargetFS: Upload nach remote_inbox/msg.json.partial
    Transport->>TargetFS: Atomares SFTP rename nach msg.json
    Note over TargetFS,InStore: Null SSH Remote-Command-Ausführung - reines Batch-Rename
    InStore->>TargetFS: Prüfen & import_file(remote_path)
    InStore->>InStore: Integrität prüfen & Duplikat-Ledger abgleichen
    InStore->>Bob: Parsed Claim-Envelope übergeben
    Bob->>Bob: Verfügbarkeit & Lock-Zustand prüfen
    Bob->>InStore: build_claim_ack_message(accepted=True, request_id)
    InStore->>Transport: deliver(ack_path, ack_id)
    Transport->>TargetFS: Upload ack.json.partial -> rename ack.json
    TargetFS->>OutStore: import_file(ack_path)
    OutStore->>Alice: Claim bestätigt mit UTC Ablauf-Zeitstempel
```

---

<a id="sec-06"></a><a id="6-governance--runtime-invariants"></a>
<a id="governance--laufzeit-invarianten"></a>
## 6. Governance- & Laufzeit-Invarianten

| Invariante | Kategorie | Beschreibung | Verifikationsmethode |
|---|---|---|---|
| `INV-LOCAL-01` | Local-First & Zero-Egress | 100% offlinefähig; Netzwerkkommunikation existiert ausschließlich zum benutzerkonfigurierten SFTP-Peer. | Keine Cloud-Endpunkte im Quellcode; Offline-Testsuite besteht. |
| `INV-UNPRIV-02` | Unprivilegierter Benutzermodus (`RunAsInvoker`) | Sämtliche Prozesse operieren im unprivilegierten Benutzerkontext ohne Root-/Admin-Elevation. | Läuft im normalen Benutzerkontext ohne Administrator-Rechte. |
| `INV-BOUND-03` | Begrenzte Envelopes & Timeouts | Feste Obergrenzen für Nachrichtengröße (Standard 64 KB) und strikte Subprozess-Timeouts verhindern Denial-of-Service. | Durchgesetzt in `validate_message()` und Subprozess-Timeouts. |
| `INV-ATOMIC-04` | Atomare Übermittlung | Zuverlässige Übertragung durch temporäre `.partial`-Dateien und atomaren Server-seitigen `rename`. | Getestet in atomaren Unittests in `test_direct_beam.py`. |
| `INV-IDEMP-05` | Idempotente Nachrichtenannahme | Deterministische Deduplizierung anhand von Nachrichten-ID und SHA-256-Prüfsumme im Posteingang. | Validiert in `test_inbox_import_is_idempotent`. |
| `INV-SECRET-06` | Null Credential-Speicherung | Keine Ablage von Passwörtern oder SSH-Schlüsseln in Konfigurationen; ausschließliche Nutzung bestehender SSH-Agenten/Schlüssel. | Validiert via `test_default_config_is_secret_free`. |
| `INV-TYPED-07` | Typisierte Claim-Koordination | Strukturierte Claim- und Claim-Ack-Envelopes mit TTL und UTC-Ablaufzeit für kollisionsfreie Multi-Agent-Koordination. | Getestet in `test_typed_claim_*`. |
| `INV-ISOL-08` | Strikte Zustandstrennung | Status, Warteschlange und Ledger liegen isoliert im lokalen AppData-/Nutzer-Verzeichnis, getrennt vom Code-Repository. | Gespeichert unter `config_path().parent / "state"`. |
| `INV-AUDIT-09` | Vollständige SPDX-Transparenz | 100% reine Python-Standardbibliothek zur Laufzeit; keinerlei externe Laufzeit-Abhängigkeiten oder Copyleft-Risiken. | Geprüft in `THIRD_PARTY_LICENSES.md` (`dependencies = []`). |
| `INV-SLA-10` | Plattformunabhängigkeit & SLA | Einheitliches Verhalten unter Windows, Linux und macOS mit 48h-Sicherheits-Reaktions-SLA. | Multi-OS CI Matrix und zweisprachige `SECURITY.md`. |

---

<a id="sec-07"></a><a id="7-envelope-protocol--claim-coordination"></a>
<a id="envelope-protokoll"></a>
## 7. Envelope-Protokoll & Claim-Koordination

### Envelope-Schema (`direct-beam.message/v1`)

```json
{
  "schema": "direct-beam.message/v1",
  "id": "e0b8e6a2-6f29-4b6e-a342-8e3d64c1b9a1",
  "sender": "host-alpha",
  "recipient": "host-beta",
  "sent_at": "2026-09-16T04:45:00Z",
  "content_type": "text/plain; charset=utf-8",
  "body": "Synchronisationslauf erfolgreich abgeschlossen.",
  "payload_locator": null,
  "sha256": "4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a"
}
```

### Claim-Envelope (`direct-beam.claim/v1`)

Claims reservieren eine Ressource oder einen Pfadbereich für eine begrenzte Zeitspanne:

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

### Claim-Acknowledgement-Envelope (`direct-beam.claim-ack/v1`)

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
  "reason": "Ressourcenbereich ohne Kollision freigegeben",
  "responded_at": "2026-09-16T04:45:05Z"
}
```

---

<a id="sec-08"></a><a id="8-installation"></a>
<a id="installation-de"></a>
## 8. Installation & Systemanforderungen

### Systemanforderungen
- Python 3.10, 3.11, 3.12 oder 3.13
- Betriebssystem: Windows 10/11, Linux (Ubuntu, Debian, Fedora, Arch), macOS 12+
- OpenSSH-Client (`sftp`) im Systempfad verfügbar (für Peer-Transport)

### Installation

```bash
# Standardinstallation
pip install direct-beam

# Entwicklungsmodus
git clone https://github.com/open201miles/direct-beam.git
cd direct-beam
pip install -e ".[dev]"
```

---

<a id="sec-09"></a><a id="9-quick-start"></a>
<a id="schnellstart"></a>
## 9. Schnellstart

### 1. Konfiguration initialisieren
```bash
# Windows (PowerShell)
$env:PYTHONIOENCODING = 'utf-8'
direct-beam init --sender host-alpha

# Linux / macOS
direct-beam init --sender LAPTOP-DEV
```

### 2. Konfiguration prüfen
```bash
direct-beam config validate
```

### 3. Status abfragen
```bash
message-beam status
```

---

<a id="sec-10"></a><a id="10-command-line-interface"></a>
<a id="kommandozeile"></a>
## 10. Kommandozeilen-Schnittstelle (CLI)

`direct-beam` und `message-beam` bieten einen klaren Satz an Unterbefehlen:

```text
direct-beam init --sender <NAME>
    Erstellt die Konfigurationsvorlage unter %LOCALAPPDATA%\direct-beam\config.json.

direct-beam config validate
    Prüft Konfigurationsintegrität, Pfadsicherheit und Timeouts.

direct-beam status
    Zeigt Senderidentität, Transportstatus sowie Zähler für Inbox/Outbox an.

direct-beam send --to <PEER> --text <NACHRICHT>
    Bereitet eine atomare Textnachricht vor und versendet sie.

direct-beam send --to <PEER> --payload-locator <LOCATOR> --payload-sha256 <HASH>
    Erstellt eine Envelope mit Referenz auf eine vorgeteilte Nutzlast mit Hash.

direct-beam claim --to <PEER> --resource <NAME> --path-scope <SCOPE> --claimant-actor <ACTOR> --claimant-host <HOST> --ttl-seconds <SEK>
    Sendet einen typisierten Ressourcenanspruch (Claim).

direct-beam claim-ack --to <PEER> --claim-id <UUID> --request-id <UUID> --responder-actor <ACTOR> --responder-host <HOST> [--decline] --reason <GRUND>
    Bestätigt oder lehnt einen Ressourcenanspruch ab.

direct-beam inbox list
    Listet empfangene Nachrichten im lokalen Posteingang auf.

direct-beam read <MESSAGE_ID>
    Liest und zeigt den verifizierten Inhalt einer empfangenen Nachricht an.

direct-beam ack <MESSAGE_ID>
    Bestätigt eine importierte Nachricht und verschiebt sie ins Archiv.
```

---

<a id="sec-11"></a><a id="11-configuration"></a>
<a id="konfiguration"></a>
## 11. Konfiguration & Transport-Optionen

Die Konfigurationsdatei liegt außerhalb des Git-Repositories im Benutzerverzeichnis:
- Windows: `%LOCALAPPDATA%\direct-beam\config.json`
- Linux / macOS: `~/.config/direct-beam/config.json` (oder über `DIRECT_BEAM_CONFIG`)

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
> Belassen Sie `transport.enabled: false`, bis die SFTP-Verbindung unabhängig über die SSH/SFTP-Befehle erfolgreich getestet wurde. Tragen Sie niemals Passwörter oder private Schlüssel in `config.json` ein; nutzen Sie stattdessen den SSH-Agenten oder SSH-Host-Aliase.

---

<a id="sec-12"></a><a id="12-python-api--sdk-integration"></a>
<a id="python-api"></a>
## 12. Python API & SDK-Integration

`direct-beam` lässt sich nahtlos in eigene Python-Anwendungen und Agenten einbinden:

```python
from pathlib import Path
from direct_beam.core import InboxStore, build_message, build_claim_message, parse_claim_message
from direct_beam.transport import SftpTransport

# 1. Lokalen Speicher initialisieren
store = InboxStore(Path("~/.direct-beam/state").expanduser(), max_body_bytes=65536)

# 2. Nachrichten-Envelope erzeugen
msg = build_message(
    sender="host-alpha",
    recipient="host-beta",
    text="Aufgabe abgeschlossen: Daten abgeglichen."
)
outbound_file = store.save_outbound(msg)

# 3. Über konfigurierten Transport versenden
# transport = SftpTransport(config)
# transport.deliver(outbound_file, msg.id)

# 4. Auf Empfängerseite importieren
imported_msg, is_new = store.import_file(outbound_file)
if is_new:
    print(f"Neue Nachricht empfangen: {imported_msg.envelope['body']}")
```

---

<a id="sec-13"></a><a id="13-state-management"></a>
<a id="zustandsverwaltung"></a>
## 13. Zustandsverwaltung & Offline-Fallback-Spool

Alle persistenten Daten werden in lokalen Verzeichnissen unterhalb von `state_dir` verwaltet:
- `state_dir/queue/`: Ausgehende Nachrichten, die auf den Versand warten.
- `state_dir/inbox/`: Erfolgreich importierte und verifizierte Nachrichten.
- `state_dir/archive/`: Bestätigte historische Nachrichten.

Wenn keine direkte SFTP-Verbindung besteht, ermöglicht die Option `fallback_spool` über `FallbackSpoolTransport` das atomare Zwischenspeichern in einem alternativen lokalen oder geteilten Verzeichnis.

---

<a id="sec-14"></a><a id="14-security-model"></a>
<a id="sicherheitsmodell"></a>
## 14. Sicherheitsmodell & Bedrohungsabwehr

- **Keine Remote-Shells:** Im Gegensatz zu Ad-hoc-SSH-Automationen führt `direct-beam` niemals Befehle auf dem Zielrechner aus. Es werden ausschließlich SFTP-Batch-Befehle (`put`, `rename`) genutzt.
- **Pfadbereinigung:** Remote-Pfade werden gegen Shell-Steuerzeichen, Anführungszeichen und Verzeichnissprünge (`..`) validiert.
- **Integritätsprüfung:** Jede Nachricht enthält eine SHA-256-Prüfsumme des UTF-8-Inhalts. Nachträgliche Manipulationen führen zum sofortigen Abbruch beim Import.
- **Fehlertoleranz:** Netzwerkunterbrechungen oder SFTP-Fehler belassen Nachrichten sicher in der lokalen Warteschlange ohne Datenverlust.

---

<a id="sec-15"></a><a id="15-ecosystem--sibling-tools"></a>
<a id="oekosystem"></a>
## 15. Verwandte Tools & Ökosystem

`direct-beam` ist Teil des modularen **open201miles** und **open-bricks** Werkzeug-Ökosystems:

| Repository | Fokus | Zusammenspiel mit direct-beam |
|---|---|---|
| [open201miles/clutch](https://github.com/open201miles/clutch) | Provider-Neutraler LLM-Router | Multi-Agenten-Aufgabenverteilung und Modell-Routing |
| [open201miles/lock-master](https://github.com/open201miles/lock-master) | Kanonische Lock-Governance | Lokale Lock-Durchsetzung und Claim-Verifikation |
| [open201miles/ticket-master](https://github.com/open201miles/ticket-master) | Queue- & Aufgaben-Koordination | Persistente Aufgaben-Tickets über autonome Agenten |
| [open201miles/system-gap-master](https://github.com/open201miles/system-gap-master) | Multi-Host Gap-Abgleich | Rechnerübergreifende Synchronisierung und Drift-Erkennung |
| [open201miles/compare-race](https://github.com/open201miles/compare-race) | Race-Condition-Erkennung | Analyse paralleler verteilter Zugriffe |
| [open201miles/clirec](https://github.com/open201miles/clirec) | CLI Terminal-Rekorder | Protokollierung von Agenten-Abläufen und Läufen |
| [open-bricks](https://github.com/open-bricks) | Dachverband & Governance | Standardisierung und Architektur-Richtlinien |

---

<a id="sec-16"></a><a id="16-third-party-licenses--transparency"></a>
<a id="drittanbieter-lizenzen"></a>
## 16. Drittanbieter-Lizenzen & Transparenz

`direct-beam` hat **null externe Laufzeit-Abhängigkeiten** (`dependencies = []`). Die Ausführung basiert zu 100% auf der Python-Standardbibliothek (PSF License 2.0).

- **Kanonischer Notice-Hinweis:** Formelle Urheberrechts-Attribution und Open-Bricks-Ökosystemzugehörigkeit in [NOTICE](NOTICE).
- **Level 1 SBOM Invarianten-Kreuzreferenzmatrix:** Vollständige Konformitätsabbildung von `INV-LOCAL-01` bis `INV-SLA-10` in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md) und der Klartext-Begleitdatei [THIRD_PARTY_LICENSES.txt](THIRD_PARTY_LICENSES.txt).
- **Zero-Copyleft Garantie:** Keine GPL-, AGPL- oder virale Lizenzen.
- **Unprivilegierte Ausführung:** Läuft strikt im Benutzermodus (`RunAsInvoker`).
- **Detailliertes Audit:** Vollständiges Software-Inventar in [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

---

<a id="sec-17"></a><a id="17-security-policy--liability"></a>
<a id="sicherheitsrichtlinie"></a>
## 17. Sicherheitsrichtlinie & Haftung

- **Meldung von Sicherheitslücken:** Nutzen Sie [GitHub Security Advisories](https://github.com/open201miles/direct-beam/security/advisories/new) oder kontaktieren Sie uns unter `security@open-bricks.org` / `lukas@open-bricks.org`.
- **Reaktionsverpflichtung & SLA:** 48 Stunden (48h) Erstreaktions-SLA an Werktagen / 5 Werktage Triage-SLA.
- **Gesetzlicher Hinweis & Haftungsbeschränkung (§ 521 BGB Gefälligkeitsrecht):** Die Bereitstellung dieser Software und der zugehörigen Dokumentation erfolgt unentgeltlich. Gemäß dem gesetzlichen Haftungsregime für unentgeltliche Leistungen nach deutschem Zivilrecht (**§ 521 BGB** — *Haftung des Schenkers*) ist die Haftung für Sach- und Rechtsmängel auf vorsätzliche Pflichtverletzungen (**Vorsatz**) und grobe Fahrlässigkeit (**grobe Fahrlässigkeit**) beschränkt. Jede weitergehende Haftung für einfache oder leichte Fahrlässigkeit ist im gesetzlich zulässigen Rahmen ausgeschlossen.
- **Vollständige Richtlinie:** Alle Details in [SECURITY.md](SECURITY.md).

---

<a id="sec-18"></a><a id="18-verification--test-suite"></a>
<a id="verifikation"></a>
## 18. Verifikation & Testsuite

Die Testsuite stellt eine 100%ige Erfolgsquote über alle Kernoperationen, SFTP-Batch-Injektionsfilter, atomaren Operationen und Metadaten-Verträge sicher:

```bash
# Gesamte Testsuite ausführen
pytest -ra -v --basetemp=.pytest_temp

# Code-Style prüfen
ruff check .

# Bytecode-Kompilierung prüfen
python -m compileall -q src tests
```

Detaillierte Anweisungen für Mitwirkende, Betriebsinvarianten und das lokale Setup finden sich im [Mitwirken-Leitfaden (CONTRIBUTING.md)](CONTRIBUTING.md).
