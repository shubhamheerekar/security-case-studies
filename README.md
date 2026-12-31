# Security case studies

Three practice investigations showing how I work through a security problem. Each has a written report on my [portfolio](https://shubhamheerekar.github.io) and the data or code behind it here.

**The data is made up.** No person, company or incident here is real. The IP addresses and `.example` domains are reserved for documentation.

![Output from the sample data](docs/output.png)

## Contents

- [Account compromise](#account-compromise)
- [Phishing triage](#phishing-triage)
- [ISO 27001 gap assessment](#iso-27001-gap-assessment)
- [Run the checks](#run-the-checks)
- [Tests](#tests)

## Account compromise

**Question:** an invoice email vanished. Was the account broken into?

**Finding:** yes. An attacker tried nine accounts and got into one through an older mail connection that skips the extra sign-in step (MFA). They then hid invoice emails, gave an app access to the mailbox and added their own MFA device.

[Read the report](https://shubhamheerekar.github.io/case-account-compromise.html). The folder `account-compromise/` has the logs, the SQL checks and a Sentinel (KQL) query to catch the same pattern.

## Phishing triage

**Question:** which reported emails can a script handle on its own?

**Finding:** of three emails, it flagged the fake invoice for quarantine, closed the real one and passed a newsletter to a person. It only suggests actions.

[Read the report](https://shubhamheerekar.github.io/case-phishing.html). The code is in `phishing-triage/`.

## ISO 27001 gap assessment

**Question:** where does a 40-person software company fall short of this security standard, and what should it fix first?

**Finding:** of 12 controls checked, 2 were met, 6 partly met and 4 not met. The two biggest risks were both about sign-in.

[Read the report](https://shubhamheerekar.github.io/case-iso27001.html). The evidence list and ranking script are in `iso27001-gap/`.

## Run the checks

Needs Python 3.9 or later and nothing else.

```bash
python account-compromise/run_checks.py
python phishing-triage/triage.py
python iso27001-gap/rank_gaps.py
```

## Tests

```bash
pip install pytest
python -m pytest
```
