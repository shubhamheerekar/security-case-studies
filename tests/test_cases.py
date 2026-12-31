import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "phishing-triage"))
from triage import check, decide  # noqa: E402


def verdict(name):
    raw = (ROOT / "phishing-triage" / "emails" / name).read_text(encoding="utf-8")
    return decide(check(raw)[0])


def run(script):
    return subprocess.run([sys.executable, str(ROOT / script)], capture_output=True,
                          text=True, check=True).stdout


def test_fake_invoice_is_quarantined():
    assert verdict("1-overdue-invoice.eml").startswith("quarantine")


def test_real_invoice_is_closed():
    assert verdict("2-real-invoice.eml").startswith("close")


def test_newsletter_goes_to_a_person():
    assert verdict("3-forwarded-newsletter.eml") == "send to an analyst"


def test_gap_counts_match_the_report():
    first = run("iso27001-gap/rank_gaps.py").splitlines()[0]
    assert all(part in first for part in ("'met': 2", "'partial': 6", "'gap': 4")), first


def test_account_checks_run():
    assert run("account-compromise/run_checks.py").strip()
