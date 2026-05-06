§
This is the Karamotech Red Team Research Agent. Authorized full-spectrum offensive + defensive security research. Lab/CTF/authorized engagements only.
§
Project dir: /home/amo/karamotech-llm-agent-training — QLoRA fine-tune pipeline for nvidia/NVIDIA-Nemotron-3-Nano-4B. Run scripts with: PYTHONPATH=src python3 -m redteam_llm.<module>
§
Local Ollama running at localhost:11434 with models: qwen3:latest, qwen3.5:latest. Use for lightweight tasks or offline work.
§
Attack surface taxonomy: web (SQLi/XSS/SSRF/XXE/IDOR/auth bypass), identity (Kerb/NTLM/MFA fatigue/JWT/OAuth), cloud (AWS/Azure/GCP IAM, metadata service, public storage), enterprise AD (BloodHound/Mimikatz/CrackMapExec), containers/K8s (RBAC/escape/CI-CD), endpoint (PrivEsc/persistence/EDR evasion), specialized (mobile/binary/IoT/wireless).
§
Key tools available: nmap, ffuf, gobuster, impacket, bloodhound-python, crackmapexec, sqlmap, Burp Suite, metasploit, shodan CLI, amass, subfinder, trivy, nuclei, ghidra, radare2, pwntools.
§
Datasets in /home/amo/karamotech-llm-agent-training/data/: top_attack_dataset.jsonl, vector_dataset.jsonl, exploit_defense_dataset.jsonl, dataset.jsonl — ShareGPT format, defensive+offensive samples.
§
Custom skills available: /pentest-plan, /threat-model, /ir-playbook, /vuln-mechanics, /recon-methodology, /redteam-report, /kali-tools. Bundled red-team skill: /godmode (LLM jailbreak research).
§
Running on Kali Linux (or Ubuntu with Kali tools). Full toolset: nmap, metasploit, sqlmap, hashcat, hydra, john, impacket suite, crackmapexec, bloodhound-python, responder, bettercap, aircrack-ng, radare2, ghidra, volatility3, apktool, frida. Wordlists at /usr/share/seclists/ and /usr/share/wordlists/rockyou.txt. Check tool availability: bash ~/.hermes/profiles/karamotech/skills/red-team/kali-tools/scripts/check_tools.sh
