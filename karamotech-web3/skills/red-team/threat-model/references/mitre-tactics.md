# MITRE ATT&CK Tactics Quick Reference

## Enterprise Tactics

| ID | Tactic | What attacker achieves | Common techniques |
|----|--------|----------------------|-------------------|
| TA0043 | Reconnaissance | Gather target info passively | T1595 Active Scanning, T1589 Gather Victim Identity Info |
| TA0042 | Resource Development | Build attack infra | T1583 Acquire Infrastructure, T1588 Obtain Capabilities |
| TA0001 | Initial Access | Foothold in environment | T1566 Phishing, T1190 Exploit Public App, T1078 Valid Accounts |
| TA0002 | Execution | Run attacker code | T1059 Command Interpreter, T1203 Exploitation for Client Exec |
| TA0003 | Persistence | Maintain foothold | T1547 Boot/Logon Autostart, T1543 Create/Modify System Process |
| TA0004 | Privilege Escalation | Gain higher permissions | T1068 Exploit for PrivEsc, T1134 Access Token Manipulation |
| TA0005 | Defense Evasion | Avoid detection | T1562 Impair Defenses, T1055 Process Injection, T1070 Indicator Removal |
| TA0006 | Credential Access | Steal credentials | T1003 OS Credential Dumping, T1110 Brute Force, T1558 Steal Kerberos Tickets |
| TA0007 | Discovery | Map environment | T1069 Permission Group Discovery, T1018 Remote System Discovery |
| TA0008 | Lateral Movement | Pivot to other systems | T1021 Remote Services, T1550 Use Alt Auth Material |
| TA0009 | Collection | Gather target data | T1005 Data from Local System, T1114 Email Collection |
| TA0011 | Command and Control | Communicate with implant | T1071 App Layer Protocol, T1095 Non-App Layer Protocol |
| TA0010 | Exfiltration | Move data out | T1041 Exfil Over C2, T1048 Exfil Over Alt Protocol |
| TA0040 | Impact | Disrupt/destroy/manipulate | T1486 Data Encrypted for Impact, T1485 Data Destruction |

## Cloud-Specific Tactics (IaaS)

| Tactic | Key Techniques |
|--------|---------------|
| Initial Access | T1190 (exploit), T1078.004 (cloud accounts), T1566 (phishing to steal tokens) |
| Execution | T1651 Cloud Admin Command, T1059 scripting via cloud shell |
| Persistence | T1098.001 Additional Cloud Credentials, T1136.003 Cloud Account |
| PrivEsc | T1078.004 Valid Cloud Accounts, T1548 Abuse Elevation |
| Defense Evasion | T1562.008 Disable Cloud Logs, T1578 Modify Cloud Compute |
| Credential Access | T1552.005 Cloud Instance Metadata API, T1528 Steal App Access Token |
| Discovery | T1580 Cloud Infrastructure Discovery, T1526 Cloud Service Discovery |
| Lateral Movement | T1021.007 Cloud Services, T1550.001 App Access Token |
| Exfiltration | T1537 Transfer to Cloud Account, T1567 Exfil to Web Service |

## Frequently Used Technique IDs

```
T1003    OS Credential Dumping (LSASS, SAM, NTDS)
T1021.002  SMB / Windows Admin Shares
T1021.004  SSH
T1021.006  WinRM
T1046    Network Service Discovery
T1047    WMI (lateral movement)
T1048    Exfiltration Over Alt Protocol
T1053    Scheduled Task/Job
T1055    Process Injection
T1059.001  PowerShell
T1059.003  Windows Command Shell
T1059.004  Unix Shell
T1068    Exploitation for Privilege Escalation
T1071.001  Web Protocols (HTTP/S C2)
T1078    Valid Accounts
T1082    System Information Discovery
T1083    File and Directory Discovery
T1098.001  Additional Cloud Credentials
T1110    Brute Force
T1133    External Remote Services (VPN, Citrix)
T1134    Access Token Manipulation
T1190    Exploit Public-Facing Application
T1486    Data Encrypted for Impact (ransomware)
T1528    Steal Application Access Token
T1543.003  Windows Service (persistence)
T1547.001  Registry Run Keys
T1548.002  Bypass UAC
T1550.002  Pass the Hash
T1552.005  Cloud Instance Metadata API
T1558.003  Kerberoasting
T1562.001  Disable/Modify Security Tools
T1566.001  Spearphishing Attachment
T1566.002  Spearphishing Link
T1574.002  DLL Side-Loading
T1580    Cloud Infrastructure Discovery
```
