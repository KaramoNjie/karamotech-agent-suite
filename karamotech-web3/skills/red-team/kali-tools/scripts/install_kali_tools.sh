#!/bin/bash
# Install essential security tools on Ubuntu/Debian
# For full Kali toolset, use Kali Linux directly or kali-linux-default metapackage
set -e

echo "[*] Updating package list..."
sudo apt update -qq

echo "[*] Installing core dependencies..."
sudo apt install -y curl wget git python3 python3-pip pipx build-essential \
  libssl-dev libffi-dev python3-dev golang-go ruby ruby-dev \
  net-tools dnsutils ncat netcat-traditional socat proxychains4 \
  tcpdump wireshark-common tshark \
  seclists wordlists 2>/dev/null || true

echo "[*] Installing reconnaissance tools..."
sudo apt install -y nmap masscan amass subfinder httpx-toolkit dnsx katana \
  theHarvester recon-ng 2>/dev/null || \
  pip3 install theHarvester 2>/dev/null || true

# Install go-based tools
export GOPATH=$HOME/go
export PATH=$PATH:$GOPATH/bin
go install -v github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest 2>/dev/null || true
go install -v github.com/projectdiscovery/httpx/cmd/httpx@latest 2>/dev/null || true
go install -v github.com/projectdiscovery/nuclei/v3/cmd/nuclei@latest 2>/dev/null || true
go install -v github.com/projectdiscovery/dnsx/cmd/dnsx@latest 2>/dev/null || true
go install -v github.com/projectdiscovery/katana/cmd/katana@latest 2>/dev/null || true

echo "[*] Installing web testing tools..."
sudo apt install -y ffuf gobuster feroxbuster nikto sqlmap wfuzz dirb \
  zaproxy 2>/dev/null || true

echo "[*] Installing exploitation tools..."
sudo apt install -y metasploit-framework exploitdb searchsploit \
  2>/dev/null || true

echo "[*] Installing password tools..."
sudo apt install -y john hashcat hydra medusa crunch \
  2>/dev/null || true

echo "[*] Installing AD / Windows tools..."
sudo apt install -y impacket-scripts crackmapexec bloodhound \
  evil-winrm 2>/dev/null || true

# Python impacket
pip3 install impacket 2>/dev/null || true
pip3 install bloodhound 2>/dev/null || true

echo "[*] Installing post-exploitation tools..."
sudo apt install -y responder bettercap ettercap-text-only \
  2>/dev/null || true

echo "[*] Installing RE / forensics tools..."
sudo apt install -y binwalk radare2 gdb pwndbg strace ltrace \
  volatility3 autopsy foremost scalpel testdisk photorec \
  2>/dev/null || true

pip3 install pwntools 2>/dev/null || true

echo "[*] Installing mobile tools..."
sudo apt install -y apktool jadx adb \
  2>/dev/null || true

pip3 install frida-tools objection 2>/dev/null || true

echo ""
echo "[+] Installation complete. Run 'bash check_tools.sh' to verify."
echo "[!] For full Kali toolset: sudo apt install kali-linux-default"
echo "[!] Or use Kali Docker: docker run -it --network host kalilinux/kali-rolling bash"
