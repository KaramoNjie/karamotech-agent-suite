# Key Windows Event IDs for IR

## Credential Access

| Event ID | Log | Description | IR Significance |
|----------|-----|-------------|-----------------|
| 4624 | Security | Successful logon | Type 3 (network) with unusual source = lateral movement |
| 4648 | Security | Logon with explicit credentials | Pass-the-hash / runas indicator |
| 4768 | Security | Kerberos TGT requested | Baseline normal; spikes = brute force |
| 4769 | Security | Kerberos service ticket | EncType 0x17 (RC4) = Kerberoasting |
| 4771 | Security | Kerberos pre-auth failed | Brute force / password spray |
| 4776 | Security | NTLM authentication | NTLM relay attacks appear here |
| 10 | Sysmon | ProcessAccess (LSASS) | LSASS dumping — check SourceImage |

## Execution

| Event ID | Log | Description | IR Significance |
|----------|-----|-------------|-----------------|
| 4688 | Security | New process created | Enable command-line logging (auditpol) |
| 1 | Sysmon | Process create | Full command line + parent — best source |
| 400/403 | PS-Operational | PowerShell engine start/stop | Encoded commands, download cradles |
| 4103/4104 | PS-Operational | Script block logging | Actual PowerShell code executed |
| 7045 | System | New service installed | Malicious service persistence |

## Lateral Movement

| Event ID | Log | Description | IR Significance |
|----------|-----|-------------|-----------------|
| 4624 Type 3 | Security | Network logon | SMB lateral movement |
| 4624 Type 10 | Security | Remote interactive | RDP lateral movement |
| 4648 | Security | Explicit credential logon | psexec / runas patterns |
| 3 | Sysmon | Network connection | Outbound from unexpected process |
| 7036 | System | Service state change | Remote service creation for lateral move |

## Persistence

| Event ID | Log | Description | IR Significance |
|----------|-----|-------------|-----------------|
| 4698 | Security | Scheduled task created | New persistence |
| 4702 | Security | Scheduled task modified | Existing task weaponized |
| 7045 | System | Service installed | Malicious driver/service |
| 13 | Sysmon | Registry value set | Registry run key changes |
| 11 | Sysmon | File created | Web shell dropped to web root |

## Defense Evasion

| Event ID | Log | Description | IR Significance |
|----------|-----|-------------|-----------------|
| 4719 | Security | Audit policy changed | Attacker disabling audit |
| 1102 | Security | Audit log cleared | Evidence destruction |
| 104 | System | System log cleared | Evidence destruction |
| 8193/8194 | System | VSS writer error | Ransomware deleting shadow copies |
