# Karamotech Agent Suite

Full-spectrum offensive and defensive security research agents built on the [Hermes Agent](https://github.com/NousResearch/hermes-agent) platform.

## Profiles

### `karamotech` — Red Team Agent
General-purpose offensive security research agent with full Kali Linux toolset integration.

**Capabilities:** Pentest planning, threat modeling, vuln mechanics, IR playbooks, recon methodology, redteam reporting, Kali tools, CVSS scoring.

**Skills:** 108 skills across red-team, github, mlops, software-development, research, and more.

### `karamotech-web3` — Web3 / DeFi Red Team Agent
Specialized blockchain and DeFi security research agent.

**Capabilities:** Smart contract auditing (Slither/Mythril/Echidna/Foundry), DeFi exploit simulation, blockchain recon, mempool threat detection, white-hat rescue operations, research wallet management.

**Skills:** 114 skills including custom web3 suite + full red-team stack.

## Quick Start

```bash
# Install Hermes
git clone https://github.com/NousResearch/hermes-agent.git
cd hermes-agent && bash setup-hermes.sh

# Import profiles
hermes profile import karamotech.tar.gz
hermes profile import karamotech-web3.tar.gz

# Add API key
echo "OPENROUTER_API_KEY=your_key" > ~/.hermes/profiles/karamotech/.env
echo "OPENROUTER_API_KEY=your_key" > ~/.hermes/profiles/karamotech-web3/.env

# Start
karamotech chat
karamotech-web3 chat
```

## Sync to Remote (Kali VM)

```bash
bash sync-to-kali.sh both          # sync both profiles
bash sync-to-kali.sh karamotech    # sync red-team only
bash sync-to-kali.sh karamotech-web3  # sync web3 only
```

Requires `~/.ssh/kali_sync` key configured for `kali@<VM_IP>`.

## Model

Both profiles use `qwen/qwen3-235b-a22b` via OpenRouter with `anthropic/claude-sonnet-4` as fallback.

## Authorization

For authorized security research, CTF challenges, lab engagements, and professional penetration testing only.
