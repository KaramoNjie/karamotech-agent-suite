#!/usr/bin/env python3
"""Red team report generator — finding templates and executive summaries."""
import argparse, json, sys
from datetime import date

SEVERITY_CVSS = {
    "CRITICAL": "9.0–10.0",
    "HIGH": "7.0–8.9",
    "MEDIUM": "4.0–6.9",
    "LOW": "0.1–3.9",
    "INFO": "0.0",
}

SEVERITY_EMOJI = {
    "CRITICAL": "🔴",
    "HIGH": "🟠",
    "MEDIUM": "🟡",
    "LOW": "🔵",
    "INFO": "⚪",
}

def finding_template(title, severity, component, cvss_vector="", cwe="", technique=""):
    sev = severity.upper()
    today = date.today().isoformat()
    cvss_display = f" ({cvss_vector})" if cvss_vector else ""
    return f"""## {title} — {sev}

**CVSS Score:** {cvss_vector or 'TBD'}{f' — CVSS range {SEVERITY_CVSS.get(sev,"")}' if not cvss_vector else ''}
**CWE:** {cwe or 'TBD'}
**ATT&CK:** {technique or 'TBD'}
**Status:** Open
**Found:** {today}

---

### Summary
[One-sentence description: what is the vulnerability, where is it, and what can an attacker do?]

### Affected Component
| Field | Value |
|-------|-------|
| System / URL | {component} |
| Parameter / Input | [field or endpoint] |
| Technology | [language, framework, version] |
| Environment | Production / Staging |

### Vulnerability Details
[Technical root cause — what code pattern or configuration creates this vulnerability?]

### Proof of Concept
Steps to reproduce in the authorized test environment:

1. [Step one]
2. [Step two]

```http
[Request here]
```

**Evidence:** [screenshot / log reference]

### Impact
| Dimension | Rating | Justification |
|-----------|--------|---------------|
| Confidentiality | High/Med/Low/None | [why] |
| Integrity | High/Med/Low/None | [why] |
| Availability | High/Med/Low/None | [why] |
| Business Impact | [specific consequence in business terms] |

### Remediation

**Immediate:**
- [Quick mitigation]

**Short-term:**
- [Proper fix]

**Verification:**
[How to confirm the fix works]

### References
- [CWE link]
- [OWASP or vendor guidance]
"""

def exec_summary(findings, engagement_name="Penetration Test", client=""):
    counts = {}
    for f in findings:
        sev = f.get("severity","INFO").upper()
        counts[sev] = counts.get(sev, 0) + 1

    critical = counts.get("CRITICAL", 0)
    high = counts.get("HIGH", 0)
    medium = counts.get("MEDIUM", 0)
    low = counts.get("LOW", 0)
    info = counts.get("INFO", 0)
    total = sum(counts.values())

    top3 = [f for f in findings if f.get("severity","").upper() in ("CRITICAL","HIGH")][:3]

    summary = f"""# Executive Summary — {engagement_name}

**Client:** {client or '[Client Name]'}
**Date:** {date.today().isoformat()}
**Classification:** CONFIDENTIAL

---

## Overview

{f"A {engagement_name.lower()} was conducted against {client or '[client]'}'s environment. " if client else ""}The assessment identified **{total} findings** across all severity levels.

## Finding Summary

| Severity | Count |
|----------|-------|
| 🔴 Critical | {critical} |
| 🟠 High | {high} |
| 🟡 Medium | {medium} |
| 🔵 Low | {low} |
| ⚪ Info | {info} |
| **Total** | **{total}** |

## Overall Risk Posture

{"**CRITICAL** — Immediate remediation required. Critical vulnerabilities present a direct risk of data breach or system compromise." if critical > 0 else
 "**HIGH** — Significant vulnerabilities require urgent attention." if high > 0 else
 "**MEDIUM** — Moderate risk identified; remediation recommended within current sprint cycle." if medium > 0 else
 "**LOW** — Minor issues identified; no immediate risk."}

## Top Risks
"""
    for i, f in enumerate(top3, 1):
        summary += f"\n{i}. **{f.get('title','[Finding]')}** ({f.get('severity','').upper()}) — {f.get('business_impact','[Business impact]')}"

    summary += """

## Recommended Immediate Actions

1. [Most urgent remediation]
2. [Second priority]
3. [Third priority]

*Full technical findings follow in Section 5.*
"""
    return summary

def interactive():
    print("\n── Red Team Report Generator ──\n")
    print("Options:")
    print("  1. Generate single finding template")
    print("  2. Generate executive summary")
    print("  3. Generate full report skeleton")
    choice = input("\nChoice [1/2/3]: ").strip()

    if choice == "1":
        title = input("Finding title: ").strip()
        sev = input("Severity [CRITICAL/HIGH/MEDIUM/LOW/INFO]: ").strip().upper()
        component = input("Affected component/URL: ").strip()
        cvss = input("CVSS vector (optional, press Enter to skip): ").strip()
        cwe = input("CWE (e.g. CWE-89, optional): ").strip()
        out = input("Output file (default: finding.md): ").strip() or "finding.md"
        content = finding_template(title, sev, component, cvss, cwe)
        with open(out, "w") as f:
            f.write(content)
        print(f"✓ Written to {out}")

    elif choice == "2":
        client = input("Client name: ").strip()
        engagement = input("Engagement name: ").strip()
        findings_file = input("Findings JSON file (or Enter to use placeholder): ").strip()
        findings = []
        if findings_file:
            try:
                with open(findings_file) as f:
                    findings = json.load(f)
            except Exception as e:
                print(f"Could not load {findings_file}: {e}")
        out = input("Output file (default: exec-summary.md): ").strip() or "exec-summary.md"
        content = exec_summary(findings, engagement, client)
        with open(out, "w") as f:
            f.write(content)
        print(f"✓ Written to {out}")

def main():
    p = argparse.ArgumentParser(description="Red team report generator")
    p.add_argument("--finding", action="store_true", help="Generate a finding template")
    p.add_argument("--exec-summary", action="store_true", help="Generate executive summary")
    p.add_argument("--interactive", action="store_true", help="Interactive mode")
    p.add_argument("--title", help="Finding title")
    p.add_argument("--severity", default="HIGH", help="CRITICAL/HIGH/MEDIUM/LOW/INFO")
    p.add_argument("--component", help="Affected component or URL")
    p.add_argument("--cvss", default="", help="CVSS vector string")
    p.add_argument("--cwe", default="", help="CWE identifier")
    p.add_argument("--findings", help="JSON file with findings list for exec summary")
    p.add_argument("--client", default="", help="Client name")
    p.add_argument("--engagement", default="Penetration Test", help="Engagement name")
    p.add_argument("--output", default="report-output.md", help="Output file")
    args = p.parse_args()

    if args.interactive:
        interactive()
        return

    if args.finding:
        if not args.title or not args.component:
            print("--finding requires --title and --component")
            sys.exit(1)
        content = finding_template(args.title, args.severity, args.component, args.cvss, args.cwe)
        with open(args.output, "w") as f:
            f.write(content)
        print(f"✓ Finding template written to {args.output}")

    elif args.exec_summary:
        findings = []
        if args.findings:
            with open(args.findings) as f:
                findings = json.load(f)
        content = exec_summary(findings, args.engagement, args.client)
        with open(args.output, "w") as f:
            f.write(content)
        print(f"✓ Executive summary written to {args.output}")

    else:
        print("Use --finding, --exec-summary, or --interactive")
        p.print_help()

if __name__ == "__main__":
    main()
