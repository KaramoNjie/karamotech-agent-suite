---
name: recon-methodology
description: "Structured recon methodology — passive OSINT through active enumeration for authorized engagements, with exact commands per target type"
version: 2.0.0
metadata:
  hermes:
    tags: [recon, OSINT, enumeration, attack-surface, discovery, nmap, ffuf, amass, shodan, bloodhound]
    category: red-team
    requires_toolsets: [terminal]
---

# Recon Methodology

Phased reconnaissance from zero-contact OSINT to full active enumeration. All active phases require written authorization.

## References

- `references/dork-library.md` — Google, GitHub, Shodan dorks
- `references/port-service-map.md` — Common ports → services → attack paths
- `references/wordlists.md` — Kali wordlist paths by task
- `references/osint-sources.md` — Free OSINT data sources

## When to Use

Trigger when the user:
- Starts a new authorized engagement and needs to map attack surface
- Asks "where do I start" for a given target
- Needs specific tool commands for a recon phase
- Wants to find subdomains, exposed services, or leaked credentials

## Phase 1 — Passive OSINT (zero direct contact)

### Domain & Subdomain Intel
```bash
# Certificate transparency (fastest subdomain source)
curl -s "https://crt.sh/?q=%.target.com&output=json" | \
  python3 -c "import sys,json; [print(r['name_value']) for r in json.load(sys.stdin)]" | \
  sort -u | grep -v '\*' | tee crt-subdomains.txt

# Multi-source subdomain enumeration
subfinder -d target.com -silent -all | tee subfinder.txt
amass enum -passive -d target.com -o amass-passive.txt
cat crt-subdomains.txt subfinder.txt amass-passive.txt | sort -u > all-subs.txt

# DNS records
dnsx -l all-subs.txt -a -aaaa -mx -cname -txt -resp -o dns-records.txt
```

### ASN / IP Range Mapping
```bash
# Find company's IP ranges
whois -h whois.radb.net -- '-i origin AS12345' | grep route
curl "https://ipinfo.io/org/<KNOWN_IP>" 
amass intel -org "Target Corporation" -o asn-ranges.txt

# Shodan (cloud-scale exposure)
shodan search 'org:"Target Corp"' --fields ip_str,port,hostnames,product
shodan search 'ssl.cert.subject.CN:"target.com"' --fields ip_str,port
shodan search 'http.favicon.hash:XXXXX'  # favicon hash fingerprint
```

### Leaked Credentials & Code
```bash
# GitHub dorking
gh search code "target.com password" --limit 50
gh search code "org:targetorg filename:.env"
trufflehog github --org=targetorg --only-verified --concurrency=5

# Breach data (authorized use / own org)
# haveibeenpwned API: GET https://haveibeenpwned.com/api/v3/breachesforaccount/{email}

# Google dorks (run in browser)
# site:target.com filetype:pdf OR filetype:docx
# site:target.com "internal use only"
# "target.com" "password" filetype:xlsx site:pastebin.com
```

### Technology Fingerprinting
```bash
# Web technologies
curl -s -I https://target.com  # headers: Server, X-Powered-By, Set-Cookie
whatweb -a 3 https://target.com

# Job postings (passive tech intel)
# Search LinkedIn/Indeed for "Target Corp" → technology stack keywords
# "Senior Java Engineer", "AWS EKS", "Terraform" etc
```

---

## Phase 2 — Active Enumeration (requires authorization)

### Network Discovery & Port Scanning
```bash
# Host discovery
nmap -sn 10.0.0.0/24 -oA recon/hosts
nmap -sn --min-rate 5000 192.168.1.0/24 | grep "Nmap scan report" | awk '{print $NF}'

# Full TCP port scan
nmap -sCV -T4 -p- --min-rate 2000 target.com -oA recon/nmap-full
# Parse: grep "open" recon/nmap-full.gnmap | awk -F'/' '{print $1}' | sort -u

# Top 1000 ports (fast recon phase)
nmap -sV -T4 --version-intensity 5 target.com -oA recon/nmap-quick

# UDP (slow — do targeted)
nmap -sU -p 53,67,68,69,123,161,162,500,1900,5353 target.com

# Specific service probes
nmap --script=smb-security-mode,smb2-security-mode 10.0.0.0/24
nmap --script=ssl-cert,ssl-enum-ciphers -p 443,8443 target.com
```

