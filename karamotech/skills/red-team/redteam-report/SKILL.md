---
name: redteam-report
description: "Generate professional pentest/red team findings, full reports, and executive summaries with CVSS scoring and remediation roadmaps"
version: 2.0.0
metadata:
  hermes:
    tags: [reporting, pentest, finding, CVSS, executive-summary, remediation, red-team, deliverable]
    category: red-team
    requires_toolsets: [terminal]
---

# Red Team Report Generator

Professional finding templates, full report generation, CVSS scoring, and executive summaries.

## References

- `references/cvss-quick-ref.md` — CVSS v3.1 scoring reference
- `references/finding-severities.md` — Severity classification guide
- `templates/finding-template.md` — Single finding template
- `templates/executive-summary.md` — Executive summary template
- `templates/full-report.md` — Complete report structure
- `scripts/gen_report.py` — CLI report generator from JSON findings

## When to Use

Trigger when the user:
- Needs to write up a vulnerability finding
- Wants a full pentest or red team report structure
- Needs to score a finding with CVSS
- Wants an executive summary for non-technical stakeholders
- Needs remediation guidance formatted for a client

## Quick Start

```bash
# Generate a finding template for a specific vulnerability
python scripts/gen_report.py --finding --title "Unauthenticated SQL Injection" \
  --severity CRITICAL --component "Login API" --output finding-sqli.md

# Generate an executive summary from a findings JSON
python scripts/gen_report.py --exec-summary --findings findings.json --output exec-summary.md

# Interactive full report builder
python scripts/gen_report.py --interactive
```

---

## Single Finding Template

```markdown
## [Finding Title] — [CRITICAL / HIGH / MEDIUM / LOW / INFO]

**CVSS Score:** X.X (CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N)
**CWE:** CWE-XXX — [Name]
**ATT&CK:** [Tactic] / [TechniqueID] — [Technique Name]
**Status:** Open / Remediated / Accepted Risk

---

### Summary
One or two sentences: what is the vulnerability, where is it, and what can an attacker do?

### Affected Component
| Field | Value |
|-------|-------|
| System / URL | https://target.com/api/v1/login |
| Parameter / Input | `username` POST parameter |
| Technology | Node.js 18, PostgreSQL 15 |
| Environment | Production |

### Vulnerability Details
Technical explanation of the root cause. What code pattern, configuration, or design decision
creates this vulnerability? Include relevant code snippet if available (redacted of real credentials).

### Proof of Concept
Steps to reproduce in the authorized test environment:

1. Navigate to https://target.com/api/v1/login
2. Send the following HTTP request:

\```http
POST /api/v1/login HTTP/1.1
Host: target.com
Content-Type: application/json

{"username":"' OR 1=1 -- ","password":"anything"}
\```

3. Observe the response returns a valid session token, bypassing authentication.

**Evidence:** [Screenshot filename] / [Request-response log]

### Impact
| Dimension | Rating | Justification |
|-----------|--------|---------------|
| Confidentiality | High | Full database accessible |
| Integrity | High | Data modification possible |
| Availability | None | No service disruption |
| Business Impact | Critical — exposure of all user PII and session tokens |

### Remediation

**Immediate (< 24h):**
- Deploy WAF rule blocking SQLi patterns in `username` parameter
- Enable failed authentication alerting

**Short-term (< 1 week):**
- Replace string concatenation with parameterized queries / prepared statements
- Implement input validation (reject special characters in username)

**Long-term:**
- ORM audit across all API endpoints for raw query usage
- Add SAST rule to CI/CD pipeline to catch string-concatenated queries

**Verification:**
Send the same payload post-fix; confirm HTTP 401 is returned and no DB error appears in logs.

### References
- [CWE-89: Improper Neutralization of Special Elements in SQL Query](https://cwe.mitre.org/data/definitions/89.html)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
```

---

## Full Report Structure

```
1. Cover Page
   - Engagement name, dates, classification (CONFIDENTIAL)
   - Client organization, assessor/firm
   - Version history

2. Executive Summary (1 page max — no jargon)
   - What was tested and when
   - Overall risk posture (one-sentence verdict)
   - Finding counts by severity: X Critical, X High, X Medium, X Low, X Info
   - Top 3 risks in business terms (revenue, data, reputation, compliance)
   - Recommended immediate actions (max 3 bullets)

3. Scope & Methodology
   - In-scope systems (table)
   - Testing dates and windows
   - Methodology followed (PTES / OWASP / NIST / custom)
   - Tools used
   - Constraints and limitations

4. Attack Narrative (red team engagements only)
   - Story of the engagement: initial access → lateral movement → objective
   - Timeline of key events
   - ATT&CK techniques used (mapped to tactics)
   - Detection opportunities (where blue team could have caught it)

5. Findings
   (sorted by severity: CRITICAL → HIGH → MEDIUM → LOW → INFO)
   [One template block per finding]

6. Risk Summary Matrix
   | # | Finding | Severity | CVSS | Component | Status |
   
7. Remediation Roadmap
   (sorted by: severity DESC, ease of fix ASC)
   | Priority | Finding | Action | Owner | Effort | Deadline |

8. Appendices
   A. Full tool output (nmap, nuclei, etc.)
   B. Scope confirmation (IP ranges, domains)
   C. Glossary
   D. Testing team credentials (test accounts used)
```

---

## CVSS Scoring Reference

Use `python /path/to/skills/red-team/vuln-mechanics/scripts/cvss_calc.py` for interactive scoring.

**Quick lookup:**

| Scenario | CVSS Vector | Score |
|----------|-------------|-------|
| Unauth RCE over internet | AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H | **10.0** |
| Auth SQLi → full DB dump | AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N | **8.1** |
| Auth IDOR → other user data | AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N | **6.5** |
| Stored XSS | AV:N/AC:L/PR:L/UI:R/S:C/C:L/I:L/A:N | **5.4** |
| Sensitive info in error page | AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N | **5.3** |
| Local PrivEsc (needs shell) | AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H | **7.8** |
| Missing HTTPS | AV:N/AC:H/PR:N/UI:R/S:U/C:L/I:L/A:N | **4.2** |

## Pitfalls

- **CVSS ≠ business impact** — always add a business context sentence; a 5.0 CVSS finding on the payment API may be business-critical
- **Never include real exploit code in client deliverables** — reference the technique, not working payloads
- **Executive summary is the most-read section** — write it last, keep it to one page, zero jargon
- **Mark classification on every page** — CONFIDENTIAL or TLP:AMBER header/footer
- **Version the report** — clients request revisions; v1.0 draft → v1.1 with fixes → v1.0 final
