---
name: ir-playbook
description: "Generate detailed incident response playbooks per attack type — ransomware, BEC, cloud breach, web shell, credential dump, insider threat"
version: 2.0.0
metadata:
  hermes:
    tags: [incident-response, IR, DFIR, forensics, containment, ransomware, BEC, breach, playbook]
    category: red-team
    requires_toolsets: [terminal]
---

# Incident Response Playbook

Generate phase-gated IR playbooks with specific forensic artifacts, detection queries, and containment actions.

## References

- `references/windows-artifacts.md` — Windows forensic artifact locations
- `references/linux-artifacts.md` — Linux forensic artifact locations
- `references/cloud-artifacts.md` — AWS/Azure/GCP audit log sources
- `references/event-ids.md` — Key Windows Event IDs for IR
- `references/ioc-types.md` — IOC collection checklist by attack type

## When to Use

Trigger when the user:
- Is responding to an active or suspected incident
- Wants a pre-built runbook for a specific attack type
- Needs to know what evidence to collect first
- Asks what to do after detecting a specific threat

## Attack Type → Playbook

Run the appropriate playbook section:

| Attack Type | `/ir-playbook` keyword |
|-------------|----------------------|
| Ransomware | `ransomware` |
| Business Email Compromise | `bec` |
| Cloud account breach | `cloud` |
| Web shell / server compromise | `webshell` |
| Active Directory / credential dump | `credentialdump` |
| Insider threat | `insider` |
| Supply chain compromise | `supplychain` |
| C2 / malware implant | `malware` |

---

## RANSOMWARE Playbook

### DETECT
```
Log sources:
  - EDR: process tree from ransomware process ancestry
  - Windows Event: 4663 (file access), 4657 (registry), Sysmon 11 (file create)
  - VSS: Event 8193/8194 (VSS deletion) in System log
  - Network: high-volume SMB writes to file shares, beaconing prior to encryption

IOCs to hunt:
  □ File extensions added (.locked, .encrypted, custom ext)
  □ Ransom note filename (READ_ME.txt, DECRYPT_FILES.html)
  □ Processes: vssadmin.exe, wbadmin.exe, bcdedit.exe called from unusual parent
  □ LOLBins: wmic.exe shadowcopy delete, powershell -enc, certutil -decode
```

### TRIAGE (first 30 min)
```
1. Confirm scope: which hosts are encrypted? (query EDR for mass file renames)
2. Identify patient zero: which host encrypted FIRST? (earliest ransom note timestamp)
3. Identify initial access vector: check email gateway logs, VPN logs T-48h
4. Is encryption still running? → isolate affected hosts IMMEDIATELY
5. Check backup integrity BEFORE attackers delete them
```

### CONTAIN
```bash
# Network isolation (do NOT power off — volatile evidence)
# Windows: disable NIC
netsh interface set interface "Ethernet" disabled

# Isolate in cloud
aws ec2 modify-instance-attribute --instance-id i-xxx --no-source-dest-check
aws ec2 revoke-security-group-ingress --group-id sg-xxx --protocol all --port -1

# Active Directory: disable compromised accounts
net user compromised_account /active:no
# Revoke all Kerberos tickets
klist purge  # on affected hosts
```

### INVESTIGATE
```
Artifacts (collect in order — volatile first):
  1. Memory dump: winpmem_mini.exe full.dmp
  2. Running processes: tasklist /v, Get-Process | Export-Csv
  3. Network connections: netstat -anob
  4. Prefetch: C:\Windows\Prefetch\*.pf
  5. Event logs: wevtutil export-log Security security.evtx
  6. Registry: reg export HKLM\SYSTEM system.reg
  7. File timestamps: dir /T:W /O:D /S C:\ > file-timeline.txt
  8. VSS status: vssadmin list shadows
```

### ERADICATE
```
□ Remove all identified ransomware binaries and scheduled tasks
□ Check ALL persistence locations (see references/windows-artifacts.md)
□ Reset ALL credentials on affected systems (local + AD + cloud)
□ Rebuild from known-good image rather than cleaning in-place for critical systems
□ Patch the initial access vector BEFORE reconnecting
```

---

## BEC (Business Email Compromise) Playbook

### DETECT
```
Log sources:
  - Microsoft 365 Unified Audit Log (UAL)
  - Azure AD Sign-in logs
  - Email gateway (DLP alerts, forwarding rule creation)

Hunting queries (Microsoft 365):
  # New inbox forwarding rules
  Search-UnifiedAuditLog -Operations "New-InboxRule" -StartDate (Get-Date).AddDays(-30)
  
  # OAuth app consent
  Search-UnifiedAuditLog -Operations "Consent to application" -StartDate (Get-Date).AddDays(-30)
  
  # Impossible travel
  # Azure AD → Sign-in logs → filter by "Unfamiliar sign-in properties"
```

### CONTAIN
```
1. Revoke all active sessions: Revoke-AzureADUserAllRefreshToken -ObjectId <user-id>
2. Reset password with MFA re-enrollment required
3. Remove all inbox rules created after compromise date
4. Revoke any suspicious OAuth app consents
5. Block external forwarding at tenant level
```

---

## CLOUD BREACH Playbook

### DETECT
```bash
# AWS: check for new IAM keys, policy changes, unusual API calls
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=CreateAccessKey
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=AttachUserPolicy

# Check for data access
aws s3api list-buckets
aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=GetObject
```

### TRIAGE
```
□ Which IAM principal was used?
□ Was it an access key or role assumption?
□ What API calls were made? (lookback 72h in CloudTrail)
□ Was any data accessed or exfiltrated?
□ Were new IAM users/keys created? (attacker persistence)
□ Were any security controls disabled? (CloudTrail delete, GuardDuty disable)
```

### CONTAIN
```bash
# Immediately deactivate the compromised key
aws iam update-access-key --access-key-id AKIA... --status Inactive --user-name <user>

# Remove attacker-created resources
aws iam delete-access-key --access-key-id AKIA_ATTACKER_KEY --user-name <user>
aws iam detach-user-policy --user-name <user> --policy-arn arn:aws:iam::aws:policy/AdministratorAccess

# Re-enable security services if disabled
aws cloudtrail start-logging --name <trail-name>
aws guardduty update-detector --detector-id <id> --enable
```

---

## WEB SHELL Playbook

### DETECT
```bash
# Find recently modified files in web root
find /var/www -name "*.php" -newer /var/www/index.php -mtime -7 | xargs ls -la
find /var/www -name "*.aspx" -newer /etc/passwd -mtime -14

# Check for encoded/obfuscated content
grep -r "eval(base64_decode" /var/www/ 
grep -r "system\|exec\|passthru\|shell_exec" /var/www/ --include="*.php"

# Web server access log anomalies
grep -E "POST.*(\.php|\.aspx)" /var/log/apache2/access.log | grep -v "login\|upload\|api"

# Process tree from web server
ps auxf | grep -A5 apache2
```

### CONTAIN
```
1. Take web server offline or put behind maintenance page
2. Preserve access logs (copy before rotation)
3. Do NOT delete web shell yet — need forensic analysis first
4. Block source IPs at WAF/firewall
```

## Pitfalls

- **Contain before eradicate** — removing access before scoping causes reinfection
- **Preserve volatile evidence first** — memory, running processes, network connections before imaging disk
- **Check ALL persistence** — attackers plant multiple backdoors; removing one leaves others
- **Legal hold** — notify legal before touching evidence if litigation is possible
- **Don't trust the compromised host for forensics** — use a live boot or external analysis