### Web Enumeration
```bash
# Live web servers from subdomain list
httpx -l all-subs.txt -mc 200,301,302,401,403 -title -tech-detect -o live-webs.txt

# Directory/file enumeration
ffuf -u https://target.com/FUZZ \
  -w /usr/share/seclists/Discovery/Web-Content/raft-large-directories.txt \
  -mc 200,204,301,302,307,401,403 \
  -fc 404 -t 40 -of csv -o dirs.csv

# API endpoint discovery
ffuf -u https://target.com/api/v1/FUZZ \
  -w /usr/share/seclists/Discovery/Web-Content/api/api-endpoints.txt \
  -mc 200,201,204,401,405

# Virtual host brute force
ffuf -u https://target.com -H "Host: FUZZ.target.com" \
  -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt \
  -mc 200,301 -fs <default_size>

# JavaScript endpoint extraction
katana -u https://target.com -jc -kf all -d 3 -o endpoints.txt
gau target.com | tee gau-urls.txt
waybackurls target.com | tee wb-urls.txt

# Nuclei vuln scan
nuclei -l live-webs.txt -t cves/ -t exposures/ -t misconfiguration/ -o nuclei-findings.txt
```

### Cloud Enumeration
```bash
# S3 buckets
for bucket in target target-dev target-staging target-backup target-prod; do
  curl -s -o /dev/null -w "%{http_code} $bucket\n" https://${bucket}.s3.amazonaws.com/
done

# Azure blob storage
for container in target target-public assets backup; do
  curl -s -I https://target.blob.core.windows.net/$container
done

# Cloud IP ranges
nmap -iL <(curl -s https://ip-ranges.amazonaws.com/ip-ranges.json | python3 -c "
import sys,json; [print(p['ip_prefix']) for p in json.load(sys.stdin)['prefixes']
if 'us-east' in p['region'] and p['service']=='EC2']") \
-p 443,80,8080,8443 --open -oA cloud-scan
```

### Active Directory (Internal)
```bash
# BloodHound — full collection
bloodhound-python -u user -p 'pass' -d domain.local -ns 10.0.0.1 --zip -c All

# Quick wins (run first, fast)
crackmapexec smb 10.0.0.0/24 -u '' -p '' --shares     # null session
crackmapexec smb 10.0.0.0/24 -u 'guest' -p ''          # guest session
GetUserSPNs.py domain.local/user:pass -dc-ip 10.0.0.1  # Kerberoastable accounts
GetNPUsers.py domain.local/ -no-pass -usersfile users.txt  # AS-REP roastable

# Password policy (before spraying)
crackmapexec smb 10.0.0.1 --pass-pol -u '' -p ''

# User enumeration
kerbrute userenum -d domain.local --dc 10.0.0.1 /usr/share/seclists/Usernames/xato-net-10-million-usernames.txt
```

---

## Phase 3 — Surface Analysis & Attack Path Prioritization

```
Organize findings into priority tiers:

TIER 1 — Immediate exploitation candidates:
  □ Unauthenticated admin panels / default credentials
  □ Outdated software with public PoC CVEs (searchsploit <service> <version>)
  □ Exposed credential files (.env, config.json, .git)
  □ Open cloud storage with sensitive data
  □ Kerberoastable service accounts with weak passwords

TIER 2 — Requires chaining:
  □ Internal services reachable via SSRF
  □ Low-priv web app access → test for privilege escalation
  □ Email addresses → password spray (AFTER confirming lockout policy)

TIER 3 — Background/parallel:
  □ SSL/TLS cipher weaknesses
  □ Missing security headers
  □ Information disclosure in error pages
```

## Pitfalls

- Rate-limit active scans (T3/T4, not T5) — T5 on prod will cause outages and alert defenders
- Always confirm netblock ownership before scanning — cloud IPs are shared
- Passive OSINT is always safe; the line is your first DNS query or TCP connection to the target
- Run nuclei with `-severity medium,high,critical` first — low findings are noise during recon
