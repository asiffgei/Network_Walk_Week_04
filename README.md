# Mediroza General Hospital — Penetration Testing Project (Week 4)

**Batch:** B083 | **Engagement type:** Black-box Pentest | **Duration:** 5 Days
**Target:** https://medirozahospital.com
**Status:** Milestones 1 & 2 complete — Milestone 3 (staff salaries / shareholder exposure) in progress

> This project was conducted in a controlled training environment under written authorisation from Networkwalks. These techniques must never be applied to any system without explicit written permission from the owner.

---

## Overview

This repo contains the artefacts for a simulated black-box penetration test against Mediroza General Hospital's public website, run as a Week 4 Networkwalks internship task. The goal was to identify an exposed entry point, retrieve confidential patient PDF lab reports, and recover the password protecting each file.

## Project Milestones

| # | Milestone | Status |
|---|-----------|--------|
| M1 | Initial Access — retrieve 3 confidential patient PDF lab reports | ✅ Complete |
| M2 | Data Extraction — crack the password on all 3 retrieved files | ✅ Complete |
| M3 | Attack (cracking) — find staff salaries and shareholder details | ⏳ In progress |
| M4 | Pentest Report — professional write-up for the client | ✅ Draft complete |

## Findings Summary

| Finding | Risk |
|---|---|
| Information disclosure via `robots.txt` (`/patient/`, `/staff/`, `/old/` disclosed) | High |
| Unauthenticated access to confidential patient PDF reports | Critical |
| Weak / guessable PDF passwords, cracked via wordlist attack | Critical |

Full details, evidence screenshots, risk ratings and remediation steps are in `Mediroza_Hospital_Pentest_Report.docx`.

## Files

```
.
├── password_cracker.py         # Wordlist-based PDF password cracker (pikepdf)
├── patient_report_1.pdf        # Retrieved — cracked, password: 123456
├── patient_report_2.pdf        # Retrieved — cracked, password: password
├── patient_report_3.pdf        # Retrieved — cracked, password: !@#$%^&
├── rockyou.txt                 # Wordlist used for the dictionary attack
├── WK4 Mediroza v1.pdf         # Internship task brief / project instructions
└── Mediroza_Hospital_Pentest_Report.docx   # Final deliverable report
```

## password_cracker.py

A simple wordlist-based PDF password recovery tool built on `pikepdf`.

### Requirements

```bash
pip install pikepdf
```

### Usage

```bash
python password_cracker.py
```

The script prompts for:

1. **Path to wordlist** — e.g. `rockyou.txt`
2. **Path(s) to PDF file(s)** — comma-separated if cracking more than one

It then attempts each password from the wordlist against the file(s) in order, printing live progress (passwords tried, attempts/sec), and reports the recovered password and a summary table at the end.

### Results from this engagement

| File | Password | Attempts | Time |
|---|---|---|---|
| `patient_report_1.pdf` | `123456` | 2 | 0.0 s |
| `patient_report_2.pdf` | `password` | 5 | 0.0 s |
| `patient_report_3.pdf` | `!@#$%^&` | 72,206 | 132.0 s |

## Methodology (summary)

1. **Reconnaissance** — inspected `robots.txt`, which disclosed three restricted paths: `/patient/`, `/staff/`, `/old/`.
2. **Discovery** — navigated directly to `/patient/`; no authentication was enforced.
3. **Exploitation** — downloaded the three confidential PDF lab reports exposed there.
4. **Extraction** — ran `password_cracker.py` against each PDF using the `rockyou.txt` wordlist to recover the user password and decrypt the contents.

## Disclaimer

This project is for educational purposes only, conducted against a target explicitly authorised for security testing by Networkwalks. Do not use these techniques or tools against any system without explicit written permission from its owner.
