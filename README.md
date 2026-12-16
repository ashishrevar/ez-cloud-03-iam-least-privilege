# Lab 03: Cloud IAM Least-Privilege Audit

**Course:** Cloud Security ([Course Page](https://learn.epochzero.net/learn/cloud-security))
**Author:** Ashish Revar (Assistant Professor, SITAICS, RRU | EpochZero)
**Repository:** `ashishrevar/ez-cloud-03-iam-least-privilege`

Compare an overprivileged IAM policy against workload requirements using a Python policy-checking script to eliminate wildcard and PassRole risks.

> **Educational & Safe Use Notice:** All datasets, scripts, and training samples in this repository are strictly for classroom and self-study use. No proprietary eBooks, exam question banks, or answer keys are published here. Full course lessons, interactive answer verification, and certificate exams live on [EZ Learn](https://learn.epochzero.net).

## What Is Inside

- `LAB.md`: Lab guide
- `samples/overprivileged-policy.json`, `samples/requirement.json`
- `tools/check_policy.py`: IAM policy audit script

## Quick Start

```bash
python tools/check_policy.py
```

## Related Video Lessons (YouTube)

- [STRIDE Threat Model + MITRE ATT&CK for Cloud](https://youtu.be/lVTcc2jRMDk)
- [Insider Threats and Misconfigured S3 Buckets](https://youtu.be/O7UU-NcY3f8)
- [Cloud Service Hijacking, DoS and EDoS](https://youtu.be/JlpctccSfME)
- [Cloud Migration Strategies: 6R Security Implications](https://youtu.be/jDljq7agmNQ)

## Verify Answers & Earn a Free Certificate

- **Interactive Lab & Answer Checker:** [https://learn.epochzero.net/games/lab/cs-lab-least-privilege](https://learn.epochzero.net/games/lab/cs-lab-least-privilege)
- **Full Course Modules:** [https://learn.epochzero.net/learn/cloud-security](https://learn.epochzero.net/learn/cloud-security)
- **Free Proctored Certificate Exam:** [https://learn.epochzero.net/tests](https://learn.epochzero.net/tests)

## Continue on EpochZero (Free Portals & Certificates)

All labs in this repository are open for students, self-learners, and university faculty to download, run, and adapt.

1. **Practice & Submit Answers on EZ Learn:** [https://learn.epochzero.net](https://learn.epochzero.net)
2. **Earn a Free Verifiable Certificate (EZ Exams):** Take the free online unit and comprehensive assessments at [https://learn.epochzero.net/tests](https://learn.epochzero.net/tests) (score 60% or above to receive a verifiable PDF certificate).
3. **Watch Video Explanations on YouTube:** Subscribe at [https://www.youtube.com/@EpochZeroNet](https://www.youtube.com/@EpochZeroNet) and browse lessons at [https://learn.epochzero.net/videos](https://learn.epochzero.net/videos).
4. **Explore the EpochZero Ecosystem:**
   - **EZ Learn (Courses, Labs, Exams, EZ Arena):** [https://learn.epochzero.net](https://learn.epochzero.net)
   - **SAJAG (Cyber Safety & Hygiene for Everyone):** [https://sajag.epochzero.net](https://sajag.epochzero.net)
   - **DRISHTI (Free Static Malware Analysis Workbench):** [https://drishti.epochzero.net](https://drishti.epochzero.net)
   - **EpochZero Home:** [https://epochzero.net](https://epochzero.net)

## Author & Faculty Credit

- **Ashish Revar**, Assistant Professor (SITAICS, Rashtriya Raksha University) and Founder of EpochZero
- GitHub: [https://github.com/ashishrevar](https://github.com/ashishrevar) | About: [https://learn.epochzero.net/about](https://learn.epochzero.net/about)

If this lab helped your learning or teaching, please **Star** this repository and share it with your class!
