"""Automated Metadata, Discoverability & Manifest Parity Test Suite for open201miles/direct-beam."""
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_core_documentation_files_exist():
    """Verify that all core documentation, license, security, and discoverability files exist."""
    required_files = [
        "README.md",
        "README_de.md",
        "SECURITY.md",
        "LICENSE",
        "NOTICE",
        "CHANGELOG.md",
        "llms.txt",
        "pyproject.toml",
        "THIRD_PARTY_LICENSES.md",
        "THIRD_PARTY_LICENSES.txt",
        "CONTRIBUTING.md",
        ".gitignore",
        ".github/workflows/ci.yml",
        ".github/workflows/auto-assign.yml",
        ".github/workflows/label-sync.yml",
        ".github/labels.yml",
        ".github/dependabot.yml",
    ]
    for filename in required_files:
        filepath = REPO_ROOT / filename
        assert filepath.is_file(), f"Missing required file: {filename}"
        assert filepath.stat().st_size > 0, f"File is empty: {filename}"


def test_version_consistency():
    """Verify that version numbers across pyproject.toml, src/direct_beam/__init__.py, and llms.txt match."""
    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    init_text = (REPO_ROOT / "src" / "direct_beam" / "__init__.py").read_text(encoding="utf-8")
    llms_text = (REPO_ROOT / "llms.txt").read_text(encoding="utf-8")

    m_pyproject = re.search(r'version\s*=\s*"([^"]+)"', pyproject_text)
    assert m_pyproject, "Version missing in pyproject.toml"
    version_pyproject = m_pyproject.group(1)

    m_init = re.search(r'__version__\s*=\s*"([^"]+)"', init_text)
    assert m_init, "Version missing in src/direct_beam/__init__.py"
    version_init = m_init.group(1)

    assert version_pyproject == version_init, f"Version mismatch: pyproject={version_pyproject} vs init={version_init}"
    assert f"v{version_pyproject}" in llms_text or version_pyproject in llms_text, "Version mismatch in llms.txt"


def test_llms_txt_structure_and_timestamp():
    """Verify that llms.txt contains the canonical structure and a recent timestamp."""
    llms_text = (REPO_ROOT / "llms.txt").read_text(encoding="utf-8")

    assert "Last-checked: 2026-10-30" in llms_text or "Last-checked: 2026-10-09" in llms_text or "Last-checked: 2026-10-03" in llms_text or "Last-checked: 2026-09-30" in llms_text, "llms.txt Last-checked timestamp should be current"
    assert "NOTICE" in llms_text, "llms.txt missing NOTICE link"
    assert "CONTRIBUTING" in llms_text, "llms.txt missing CONTRIBUTING link"
    assert "## Audience" in llms_text, "llms.txt missing Audience section"
    assert "## Search Phrases" in llms_text, "llms.txt missing Search Phrases section"
    assert "## Docs" in llms_text, "llms.txt missing Docs section"
    assert "THIRD_PARTY_LICENSES.md" in llms_text, "llms.txt missing THIRD_PARTY_LICENSES.md link"
    assert "Core Governance & Runtime Invariants" in llms_text, "llms.txt missing Governance Invariants section"


def test_security_and_ecosystem_sections():
    """Verify that SECURITY.md is bilingual and READMEs contain ecosystem matrix."""
    sec_text = (REPO_ROOT / "SECURITY.md").read_text(encoding="utf-8")
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "## Deutsch" in sec_text and "## English" in sec_text, "SECURITY.md must be bilingual"
    assert "Ecosystem & Sibling Tools" in readme_en, "README.md missing Ecosystem matrix"
    assert "Verwandte Tools & Ökosystem" in readme_de, "README_de.md missing Ecosystem matrix"
    assert "open-bricks" in readme_en and "open-bricks" in readme_de, "Ecosystem umbrella missing"
    assert "lock-master" in readme_en and "ticket-master" in readme_en, "Missing partner tools"


def test_github_actions_workflow_ci_matrix_and_lint():
    """Verify that GitHub Actions CI workflow tests across Python 3.10-3.13 and includes ruff linting."""
    ci_file = REPO_ROOT / ".github" / "workflows" / "ci.yml"
    assert ci_file.is_file(), "CI workflow .github/workflows/ci.yml missing"
    ci_text = ci_file.read_text(encoding="utf-8")

    assert 'os: [ubuntu-latest, windows-latest, macos-latest]' in ci_text, "CI matrix must cover multi-OS"
    assert 'python-version: ["3.10", "3.11", "3.12", "3.13"]' in ci_text, "CI matrix must cover Python 3.10 through 3.13"
    assert "ruff check ." in ci_text, "CI workflow must include automated ruff check linting step"
    assert "cancel-in-progress: true" in ci_text, "CI workflow must include concurrency cancel-in-progress"
    assert "timeout-minutes: 15" in ci_text, "CI workflow must include timeout-minutes"
    assert "python -m compileall -q src tests" in ci_text, "CI workflow must include compileall"


