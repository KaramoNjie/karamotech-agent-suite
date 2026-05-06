# Windows Forensic Artifacts

## Persistence Locations (check all on every incident)

```
Registry:
  HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run
  HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\RunOnce
  HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run
  HKLM\SYSTEM\CurrentControlSet\Services        (malicious services)
  HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon  (Userinit, Shell)
  HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options  (debugger hijack)
  HKCU\Environment\UserInitMprLogonScript        (logon scripts)

Filesystem:
  C:\Windows\System32\Tasks\                     (scheduled tasks)
  C:\Windows\SysWOW64\Tasks\
  C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Startup\
  C:\Users\*\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\
  C:\Windows\System32\drivers\                   (malicious drivers)
  C:\Windows\Temp\                               (staging area)
  C:\Users\*\AppData\Local\Temp\
  C:\Users\*\AppData\Roaming\                    (malware dropping here)

WMI:
  Get-WMIObject -Namespace root\subscription -Class __EventFilter
  Get-WMIObject -Namespace root\subscription -Class __EventConsumer
  Get-WMIObject -Namespace root\subscription -Class __FilterToConsumerBinding
```

## Key Event IDs

```
Security Log:
  4624  Successful logon (check logon type: 3=network, 10=remote interactive)
  4625  Failed logon
  4648  Logon with explicit credentials (runas, pass-the-hash indicator)
  4663  Object access (file/registry) — requires SACL audit
  4688  New process created (enable command line logging)
  4698  Scheduled task created
  4699  Scheduled task deleted
  4702  Scheduled task modified
  4720  User account created
  4722  User account enabled
  4728  User added to global group
  4732  User added to local group
  4756  User added to universal group
  4768  Kerberos TGT request
  4769  Kerberos service ticket request (Kerberoast: encryption type 0x17 = RC4)
  4776  NTLM authentication
  7045  New service installed (System log)

Sysmon (if deployed):
  Event 1   Process creation (with command line)
  Event 3   Network connection
  Event 7   Image loaded (DLL injection)
  Event 8   CreateRemoteThread (process injection)
  Event 10  ProcessAccess (LSASS access → credential dumping)
  Event 11  File created
  Event 13  Registry value set
  Event 22  DNS query
```

## Evidence Collection Commands

```powershell
# Memory dump
.\winpmem_mini_x64.exe full.dmp

# Process list with parent
Get-Process | Select Id, Name, Path, @{N='Parent';E={(Get-Process -Id $_.Parent.Id).Name}} | Export-Csv procs.csv

# Network connections
Get-NetTCPConnection | Select LocalAddress,LocalPort,RemoteAddress,RemotePort,State,@{N='Process';E={(Get-Process -Id $_.OwningProcess).Name}} | Export-Csv netstat.csv

# Export all event logs
$logs = "Security","System","Application","Microsoft-Windows-Sysmon/Operational","Microsoft-Windows-PowerShell/Operational"
foreach ($log in $logs) { wevtutil export-log $log "$log.evtx" }

# Prefetch
Copy-Item C:\Windows\Prefetch\*.pf .\prefetch\ -ErrorAction SilentlyContinue

# Scheduled tasks
schtasks /query /fo CSV /v > tasks.csv

# Services
sc query type= all state= all > services.txt

# Autorun locations (Sysinternals)
autorunsc.exe -a * -ct -h > autoruns.csv
```
