# Kali Linux Wordlist Paths

## SecLists (primary source — /usr/share/seclists/)

### Web Content Discovery
```
/usr/share/seclists/Discovery/Web-Content/raft-large-directories.txt     # 62k dirs
/usr/share/seclists/Discovery/Web-Content/raft-large-files.txt           # 37k files
/usr/share/seclists/Discovery/Web-Content/raft-medium-words.txt          # 56k words
/usr/share/seclists/Discovery/Web-Content/common.txt                     # 4k (quick)
/usr/share/seclists/Discovery/Web-Content/big.txt                        # 20k
/usr/share/seclists/Discovery/Web-Content/directory-list-2.3-medium.txt  # 220k
/usr/share/seclists/Discovery/Web-Content/api/api-endpoints.txt          # API paths
/usr/share/seclists/Discovery/Web-Content/burp-parameter-names.txt       # param fuzz
```

### DNS / Subdomain Enumeration
```
/usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt        # 5k (fast)
/usr/share/seclists/Discovery/DNS/subdomains-top1million-20000.txt       # 20k
/usr/share/seclists/Discovery/DNS/subdomains-top1million-110000.txt      # 110k (thorough)
/usr/share/seclists/Discovery/DNS/fierce-hostlist.txt                    # 2k common
/usr/share/seclists/Discovery/DNS/bitquark-subdomains-top100000.txt      # 100k
```

### Usernames
```
/usr/share/seclists/Usernames/top-usernames-shortlist.txt                # 17 common
/usr/share/seclists/Usernames/Names/names.txt                            # 10k names
/usr/share/seclists/Usernames/xato-net-10-million-usernames.txt          # 10M
/usr/share/seclists/Usernames/xato-net-10-million-usernames-dup.txt
```

### Passwords
```
/usr/share/seclists/Passwords/Common-Credentials/10-million-password-list-top-100.txt
/usr/share/seclists/Passwords/Common-Credentials/10-million-password-list-top-1000.txt
/usr/share/seclists/Passwords/Common-Credentials/10-million-password-list-top-10000.txt
/usr/share/seclists/Passwords/darkweb2017-top100.txt
/usr/share/seclists/Passwords/darkweb2017-top10000.txt
/usr/share/seclists/Passwords/Default-Credentials/default-passwords.csv
/usr/share/seclists/Passwords/Leaked-Databases/rockyou-75.txt
```

### Fuzzing Payloads
```
/usr/share/seclists/Fuzzing/SQLi/Generic-SQLi.txt
/usr/share/seclists/Fuzzing/XSS/XSS-Jhaddix.txt
/usr/share/seclists/Fuzzing/SSRF/SSRF-Through-IP-Format.txt
/usr/share/seclists/Fuzzing/LFI/LFI-Jhaddix.txt
/usr/share/seclists/Fuzzing/template-injection/template-injection-payloads.txt
/usr/share/seclists/Fuzzing/polyglots/polyglots.txt
```

## Kali Built-in Wordlists (/usr/share/wordlists/)

```
/usr/share/wordlists/rockyou.txt          # 14.3M passwords (gunzip first if needed)
/usr/share/wordlists/dirbuster/           # medium/large directory lists
/usr/share/wordlists/dirb/common.txt      # 4.6k (quick dirb)
/usr/share/wordlists/metasploit/          # auxiliary wordlists
/usr/share/wordlists/wfuzz/              # wfuzz-specific payloads
```

## Install / Update SecLists
```bash
# If not installed
sudo apt install seclists

# Or clone latest
cd /usr/share && sudo git clone --depth 1 https://github.com/danielmiessler/SecLists.git seclists
```

## Task → Wordlist Quick Reference

| Task | Wordlist |
|------|---------|
| Quick dir scan | `raft-large-directories.txt` |
| API endpoints | `api/api-endpoints.txt` + `raft-large-files.txt` |
| Subdomain enum | `subdomains-top1million-20000.txt` |
| Password spray | `darkweb2017-top100.txt` (check lockout first!) |
| Credential brute | `rockyou.txt` |
| LFI testing | `Fuzzing/LFI/LFI-Jhaddix.txt` |
| SQLi fuzzing | `Fuzzing/SQLi/Generic-SQLi.txt` |
| Parameter names | `burp-parameter-names.txt` |
| Vhost discovery | `subdomains-top1million-5000.txt` |
