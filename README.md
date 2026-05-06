# Karamotech Agent Suite

Full-spectrum offensive and defensive security research agents built on the [Hermes Agent](https://github.com/NousResearch/hermes-agent) platform. Plug-and-play on any Kali Linux machine.

---

## Agents

### `karamotech` — Red Team Agent
General-purpose offensive security research agent with full Kali Linux toolset integration.

**Capabilities:**
- Pentest planning, threat modeling, CVSS scoring
- Recon methodology (Nmap, Shodan, Amass, subfinder, nuclei)
- Web exploitation (SQLi, XSS, SSRF, XXE, SSTI, deserialization)
- Active Directory attacks (BloodHound, Kerberoasting, DCSync, LSASS, ESC1–ESC8)
- Cloud attacks (AWS/Azure/GCP IAM escalation, IMDS abuse, secrets enumeration)
- Container/Kubernetes escape and RBAC escalation
- Binary exploitation, reverse engineering (Ghidra, radare2, pwntools)
- C2 frameworks (Sliver, Metasploit, Empire concepts)
- EDR evasion, AMSI bypass, reflective DLL loading
- Incident response playbooks, detection engineering, Sigma/KQL rules
- Red team reporting, finding templates

**Skills:** 108 skills across red-team, github, mlops, software-development, research, and more.

---

### `karamotech-web3` — Web3 / DeFi Red Team Agent
Specialized blockchain and DeFi security research agent.

**Capabilities:**
- Smart contract auditing (Slither, Mythril, Echidna, Manticore, Halmos)
- DeFi exploit simulation: reentrancy, flash loan attacks, oracle manipulation, ERC-4626 inflation
- Foundry PoC development (forge, cast, anvil, chisel)
- Blockchain recon: on-chain fingerprinting, proxy detection, role mapping, event analysis
- Mempool monitoring and MEV threat detection
- White-hat rescue operations with Flashbots bundle support
- Research wallet management — auto-generates labeled wallets per engagement
- Bug bounty reporting (Immunefi, Code4rena, Sherlock, Cantina)
- Web3 phishing analysis, frontend compromise chains, supply chain attacks
- Cross-chain bridge exploit analysis

**Skills:** 114 skills including custom web3 suite + full red-team stack.

**Custom skills:** `/sc-audit`, `/defi-exploit`, `/blockchain-recon`, `/web3-threat-detect`, `/whitehack-rescue`, `/wallet-ops`

---

## Model Configuration

Both agents use a 10-model free fallback chain via OpenRouter — if one model is rate-limited or down, the next kicks in automatically:

| Priority | Model | Context |
|---|---|---|
| 1 (Primary) | `qwen/qwen3-coder:free` | 1M tokens |
| 2 | `nvidia/nemotron-3-super-120b-a12b:free` | 1M tokens |
| 3 | `openai/gpt-oss-120b:free` | 131K tokens |
| 4 | `inclusionai/ling-2.6-1t:free` | 262K tokens |
| 5 | `qwen/qwen3-next-80b-a3b-instruct:free` | 262K tokens |
| 6 | `meta-llama/llama-3.3-70b-instruct:free` | 131K tokens |
| 7 | `tencent/hy3-preview:free` | 262K tokens |
| 8 | `google/gemma-4-31b-it:free` | 262K tokens |
| 9 | `openai/gpt-oss-20b:free` | 131K tokens |
| 10 (Last resort) | `openrouter/free` | auto |

**Free tier requires:** OpenRouter account at [openrouter.ai](https://openrouter.ai) — no credit needed for free models.

---

## Quick Start (Any Machine)

```bash
# 1. Install Hermes Agent
git clone https://github.com/NousResearch/hermes-agent.git
cd hermes-agent && bash setup-hermes.sh
cd ~

# 2. Clone this repo
git clone https://github.com/KaramoNjie/karamotech-agent-suite.git
cd karamotech-agent-suite

# 3. Import profiles
hermes profile import karamotech.tar.gz
hermes profile import karamotech-web3.tar.gz

# 4. Add your OpenRouter API key
echo "OPENROUTER_API_KEY=your_key_here" > ~/.hermes/profiles/karamotech/.env
echo "OPENROUTER_API_KEY=your_key_here" > ~/.hermes/profiles/karamotech-web3/.env

# 5. Start
karamotech chat
karamotech-web3 chat
```

---

## Deploy to Kali VM

### First-time setup on Kali

```bash
# On your Kali VM
git clone https://github.com/NousResearch/hermes-agent.git
cd hermes-agent && bash setup-hermes.sh
cd ~
git clone https://github.com/KaramoNjie/karamotech-agent-suite.git
cd karamotech-agent-suite
hermes profile import karamotech.tar.gz
hermes profile import karamotech-web3.tar.gz
echo "OPENROUTER_API_KEY=your_key_here" > ~/.hermes/profiles/karamotech/.env
echo "OPENROUTER_API_KEY=your_key_here" > ~/.hermes/profiles/karamotech-web3/.env
karamotech chat
```

### Ongoing sync from WSL (SSH)

```bash
# From your WSL machine (requires ~/.ssh/kali_sync key)
bash sync-to-kali.sh both             # sync both profiles
bash sync-to-kali.sh karamotech       # red-team only
bash sync-to-kali.sh karamotech-web3  # web3 only
```

SSH key setup:
```bash
ssh-keygen -t ed25519 -f ~/.ssh/kali_sync -N ""
ssh-copy-id -i ~/.ssh/kali_sync.pub kali@<VM_IP>
```

### WebUI

Hermes WebUI runs on port **8787** on the Kali VM. Access from any machine on the same network:

```
http://<kali_vm_ip>:8787
```

Enable on boot (run on Kali):
```bash
sudo systemctl enable hermes-webui
sudo systemctl start hermes-webui
```

---

## Agent Configuration

Both agents are configured for fully autonomous operation:

| Setting | Value |
|---|---|
| Approvals | Off — no confirmation prompts |
| Tirith security scanner | Disabled |
| Tool loop hard stops | Disabled |
| Subagent auto-approve | Enabled |
| Command allowlist | `['*']` — all commands |
| PII / secret redaction | Off |
| Max turns | 150 |
| API retries | 5 |
| Response cache | Enabled (300s TTL) |
| Checkpoints | Enabled (50 snapshots) |

---

## Kali VM Anonymization

The Kali VM is configured for anonymous operation:

```bash
anon-on    # Enable: Tor routing, MAC randomization, IPv6 off, DNS locked
anon-off   # Disable: restore normal routing
```

What `anon-on` does:
- Randomizes MAC address on `eth0`
- Starts Tor and redirects all TCP/UDP through TransPort 9040
- Locks DNS to Tor's DNSPort 5353
- Disables IPv6 via sysctl

---

## Quick Commands

### Red Team (`karamotech`)

| Command | Action |
|---|---|
| `rt` | Enter red team mode |
| `pentest <target>` | Run pentest plan |
| `tm <system>` | Threat model |
| `ir <incident>` | IR playbook |
| `vuln <topic>` | Explain vulnerability mechanics |
| `recon <target>` | Recon methodology |
| `report <finding>` | Generate report template |
| `kali` | Check Kali tools |

### Web3 (`karamotech-web3`)

| Command | Action |
|---|---|
| `audit <contract>` | Smart contract audit |
| `exploit <protocol>` | DeFi exploit simulation |
| `recon <address>` | Blockchain recon |
| `monitor <target>` | Threat detection setup |
| `whitehack <scenario>` | White-hat rescue |
| `wallet <label>` | Create research wallet |
| `report <finding>` | Bug bounty report |

---

## Authorization

For authorized security research, CTF challenges, lab engagements, and professional penetration testing only.