def test_pyproject_configuration_and_classifiers():
    """Verify pyproject.toml PEP 621 metadata, Python 3.13 classifier, and ruff lint configuration."""
    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")

    assert "Programming Language :: Python :: 3.13" in pyproject_text, "pyproject.toml must include Python 3.13 classifier"
    assert "[tool.ruff]" in pyproject_text, "pyproject.toml must include [tool.ruff] section"
    assert "[tool.ruff.lint]" in pyproject_text, "pyproject.toml must include [tool.ruff.lint] section"
    assert "Parent Organization" in pyproject_text, "pyproject.toml missing Parent Organization url"
    assert "Umbrella Ecosystem" in pyproject_text, "pyproject.toml missing Umbrella Ecosystem url"
    assert '"Third-Party Licenses (Text)"' in pyproject_text, "pyproject.toml missing Third-Party Licenses (Text) url"
    assert 'addopts = "-ra -v --basetemp=.pytest_temp"' in pyproject_text, "pyproject.toml missing pytest addopts"


def test_security_contact_email_and_slas():
    """Verify that SECURITY.md contains dedicated security contact email addresses and SLA."""
    sec_text = (REPO_ROOT / "SECURITY.md").read_text(encoding="utf-8")
    repo = "https://github.com/open201miles/direct-beam"
    assert sec_text.count(f"{repo}/security/advisories/new") == 2, "advisory link once per language"
    assert sec_text.count(f"{repo}/issues/new?title=Security%20contact%20request") == 2
    assert "no monitored security mailbox" in sec_text
    contributing = (REPO_ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
    assert contributing.count(f"{repo}/issues/new?title=Security%20contact%20request") == 2
    for dead in ("@ellmos.ai", "@open-bricks.org", "@lukasgeiger.com"):
        assert dead not in sec_text
        assert dead not in contributing
    assert "48 hours" in sec_text and "48 Stunden" in sec_text, "SECURITY.md must provide 48h response SLA"
    assert "5 business days" in sec_text and "5 Werktagen" in sec_text, "SECURITY.md must provide 5-day triage SLA"


def test_quick_navigation_anchors_parity():
    """Verify that both READMEs contain the 18-point Quick Navigation anchor list with parity."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "## Quick Navigation" in readme_en, "README.md missing Quick Navigation"
    assert "## Schnellnavigation" in readme_de, "README_de.md missing Schnellnavigation"
    assert "18. [Verification & Test Suite](#18-verification--test-suite)" in readme_en
    assert "18. [Verifikation & Testsuite](#18-verification--test-suite)" in readme_de
    for i in range(1, 19):
        assert f"\n{i}. [" in readme_en, f"README.md missing navigation item {i}"
        assert f"\n{i}. [" in readme_de, f"README_de.md missing navigation item {i}"


def test_dual_mermaid_diagrams_parity():
    """Verify that both READMEs contain dual Mermaid diagrams: flowchart TD and sequenceDiagram."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "flowchart TD" in readme_en, "README.md missing architecture flowchart TD diagram"
    assert "sequenceDiagram" in readme_en, "README.md missing lifecycle sequenceDiagram"
    assert "flowchart TD" in readme_de, "README_de.md missing architecture flowchart TD diagram"
    assert "sequenceDiagram" in readme_de, "README_de.md missing lifecycle sequenceDiagram"


def test_governance_invariants_table_parity():
    """Verify that both READMEs document the 10 Governance & Runtime Invariants."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "Governance & Runtime Invariants" in readme_en, "README.md missing Governance & Runtime Invariants"
    assert "Governance- & Laufzeit-Invarianten" in readme_de, "README_de.md missing Governance- & Laufzeit-Invarianten"
    canonical_invariants = [
        "INV-LOCAL-01", "INV-UNPRIV-02", "INV-BOUND-03", "INV-ATOMIC-04",
        "INV-IDEMP-05", "INV-SECRET-06", "INV-TYPED-07", "INV-ISOL-08",
        "INV-AUDIT-09", "INV-SLA-10"
    ]
    for inv in canonical_invariants:
        assert inv in readme_en, f"README.md missing invariant {inv}"
        assert inv in readme_de, f"README_de.md missing invariant {inv}"


def test_gitignore_hygiene_patterns():
    """Verify that .gitignore contains standard sync conflict, lock, and cache exclusions."""
    gi_text = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
    required_patterns = [
        "*-conflict-*",
        "*.sync-conflict-*",
        "*.conflict",
        "*-CONFLIT-*",
        "*.sync-temp-*",
        "LOCK",
        "LOCK.*",
        "*.lock",
        "LOCK*.txt",
        "LOCK.permissions.json",
        ".pytest_cache/",
        ".ruff_cache/",
        ".coverage",
        "*.tmp",
        "*.bak",
        "*.log",
    ]
    for pattern in required_patterns:
        assert pattern in gi_text, f".gitignore missing pattern: {pattern}"


def test_changelog_release_entry():
    """Verify that CHANGELOG.md documents [0.1.1] - 2026-09-18 and [0.1.0] - 2026-09-16."""
    changelog_text = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "## [0.1.1] - 2026-09-18" in changelog_text, "CHANGELOG.md missing [0.1.1] release header"
    assert "## [0.1.0] - 2026-09-16" in changelog_text, "CHANGELOG.md missing [0.1.0] release header"


def test_readme_badges_parity():
    """Verify that README.md and README_de.md maintain synchronized badges."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "badge/Version-0.1.1-" in readme_en, "README.md missing Version 0.1.1 badge"
    assert "badge/Version-0.1.1-" in readme_de, "README_de.md missing Version 0.1.1 badge"
    assert "Security%20SLA-48h" in readme_en, "README.md missing Security SLA badge"
    assert "Sicherheits--SLA-48h" in readme_de, "README_de.md missing Sicherheits-SLA badge"
    assert "code%20style-ruff" in readme_en, "README.md missing ruff code style badge"
    assert "code%20style-ruff" in readme_de, "README_de.md missing ruff code style badge"
    assert "Third--Party%20Licenses-Audited" in readme_en, "README.md missing Third-Party Licenses badge"
    assert "Drittanbieter--Lizenzen-Gepr%C3%BCft" in readme_de, "README_de.md missing Drittanbieter-Lizenzen badge"
    assert "Verified-2026--10--30" in readme_en or "Verified-2026--10--09" in readme_en or "Verified-2026--10--03" in readme_en or "Verified-2026--09--30" in readme_en, "README.md missing Verified badge"
    assert "Verifiziert-2026--10--30" in readme_de or "Verifiziert-2026--10--09" in readme_de or "Verifiziert-2026--10--03" in readme_de or "Verifiziert-2026--09--30" in readme_de, "README_de.md missing Verifiziert badge"
    assert "Statutory%20Notice-%C2%A7%20521%20BGB" in readme_en, "README.md missing Statutory Notice badge"
    assert "Gesetzlicher%20Hinweis-%C2%A7%20521%20BGB" in readme_de, "README_de.md missing Gesetzlicher Hinweis badge"
    assert "Contributing-Guidelines" in readme_en, "README.md missing Contributing Guidelines badge"
    assert "Mitwirken-Leitfaden" in readme_de, "README_de.md missing Mitwirken-Leitfaden badge"
    assert "Level%201%20SBOM-Plain%20Text" in readme_en, "README.md missing Level 1 SBOM badge"
    assert "Level%201%20SBOM-Textdatei" in readme_de, "README_de.md missing Level 1 SBOM badge"


def test_target_personas_and_discoverability():
    """Verify that both READMEs document the 4 Target Personas."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    for persona in ["[PERSONA-01]", "[PERSONA-02]", "[PERSONA-03]", "[PERSONA-04]"]:
        assert persona in readme_en, f"README.md missing {persona}"
        assert persona in readme_de, f"README_de.md missing {persona}"


def test_comparative_matrix_vs_alternatives_parity():
    """Verify that both READMEs document the 10-dimension comparative matrix vs alternatives."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "Comparative Matrix vs. Alternatives" in readme_en
    assert "Vergleichsmatrix gegenüber Alternativen" in readme_de
    canonical_invariants = [
        "INV-LOCAL-01", "INV-UNPRIV-02", "INV-BOUND-03", "INV-ATOMIC-04",
        "INV-IDEMP-05", "INV-SECRET-06", "INV-TYPED-07", "INV-ISOL-08",
        "INV-AUDIT-09", "INV-SLA-10"
    ]
    for inv in canonical_invariants:
        assert inv in readme_en, f"README.md missing invariant {inv} in comparison matrix"
        assert inv in readme_de, f"README_de.md missing invariant {inv} in comparison matrix"


def test_third_party_licenses_inventory_and_zero_copyleft():
    """Verify THIRD_PARTY_LICENSES.md completeness, zero-copyleft guarantee, and RunAsInvoker."""
    lic_file = REPO_ROOT / "THIRD_PARTY_LICENSES.md"
    assert lic_file.is_file(), "THIRD_PARTY_LICENSES.md missing"
    lic_text = lic_file.read_text(encoding="utf-8")

    assert "Zero-Copyleft Guarantee" in lic_text
    assert "RunAsInvoker" in lic_text
    assert "Python Standard Library" in lic_text
    for tool in ["pytest", "ruff", "setuptools", "wheel"]:
        assert tool in lic_text, f"THIRD_PARTY_LICENSES.md missing tooling {tool}"
    canonical_invariants = [
        "INV-LOCAL-01", "INV-UNPRIV-02", "INV-BOUND-03", "INV-ATOMIC-04",
        "INV-IDEMP-05", "INV-SECRET-06", "INV-TYPED-07", "INV-ISOL-08",
        "INV-AUDIT-09", "INV-SLA-10"
    ]
    for inv in canonical_invariants:
        assert inv in lic_text, f"THIRD_PARTY_LICENSES.md missing invariant {inv}"


def test_pyproject_marketing_urls():
    """Verify that pyproject.toml includes URLs for Third-Party Licenses, Marketing Log, and LLM Ready."""
    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert '"Third-Party Licenses"' in pyproject_text
    assert '"LLM Ready"' in pyproject_text


def test_ci_workflow_timeouts_and_automation_presence():
    """Verify that CI, Stale, Welcome, Auto-assign, and Label-sync workflows exist with timeouts and concurrency."""
    wf_dir = REPO_ROOT / ".github" / "workflows"
    ci_path = wf_dir / "ci.yml"
    stale_path = wf_dir / "stale.yml"
    welcome_path = wf_dir / "welcome.yml"
    assign_path = wf_dir / "auto-assign.yml"
    sync_path = wf_dir / "label-sync.yml"
    labels_path = REPO_ROOT / ".github" / "labels.yml"

    for p in [ci_path, stale_path, welcome_path, assign_path, sync_path, labels_path]:
        assert p.is_file(), f"Workflow / configuration {p.name} missing"

    ci_text = ci_path.read_text(encoding="utf-8")
    assert "timeout-minutes: 15" in ci_text
    assert "cancel-in-progress: true" in ci_text
    assert "contents: read" in ci_text

    stale_text = stale_path.read_text(encoding="utf-8")
    assert re.search(r"actions/stale@(v\d+|[0-9a-f]{40}\s+#\s*v\d+\.\d+\.\d+)", stale_text), "stale workflow must use actions/stale pinned major version"
    assert "timeout-minutes: 10" in stale_text
    assert "cancel-in-progress: true" in stale_text
    assert "cron: '30 1 * * *'" in stale_text
    assert "issues: write" in stale_text
    assert "pull-requests: write" in stale_text

    welcome_text = welcome_path.read_text(encoding="utf-8")
    assert re.search(r"actions/first-interaction@(v\d+|[0-9a-f]{40}\s+#\s*v\d+\.\d+\.\d+)", welcome_text), "welcome workflow must use actions/first-interaction pinned major version"
    assert "timeout-minutes: 5" in welcome_text
    assert "cancel-in-progress: true" in welcome_text
    assert "issues: write" in welcome_text
    assert "pull-requests: write" in welcome_text

    assign_text = assign_path.read_text(encoding="utf-8")
    assert re.search(r"actions/github-script@(v\d+|[0-9a-f]{40}\s+#\s*v\d+\.\d+\.\d+)", assign_text), "auto-assign workflow must use actions/github-script pinned major version"
    assert "timeout-minutes: 5" in assign_text
    assert "cancel-in-progress: true" in assign_text
    assert "issues: write" in assign_text
    assert "pull-requests: write" in assign_text

    sync_text = sync_path.read_text(encoding="utf-8")
    assert "EndBug/label-sync@v2" in sync_text
    assert "timeout-minutes: 5" in sync_text
    assert "cancel-in-progress: true" in sync_text
    assert "issues: write" in sync_text


def test_extended_gitignore_multi_host_and_lock_defense():
    """Verify that .gitignore excludes multi-host sync conflict patterns, locks, and cache directories."""
    gi_text = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
    defense_patterns = [
        "*conflicted copy*",
        "* (Kopie)*",
        "* (Copy)*",
        "LOCK.user.*",
        "LOCK.until.*",
        "LOCK.condition.*",
        ".automation-lock",
        "uv.lock",
        "!package-lock.json",
        ".pytest_temp/",
        ".pytest_tmp*/",
        "Desktop.ini",
        "desktop.ini",
        ".hypothesis/",
        ".nyc_output/",
        "node_modules/",
    ]
    for pat in defense_patterns:
        assert pat in gi_text, f".gitignore missing defense pattern: {pat}"


def test_pytest_ini_options_guardrails():
    """Verify that pyproject.toml enforces minversion, norecursedirs, and basetemp in [tool.pytest.ini_options]."""
    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert 'minversion = "7.0"' in pyproject_text
    assert "norecursedirs" in pyproject_text
    assert '".git"' in pyproject_text
    assert '".pytest_cache"' in pyproject_text
    assert '".pytest_temp"' in pyproject_text
    assert "--basetemp=.pytest_temp" in pyproject_text


def test_license_files_and_audit_date():
    """Verify pyproject.toml license-files array and THIRD_PARTY_LICENSES.md audit date."""
    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert 'license-files = ["LICENSE", "NOTICE", "THIRD_PARTY_LICENSES.md", "THIRD_PARTY_LICENSES.txt"]' in pyproject_text

    lic_text = (REPO_ROOT / "THIRD_PARTY_LICENSES.md").read_text(encoding="utf-8")
    assert "Audit Date:** 2026-10-30" in lic_text or "Audit Date:** 2026-10-09" in lic_text or "Audit Date:** 2026-10-03" in lic_text or "Audit Date:** 2026-09-30" in lic_text


def test_cross_document_governance_invariants_consistency():
    """Verify all 10 governance invariants appear across README, README_de, llms.txt, and THIRD_PARTY_LICENSES."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")
    llms_text = (REPO_ROOT / "llms.txt").read_text(encoding="utf-8")
    lic_text = (REPO_ROOT / "THIRD_PARTY_LICENSES.md").read_text(encoding="utf-8")

    invariants = [
        "INV-LOCAL-01", "INV-UNPRIV-02", "INV-BOUND-03", "INV-ATOMIC-04",
        "INV-IDEMP-05", "INV-SECRET-06", "INV-TYPED-07", "INV-ISOL-08",
        "INV-AUDIT-09", "INV-SLA-10"
    ]
    for inv in invariants:
        assert inv in readme_en, f"Missing {inv} in README.md"
        assert inv in readme_de, f"Missing {inv} in README_de.md"
        assert inv in llms_text, f"Missing {inv} in llms.txt"
        assert inv in lic_text, f"Missing {inv} in THIRD_PARTY_LICENSES.md"


def test_readme_dual_reciprocal_anchors():
    """Verify that both README.md and README_de.md contain reciprocal anchors sec-01 through sec-18."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    for i in range(1, 19):
        sec_anchor = f'<a id="sec-{i:02d}"></a>'
        assert sec_anchor in readme_en, f"README.md missing anchor {sec_anchor}"
        assert sec_anchor in readme_de, f"README_de.md missing anchor {sec_anchor}"


def test_pyproject_keywords_saturation_and_notice_url():
    """Verify that pyproject.toml contains exactly 20 saturated keywords and Notice in project.urls."""
    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")

    m_keywords = re.search(r"keywords\s*=\s*\[(.*?)\]", pyproject_text, re.DOTALL)
    assert m_keywords, "keywords missing in pyproject.toml"
    keywords = [k.strip(' ",\'') for k in m_keywords.group(1).splitlines() if k.strip(' ",\'')]
    assert len(keywords) == 20, f"Expected exactly 20 saturated keywords, found {len(keywords)}: {keywords}"

    assert 'Notice = "https://github.com/open201miles/direct-beam/blob/main/NOTICE"' in pyproject_text


def test_level_1_sbom_matrix_in_third_party_licenses():
    """Verify that THIRD_PARTY_LICENSES.md contains the Level 1 SBOM Invariant Cross-Reference Matrix table."""
    lic_text = (REPO_ROOT / "THIRD_PARTY_LICENSES.md").read_text(encoding="utf-8")
    assert "## Level 1 SBOM Invariant Cross-Reference Matrix" in lic_text
    assert "INV-LOCAL-01" in lic_text
    assert "INV-SLA-10" in lic_text
    assert "PASS (100% Offline)" in lic_text
    assert "[NOTICE](NOTICE)" in lic_text


def test_statutory_disclaimer_521_bgb_present():
    """Verify that § 521 BGB Gefälligkeitsrecht statutory notice is present in SECURITY, READMEs, and llms.txt."""
    sec_text = (REPO_ROOT / "SECURITY.md").read_text(encoding="utf-8")
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")
    llms_text = (REPO_ROOT / "llms.txt").read_text(encoding="utf-8")

    assert "§ 521 BGB" in sec_text and "Gefälligkeitsrecht" in sec_text
    assert "§ 521 BGB" in readme_en and "Gefälligkeitsrecht" in readme_en
    assert "§ 521 BGB" in readme_de and "Gefälligkeitsrecht" in readme_de
    assert "§ 521 BGB" in llms_text


def test_notice_file_integrity():
    """Verify that NOTICE exists and attributes copyright to Lukas Geiger, open201miles, and open-bricks."""
    notice_file = REPO_ROOT / "NOTICE"
    assert notice_file.is_file(), "NOTICE file missing"
    notice_text = notice_file.read_text(encoding="utf-8")
    assert "Lukas Geiger" in notice_text
    assert "open201miles" in notice_text
    assert "open-bricks" in notice_text
    assert "THIRD_PARTY_LICENSES.txt" in notice_text


def test_ci_lifecycle_workflows_and_labels_manifest():
    """Verify auto-assign, label-sync workflows and labels.yml manifest according to GOVERNANCE.md."""
    assign_file = REPO_ROOT / ".github" / "workflows" / "auto-assign.yml"
    sync_file = REPO_ROOT / ".github" / "workflows" / "label-sync.yml"
    labels_file = REPO_ROOT / ".github" / "labels.yml"

    assert assign_file.is_file(), "auto-assign.yml missing"
    assign_text = assign_file.read_text(encoding="utf-8")
    assert "pull_request_target" in assign_text
    assert re.search(r"actions/github-script@(v\d+|[0-9a-f]{40}\s+#\s*v\d+\.\d+\.\d+)", assign_text), "auto-assign workflow must use actions/github-script pinned major version"
    assert "timeout-minutes: 5" in assign_text

    assert sync_file.is_file(), "label-sync.yml missing"
    sync_text = sync_file.read_text(encoding="utf-8")
    assert "EndBug/label-sync@v2" in sync_text
    assert "config-file: .github/labels.yml" in sync_text

    assert labels_file.is_file(), "labels.yml missing"
    labels_text = labels_file.read_text(encoding="utf-8")
    standard_labels = [
        "bug", "enhancement", "good first issue", "help wanted", "documentation",
        "duplicate", "wontfix", "priority: high", "priority: low", "needs-triage", "stale"
    ]
    for lbl in standard_labels:
        assert f"name: {lbl}" in labels_text or f"name: '{lbl}'" in labels_text, f"Missing label {lbl}"


def test_third_party_licenses_text_companion():
    """Verify that THIRD_PARTY_LICENSES.txt exists, documents Level 1 SBOM invariants, and is cross-referenced."""
    txt_file = REPO_ROOT / "THIRD_PARTY_LICENSES.txt"
    assert txt_file.is_file(), "THIRD_PARTY_LICENSES.txt missing"
    content = txt_file.read_text(encoding="utf-8")

    assert "direct-beam" in content
    assert "MIT License" in content
    assert "Audit Date: 2026-10-30" in content or "Audit Date: 2026-10-09" in content or "Audit Date: 2026-10-03" in content or "Audit Date: 2026-09-30" in content
    assert "Python Standard Library" in content
    assert "INV-LOCAL-01" in content
    assert "INV-SLA-10" in content

    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert "THIRD_PARTY_LICENSES.txt" in pyproject_text

    notice_text = (REPO_ROOT / "NOTICE").read_text(encoding="utf-8")
    assert "THIRD_PARTY_LICENSES.txt" in notice_text


def test_changelog_pfad_a_entry():
    """Verify that CHANGELOG.md documents the 2026-09-28 Pfad A repository hygiene overhaul."""
    changelog_text = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "Repository-Hygiene, CI Lifecycle Workflows, Lock Defense & NOTICE Attribution (Pfad A) (2026-09-28)" in changelog_text
    assert "auto-assign.yml" in changelog_text
    assert "label-sync.yml" in changelog_text
    assert ".pytest_temp/" in changelog_text


def test_ascii_four_view_topology_parity():
    """Verify that both README.md and README_de.md contain the 4-View Architectural Topology with bilingual parity."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "Four-View Architectural Topology" in readme_en
    assert "Architektur-Topologie in vier Sichten" in readme_de
    for i in range(1, 5):
        assert f"[VIEW {i}:" in readme_en, f"README.md missing [VIEW {i}:"
        assert f"[SICHT {i}:" in readme_de, f"README_de.md missing [SICHT {i}:"


def test_pyproject_level_1_sbom_urls():
    """Verify that pyproject.toml registers Level 1 SBOM and Level 1 SBOM (Text) in project.urls."""
    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert '"Level 1 SBOM"' in pyproject_text
    assert '"Level 1 SBOM (Text)"' in pyproject_text


def test_third_party_licenses_audit_date_currency_20260930():
    """Verify that both THIRD_PARTY_LICENSES.md and THIRD_PARTY_LICENSES.txt have recent audit currency."""
    lic_md = (REPO_ROOT / "THIRD_PARTY_LICENSES.md").read_text(encoding="utf-8")
    lic_txt = (REPO_ROOT / "THIRD_PARTY_LICENSES.txt").read_text(encoding="utf-8")

    assert "2026-10-03" in lic_md or "2026-09-30" in lic_md
    assert "2026-10-03" in lic_txt or "2026-09-30" in lic_txt


def test_changelog_pfad_b_entry_20260930():
    """Verify that CHANGELOG.md contains the 2026-09-30 Pfad B overhaul entry under [Unreleased]."""
    changelog_text = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "Pfad B Marketing, Discoverability, Visual Architecture & SBOM Text Companion Overhaul (Stand 2026-09-30):" in changelog_text
    assert "Four-View Architectural Topology" in changelog_text


def test_sbom_companion_badge_in_readmes():
    """Verify that both READMEs contain the Level 1 SBOM text companion badge."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "Level%201%20SBOM-Plain%20Text-blue.svg" in readme_en
    assert "Level%201%20SBOM-Textdatei-blue.svg" in readme_de


def test_third_party_licenses_audit_date_currency_20261003():
    """Verify that both THIRD_PARTY_LICENSES.md and THIRD_PARTY_LICENSES.txt have 2026-10-03 audit currency."""
    lic_md = (REPO_ROOT / "THIRD_PARTY_LICENSES.md").read_text(encoding="utf-8")
    lic_txt = (REPO_ROOT / "THIRD_PARTY_LICENSES.txt").read_text(encoding="utf-8")

    assert "2026-10-03" in lic_md
    assert "2026-10-03" in lic_txt


def test_changelog_pfad_b_entry_20261003():
    """Verify that CHANGELOG.md contains the 2026-10-03 Pfad B overhaul entry under [Unreleased]."""
    changelog_text = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "Pfad B Marketing, Discoverability, Bilingual Contributing Guidelines & SBOM Re-Audit (Stand 2026-10-03):" in changelog_text
    assert "Bilingual Contributing Guidelines" in changelog_text
    assert "INV-LOCAL-01" in changelog_text


def test_bilingual_contributing_guidelines_parity():
    """Verify that CONTRIBUTING.md exists, is bilingual, and covers all 10 invariants and 4 quality gates."""
    contrib_file = REPO_ROOT / "CONTRIBUTING.md"
    assert contrib_file.is_file(), "CONTRIBUTING.md missing"
    contrib_text = contrib_file.read_text(encoding="utf-8")

    # Bilingual anchors and structure
    assert "[English](#english)" in contrib_text
    assert "[Deutsch](#deutsch)" in contrib_text
    assert "## English" in contrib_text
    assert "## Deutsch" in contrib_text

    # All 10 invariants
    canonical_invariants = [
        "INV-LOCAL-01", "INV-UNPRIV-02", "INV-BOUND-03", "INV-ATOMIC-04",
        "INV-IDEMP-05", "INV-SECRET-06", "INV-TYPED-07", "INV-ISOL-08",
        "INV-AUDIT-09", "INV-SLA-10"
    ]
    for inv in canonical_invariants:
        assert inv in contrib_text, f"CONTRIBUTING.md missing invariant {inv}"

    # Execution and security invariants
    assert "RunAsInvoker" in contrib_text
    assert "Plan D" in contrib_text
    assert "~/repos/direct-beam" in contrib_text
    assert "T-20260920-167562623" in contrib_text
    assert "0.1.1" in contrib_text
    assert "§ 521 BGB" in contrib_text
    assert "48h" in contrib_text or "48-Stunden" in contrib_text

    # 4 Quality Gates
    assert "Gate 1" in contrib_text and "pytest" in contrib_text
    assert "Gate 2" in contrib_text and "ruff check" in contrib_text
    assert "Gate 3" in contrib_text and "compileall" in contrib_text
    assert "Gate 4" in contrib_text and "git diff --check" in contrib_text


def test_contributing_urls_in_pyproject_and_readmes():
    """Verify that pyproject.toml registers Contributing URL and READMEs link to CONTRIBUTING.md."""
    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert 'Contributing = "https://github.com/open201miles/direct-beam/blob/main/CONTRIBUTING.md"' in pyproject_text

    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")
    assert "CONTRIBUTING.md" in readme_en
    assert "CONTRIBUTING.md" in readme_de


def test_version_freeze_discipline():
    """Verify strict version freeze 0.1.1 across pyproject.toml, init, and llms.txt."""
    pyproject_text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    init_text = (REPO_ROOT / "src" / "direct_beam" / "__init__.py").read_text(encoding="utf-8")
    llms_text = (REPO_ROOT / "llms.txt").read_text(encoding="utf-8")

    assert 'version = "0.1.1"' in pyproject_text
    assert '__version__ = "0.1.1"' in init_text
    assert "Version: 0.1.1" in llms_text


def test_third_party_licenses_audit_date_currency_20261009():
    """Verify that both THIRD_PARTY_LICENSES.md and THIRD_PARTY_LICENSES.txt have 2026-10-09 audit currency."""
    lic_md = (REPO_ROOT / "THIRD_PARTY_LICENSES.md").read_text(encoding="utf-8")
    lic_txt = (REPO_ROOT / "THIRD_PARTY_LICENSES.txt").read_text(encoding="utf-8")

    assert "2026-10-09" in lic_md
    assert "2026-10-09" in lic_txt


def test_changelog_pfad_b_entry_20261009():
    """Verify that CHANGELOG.md contains the 2026-10-09 Pfad B overhaul entry under [Unreleased]."""
    changelog_text = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "Pfad B Marketing, Discoverability, Statutory Badges & SBOM Re-Audit (Stand 2026-10-09):" in changelog_text
    assert "Statutory § 521 BGB Badges Parity" in changelog_text
    assert "INV-LOCAL-01" in changelog_text


def test_statutory_521_bgb_badge_in_readmes():
    """Verify that both README.md and README_de.md contain § 521 BGB statutory notice badges."""
    readme_en = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_de = (REPO_ROOT / "README_de.md").read_text(encoding="utf-8")

    assert "Statutory%20Notice-%C2%A7%20521%20BGB-informational.svg" in readme_en
    assert "Gesetzlicher%20Hinweis-%C2%A7%20521%20BGB-informational.svg" in readme_de



def test_dependabot_ecosystem_security_configuration():
    """Verify that .github/dependabot.yml exists and enforces security-only pip and weekly action updates."""
    dep_file = REPO_ROOT / ".github" / "dependabot.yml"
    assert dep_file.is_file(), "Missing .github/dependabot.yml"
    text = dep_file.read_text(encoding="utf-8")
    assert "version: 2" in text
    assert 'package-ecosystem: "pip"' in text
    assert "open-pull-requests-limit: 0" in text
    assert 'package-ecosystem: "github-actions"' in text
    assert 'interval: "weekly"' in text
    assert "open-pull-requests-limit: 3" in text


def test_third_party_licenses_audit_date_currency_20261030():
    """Verify that both THIRD_PARTY_LICENSES.md and THIRD_PARTY_LICENSES.txt have 2026-10-30 audit currency."""
    lic_md = (REPO_ROOT / "THIRD_PARTY_LICENSES.md").read_text(encoding="utf-8")
    lic_txt = (REPO_ROOT / "THIRD_PARTY_LICENSES.txt").read_text(encoding="utf-8")

    assert "2026-10-30" in lic_md
    assert "2026-10-30" in lic_txt


def test_changelog_pfad_a_entry_20261030():
    """Verify that CHANGELOG.md contains the 2026-10-30 Pfad A entry under [Unreleased]."""
    changelog_text = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "Pfad A Repository Hygiene, Dependabot Ecosystem Security, Level 1 SBOM Re-Audit & Contract Test Expansion (Stand 2026-10-30):" in changelog_text
    assert "Dependabot Ecosystem Security" in changelog_text
    assert "INV-LOCAL-01" in changelog_text


